# AGENTS.md — FIELD OBSCURA

Guidance for AI coding agents and contributors working in the
FIELD OBSCURA repository. This is the non-obvious stuff you
can't infer from the code; read it before building, testing, or
changing anything.

FIELD OBSCURA is the Obscura headless browser engine, converted
onto field layer v2: what a session rests — snapshots, cookies,
session state — rests at addresses in the field store, and the
session holds addressing only. The engine (in `crates/`) is the
upstream Obscura authors' work, as delivered at commit
`59584379b2`, unmodified by the conversion, and credited to
them — credit only (see `NOTICE.md`). The conversion is the
`field/` layer: the field session, the field store seating, the
Driver link. Conversion work happens in `field/`, `battery/`,
and this project's documents; the engine's sources are not the
conversion's to edit. This project stands under one license,
the Dual License at `LICENSE`.

The engine runs real JavaScript through V8 (`deno_core`), keeps
a real DOM tree, owns its layout and paint pipeline, speaks the
Chrome DevTools Protocol, and is a drop-in replacement for
headless Chrome with Puppeteer and Playwright. Rendering and
stealth are both first-class capabilities. It targets web
scraping and AI-agent automation.

## Build

```bash
CARGO_INCREMENTAL=0 CARGO_BUILD_JOBS=2 cargo build --release -p obscura-cli --bins --features render

# Rendering and stealth
CARGO_INCREMENTAL=0 CARGO_BUILD_JOBS=2 cargo build --release -p obscura-cli --bins --features render,stealth

# No rendering, with rustls or stealth
CARGO_INCREMENTAL=0 CARGO_BUILD_JOBS=2 cargo build --release -p obscura-cli --bins --no-default-features
CARGO_INCREMENTAL=0 CARGO_BUILD_JOBS=2 cargo build --release -p obscura-cli --bins --no-default-features --features stealth
```

- The first build compiles V8 from source: ~5 minutes and a few GB of disk.
  Incremental builds are seconds.
- **Iterating on one crate? Scope it:** `cargo build -p obscura-cli`. A bare
  `cargo build` can re-link the whole workspace; the V8 compile is the cost, so
  avoid touching it when you don't need to.
- **Stealth:** `--features render,stealth` retains the complete rendering
  surface and adds the wreq/BoringSSL transport, fingerprint protections, and
  tracker blocklist. BoringSSL builds through CMake, so `cmake` must be
  installed. The rendering build uses rustls and needs neither CMake nor OpenSSL.
- If the vendored OpenSSL build hits an AVX-512 assembler error on your host,
  build with `OPENSSL_NO_VENDOR=1`.
- **The build on this project's record** was compiled without
  the `render` feature, in the baseline's own build form
  (`cargo build --release`, offline): the render feature's
  dependency was not on the build box and fetching it was
  outside the run's terms. The record is stated at that strength
  in `UPGRADE-REPORT.md`; do not describe the render build as
  built or verified here.

## Test

Run tests with **`cargo nextest`, not `cargo test`**:

```bash
cargo nextest run --release --features render -p <crate>
cargo nextest run --release --features render --no-fail-fast
```

`cargo test` runs the whole test binary in one process, but the engine holds a
single V8 isolate per process, so the runtime tests fail under it. `nextest`
runs each test in its own process, which is the only supported way.

**This build's gate is its own ten-check battery** (`battery/`),
with the accessibility verification and the composition proof
under the Driver: ten checks, PASS in both recorded runs, with
check 10's nextest leg NOT RUN stated inside it (cargo-nextest
is not installed on the build box). The battery runs within the
Akashic Field tree, at the relative depth the Driver link
resolves the Stage 8 Driver substrate from; in this standalone
layout it does not start, and that is stated in the open in
`README.md` rather than repaired around.

Upstream's authoritative behavioural gate is the **obstacle
course** in the companion repo `obscura-benchmark` (33
capability + speed stages):

```bash
OBSCURA_BIN=./target/release/obscura python3 obstacle-course/run.py --runs 1 --warmup 0
```

It serves local fixtures, so it is deterministic and offline.
**It was not run on this build** and no claim in this tree
rests on it. WPT conformance and the real-world render corpus
also live in that repo; report WPT as subtest pass %, not
whole-file pass.

## Before you finish

For any code change:

1. Run focused release-mode nextest coverage for the crates and repro involved.
2. Run `cargo nextest run --release --features render --no-fail-fast`.
3. Run the exact release build shown above.
4. For conversion changes, the ten-check battery's standing is
   the record that matters: say which checks a change touches
   and at what strength their evidence stands. Do not upgrade a
   grade the record does not carry.
5. For render changes, run deterministic fixtures and broad top/bottom real-site
   captures using the methodology below.
6. For stealth changes, re-test with `--stealth` (a non-stealth binary won't
   exercise the `wreq` path).

Do not bulk-run `cargo fmt`: the tree is not rustfmt-clean, so a blanket format
produces a huge unrelated diff. Match the surrounding style in the files you
edit instead.

## Architecture

- **obscura-cli** — CLI: `fetch` (`--dump assets|html|text|links|markdown|original|cookies`, `--eval <JS>`, `--screenshot <PNG>`), `serve` (CDP server), `scrape`, `mcp`. `--proxy`, `--stealth`, and `--allow-private-network` are global flags: valid before or after the subcommand and applied to `fetch`, `serve`, `scrape`, and `mcp` (a `scrape` run forwards `--stealth` to each worker via `OBSCURA_STEALTH`).
- **obscura-cdp** — Chrome DevTools Protocol server (WebSocket). Managed page
  sessions use `"{targetId}-session"`; explicit flattened attachments receive
  distinct session ids so Playwright and Puppeteer can open raw page sessions.
- **obscura-js** — V8/`deno_core` runtime. `js/bootstrap.js` is the DOM/browser shim; `src/ops.rs` bridges JS to Rust DOM ops; `src/runtime.rs` owns the isolate and the per-page `ObscuraState`.
- **obscura-dom** — DOM tree (`src/tree.rs`).
- **obscura-net** — HTTP client (`client.rs`), stealth client (`wreq_client.rs`), cookie jar, robots cache, tracker blocklist.
- **obscura-browser** — the `Page` type, navigation, JS evaluation.
- **obscura-render** — selector cascade, computed style, retained layout,
  scrolling, text shaping, images/SVG/canvas, and CPU-backed paint. The
  `render` feature powers geometry, screenshots, CDP screencasting, and PDF.
- **obscura-webgl** — opt-in Linux WebGL 1 helper. `native-webgl` compiles the
  binding; context creation starts the sandboxed helper only when
  `OBSCURA_WEBGL_ENABLE=1` and the helper and runtime paths are configured.
- **obscura-mcp** — stateful MCP automation tools. Render builds expose
  `browser_screenshot` and `browser_pdf`; streaming screencasts remain CDP-only.
- **obscura** — embeddable Rust library API (git dependency; builds V8 locally, not on crates.io). Public request-interception API on `Page`: `add_preload_script`, `enable_interception` (channel of `InterceptedRequest`, resolved with `InterceptResolution::{Continue, Fulfill, Fail}`), and passive `on_request` / `on_response`. `op_fetch_url` invokes these for JS `fetch()`/XHR, so when touching it keep a `Continue` URL rewrite behind `validate_fetch_url` (the SSRF gate, same as redirects).
- **field/** — the conversion, this project's own layer: `field_layer.py`
  (field layer v2, byte-identical to the canonical layer, never edited),
  `field_session.py` (the Field Session: payloads rested and recalled by
  field address), `ax.py` (the snapshot surfaces), `cdp.py` (the CDP
  client), `driver_link.py` (the Driver link to the Stage 8 Driver
  substrate, which lives outside this tree and is used unmodified).

## Conventions

- **Performance is a hard constraint** (the engine is ~12x faster and uses ~6x less
  memory than headless Chrome on framework pages). Keep native Rust fast paths;
  add a JS fallback only for real spec edge cases. Benchmark old and new
  revisions interleaved with the same release build, page, network, viewport,
  settle policy, and capture path. Report distributions and resource use; the
  noise floor is about plus or minus 10%.
- **Keep ops panic-safe.** `op_dom` is wrapped in `catch_unwind` so a DOM-op
  panic returns null instead of aborting the process inside V8's FFI frame. New
  ops must not unwind into V8.
- **Commits/PRs/comments:** short and factual, no em dashes, no AI filler.

## Rendering verification

Use deterministic fixtures before real sites. Put generated output in a
disposable directory outside the repository:

```bash
RUN_ROOT="$(mktemp -d)"
OBSCURA_BIN=./target/release/obscura render-repros/run.sh "$RUN_ROOT/fixtures"
OBSCURA_BIN=./target/release/obscura render-repros/representative-suite/run.sh "$RUN_ROOT/top"
OBSCURA_BIN=./target/release/obscura render-repros/representative-suite/run.sh "$RUN_ROOT/bottom" bottom
```

The harness accepts `BASELINE_BIN` or `CHROMIUM_BIN` for paired output. A
latency-only run may use `SUITE_MODE=latency SETTLE_MS=0`, but zero settle is
not valid fidelity evidence.

Compare the same viewport, device scale, identity, network inputs, settle
policy, scroll position, animation time, and capture boundary. First confirm
both navigations succeeded and both images are nonblank. Then inspect missing
resources, geometry, text flow, structural edges, clipping, fixed/sticky
behavior, and a reduced fixture. Pixel-distance metrics are useful regression
tripwires, not standalone correctness verdicts. Never add hostname-specific
layout, style, or resource behavior.

`render-repros/**` is the tracked public evidence harness. Git-ignored internal
handover notes are private working material: do not edit them, link them from
public documentation, stage them, or commit them. Do not commit generated
screenshots or reports.

## Gotchas

- **DOM mutation arg order:** `insertBefore` / `replaceChild` in `bootstrap.js`
  pass reference-node vs parent nid in a way that's easy to break. If you touch
  mutation methods, verify `before()`, `after()`, `replaceWith()`, and
  `replaceChild()` on connected elements.
- **Multi-statement `--eval` starting with `const` returns `null`** (V8 gives
  `const` an empty completion value). Wrap snippets in an IIFE:
  `(function(){ ...; return result; })()`.
- **`canAccessOpener` must be in every `TargetInfo` payload**, or strict CDP
  clients (chromiumoxide) panic.
- **The DOM reparenting guards in `tree.rs` are load-bearing.** `append_child` /
  `insert_before` reject cycles (inserting an ancestor of the target is a no-op).
  A cyclic reparent used to make `descendants()` loop forever and hang the
  engine on real sites, uninterruptible by tokio or the watchdog. Keep the
  guards and the `descendants()` length cap.
- **SSRF:** loopback / RFC1918 / link-local fetches are blocked by default. Use
  `--allow-private-network` (or `OBSCURA_ALLOW_PRIVATE_NETWORK=1`) for local
  testing.
- **The dormant persistence path:** the engine's `--storage-dir` profile
  persistence stands in the engine, never engaged by the conversion — the
  Field Session launches the engine with no `--storage-dir`. Do not wire
  the converted session path to it; where anything rests is the field
  layer's decision, not the engine's.

## Robustness invariants (do not remove)

One page must never hang or crash a worker:

- The V8 termination watchdog (`arm_watchdog` / `disarm_watchdog` in
  `runtime.rs`) terminates the isolate from a separate thread, because
  `tokio::time::timeout` only cancels at await points and synchronous V8 work
  runs unbounded.
- The CLI applies a process-level hard deadline as an absolute backstop.
- `panic = "unwind"` is pinned in the release profile so `catch_unwind` works.

## Stealth

The stealth features (the `wreq` client, fingerprint and browser-identity
adjustments) are privacy-first anti-fingerprinting: they present a normal,
consistent browser fingerprint (user agent, timezone, navigator properties, and
similar surfaces) so ordinary automation traffic is not singled out. They
contain no bot or automation-abuse payload.

## Proxies

Route the engine through a proxy with the global `--proxy` flag, with your
own credentials and your own provider:

```bash
obscura --proxy http://USER:PASS@proxy.example.com:8080 fetch https://example.com --dump text
obscura --proxy socks5://USER:PASS@proxy.example.com:1080 scrape url1 url2 --concurrency 25
```

This project recommends no proxy provider and carries no
provider's advertisement.
