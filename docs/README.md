# FIELD OBSCURA — engine documentation

These documents travelled with the Obscura engine as delivered
and are carried in this repository, framed for FIELD OBSCURA.
They describe the engine the conversion carries — its CLI, its
CDP surface, its guides — as the machine stands in `crates/`,
unmodified by the conversion. The conversion's own operation —
the field session, the field store seating, the Driver link —
is documented in [`OPERATORS-MANUAL.md`](../OPERATORS-MANUAL.md)
and [`FIELD-OBSCURA.md`](../FIELD-OBSCURA.md), and the project's
front door is [`README.md`](../README.md).

The engine — its DOM, its V8 runtime, its CDP server, its
accessibility surface — is the upstream Obscura authors' work,
credited to them, credit only (see [`NOTICE.md`](../NOTICE.md)).
Where a guide names the upstream project's own releases,
images, or repositories, those are the upstream project's
distribution points for the unconverted engine, named as
provenance; FIELD OBSCURA itself is built from this tree (see
[Build from source](Build-from-source.md)).

The engine runs JavaScript through V8 and provides a Chrome
DevTools Protocol endpoint for Puppeteer and Playwright.
Rendering and stealth are both first-class capabilities of the
engine; note that the build on this project's record was
compiled without the `render` feature, so the render surface
carries no verified claim in this build — the standing is
stated in [`README.md`](../README.md) and
[`SECURITY.md`](../SECURITY.md).

## Quickstart

- [Installation](Installation.md)
- [Your first fetch](Your-first-fetch.md)
- [Extract data](Extract-data.md)
- [Connect Puppeteer or Playwright](Connect-Puppeteer-or-Playwright.md)

## Guides

- [Build from source](Build-from-source.md)
- [WebGL 1 preview (Linux x86-64)](WebGL-preview.md)
- [Configure stealth and proxies](Configure-stealth-and-proxies.md)
- [Markdown extraction](Markdown-extraction.md)
- [Use with Puppeteer](Use-with-Puppeteer.md)
- [Use with Playwright](Use-with-Playwright.md)
- [Use the MCP server](Use-the-MCP-server.md)
- [Watch agent sessions live](Watch-agent-sessions-live.md)
- [Use as a Rust library](Use-as-a-Rust-library.md)
- [Persist cookies and storage](Persist-cookies-and-storage.md)
- [Intercept and modify requests](Intercept-and-modify-requests.md)
- [Run in production at scale](Run-in-production-at-scale.md)

## Reference

- [CLI reference](CLI-reference.md)
- [CDP media reference](CDP-media.md)
- [Environment variables](Environment-variables.md)

## Contributing

- [Architecture overview](Architecture-overview.md)
- [Adding a CDP method or Web API](Adding-a-CDP-method-or-Web-API.md)
- [Testing and debugging](Testing-and-debugging.md)

## Links

- This repository: https://github.com/pluscoder30-cpu/field_obscura
- The upstream engine project, credited: https://github.com/h4ckf0r0day/obscura

License: the Dual License — see [`LICENSE`](../LICENSE).
