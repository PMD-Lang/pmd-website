[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — A 128-Bit Binary Programming Language for AI Agents

**Pmd** is a general-purpose systems programming language designed for AI
agents to write software in. Instead of emitting thousands of lines of text that a
compiler then has to parse, infer, and optimize, an AI agent emits compact
**128-bit (16-byte) binary instructions** that already carry the operation,
its operands, its result type, and the evidence a verifier needs to prove the
program safe. Pmd verifies a program in a single linear pass and compiles it
to a small standalone native binary — without LLVM and without an external
linker.

- Website: <https://pmdlang.com>
- Source repository: <https://github.com/PMD-Lang/pmd>
- Contact: <thuong@pmdlang.com>
- Current release: **Pmd 1.0.19**
- License: **MIT OR Apache-2.0**

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.19](https://img.shields.io/badge/Version-1.0.19-informational.svg)](./CHANGELOG.md)

**Pmd 1.0.19:** Expanded SIMD operator fusion (native x86_64): fused chains of up to three consecutive f64 binops (external operand left or right) with an optional cmp+select_zero filter, ending in reduce_sum or a vector result, plus bare filter-reduce and one-binop map-reduce — previously only binop/binop/cmp/select_zero/reduce_sum fused. Standalone vec cmp/select/select_zero now emit AVX2 (was an SSE2 pair loop); SSE2/scalar fallbacks unchanged, width=2 still forces SSE2, fusion=off gives identical results. Fix: an all-filtered fused sum could come out as -0 instead of +0. No new opcode (116), binary format stays 1.2, MCP stays 20 tools, tests 241 → 246. Difftest seed 20261213: 10,000/10,000 programs plus 200 native passing (756 ms). Same-session native medians at size 1M: chain3+filter-reduce 14.6 ms vs 35.0 ms on 1.0.18, map-reduce 13.2 vs 31.4, filter-reduce 13.4 vs 50.0, standalone cmp/select 72.2 vs 85.9; the previously fused old chain is near level (14.3 vs 14.7) and fusion=off is slower partly because intermediates allocate and are not freed. Scope is native x86_64 only; AArch64 NEON keeps the previous pattern and the interpreter is unchanged.

**Pmd 1.0.18:** Versioned memory ownership: owned `vec<f64>` buffers in main code (`own NAME vec_f64 COUNT gen KIND`), immutable snapshots with generation tokens (`%s = own_snapshot NAME`) and token-consuming mutation (`%n = own_mutate %token %vec`, returning the next-generation token). The verifier rejects stale tokens, alias conflicts, double mutation, snapshots after mutation, mutation in loops, and conditional mutation followed by further mutation; runtime generation checks are always on and the host `OwnedVec` API is thread-safe (two threads racing on one token: only one wins). Scope is `vec<f64>` buffers only, not the whole heap. New `pmd ownership <file> [--json]` CLI and MCP `ownership` tool: MCP grows from 19 to 20 tools and the test suite from 229 to 241 tests. No new opcode (116) and binary format stays 1.2 (arena kind=1 plus a flags byte; older verifiers fail closed). Difftest seed 20261213: 10,000/10,000 programs plus 200 native passing; same-session benchmarks vs 1.0.17 show no workload regressing beyond noise, while the interpreter mutate chain is honestly slower than a plain add chain (~2.1x, cloning).

**Pmd 1.0.17:** Hardware schedule hints (optional `schedule width 4 chunk 8192 workers 2 align 32 locality stream fusion on` directive, `pmd run/build --schedule SPEC`, `PMD_SCHEDULE` host override; advice only, bit-identical results, binary format 1.2 unchanged) and automatic hardware tuning (`pmd autotune`, also the MCP tool `autotune`; candidates verified against a scalar oracle before they can win, winner cached per CPU + compiler version + workload size). MCP grows from 18 to 19 tools and the test suite from 220 to 229 tests.

**Pmd 1.0.16:** Differential Testing Engine: `pmd difftest [--seed N] [--count N] [--native N] [--json]` (also the MCP tool `difftest`) generates seeded programs and compares execution paths; the acceptance run passed 10,000 programs at seed 20261212 plus 200 native x86_64 programs. Static bounds evidence in proof certificates: `boundsEvidence` records which accesses are `proven_safe` and which stay `runtime_checked`, and `verify-cert` recomputes it. That is evidence about bounds checks, not a whole-program memory-safety proof. Opt-in per-instruction telemetry: `pmd telemetry <file>` (also the MCP tool `telemetry`). Measured overhead: fib +1.3%/+1.5%, strings +1.3%/+0.7%, JSON within noise. MCP grows from 16 to 18 tools and the test suite from 210 to 220 tests; the opcode count stays 116 and the binary format stays 1.2.

**Pmd 1.0.15:** Technical-review release (PMD-001..013): repair no longer widens capabilities by default — explicit approval required, deny always wins, with an audit trail; the verifier rejects statically proven out-of-bounds array indices; type-aware repair; proof-certificate scope and tamper checks; SQLite loader diagnostics; differential/fuzz tests; honest limitations documented, no token-saving figure claimed.

**Pmd 1.0.12 / 1.0.11:** Performance optimizations in 1.0.12, same-session before/after: fib 5.14 → 3.57 ms, strings 10.41 → 6.32 ms, JSON 130.03 → 74.24 ms, small arrays 7.34 → 1.75 ms. 1.0.11 added an agent harness; in simulated evaluation it completed 50/50 tasks (simulated, not a real-world guarantee). 1.0.11 fair vector comparison: Pmd 7.7 ms vs Rust 9.2 ms vs C 17.5 ms. Caveat: best-of-9 in the same session on a noisy shared VM — treat small differences as ties and re-run on your own hardware.
[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)

## Pmd at a Glance

| Item | Value |
| :--- | :--- |
| Language | Pmd |
| Binary format | `.pd`, binary format version 1.2 — fixed 16-byte (128-bit) instruction frames, magic `PMDC` |
| Text format | `.pds` — human-readable symbolic listing, losslessly convertible to/from `.pd` |
| Instruction set | 116 opcodes |
| Verifier | Single-pass static verification (SSA order, bounds, type lanes, signatures, call limits, capabilities) |
| Native backends | Zero-LLVM AOT: Linux `x86_64`/`AArch64` covering all 116 opcodes; Windows PE and macOS Mach-O core subset (59 opcodes) |
| Standard library | Built-in strings, bytes, arrays, JSON, file I/O, time, randomness, and TCP networking |
| AI tooling | `pmd mcp` — Model Context Protocol server (tools, resources, prompts); `pmd lsp` for editors |
| Binaries | `pmd` (single binary: compiler, web server, Lambda runtime, package manager, MCP/LSP, debugger) |
| License | MIT OR Apache-2.0 |

## Why Pmd?

Languages such as C, Go, and Rust were designed for humans typing text. When
an AI agent writes in those languages today, it produces long text files, and
the compiler spends seconds parsing syntax, solving ownership constraints, and
searching for optimizations the author never stated explicitly.

Pmd removes that text layer from the machine-facing side of programming:

1. **No text parsing on the hot path.** An agent emits 16-byte binary
   instructions directly, or assembles a flat `.pds` listing. There is one
   canonical encoding for every program, so agents and tools always agree on
   what a program says — there is no macro expansion, no AST, and no
   syntax-error class of failure.
2. **Safety is proven before execution.** The verifier checks SSA ordering,
   operand bounds, type-lane consistency, function signatures, call depth and
   budget limits, loop structure, and capability grants in one forward pass.
   A program that passes verification cannot read out of bounds, call beyond
   its budget, or touch a resource it was not granted.
3. **Capabilities are declared up front.** The 64-byte file header carries a
   capability mask (`stdio`, `fs_read`, `fs_write`, `net`, `clock`,
   `random`, `ffi`, `db`). A program with no network capability cannot open a
   socket; a program with no filesystem capability cannot touch files. The
   verifier rejects violations before the program ever runs, so an
   agent-written program carries its own permission manifest.
4. **Recursion is bounded by construction.** The header declares a maximum
   call depth and a total call budget. Exceeding either at run time is a
   deterministic error, never a crash or a hang.
5. **Small, fast native output.** Verified programs compile directly to
   standalone static Linux executables for `x86_64` and `AArch64` — no LLVM,
   no external linker, no libc, no runtime dependency — with SIMD vector
   code generation (SSE2 on x86_64, NEON on AArch64) where the program is
   vector-shaped.
6. **Humans can still inspect everything.** `pmd decompile` shows the
   readable `.pds` listing, `pmd inspect` summarizes a module, `pmd trace`
   prints every frame as it executes, and `pmd debug` steps through a program
   frame by frame. Humans define the boundaries — schemas, capabilities,
   assertions — and agents regenerate and re-verify the binary inside those
   boundaries.

## Features

- **128-bit binary IR** — 116 opcodes covering scalar and vector dataflow,
  structured control flow, functions and bounded recursion, closures with
  captures, module globals and constants, result types with error
  propagation, strings and bytes, copy-on-write arrays, JSON, and
  capability-gated I/O (console, files, clock, randomness, TCP networking,
  C-ABI FFI).
- **Single-pass verifier** — SSA order, bounds, type lanes, function
  signatures, call depth/budget, loop structure, and capability grants are
  all proven statically before anything executes.
- **Full native AOT compiler** — every one of the 116 opcodes compiles on
  both Linux `x86_64` and `AArch64`, including strings, JSON, file and
  network access, closures, and web handlers. Output is a static ELF64
  executable with direct syscalls; FFI programs link dynamically through
  `dlopen`/`dlsym` instead.
- **SIMD vector code** — vector arithmetic and reductions compile to AVX2
  (x86_64, runtime CPU dispatch with SSE2 fallback) or NEON (AArch64)
  instructions with scalar tails; the common
  binop/binop/cmp/select_zero/reduce_sum chain fuses into one loop with
  no intermediate vectors.
- **Measured performance (1.0.6)** — the same workloads across
  11 languages (Pmd interpreter/native, Rust, Go, C, C++, Java, Zig,
  Node, Deno, Bun, Python; best of five runs, process startup
  included; full tables, method, and caveats in
  [`benchmarks/RESULTS.md`](https://github.com/PMD-Lang/pmd/blob/main/benchmarks/RESULTS.md), summarized in
  [Benchmarks](#benchmarks) below). This run was on a different,
  busier shared host (AMD EPYC 9D64) than the 1.0.5 record, so
  absolute numbers are not comparable across releases; RESULTS.md
  also records same-session before/after measurements for the
  1.0.6 optimizations. Differences under ~20% are ties. Pmd native
  is fastest at vector (7.5 ms), startup (0.6 ms) and array scan
  (1.3 ms), and ties Zig on file write+read (93.6 vs 94.0 ms);
  fib (8.0 ms) loses to C/C++/Zig/Rust/Go and beats
  Bun/Java/Node/Deno/Python; strings (18.8 ms) lose to Go/C/Zig/Bun
  and beat Rust/C++/Java/Node/Deno/Python; JSON (201.5 ms) beats
  Go/Zig/Java/Node/Deno/Python and loses to Bun and the hand-rolled
  Rust/C/C++ parsers; arrays (7.1 ms) lose to Rust/Go/C/Zig.
  Native vs interpreter: vector **30.6x**, array scan **16.9x**,
  arrays **11.2x**, fib **68.7x**, strings **5.6x**, startup
  **5.0x**, JSON **1.5x**, file I/O **1.2x**. Pmd Web served
  `/api/hello` at **4964 req/s** against Go `net/http` at
  **4893 req/s** (single keep-alive connection; `/health` 5790 vs
  4996, `/` 3713 vs 4649), and the verifier checked a generated
  100k-frame program in **171.4 ms**.
  Reproduce with `python3 benchmarks/bench.py`.
- **Pmd Web** — `pmd new --web <dir>` scaffolds a complete website whose
  request handler is written in Pmd itself, and `pmd serve` / `pmd dev` runs
  it: HTTP/1.1 keep-alive, chunked bodies, custom handler headers, gzip,
  static files, JSON APIs, and built-in `/health` + Prometheus `/metrics`.
- **AWS Lambda runtime** — `pmd new --lambda <dir>` scaffolds a Lambda
  custom-runtime project (bootstrap + handler) speaking the Lambda Runtime
  API; the same native binaries run on Graviton (AArch64) and x86_64.
- **Package manager** — path, registry, and git dependencies declared in
  `pmd.toml`, immutable published versions, and a checksum lockfile
  (`pmd.lock`) verified with `pmd install --locked`.
- **Agent and editor tooling** — `pmd mcp` exposes the toolchain over the
  Model Context Protocol with **20 tools** (`check`, `run`, `inspect`,
  `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`,
  `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`),
  resources, and prompts; failed calls return
  structured diagnostics (stable error code, frame/line position, fix
  hint). `llms.txt`, `llms-full.txt`, `AGENTS.md`, and `examples/agent/`
  ground AI agents before they write code. `pmd lsp` serves editors with
  diagnostics, formatting, completion, hover, and go-to-definition,
  `pmd fmt` formats `.pds` source, and `pmd debug` is a frame-level
  debugger.
- **Agent analysis tools (1.0.3)** — four machine-readable answers about
  a program, as CLI subcommands and MCP tools, none of which executes
  the program: `pmd repair` returns a structured diagnostic plus
  concrete patches for a broken program and applies the safe ones
  (missing capability, unambiguous opcode/capability typo) in a loop
  until it verifies; `pmd audit` reports declared vs used capabilities
  and every effect site (file/clock/random/FFI) with an allow/deny
  policy verdict for CI; `pmd diff` compares two programs by canonical
  SHA-256 fingerprint — comments, source lines, and SSA renames are
  invisible, value/operand/effect changes are not — with
  opcode/capability/signature deltas and behavior-risk flags;
  `pmd budget` estimates executed frames (constant loops folded),
  call depth/calls, and arena memory against caller-supplied budgets.
  All four support `--json` and CI exit codes.
- **Proof certificates and deterministic replay (1.0.4)** — two ways to
  hand someone evidence about a program instead of asking them to trust
  you. `pmd certify <file> [--out FILE] [--json]` issues a JSON proof
  certificate (`pmd-proof-certificate/1`, default `<file>.cert.json`) for
  a program that verifies: semantic SHA-256 fingerprint, `.pd` digest and
  size, frame counts, function signatures, globals/arenas, capabilities
  declared/used/unused, every effect site, FFI libraries, call-depth and
  call-budget limits, a budget summary, and a SHA-256 digest seal over
  the canonical JSON. `pmd verify-cert <file> <cert.json> [--json]`
  trusts nothing from the issuer: it re-verifies the program and
  recomputes every field, exiting 1 on any mismatch — an edited field, a
  forged capability, a different program, or raised limits cannot
  validate. Honest limit: a certificate is **not a cryptographic
  signature** (there is no key); anyone can certify a program that truly
  verifies with exactly those capabilities, but nobody can make one
  validate for a different program, wider capabilities, higher limits,
  or a program the verifier rejects, and `certify` refuses programs that
  do not verify. `pmd record <file> [--out FILE] [--json] [--call FN
  --arg S ...]` runs a program in the interpreter and records every
  capability effect in order — clock, random (seed/next/range/f64), file
  read/write/append/exists, FFI, and print — as a hash-chained JSON
  recording (`pmd-replay-recording/1`); `--call` records a web/Lambda
  handler invocation with its arguments. `pmd replay <file>
  <recording.json> [--json]` re-runs the program feeding back the
  recorded outputs: it never reads the clock or RNG, never touches the
  filesystem (writes are matched and counted, not performed), and never
  calls FFI, exiting 1 on any divergence — a different effect or input,
  extra/missing/reordered events, different output, result, or error,
  or an edited recording (digest and hash chain). A failing run records
  and replays its error faithfully. Replay is interpreter-only (native
  AOT binaries do not record or replay), and a recording contains the
  data effects returned (file contents, FFI results), so treat it as
  sensitively as the data the program touched. All four are also MCP
  tools (`certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`).
- **No external dependencies** — the toolchain builds with Cargo alone; the
  embedded native runtime is compiled from `runtime/pmd_rt.rs` and shipped
  in-tree.

## Benchmarks

Recorded 2026-12-12 for Pmd 1.0.6 on a shared AMD EPYC 9D64 VM
(4 vCPU, 7.8 GiB, Ubuntu 24.04.5): best of 5 runs including process
startup (startup row best of 20), outputs cross-checked equal
across implementations, differences under ~20% are ties. This host
was different and busier than the 1.0.5 record's (EPYC 9D25), so
absolute numbers are not comparable across releases; the
same-session before/after table in RESULTS.md is the 1.0.6
optimization evidence. Versions:
rustc 1.100.1 (`-O`), Go 1.27.5, gcc/g++ 13.3.0 (`-O2`), OpenJDK
25.0.5.1, Zig 0.17.1 (ReleaseFast), Node v24.22.1, Deno 2.9.9,
Bun 1.4.4, Python 3.12.3. Full method, HTTP/verifier/compile
tables, and limitations: [`benchmarks/RESULTS.md`](https://github.com/PMD-Lang/pmd/blob/main/benchmarks/RESULTS.md).
Reproduce with `python3 benchmarks/bench.py`.

Milliseconds, lower is better:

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

Honest reading: Pmd native is fastest at vector (7.5 ms),
startup (0.6 ms) and array scan (1.3 ms), and ties Zig on file
write+read (93.6 vs 94.0 ms, ahead of Rust 101.2, C++ 100.6,
C 106.5, Bun 97.6 and Go 141.3). Fib (8.0 ms) loses to C (2.1),
C++ (2.1), Zig (2.2), Rust (3.1) and Go (5.4), and beats Bun
(18.3), Deno (49.5), Java (57.0), Python (77.4) and Node (115.9).
Strings (18.8 ms) lose to Go (10.4), C (8.8), Zig (10.0) and Bun
(17.3), and beat Rust (31.5), C++ (19.8), Java, Node, Deno and
Python. JSON (201.5 ms) beats Go/Zig/Java/Node/Deno/Python and
loses to Bun (115.9) — and to Rust/C/C++, whose JSON entries (like
Java's) are hand-rolled minimal parsers for the fixed document,
not a general JSON library, so that row is not like-for-like;
Go/Zig/Node/Deno/Bun/Python/Pmd use real JSON. Arrays (7.1 ms)
lose to Rust (2.5), Go (5.8), C (5.3) and Zig (3.7). Java includes
JVM startup and JIT warmup. Why fib/strings/JSON/arrays still
trail parts of the native group: fib is a frame-dispatch call
sequence with no register allocation across calls; native strings
go through the embedded runtime's allocation-per-operation model;
JSON still allocates a node per value (1.0.6 removed string copies
and depth walks, not nodes); arrays still heap-allocate past 16
elements and copy when the source is still live.

1.0.6 optimizations, measured before/after in the same session
(Pmd-only, best of 9, startup best of 20; full table in
RESULTS.md): vector native 220.5 → 7.8 ms (AVX2 runtime dispatch
with SSE2 fallback, fused binop/binop/cmp/select_zero/reduce_sum
chain with no intermediate vectors, 16-wide unroll; NEON on
AArch64), JSON native ~280 → ~117-186 ms depending on load
(zero-copy string slices, chunked stringify, integer fast path,
O(1) stored depth) and interpreter 575.8 → ~290 ms (Arc-shared
values, dead-source move, chunked parser/stringify), arrays
native 12.2 → 7.1 ms (in-place set for provably dead sources,
128-byte stack scratch for small non-escaping arrays) and strings
interpreter 122.4 → ~102 ms. Fib native was unchanged within
noise (8.0 ms both sides of the session).

HTTP, sequential requests on a single keep-alive connection, best
of 3 × 2000: Pmd `/api/hello` **4964 req/s** (p50 0.177 ms),
`/health` 5790 req/s, `/` 3713 req/s; Go `net/http` serving the
same bodies: `/api/hello` **4893 req/s**, `/health` 4996 req/s,
`/` 4649 req/s — Pmd ahead on `/api/hello` and `/health`, Go ahead
on `/`, all within shared-host noise. The verifier checked 100k
frames in 171.4 ms (583,554 frames/s). `pmd build` compiles
fib(27) in 2.9 ms to a 4,104 B binary and hello in 3.3 ms to
98,312 B (rustc `-O`: 0.15 s, 4,493,088 B; `go build`: 0.11 s,
2,346,618 B; gcc `-O2`: 0.13 s, 16,000 B; Zig ReleaseFast:
29.63 s, 4,138,816 B; javac: 1.14 s, 515 B .class; the `pmd`
toolchain binary is 3,131,864 B; a clean toolchain build takes
40.8 s).

## Installation

> **Status:** Pmd 1.0.19 is the current stable release. Pmd is **not yet in
> the official Ubuntu package archive** — `sudo apt install pmd` does not
> work today. The supported routes are the `.deb` package, the release
> tarball, the install script, or building from source with Cargo. A
> dedicated APT repository and, longer term, inclusion in the official
> Ubuntu archive are on the roadmap. See
> [`INSTALL_UBUNTU.md`](https://github.com/PMD-Lang/pmd/blob/main/INSTALL_UBUNTU.md) for the full Ubuntu guide in
> 12 languages.

### Ubuntu / Debian (`.deb` package)

Download `pmd_1.0.19_amd64.deb` from the release page at
<https://github.com/PMD-Lang/pmd/releases> (or from <https://pmdlang.com>),
then install it with APT so dependencies are resolved automatically:

```bash
sudo apt install ./pmd_1.0.19_amd64.deb
pmd --version
```

This installs the `pmd` binary system-wide, ready to use on a workstation
or a VPS.

### Linux tarball

Release tarballs are published for `x86_64` and `AArch64`
(`pmd-1.0.19-linux-x86_64.tar.gz`, `pmd-1.0.19-linux-aarch64.tar.gz`),
together with `SHA256SUMS` for verification. The archive extracts into a
`pmd-1.0.19-linux-x86_64/` subdirectory containing the `pmd` binary, the
license files, and an install script:

```bash
tar -xzf pmd-1.0.19-linux-x86_64.tar.gz
cd pmd-1.0.19-linux-x86_64
./install.sh            # installs to ~/.local by default
pmd --version
```

### Install script

The installer in this repository installs from a local tarball, from a
local build, or downloads the matching release archive from GitHub
Releases:

```bash
./install.sh                          # from this directory / tarball
PMD_DOWNLOAD=1 ./install.sh           # download Pmd 1.0.19 from GitHub
PMD_VERSION=1.0.19 PMD_DOWNLOAD=1 ./install.sh ~/.local
```

The script is [`install.sh`](https://github.com/PMD-Lang/pmd/blob/main/install.sh) in this repository; read it
before running it, as with any installer.

### From source (Cargo)

You need a Rust toolchain (`rustc` + `cargo`). Then build from a local
checkout:

```bash
git clone https://github.com/PMD-Lang/pmd.git
cd pmd
cargo build --release
./target/release/pmd --version
# pmd 1.0.19
```

Building Pmd itself needs only Cargo — there are no external crates.
Install the binary anywhere on your `PATH`, for example:

```bash
sudo install -m 0755 target/release/pmd /usr/local/bin/
```

## Quickstart

Create, verify, and run your first Pmd project:

```bash
pmd new my-ai-pipeline
cd my-ai-pipeline
pmd check src/main.pds    # single-pass static verification
pmd run src/main.pds      # verify and execute
pmd build src/main.pds --target x86_64 -o my-ai-pipeline
./my-ai-pipeline          # standalone native binary
```

The checked-in example [`examples/hello.pds`](https://github.com/PMD-Lang/pmd/blob/main/examples/hello.pds) sums the
squares of arena values above `100.0`:

```text
# Sum of squares of arena values above 100.
cap stdio
arena a0 f64 4096 gen seq_mod 200
%data = load_arena a0
%limit = const_f64 100.0
%mask = cmp_gt %data %limit
%sq = mul_f %data %data
%kept = select_zero %mask %sq
%total = reduce_sum %kept
%ok = assert_finite %total
%out = print_f %ok
```

```bash
pmd check examples/hello.pds
pmd run examples/hello.pds        # prints 46167000
pmd build examples/hello.pds --target x86_64 -o hello && ./hello
pmd build examples/hello.pds --target aarch64 -o hello_arm
pmd trace examples/hello.pds      # every frame, as it executes
```

The same program runs identically under the interpreter and as a native
executable on both architectures. More examples live in
[`examples/`](https://github.com/PMD-Lang/pmd/tree/main/examples/): functions and recursion, closures, strings,
arrays, JSON, file I/O, FFI, packages, a web server, and a Lambda function.

### Web quickstart (Pmd Web)

Scaffold and run a complete website with the built-in Pmd Web framework.
`pmd new --web <dir>` creates `src/main.pds` (the request handler, written
in Pmd), `public/index.html`, `public/style.css`, `public/app.js`,
`public/404.html`, `pmd.toml`, and a README:

```bash
pmd new --web my-site
cd my-site
pmd serve            # http://127.0.0.1:8080/  (Ctrl+C to stop)
# pmd dev            # alias for pmd serve
```

Open <http://127.0.0.1:8080/> in a browser, or check the JSON endpoints
with `curl -i http://127.0.0.1:8080/health` and
`curl -i http://127.0.0.1:8080/api/hello`.

## Pmd Web: Web Server and Framework

**Pmd Web** is the built-in web framework: an HTTP/1.1 server whose routing
and handler logic are written in Pmd (`.pds`), scaffolded by
`pmd new --web <dir>` and run with `pmd serve` (alias `pmd dev`). The host
runtime owns sockets, request parsing, and static files; the handler
program owns the routes. A minimal checked-in example lives in
[`examples/web_server/`](https://github.com/PMD-Lang/pmd/tree/main/examples/web_server/).

| Route | Result |
| :--- | :--- |
| `GET /` | `200 OK`, `public/index.html` (directory index) |
| `GET /<file>` | `200 OK`, the file from `public/` with the correct `Content-Type` |
| `GET /health` | `200 OK`, JSON health status with uptime |
| `GET /metrics` | `200 OK`, Prometheus metrics (`pmd_http_requests_total`, `pmd_up 1`, …) |
| `GET /api/hello` | `200 OK`, JSON from the Pmd handler |

```bash
pmd new --web my-site
cd my-site
pmd serve --port 8080
curl -i http://127.0.0.1:8080/
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/api/hello
```

The handler contract is one function —
`fn handle(str, str, str, str, str) -> str` receiving method, path, query,
body, and headers, and returning `"<status>\n<content-type>\n<body>"`.
Returning status `0` passes the request through to static files, then 404.
Handlers can set custom response headers, ask for chunked responses, and
match routes exactly or by prefix. The server speaks HTTP/1.1 with
keep-alive connections, chunked request and response bodies, gzip
compression, and thread-per-connection concurrency. Static files are
served from the document root (`public/` by default, changeable with
`--docroot <path>`) with the correct `Content-Type` per extension; unknown
paths return the scaffolded `404.html` (JSON under `/api/`), `HEAD` returns
headers without a body, unsupported methods return `405`, and
path-traversal, dotfile, and symlink-escape attempts are blocked.

**Deploying on a VPS:** copy the project to the server, install Pmd (`.deb`
package or tarball above), and run `pmd serve` under systemd, typically
behind Nginx, Caddy, or LiteSpeed as a reverse proxy, or terminate TLS directly with `pmd serve --tls-cert PEM --tls-key PEM` (system OpenSSL); a WebSocket echo endpoint is reserved at `/ws`. TLS can also terminate at
the proxy, with ready-made samples in
[`examples/tls-proxy/`](https://github.com/PMD-Lang/pmd/tree/main/examples/tls-proxy/). By default the server binds
loopback only (`127.0.0.1:8080`); pass `--host 0.0.0.0` to expose it
directly. A [`Dockerfile`](https://github.com/PMD-Lang/pmd/blob/main/Dockerfile) and
[`docker-compose.yml`](https://github.com/PMD-Lang/pmd/blob/main/docker-compose.yml) are included for container
deployments.

## Command-Line Interface

The toolchain is a single binary, `pmd`:

| Command | Description |
| :--- | :--- |
| `pmd new <dir>` | Scaffold a new Pmd project (`pmd.toml`, `src/main.pds`) |
| `pmd new --web <dir>` | Scaffold a Pmd Web project (handler, `public/` static files, `pmd.toml`) |
| `pmd new --lambda <dir>` | Scaffold an AWS Lambda custom-runtime project (`bootstrap`, handler, `event.json`) |
| `pmd check <file>` | Run the single-pass static verifier on a `.pds` or `.pd` program |
| `pmd run <file>` | Verify and execute a program |
| `pmd build <file> [-o out] [--target pd\|x86_64\|aarch64]` | Build `.pd` bytecode (default) or a native Linux executable |
| `pmd serve [dir] [--port N] [--host IP] [--docroot DIR]` | Run the Pmd Web HTTP server (default `127.0.0.1:8080`) |
| `pmd dev [dir] [...]` | Alias for `pmd serve` |
| `pmd install [dir] [--locked]` | Resolve path/registry/git dependencies, write `pmd.lock` |
| `pmd publish [dir] --registry <dir>` | Publish an immutable package version into a registry directory |
| `pmd fmt [file...] [--check]` | Format `.pds` source |
| `pmd repair <file> [--json] [--max-rounds N] [--write] [--out FILE]` | Repair loop: diagnostic + machine-readable patches; safe fixes applied until it verifies (exit 1 if not repaired) |
| `pmd audit <file> [--json] [--allow a,b] [--deny a,b] [--fail-on-unused]` | Capability audit: declared vs used, effect sites, policy verdict (exit 1 on violation) |
| `pmd diff <a> <b> [--json] [--fail-on-diff]` | Semantic diff by canonical fingerprint, with behavior-risk flags |
| `pmd budget <file> [--json] [--max-* N] [--strict-unknown]` | Static budget estimate: executed frames, call depth/calls, arena memory (exit 1 over budget) |
| `pmd certify <file> [--out FILE] [--json]` | Issue a JSON proof certificate for a verifying program (default `<file>.cert.json`); refuses programs that do not verify |
| `pmd verify-cert <file> <cert.json> [--json]` | Independently re-verify the program and recompute every certificate field (exit 1 if invalid) |
| `pmd record <file> [--out FILE] [--json] [--call FN --arg S ...]` | Run in the interpreter, recording every capability effect in order (hash-chained JSON) |
| `pmd replay <file> <recording.json> [--json]` | Deterministically replay a recording without clock/RNG/files/FFI (exit 1 on divergence) |
| `pmd debug <file>` | Interactive frame-level debugger |
| `pmd trace <file>` | Run and print every frame as it executes |
| `pmd inspect <file>` | Summarize a module: header, capabilities, functions, frames |
| `pmd decompile <file.pd>` | Show the readable `.pds` listing of a binary `.pd` module |
| `pmd mcp` | Model Context Protocol server over stdio (tools, resources, prompts) |
| `pmd lsp` | Language Server Protocol server over stdio |
| `pmd lambda-run [handler.pds]` | AWS Lambda Runtime API loop |
| `pmd --version` | Print the toolchain version |

## Architecture

### Binary format

A `.pd` file starts with a 64-byte header (magic `PMDC`, format version
1.2, frame/constant/arena counts, capability mask, FNV-1a body checksum,
function table and call-limit fields), followed by a constant pool, arena
descriptors, a string pool, a function table, a globals table, and the
instruction stream itself: fixed 16-byte frames across **116 opcodes**.
Each frame names an opcode, a result type lane (`f64`, `i64`, `bool`,
`vec<f64>`, `str`, `bytes`, arrays, `json`, `closure`, `result_i64`, …),
flags, two source frame indices, and an immediate. The destination slot of
a frame is its own index — the program is in SSA form. The `.pds` text
format is a lossless, human-readable view of the same program: assemble it
with the toolchain, or decompile any `.pd` back to `.pds` for review.
Decoders accept format 1.0, 1.1, and 1.2; there is no breaking change for
earlier programs. The complete layout is specified in
[`SPEC.md`](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md).

### Verifier

Verification is a single forward pass. It checks SSA ordering (operands
reference earlier frames of the same segment), operand bounds, type-lane
consistency and scalar broadcast, function signatures and argument lanes,
closure captures, globals, call depth and budget limits, loop structure,
and that every effect — file, network, clock, randomness, FFI, console — is
covered by a capability declared in the header. Programs that fail
verification never execute: `pmd run` always verifies first, and the AOT
compiler only compiles verified frames.

### Execution and AOT backends

The interpreter is the reference semantics. The AOT compiler translates the
same verified frames directly to native code through **two zero-LLVM
backends**:

| Target | Output | Notes |
| :--- | :--- | :--- |
| Linux `x86_64` | Static `ELF64` executable | SSE2 vector code, direct syscalls, no libc |
| Linux `AArch64` | Static `ELF64` executable | NEON vector code, direct syscalls, no libc |

All 116 opcodes compile on both targets, in every lane, including function
signatures with `str`/`bytes`/`json` parameters and returns. Sixty opcodes
use inline code generation; the remaining 52 call an embedded native
runtime (strings, JSON, file/time/random, FFI) that is included only when
a program needs it, so pure numeric binaries stay a few kilobytes.
Programs using FFI are dynamic ELFs instead, resolving `dlopen`/`dlsym` at
run time. Semantics match the interpreter: checked integer arithmetic,
deterministic runtime errors with messages and exit code 1, seeded random
bit-identical to the interpreter, and exact shortest-round-trip `f64`
formatting.

### Standard library

Built-in operations cover the everyday surface, each behind its capability
grant where it touches the outside world:

| Area | Contents |
| :--- | :--- |
| Strings and bytes | Length, concat, compare, slice, search, UTF-8 conversion, number formatting/parsing |
| Arrays | Copy-on-write `arr_i64` / `arr_f64` with bounds-checked access |
| JSON | Parse and stringify objects, arrays, strings, numbers, booleans, null; key order preserved |
| File I/O | Read, write, append, exists (`fs_read` / `fs_write`) |
| Time and randomness | Unix epoch milliseconds (`clock`); seeded SplitMix64 PRNG (`random`) |
| Networking | TCP server runtime behind `net` (Pmd Web) |
| FFI | Capability-gated C-ABI calls (`ffi`) into shared libraries |
| SQLite | `sqlite_open`/`sqlite_exec`/`sqlite_query`/`sqlite_close` (`db`), system `libsqlite3` via dlopen |

Example projects in [`examples/`](https://github.com/PMD-Lang/pmd/tree/main/examples/) exercise each area: hello,
functions, closures, strings, arrays, JSON, file I/O, FFI, packages, a
registry, a web server, TLS proxy samples, and a Lambda function.

### MCP server (`pmd mcp`)

`pmd mcp` is a stdio JSON-RPC 2.0 Model Context Protocol server that lets
an AI agent use the whole toolchain natively. It exposes **20 tools** —
`check`, `run`, `inspect`, `fmt`, `decompile`, `new` (scaffold a
hello/web/lambda project), `benchmark` (time interpreter vs native),
`explain` (explain a program or an error), and the 1.0.3 agent analysis
tools `repair` (diagnostic + machine-readable patches, safe fixes
applied in a loop), `audit` (declared vs used capabilities, effect
sites, allow/deny policy verdict), `diff` (semantic diff by canonical
fingerprint), and `budget` (static executed-frame/call/memory estimate
against caller budgets) — none of the four executes the analyzed
program — and the 1.0.4 proof/replay tools `certify` (issue a JSON
proof certificate), `verify_cert` (recompute and check one
independently), `record` (run, recording every capability effect), and
`replay` (deterministic re-run from a recording, touching nothing
outside), plus `difftest`, `telemetry`, `autotune` and `ownership`; **resources** that ground the
agent before it writes code (`pmd://spec`, `pmd://readme`,
`pmd://opcodes` with all 116 opcodes and their required capabilities,
`pmd://llms`, `pmd://llms-full`, `pmd://agents`, and bundled examples
including `pmd://examples/agent/*`); and **prompts** for writing,
reviewing, explaining, and fixing programs. Failed tool calls return
structured diagnostics — a stable error `code`, `frame`/`line` position,
and a fix `hint` — and plain-text assembler/verifier errors carry the
same hint. For agents without MCP, `llms.txt` / `llms-full.txt` and
`AGENTS.md` at the repository root plus the runnable programs in
`examples/agent/` provide the same grounding. Point your MCP client at
the `pmd mcp` command; it waits on stdin, so do not run it bare in a
terminal. `pmd lsp` serves editors with diagnostics, formatting,
completion, hover, and go-to-definition.

## Documentation and Languages

- [Specification](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md) — binary layout, the 116-opcode instruction
  set, verifier rules, HTTP/Lambda contracts, and compatibility guarantees.
- [Changelog](./CHANGELOG.md) and [roadmap](https://github.com/PMD-Lang/pmd/blob/main/ROADMAP.md) — what shipped
  and what is planned.
- [Ubuntu install guide](https://github.com/PMD-Lang/pmd/blob/main/INSTALL_UBUNTU.md) — `.deb`, tarball, install
  script, and source builds, in 12 languages.
- [Examples](https://github.com/PMD-Lang/pmd/tree/main/examples/) — runnable programs for every part of the
  language, including [`examples/web_server/`](https://github.com/PMD-Lang/pmd/tree/main/examples/web_server/) and
  [`examples/lambda/`](https://github.com/PMD-Lang/pmd/tree/main/examples/lambda/).
- Website: <https://pmdlang.com> — specification, ISA, CLI, MCP, standard
  library, install guide, benchmarks, cloud, and changelog in all
  12 languages.

Documentation summaries are available in the same 12 languages as this
README, under [`docs/i18n/`](https://github.com/PMD-Lang/pmd/tree/main/docs/i18n/):
[English](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/en.md), [Tiếng Việt](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/vi.md),
[中文](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/zh.md), [日本語](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/ja.md),
[한국어](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/ko.md), [Русский](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/ru.md),
[Deutsch](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/de.md), [Français](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/fr.md),
[Español](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/es.md), [Português](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/pt.md),
[Italiano](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/it.md), [Nederlands](https://github.com/PMD-Lang/pmd/blob/main/docs/i18n/nl.md). Where a
translation and the English text disagree, the English text is
authoritative.

## Pmd Cloud

Pmd ships with the pieces needed to run AI-generated software in the cloud:

- **AWS Lambda custom runtime** — `pmd new --lambda my-fn` scaffolds a
  Lambda function (bootstrap + handler written in Pmd) that speaks the
  Lambda Runtime API, with the event and context delivered as JSON; see
  [`examples/lambda/`](https://github.com/PMD-Lang/pmd/tree/main/examples/lambda/).
- **Graviton / ARM64** — programs cross-compile to AArch64 with full
  116-opcode coverage, and an `aarch64` Linux toolchain tarball is
  published alongside the `x86_64` packages, ready for Graviton instances
  and ARM Lambda functions.
- **Containers** — a multi-stage [`Dockerfile`](https://github.com/PMD-Lang/pmd/blob/main/Dockerfile) and
  [`docker-compose.yml`](https://github.com/PMD-Lang/pmd/blob/main/docker-compose.yml) run the Pmd web server as a
  non-root container with a `/health` healthcheck, ready for ECS Fargate
  or App Runner.
- **Observability** — the web framework serves `GET /health` and
  Prometheus `GET /metrics` out of the box.
- **Program applications** — draft AWS Activate and NVIDIA Inception
  application packs live in [`AWS_ACTIVATE.md`](https://github.com/PMD-Lang/pmd/blob/main/AWS_ACTIVATE.md) and
  [`NVIDIA_INCEPTION.md`](https://github.com/PMD-Lang/pmd/blob/main/NVIDIA_INCEPTION.md) (with Vietnamese versions).

The cloud guide is on the website at <https://pmdlang.com/cloud/>.

## Project Status and Roadmap

Pmd 1.0.19 is the current stable release: the language, verifier, native
compiler, web framework, Lambda runtime, package manager, MCP/LSP servers,
formatter, and debugger are complete and tested — 246 tests, with CI
running format, clippy, the full test suite, and an AArch64 build check on
every push. Release packages (`.deb`, `x86_64` and `AArch64` tarballs,
`SHA256SUMS`) are published on GitHub Releases, and the official website,
<https://pmdlang.com>, is live. Known limits are documented honestly in
[`SPEC.md`](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md).

Planned next steps, in broad order:

1. **Publish and package** — a dedicated APT repository
   (`apt.pmdlang.com`), and eventually submission to the official Ubuntu
   archive.
2. **Language completion** — generic closure and result signatures, wider
   FFI types.
3. **Performance** — expanded SIMD fusion, then linear-scan register
   allocation, ZoneMap, columnar execution and formal soundness
   verification; AVX2 dispatch and a freeing AOT allocator.
4. **Ecosystem** — package version ranges, a hosted registry, MCP HTTP
   transport, LSP rename/references/incremental sync.
5. **Cloud depth** — Lambda streaming/binary payloads verified on real
   AWS, HTTP/2, programmable WebSocket handlers, and full Windows/macOS host-runtime parity.

See [`ROADMAP.md`](https://github.com/PMD-Lang/pmd/blob/main/ROADMAP.md) for the detailed technical roadmap.

## Contributing

Contributions are welcome. Please read [`CONTRIBUTING.md`](./CONTRIBUTING.md)
and the [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md) first. Security issues
should follow [`SECURITY.md`](./SECURITY.md); general support is described
in [`SUPPORT.md`](./SUPPORT.md). Before submitting, run the same checks CI
runs:

```bash
cargo fmt --check
cargo clippy --all-targets -- -D warnings
cargo test
```

## License and Contact

Pmd is dual-licensed under either the [MIT License](./LICENSE-MIT) or the
[Apache License, Version 2.0](./LICENSE-APACHE), at your option.
Redistributions must preserve the attribution notice in
[`NOTICE`](./NOTICE). The "Pmd" name and logo are governed by
[`TRADEMARK.md`](./TRADEMARK.md); citation metadata is in
[`CITATION.cff`](./CITATION.cff).

- Website: <https://pmdlang.com>
- Repository: <https://github.com/PMD-Lang/pmd>
- Email: <thuong@pmdlang.com>

**Pmd 1.0.7 — Windows/macOS backends, SQLite, WebSocket and TLS:** `pmd build --target windows-x86_64` emits a PE32+ console executable (kernel32 imports: VirtualAlloc, GetStdHandle, WriteFile, ExitProcess) and `--target macos-arm64` emits a Mach-O arm64 executable (libSystem `_mmap`/`_write`/`_exit`, ad-hoc code signature). Both cover the 59-opcode inline core subset only in 1.0.7; host-operation opcodes (strings, JSON, file I/O, FFI, SQLite, `print_str`/`print_f`) are rejected by name, so this is not yet full Windows/macOS parity — Linux x86_64/AArch64 remain the full 116-opcode targets. Four new SQLite opcodes (`sqlite_open`/`sqlite_exec`/`sqlite_query`/`sqlite_close`, 0xd3–0xd6, capability `db`) use the system `libsqlite3` via dlopen in the interpreter and Linux native binaries; query results are JSON arrays of objects (100,000-row cap). Pmd Web gains an RFC 6455 WebSocket echo endpoint at `/ws` (text/binary echo, ping→pong, close handshake; not a programmable pub/sub bus) and built-in TLS termination via the system OpenSSL (`pmd serve --tls-cert PEM --tls-key PEM`; missing libssl is a startup error, never a silent plaintext fallback). GitHub Actions now runs a macOS/Windows/Ubuntu (x86_64 + ARM64) matrix that executes the PE/Mach-O/ELF outputs natively. The `.pd` binary format version 1.2 is unchanged; the ISA grows to 116 opcodes and MCP stays at 16 tools.
