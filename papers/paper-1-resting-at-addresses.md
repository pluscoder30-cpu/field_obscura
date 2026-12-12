# Resting at Addresses: The Field Session Layer

**Paper 1 of the FIELD OBSCURA project**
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

**The proportion: what rests, rests at an address : what the process
holds is addressing only. A rest is a shutdown; a recall is a fresh
engine re-seated from the payloads its addresses resolve to.**

An ordinary browser's session lives and dies inside the browser.
Its state rests in the vendor's own storage, in the vendor's layout,
on the vendor's terms — and what is not in that storage when the
process stops is gone. This paper describes the conversion that
ends that arrangement for this browser. In FIELD OBSCURA the engine
is worn unmodified underneath, and everything the session *rests* —
snapshots, cookies, position — is seated at addresses in the field
store, under the field layer v2. The session process itself holds
addressing only: a map of names to 256-bit addresses, and nothing
else. A rest is an engine shutdown. A recall is a fresh engine,
re-seated from the payloads its addresses resolve to, and graded off
the engine's own behaviour. The paper states the layer's form, the
session's mechanics, the gate every reported coherence is measured
against, and — at full strength, in §5 — the one piece of the old
arrangement that still stands inside the engine, dormant, because
the engine was not modified to remove it.

## 1. The floor: the filing cabinet

**The floor's measure: state across a rest = none. A fresh session
reads an empty jar; nothing rests at a field address; no coherence
is reported.**

The baseline record (`baseline-record/BASELINE-RECORD.md`, recorded
2026-12-10 before the conversion, machine record
`baseline-pass.json` beside it) states what the unconverted engine
does with a session, as measured. It navigates, renders, and holds
cookies per session: a cookie set by the fixture page
(`field_fixture=pass1`) reads back through the jar in the same
session, name, value, and domain intact. Then the floor shows
itself: **a fresh session in the same server process reads an empty
jar.** The baseline keeps no session state across a rest, rests
nothing at field addresses, and reports no coherence. Its jar is
working state per connection, and a rest is the end of it.

That is the ordinary arrangement, and the engine also carries its
vendor form of persistence: a browser context that, **when
`--storage-dir` is set**, restores `{storage_dir}/localStorage/*.json`
into a fresh store and loads `{storage_dir}/cookies.json` on
creation (`crates/obscura-browser/src/context.rs`, the restore at
line 81, the cookie load at lines 120–121). State survives, when it
survives, because a vendor's file was written in a vendor's layout
in a directory the vendor chose. The conversion is measured against
exactly this floor, and §5 returns to that code path, because it
still stands.

## 2. The layer the session rests on

**The layer's geometry: a payload lands under a name and is given
its 256-bit address as it lands; resolution is by address; coherence
is a quantity in (0, 1], measured at resolve time; the gate stands
at 0.5618; zero does not exist in the model.**

The conversion seats one layer in the tree and builds everything on
it: `field/field_layer.py`, the field layer v2, **byte-identical to
the canonical layer** — md5 `29458ebe5af20dee81f8d09396ff1ad3`,
attested as check 1 of the battery in both recorded runs
(`battery/results/run1.json`, `run2.json`; the verification record
is Paper 2 of this project).

The store the layer keeps is two files: a registry
(`field_registry.json`) and a payload file (`field_payloads.bin`).
A payload **lands** under a name and is given its 256-bit address as
it lands; **resolution is by address** — the reader resolves the
address and reads the payload back from the store. The registry
holds the payload's shape; at resolution the shape is recomputed
from the payload and compared, and that comparison is the decode
check. **Coherence is a quantity**: `coherence(address)` measures
carrier-shape agreement at resolve time. An intact payload measures
1.0; a corrupted store measures less, by the fraction of blocks
whose shape no longer matches.

The gate is the layer's own constant, **0.5618** — Chris's spoken
constant, the layer's `COHERENCE_THRESHOLD`, referenced by the
conversion only as that constant and restated nowhere in it. The
corpus constant 0.563263 appears nowhere in the conversion-added
sources (battery check 3, both runs). And in the layer's own model
**zero does not exist**: landing steps and key epochs start at 1,
phases are phases of a dynamic binary waveform and never a resting
zero. The battery's sweep of an exercised store (check 2) found the
layer's dynamic quantities — phases, landing steps, coherences,
carrier phases — with **0 exact-zero violations**.

## 3. The Field Session: addressing only

**The session's whole surviving form is one map: resting name →
field address. Everything else is working state inside a running
engine, and a shutdown ends it.**

The converted surface is the Field Session
(`field/field_session.py`). Its own statement of itself, in its
header, is the whole design:

> The engine's own jar and page state stay *working state* inside
> the engine; everything the session *rests* — snapshots, cookies,
> position — lands in the field store (byte-identical field layer
> v2) and is held by this session as addresses only. A session rest
> is an engine shutdown; a recall is a fresh engine whose jar and
> position are re-seated from the resolved payloads, graded off the
> engine's own behaviour.

The session object holds a `rested` map — resting name to field
address — and that map is the whole of what survives a rest. The
mechanics, as the code performs them:

- **Snapshots.** A snapshot is taken on both surfaces — the
  engine's own accessibility tree, and the DOM-derived surface
  carried beside it, labelled derived. Both payloads land in the
  store; the session holds their addresses and the coherence
  measured at each address. Nothing of the snapshot rests in the
  session.
- **Rest.** `rest_session()` reads the jar and the position off the
  live engine, lands both payloads at their addresses
  (`field-obscura/session/cookies`, `field-obscura/session/position`),
  records each payload's coherence and its standing at the gate —
  and then **shuts the engine down**. What survives the shutdown is
  the address map. There is nothing else to survive.
- **Recall.** `recall_session()` resolves the two addresses, starts
  a **fresh engine**, re-seats the jar cookie by cookie, navigates
  to the rested position, and verifies off the engine's own
  behaviour: the jar read back from the new engine against the
  rested jar, the recalled position against the rested position.
  The verdict is computed from what the fresh engine itself
  reports, not from the store's say-so.

The boundary is stated as plainly as the mechanics: **while an
engine is running, its jar and page state are working state inside
the engine process.** That is the conversion's stated boundary, not
a leak — nothing *rests* there. A rest is a shutdown; what crosses
it is addressing, and payloads at addresses.

## 4. The engine, worn unmodified

**The difference between the two builds is the conversion and
nothing else: 92,316,672 bytes at the baseline : 92,316,688 bytes
converted, under the baseline's own build form.**

The conversion did not edit the engine. The engine source stands in
this tree as delivered (commit `59584379b2`), unmodified; the
conversion is the layer around it — the field session, the field
store seating, the Driver link — and it is the layer, not the
engine, that decides where anything rests. The engine's dispatch
table was audited against the delivered code, not edited: the
conversion calls only domains the delivered dispatch code routes
(Target, Page, DOM, Runtime, Network, Storage, Accessibility — all
routed, Accessibility included; battery check 5, both runs).

The two builds differ only by the conversion, and the record shows
how narrow that difference is. The baseline binary stands at
92,316,672 bytes (built 2026-12-09); the converted binary at
92,316,688 bytes — and the converted build was compiled with the
baseline's own build form (`cargo build --release`, no `render`
feature), so the comparison is conversion against no conversion and
nothing else. The `render`-feature build was not used: it needs
`ab_glyph`, which is in neither the box's cargo cache nor this
tree's `vendor/`, and fetching it is a download outside the run's
terms. The render and screenshot surface therefore stands outside
this build's verified set, as `DISCLAIMER.md` states.

## 5. The dormant path, stated as it stands

**The old proportion stands in one place only: present in the
engine, never engaged by the conversion. The flag that would engage
it is never passed.**

One piece of the old arrangement survives inside the engine,
because the engine is unmodified: **upstream's conventional profile
persistence**. The context that restores
`{storage_dir}/localStorage/*.json` and loads
`{storage_dir}/cookies.json` when `--storage-dir` is set
(§1) stands intact in `crates/obscura-browser/src/context.rs`.

It is **never engaged by the conversion**. The Field Session
launches the engine with no `--storage-dir` — its launch line is
the binary, `serve`, the port, and `--allow-private-network`, and
nothing more (`field/field_session.py`, `start()`) — and nothing in
`field/` or `battery/` passes one. With the flag unset, the
engine's jar is in-process memory only: the working state of §3,
gone at the shutdown that makes a rest a rest. The path is
reachable only by running the engine directly, outside the
converted session path — and upstream's own documentation of that
route (`docs/Persist-cookies-and-storage.md`) is retained with the
engine, as upstream's own. Whether that code path is ever removed
from the engine is a separate question, and it is not this paper's
to settle. It is stated here as it stands: present in the engine,
never engaged by the conversion.

## 6. What this paper does not claim

**The boundary of the figure: this paper states the layer; Paper 2
states what it has done. The limits travel with the build, at full
strength.**

This paper describes the layer. It does not grade it. The proof —
the ten-check battery in both its recorded runs, the accessibility
verification node for node, the composition proof under the Driver,
the live run and its recall — is Paper 2 of this project, and every
figure in it is cited to its register. The limits that travel with
the build stand in `DISCLAIMER.md` and are not softened here: the
battery's check 10 carries an unrun leg; recall's position half is
unproven on the live road; the upstream obstacle-course gate was
not run. The layer is as it is described. What it has done is the
next paper's record to state.
# **SOUL VECTOR TECH — SELF-FUNDED LAB**
