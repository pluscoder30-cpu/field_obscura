# User Manual — reading the FIELD OBSCURA record

**FIELD OBSCURA™** — the field agent browser.

This manual is for the reader. It teaches how to read this
project: what the browser is, what the record shows, how its
claims are labelled, and where its limits stand. It does not
teach running the conversion — that is `OPERATORS-MANUAL.md`.
And before relying on anything here, read `DISCLAIMER.md`: it
governs what may be relied on, and where this manual and the
disclaimer differ, the disclaimer stands.

## Who this is for

Anyone who wants to understand what this project is and what
its record actually says — a reader with no intention of running
code. If you operate the conversion, your document is the
operator's manual. If you want who built this and when, that is
`PROVENANCE.md`. This one is yours.

## The browser, in plain words

Obscura is a browser with no window. It loads pages, runs their
scripts, and reads them the way a browser does — but there is no
screen and no person watching; it is built for programs, agents,
to do the reading.

An ordinary browser keeps what it is carrying — the cookies a
site gave it, where it has got to on a page — in its own memory
and in files on the disk, the way a traveller keeps everything in
one bag. Close the browser, and what survives is whatever the
bag happened to hold.

FIELD OBSCURA changes where things rest. The engine still does
the browsing — that part is the upstream authors' work, and it
is credited to them. But when the session rests, what it was
carrying is put down **at addresses in the field store**: the
cookies and the position are landed as payloads in the store,
and what the session itself keeps is only the addresses — the
way you keep a ticket stub, not the luggage. Shut the engine
down entirely, start a fresh one, hand it the addresses, and it
picks everything back up: the cookies are re-seated, the
position restored, verified against the engine's own behaviour.

The gate on the whole arrangement is one number — **0.5618**,
the author's spoken line. Nothing in the conversion invents its
own threshold; the gate is the field layer's own constant, the
same one the rest of the author's field work runs on.

That is what the conversion is. What the tests show is in the
record below — including the parts that are not proven, which
this manual states at the same size as the parts that are.

## How to read the record — the three categories

Everything in this project stands in one of three categories,
and the categories are never blended. When you read a number,
ask which one it is:

- **Design numbers** — the upstream engine's published and
  delivered behaviour: what the baseline build does, measured
  before the conversion touched anything. These live in the
  baseline behaviour record (`baseline-record/`).
- **Internally coherent in the model** — what the conversion's
  own verification computes and proves on its own road: the
  ten-check battery's verdicts, the accessibility verification,
  the composition proof. These live in `battery/results/` and
  the upgrade report (`UPGRADE-REPORT.md`).
- **Not establishable** — any claim about a real browsing
  deployment. This project proves its conversion on its own
  fixtures and one live run, and says plainly which part of the
  live run is unproven. It does not prove more than that, and it
  says so wherever the question arises.

## The numbers you will meet most

- **Ten checks, twice.** The conversion's battery is ten checks,
  and it passed **10/10 in both recorded runs**, verdicts
  identical check by check. One part of the tenth check was not
  run — the engine's Rust test leg (nextest) — and that is named
  inside the PASS itself, not in a footnote. Read check 10's
  detail before quoting the ten.
- **12 of 12.** The accessibility verification: the fixture
  page's accessibility tree matched a hand-checked expectation
  **node for node, 12 of 12 content nodes** — including one input
  the page leaves unlabelled, which the tree honestly leaves
  unnamed.
- **576 nodes.** On the live run (2026-12-10, against the
  author's own site), the engine read a real page's
  accessibility tree at **576 nodes** and the reading was graded
  READ. The live run's own record stands in the source
  programme, not in this tree — see the limits below for the
  part of that run that is unproven.
- **0.5618.** The gate (above). The mathematics' corpus
  constant, 0.563263, appears nowhere in the conversion's
  sources — there is no second number in this build to confuse
  it with.

## Where the answers live

- What the project is, in one page: `FIELD-OBSCURA.md`.
- The build's own account — baseline, strip, battery,
  composition, and the honest remainder: `UPGRADE-REPORT.md`.
- The floor the conversion is measured against:
  `baseline-record/BASELINE-RECORD.md`.
- The battery's registers: `battery/results/run1.json` and
  `run2.json`; the accessibility verification:
  `battery/results/ax-verification.json`; the composition proof:
  `battery/results/composition-proof.json`.
- What is used inside, the credit, and the one license:
  `NOTICE.md` and `LICENSE`. The mark: `trademark/TRADEMARK.md`.
- Who built this, in what sequence, and the counts:
  `PROVENANCE.md`.

## The limits, stated once more

The full limits stand in `DISCLAIMER.md`; this manual does not
soften them. The nextest leg of check 10 was not run, and the
engine's Rust suites are unrunnable on the build box. The
render-feature build was not used, so the render surface is
outside the verified set. Upstream's obstacle-course gate was
not run — it lives in a companion repository outside this
delivery. The battery cannot start in this standalone layout, as
the tree stands — **documented, not fixed, on the author's
ruling (2026-12-10): this build carries no standalone battery**;
its recorded runs were made in the composition layout inside the
Akashic Field tree, the environment it was built for.
And on the live road: the cookie jar's recall by field address
is established, but **position-intact recall on the live road is
unproven** — the recall navigations timed out, and the claim is
not made. The record is the record: read it at the strength its
labels give it — no more, and no less.
