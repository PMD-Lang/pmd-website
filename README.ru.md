[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — 128-битный бинарный язык программирования для ИИ-агентов

**Pmd — бинарный язык программирования, созданный для того, чтобы ИИ-агенты писали, проверяли и запускали код.** Программы представляют собой графы фиксированных 16-байтных кадров инструкций. Статический верификатор до запуска проверяет структуру, границы, типы, ограничения вызовов и выданные возможности, а символьная форма ассемблера (`.pds`) делает программы читаемыми и для людей, и для агентов.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.28](https://img.shields.io/badge/Version-1.0.28-informational.svg)](./CHANGELOG.md)

## История версий

Текущий релиз: **Pmd 1.0.28**. Подробности — в [CHANGELOG.md](./CHANGELOG.md).

| Версия | Кратко |
|---|---|
| 1.0.28 | Cross-platform distribution: Windows x86_64 zip + macOS arm64/x86_64 tarballs in every release, Homebrew tap, Scoop bucket, install.ps1 with checksum verification, prepared winget/Chocolatey/AUR/Snap/nixpkgs manifests; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.27 | AI agent extensions: portable skill, Claude Code plugin + self-hosted marketplace, Codex plugin/skill, Cursor rules, VS Code extension (.vsix with LSP client + MCP provider), Gemini CLI extension, Cline rules; MCP tool annotations (read-only analysis vs destructive/open-world execution), pmd new scaffolds AGENTS.md + .mcp.json, MCP config samples fixed to command "pmd" + args ["mcp"]; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.26 | Correctness fixes: repair capability policy reads declared caps from the assembled program (cap whitespace variants cannot bypass --deny), native frame stack sized from declared call depth, MCP run keeps partial stdout, JSON -0 keeps its sign, arena seq_mod validation, suggest-only number-to-path/SQL conversions, packaged-asset audit; 293 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.25 | Repair-loop hardening measured on a 48-program broken-code corpus (oracle-judged, 54/54 with MCP parity); SQLite linked statically (vendored public-domain amalgamation 3.55.0) so cap db works in musl builds, AArch64 glibc asset, kv_store/repair_lab example apps, version-consistency audit gate; 285 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.24 | Application-hardening fixes and example applications: native x86_64 host-effect opcodes inside functions no longer segfault (segment stack alignment), interpreter stdout streams as lines print (survives runtime errors and FFI exit, ordered against FFI write), ZoneMap site detection no longer drops prunable sites after derived-vector filter-reduce, and examples/apps adds a REST+SQLite web app, CLI/JSON/FFI tools, and a data pipeline with independent acceptance suites; no new opcodes (116), binary format 1.2 unchanged, MCP still 22 tools, 279 tests. |
| 1.0.23 | Formal soundness verification: 21-opcode i64/bool core fragment with a typing-derivation proof object (`pmd-formal-proof/1`) re-derived by an independent checker (forged/resealed proofs rejected); theorem `core-soundness/1` — never stuck, completes or defined error within `(call_budget + 1) * frames` steps; `pmd formal`, MCP `formal`, certificate `formalEvidence`. Other 95 opcodes, native AOT, and host memory safety explicitly not covered; proof sketch, not a proof-assistant development. Full assessment of 100,000 frames about 92.7 ms, no run-time cost; MCP 22 tools, 273 tests, 116 opcodes, format 1.2. |
| 1.0.22 | Columnar execution: host typed-column engine over JSON/SQLite rows and arena buffers (f64/i64/bool/dictionary strings, validity bitmaps, zone-map block skipping, batched filter+aggregate, bit-identical sums, PMD_COLUMNAR=off row fallback; conversion cost and ~5-query break-even at 1M rows measured); MCP 21 tools, 265 tests, 116 opcodes, format 1.2. |
| 1.0.21 | ZoneMap block skipping (interpreter min/max metadata, generation-keyed, bit-identical, PMD_ZONEMAP=off); glibc dynamic Linux build + .deb Depends (musl dlopen limitation documented); empty-main AOT panic fix; MCP 20 tools, 258 tests, 116 opcodes, format 1.2. |
| 1.0.20 | Линейно-сканирующее распределение регистров (нативный x86_64): скалярные значения в r8–r11, вытеснение в frame slot, устранение записей в slot, откат `PMD_REGALLOC=off`; AArch64 без изменений. Медиана скалярного ядра 11.19 → 10.25 мс (~8%), размер кода −2.3% (2 000 кадров), компиляция +0.8 мс; difftest 10 000 + 400 нативных. MCP — 20 инструментов, 251 тест, 116 опкодов, формат 1.2. |
| 1.0.19 | Расширенное слияние SIMD-операторов (нативный x86_64): слитые цепочки до трёх f64 binop, filter-reduce и map-reduce, отдельный AVX2 cmp/select; исправление суммы -0 при всех отфильтрованных полосах. MCP — 20 инструментов, 246 тестов. |
| 1.0.18 | Версионированное владение памятью для буферов `vec<f64>` в основном коде (`own`/`own_snapshot`/`own_mutate`, generation token); CLI `pmd ownership` + MCP `ownership`. MCP — 20 инструментов, 241 тест. |
| 1.0.17 | Подсказки аппаратного расписания + автоматическая настройка под оборудование (`pmd autotune`, кандидаты с проверкой по оракулу, кэш по CPU). MCP — 19 инструментов, 229 тестов. |
| 1.0.16 | Differential Testing Engine (`pmd difftest`), доказательства bounds в сертификатах, опциональная telemetry по инструкциям. MCP 16 → 18 инструментов, тесты 210 → 220. |
| 1.0.15 | Релиз по техническому обзору (PMD-001..013): одобрение capability в repair, отказ verifier при выходе за границы, repair с учётом типов, проверки области/подделки сертификата. |
| 1.0.12 / 1.0.11 | Оптимизации производительности (одна сессия: fib 5.14 → 3.57 мс, strings 10.41 → 6.32 мс, JSON 130.03 → 74.24 мс, малые массивы 7.34 → 1.75 мс); agent harness (симуляция 50/50) и честное сравнение vector. |
| 1.0.7 | Бэкенды Windows PE / macOS Mach-O для ядерного подмножества (59 опкодов), опкоды SQLite, WebSocket echo `/ws`, TLS-терминация в `pmd serve`; ISA — 116 опкодов, MCP — 16 инструментов. |
| | Производительность vector/JSON/малых массивов: диспетчеризация AVX2 с откатом на SSE2, слитая цепочка reduce; бенчмарк-рекорд 11 языков. |
| 1.0.5 | Бенчмарки 11 языков со сравнением HTTP против Go `net/http`, измеренные исправления производительности. |
| 1.0.4 | Сертификаты доказательства (`pmd certify`/`verify-cert`, не криптографическая подпись) и детерминированные record/replay. |
| 1.0.3 | Инструменты анализа для агентов (`repair`/`audit`/`diff`/`budget`, не выполняют анализируемую программу); MCP — 12 инструментов, структурированные диагностики, llms/AGENTS. |

[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Основные возможности

- 112 опкодов, единый фиксированный формат кадров (`.pd`, бинарный формат версии 1.2), проверка до запуска
- Нативный AOT-компилятор с полным покрытием Linux x86_64 и AArch64, генерация векторного SIMD-кода
- Pmd Web: HTTP/1.1-сервер, обработчики которого пишутся на самом Pmd
- Пользовательская среда выполнения AWS Lambda, менеджер пакетов, серверы MCP и LSP, форматтер и покадровый отладчик
- Без внешних крейтов; для сборки нужен только Cargo

**Бенчмарки и поддержка ИИ:** одни и те же нагрузки измерены в 11 языках (Pmd интерпретатор/нативный, Rust, Go, C, C++, Java, Zig, Node, Deno, Bun, Python; лучшая из 5 попыток включая запуск, строка запуска — лучшая из 20, выходные данные сверены; полный метод, таблицы и ограничения в `benchmarks/RESULTS.md`, воспроизводится командой `python3 benchmarks/bench.py`). Этот замер выполнен на другом, более загруженном общем хосте (AMD EPYC 9D64), чем запись, поэтому абсолютные числа нельзя напрямую сравнивать между релизами; в `benchmarks/RESULTS.md` также записаны измерения до/после в одной сессии. Различия менее ~20% — ничья. Нативный Pmd быстрее всех на vector (7.5 ms), запуске (0.6 ms) и сканировании массива (1.3 ms), а запись+чтение файла — ничья с Zig (93.6 против 94.0 ms); fib (8.0 ms) проигрывает C/C++/Zig/Rust/Go и выигрывает у Bun/Java/Node/Deno/Python; строки (18.8 ms) проигрывают Go/C/Zig/Bun и выигрывают у Rust/C++/Java/Node/Deno/Python; JSON (201.5 ms) выигрывает у Go/Zig/Java/Node/Deno/Python и проигрывает Bun и рукописным парсерам Rust/C/C++ (несравнимо — см. RESULTS.md); arrays (7.1 ms) проигрывают Rust/Go/C/Zig. HTTP по одному keep-alive-соединению: Pmd `/api/hello` 4964 req/s против Go `net/http` 4893 (`/health` 5790 против 4996, `/` 3713 против 4649). Верификатор проверил программу из 100k кадров за 171.4 ms. MCP-сервер предоставляет **21 инструментов** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`, `columnar`, `formal`) со структурированной диагностикой (стабильный код ошибки, позиция кадра/строки, подсказка исправления), а также `llms.txt`, `llms-full.txt`, `AGENTS.md` и исполняемые программы `examples/agent/` для ИИ-агентов.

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


## Установка

Скачайте Pmd 1.0.28 из [GitHub Releases](https://github.com/PMD-Lang/pmd/releases): архивы для Linux x86_64 и AArch64 или пакет Debian, с проверкой по `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

Текущая стабильная версия — 1.0.28. Полная спецификация — [SPEC.md](SPEC.md) (на английском); эта страница является кратким изложением.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
