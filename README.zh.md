[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — 面向 AI 智能体的 128 位二进制编程语言

**Pmd 是为 AI 智能体编写、验证和运行而设计的二进制编程语言。** 程序是由固定 16 字节指令帧组成的图。静态验证器在运行前检查结构、边界、类型、调用限制和能力授权；符号汇编形式（`.pds`）使程序对人类和智能体都易于阅读。

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.28](https://img.shields.io/badge/Version-1.0.28-informational.svg)](./CHANGELOG.md)

## 版本历史

当前版本：**Pmd 1.0.28**。完整详情见 [CHANGELOG.md](./CHANGELOG.md)。

| 版本 | 摘要 |
|---|---|
| 1.0.28 | Cross-platform distribution: Windows x86_64 zip + macOS arm64/x86_64 tarballs in every release, Homebrew tap, Scoop bucket, install.ps1 with checksum verification, prepared winget/Chocolatey/AUR/Snap/nixpkgs manifests; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.27 | AI agent extensions: portable skill, Claude Code plugin + self-hosted marketplace, Codex plugin/skill, Cursor rules, VS Code extension (.vsix with LSP client + MCP provider), Gemini CLI extension, Cline rules; MCP tool annotations (read-only analysis vs destructive/open-world execution), pmd new scaffolds AGENTS.md + .mcp.json, MCP config samples fixed to command "pmd" + args ["mcp"]; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.26 | Correctness fixes: repair capability policy reads declared caps from the assembled program (cap whitespace variants cannot bypass --deny), native frame stack sized from declared call depth, MCP run keeps partial stdout, JSON -0 keeps its sign, arena seq_mod validation, suggest-only number-to-path/SQL conversions, packaged-asset audit; 293 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.25 | Repair-loop hardening measured on a 48-program broken-code corpus (oracle-judged, 54/54 with MCP parity); SQLite linked statically (vendored public-domain amalgamation 3.55.0) so cap db works in musl builds, AArch64 glibc asset, kv_store/repair_lab example apps, version-consistency audit gate; 285 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.24 | Application-hardening fixes and example applications: native x86_64 host-effect opcodes inside functions no longer segfault (segment stack alignment), interpreter stdout streams as lines print (survives runtime errors and FFI exit, ordered against FFI write), ZoneMap site detection no longer drops prunable sites after derived-vector filter-reduce, and examples/apps adds a REST+SQLite web app, CLI/JSON/FFI tools, and a data pipeline with independent acceptance suites; no new opcodes (116), binary format 1.2 unchanged, MCP still 22 tools, 279 tests. |
| 1.0.23 | Formal soundness verification: 21-opcode i64/bool core fragment with a typing-derivation proof object (`pmd-formal-proof/1`) re-derived by an independent checker (forged/resealed proofs rejected); theorem `core-soundness/1` — never stuck, completes or defined error within `(call_budget + 1) * frames` steps; `pmd formal`, MCP `formal`, certificate `formalEvidence`. Other 95 opcodes, native AOT, and host memory safety explicitly not covered; proof sketch, not a proof-assistant development. Full assessment of 100,000 frames about 92.7 ms, no run-time cost; MCP 22 tools, 273 tests, 116 opcodes, format 1.2. |
| 1.0.22 | Columnar execution: host typed-column engine over JSON/SQLite rows and arena buffers (f64/i64/bool/dictionary strings, validity bitmaps, zone-map block skipping, batched filter+aggregate, bit-identical sums, PMD_COLUMNAR=off row fallback; conversion cost and ~5-query break-even at 1M rows measured); MCP 21 tools, 265 tests, 116 opcodes, format 1.2. |
| 1.0.21 | ZoneMap block skipping (interpreter min/max metadata, generation-keyed, bit-identical, PMD_ZONEMAP=off); glibc dynamic Linux build + .deb Depends (musl dlopen limitation documented); empty-main AOT panic fix; MCP 20 tools, 258 tests, 116 opcodes, format 1.2. |
| 1.0.20 | 线性扫描寄存器分配（原生 x86_64）：标量值位于 r8–r11、溢出到 frame slot、消除 slot 存储，`PMD_REGALLOC=off` 回退；AArch64 不变。标量内核中位数 11.19 → 10.25 ms（约 8%），代码大小 −2.3%（2,000 frame），编译 +0.8 ms；difftest 10,000 + 400 原生。MCP 20 个工具，251 个测试，116 个 opcode，格式 1.2。 |
| 1.0.19 | 扩展 SIMD 算子融合（原生 x86_64）：最多三个 f64 binop 的融合链、filter-reduce 与 map-reduce、独立 AVX2 cmp/select；修复全部被过滤和为 -0。MCP 20 个工具，246 个测试。 |
| 1.0.18 | 主代码 `vec<f64>` 缓冲区的版本化内存所有权（`own`/`own_snapshot`/`own_mutate`、generation token）；`pmd ownership` CLI + MCP `ownership`。MCP 20 个工具，241 个测试。 |
| 1.0.17 | 硬件调度提示 + 自动硬件调优（`pmd autotune`、oracle 验证候选、按 CPU 缓存）。MCP 19 个工具，229 个测试。 |
| 1.0.16 | Differential Testing Engine（`pmd difftest`）、证明证书中的 bounds 证据、opt-in 逐指令 telemetry。MCP 16 → 18 个工具，测试 210 → 220。 |
| 1.0.15 | 技术审查版（PMD-001..013）：repair 能力批准、verifier 拒绝越界、类型感知 repair、证书范围/篡改检查。 |
| 1.0.12 / 1.0.11 | 性能优化（同一会话：fib 5.14 → 3.57 ms、strings 10.41 → 6.32 ms、JSON 130.03 → 74.24 ms、小数组 7.34 → 1.75 ms）；agent harness（模拟 50/50）与公平向量比较。 |
| 1.0.7 | Windows PE / macOS Mach-O 核心子集后端（59 个 opcode）、SQLite opcode、WebSocket echo `/ws`、`pmd serve` TLS 终止；ISA 116 个 opcode，MCP 16 个工具。 |
| | vector/JSON/小数组性能：AVX2 分发带 SSE2 回退、融合 reduce 链；11 语言基准记录。 |
| 1.0.5 | 11 语言基准与 Go `net/http` HTTP 比较、实测性能修复。 |
| 1.0.4 | 证明证书（`pmd certify`/`verify-cert`，非密码学签名）与确定性 record/replay。 |
| 1.0.3 | 智能体分析工具（`repair`/`audit`/`diff`/`budget`，从不执行被分析程序）；MCP 12 个工具、结构化诊断、llms/AGENTS。 |

[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## 主要特性

- 116 个操作码，统一的固定帧格式（`.pd`, 二进制格式版本 1.2），运行前完成验证
- 原生 AOT 编译器，完整覆盖 Linux x86_64 与 AArch64，支持 SIMD 向量代码生成
- Pmd Web：HTTP/1.1 服务器，处理程序用 Pmd 本身编写
- AWS Lambda 自定义运行时、包管理器、MCP 与 LSP 服务器、格式化工具和帧级调试器
- 无外部 crate，仅需 Cargo 即可构建

**基准测试与 AI 支持：**相同工作负载在 11 种语言中测量（Pmd 解释器/原生、Rust、Go、C、C++、Java、Zig、Node、Deno、Bun、Python；5 次取最佳含启动，启动行 20 次取最佳，输出已交叉核对一致；完整方法、表格与限制见 `benchmarks/RESULTS.md`，可用 `python3 benchmarks/bench.py` 复现）。本次运行在另一台更繁忙的共享主机（AMD EPYC 9D64）上，绝对数字不能与 记录直接比较；`benchmarks/RESULTS.md` 还记录了同一会话内的优化前后测量。小于 ~20% 的差异视为平局。Pmd 原生在 vector（7.5 ms）、启动（0.6 ms）和数组扫描（1.3 ms）最快，文件写入+读取与 Zig 平局（93.6 对 94.0 ms）；fib（8.0 ms）输给 C/C++/Zig/Rust/Go，胜 Bun/Java/Node/Deno/Python；字符串（18.8 ms）输给 Go/C/Zig/Bun，胜 Rust/C++/Java/Node/Deno/Python；JSON（201.5 ms）胜 Go/Zig/Java/Node/Deno/Python，输给 Bun 和手写的 Rust/C/C++ 解析器（不可比——见 RESULTS.md）；arrays（7.1 ms）输给 Rust/Go/C/Zig。单条 keep-alive 连接 HTTP：Pmd `/api/hello` 4964 req/s 对 Go `net/http` 4893（`/health` 5790 对 4996，`/` 3713 对 4649）。验证器在 171.4 ms 内检查了 100k 帧程序。MCP 服务器提供 **22 个工具** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`, `columnar`, `formal`)，带结构化诊断（稳定错误码、帧/行位置、修复提示），以及 `llms.txt`、`llms-full.txt`、`AGENTS.md` 和可运行的 `examples/agent/` 程序，供 AI 代理使用。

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


## 安装

从 [GitHub Releases](https://github.com/PMD-Lang/pmd/releases) 下载 Pmd 1.0.28：Linux x86_64 与 AArch64 的 tar 包，或 Debian 软件包，并用 `SHA256SUMS` 校验。

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

当前稳定版本为 1.0.28。完整规范见 [SPEC.md](SPEC.md)（英文）；本页为摘要。

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
