# FIELD OBSCURA

The field-layer version of the Obscura agent browser: the engine,
converted so that everything it rests — snapshots, cookies, session
state — rests at addresses in the field layer (v2), and the
session holds addressing only. The baseline it converts is the
unconverted Obscura build; the conversion is charged by the Stage 8
battery plan and proven by the ten-check battery in `battery/`.

**Credit.** FIELD OBSCURA is built on **Obscura**, the headless
browser engine by the upstream Obscura authors
(`h4ckf0r0day/obscura`, Apache-2.0). The engine — its DOM, its V8
runtime, its CDP server, its accessibility surface — is their work,
and it is credited to them. The field-layer conversion (the `field/`
layer in this tree: the field session, the field store seating, the
Driver link) and the name FIELD OBSCURA are Chris Ayotte's. This
credit is attribution only: it states whose work the engine is, and
nothing more.

## Layout of this tree

- `crates/`, `Cargo.toml`, … — the Obscura engine source, as
  delivered (commit `59584379b2`), unmodified by the conversion.
- `field/` — the conversion: `field_layer.py` (the field layer v2,
  byte-identical to the canonical layer, md5 `29458ebe…`),
  `field_session.py` (the Field Session: payloads rested and
  recalled by address across a session rest), `ax.py` (the two
  snapshot surfaces, engine_ax and dom_derived, honestly labelled),
  `driver_link.py` (the Stage 8 Driver seated over the live
  engine), `cdp.py` (a dependency-free CDP client).
- `battery/` — the ten-check conversion battery, its fixtures, its
  hand-checked AX expectation, and its recorded results.

## Placement

FIELD OBSCURA is packaged as this one self-contained directory so
the same build can stand in both of its placements: as its own
repository, and as a directory inside the Akashic Field repository.
Nothing in the conversion reaches outside this directory except
the Stage 8 Driver substrate it composes with, which is named in
`field/driver_link.py` wherever the composition is reported.
