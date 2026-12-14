[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Eine 128-Bit-Binärprogrammiersprache für KI-Agenten

**Pmd ist eine binäre Programmiersprache, die dafür entworfen wurde, dass KI-Agenten in ihr Software schreiben, verifizieren und ausführen.** Programme sind Graphen aus festen 16-Byte-Befehlsrahmen. Ein statischer Verifizierer prüft vor jeder Ausführung Struktur, Grenzen, Typen, Aufruflimits und Fähigkeitsrechte, und die symbolische Assemblerform (`.pds`) hält Programme für Menschen und Agenten gleichermaßen lesbar.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.28](https://img.shields.io/badge/Version-1.0.28-informational.svg)](./CHANGELOG.md)

## Versionsgeschichte

Aktuelle Version: **Pmd 1.0.28**. Alle Details in [CHANGELOG.md](./CHANGELOG.md).

| Version | Zusammenfassung |
|---|---|
| 1.0.28 | Cross-platform distribution: Windows x86_64 zip + macOS arm64/x86_64 tarballs in every release, Homebrew tap, Scoop bucket, install.ps1 with checksum verification, prepared winget/Chocolatey/AUR/Snap/nixpkgs manifests; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.27 | AI agent extensions: portable skill, Claude Code plugin + self-hosted marketplace, Codex plugin/skill, Cursor rules, VS Code extension (.vsix with LSP client + MCP provider), Gemini CLI extension, Cline rules; MCP tool annotations (read-only analysis vs destructive/open-world execution), pmd new scaffolds AGENTS.md + .mcp.json, MCP config samples fixed to command "pmd" + args ["mcp"]; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.26 | Correctness fixes: repair capability policy reads declared caps from the assembled program (cap whitespace variants cannot bypass --deny), native frame stack sized from declared call depth, MCP run keeps partial stdout, JSON -0 keeps its sign, arena seq_mod validation, suggest-only number-to-path/SQL conversions, packaged-asset audit; 293 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.25 | Repair-loop hardening measured on a 48-program broken-code corpus (oracle-judged, 54/54 with MCP parity); SQLite linked statically (vendored public-domain amalgamation 3.55.0) so cap db works in musl builds, AArch64 glibc asset, kv_store/repair_lab example apps, version-consistency audit gate; 285 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.24 | Application-hardening fixes and example applications: native x86_64 host-effect opcodes inside functions no longer segfault (segment stack alignment), interpreter stdout streams as lines print (survives runtime errors and FFI exit, ordered against FFI write), ZoneMap site detection no longer drops prunable sites after derived-vector filter-reduce, and examples/apps adds a REST+SQLite web app, CLI/JSON/FFI tools, and a data pipeline with independent acceptance suites; no new opcodes (116), binary format 1.2 unchanged, MCP still 22 tools, 279 tests. |
| 1.0.23 | Formal soundness verification: 21-opcode i64/bool core fragment with a typing-derivation proof object (`pmd-formal-proof/1`) re-derived by an independent checker (forged/resealed proofs rejected); theorem `core-soundness/1` — never stuck, completes or defined error within `(call_budget + 1) * frames` steps; `pmd formal`, MCP `formal`, certificate `formalEvidence`. Other 95 opcodes, native AOT, and host memory safety explicitly not covered; proof sketch, not a proof-assistant development. Full assessment of 100,000 frames about 92.7 ms, no run-time cost; MCP 22 tools, 273 tests, 116 opcodes, format 1.2. |
| 1.0.22 | Columnar execution: host typed-column engine over JSON/SQLite rows and arena buffers (f64/i64/bool/dictionary strings, validity bitmaps, zone-map block skipping, batched filter+aggregate, bit-identical sums, PMD_COLUMNAR=off row fallback; conversion cost and ~5-query break-even at 1M rows measured); MCP 21 tools, 265 tests, 116 opcodes, format 1.2. |
| 1.0.21 | ZoneMap block skipping (interpreter min/max metadata, generation-keyed, bit-identical, PMD_ZONEMAP=off); glibc dynamic Linux build + .deb Depends (musl dlopen limitation documented); empty-main AOT panic fix; MCP 20 tools, 258 tests, 116 opcodes, format 1.2. |
| 1.0.20 | Linear-Scan-Registerallokation (nativ x86_64): skalare Werte in r8–r11, Frame-Slot-Spill, Slot-Store-Eliminierung, `PMD_REGALLOC=off`-Fallback; AArch64 unverändert. Median des skalaren Kernels 11.19 → 10.25 ms (~8 %), Codegröße −2.3 % (2.000 Frames), Kompilierung +0.8 ms; Difftest 10.000 + 400 native. MCP 20 Tools, 251 Tests, 116 Opcodes, Format 1.2. |
| 1.0.19 | Erweiterte SIMD-Operator-Fusion (nativ x86_64): fusionierte Ketten bis drei f64-Binops, Filter-Reduce und Map-Reduce, eigenständiges AVX2 cmp/select; Fix der -0-Summe bei allen gefilterten Lanes. MCP 20 Tools, 246 Tests. |
| 1.0.18 | Versioniertes Speicher-Eigentum für `vec<f64>`-Puffer im Hauptcode (`own`/`own_snapshot`/`own_mutate`, Generation-Token); `pmd ownership` CLI + MCP `ownership`. MCP 20 Tools, 241 Tests. |
| 1.0.17 | Hardware-Schedule-Hints + automatisches Hardware-Tuning (`pmd autotune`, orakelverifizierte Kandidaten, Cache pro CPU). MCP 19 Tools, 229 Tests. |
| 1.0.16 | Differential Testing Engine (`pmd difftest`), Bounds-Belege in Beweis-Zertifikaten, opt-in Telemetry pro Instruktion. MCP 16 → 18 Tools, Tests 210 → 220. |
| 1.0.15 | Technical-Review-Release (PMD-001..013): Capability-Freigabe in repair, Verifier-Ablehnung außerhalb der Grenzen, typbewusstes repair, Zertifikat-Umfang/Manipulationsprüfung. |
| 1.0.12 / 1.0.11 | Performance-Optimierungen (dieselbe Sitzung: fib 5.14 → 3.57 ms, strings 10.41 → 6.32 ms, JSON 130.03 → 74.24 ms, kleine Arrays 7.34 → 1.75 ms); Agent-Harness (simuliert 50/50) und fairer Vector-Vergleich. |
| 1.0.7 | Windows-PE-/macOS-Mach-O-Backends für die Kern-Teilmenge (59 Opcodes), SQLite-Opcodes, WebSocket-Echo `/ws`, TLS-Terminierung in `pmd serve`; ISA 116 Opcodes, MCP 16 Tools. |
| | Vector-/JSON-/Kleinarray-Performance: AVX2-Dispatch mit SSE2-Fallback, fusionierte Reduce-Kette; 11-Sprachen-Benchmark-Rekord. |
| 1.0.5 | 11-Sprachen-Benchmarks mit HTTP-Vergleich gegen Go `net/http`, gemessene Performance-Korrekturen. |
| 1.0.4 | Beweis-Zertifikate (`pmd certify`/`verify-cert`, keine kryptografische Signatur) und deterministisches Record/Replay. |
| 1.0.3 | Analyse-Tools für Agenten (`repair`/`audit`/`diff`/`budget`, führen das analysierte Programm nie aus); MCP 12 Tools, strukturierte Diagnosen, llms/AGENTS. |

[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Funktionen

- 116 Opcodes, ein einheitliches festes Rahmenformat (`.pd`, Binärformat Version 1.2), Verifizierung vor der Ausführung
- Nativer AOT-Compiler mit vollständiger Abdeckung für Linux x86_64 und AArch64, SIMD-Vektorcode
- Pmd Web: HTTP/1.1-Server, dessen Handler in Pmd selbst geschrieben werden
- AWS-Lambda-Custom-Runtime, Paketmanager, MCP- und LSP-Server, Formatierer und Rahmen-Debugger
- Keine externen Crates; zum Bauen genügt Cargo

**Benchmarks und KI-Unterstützung:** dieselben Workloads in 11 Sprachen gemessen (Pmd Interpreter/nativ, Rust, Go, C, C++, Java, Zig, Node, Deno, Bun, Python; best of 5 inklusive Startzeit, Startzeile best of 20, Ausgaben auf Gleichheit geprüft; Methode, Tabellen und Grenzen vollständig in `benchmarks/RESULTS.md`, reproduzierbar mit `python3 benchmarks/bench.py`). Diese Messung lief auf einem anderen, stärker ausgelasteten geteilten Host (AMD EPYC 9D64) als die Aufzeichnung, daher sind absolute Zahlen zwischen Releases nicht direkt vergleichbar; `benchmarks/RESULTS.md` enthält auch Vorher/Nachher-Messungen derselben Sitzung. Unterschiede unter ~20% sind Gleichstand. Pmd nativ ist am schnellsten bei Vektor (7.5 ms), Start (0.6 ms) und Array-Scan (1.3 ms) und gleichauf mit Zig bei Datei schreiben+lesen (93.6 gegenüber 94.0 ms); fib (8.0 ms) verliert gegen C/C++/Zig/Rust/Go und schlägt Bun/Java/Node/Deno/Python; Strings (18.8 ms) verlieren gegen Go/C/Zig/Bun und schlagen Rust/C++/Java/Node/Deno/Python; JSON (201.5 ms) schlägt Go/Zig/Java/Node/Deno/Python und verliert gegen Bun sowie die handgeschriebenen Rust-/C-/C++-Parser (nicht gleichwertig — siehe RESULTS.md); Arrays (7.1 ms) verlieren gegen Rust/Go/C/Zig. HTTP über eine keep-alive-Verbindung: Pmd `/api/hello` 4964 req/s gegenüber Go `net/http` 4893 (`/health` 5790 gegenüber 4996, `/` 3713 gegenüber 4649). Der Verifier prüfte ein Programm mit 100k Frames in 171.4 ms. Der MCP-Server bietet **21 Tools** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`, `columnar`, `formal`) mit strukturierter Diagnose (stabiler Fehlercode, Frame-/Zeilenposition, Korrekturhinweis) plus `llms.txt`, `llms-full.txt`, `AGENTS.md` und lauffähige `examples/agent/`-Programme für KI-Agenten.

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


## Installation

Laden Sie Pmd 1.0.28 von den [GitHub Releases](https://github.com/PMD-Lang/pmd/releases) herunter: Tarballs für Linux x86_64 und AArch64 oder das Debian-Paket, prüfbar über `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

Die aktuelle stabile Version ist 1.0.28. Die vollständige Spezifikation steht in [SPEC.md](SPEC.md) (Englisch); diese Seite ist eine Zusammenfassung.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
