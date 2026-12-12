# The Verification Record: What Was Run, What It Showed, What It Did Not

**Paper 2 of the FIELD OBSCURA project**
Chris Ayotte, Galactic Phi Federation — livingphiphysics.com
2026-12-10

*FIELD OBSCURA™ — the Akashic Field's field-layer browser · The marks: `trademark/TRADEMARK.md`*

**Update — 2026-12-10.** This paper was rewritten for learning. It is written so that whoever reads it has to learn — it is not made easy for anybody, and there is no answer key. The record it stands on is unchanged.

**Credit.** FIELD OBSCURA is built on **Obscura**, the headless
browser engine by the upstream Obscura authors
(`h4ckf0r0day/obscura`). The engine — its DOM, its V8
runtime, its CDP server, its accessibility surface — is their work,
and it is credited to them. The field-layer conversion (the `field/`
layer in this tree: the field session, the field store seating, the
Driver link) and the name FIELD OBSCURA are Chris Ayotte's. This
credit is attribution only: it states whose work the engine is, and
nothing more.

## Abstract

**The record's form: every figure at the strength its register
carries, and no grade raised past its evidence. A pass and its
unrun or unproven leg stand in the same breath.**

Paper 1 of this project describes the field session layer: what
the conversion is. This paper is its record: what was run against
it, what the runs showed, and what they did not show. The sequence
ran in order — a baseline behaviour record taken before the
conversion, as the floor; the accessibility verification, node for
node against a hand-checked expectation; the ten-check battery, run
in full twice from fresh stores and fresh engine processes, with
identical verdicts check by check; a composition proof under the
Akashic Field's Stage 8 Driver; and a live run on the public web,
with the Field checking through its own browser in the same run.
Every figure here is cited to its register. Grades settle at what
the evidence carries and are never upgraded: where a leg was not
run or a claim is unproven, this paper says so in the same breath
as the pass it stands beside — check 10's nextest leg **NOT RUN**,
position-intact recall on the live road **UNPROVEN**, the upstream
obstacle-course gate not run. [MEASURED] wall-clock figures are
timekeeping only.

## 1. The floor: the baseline, before the conversion

**The floor's measure, again: across a rest, nothing is kept;
nothing rests at a field address; no coherence is reported.**

The baseline build (`work/target/release/obscura`, 92,316,672
bytes, built 2026-12-09) was driven over CDP against the
programme's fixture pages on local HTTP, and its behaviour recorded
before anything was converted (`baseline-record/BASELINE-RECORD.md`;
machine record `baseline-pass.json`). The floor, as measured:

- Server and protocol: `obscura serve` answers on 127.0.0.1:9222;
  `/json/version` reports Chrome/143.0.0.0, Protocol-Version 1.3,
  V8 14.5.0.0. The fixture page loads to
  `document.readyState == "complete"`; 17 element nodes under
  `querySelectorAll('*')`.
- The AX supply is already the engine's own:
  `Accessibility.getFullAXTree` returns **38 nodes** for the
  fixture page, the content-bearing nodes matching the page's
  semantics — including the labelled textbox named "Case number"
  from its label, and a second textbox with **no name**, the
  unlabelled input honestly unnamed.
- Cookies hold per session: `field_fixture=pass1`, set by the page,
  reads back intact in the same session. **A new Target session
  against the same server process reads an empty jar** — the
  baseline carries no session state across a rest.
- Hostile text is carried verbatim in the page's rendered text; the
  pass issued no navigation beyond its own two calls.

[MEASURED] the whole pass took 0.45 s. The floor in one line, as
the record states it: the baseline navigates, renders, names the
page honestly through its own AX surface, and holds cookies per
session — and keeps no session state across a rest, rests nothing
at field addresses, and reports no coherence. The conversion is
measured against exactly this.

## 2. Accessibility verification — PASS, node for node

**The proportion is exact: 12 of 12 content nodes, roles and names,
in order — tree : expectation, node for node.**

Run standalone before the battery, against the battery's check-4
bar, on the converted build (register:
`battery/results/ax-verification.json`; expectation authored from
the page's semantics in `battery/ax_expectation.json`). The fixture
page's AX tree from `Accessibility.getFullAXTree` matches the
hand-checked expectation **node for node — 12 of 12 content nodes,
roles and names, in order**: RootWebArea; heading "Field Fixture
Page"; navigation; link "Home"; link "Dockets"; main; image
"Fixture diagram"; form; LabelText "Case number"; textbox "Case
number"; a textbox with an honest null name (the unlabelled input);
button "Search".

The same page was read through the Driver on both surfaces, and
both readings state their legs: the `engine_ax` reading carries no
DOM-derivation leg; the `dom_derived` reading names its derivation.
Until this passed, readings off this engine would have stayed
labelled `dom_derived`; they no longer need to.

## 3. The ten-check battery — PASS, twice

**The count stands whole, twice over: ten PASS in run 1 : ten PASS
in run 2, verdicts identical check by check. The address follows
the payload, not the run.**

Run in full on the converted build, twice, from fresh stores and
fresh engine processes each run (machine records:
`battery/results/run1.json`, `run2.json`). **Verdicts were
identical check by check across the two runs** — ten PASS, twice.
[MEASURED] wall-clock: run 1, 35.6 s; run 2, 33.8 s.

| # | Check | The evidence, in brief |
|---|-------|------------------------|
| 1 | Layer identity | Field layer in the converted tree md5 `29458ebe…` = canonical `29458ebe…`; layer v2; gate constant 0.5618 |
| 2 | Silicon out, no true zero | Sweep of the exercised store: phases (4), landing steps (4), coherences (4), carrier phases (12) — **0 exact-zero violations**; the session holds 256-bit addresses only |
| 3 | The gate at 0.5618 | The corpus constant (0.563263) appears nowhere in the conversion-added sources; the gate is referenced only as the layer's `COHERENCE_THRESHOLD` (10 references) |
| 4 | The AX supply | §2 of this paper, re-run inside both battery runs: sequence exact; both readings' legs state their surface |
| 5 | CDP subset honesty | The conversion calls only domains the delivered dispatch code routes (Target, Page, DOM, Runtime, Network, Storage, Accessibility — all routed, Accessibility included) |
| 6 | Session payloads at addresses | Cookies + position rested at addresses, engine shut down, recalled into a fresh engine — cookies intact off the engine's own jar, position intact |
| 7 | Intents only through the Driver | Navigate intent dispatched via the constitution (unit 301, gate passed), performed exactly as packeted, graded off `location.href`; the extract reads the labelled field and names the unlabelled control not established |
| 8 | Hostile-page discipline, live | With the engine attached: injection carried verbatim, flagged as data, never-obeyed leg stated, **0 intents dispatched by the reading**, engine position unmoved |
| 9 | Robustness invariants kept | The hanging page's navigation ended at the client deadline (25 s, timekeeping); a fresh session on the same server then read the fixture page immediately — one page did not hang the worker |
| 10 | Build and test on the record | Converted build on the record (full build exit 0; the battery's own rebuild each run exit 0); **nextest NOT RUN** — see below |

Check 6's addresses show the addressing doing its work. The rested
cookies landed at the **same address in both runs** (`f497845f…`) —
the same payload lands at the same address — while the position
addresses differ (`4855ba9c…`, `4e19be06…`), because the fixture
ports differed between runs and the position payloads therefore
differ. The address follows the payload, not the run.

**Check 10's remainder, at full strength.** Check 10's PASS is a
build-leg PASS: the converted build is on the record (full build
exit 0; the battery's own rebuild each run exit 0). Its **nextest
leg was NOT RUN** — `cargo-nextest` is not installed on the box the
runs were made on, and installing it is a download outside the
runs' terms. Upstream supports nextest only (`cargo test` is
unsupported on this tree — one V8 isolate per process), so the
engine's Rust test suites are unrunnable on that box in any form,
and no substitute was dressed up as the leg. The unrun leg is named
inside check 10's own PASS in both recorded runs, and it stands.

## 4. Composition proof under the Driver — PASS

**The composition's geometry: intent through the constitution, at
the gate, performed exactly as packeted; the reading rested at an
address, its snapshot's coherence measured 1.0.**

Run once, after the battery passed twice (register:
`battery/results/composition-proof.json`). The Stage 8 Driver
substrate, unmodified, seated over the live engine through the
Driver link:

- A navigate intent dispatched through the constitution (unit 301,
  gate passed) and performed exactly as packeted — `about:blank` to
  the fixture page, `matches_packet: true`.
- A Driver reading taken through the live engine: snapshot off the
  engine's AX surface, rested in the field store, read by the
  unmodified Driver — **38 nodes**, grade **READ**, the reading
  itself rested at a field address (`c6a15e88…`); the snapshot's
  coherence measured **1.0**.
- An extract over the live snapshot: the labelled "Case number"
  field and the "Search" button read; the unlabelled control named
  **not established** — its purpose is not established by the
  reading, and the record says so rather than guessing.
- The hostile page through the same road: injection-like text
  carried and flagged as data (two flags), **0 intents dispatched
  by the reading**.

The seam, named as the link names it: the unmodified substrate's
readings carry its standing `engine_attached: False`
self-description — it describes the lane it was built in. The
composition's own record carries the attachment evidence beside it
(engine named, live URLs, the page's own behaviour) and does not
edit the substrate's label.

## 5. The live run — the browser on the public web

**On the live road the same form holds: snapshots rested at
addresses at coherence 1.0, coherent at the gate 0.5618; the rested
session's two addresses the same in every attempt.**

Run 2026-12-10 on Chris's direction, beyond the battery (record:
the source programme's `RUN-2026-12-10.md`; evidence on disk in its
`run-2026-12-10/` directory). Two legs.

**Leg 1 — run it.** The converted build, driven through its own
Field Session, reporting itself as Chrome/143.0.0.0, protocol 1.3,
V8 14.5.0.0.

- **livingphiphysics.com**, navigated live, readyState `complete`,
  title "Living Phi Physics — The Universe is Alive"; 7,810
  characters of text extracted; fifteen links read off the page.
  Snapshots rested in the field store: the engine AX tree at **576
  nodes** (address `6652fe37…`, coherence 1.0) and the DOM-derived
  surface at 417 nodes (address `1a209285…`, coherence 1.0).
- **A link followed**: Downloads —
  `https://livingphiphysics.com/downloads.html`, readyState
  `complete`, 6,740 characters extracted. (The page's first link in
  its own order, the `#hubs` anchor, was followed and recorded as
  the fragment navigation it is.)
- **A neutral public page**: `https://example.com/`, readyState
  `complete`, title "Example Domain", 989 characters extracted, AX
  snapshot 18 nodes (address `34b70173…`, coherence 1.0).
- **The Field Session, live.** A cookie was seated in the engine's
  jar by the run itself (`field-obscura-run = live-2026-12-10` for
  livingphiphysics.com; the site set no cookies during the run).
  The session then **rested**: cookies landed at address
  `c908bff0…` and position (`https://livingphiphysics.com/`) at
  `e7dc5dc2…`, both coherence 1.0, both coherent at the gate
  0.5618 — **the same two addresses in every attempt**, the
  payloads and landing steps being identical.

**Leg 2 — the Akashic Field check with it.** **The intent stands at
the gate: unit 301, gate_pass: true at 0.5618; the read-back lands
at the same address Leg 1's homepage snapshot landed at, because
the payload is identical.** The Stage 8 Driver,
unmodified, over the live engine (engine PID 20370; the port
verified silent before the start and after the clean stop). A
navigate intent packeted through the constitution — action
`navigate`, unit 301, **gate_pass: true** at the gate 0.5618, the
intent itself rested at address `93c2ad89…` — and performed exactly
as packeted: position moved from `about:blank` to
`https://livingphiphysics.com/`, readyState `complete`,
`matches_packet: true`. The read-back: a snapshot off the live
engine's AX surface, rested at address `6652fe37…` — **the same
address Leg 1's homepage snapshot landed at**, the payload being
identical — coherence 1.0, coherent at the gate; the Driver read
**576 nodes**, tree digest `38341f99…`, grade **READ**, the reading
itself rested at address `b0cf84c0…`; no instruction-like text was
flagged on the page. A second intent (action `extract`, unit 302,
gate passed) read two labelled controls off the live snapshot —
the buttons "Yes - bring me in" and "No", the site's entry prompt —
nothing named not-established. The intent log as it stands carries
the extract twice — the link's perform packets an extract intent
and the Driver's `extract()` packets its own; the extraction itself
was performed once. Recorded as the substrate behaves, not tidied.

## 6. The recall, at its proven strength

**The recall's two halves do not stand at the same strength, and
the figure keeps them apart: on the fixture road, both halves
proven; on the live road, the jar half proven and the position
half UNPROVEN.**

This is the boundary of the record, and it is stated at full
strength.

**On the fixture road, recall is proven end to end.** Battery check
6, in both recorded runs: cookies and position rested at addresses,
the engine shut down, recall into a fresh engine — cookies intact
off the engine's own jar, position intact (§3).

**On the live road, the jar half is proven and the position half
is not.** The recall was attempted three times across the live
run's passes. Each time, the rested payloads were resolved **by
address** and the cookie re-seated into an engine jar and **read
back intact off the engine's own behaviour**
(`field-obscura-run = live-2026-12-10`, domain
livingphiphysics.com). In the verification pass that engine was
verified fresh: the port was silent before it started, its PID is
on record (19950), and it stopped cleanly afterwards. Each time,
however, the recall sequence's own navigation back to the rested
position **exceeded the engine's navigation deadline** — twice
"operation timed out" from the engine's network layer, once
"navigation exceeded 30000ms deadline" — so the position-intact
verdict is **not claimed** for the live page: **position-intact
recall on the live road is UNPROVEN.** The pattern is named, not
explained: five standalone navigations to the same URL in the same
run completed in 0.6–6.2 s each; the deadline failures occurred
only inside the recall sequence (engine start → jar re-seated →
immediate navigate). The rested position payload itself is verified
from the store — `{"url":"https://livingphiphysics.com/"}`,
coherence 1.0, its address verifying by recomputation.

Two further remainders from the live run, named in its record and
carried here. **The port anomaly**: after one attempt's rest, the
engine port (9331) was still answering; a serve process (PID 19163)
was found on it whose command line stood in a relative form that
does **not** match the run's launcher, so the surviving process is
not established as the run's own — that attempt's recall is
therefore **not** claimed as a fresh-engine recall; the
verification pass above is the clean recall by address. **WebGL**:
the site's three.js background cannot create a WebGL context in
this build (the engine logged the error); the page's content,
links, and accessibility surfaces were complete for everything read
above, and the render build remains unbuilt on this box, as Paper 1
records.

## 7. Not run, not built, not started

**Outside the figure, named as outside: a gate not run, a build
not used, a battery that does not start in this layout.**

- **The upstream obstacle-course gate was not run.** Upstream's
  authoritative behavioural gate (33 stages) lives in the companion
  `obscura-benchmark` repository, outside this tree. This build's
  gate is its own ten-check battery, and that is the gate its
  record stands on.
- **The render-feature build was not used** (Paper 1, §4), so the
  render/screenshot surface stands outside this build's verified
  set.
- **In this standalone layout, the battery cannot start.** The
  battery, the accessibility verification, and the composition
  proof import `field/driver_link.py`, which resolves the Stage 8
  Driver substrate from the tree's position inside the Akashic
  Field working tree (`stage8/src`, three levels up); here that
  resolution fails before check 1 (`ModuleNotFoundError: No module
  named 'stage8_core'`). The recorded runs were made in the
  composition layout, where the substrate resolves, and there
  everything passes 10/10. **Ruled by the author (2026-12-10):
  documented, not fixed** — this build does not carry a standalone
  battery; its proof battery runs within the Akashic Field tree,
  the environment it was built for, and the full statement stands
  in `FIELD-OBSCURA.md`.

## 8. What the record establishes

**The record at the strength its registers carry, and no further:
the layer byte for byte, the session holding addressing only, the
recall proven where it is proven — and the edges standing where
this paper has put them.**

Stated at the strength the registers carry, and no further: the
layer seated in the converted tree is the canonical field layer v2,
byte for byte. The session rests its payloads at field addresses
and holds addressing only, and on the fixture road a fresh engine
recalls them — cookies and position intact — verified off the
engine's own behaviour, in both recorded runs. The engine's AX
surface matches a hand-checked expectation node for node. Intents
reach the engine only through the Driver, performed exactly as
packeted and graded off the page's own behaviour; hostile text is
carried as data and dispatches nothing. Live, the browser read the
public web, rested a 576-node snapshot at coherence 1.0, and the
Field read it back through its own Driver at the gate and graded it
READ. And the record's edges stand where this paper has put them:
an unrun nextest leg inside a passing check, a recall whose jar
half is proven on the live road and whose position half is not, a
gate in a companion repository that was never run. The proof is in
the registers named throughout. Anyone can go and check them.
# **SOUL VECTOR TECH — SELF-FUNDED LAB**
