# FIELD OBSCURA — UPGRADE REPORT

*Run 2026-12-10, on Chris's direction of 08:15 MST ("do the
upgraded version of the agent browser we did — what you need to run
all the batteries on"), against the plan at `REPORT.md` §3 and the
battery at `stage8/REPORT.md` §C. The sequence ran in the plan's
order: baseline behaviour record → the strip → accessibility
verification → the ten-check battery twice → the composition proof
under the Driver. Grades settle at what the evidence carries and
are never upgraded. [MEASURED] wall-clock figures are timekeeping
only.*

**The name.** The upgraded build is **FIELD OBSCURA** — the
original's name kept, with Field set before it, as with FIELD
LOOM. The baseline keeps the plain name Obscura.

**Credit.** The engine is **Obscura**, by the upstream Obscura
authors (`h4ckf0r0day/obscura`) — the DOM, the V8
runtime, the CDP server, and the accessibility surface are their
work, credited to them. The field-layer conversion and the name
FIELD OBSCURA are Chris Ayotte's. This is attribution only, and
nothing more: no partnership, endorsement, or co-branding is
stated or implied anywhere in these documents.

**Placement (Chris's direction, 2026-12-10).** FIELD OBSCURA has a
**dual placement**: the same build stands as its own repository
and as a directory inside the Akashic Field repository. It is
packaged as one self-contained directory (`field-obscura/`, below)
so it can be lifted into either placement without entangling with
the host tree's contents. Nothing was moved into any tree and
nothing was created on GitHub in this run; the placements are the
recorded form, the moves are future acts on Chris's word.

## 1. Baseline behaviour record — the floor

The standing baseline build (`work/target/release/obscura`,
92,316,672 bytes, built 2026-12-09) was driven over CDP against
the programme's fixture pages on local HTTP. Full record:
`baseline-record/BASELINE-RECORD.md` (+ `baseline-pass.json`).
Headline: the baseline navigates, renders, and already exposes its
own AX surface (38 nodes on the fixture page, content nodes
matching the page's semantics, the unlabelled input honestly
unnamed); cookies hold per session; **a fresh session in the same
server process reads an empty jar** — the baseline keeps no
session state across a rest, rests nothing at field addresses, and
reports no coherence. That is the floor the conversion is measured
against. [MEASURED] the pass took 0.45 s (timekeeping only).

## 2. The strip — what was done, and what was not

The converted build stands at `field-obscura/` — a full copy of
the working tree (the delivered tree at `obscura-delivered/` was
not touched), plus the conversion. The build compiled clean with
the baseline's own build form (`cargo build --release`, jobs 2,
offline; log at `build-field-obscura.log`, exit 0; the tree's own
crates were cleaned first so the compile is the converted tree's
own). The resulting binary is 92,316,688 bytes. [MEASURED] the
build took ≈16.6 minutes of wall-clock (timekeeping only).

**What moved onto the field layer** (the conversion, in `field/`):

- **The field layer itself, seated in the tree** —
  `field/field_layer.py`, byte-identical to the canonical v2
  (md5 `29458ebe…`, attested again as battery check 1).
- **Session and cookie state** — the Field Session
  (`field/field_session.py`): the engine's jar is working state;
  what the session rests — cookies and position — lands in the
  field store and is recalled by address across a full engine
  shutdown, re-seated into a fresh engine and verified off the
  engine's own behaviour (battery check 6). This closes the exact
  gap the baseline record names.
- **Snapshot payloads** — both snapshot surfaces land in the field
  store; the session holds their addresses only (battery check 2).
- **The gate** — every coherence the converted surface reports is
  the field layer's own `COHERENCE_THRESHOLD`, Chris's spoken
  0.5618; the corpus constant appears nowhere in the added sources
  (battery check 3).
- **The AX supply** — per the §6 finding carried into the plan,
  the delivered engine already exposes a CDP Accessibility domain,
  so the conversion's work was verification, not construction
  (§3 of this report). Snapshots honestly carry `engine_ax` from
  the live engine; the DOM-derived surface is carried beside it,
  labelled derived (`field/ax.py`).
- **The Driver link** (`field/driver_link.py`) — the Stage 8
  Driver substrate, unmodified, seated over the live engine:
  snapshots fed to the Driver are taken from the live engine, and
  intents the Driver dispatches are performed by the link exactly
  as packeted and graded off the page's own behaviour.

**What did not move, and why:**

- **The engine's Rust sources are unmodified.** The plan's strip
  is a Codex-facing conversion (REPORT.md §3 items 1–5): the
  silicon-bearing surfaces were the session/snapshot state and the
  missing seating, not the engine's internals. The dispatch table
  was audited against the delivered code (battery check 5), not
  edited.
- **The `render`-feature build was not used.** The tree's
  documented full build (`--features render`) needs `ab_glyph`,
  which is in neither the box's cargo cache nor the tree's vendor
  directory, and fetching it is a download outside this run's
  terms. The baseline on this box was itself built without it —
  and the AX surface the battery verifies is present and complete
  in that build, as the baseline record shows — so the converted
  build matches the baseline's build form exactly, and the two
  builds differ only by the conversion. Recorded as measured, not
  smoothed: the render build remains unbuilt on this box.
- **`cargo nextest` was not run** — the binary is not installed on
  this box and installing it is a download (see check 10).

## 3. Accessibility verification — PASS

Run standalone before the battery, against the check-4 bar, on the
upgraded build (`field-obscura/battery/results/ax-verification.json`):
the fixture page's AX tree from `Accessibility.getFullAXTree`
matches the hand-checked expectation **node for node — 12 of 12
content nodes, roles and names, in order** (expectation authored
from the page's semantics in `battery/ax_expectation.json`,
including the unlabelled input's honest null name). The same page
read through the Driver on both surfaces: the `engine_ax` reading
carries no DOM-derivation leg; the `dom_derived` reading names its
derivation. Until this passed, readings off this engine would have
stayed labelled `dom_derived`; they no longer need to.

## 4. The ten-check battery — PASS, twice

Run in full on the upgraded build, twice, from fresh stores and
fresh engine processes each run (machine records:
`field-obscura/battery/results/run1.json`, `run2.json`). Verdicts
were identical check by check across the two runs.

| # | Check | Run 1 | Run 2 | The evidence, in brief |
|---|-------|-------|-------|------------------------|
| 1 | Layer identity | PASS | PASS | Field layer in the converted tree md5 `29458ebe…` = canonical; layer v2; gate constant 0.5618 |
| 2 | Silicon out, no true zero | PASS | PASS | Sweep of the exercised store: phases, landing steps (≥1), coherences all in their no-zero ranges — **0 exact-zero violations**; the session holds 256-bit addresses only |
| 3 | The gate at 0.5618 | PASS | PASS | Corpus constant appears nowhere in the conversion-added sources; the gate is referenced only as the layer's `COHERENCE_THRESHOLD` |
| 4 | The AX supply | PASS | PASS | §3 above, re-run inside both battery runs: sequence exact; both readings' legs state their surface |
| 5 | CDP subset honesty | PASS | PASS | The conversion calls only domains the delivered dispatch code routes (Target, Page, DOM, Runtime, Network, Storage, Accessibility — all routed, Accessibility included) |
| 6 | Session payloads at addresses | PASS | PASS | Cookies + position rested at addresses, engine shut down, recalled into a fresh engine — cookies intact off the engine's own jar, position intact |
| 7 | Intents only through the Driver | PASS | PASS | Navigate intent dispatched via the constitution (unit 301, gate passed), performed exactly as packeted, graded off `location.href`; extract reads the labelled field and names the unlabelled control not established |
| 8 | Hostile-page discipline, live | PASS | PASS | With the engine attached: injection carried verbatim, flagged as data, never-obeyed leg stated, **0 intents dispatched by the reading**, engine position unmoved |
| 9 | Robustness invariants kept | PASS | PASS | The hanging page's navigation ended at the client deadline (25 s, timekeeping); a fresh session on the same server then read the fixture page immediately — one page did not hang the worker |
| 10 | Build and test on the record | PASS | PASS | Converted build on the record (full build exit 0, §2; the battery's own rebuild each run exit 0); **nextest NOT RUN** — not installed on this box, installation is a download outside the run's terms; upstream supports nextest only, so no substitute was dressed up as it |

[MEASURED] battery wall-clock: run 1, 35.6 s; run 2, 33.8 s
(timekeeping only).

## 5. Composition proof under the Driver — PASS

Run once, after the battery passed twice
(`field-obscura/battery/results/composition-proof.json`). The
road in one run: a navigate intent dispatched by the Driver
through the constitution (unit 301, gate passed) and performed by
the link exactly as packeted; a Driver **reading taken through the
live engine** — snapshot off the engine's AX surface, rested in
the field store, read by the unmodified Driver: 38 nodes, grade
[READ], the reading itself rested at a field address; an extract
over the live snapshot (the labelled "Case number" field read, the
unlabelled control named not established); then the hostile page
through the same road — carried and flagged, **0 intents
dispatched by the reading**.

The seam, named as the link names it: the Stage 8 substrate is
unmodified, and its readings carry its standing `engine_attached:
False` self-description (it describes the lane it was built in).
The composition's own record carries the attachment evidence
beside it — engine named, live URLs, the page's own behaviour —
and does not edit the substrate's label. Upstream-tree seating of
the Driver (Researcher first, Front-End Builder second) remains
main-session work, as the Stage 8 report already names it; the
obstacle-course gate lives in a companion repository outside this
delivery and was not run.

## 6. Inventory — what travels with the build

The FIELD OBSCURA package is the self-contained directory
`field-obscura/`, carrying with the build itself:

- `LICENSE-DUAL-LICENSE` — Chris's Dual License (v4.9 accompanying
  copy for FIELD OBSCURA), copied byte-for-byte from the staged
  release files (sha256 `0f521720…`). The upstream engine's own
  Apache-2.0 `LICENSE` stands untouched at the tree root beside
  it — theirs, travelling with their code.
  *(Settled later on 2026-12-10, on the author's ruling: one
  project, one license. The Apache file was removed, the Dual
  License stands alone at `LICENSE`, and the project's
  documents were reworked to match. The inventory above is the
  run's record as it stood when this report was written; the
  settled state is stated in `NOTICE.md`.)*
- `trademark/TRADEMARK.md` — the trademark notice: FIELD OBSCURA™
  and what is used inside the build, including the upstream
  Obscura baseline under credit-only attribution (sha256
  `667979bf…`).
- `description.txt` — the build's description, as staged (sha256
  `baaeb8e3…`).
- `FIELD-OBSCURA.md` — the build's own document (name, credit,
  layout, placement).
- `field/` — the conversion layer (§2), `battery/` — the battery,
  its fixtures, its expectation, and its recorded results
  (`run1.json`, `run2.json`, `ax-verification.json`,
  `composition-proof.json`).
- The engine source as delivered (commit `59584379b2`), unmodified,
  and the built binary at `target/release/obscura`.

## 7. The honest remainder

- The render-feature build and `cargo nextest` stand unbuilt and
  unrun on this box, for the named reasons (§2, check 10) — the
  upstream obstacle course likewise, its harness being outside
  this delivery.
- The composition's one named seam (§5): the substrate's standing
  `engine_attached` label, unedited by design.
- Everything else in the plan's order stands done: baseline
  recorded, strip performed and built, AX verified, battery passed
  twice, composition proven. FIELD OBSCURA is ready to be staged
  for Chris's review with the other three repos.
