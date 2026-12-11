"""Standalone accessibility verification for FIELD OBSCURA.

Sequence step 3 of the upgrade programme: Accessibility.getFullAXTree
against the Stage 8 battery's check-4 bar, on the upgraded build,
before the full battery runs. The bar: a fixture page read through
the converted engine whose AX tree matches a hand-checked
expectation node for node (roles and names), and the same page read
DOM-derived, both readings' legs stating which surface each came
from. Writes battery/results/ax-verification.json.

Usage: ax_verify.py <binary> <engine_port> <fixture_port>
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
sys.path.insert(0, HERE)

from check_field_obscura import Ctx, check4  # noqa: E402


def main() -> int:
    binary, engine_port, fixture_port = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    ctx = Ctx("ax-verification", binary, engine_port, fixture_port)
    ctx.start_fixtures()
    try:
        outcome = check4(ctx)
    finally:
        ctx.stop_fixtures()
    record = {"step": "accessibility verification (battery check 4 bar)",
              "binary": binary, **outcome}
    out = os.path.join(HERE, "results", "ax-verification.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(record, fh, indent=1)
    print(f"AX VERIFICATION: {outcome['verdict']} — {outcome['detail']}")
    return 0 if outcome["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
