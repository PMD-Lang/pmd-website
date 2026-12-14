[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Un lenguaje de programación binario de 128 bits para agentes de IA

**Pmd es un lenguaje de programación binario diseñado para que los agentes de IA lo escriban, lo verifiquen y lo ejecuten.** Los programas son grafos de marcos de instrucciones fijos de 16 bytes. Un verificador estático comprueba la estructura, los límites, los tipos, los límites de llamadas y los permisos de capacidad antes de ejecutar, y la forma de ensamblador simbólico (`.pds`) mantiene los programas legibles para humanos y agentes.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.28](https://img.shields.io/badge/Version-1.0.28-informational.svg)](./CHANGELOG.md)

## Historial de versiones

Versión actual: **Pmd 1.0.28**. Detalles completos en [CHANGELOG.md](./CHANGELOG.md).

| Versión | Resumen |
|---|---|
| 1.0.28 | Cross-platform distribution: Windows x86_64 zip + macOS arm64/x86_64 tarballs in every release, Homebrew tap, Scoop bucket, install.ps1 with checksum verification, prepared winget/Chocolatey/AUR/Snap/nixpkgs manifests; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.27 | AI agent extensions: portable skill, Claude Code plugin + self-hosted marketplace, Codex plugin/skill, Cursor rules, VS Code extension (.vsix with LSP client + MCP provider), Gemini CLI extension, Cline rules; MCP tool annotations (read-only analysis vs destructive/open-world execution), pmd new scaffolds AGENTS.md + .mcp.json, MCP config samples fixed to command "pmd" + args ["mcp"]; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.26 | Correctness fixes: repair capability policy reads declared caps from the assembled program (cap whitespace variants cannot bypass --deny), native frame stack sized from declared call depth, MCP run keeps partial stdout, JSON -0 keeps its sign, arena seq_mod validation, suggest-only number-to-path/SQL conversions, packaged-asset audit; 293 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.25 | Repair-loop hardening measured on a 48-program broken-code corpus (oracle-judged, 54/54 with MCP parity); SQLite linked statically (vendored public-domain amalgamation 3.55.0) so cap db works in musl builds, AArch64 glibc asset, kv_store/repair_lab example apps, version-consistency audit gate; 285 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.24 | Application-hardening fixes and example applications: native x86_64 host-effect opcodes inside functions no longer segfault (segment stack alignment), interpreter stdout streams as lines print (survives runtime errors and FFI exit, ordered against FFI write), ZoneMap site detection no longer drops prunable sites after derived-vector filter-reduce, and examples/apps adds a REST+SQLite web app, CLI/JSON/FFI tools, and a data pipeline with independent acceptance suites; no new opcodes (116), binary format 1.2 unchanged, MCP still 22 tools, 279 tests. |
| 1.0.23 | Formal soundness verification: 21-opcode i64/bool core fragment with a typing-derivation proof object (`pmd-formal-proof/1`) re-derived by an independent checker (forged/resealed proofs rejected); theorem `core-soundness/1` — never stuck, completes or defined error within `(call_budget + 1) * frames` steps; `pmd formal`, MCP `formal`, certificate `formalEvidence`. Other 95 opcodes, native AOT, and host memory safety explicitly not covered; proof sketch, not a proof-assistant development. Full assessment of 100,000 frames about 92.7 ms, no run-time cost; MCP 22 tools, 273 tests, 116 opcodes, format 1.2. |
| 1.0.22 | Columnar execution: host typed-column engine over JSON/SQLite rows and arena buffers (f64/i64/bool/dictionary strings, validity bitmaps, zone-map block skipping, batched filter+aggregate, bit-identical sums, PMD_COLUMNAR=off row fallback; conversion cost and ~5-query break-even at 1M rows measured); MCP 21 tools, 265 tests, 116 opcodes, format 1.2. |
| 1.0.21 | ZoneMap block skipping (interpreter min/max metadata, generation-keyed, bit-identical, PMD_ZONEMAP=off); glibc dynamic Linux build + .deb Depends (musl dlopen limitation documented); empty-main AOT panic fix; MCP 20 tools, 258 tests, 116 opcodes, format 1.2. |
| 1.0.20 | Asignación de registros linear-scan (x86_64 nativo): valores escalares en r8–r11, derrame a frame slot, eliminación de almacenamientos de slot, alternativa `PMD_REGALLOC=off`; AArch64 sin cambios. Mediana del núcleo escalar 11.19 → 10.25 ms (~8 %), tamaño de código −2.3 % (2.000 frames), compilación +0.8 ms; difftest 10.000 + 400 nativos. MCP 20 herramientas, 251 pruebas, 116 opcodes, formato 1.2. |
| 1.0.19 | Fusión de operadores SIMD ampliada (x86_64 nativo): cadenas fusionadas de hasta tres binop f64, filter-reduce y map-reduce, AVX2 independiente cmp/select; corrección de la suma -0 con todas las vías filtradas. MCP 20 herramientas, 246 pruebas. |
| 1.0.18 | Propiedad de memoria versionada para búferes `vec<f64>` en el código principal (`own`/`own_snapshot`/`own_mutate`, tokens de generación); CLI `pmd ownership` + MCP `ownership`. MCP 20 herramientas, 241 pruebas. |
| 1.0.17 | Sugerencias de planificación de hardware + ajuste automático de hardware (`pmd autotune`, candidatos verificados por oráculo, caché por CPU). MCP 19 herramientas, 229 pruebas. |
| 1.0.16 | Differential Testing Engine (`pmd difftest`), evidencia de bounds en certificados de prueba, telemetría por instrucción opt-in. MCP 16 → 18 herramientas, pruebas 210 → 220. |
| 1.0.15 | Versión de revisión técnica (PMD-001..013): aprobación de capabilities en repair, rechazo del verifier fuera de límites, repair con tipos, controles de alcance/manipulación de certificados. |
| 1.0.12 / 1.0.11 | Optimizaciones de rendimiento (misma sesión: fib 5.14 → 3.57 ms, strings 10.41 → 6.32 ms, JSON 130.03 → 74.24 ms, arrays pequeños 7.34 → 1.75 ms); agent harness (simulado 50/50) y comparación vector justa. |
| 1.0.7 | Backends Windows PE / macOS Mach-O para el subconjunto núcleo (59 opcodes), opcodes SQLite, eco WebSocket `/ws`, terminación TLS en `pmd serve`; ISA 116 opcodes, MCP 12 herramientas. |
| | Rendimiento vector/JSON/arrays pequeños: dispatch AVX2 con alternativa SSE2, cadena reduce fusionada; récord de benchmarks en 11 lenguajes. |
| 1.0.5 | Benchmarks en 11 lenguajes con comparación HTTP contra Go `net/http`, correcciones de rendimiento medidas. |
| 1.0.4 | Certificados de prueba (`pmd certify`/`verify-cert`, no es firma criptográfica) y record/replay determinista. |
| 1.0.3 | Herramientas de análisis para agentes (`repair`/`audit`/`diff`/`budget`, nunca ejecutan el programa analizado); MCP 12 herramientas, diagnósticos estructurados, llms/AGENTS. |

[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Características

- 116 opcodes, un único formato de marco fijo (`.pd`, formato binario versión 1.2), verificación antes de ejecutar
- Compilador AOT nativo con cobertura completa para Linux x86_64 y AArch64, generación de código vectorial SIMD
- Pmd Web: servidor HTTP/1.1 cuyos manejadores se escriben en el propio Pmd
- Runtime personalizado de AWS Lambda, gestor de paquetes, servidores MCP y LSP, formateador y depurador por marcos
- Sin crates externos; para compilar basta Cargo

**Benchmarks y soporte de IA:** las mismas cargas medidas en 11 lenguajes (Pmd intérprete/nativo, Rust, Go, C, C++, Java, Zig, Node, Deno, Bun, Python; mejor de 5 incluyendo arranque, fila de arranque mejor de 20, salidas comprobadas iguales; método, tablas y límites completos en `benchmarks/RESULTS.md`, reproducible con `python3 benchmarks/bench.py`). Esta medición corrió en un host compartido distinto y más ocupado (AMD EPYC 9D64) que el registro, así que las cifras absolutas no son directamente comparables entre versiones; `benchmarks/RESULTS.md` también registra mediciones antes/después de la misma sesión. Las diferencias menores de ~20 % son empates. Pmd nativo es el más rápido en vector (7.5 ms), arranque (0.6 ms) y escaneo de arrays (1.3 ms), y empata con Zig en escritura+lectura de archivo (93.6 frente a 94.0 ms); fib (8.0 ms) pierde contra C/C++/Zig/Rust/Go y gana a Bun/Java/Node/Deno/Python; las cadenas (18.8 ms) pierden contra Go/C/Zig/Bun y ganan a Rust/C++/Java/Node/Deno/Python; JSON (201.5 ms) gana a Go/Zig/Java/Node/Deno/Python y pierde contra Bun y los parsers Rust/C/C++ hechos a mano (no comparable — ver RESULTS.md); arrays (7.1 ms) pierden contra Rust/Go/C/Zig. HTTP en una sola conexión keep-alive: Pmd `/api/hello` 4964 req/s frente a Go `net/http` 4893 (`/health` 5790 frente a 4996, `/` 3713 frente a 4649). El verificador comprobó un programa de 100k frames en 171.4 ms. El servidor MCP expone **21 herramientas** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`, `columnar`, `formal`) con diagnósticos estructurados (código de error estable, posición de frame/línea, pista de corrección), más `llms.txt`, `llms-full.txt`, `AGENTS.md` y programas ejecutables `examples/agent/` para agentes de IA.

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


## Instalación

Descarga Pmd 1.0.28 desde [GitHub Releases](https://github.com/PMD-Lang/pmd/releases): paquetes tar para Linux x86_64 y AArch64 o el paquete Debian, verificables con `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

La versión estable actual es 1.0.28. La especificación completa está en [SPEC.md](SPEC.md) (en inglés); esta página es un resumen.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
