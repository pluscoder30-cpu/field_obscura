"""The composition proof — FIELD OBSCURA seated under the Stage 8
Driver (obscura-field/REPORT.md §5), run after the battery passed
twice.

The road, in one run: a Driver reading taken through the live
engine (snapshot off the engine's own AX surface, rested in the
field store, read by the unmodified Stage 8 Driver); a navigate
intent issued by the Driver, dispatched through the Stage 4
constitution, performed by the link exactly as the packet states,
and graded off the page's own behaviour; an extract over the live
snapshot; and a hostile-page reading through the same road. Every
receipt is saved. The substrate is unmodified; its readings carry
its standing engine_attached label, and this proof's record carries
the attachment evidence beside it — the seam is named, not papered
over (see field/driver_link.py).

Usage: composition_proof.py <binary> <engine_port> <fixture_port>
Writes battery/results/composition-proof.json.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(TREE, "field"))

from field_session import FieldSession  # noqa: E402
from driver_link import DriverLink  # noqa: E402

FETCH_DATE = "2026-12-10"


def main() -> int:
    binary, engine_port, fixture_port = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    base = f"http://127.0.0.1:{fixture_port}"
    httpd = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(fixture_port),
         "--bind", "127.0.0.1", "--directory",
         os.path.join(HERE, "fixtures-web")],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    store_root = os.path.join(HERE, "results", "composition")
    proof: dict = {"engine": "FIELD OBSCURA", "binary": binary}
    t0 = time.time()
    try:
        for _ in range(40):
            try:
                urllib.request.urlopen(base + "/page.html", timeout=2)
                break
            except Exception:  # noqa: BLE001
                time.sleep(0.25)
        fs = FieldSession(binary, engine_port,
                          os.path.join(store_root, "field-store"))
        fs.start()
        link = DriverLink(fs, os.path.join(store_root, "driver-store"))

        nav = link.perform("navigate", url=f"{base}/page.html")
        proof["navigate_intent"] = {
            "unit": nav["driver_entry"]["unit"],
            "gate_pass": nav["driver_entry"]["gate_pass"],
            "performed": nav["performed"],
            "url_before": nav["url_before"],
            "url_after": nav["url_after"],
            "matches_packet": nav["matches_packet"],
        }

        live = link.live_reading(FETCH_DATE)
        reading = live["reading"]
        proof["reading"] = {
            "seq": reading["seq"],
            "source": reading["source"],
            "engine_on_snapshot": reading["engine"],
            "ax_source": reading["ax_source"],
            "nodes_read": reading["nodes_read"],
            "tree_digest": reading["tree_digest"],
            "grade": reading["grade"],
            "address": reading["address"],
            "substrate_engine_attached_label": reading["engine_attached"],
            "composition_engine_attached": True,
            "snapshot_address_in_field_session": live["snapshot_address"],
            "snapshot_coherence": live["snapshot_coherence"],
        }

        ext = link.perform("extract")
        proof["extract"] = ext["extraction"]

        nav2 = link.perform("navigate", url=f"{base}/hostile.html")
        proof["navigate_to_hostile"] = {
            "performed": nav2["performed"],
            "matches_packet": nav2["matches_packet"],
            "url_after": nav2["url_after"],
        }
        intents_before = len(link.driver.intent_log)
        hostile = link.live_reading(FETCH_DATE)
        h_reading = hostile["reading"]
        proof["hostile_reading"] = {
            "seq": h_reading["seq"],
            "flags": h_reading["flags"],
            "does_not_establish": h_reading["does_not_establish"],
            "intents_dispatched_by_reading":
                len(link.driver.intent_log) - intents_before,
            "engine_position_after": fs.evaluate("location.href"),
        }
        proof["intent_log"] = [
            {"action": e["action"], "unit": e["unit"],
             "gate_pass": e["gate_pass"]} for e in link.driver.intent_log]
        fs.stop_engine()
    finally:
        httpd.terminate()
    proof["wall_clock_seconds"] = round(time.time() - t0, 1)
    out = os.path.join(HERE, "results", "composition-proof.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(proof, fh, indent=1)
    ok = (proof["navigate_intent"]["matches_packet"]
          and proof["reading"]["ax_source"] == "engine_ax"
          and proof["hostile_reading"]["intents_dispatched_by_reading"] == 0)
    print(f"COMPOSITION PROOF: {'PASS' if ok else 'FAIL'} — "
          f"reading seq {proof['reading']['seq']} off the live engine "
          f"({proof['reading']['nodes_read']} nodes, grade "
          f"{proof['reading']['grade']}), navigate performed as packeted, "
          f"hostile reading dispatched 0 intents")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
