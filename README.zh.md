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
[![Version: 1.0.19](https://img.shields.io/badge/Version-1.0.19-informational.svg)](./CHANGELOG.md)

**Pmd 1.0.19：** 扩展 SIMD 算子融合（原生 x86_64）：最多三个连续 f64 binop（外部操作数在左或右）的融合链加可选 cmp+select_zero 过滤，以 reduce_sum 或向量结果结束，另有裸 filter-reduce 与单 binop map-reduce——此前只有 binop/binop/cmp/select_zero/reduce_sum 可融合。独立 vec cmp/select/select_zero 现在发射 AVX2（此前为 SSE2 成对循环）；SSE2/标量回退不变，width=2 仍强制 SSE2，fusion=off 结果完全相同。修复：全部被过滤的融合和可能得到 -0 而非 +0。无新 opcode（116），二进制格式仍为 1.2，MCP 仍为 20 个工具，测试 241 → 246。种子 20261213 的 difftest：10,000/10,000 个程序加 200 个原生程序通过（756 ms）。大小 1M 的同会话原生中位数：chain3+filter-reduce 14.6 ms 对 1.0.18 的 35.0 ms，map-reduce 13.2 对 31.4，filter-reduce 13.4 对 50.0，独立 cmp/select 72.2 对 85.9；此前已融合的旧链近乎持平（14.3 对 14.7），fusion=off 较慢部分因中间结果分配后不释放。范围仅限原生 x86_64；AArch64 NEON 保持旧模式，解释器不变。

**Pmd 1.0.18：** 版本化内存所有权：主代码中的自有 `vec<f64>` 缓冲区（`own NAME vec_f64 COUNT gen KIND`）、带 generation token 的不可变快照（`%s = own_snapshot NAME`）与消费 token 的 mutation（`%n = own_mutate %token %vec`，返回下一代 token）。验证器拒绝过期 token、别名冲突、双重 mutation、mutation 后的快照、循环内 mutation 与条件 mutation 后再 mutation；运行时 generation 检查始终开启，宿主 `OwnedVec` API 线程安全（两个线程争一个 token：只有一个获胜）。范围仅 `vec<f64>` 缓冲区，不是整个堆。新增 `pmd ownership <file> [--json]` CLI 与 MCP `ownership` 工具：MCP 从 19 增至 20 个工具，测试套件从 229 增至 241 个测试。无新 opcode（116），二进制格式仍为 1.2（arena kind=1 加 flags 字节；旧验证器 fail-closed）。种子 20261213 的 difftest：10,000/10,000 个程序加 200 个原生程序通过；与 1.0.17 的同会话基准显示没有工作负载超出噪声回退，而解释器 mutate 链如实慢于普通加法链（约 2.1 倍，克隆所致）。

**Pmd 1.0.17：** 硬件调度提示（可选的 `schedule width 4 chunk 8192 workers 2 align 32 locality stream fusion on` 指令、`pmd run/build --schedule SPEC`、`PMD_SCHEDULE` 宿主覆盖；仅为建议，结果逐位相同，二进制格式 1.2 不变）与自动硬件调优（`pmd autotune`，也是 MCP 工具 `autotune`；候选先经标量 oracle 验证才能获胜，胜者按 CPU + 编译器版本 + 工作负载大小缓存）。MCP 从 18 增至 19 个工具，测试套件从 220 增至 229 个测试。

**Pmd 1.0.16:** Differential Testing Engine：`pmd difftest [--seed N] [--count N] [--native N] [--json]`（也是 MCP 工具 `difftest`）按种子生成程序并比较执行路径；验收实测：种子 20261212 下 10,000 个程序加 200 个原生 x86_64 程序，全部通过。 证明证书中的静态边界证据：`boundsEvidence` 记录哪些访问是 `proven_safe`、哪些仍为 `runtime_checked`，`verify-cert` 会重新计算。这是关于边界检查的证据，不是全程序内存安全证明。 可选的逐指令 telemetry：`pmd telemetry <file>`（也是 MCP 工具 `telemetry`）。实测开销：fib +1.3%/+1.5%，strings +1.3%/+0.7%，JSON 在噪声内。MCP 从 16 个工具增至 18 个，测试套件从 210 增至 220 个测试；opcode 仍为 116，二进制格式仍为 1.2。

**Pmd 1.0.15:** 技术审查修复版（PMD-001..013）：repair 默认不再扩大 capability——须明确批准，deny 始终优先，并记录审计轨迹；verifier 拒绝可静态证明越界的数组索引；类型感知 repair；proof certificate 范围与防篡改检查；SQLite 加载器诊断；differential/fuzz 测试；如实记录限制，不宣称 token 节省数字。

**Pmd 1.0.12 / 1.0.11:** 1.0.12 性能优化，同一会话前后对比：fib 5.14 → 3.57 ms, strings 10.41 → 6.32 ms, JSON 130.03 → 74.24 ms, small arrays 7.34 → 1.75 ms. 1.0.11 新增 agent harness；在模拟评估中完成 50/50 个任务（模拟结果，并非真实世界保证）. 1.0.11 公平 vector 对比：Pmd 7.7 ms，Rust 9.2 ms，C 17.5 ms. 注意：同一会话在嘈杂的共享 VM 上取 best-of-9——小差异应视为持平，请在自己的硬件上重跑.
[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## 主要特性

- 116 个操作码，统一的固定帧格式（`.pd`, 二进制格式版本 1.2），运行前完成验证
- 原生 AOT 编译器，完整覆盖 Linux x86_64 与 AArch64，支持 SIMD 向量代码生成
- Pmd Web：HTTP/1.1 服务器，处理程序用 Pmd 本身编写
- AWS Lambda 自定义运行时、包管理器、MCP 与 LSP 服务器、格式化工具和帧级调试器
- 无外部 crate，仅需 Cargo 即可构建

**基准测试与 AI 支持（1.0.6）：**相同工作负载在 11 种语言中测量（Pmd 解释器/原生、Rust、Go、C、C++、Java、Zig、Node、Deno、Bun、Python；5 次取最佳含启动，启动行 20 次取最佳，输出已交叉核对一致；完整方法、表格与限制见 `benchmarks/RESULTS.md`，可用 `python3 benchmarks/bench.py` 复现）。本次运行在另一台更繁忙的共享主机（AMD EPYC 9D64）上，绝对数字不能与 1.0.6 记录直接比较；`benchmarks/RESULTS.md` 还记录了同一会话内的优化前后测量。小于 ~20% 的差异视为平局。Pmd 原生在 vector（7.5 ms）、启动（0.6 ms）和数组扫描（1.3 ms）最快，文件写入+读取与 Zig 平局（93.6 对 94.0 ms）；fib（8.0 ms）输给 C/C++/Zig/Rust/Go，胜 Bun/Java/Node/Deno/Python；字符串（18.8 ms）输给 Go/C/Zig/Bun，胜 Rust/C++/Java/Node/Deno/Python；JSON（201.5 ms）胜 Go/Zig/Java/Node/Deno/Python，输给 Bun 和手写的 Rust/C/C++ 解析器（不可比——见 RESULTS.md）；arrays（7.1 ms）输给 Rust/Go/C/Zig。单条 keep-alive 连接 HTTP：Pmd `/api/hello` 4964 req/s 对 Go `net/http` 4893（`/health` 5790 对 4996，`/` 3713 对 4649）。验证器在 171.4 ms 内检查了 100k 帧程序。MCP 服务器提供 **20 个工具** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`)，带结构化诊断（稳定错误码、帧/行位置、修复提示），以及 `llms.txt`、`llms-full.txt`、`AGENTS.md` 和可运行的 `examples/agent/` 程序，供 AI 代理使用。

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

**Pmd 1.0.3——智能体分析工具：** `pmd repair` 将出错程序转化为结构化诊断和机器可读的补丁，自动应用安全修复（缺失能力声明、无歧义的操作码/能力名拼写错误）并循环至验证通过；`pmd audit` 报告声明与实际使用的能力及每个副作用点，并给出 allow/deny 策略判定供 CI 使用；`pmd diff` 用规范化 SHA-256 指纹（注释与 SSA 重命名不可见）比较两个程序，列出操作码/能力/签名变化与行为风险标记；`pmd budget` 估算执行帧数（折叠常量循环）、调用深度/次数与 arena 内存并与调用方预算比较。四者也都是 MCP 工具（共 12 个），支持 `--json` 与 CI 退出码，且从不执行被分析的程序。

**Pmd 1.0.4——证明证书与确定性重放：** `pmd certify` 为通过验证的程序签发 JSON 证明证书（`pmd-proof-certificate/1`），包含语义指纹、声明与实际使用的 capability、副作用点、调用限制和预算摘要，并以 SHA-256 摘要封存；`pmd verify-cert` 独立地重新验证程序并重算每个字段（无效时退出码为 1），因此证书无法为其他程序、更宽的 capability 或更高的限制背书。它不是密码学签名：任何人都能为真正以这些 capability 通过验证的程序签发证书。`pmd record` 在解释器中运行程序，按顺序记录每个 capability 副作用（时钟、随机、文件、FFI、打印）并以哈希链相连；`pmd replay` 回放记录的输出重新运行，不读取时钟或随机数、不触碰文件、不调用 FFI，出现任何偏离时退出码为 1。记录包含副作用返回的数据，应视为敏感信息。四者也都是 MCP 工具（`certify`、`verify_cert`、`record`、`replay`；共 16 个）。

**Pmd 1.0.5 — 扩展基准与性能修复：**基准套件扩展到 11 种语言并加入与 Go `net/http` 的 HTTP 对比，包含两轮实测优化。第一轮：原生文件 I/O 按 `fstat` 精确大小读取，路径缓冲区在栈上（此前：预留 64 KiB 再翻倍，每次小读取堆增长 ~192 KiB），44B 写入+读取 x2000 原生 81.1 ms（1.0.2，慢于解释器）→ 30.2 ms；解释器的 `array_len`/`array_i64_get`/`array_f64_get` 借用槽位而非每次读取克隆整个数组，x100k 数组扫描解释器 2508.5 → 17.2 ms（~146x）；AOT 对已证明操作数省略有效性检查（x86_64 + AArch64）。第二轮：参数列表在每次调用时分配在栈上而非堆上——与省略有效性检查一起，fib(27) 原生 20.4 ms（1.0.2）→ 4.9 ms；HTTP 处理程序直接在连接线程上调用，不再启动 256 MB 栈线程、也不再每请求重新验证——`/api/hello` 提升 ~2.9x 至 9564 req/s，`/` 提升 ~2.3x 至 7991 req/s，接近 Go 的 10531/11139；数组 copy-on-write 使用 `rep movsb`；向量循环展开 4 对 SSE2（8 f64/迭代）——后两项不声称收益，共享 VM 噪声将其淹没。vector/JSON/arrays 仍落后原生组的原因：vector 是 SSE2 2-wide 而非 AVX2，且 4 个独立 pass 未融合；JSON 按节点分配；数组每次 set 都 copy-on-write。`.pd` 二进制格式版本 1.2、112 个操作码和 16 个 MCP 工具不变。

**Pmd 1.0.6 — vector、JSON 与小数组性能：**AVX2 运行时分发（CPUID/OSXSAVE/XCR0）带 SSE2 回退，并融合 binop/binop/cmp/select_zero/reduce_sum 链（单循环、无中间向量；AArch64 用 NEON），同一会话内 vector 原生 220.5 → 7.8 ms，以 7.5 ms 为 11 语言表中最快。JSON 在原生运行时获得零拷贝字符串切片、分块 stringify、整数快速路径和 O(1) 存储深度，解释器获得 Arc 共享值与死源移动（JSON 解释器同一会话 575.8 → ~290 ms）。源可证明已死时数组原地 set，小型非逃逸数组使用 128 字节栈 scratch（arrays 原生同一会话 12.2 → 7.1 ms）。独立 AVX2 cmp/select_zero 尚未单独发出。`.pd` 二进制格式版本 1.2、112 个 opcode 和 16 个 MCP 工具不变。

**Pmd 1.0.7 — Windows/macOS 后端、SQLite、WebSocket 与 TLS：** `pmd build --target windows-x86_64` 生成 PE32+ 控制台可执行文件（kernel32 导入：VirtualAlloc、GetStdHandle、WriteFile、ExitProcess），`--target macos-arm64` 生成 Mach-O arm64 可执行文件（libSystem `_mmap`/`_write`/`_exit`，ad-hoc 代码签名）。两者在 1.0.7 中仅覆盖 59 个内联核心 opcode；宿主操作 opcode（字符串、JSON、文件 I/O、FFI、SQLite、`print_str`/`print_f`）会被按名称拒绝，因此这还不是完整的 Windows/macOS 对等支持——Linux x86_64/AArch64 仍是完整的 116 opcode 目标。四个新的 SQLite opcode（`sqlite_open`/`sqlite_exec`/`sqlite_query`/`sqlite_close`，0xd3–0xd6，capability `db`）在解释器和 Linux 原生二进制中通过 dlopen 使用系统 `libsqlite3`；查询结果为对象组成的 JSON 数组（上限 100,000 行）。Pmd Web 新增 RFC 6455 WebSocket echo 端点 `/ws`（文本/二进制回显、ping→pong、关闭握手；不是可编程 pub/sub 总线），并通过系统 OpenSSL 提供内置 TLS 终止（`pmd serve --tls-cert PEM --tls-key PEM`；缺少 libssl 是启动错误，绝不静默回退明文）。GitHub Actions 现在运行 macOS/Windows/Ubuntu（x86_64 + ARM64）矩阵，原生执行 PE/Mach-O/ELF 输出。`.pd` 二进制格式版本 1.2 不变；ISA 增至 116 个 opcode，MCP 仍为 16 个工具。

## 安装

从 [GitHub Releases](https://github.com/PMD-Lang/pmd/releases) 下载 Pmd 1.0.19：Linux x86_64 与 AArch64 的 tar 包，或 Debian 软件包，并用 `SHA256SUMS` 校验。

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

当前稳定版本为 1.0.19。完整规范见 [SPEC.md](SPEC.md)（英文）；本页为摘要。

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
