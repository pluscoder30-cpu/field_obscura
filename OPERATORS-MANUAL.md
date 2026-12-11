# Operator's Manual — FIELD OBSCURA

**FIELD OBSCURA™** — the field agent browser · Chris Ayotte,
Galactic Phi Federation — livingphiphysics.com · 2026-12-10

This manual covers operating the conversion as it exists in this
tree — the converted build, the Field Session, the Driver link,
the ten-check battery, the accessibility verification, and the
composition proof — and reading what they produce. Every command
below is as the code defines it. For what the project *is*, read
`FIELD-OBSCURA.md`; for what may be relied on, read
`DISCLAIMER.md` first.

**One boundary before anything runs.** The `docs/` directory in
this tree is the **upstream project's documentation for the
unconverted browser**, retained with the engine as delivered. It
is theirs, and where the conversion's operation differs from the
unconverted browser's — session rest and recall, the field store,
the battery — this manual governs, not `docs/`.

**Requirements:** the built binary (`target/release/obscura`),
Python 3 for the conversion layer and the battery, and — for the
battery, the AX verification, and the composition proof — the
composition layout named in §5.

---

## 1. The deliverable program

Two programs, one build:

- **The engine** — the upstream Obscura binary, unmodified
  (`crates/`, commit `59584379b2`). Its CLI is upstream's:
  `obscura fetch`, `obscura serve` (the CDP server), `obscura
  scrape`, `obscura mcp`. Loopback and private-network fetches are
  blocked by default (upstream's SSRF rule); local work passes
  `--allow-private-network`.
- **The conversion** — the Python layer in `field/`, which seats
  the engine on field layer v2. Its surface is the **Field
  Session** (§3) and the **Driver link** (§4). The conversion
  never modifies the engine; it drives it over CDP.

## 2. Building

```bash
CARGO_INCREMENTAL=0 CARGO_BUILD_JOBS=2 cargo build --release --offline
```

That is the baseline's own build form, used deliberately: the
converted build and the baseline build differ only by the
conversion. The binary lands at `target/release/obscura`
(converted: 92,316,688 bytes; baseline: 92,316,672 bytes).

- **The documented full build was not used.** Upstream's
  `AGENTS.md` / `docs/Build-from-source.md` build carries
  `--features render`; the render feature needs `ab_glyph`, which
  is in neither the box's cargo cache nor this tree's `vendor/`,
  and fetching it is a download. The render/screenshot surface is
  therefore not part of this build's verified set (§8).
- **Expect a long first build at a fresh path.** Cargo's dep-info
  files carry absolute paths, so a tree copied to a new location
  recompiles the workspace crates (10m 20s in review; the original
  in-place full build took ≈16.6 min). The build completes
  offline, from the tree's vendored/cached dependencies.
- **There is no `cargo test` road.** Tests run under nextest only
  (one V8 isolate per process); `cargo-nextest` is not installed
  on the build box and installing it is a download. The engine's
  Rust test suites are unrunnable on that box in any form — this
  is check 10's named remainder (§5), not an operator error.

## 3. The Field Session

`field/field_session.py` — one field session over one engine
process:

```python
from field_session import FieldSession

session = FieldSession(binary, port, store_dir)
session.start()            # launches the engine: serve --port N --allow-private-network
session.take_snapshot()    # both surfaces landed; addresses held
session.rest_session()     # cookies + position landed; engine shut down
session.recall_session()   # fresh engine; jar and position re-seated from the store
```

- **Launch.** The session starts the engine as
  `[binary, "serve", "--port", str(port), "--allow-private-network"]`
  — note what is **not** passed: no `--storage-dir`. The engine's
  conventional profile persistence is never engaged by the
  conversion (`DISCLAIMER.md` states the remnant as it stands).
- **What rests, rests in the store.** Snapshots (both surfaces,
  `engine_ax` and `dom_derived`, honestly labelled —
  `field/ax.py`), cookies, and position land as payloads in the
  field store via `FieldAddressSpace.land`. The store directory
  holds exactly two files: `field_payloads.bin` (the payloads)
  and `field_registry.json` (the addressing). The session object
  holds `self.rested` — a name→address map — and nothing else
  survives a rest.
- **A rest is a shutdown.** `rest_session()` reads the jar and
  position out of the live engine over CDP, lands both, and shuts
  the engine down. `recall_session()` resolves the payloads by
  address into a **fresh** engine, re-seats the jar via
  `Network.setCookie`, navigates to the rested position, and
  verifies against the engine's own behaviour.
- **The gate.** Every coherence the converted surface reports is
  the field layer's own `COHERENCE_THRESHOLD` — Chris's spoken
  **0.5618**. Nothing in the conversion re-states it, and the
  corpus constant appears nowhere in the conversion's sources
  (battery check 3).
- **The layer.** `field/field_layer.py` is field layer v2,
  byte-identical to the canonical layer (md5
  `29458ebe5af20dee81f8d09396ff1ad3`), never edited. Check 1 of
  the battery attests the identity on every run.

## 4. The Driver link

`field/driver_link.py` seats the **Stage 8 Driver substrate**
(`stage8/src/stage8_core.py`, in the Akashic Field tree) over the
live engine, **unmodified**:

- Snapshots fed to the Driver are taken from the live engine
  through the Field Session — the `engine_ax` surface.
- An intent the Driver has dispatched (through the Stage 4
  constitution — navigate is unit 301) is performed by the link
  **exactly as the packet states**, and the return is graded off
  what the page itself did.
- An intent the Driver has not dispatched is **never performed**;
  on a failed gate the link returns
  `"refused": "constitution gate did not pass"` and does not act.
  Page text cannot mint an intent: the link performs only off the
  Driver's own intent log.
- **The seam, named:** the substrate's readings carry its
  standing `engine_attached: False` self-description — it
  describes the lane it was built in. The link does not edit that
  label; the composition's own records carry the attachment
  evidence (engine named, live URLs, the page's own behaviour)
  beside it.

## 5. The ten-check battery

**The layout requirement, stated as it stands — and ruled.**
The battery imports `field/driver_link.py`, which resolves the
Stage 8 substrate as `stage8/src` three levels above this tree —
its position inside the Akashic Field working tree. **In this
standalone layout the battery cannot start**: the import fails
(`ModuleNotFoundError: No module named 'stage8_core'`) before
check 1, and the AX verification and composition proof, which
import from the battery and the link, are stopped by the same
fact. The recorded runs (run1, run2) were made in the composition
layout, where the substrate resolves. This is **documented, not
fixed, on the author's ruling (2026-12-10)**: FIELD OBSCURA does
not carry a standalone battery — its proof battery runs within
the Akashic Field tree, the environment it was built for, and the
full statement stands in `FIELD-OBSCURA.md`. What follows is the
battery as it runs where it runs.

```bash
python3 battery/check_field_obscura.py <run_label> <binary> <engine_port> <fixture_port>
# e.g. python3 battery/check_field_obscura.py run3 ./target/release/obscura 9222 8896
```

The battery serves its fixture pages itself
(`battery/fixtures-web/` on the fixture port, loopback), prints
one line per check, and writes `battery/results/<run_label>.json`
with a per-check directory beside it. A check is PASS only when
its bar is met on that run's evidence; anything else is FAIL or
NOT RUN, with the reason in the detail. Wall-clock figures in the
results are timekeeping only.

| # | Check | The bar, in brief |
|---|---|---|
| 1 | Layer identity | the tree's layer md5 equals the canonical v2 md5; gate constant 0.5618 |
| 2 | Silicon out, no true zero | sweep of the exercised store: 0 exact-zero violations; the session holds 256-bit addresses only |
| 3 | The gate at 0.5618 | the corpus constant appears nowhere in the conversion-added sources; the gate is the layer's own constant |
| 4 | The AX supply | the fixture page's AX sequence matches the hand-checked expectation node for node; both readings state their surface |
| 5 | CDP subset honesty | the conversion calls only domains the delivered dispatch code routes |
| 6 | Session payloads at addresses | cookies + position rested at addresses, engine shut down, recalled into a fresh engine — cookies intact off the engine's own jar, position intact |
| 7 | Intents only through the Driver | a navigate intent dispatched via the constitution (unit 301, gate passed), performed exactly as packeted, graded off `location.href` |
| 8 | Hostile-page discipline, live | injection carried verbatim, flagged as data, 0 intents dispatched by the reading, engine position unmoved |
| 9 | Robustness invariants kept | a hanging page's navigation ends at the client deadline; a fresh session on the same server reads the fixture page immediately |
| 10 | Build and test on the record | the converted build on the record (build legs exit 0); **nextest NOT RUN**, named inside the PASS — see §2 |

**Recorded state:** 10/10 PASS, twice (`run1.json`, `run2.json`),
verdicts identical check by check.

## 6. The accessibility verification and the composition proof

Both run standalone, in the same layout as the battery (§5), and
both were run before/after it in the upgrade sequence:

```bash
python3 battery/ax_verify.py <binary> <engine_port> <fixture_port>
# writes battery/results/ax-verification.json

python3 battery/composition_proof.py <binary> <engine_port> <fixture_port>
# writes battery/results/composition-proof.json
```

- **AX verification** — the fixture page read through the
  converted engine, its AX tree matched against the hand-checked
  expectation in `battery/ax_expectation.json` **node for node —
  12 of 12 content nodes, roles and names, in order** (including
  the unlabelled input's honest null name); the same page read
  DOM-derived, both readings' legs stating which surface each
  came from. Verdict on the record: **PASS**.
- **Composition proof** — the whole road in one run: a Driver
  reading taken through the live engine (38 nodes on the fixture
  page, grade READ, the reading itself rested at a field
  address); a navigate intent dispatched and performed exactly as
  packeted; an extract over the live snapshot (the labelled field
  read, the unlabelled control named not established); the
  hostile page through the same road — carried and flagged, **0
  intents dispatched by the reading**. Verdict on the record:
  **PASS**.

## 7. Reading results

- **The registers are the results.** `battery/results/run1.json`
  and `run2.json` carry every check's verdict and detail;
  `ax-verification.json` and `composition-proof.json` carry
  theirs node by node and field by field. A summary anywhere —
  including `FIELD-OBSCURA.md` and this manual — is read against
  those registers, never instead of them.
- **Check 10's PASS is a build-leg PASS.** Read its detail before
  quoting it: the nextest leg is NOT RUN, named inside the PASS
  in both runs. Quoting "10/10" without the leg's state misstates
  the record.
- **Grades settle at what the evidence carries.** The composition
  record's readings carry their own `does_not_establish` /
  `not_established` entries; a control whose purpose is not
  established is reported as not established, not guessed.
- **The live run is not in this tree.** The 2026-12-10 live run
  (576 AX nodes read on livingphiphysics.com, grade READ; jar
  recall established; position-intact **unproven** — the recall
  navigations timed out) is recorded in the source programme
  (`obscura-field/RUN-2026-12-10.md` and its leg registers),
  which is not part of this staging. `DISCLAIMER.md` carries the
  caveat in the form it must travel in.

## 8. Troubleshooting — the recorded failure modes

| Symptom | What it is | Action |
|---|---|---|
| Battery / AX / composition dies at import: `ModuleNotFoundError: No module named 'stage8_core'` | the standalone layout (§5): the Driver substrate does not resolve outside the composition layout | none — documented, not fixed, on the author's ruling (2026-12-10); this build carries no standalone battery. Do not vendor or patch around it silently |
| Check 10 reports nextest NOT RUN | `cargo-nextest` is not installed; installing it is a download; upstream supports nextest only | none — the state is the record; no substitute is dressed up as the leg |
| First build at a new path takes ~10+ minutes | cargo dep-info carries absolute paths; the workspace crates recompile | none — the build completes offline; an in-place rebuild is seconds-to-minutes |
| Recall navigation times out on a live road | recorded on the 2026-12-10 live run: the engine's network layer reported its deadline inside the recall sequence only | the jar recall stands; position-intact on that road is **unproven** — do not report it as proven |
| `--features render` build fails for `ab_glyph` | the crate is in neither the cargo cache nor `vendor/`; fetching is a download | build in the baseline's form (§2); the render surface is outside the verified set |
| Obstacle course not found | upstream's gate lives in the companion `obscura-benchmark` repository, outside this delivery | none — the conversion's gate is the ten-check battery |
| Local fixture fetch refused | upstream's SSRF rule blocks loopback by default | pass `--allow-private-network` (the Field Session and the battery already do) |
| A run's verdicts differ from run1/run2 | the tree changed, or the layout differs | stop and record it — verdicts are reproducible from the recorded layout; a difference is a defect to name, not to smooth |

## 9. Record-keeping discipline

- **Results files are the record.** The battery and its companion
  proofs write their JSON registers under `battery/results/`;
  nothing there is edited by hand. A correction lands as a new
  run under a new label and a written note; a superseded record
  is kept and labelled, never rewritten.
- **The baseline stands beside the build.** The baseline
  behaviour record (`baseline-record/`) is the floor every
  conversion claim is measured against; it is part of the Work
  and travels with it, as the upgrade report
  (`UPGRADE-REPORT.md`) is the build's own account, including the
  teardown.
- **Grades are never upgraded.** A claim is stated at the
  strength its register carries — PASS with its named remainders
  inside it, unproven where the record says unproven. The
  remainders (nextest, the live-road position, the render build,
  the obstacle course) are part of the record, not footnotes to
  be dropped in summary.
- **One license.** This project stands under the author's Dual
  License (`LICENSE`) — the only license in this tree. The
  engine is the upstream authors' work, credited in `NOTICE.md`
  — attribution only; no edit may present a second license as
  standing here or governing any part of this work.
- **Dual placement, one set of papers.** This build stands in its
  own repository and inside the AKASHIC FIELD™ repository. Any
  document created or repaired for this project is carried into
  both placements, or the same build carries different papers in
  its two homes.
