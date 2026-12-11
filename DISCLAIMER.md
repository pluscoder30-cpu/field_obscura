# Disclaimer — FIELD OBSCURA™

**Read this before you rely on anything in this project.**

This project is a **conversion and a research record**: the
upstream Obscura headless browser engine, converted onto Chris
Ayotte's field layer v2 and verified by the battery and records
standing in this tree. That is what it is. What follows is what
it is not.

## What is not claimed

- **The ten-check battery stands 10/10, twice — with one leg not
  run.** Check 10's PASS is a build-leg PASS: the converted build
  is on the record (full build exit 0; the battery's own rebuild
  each run exit 0). Its **nextest leg was NOT RUN** —
  `cargo-nextest` is not installed on the box the runs were made
  on, and installing it is a download outside the runs' terms.
  Upstream supports nextest only (`cargo test` is unsupported on
  this tree — one V8 isolate per process), so the engine's Rust
  test suites are unrunnable on that box in any form, and no
  substitute was dressed up as the leg. The unrun leg is named
  inside check 10's own PASS in both recorded runs
  (`battery/results/run1.json`, `run2.json`), and it stands.
- **Recall on the live road is proven in part, and the rest is
  unproven.** What is proven: session payloads rested at field
  addresses, the engine shut down at rest, and recall into a fresh
  engine with cookies and position intact — on the battery's local
  fixture road, in both recorded runs (check 6), and by the
  verification pass on the programme's road. On the live road
  (the 2026-12-10 run against livingphiphysics.com, recorded in
  the source programme, not in this tree): the cookie jar's recall
  by field address is established, but **position-intact recall
  is UNPROVEN** — the recall sequence's navigations back to the
  rested position timed out (three times; the engine's network
  layer reported its deadline), so the end-to-end position claim
  on the live road is not made. The caveat travels with the claim
  wherever the live run is spoken of.
- **The render surface is not part of the verified set.** The
  `render`-feature build was not used: it needs `ab_glyph`, which
  is in neither the box's cargo cache nor this tree's `vendor/`,
  and fetching it is a download outside the run's terms. The
  converted build uses the baseline's own build form
  (`cargo build --release`, no render feature), so the two builds
  differ only by the conversion — and the render/screenshot
  surface stands outside this build's verified set.
- **The upstream obstacle-course gate was not run.** Upstream's
  authoritative behavioural gate (33 stages) lives in the
  companion `obscura-benchmark` repository, which is not in this
  tree and was not part of this delivery. The conversion's own
  gate is the ten-check battery, and it is the gate this record
  stands on.
- **The standalone battery cannot start as this tree stands.**
  The battery, the accessibility verification, and the composition
  proof import `field/driver_link.py`, which resolves the Stage 8
  Driver substrate from the tree's position inside the Akashic
  Field working tree (`stage8/src`, three levels up). In this
  standalone layout that resolution fails and the battery dies
  before check 1 (`ModuleNotFoundError: No module named
  'stage8_core'` — reproduced in review). The recorded runs were
  made in the composition layout, where the substrate resolves,
  and there everything passes 10/10. The dependency is disclosed
  in `FIELD-OBSCURA.md` and in the module's own header. **Ruled
  by the author (2026-12-10): documented, not fixed** — this
  build does not carry a standalone battery; its proof battery
  runs within the Akashic Field tree, the environment it was
  built for, and the full statement stands in
  `FIELD-OBSCURA.md`.
- **The engine's conventional profile storage stands in the
  engine, dormant.** Upstream's on-disk session persistence — a
  context restoring `{storage_dir}/localStorage/*.json` and
  loading `{storage_dir}/cookies.json` when `--storage-dir` is
  set — survives intact inside the engine, which the conversion
  did not modify. It is **never engaged by the conversion**: the
  Field Session launches the engine with no `--storage-dir`, and
  nothing in `field/` or `battery/` passes one; with the flag
  unset the engine's jar is in-process memory only. The path is
  reachable only by running the engine directly, outside the
  converted session path — and upstream's
  `docs/Persist-cookies-and-storage.md`, retained with the
  engine, documents that conventional route as upstream's own.
  It is stated here as it stands.
- **While an engine is running, its jar and page state are
  working state inside the engine process.** That is the
  conversion's stated boundary (`field/field_session.py`), not a
  leak: nothing *rests* there. A rest is an engine shutdown;
  what survives it is addressing only.

## Not a safety system

**This is a research record and a converted browser, verified
exactly to the scope stated and no further.** It is not a
safety system, a certification, or an approval by any body, and
it must not be relied on as one. No claim is made about any real
browsing deployment: what a run proved is stated run by run in
the battery's registers and the upgrade record, and anything
beyond those registers is not established by this project.

## The documented record

The reliance basis of this project is its records, standing in
this tree: the baseline behaviour record
(`baseline-record/BASELINE-RECORD.md`, with its machine record
`baseline-pass.json`) — the floor the conversion is measured
against; the upgrade report (`UPGRADE-REPORT.md`), including the
teardown account; the ten-check battery's recorded results
(`battery/results/run1.json`, `run2.json`); the accessibility
verification (`battery/results/ax-verification.json`); and the
composition proof (`battery/results/composition-proof.json`).
Grades settle at what the evidence carries and are never
upgraded; where a record names a remainder — an unrun leg, an
unproven recall, an unbuilt feature — the remainder is part of
the record.

## Standing

The conversion, the name, and this project's own documents are
Chris Ayotte's, of the Galactic Phi Federation, under the
project's Dual License — `LICENSE-DUAL-LICENSE`. The engine is
the upstream Obscura authors' work under Apache-2.0 — `LICENSE`
— credited to them, credit only (see `NOTICE.md` for which
license file is which). The name FIELD OBSCURA is a trademark
asserted by use (`trademark/TRADEMARK.md`); nothing here or
there is a registration, a certification, or an approval by any
body. If any statement in this project conflicts with this
disclaimer, the disclaimer governs what may be relied on.
