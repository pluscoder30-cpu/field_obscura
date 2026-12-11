"""The Field Session — FIELD OBSCURA's converted surface.

The strip, in the Codex-facing sense of the conversion plan
(obscura-field/REPORT.md §3): the engine's own jar and page state
stay *working state* inside the engine; everything the session
*rests* — snapshots, cookies, position — lands in the field store
(byte-identical field layer v2) and is held by this session as
addresses only. A session rest is an engine shutdown; a recall is
a fresh engine whose jar and position are re-seated from the
resolved payloads, graded off the engine's own behaviour.

The coherence gate is the field layer's own constant,
COHERENCE_THRESHOLD = 0.5618 (Chris's spoken line). Nothing in
this module re-states it.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from field_layer import COHERENCE_THRESHOLD, FieldAddressSpace  # noqa: E402
from cdp import CDPError, http_json, page_session  # noqa: E402
import ax as ax_mod  # noqa: E402

ENGINE_NAME = "FIELD OBSCURA (Obscura engine, field-layer conversion)"


def _canon(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()


def wait_ready(port: int, tries: int = 80) -> dict:
    last = None
    for _ in range(tries):
        try:
            return http_json(f"http://127.0.0.1:{port}/json/version", timeout=3)
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(0.5)
    raise RuntimeError(f"engine on port {port} never became ready: {last}")


class FieldSession:
    """One field session over one engine process.

    Holds addresses, never payloads: `self.rested` maps a resting
    name to its field address, and that map is the whole of what
    survives a rest.
    """

    def __init__(self, binary: str, port: int, store_dir: str):
        self.binary = binary
        self.port = port
        self.space = FieldAddressSpace(store_dir)
        self.server: subprocess.Popen | None = None
        self.cdp = None
        self.rested: dict[str, str] = {}
        self._snapshot_count = 0

    # -- engine lifecycle --------------------------------------------
    def start(self) -> dict:
        self.server = subprocess.Popen(
            [self.binary, "serve", "--port", str(self.port),
             "--allow-private-network"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        version = wait_ready(self.port)
        self.cdp = page_session(self.port)
        for domain in ("Page", "DOM", "Runtime", "Network", "Accessibility"):
            self.cdp.call(f"{domain}.enable")
        return version

    def stop_engine(self) -> None:
        if self.cdp is not None:
            self.cdp.close()
            self.cdp = None
        if self.server is not None:
            self.server.terminate()
            try:
                self.server.wait(timeout=10)
            except Exception:  # noqa: BLE001
                self.server.kill()
            self.server = None

    # -- page acts (performed only when this session is called) -------
    def evaluate(self, expr: str):
        res = self.cdp.call("Runtime.evaluate",
                            {"expression": expr, "returnByValue": True})
        return res.get("result", {}).get("value")

    def wait_load(self, timeout: float = 20.0) -> str:
        deadline = time.time() + timeout
        state = None
        while time.time() < deadline:
            state = self.evaluate("document.readyState")
            if state == "complete":
                return state
            time.sleep(0.25)
        return state or "timeout"

    def navigate(self, url: str) -> dict:
        self.cdp.call("Page.navigate", {"url": url})
        ready = self.wait_load()
        return {"url": self.evaluate("location.href"), "ready_state": ready}

    # -- resting: snapshots -------------------------------------------
    def take_snapshot(self, fetch_date: str) -> dict:
        """Snapshot the current page on both surfaces; land both
        payloads; hold the addresses. Returns the snapshot objects
        (working copies for the caller) plus their addresses and
        measured coherences."""
        url = self.evaluate("location.href")
        ax_snap, _flat = ax_mod.ax_snapshot(self.cdp, url, fetch_date, ENGINE_NAME)
        dom_snap = ax_mod.dom_snapshot(self.cdp, url, fetch_date, ENGINE_NAME)
        self._snapshot_count += 1
        n = self._snapshot_count
        out = {}
        for kind, snap in (("ax", ax_snap), ("dom", dom_snap)):
            addr = self.space.land(f"field-obscura/snapshots/{n}/{kind}",
                                   _canon(snap))
            self.rested[f"snapshot/{n}/{kind}"] = addr
            out[kind] = {"snapshot": snap, "address": addr,
                         "coherence": self.space.coherence(addr)}
        return out

    # -- resting: cookies and position ---------------------------------
    def read_cookies(self) -> list:
        try:
            jar = self.cdp.call("Storage.getCookies")
            return jar.get("cookies", [])
        except CDPError:
            jar = self.cdp.call("Network.getCookies")
            return jar.get("cookies", [])

    def rest_session(self) -> dict:
        """Rest the session: cookies and position land at field
        addresses; the engine is shut down. What survives is the
        address map — the session holds addressing only."""
        cookies = self.read_cookies()
        position = {"url": self.evaluate("location.href")}
        c_addr = self.space.land("field-obscura/session/cookies", _canon(cookies))
        p_addr = self.space.land("field-obscura/session/position", _canon(position))
        self.rested["session/cookies"] = c_addr
        self.rested["session/position"] = p_addr
        record = {
            "cookies_address": c_addr,
            "position_address": p_addr,
            "cookies_coherence": self.space.coherence(c_addr),
            "position_coherence": self.space.coherence(p_addr),
            "gate": COHERENCE_THRESHOLD,
            "cookies_coherent": self.space.is_coherent(c_addr),
            "position_coherent": self.space.is_coherent(p_addr),
        }
        self.stop_engine()
        return record

    def recall_session(self) -> dict:
        """Recall a rested session by address into a fresh engine:
        resolve the payloads, re-seat the jar, navigate to the
        rested position, and verify off the engine's own behaviour.
        """
        cookies = json.loads(self.space.resolve(self.rested["session/cookies"]))
        position = json.loads(self.space.resolve(self.rested["session/position"]))
        self.start()
        for cookie in cookies:
            params = {"name": cookie["name"], "value": cookie["value"],
                      "domain": cookie.get("domain", ""),
                      "path": cookie.get("path", "/")}
            self.cdp.call("Network.setCookie", params)
        nav = self.navigate(position["url"])
        back = self.read_cookies()
        wanted = {(c["name"], c["value"]) for c in cookies}
        got = {(c.get("name"), c.get("value")) for c in back}
        return {
            "position_rested": position["url"],
            "position_recalled": nav["url"],
            "position_intact": nav["url"] == position["url"],
            "cookies_rested": sorted(wanted),
            "cookies_recalled": sorted(got),
            "cookies_intact": wanted == got and len(wanted) > 0,
        }
