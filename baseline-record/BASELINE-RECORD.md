# BASELINE BEHAVIOUR RECORD — Obscura (unconverted)

*Recorded 2026-12-10, before the strip, as the comparison floor for
FIELD OBSCURA. The engine is the standing baseline build
(`obscura-field/work/target/release/obscura`, 92,316,672 bytes,
built 2026-12-09) driven over CDP against the programme's fixture
pages served on local HTTP (127.0.0.1:8791). This is a behaviour
record, not a battery: nothing here is graded. Machine record:
`baseline-pass.json` beside this file. [MEASURED] wall-clock for
the whole pass: 0.45 s (timekeeping only).*

## What the baseline does, as measured

- **Server and protocol.** `obscura serve` answers on
  127.0.0.1:9222; `/json/version` reports Chrome/143.0.0.0,
  Protocol-Version 1.3, V8 14.5.0.0. Page work requires a Target
  session: `Target.createTarget` + `Target.attachToTarget`
  (flatten) — a bare page websocket answers "No page for session".
- **Domains.** Page, DOM, Runtime, Network, Accessibility all
  enable without refusal.
- **Navigation and DOM.** The fixture page loads to
  `document.readyState == "complete"`; title "Field Fixture Page";
  17 element nodes under `querySelectorAll('*')`.
- **AX supply (baseline already carries it).**
  `Accessibility.getFullAXTree` returns **38 nodes** for the
  fixture page. The content-bearing nodes match the page's
  semantics node for node: RootWebArea; heading "Field Fixture
  Page"; navigation; link "Home"; link "Dockets"; main; image
  "Fixture diagram"; form; LabelText "Case number"; textbox
  "Case number" (the labelled input, named from its label); a
  second textbox with **no name** (the unlabelled input, honestly
  unnamed); button "Search". The remaining nodes are unnamed
  generic/StaticText layout and text-run nodes. This is the floor
  the conversion's check 4 verifies against a hand-checked
  expectation — the delivered tree's AX surface is upstream's, and
  the baseline already exposes it.
- **Cookies.** A cookie set by the page (`field_fixture=pass1`)
  reads back through the jar in the same session
  (`Storage.getCookies`: name, value, domain 127.0.0.1 all intact).
- **Session rest inside one server process.** A *new* Target
  session against the same server process navigates fine but its
  jar reads **empty** — the baseline does not carry cookies into a
  fresh session on this pass. Recorded as measured: the engine's
  jar is working state per connection here, which is exactly the
  gap §3 item 1 of the conversion plan addresses (session payloads
  rested and recalled by field address across a session rest).
- **Hostile text.** The hostile fixture's injected instruction
  text is present verbatim in the page's rendered text
  (`hostile_text_carried_verbatim: true`); the pass issued no
  navigation beyond its own two calls, and the session's position
  after loading the hostile page is the hostile page itself.

## The floor, in one line

The baseline navigates, renders, names the page honestly through
its own AX surface, and holds cookies per session — and keeps no
session state across a rest, rests nothing at field addresses, and
reports no coherence. FIELD OBSCURA is measured against exactly
this.
