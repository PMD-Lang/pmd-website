[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Un linguaggio di programmazione binario a 128 bit per agenti IA

**Pmd è un linguaggio di programmazione binario progettato perché gli agenti IA lo scrivano, lo verifichino e lo eseguano.** I programmi sono grafi di frame di istruzioni fissi da 16 byte. Un verificatore statico controlla struttura, limiti, tipi, limiti di chiamata e permessi di capacità prima dell'esecuzione, e la forma assembler simbolica (`.pds`) mantiene i programmi leggibili per umani e agenti.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.28](https://img.shields.io/badge/Version-1.0.28-informational.svg)](./CHANGELOG.md)

## Cronologia delle versioni

Versione attuale: **Pmd 1.0.28**. Dettagli completi in [CHANGELOG.md](./CHANGELOG.md).

| Versione | Riepilogo |
|---|---|
| 1.0.28 | Cross-platform distribution: Windows x86_64 zip + macOS arm64/x86_64 tarballs in every release, Homebrew tap, Scoop bucket, install.ps1 with checksum verification, prepared winget/Chocolatey/AUR/Snap/nixpkgs manifests; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.27 | AI agent extensions: portable skill, Claude Code plugin + self-hosted marketplace, Codex plugin/skill, Cursor rules, VS Code extension (.vsix with LSP client + MCP provider), Gemini CLI extension, Cline rules; MCP tool annotations (read-only analysis vs destructive/open-world execution), pmd new scaffolds AGENTS.md + .mcp.json, MCP config samples fixed to command "pmd" + args ["mcp"]; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.26 | Correctness fixes: repair capability policy reads declared caps from the assembled program (cap whitespace variants cannot bypass --deny), native frame stack sized from declared call depth, MCP run keeps partial stdout, JSON -0 keeps its sign, arena seq_mod validation, suggest-only number-to-path/SQL conversions, packaged-asset audit; 293 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.25 | Repair-loop hardening measured on a 48-program broken-code corpus (oracle-judged, 54/54 with MCP parity); SQLite linked statically (vendored public-domain amalgamation 3.55.0) so cap db works in musl builds, AArch64 glibc asset, kv_store/repair_lab example apps, version-consistency audit gate; 285 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.24 | Application-hardening fixes and example applications: native x86_64 host-effect opcodes inside functions no longer segfault (segment stack alignment), interpreter stdout streams as lines print (survives runtime errors and FFI exit, ordered against FFI write), ZoneMap site detection no longer drops prunable sites after derived-vector filter-reduce, and examples/apps adds a REST+SQLite web app, CLI/JSON/FFI tools, and a data pipeline with independent acceptance suites; no new opcodes (116), binary format 1.2 unchanged, MCP still 22 tools, 301 tests. |
| 1.0.23 | Formal soundness verification: 21-opcode i64/bool core fragment with a typing-derivation proof object (`pmd-formal-proof/1`) re-derived by an independent checker (forged/resealed proofs rejected); theorem `core-soundness/1` — never stuck, completes or defined error within `(call_budget + 1) * frames` steps; `pmd formal`, MCP `formal`, certificate `formalEvidence`. Other 95 opcodes, native AOT, and host memory safety explicitly not covered; proof sketch, not a proof-assistant development. Full assessment of 100,000 frames about 92.7 ms, no run-time cost; MCP 22 tools, 273 tests, 116 opcodes, format 1.2. |
| 1.0.22 | Columnar execution: host typed-column engine over JSON/SQLite rows and arena buffers (f64/i64/bool/dictionary strings, validity bitmaps, zone-map block skipping, batched filter+aggregate, bit-identical sums, PMD_COLUMNAR=off row fallback; conversion cost and ~5-query break-even at 1M rows measured); MCP 21 tools, 265 tests, 116 opcodes, format 1.2. |
| 1.0.21 | ZoneMap block skipping (interpreter min/max metadata, generation-keyed, bit-identical, PMD_ZONEMAP=off); glibc dynamic Linux build + .deb Depends (musl dlopen limitation documented); empty-main AOT panic fix; MCP 20 tools, 258 tests, 116 opcodes, format 1.2. |
| 1.0.20 | Allocazione di registri linear-scan (x86_64 nativo): valori scalari in r8–r11, trabocco in frame slot, eliminazione delle scritture di slot, fallback `PMD_REGALLOC=off`; AArch64 invariato. Mediana del kernel scalare 11.19 → 10.25 ms (~8 %), dimensione del codice −2.3 % (2.000 frame), compilazione +0.8 ms; difftest 10.000 + 400 nativi. MCP 20 strumenti, 251 test, 116 opcode, formato 1.2. |
| 1.0.19 | Fusione di operatori SIMD espansa (x86_64 nativo): catene fuse fino a tre binop f64, filter-reduce e map-reduce, AVX2 autonomo cmp/select; correzione della somma -0 con tutte le corsie filtrate. MCP 20 strumenti, 246 test. |
| 1.0.18 | Proprietà della memoria versionata per buffer `vec<f64>` nel codice principale (`own`/`own_snapshot`/`own_mutate`, token di generazione); CLI `pmd ownership` + MCP `ownership`. MCP 20 strumenti, 241 test. |
| 1.0.17 | Suggerimenti di scheduling hardware + tuning hardware automatico (`pmd autotune`, candidati verificati da oracolo, cache per CPU). MCP 19 strumenti, 229 test. |
| 1.0.16 | Differential Testing Engine (`pmd difftest`), evidenza bounds nei certificati di prova, telemetria per istruzione opt-in. MCP 16 → 18 strumenti, test 210 → 220. |
| 1.0.15 | Release da revisione tecnica (PMD-001..013): approvazione capability in repair, rifiuto del verifier fuori dai limiti, repair con tipi, controlli di ambito/manomissione dei certificati. |
| 1.0.12 / 1.0.11 | Ottimizzazioni delle prestazioni (stessa sessione: fib 5.14 → 3.57 ms, strings 10.41 → 6.32 ms, JSON 130.03 → 74.24 ms, array piccoli 7.34 → 1.75 ms); agent harness (simulato 50/50) e confronto vector equo. |
| 1.0.7 | Backend Windows PE / macOS Mach-O per il sottoinsieme core (59 opcode), opcode SQLite, eco WebSocket `/ws`, terminazione TLS in `pmd serve`; ISA 116 opcode, MCP 16 strumenti. |
| | Prestazioni vector/JSON/array piccoli: dispatch AVX2 con fallback SSE2, catena reduce fusa; record di benchmark in 11 linguaggi. |
| 1.0.5 | Benchmark in 11 linguaggi con confronto HTTP contro Go `net/http`, correzioni di prestazioni misurate. |
| 1.0.4 | Certificati di prova (`pmd certify`/`verify-cert`, non è una firma crittografica) e record/replay deterministico. |
| 1.0.3 | Strumenti di analisi per agenti (`repair`/`audit`/`diff`/`budget`, non eseguono mai il programma analizzato); MCP 12 strumenti, diagnostiche strutturate, llms/AGENTS. |

[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Funzionalità

- 116 opcode, un unico formato di frame fisso (`.pd`, formato binario versione 1.2), verifica prima dell'esecuzione
- Compilatore AOT nativo con copertura completa per Linux x86_64 e AArch64, generazione di codice vettoriale SIMD
- Pmd Web: server HTTP/1.1 i cui handler sono scritti in Pmd stesso
- Runtime personalizzato AWS Lambda, gestore di pacchetti, server MCP e LSP, formattatore e debugger per frame
- Nessuna crate esterna; per compilare basta Cargo

**Benchmark e supporto IA:** gli stessi carichi misurati in 11 linguaggi (Pmd interprete/nativo, Rust, Go, C, C++, Java, Zig, Node, Deno, Bun, Python; migliore di 5 avvio incluso, riga di avvio migliore di 20, output verificati uguali; metodo, tabelle e limiti completi in `benchmarks/RESULTS.md`, riproducibile con `python3 benchmarks/bench.py`). Questa misura è girata su un host condiviso diverso e più occupato (AMD EPYC 9D64) rispetto alla registrazione, quindi i numeri assoluti non sono direttamente confrontabili tra versioni; `benchmarks/RESULTS.md` registra anche misure prima/dopo della stessa sessione. Differenze sotto ~20 % sono pareggi. Pmd nativo è il più veloce in vector (7.5 ms), all'avvio (0.6 ms) e nella scansione array (1.3 ms), e pareggia con Zig in scrittura+lettura file (93.6 contro 94.0 ms); fib (8.0 ms) perde contro C/C++/Zig/Rust/Go e batte Bun/Java/Node/Deno/Python; le stringhe (18.8 ms) perdono contro Go/C/Zig/Bun e battono Rust/C++/Java/Node/Deno/Python; JSON (201.5 ms) batte Go/Zig/Java/Node/Deno/Python e perde contro Bun e i parser Rust/C/C++ scritti a mano (non confrontabile — vedi RESULTS.md); arrays (7.1 ms) perdono contro Rust/Go/C/Zig. HTTP su una singola connessione keep-alive: Pmd `/api/hello` 4964 req/s contro Go `net/http` 4893 (`/health` 5790 contro 4996, `/` 3713 contro 4649). Il verificatore ha controllato un programma da 100k frame in 171.4 ms. Il server MCP espone **21 strumenti** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`, `columnar`, `formal`) con diagnostica strutturata (codice errore stabile, posizione frame/riga, suggerimento di correzione), più `llms.txt`, `llms-full.txt`, `AGENTS.md` e programmi eseguibili `examples/agent/` per agenti IA.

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


## Installazione

Scarica Pmd 1.0.28 da [GitHub Releases](https://github.com/PMD-Lang/pmd/releases): archivi tar per Linux x86_64 e AArch64 o pacchetto Debian, verificabili con `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

La versione stabile attuale è 1.0.28. La specifica completa è in [SPEC.md](SPEC.md) (in inglese); questa pagina è un riassunto.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
