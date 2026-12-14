[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Een 128-bits binaire programmeertaal voor AI-agenten

**Pmd is een binaire programmeertaal die is ontworpen zodat AI-agenten er software in schrijven, verifiëren en uitvoeren.** Programma's zijn grafen van vaste instructieframes van 16 bytes. Een statische verificator controleert vóór uitvoering de structuur, grenzen, typen, aanroeplimieten en capaciteitsrechten, en de symbolische assemblervorm (`.pds`) houdt programma's leesbaar voor mensen en agenten.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.28](https://img.shields.io/badge/Version-1.0.28-informational.svg)](./CHANGELOG.md)

## Versiegeschiedenis

Huidige release: **Pmd 1.0.28**. Alle details in [CHANGELOG.md](./CHANGELOG.md).

| Versie | Samenvatting |
|---|---|
| 1.0.28 | Cross-platform distribution: Windows x86_64 zip + macOS arm64/x86_64 tarballs in every release, Homebrew tap, Scoop bucket, install.ps1 with checksum verification, prepared winget/Chocolatey/AUR/Snap/nixpkgs manifests; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.27 | AI agent extensions: portable skill, Claude Code plugin + self-hosted marketplace, Codex plugin/skill, Cursor rules, VS Code extension (.vsix with LSP client + MCP provider), Gemini CLI extension, Cline rules; MCP tool annotations (read-only analysis vs destructive/open-world execution), pmd new scaffolds AGENTS.md + .mcp.json, MCP config samples fixed to command "pmd" + args ["mcp"]; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.26 | Correctness fixes: repair capability policy reads declared caps from the assembled program (cap whitespace variants cannot bypass --deny), native frame stack sized from declared call depth, MCP run keeps partial stdout, JSON -0 keeps its sign, arena seq_mod validation, suggest-only number-to-path/SQL conversions, packaged-asset audit; 293 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.25 | Repair-loop hardening measured on a 48-program broken-code corpus (oracle-judged, 54/54 with MCP parity); SQLite linked statically (vendored public-domain amalgamation 3.55.0) so cap db works in musl builds, AArch64 glibc asset, kv_store/repair_lab example apps, version-consistency audit gate; 285 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.24 | Application-hardening fixes and example applications: native x86_64 host-effect opcodes inside functions no longer segfault (segment stack alignment), interpreter stdout streams as lines print (survives runtime errors and FFI exit, ordered against FFI write), ZoneMap site detection no longer drops prunable sites after derived-vector filter-reduce, and examples/apps adds a REST+SQLite web app, CLI/JSON/FFI tools, and a data pipeline with independent acceptance suites; no new opcodes (116), binary format 1.2 unchanged, MCP still 22 tools, 279 tests. |
| 1.0.23 | Formal soundness verification: 21-opcode i64/bool core fragment with a typing-derivation proof object (`pmd-formal-proof/1`) re-derived by an independent checker (forged/resealed proofs rejected); theorem `core-soundness/1` — never stuck, completes or defined error within `(call_budget + 1) * frames` steps; `pmd formal`, MCP `formal`, certificate `formalEvidence`. Other 95 opcodes, native AOT, and host memory safety explicitly not covered; proof sketch, not a proof-assistant development. Full assessment of 100,000 frames about 92.7 ms, no run-time cost; MCP 22 tools, 273 tests, 116 opcodes, format 1.2. |
| 1.0.22 | Columnar execution: host typed-column engine over JSON/SQLite rows and arena buffers (f64/i64/bool/dictionary strings, validity bitmaps, zone-map block skipping, batched filter+aggregate, bit-identical sums, PMD_COLUMNAR=off row fallback; conversion cost and ~5-query break-even at 1M rows measured); MCP 21 tools, 265 tests, 116 opcodes, format 1.2. |
| 1.0.21 | ZoneMap block skipping (interpreter min/max metadata, generation-keyed, bit-identical, PMD_ZONEMAP=off); glibc dynamic Linux build + .deb Depends (musl dlopen limitation documented); empty-main AOT panic fix; MCP 20 tools, 258 tests, 116 opcodes, format 1.2. |
| 1.0.20 | Linear-scan registerallocatie (native x86_64): scalaire waarden in r8–r11, frame-slot-spill, slot-store-eliminatie, `PMD_REGALLOC=off`-fallback; AArch64 ongewijzigd. Mediaan van de scalaire kernel 11.19 → 10.25 ms (~8 %), codegrootte −2.3 % (2.000 frames), compilatie +0.8 ms; difftest 10.000 + 400 native. MCP 20 tools, 251 tests, 116 opcodes, formaat 1.2. |
| 1.0.19 | Uitgebreide SIMD-operatorfusie (native x86_64): gefuseerde ketens tot drie f64-binops, filter-reduce en map-reduce, zelfstandige AVX2 cmp/select; fix van de -0-som als alle lanes gefilterd zijn. MCP 20 tools, 246 tests. |
| 1.0.18 | Geversioneerd geheugeneigendom voor `vec<f64>`-buffers in hoofdcode (`own`/`own_snapshot`/`own_mutate`, generation tokens); `pmd ownership` CLI + MCP `ownership`. MCP 20 tools, 241 tests. |
| 1.0.17 | Hardware schedule-hints + automatische hardware-tuning (`pmd autotune`, orakel-geverifieerde kandidaten, cache per CPU). MCP 19 tools, 229 tests. |
| 1.0.16 | Differential Testing Engine (`pmd difftest`), bounds-bewijs in bewijscertificaten, opt-in telemetry per instructie. MCP 16 → 18 tools, tests 210 → 220. |
| 1.0.15 | Technical-review-release (PMD-001..013): capability-goedkeuring in repair, verifier-afwijzing buiten grenzen, typebewuste repair, certificaat-scope/manipulatiecontroles. |
| 1.0.12 / 1.0.11 | Prestatie-optimalisaties (dezelfde sessie: fib 5.14 → 3.57 ms, strings 10.41 → 6.32 ms, JSON 130.03 → 74.24 ms, kleine arrays 7.34 → 1.75 ms); agent harness (gesimuleerd 50/50) en eerlijke vectorvergelijking. |
| 1.0.7 | Windows PE-/macOS Mach-O-backends voor de kernsubset (59 opcodes), SQLite-opcodes, WebSocket-echo `/ws`, TLS-terminatie in `pmd serve`; ISA 116 opcodes, MCP 16 tools. |
| | Vector-/JSON-/kleine-array-prestaties: AVX2-dispatch met SSE2-fallback, gefuseerde reduce-keten; 11-talen benchmarkrecord. |
| 1.0.5 | 11-talen benchmarks met HTTP-vergelijking tegen Go `net/http`, gemeten prestatiecorrecties. |
| 1.0.4 | Bewijscertificaten (`pmd certify`/`verify-cert`, geen cryptografische handtekening) en deterministische record/replay. |
| 1.0.3 | Analysetools voor agents (`repair`/`audit`/`diff`/`budget`, voeren het geanalyseerde programma nooit uit); MCP 12 tools, gestructureerde diagnostiek, llms/AGENTS. |

[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Functies

- 116 opcodes, één vast frameformaat (`.pd`, binair formaat versie 1.2), verificatie vóór uitvoering
- Native AOT-compiler met volledige dekking voor Linux x86_64 en AArch64, SIMD-vectorcode
- Pmd Web: HTTP/1.1-server waarvan de handlers in Pmd zelf worden geschreven
- AWS Lambda custom runtime, pakketbeheerder, MCP- en LSP-servers, formatter en frame-debugger
- Geen externe crates; bouwen kan met alleen Cargo

**Benchmarks en AI-ondersteuning:** dezelfde workloads gemeten in 11 talen (Pmd interpreter/native, Rust, Go, C, C++, Java, Zig, Node, Deno, Bun, Python; best of 5 inclusief opstart, opstartrij best of 20, outputs op gelijkheid gecontroleerd; methode, tabellen en grenzen volledig in `benchmarks/RESULTS.md`, reproduceerbaar met `python3 benchmarks/bench.py`). Deze meting draaide op een andere, drukkere gedeelde host (AMD EPYC 9D64) dan de registratie, dus absolute cijfers zijn niet direct vergelijkbaar tussen releases; `benchmarks/RESULTS.md` bevat ook voor/na-metingen uit dezelfde sessie. Verschillen onder ~20% zijn gelijkstand. Pmd native is het snelst bij vector (7.5 ms), opstart (0.6 ms) en array-scan (1.3 ms), en gelijk met Zig bij bestand schrijven+lezen (93.6 tegenover 94.0 ms); fib (8.0 ms) verliest van C/C++/Zig/Rust/Go en wint van Bun/Java/Node/Deno/Python; strings (18.8 ms) verliezen van Go/C/Zig/Bun en winnen van Rust/C++/Java/Node/Deno/Python; JSON (201.5 ms) wint van Go/Zig/Java/Node/Deno/Python en verliest van Bun en de handgeschreven Rust-/C-/C++-parsers (niet vergelijkbaar — zie RESULTS.md); arrays (7.1 ms) verliezen van Rust/Go/C/Zig. HTTP over één keep-alive-verbinding: Pmd `/api/hello` 4964 req/s tegenover Go `net/http` 4893 (`/health` 5790 tegenover 4996, `/` 3713 tegenover 4649). De verifier controleerde een programma van 100k frames in 171.4 ms. De MCP-server biedt **22 tools** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`, `columnar`, `formal`) met gestructureerde diagnostiek (stabiele foutcode, frame-/regelpositie, correctiehint), plus `llms.txt`, `llms-full.txt`, `AGENTS.md` en uitvoerbare `examples/agent/`-programma's voor AI-agenten.

| Workload | Pmd interp | Pmd native | Rust -O | Go | C -O2 | C++ -O2 | Java | Zig | Node | Deno | Bun | Python |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| fib(27) | 548.4 | 8.0 | 3.1 | 5.4 | 2.1 | 2.1 | 57.0 | 2.2 | 115.9 | 49.5 | 18.3 | 77.4 |
| strings x200k | 105.8 | 18.8 | 31.5 | 10.4 | 8.8 | 19.8 | 127.5 | 10.0 | 133.1 | 52.1 | 17.3 | 138.1 |
| json x200k | 294.1 | 201.5 | 77.9 | 1271.4 | 93.9 | 111.1 | 379.9 | 1197.1 | 351.1 | 211.1 | 115.9 | 1542.1 |
| vector 1M f64 x10 | 229.1 | 7.5 | 14.9 | 28.2 | 23.9 | 28.6 | 119.6 | 13.0 | 148.0 | 71.4 | 37.5 | 1726.2 |
| arrays create/set/get x200k | 79.5 | 7.1 | 2.5 | 5.8 | 5.3 | 9.1 | 79.3 | 3.7 | 139.8 | 61.1 | 31.5 | 108.8 |
| arrays scan x100k | 21.9 | 1.3 | 2.1 | 4.5 | 2.4 | 3.9 | 51.1 | 2.2 | 111.0 | 36.2 | 12.7 | 49.3 |
| file write+read 44B x2000 | 111.5 | 93.6 | 101.2 | 141.3 | 106.5 | 100.6 | 231.1 | 94.0 | 217.3 | 149.3 | 97.6 | 197.0 |
| startup | 2.7 | 0.6 | 2.0 | 3.6 | 1.5 | 1.5 | 47.2 | 1.3 | 110.2 | 30.9 | 9.6 | 33.3 |


## Installatie

Download Pmd 1.0.28 van [GitHub Releases](https://github.com/PMD-Lang/pmd/releases): tarballs voor Linux x86_64 en AArch64 of het Debian-pakket, te verifiëren met `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

De huidige stabiele versie is 1.0.28. De volledige specificatie staat in [SPEC.md](SPEC.md) (Engels); deze pagina is een samenvatting.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
