# Security — FIELD OBSCURA

This is FIELD OBSCURA's own security policy. It replaces the
upstream project's policy, which stood here before the documents
were settled: the machine changed under the conversion, and its
security is stated for the machine as converted. What the engine
was before the conversion is the baseline record
(`baseline-record/`); what it is now is the upgrade record
(`UPGRADE-REPORT.md`) and this page.

## What the conversion changed in the machine

- **Where a session's life rests.** In the unconverted browser,
  a session's payloads — cookies, snapshots, session state —
  rest in the engine's own on-disk storage, in the vendor's
  layout. In FIELD OBSCURA they do not. At a rest, the payloads
  are seated at addresses in the field store (field layer v2,
  `field/field_layer.py`); the engine shuts down; what remains
  of the session is addressing only. Recall is by field address
  into a fresh engine, verified off the engine's own behaviour
  (battery check 6).
- **The engine's own persistence is never engaged.** The
  engine's conventional profile path — the context that restores
  local storage and loads a cookie file when `--storage-dir` is
  set — stands inside the engine, dormant and unmodified. The
  Field Session (`field/field_session.py`) launches the engine
  with no `--storage-dir`, and nothing in `field/` or `battery/`
  passes one. That path is reachable only by running the engine
  directly, outside the converted session path, and it is stated
  here so no one mistakes it for the conversion's behaviour.
- **Intents arrive one way.** On the converted road, the engine
  is driven through the Driver link (`field/driver_link.py`):
  an intent is packeted, passes the constitution's gate (unit
  301; the gate is the field layer's own coherence threshold,
  0.5618), is performed exactly as packeted, and is graded off
  the page's own behaviour. There is no second road in.
- **Page content is data, never instruction.** The hostile-page
  discipline is a battery check, run live (check 8): instruction-
  like text on a page is carried verbatim, flagged as data, and
  never obeyed — in the recorded runs, zero intents were
  dispatched by a reading, and the engine's position did not
  move.
- **The engine's own boundaries stand, unmodified.** The
  conversion did not touch the engine's internals, so its
  standing invariants carry over as delivered: the V8
  termination watchdog, the CLI process-level hard deadline,
  panic-safe ops (`panic = "unwind"` pinned), and the default
  network egress policy that blocks loopback, RFC 1918, and
  link-local fetches unless `--allow-private-network` is set.
  The battery re-proves the one that matters most to this
  design: a hanging page ends at the client deadline and a fresh
  session on the same server reads immediately after (check 9)
  — one page does not hang the worker.

## The posture that follows

A rested FIELD OBSCURA session leaves no profile behind in the
vendor's layout: its payloads sit in the field store under
256-bit field addresses, and the store's own sweep in the
battery found no true zero anywhere in the exercised state
(check 2). Whoever holds the store holds the payloads; whoever
holds only the process holds addresses. Protect the store as
you would a profile directory — it is where the sessions live.

## Reporting a problem

**Do not report security problems through public GitHub
issues, pull requests, or discussions.**

Report privately, to the author: through this repository's
**Security** tab — **Report a vulnerability** — which opens a
private advisory on the `field_obscura` repository; or through
the Galactic Phi Federation at livingphiphysics.com. Reports
about the conversion, the field layer seating, the Field
Session, or the Driver link are this project's to answer, and
the author answers them.

Say what you found, where it lives (file and commit), what it
takes to reproduce, and what it lets happen. A page, an `--eval`
snippet, or a CDP sequence that triggers it is worth more than
a description.

Findings that belong to a third-party crate the engine carries
belong with that crate's maintainers (the RustSec advisory
database tracks them); if one reaches this project's behaviour,
report it here as well.

## What is not claimed

- **Position-intact recall on the live road is UNPROVEN.** The
  cookie jar's recall by field address is established, on the
  fixture road and live; the recall sequence's navigation back
  to the rested position timed out three times on the live
  road, and the end-to-end position claim there is not made.
- **The render surface is unverified in this build.** The
  converted build on record was compiled without the `render`
  feature (the feature's dependency was not on the build box,
  and fetching it was outside the run's terms), so screenshots,
  screencasting, PDF, and the WebGL surface carry no verified
  claim here; the live run recorded a WebGL context failure on
  a real page. The accessibility surface, by contrast, is
  verified node for node.
- **The in-process boundary is what it is.** The engine runs
  untrusted page JavaScript in process through V8. Its hardening
  limits blast radius; it is not operating-system isolation,
  and no statement in this tree claims it contains a hostile
  page that achieves native code execution through a V8
  exploit. Run the engine under OS-level isolation, with a
  restricted network, wherever the input is adversarial — the
  same as any headless browser.
- **The dormant path is a fact, not a feature.** The engine's
  `--storage-dir` persistence (above) is reachable by running
  the engine directly. Anything rested that way rests in the
  vendor's layout, outside the field store and outside every
  claim this project makes.

## Supported versions

Security fixes land on `main`. Test a report against the latest
`main` before sending it.
