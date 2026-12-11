# Contributing to FIELD OBSCURA

FIELD OBSCURA is Chris Ayotte's project: the Obscura headless
browser engine, converted onto field layer v2 so that what a
session rests — snapshots, cookies, session state — rests at
addresses in the field store, and the session holds addressing
only. The engine is the upstream Obscura authors' work, as
delivered, unmodified by the conversion, and credited to them —
credit only (see `NOTICE.md`). The conversion is the `field/`
layer, the battery in `battery/`, and this project's documents.

For the deeper, non-obvious details (architecture, gotchas,
robustness invariants), read [AGENTS.md](AGENTS.md) first; this
file does not repeat it.

## The terms contributions are received under

This project stands under one license: the Dual License at
[LICENSE](LICENSE) (Agreement v4.9, the accompanying copy for
FIELD OBSCURA). **By contributing, you agree that your
contribution is received under the Dual License's terms**, the
same terms that govern the project itself. Read the license
before you contribute. There is no second license in this
repository, and no contribution changes that.

## Where work belongs

- **The conversion** — `field/` (the field session, the field
  store seating, the snapshot surfaces, the CDP client, the
  Driver link), `battery/` (the ten-check battery and its
  fixtures), and the project's documents. This is the project's
  own work, and it is where contributions land.
- **The engine** — `crates/` is the upstream engine as
  delivered (commit `59584379b2`), unmodified by the conversion.
  Changes proposed to engine behaviour are read against that
  standing: the conversion was built around the engine as it
  is, and its record — the baseline behaviour record, the
  battery — is measured against the unmodified engine.

## Before you start

For anything beyond a minor documentation fix, **please open an
issue first** (or comment on an existing one) and say you intend
to work on it. That lets the author give early feedback and
avoids two people building the same thing, or a change that does
not fit the project's direction.

- **Link an issue.** Changes without a linked issue or prior
  discussion may be closed, except for small doc fixes.
- **Human oversight required.** AI-assisted contributions are
  fine, but low-quality or unreviewed agent output will be
  closed. Understand and test what you submit.
- **Grades are never upgraded.** This project's records state
  each claim at the strength its evidence carries, remainders
  named inside the claim. A contribution that strengthens a
  claim must bring the run that carries it; a summary that
  drops a named remainder will be sent back.

## Building

The engine supports four release configurations. Keep all four
building when you change feature gates or shared code:

| Configuration | Command |
| --- | --- |
| Rendering | `cargo build --release -p obscura-cli --bins --features render` |
| Rendering and stealth | `cargo build --release -p obscura-cli --bins --features render,stealth` |
| No rendering | `cargo build --release -p obscura-cli --bins --no-default-features` |
| No rendering, with stealth | `cargo build --release -p obscura-cli --bins --no-default-features --features stealth` |

```bash
cargo build --release -p obscura-cli --bins --features render
# binary at ./target/release/obscura
```

- The first build compiles V8 from source: roughly 5 minutes and a few GB of
  disk. Incremental builds are seconds.
- Iterating on one crate? Scope it: `cargo build -p obscura-cli`.
- **Stealth** (`--features render,stealth`) retains rendering and adds the
  wreq/BoringSSL transport, browser-identity protections, and tracker blocklist.
  BoringSSL builds through CMake, so `cmake` must be installed. The rendering
  build uses rustls and needs neither CMake nor OpenSSL.
- If the vendored OpenSSL build hits an AVX-512 assembler error on your host,
  build with `OPENSSL_NO_VENDOR=1`.
- The build on this project's own record was compiled without
  the `render` feature, in the baseline's build form; see
  `UPGRADE-REPORT.md` for the record as it stands.

## Testing

Run tests with **`cargo nextest`, not `cargo test`**:

```bash
cargo nextest run --release --features render -p <crate>
cargo nextest run --release --features render --no-fail-fast
```

`cargo test` runs the whole test binary in one process, but the engine holds a
single V8 isolate per process, so the runtime tests fail under it. `nextest`
runs each test in its own process, which is the only supported way.

This build's gate is its own **ten-check battery** (`battery/`),
with the accessibility verification and the composition proof
under the Driver — PASS in both recorded runs, check 10's
nextest leg NOT RUN, named inside the PASS. The battery runs
within the Akashic Field tree; in this standalone layout it
does not start, as `README.md` states in the open. Upstream's
obstacle course (in the companion `obscura-benchmark`
repository) was not run on this build, and no claim here rests
on it.

For conversion changes, say which battery checks the change
touches and at what strength their evidence stands.

## Rendering changes

The native renderer is shared by every capture surface (CLI
`fetch --screenshot`, CDP screenshot/screencast/PDF, Puppeteer
and Playwright calls through CDP, MCP `browser_screenshot` and
`browser_pdf`). This is an independent engine, not Chromium, so
long-tail CSS, media, compositor behaviour, and platform font
rasterization can still differ. Fix the underlying layout or
paint rule instead of adding site-specific behaviour. The full
rendering-verification method stands in [AGENTS.md](AGENTS.md);
note that the render surface is **unverified in this build** —
the recorded build carries no `render` feature — so rendering
claims are stated at that strength here.

## Before you open a PR

1. `cargo nextest run --release --features render` passes for the crates you touched.
2. The full render-feature nextest command above passes.
3. `CARGO_INCREMENTAL=0 CARGO_BUILD_JOBS=2 cargo build --release -p obscura-cli --bins --features render` compiles clean.
4. **Performance is a hard constraint.** The engine is roughly 12x faster and uses
   about 6x less memory than headless Chrome on framework pages. Keep native
   Rust fast paths and add a JS fallback only for real spec edge cases. If your
   change could affect performance, benchmark old and new revisions interleaved
   with identical release builds, fixtures, networks, viewport, settle policy,
   and capture path. Report a distribution and memory use; the noise floor is
   about plus or minus 10%.
5. For shared or feature-gated changes, also build and test without the `render` feature.
6. For stealth changes, re-test with `--stealth`. A non-stealth binary does not
   exercise the `wreq` path.
7. For conversion changes, name the battery checks touched, as above.

Keep ops panic-safe: a panic in an op must degrade to a null result, never
unwind into V8's FFI frame. Do not remove the robustness guards described in
AGENTS.md (the V8 watchdog, the `tree.rs` reparenting guards, the CLI deadline).

Do not bulk-run `cargo fmt`. The tree is not rustfmt-clean, so a blanket format
produces a large unrelated diff. Match the surrounding style in the files you
edit. Comments should explain non-obvious "why", not restate the code.

## Commit messages

Keep them short and factual: what changed and why. A lightweight
`type(scope): summary` style matches the project's history:

```
fix(cdp): honor text selection on Backspace and typing

Backspace trimmed the last character and typing always appended, ignoring
any selection. Both now respect a non-collapsed selection.

Fixes #316.
```

- `type` is one of `fix`, `feat`, `docs`, `test`, `perf`, `chore`. The `scope`
  is optional and lowercase (for example `cdp`, `js`, `net`, `stealth`, `cli`, `field`).
- No em dashes. Use commas, periods, or restructure the sentence.
- No AI-generated filler ("This commit improves...", "As an AI...").
- Do not add `Co-Authored-By` lines or list yourself as a co-author.

## Pull requests

- All submissions are reviewed; the author merges after approval.
- Keep the diff small and readable. One logical change per PR. Split large
  contributions into several PRs.
- Reference the issue the PR closes, and say how you verified it (the test or
  repro that now passes).

## Reporting bugs

Open an issue with enough detail to reproduce:

- The version or commit, plus OS and architecture.
- The build configuration: render, render and stealth, no-render, or no-render
  and stealth.
- Whether the converted session path (`field/`) or the engine directly was running.
- A repro: a URL, an `--eval` snippet, or a short CDP sequence.
- What you expected and what actually happened.
- If it is a rendering or compatibility issue, whether headless Chrome behaves
  the same. Include the viewport, device-pixel ratio, scroll position, capture
  mode, screenshot clip or full-page setting, and PDF options where applicable.
  Anti-bot, CAPTCHA, and login walls block headless Chrome too from a datacenter
  IP, so those are not engine bugs.

Multi-statement `--eval` that starts with `const` returns `null` (V8 gives
`const` an empty completion value). Wrap repro snippets in an IIFE:
`(function(){ ...; return result; })()`.

**Security issues:** do not open a public issue. See [SECURITY.md](SECURITY.md)
for private reporting — to this project's author, not to the
upstream project.

## Scope and direction

FIELD OBSCURA's direction is the field layer: the session
resting at field addresses, the Driver's road in, the record
kept at the strength its evidence carries. The engine targets
web scraping and AI-agent automation. The stealth features are
privacy-first anti-fingerprinting: they present a normal,
consistent browser identity so ordinary automation is not singled out.
Contributions that add detection-evasion for abusive purposes are out of scope.
