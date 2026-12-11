"""The Driver link — FIELD OBSCURA seated under the Stage 8 Driver.

The composition, stated plainly: the Stage 8 Driver substrate
(`stage8/src/stage8_core.py`) is used **unmodified**. It takes
snapshots and dispatches intents as packets through the Stage 4
constitution. This link is the attachment the substrate's lane did
not have:

* snapshots fed to the Driver are taken from the **live engine**
  through the Field Session — the engine_ax surface, now honestly
  claimable because the delivered engine carries a CDP
  Accessibility domain (verified live, battery check 4);
* an intent the Driver has dispatched is performed by this link —
  exactly the action the packet states, on the live engine — and
  the return is graded off what the page itself did;
* an intent the Driver has not dispatched is never performed, and
  page text cannot mint one: the link performs only off the
  Driver's own intent log.

The substrate's readings carry its standing `engine_attached:
False` self-description (it describes the lane it was built in);
this link does not edit that label — the composition's own records
carry the attachment evidence (engine named, live URLs, the page's
own behaviour) beside it, and the seam is named wherever the
composition is reported.
"""

from __future__ import annotations

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_TREE = os.path.abspath(os.path.join(_HERE, "..", "..", ".."))  # opencode-field/
sys.path.insert(0, os.path.join(_TREE, "stage8", "src"))
sys.path.insert(0, _HERE)

from field_layer import FieldAddressSpace  # noqa: E402
from stage8_core import DriverSession  # noqa: E402
from field_session import ENGINE_NAME, FieldSession  # noqa: E402

ENGINE_DECL = {"cdp_accessibility_domain": True, "engine": ENGINE_NAME}


class DriverLink:
    def __init__(self, field_session: FieldSession, store_dir: str):
        self.fs = field_session
        self.space = FieldAddressSpace(store_dir)
        self.driver = DriverSession(self.space, ENGINE_DECL)

    def live_reading(self, fetch_date: str) -> dict:
        """A Driver reading taken through the live engine: snapshot
        off the engine's AX surface, rested in the Field Session's
        store, then read by the Driver."""
        taken = self.fs.take_snapshot(fetch_date)
        snap = taken["ax"]["snapshot"]
        accepted = self.driver.take_snapshot(snap)
        reading = self.driver.read()
        return {
            "accepted": accepted,
            "reading": reading,
            "snapshot_address": taken["ax"]["address"],
            "snapshot_coherence": taken["ax"]["coherence"],
            "engine": ENGINE_NAME,
            "engine_attached": True,
        }

    def perform(self, action: str, **params) -> dict:
        """Dispatch an intent through the Driver and perform exactly
        what the packet states on the live engine. The return is
        graded off the page's own behaviour."""
        entry = self.driver.intent(action, **params)
        performed = {"driver_entry": entry, "performed": False}
        if not entry["gate_pass"]:
            performed["refused"] = "constitution gate did not pass"
            return performed
        if action == "navigate":
            before = self.fs.evaluate("location.href")
            nav = self.fs.navigate(params["url"])
            performed.update({
                "performed": True,
                "url_before": before,
                "url_after": nav["url"],
                "ready_state": nav["ready_state"],
                "matches_packet": nav["url"] == params["url"],
            })
        elif action == "extract":
            extraction = self.driver.extract()
            performed.update({"performed": True, "extraction": extraction})
        elif action == "read":
            performed.update({"performed": True,
                              "reading_seq": self.driver.seq})
        return performed
