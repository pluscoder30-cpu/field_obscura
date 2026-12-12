Field Obscura

<p align="center">
  <img src="trademark/field-obscura-emblem.png" alt="FIELD OBSCURA™ emblem" width="320" />
</p>

# FIELD OBSCURA™ — the Akashic Field's field-layer browser

**FIELD OBSCURA™** — the Akashic Field's field-layer browser:
the Obscura agent browser, converted so that everything it
rests — snapshots, cookies, session state — rests at addresses
in the field layer (v2), and the session itself holds
addressing only. The marks: `trademark/TRADEMARK.md`. Before
relying on anything here, read `DISCLAIMER.md`. For what is
used inside, and the one license that governs this project:
`NOTICE.md` and `LICENSE`. For running it:
`OPERATORS-MANUAL.md`; for reading it: `USER-MANUAL.md`.

**Credit.** FIELD OBSCURA is built on **Obscura**, the headless
browser engine by the upstream Obscura authors
(`h4ckf0r0day/obscura`). The engine — its DOM, its V8
runtime, its CDP server, its accessibility surface — is their work,
and it is credited to them. The field-layer conversion (the `field/`
layer in this tree: the field session, the field store seating, the
Driver link) and the name FIELD OBSCURA are Chris Ayotte's. This
credit is attribution only: it states whose work the engine is, and
nothing more.

**The license.** One license governs this project: Chris
Ayotte's Dual License, at `LICENSE` in this tree (Agreement
v4.9, the accompanying copy for FIELD OBSCURA). Read it before
any use. No other license stands in this repository.

## What it is

FIELD OBSCURA is the Akashic Field's own browser: the field-layer
browser built so the Field's Driver can browse through the field
layer — the engine seated on field layer v2, its session state
held in the field store and recalled by field address, its
intents performed only as the Driver dispatches them. That is
the environment it was built for, and it is the environment its
proof runs in.

Its proof stands on the ten-check battery in `battery/`:
**ten checks, PASS in both recorded runs** — with check 10's
nextest leg **NOT RUN** stated beside the claim, as the battery's
own results state it: cargo-nextest is not installed on this box
and installing it is a download, outside the runs' terms;
upstream supports nextest only, so no substitute was dressed up
as it. Beside the battery: the accessibility verification PASS,
node for node (12/12), and the composition proof under the
Driver PASS.

**This build does not carry a standalone battery.** Its proof
battery — the ten-check battery, with the accessibility
verification and the composition proof — runs within the Akashic
Field tree, at the relative depth the Driver link
(`field/driver_link.py`) resolves the Stage 8 Driver substrate
from, because the composition it proves is a composition with
that tree. The battery's recorded results stand in
`battery/results/`; in this standalone layout the battery does
not start, and that is stated here, in the open, rather than
repaired around: this repository carries the build and its
record.

## How it works, in plain words

An ordinary browser keeps its life in its own filing cabinet.
The profile sits on disk in the vendor's layout — cookies in the
vendor's files, session state in the vendor's storage — and the
session is the process: when the process dies, what survives is
whatever that storage happened to write, in the place the vendor
chose, in the form the vendor keeps it in.

FIELD OBSCURA runs the other way. The Driver dispatches an
intent, and the engine browses. What the session gathers does
not rest in the engine's own storage. At a rest, the payloads —
snapshots, cookies, the state of the session — are seated at
addresses in the field store, the engine shuts down, and what
remains of the session is addressing only: names pointing at
where things rest. Recall is by field address: a fresh engine,
the payloads read back from their addresses, the session
standing where it rested. The engine underneath is the upstream
engine, unmodified; the conversion is the field layer around
it — the field session, the field store seating, the Driver
link — and it is the layer, not the engine, that decides where
anything rests. That is what the conversion is for.

## What is not claimed

- **Position-intact recall on the live road is UNPROVEN.** On
  the battery's local fixture road, recall into a fresh engine —
  cookies and position intact — is proven (check 6, in both
  recorded runs), and on the live road the cookie jar's recall
  by field address is established. But on the live road the
  recall sequence's navigations back to the rested position
  timed out, three times; the end-to-end position claim on the
  live road is not made.
- **The upstream obstacle-course gate was not run.** Upstream's
  authoritative behavioural gate (33 stages) lives in the
  companion `obscura-benchmark` repository, outside this tree.
  This build's gate is its own ten-check battery, and that is
  the gate its record stands on.
- **Upstream's conventional profile persistence stands in the
  engine, dormant.** The engine's own on-disk session storage —
  the context that restores local storage and loads a cookie
  file when `--storage-dir` is set — survives intact inside the
  engine, which the conversion did not modify. It is **never
  engaged by the conversion**: the Field Session launches the
  engine with no `--storage-dir`, and nothing in `field/` or
  `battery/` passes one. The path is reachable only by running
  the engine directly, outside the converted session path. It is
  stated here as it stands.

## The map

```
FIELD-OBSCURA/
    README.md               this document — the project's own
                            front door
    FIELD-OBSCURA.md        the build's own document: name,
                            credit, layout, placement
    LICENSE                 the Dual License (Agreement v4.9,
                            accompanying copy for FIELD
                            OBSCURA) — the one license of
                            this project
    NOTICE.md               what is used inside, the credit,
                            and the one license
    DISCLAIMER.md           what may be relied on
    SECURITY.md             this project's security policy:
                            what the conversion changed, and
                            how to report a problem
    OPERATORS-MANUAL.md     running the conversion
    USER-MANUAL.md          reading its record
    PROVENANCE.md           authorship
    UPGRADE-REPORT.md       the upgrade record, including the
                            teardown account
    AGENTS.md               guidance for agents and contributors
                            working in this tree
    CONTRIBUTING.md         how contributions are received —
                            under the Dual License
    field/                  the conversion: field_layer.py (the
                            field layer v2, byte-identical to
                            the canonical layer, md5 29458ebe…),
                            field_session.py, driver_link.py,
                            ax.py, cdp.py
    crates/                 the upstream Obscura engine, as
                            delivered (commit 59584379b2),
                            unmodified by the conversion
    battery/                the ten-check battery, its fixtures,
                            and its recorded results
    baseline-record/        the baseline behaviour record, with
                            its machine record
    papers/                 the two research papers:
                            paper-1-resting-at-addresses.md —
                            "Resting at Addresses: The Field
                            Session Layer";
                            paper-2-the-verification-record.md —
                            "The Verification Record: What Was
                            Run, What It Showed, What It Did Not"
    docs/                   the carried engine's documentation,
                            framed for FIELD OBSCURA at
                            docs/README.md
    trademark/TRADEMARK.md  the marks
    trademark/field-obscura-emblem.png
                            the project's emblem

The same build stands in two places:
    field_obscura                   this repository
    Akashic_Field_universal_intelligence
                                    the same build, inside the
                                    Akashic Field repository
```

Nothing in the conversion reaches outside this directory except
the Stage 8 Driver substrate it composes with, which is named in
`field/driver_link.py` wherever the composition is reported.

Field Obscura
# **SOUL VECTOR TECH — SELF-FUNDED LAB**
