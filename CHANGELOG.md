# Changelog

All notable changes to Pmd Language are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html)
for the toolchain. The `.pd` binary format is versioned separately; see
`SPEC.md`.

## [Unreleased]

### Changed

- **Workbench hover smoothness**: hovering across frame/assembly/tracer rows or byte boxes no longer flickers. Hover renders are coalesced into one paint per animation frame, so the intermediate "restored selection" state between leaving one row and entering the next is never drawn; a late mouseleave can no longer clear a newer preview; unchanged byte values, decoder text and `aria-pressed` are not rewritten. The byte-box hover lift (`translateY`) that moved the hit area under the cursor and the bold-on-select that changed row text width are removed — highlight is paint-only (background/shadow/border, 70 ms transitions, disabled under `prefers-reduced-motion`), so the three panels (byte grid, assembly, tracer) track the cursor with zero layout movement. Verified with a Node DOM-stub test sweeping hover across rows and bytes within one frame (zero intermediate paints, exactly one final paint, 3-panel sync, restore, click commit). CSS cache-bust `v=20261212r`, JS `v=20261212n` on all 169 pages; build template synced.

- **Workbench two-way hover link**: hovering a byte box (B0–B15) now highlights the current frame's assembly and execution-tracer lines (amber `field-link` accent, distinct from the blue selection), emphasizes the whole field the byte belongs to (opcode/lane/flags/reserved/src A B4–B7/src B B8–B11/immediate B12–B15) and updates the byte decoder; hovering an assembly/tracer/hero line previews that frame's actual bytes in the grid plus its decode and synced lines. Leaving restores the committed selection, click/Enter still commits, and hover never scrolls the page or panels. Shared JS/CSS so all 12 homepages behave identically (15 frame rows, 30 duo rows, 16 byte boxes each); verified with a Node DOM-stub test (byte hover, row hover, combined hover, restore, click commit, zero scroll calls). CSS cache-bust `v=20261212q`, JS `v=20261212m` on all 169 pages; build template synced.

- **Readability pass**: dense prose blocks across all 169 pages / 12 languages split into shorter paragraphs at sentence boundaries and semicolon enumerations converted to bullet lists (`.dense-list` cards), with no content removed (word-level check vs previous version; only list punctuation changed). Prose measure capped at 76ch with 1.75 line-height and airier list spacing on desktop and mobile. Workbench clicks no longer scroll the page: mousedown/click are `preventDefault`-ed and keyboard focus uses `focus({preventScroll:true})`, so only the panels scroll.

- **Footer magic line**: `magic = b"PMDC" · binary format 1.2 · 128-bit frames` no longer wraps awkwardly mid-phrase in the footer brand column — the code pill and the `binary format 1.2 · 128-bit frames` meta are now separate flex items that sit on one line when space allows and break cleanly between pill and meta otherwise, on desktop and mobile across all 169 pages; build template synced.

- **Workbench interactivity fix**: every homepage frame row, assembly line, tracer line and byte box (B0–B15) is now clickable with clear hover lift/highlight; selecting any of them syncs highlight across hero panel, byte decoder, assembly and tracer, scrolls the synced lines into view, and updates the decoder (byte selection shows the field name, hex/decimal value and decoded field value). Full keyboard support: Tab focus with visible outline, Enter/Space to select, arrow keys to move between frames/bytes; `aria-pressed`/`role=button`/`aria-label` set on byte boxes. Verified with a Node DOM-stub test clicking/arrowing through all element types; structure confirmed on all 12 homepages (15 frame rows, 30 duo rows, 16 byte boxes each). CSS cache-bust `v=20261212p`, JS `v=20261212l` on all 169 pages; build template synced.

- **Accessibility + performance**: GitHub header button (`a.gh-btn`, icon-only on mobile) now has a localized `aria-label` in all 12 languages on all 169 pages; ISA filter inputs gained `label for=` association and localized `aria-label`; footer column headings changed h4→h3 so heading order no longer skips (verified: exactly one h1 per page, no heading-level skips, every icon-only link/button labelled, every input labelled, every image has alt). Performance: critical CSS (theme variables for light/dark, header/nav, hero, buttons; ~11.4 KB raw / ~3.0 KB gzip) is inlined in `<head>`, the full stylesheet loads asynchronously via `rel=preload` + onload swap with a `<noscript>` fallback (CSS cache-bust `v=20261212o`), and `site.js` stays `defer` — no render-blocking stylesheet remains in the HTML. Cloudflare Web Analytics beacon and email-decode scripts are injected by Cloudflare at the edge and are outside this repo's code; removing them requires Cloudflare dashboard settings, not a code change. Build template (`build_en.py`) synced.

- **FAQ accordion + schema.org knowledge graph**: homepage FAQ rebuilt in 12 languages (mono section label, large heading, Q01–Q08 accordion with smooth open/close, diamond toggle, light/dark/mobile; 8 truthful Q&As covering binary format, verifier scope, Rust/Go position, platform targets incl. Windows/macOS core subset, MCP usage, capabilities/audit/certificates, honest 1.0.6 benchmark wins/losses, install/license). JSON-LD added to all 169 pages: Organization, WebSite, ComputerLanguage (Pmd as a programming language), SoftwareApplication (1.0.12, downloadUrl, MIT OR Apache-2.0), SoftwareSourceCode, WebPage and BreadcrumbList with consistent @id/sameAs/inLanguage, plus FAQPage matching the visible FAQ on the 12 homepages. No invented Wikidata/DOI/ratings. Also fixed canonical URLs on 154 localized pages (they previously pointed at the English URL). CSS cache-bust `v=20261212n`, JS `v=20261212k`; build template (`build_en.py`/`build_en_pages1.py`) synced.

- **UI polish**: CTA button groups now use even flex gaps everywhere (homepage Install/MCP/llms.txt/llms-full.txt included, 12 languages), focus-visible outlines, overflow-wrap for long words/code, card-in-grid double margins removed, section heading rules cleaned, stats/frame rows no longer overflow on mobile, footer pill spacing and small-screen CTA stacking fixed; CSS cache-bust `v=20261212m` on all 169 pages.

- **Homepage sections**: stats strip (116 opcodes, 16 MCP tools, 0.6 ms startup, 7.5 ms vector), agent-tooling cards (repair, audit, semantic diff, budget, certificate, replay), benchmark mini-table with wins and losses from the 1.0.6 record, targets, spec, roadmap and install CTA sections, in 12 languages, light/dark, responsive; removed dense 1.0.4/1.0.5 release paragraphs from the homepage.

- **Hero + interactive workbench**: magic/release pills, two-color headline, live .pd binary panel with 15 real factorial frames (368 B, fact(10)=3628800); selecting a frame syncs the byte decoder (B0-B15 values), assembly and execution tracer, in 12 languages, light/dark and mobile stacked. Prepared (not switched) Pmd Web serving config in `deploy/` after verifying `pmd serve` on the real site tree.

- **Pill header + footer**: brand tile with official logo, `.pd` chip, v1.0.12 version pill, pill nav container, `/llms-full.txt` pill, language dropdown, theme toggle and gradient GitHub button; footer with brand/magic line (`magic = b"PMDC"` · binary format 1.2 · 128-bit frames), Specification & Docs column and AI Agent & LLM Discovery pills (llms.txt, llms-full.txt, /.well-known/mcp.json, sitemap.xml, robots.txt) in 12 languages, all 169 pages.
- **Layout standardization**: fixed 73 pages whose appended section sat outside the content container (full-bleed width); one consistent 1140px container for nav, content and footer, docs-style font/card polish, byte-box frame diagram and synced assembly/tracer panels on the homepage in 12 languages.

## [1.0.19] - 2026-12-13

- **Expanded SIMD operator fusion** (toolchain 1.0.19, native x86_64):
  fused chains of up to three consecutive f64 binops (external operand
  left or right) with an optional cmp+select_zero filter, ending in
  reduce_sum or a vector result, plus bare filter-reduce
  (cmp/select_zero/reduce_sum, no binop) and one-binop map-reduce;
  previously only binop/binop/cmp/select_zero/reduce_sum fused.
  Standalone AVX2 emission for vec cmp/select/select_zero (was an SSE2
  pair loop); SSE2/scalar fallbacks unchanged, width=2 cap still
  forces SSE2, fusion=off disables chain fusion with identical
  results. Fix: the fused scalar tail skipped filtered lanes, turning
  an all-filtered sum into -0 instead of +0; it now adds +0.0. No new
  opcode (116), binary format stays 1.2, MCP stays 20 tools, tests
  241 → 246. Difftest seed 20261213: 10,000/10,000 programs plus 200
  native passing (756 ms). Same-session native benchmarks (shared VM,
  AMD EPYC 9D25, 4 vCPU, AVX2; interleaved best/median of 15,
  identical output; medians at size 1M): chain3+filter-reduce 14.6 ms
  vs 35.0 ms on 1.0.18 and 122.3 ms with fusion=off, map-reduce 13.2
  vs 31.4/31.4, filter-reduce 13.4 vs 50.0/43.7, chain2 vector result
  43.5 vs 61.3/66.3, standalone cmp/select 72.2 vs 85.9 (level with
  fusion=off — standalone AVX2 is not fusion), old chain2+filter 14.3
  vs 14.7 (already fused). fusion=off is slower partly because
  intermediates allocate and are not freed. Regression gate
  fib/strings/JSON/vector/arrays/startup vs 1.0.18: no regression
  beyond noise. Scope: native x86_64 only — AArch64 NEON keeps the
  previous pattern and ordinary emission, Windows/macOS the core
  subset, interpreter unchanged; packed reduce_sum still
  reassociates; NaN lanes are dropped by the filter as unfused.
  Website: all 169 pages synced to 1.0.19 in 12 languages (What's
  new, changelog, benchmark table, roadmap, spec/MCP fusion sections,
  search indexes, llms.txt/llms-full.txt, .well-known/mcp.json,
  READMEs); historical 1.0.18 entries kept. CSS unchanged
  (`style.css?v=20261213b`), keeping the full-width prose fix.

## [1.0.18] - 2026-12-13

- **Versioned memory ownership** (toolchain 1.0.18): owned `vec<f64>`
  buffers in main code (`own NAME vec_f64 COUNT gen KIND`),
  immutable snapshots with generation tokens (`own_snapshot`) and
  token-consuming mutation (`own_mutate`); the verifier rejects
  stale tokens, alias conflicts, double mutation, snapshots after
  mutation, mutation in loops, and conditional mutation followed by
  further mutation. Runtime generation checks are always on; the
  host `OwnedVec` API is thread-safe. Scope is `vec<f64>` buffers
  only, not the whole heap. New `pmd ownership <file> [--json]` CLI
  and MCP `ownership` tool. MCP 20 tools, 241 tests, no new opcode
  (116), binary format stays 1.2 (arena kind=1 plus a flags byte;
  older verifiers fail closed). Difftest seed 20261213:
  10,000/10,000 programs plus 200 native passing; same-session
  benchmarks vs 1.0.17 show no workload regressing beyond noise,
  with the interpreter mutate chain honestly slower than a plain
  add chain (~2.1x, cloning). Website: all 169 pages synced to
  1.0.18 in 12 languages (What's new, changelog, benchmark,
  roadmap, MCP/CLI/spec ownership sections, search indexes,
  llms.txt/llms-full.txt, .well-known/mcp.json, READMEs);
  historical 1.0.17 entries kept. CSS unchanged
  (`style.css?v=20261213b`), keeping the full-width prose fix. The
  site continues to be served by the Pmd binary itself
  (`pmd serve`, 1.0.18).

## [1.0.17] - 2026-12-13

- **Hardware schedule hints + automatic hardware tuning** (toolchain
  1.0.17): optional `schedule` directive / `--schedule` /
  `PMD_SCHEDULE` advice-only hints (bit-identical results, binary
  format 1.2 unchanged) and `pmd autotune` + MCP `autotune` with
  oracle-verified candidates and a per-CPU cache. MCP 19 tools,
  229 tests. Website: all 169 pages synced to 1.0.17 in 12
  languages; prose now spans the full container width (the 76ch
  measure left a blank right column on desktop), keeping the
  What's-new grid fix; CSS cache-bust `style.css?v=20261213b`.
  The site continues to be served by the Pmd binary itself
  (`pmd serve`, 1.0.17).

## [1.0.16] - 2026-12-12

- Differential Testing Engine: `pmd difftest [--seed N] [--count N] [--native N] [--json]` (also the MCP tool `difftest`) generates seeded programs and compares execution paths; the acceptance run passed 10,000 programs at seed 20261212 plus 200 native x86_64 programs.
- Static bounds evidence in proof certificates: `boundsEvidence` records which accesses are `proven_safe` and which stay `runtime_checked`, and `verify-cert` recomputes it. That is evidence about bounds checks, not a whole-program memory-safety proof.
- Opt-in per-instruction telemetry: `pmd telemetry <file>` (also the MCP tool `telemetry`). Measured overhead: fib +1.3%/+1.5%, strings +1.3%/+0.7%, JSON within noise. MCP grows from 16 to 18 tools and the test suite from 210 to 220 tests; the opcode count stays 116 and the binary format stays 1.2.
- Not yet shipped: schedule hints, autotuning, versioned ownership, expanded SIMD fusion, linear-scan register allocation, ZoneMap/columnar storage, and a formal soundness proof.
- Version synchronized to 1.0.16 across all 169 pages / 12 languages, schema, install/download, search index, llms.txt/llms-full.txt, .well-known/mcp.json and READMEs; historical 1.0.15/1.0.14/1.0.13/1.0.12/1.0.11 entries kept.

## [1.0.15] - 2026-12-12

- Technical-review release (PMD-001..013): repair no longer widens capabilities by default — explicit approval required, deny always wins, with an audit trail; the verifier rejects statically proven out-of-bounds array indices; type-aware repair; proof-certificate scope and tamper checks; SQLite loader diagnostics; differential/fuzz tests; honest limitations documented, no token-saving figure claimed.
- Version synchronized to 1.0.15 across all 169 pages / 12 languages, schema, install/download, search index, llms.txt/llms-full.txt and READMEs; historical 1.0.14/1.0.13/1.0.12/1.0.11 entries kept.

## [1.0.14] - 2026-12-12

- Windows PE encoding and core-subset fixes, SQLite in the Windows interpreter, .well-known serving in pmd serve, and interpreter/native performance gains (interpreter fib 475.8 → 195.7 ms, same-session).
- Version synchronized to 1.0.14 across all 169 pages / 12 languages, schema, install/download, search index, llms.txt/llms-full.txt and READMEs; historical entries kept.

## [1.0.13] - 2026-12-12

- Proof pack: reproducible clean-source build, this website served by Pmd itself, a Pmd JSON API backed by SQLite, and an HTTP load test (2000 requests, concurrency 16, zero errors; loopback on a shared VM — re-run before quoting).
- macOS/Windows CI fixes: versioned OpenSSL names only (libcrypto abort), Mach-O bind opcodes/CodeDirectory, Windows LSP/git `file://` path normalization. No test skipped; native confirmation via GitHub Actions.
- Version synchronized to 1.0.13 across all 169 pages / 12 languages, schema, install/download, search index, llms.txt/llms-full.txt and READMEs; historical entries kept.

## [1.0.12] - 2026-12-12

- Performance optimizations in 1.0.12, same-session before/after: fib 5.14 → 3.57 ms, strings 10.41 → 6.32 ms, JSON 130.03 → 74.24 ms, small arrays 7.34 → 1.75 ms.
- Caveat: best-of-9 in the same session on a noisy shared VM — treat small differences as ties and re-run on your own hardware.
- Version synchronized to Pmd 1.0.12 across all 169 pages and 12 languages (brand/release pill, schema.org JSON-LD, install/download links, homepage What's new, benchmark pages, search indexes, llms files, READMEs in 12 languages, `.well-known/mcp.json`, SECURITY, CITATION, build templates); historical changelog entries for 1.0.11, 1.0.10 and 1.0.9 are kept as release history.

## [1.0.11] - 2026-12-12

- 1.0.11 added an agent harness; in simulated evaluation it completed 50/50 tasks (simulated, not a real-world guarantee).
- 1.0.11 fair vector comparison: Pmd 7.7 ms vs Rust 9.2 ms vs C 17.5 ms.

## [1.0.10] - 2026-12-12

- Version sync to Pmd 1.0.10 across all 169 pages and 12 languages
  (brand/release pill, schema.org JSON-LD, install links, llms files,
  search indexes, READMEs, `.well-known/mcp.json`, SECURITY, CITATION);
  homepage "What's new" and changelog updated in 12 languages with the
  per-platform FFI system-library fix, Windows-path escaping in
  generated `.pds` source, and multi-platform CI. Footer magic line is
  now a single pill like the hero (`magic = b"PMDC" · binary format 1.2
  · 128-bit frames`) on all 169 pages, wrapping cleanly on mobile;
  CSS cache-bust `v=20261212s`, build templates synced.

## [1.0.9] - 2026-12-12

- Version sync to Pmd 1.0.9 across all 169 pages and 12 languages
  (brand/release pill, schema.org JSON-LD, install links, llms files);
  homepage "What's new" updated from 1.0.7 to 1.0.9 with the CI fixes
  (macOS HTTP blocking sockets, per-platform FFI system libraries,
  Windows Lambda bootstrap.cmd).

## [1.0.8] - 2026-12-12

CI clippy fix for ARM, macOS and Windows (cfg-gated native test helpers); no language changes. Version sync to Pmd 1.0.8 across all 169 pages and 12 languages, including the homepage "What's new", meta/schema descriptions, search indexes, install/roadmap/spec/ISA pages, READMEs, `.well-known/mcp.json` and SECURITY supported versions; benchmark/whitepaper figures correctly attributed to the 1.0.6 record.

## [1.0.7] - 2026-12-12

**Windows/macOS backends, SQLite, WebSocket and TLS.** `pmd build --target windows-x86_64` emits a PE32+ console executable (kernel32 imports: VirtualAlloc, GetStdHandle, WriteFile, ExitProcess) and `--target macos-arm64` emits a Mach-O arm64 executable (libSystem `_mmap`/`_write`/`_exit`, ad-hoc code signature). Both cover the 59-opcode inline core subset only in 1.0.7; host-operation opcodes (strings, JSON, file I/O, FFI, SQLite, `print_str`/`print_f`) are rejected by name, so this is not yet full Windows/macOS parity — Linux x86_64/AArch64 remain the full 116-opcode targets. Four new SQLite opcodes (`sqlite_open`/`sqlite_exec`/`sqlite_query`/`sqlite_close`, 0xd3–0xd6, capability `db`) use the system `libsqlite3` via dlopen in the interpreter and Linux native binaries; query results are JSON arrays of objects (100,000-row cap). Pmd Web gains an RFC 6455 WebSocket echo endpoint at `/ws` (text/binary echo, ping→pong, close handshake; not a programmable pub/sub bus) and built-in TLS termination via the system OpenSSL (`pmd serve --tls-cert PEM --tls-key PEM`; missing libssl is a startup error, never a silent plaintext fallback). GitHub Actions now runs a macOS/Windows/Ubuntu (x86_64 + ARM64) matrix that executes the PE/Mach-O/ELF outputs natively. The `.pd` binary format version 1.2 is unchanged; the ISA grows to 116 opcodes and MCP stays at 16 tools.

## [1.0.6] - 2026-12-12

### Changed

- **Benchmark pages updated to the 1.0.6 recorded run** in all 12
  languages: AVX2 dispatch + vector loop fusion (vector native
  7.5 ms, fastest in the 11-language table), JSON zero-copy/chunked
  fast paths, small-array in-place set + stack scratch. The run
  was on a different, busier shared host (AMD EPYC 9D64) than the
  1.0.5 record, so absolute numbers are not comparable across
  releases; the Benchmarks page and `benchmarks/RESULTS.md` in
  the code repository state this and record same-session
  before/after measurements. Homepage, Changelog and Whitepaper
  pages carry the same numbers, including where Pmd still loses
  (fib, strings, JSON vs Bun, arrays vs Rust/Go/C/Zig).
- **Version synchronized to 1.0.6** across all 169 pages, README
  in 12 languages, `llms.txt`/`llms-full.txt`, CITATION and the
  MCP well-known manifest. Historical 1.0.5 sections remain as
  release history.

## [1.0.5] - 2026-12-12

### Added

- **Website light/dark theme** on all 169 pages (header toggle, choice
  remembered in localStorage, default follows prefers-color-scheme,
  no flash of wrong theme), with a light-theme logo variant.
- **Website ISA, Spec, Stdlib and Whitepaper pages rewritten** from the
  current specification (PMDC magic, binary format version 1.2, 112 opcodes,
  MCP 16 tools, proof certificates and replay) in all 12 languages;
  homepage, Roadmap, About, CLI and Benchmark pages synchronized.

Cross-language benchmarks (11 languages) and optimizations. The
`.pd` format (v1.2), the 112-opcode instruction set, the verifier
rules, and the MCP server (16 tools) are unchanged.

### Changed

- **Native file I/O**: write+read 44B x2000 went from 81.1 ms (0.4x vs
  the interpreter) to 30.2 ms — second only to Zig (28.7) in the
  cross-language table (Rust 31.3, C 34.1, interpreter 38.0, Go 53.2).
- **Interpreter array scan**: 2,508.5 ms → 17.2 ms (~146x); arrays are
  no longer cloned on every read.
- **AOT validity-check elision + stack argument lists**: native
  fib(27) 20.4 ms → 4.9 ms.
- **HTTP direct handler**: Pmd Web `/api/hello` 3,244 → 9,564 req/s.
- **`rep movsb` bulk copies** in native code; **vector unrolling**
  (no measured gain claimed).

### Benchmarks

- Same workloads in Pmd (interpreter + native), Rust, Go, C, C++,
  Java, Zig, Node, Deno, Bun and Python, measured 2026-12-12 on an
  AMD EPYC 9D25 (4 vCPU, Ubuntu 24.04.5, shared VM), best of 5
  including process startup, outputs cross-checked. Versions:
  rustc 1.100.1, Go 1.27.5, gcc/g++ 13.3.0 -O2, OpenJDK 25.0.5.1,
  Zig 0.17.1, Node v24.22.1, Deno 2.9.9, Bun 1.4.4, Python 3.12.3.
  Full table on https://pmdlang.com/benchmark/ and in
  `benchmarks/RESULTS.md`. Caveats: JSON in Rust/C/C++/Java uses
  hand-rolled minimal parsers (not like-for-like); Java includes JVM
  startup + JIT; file I/O on tmpfs; shared-VM noise.
- HTTP: Pmd Web `/api/hello` 9,564 req/s, `/health` 10,201, `/` 7,991;
  Go `net/http` 10,531 / 11,064 / 11,139 — Go is faster on all three
  endpoints, closest on `/health`.
- Verifier: 100k frames in 133.7 ms. Compile: `pmd build` fib in
  2.4 ms (4,104-byte binary) vs rustc 0.12 s, go build 0.09 s,
  gcc 0.09 s, zig 24.05 s.

## [1.0.4] - 2026-12-12

Proof certificates and deterministic replay: `pmd certify` /
`pmd verify-cert` and `pmd record` / `pmd replay`, as CLI subcommands
and MCP tools (the MCP server grows from 12 to 16 tools: `certify`,
`verify_cert`, `record`, `replay`). The `.pd` format (v1.2), the
112-opcode instruction set, and the verifier rules are unchanged.

### Added

- **Proof certificate** (`pmd certify <file> [--out FILE] [--json]`,
  MCP `certify`): issue a JSON certificate for a program that
  verifies — canonical fingerprint, SHA-256 of the encoded `.pd`,
  declared vs used capabilities, every effect site, declared limits,
  verifier version, sealed with a digest (default out:
  `<file>.cert.json`). Does not execute the program.
- **Certificate check** (`pmd verify-cert <file> <cert.json> [--json]`,
  MCP `verify_cert`): independently re-verify the program and
  recompute every field; tampering, a different program, a different
  capability set, or raised limits are invalid, exit 1. Honest limit:
  a certificate is not a cryptographic signature — there is no key,
  so anyone can certify a program that truly verifies, but it cannot
  validate for a different program, capability set, or limits.
- **Effect recording** (`pmd record <file> [--out FILE] [--json]
  [--call FN --arg S ...]`, MCP `record`): run in the interpreter
  recording every clock/random/file/FFI/print effect into a
  hash-chained recording (default out: `<file>.recording.json`);
  `--call` records one handler/function call. Recordings contain
  effect data — treat them as sensitive.
- **Deterministic replay** (`pmd replay <file> <recording.json>
  [--json]`, MCP `replay`): recorded effect outputs are fed back
  without reading the clock/RNG, touching files, or calling FFI;
  divergence exits 1. Interpreter-only — native binaries do not
  record/replay.

## [1.0.3] - 2026-12-12

Agent analysis tools: four machine-readable answers about a program —
repair, audit, diff, budget — as CLI subcommands and MCP tools (the
MCP server grows from 8 to 12 tools). None of them executes the
program it analyzes. The `.pd` format (v1.2), the 112-opcode
instruction set, and the verifier rules are unchanged from 1.0.2.

### Added

- **Repair loop** (`pmd repair <file> [--json] [--max-rounds N]
  [--write] [--out FILE]`, MCP `repair`): feed it a broken program
  and get, per round, the structured diagnostic plus concrete
  machine-readable patches (`kind`, `description`, `line`,
  `before`/`after`, `applied`). Safe, unambiguous fixes are applied
  automatically and re-checked until the program verifies (default
  8 rounds, max 32): `add_capability` (declare a required
  capability), `fix_opcode` / `fix_capability_name` (unique closest
  name within edit distance 2 — `prnt_i` → `print_i`, while
  ambiguous `add` is only suggested, never applied). Everything
  else is a suggestion patch for the agent: `swap_lane_opcode`
  (`add_f` → `add_i`), `insert_conversion`, `fix_value_name`,
  `clamp_limit`, `manual`. `--write`/`--out` save only a verifying
  result; exit code 1 when the program was not repaired. A `.pd`
  input is decompiled first.
- **Capability audit** (`pmd audit <file> [--json] [--allow a,b]
  [--deny a,b] [--fail-on-unused]`, MCP `audit`): declared vs
  actually used capabilities, unused declarations, used-but-
  undeclared (never-verified `.pd` only), and every effect site —
  frame, opcode, capability, literal file path or FFI
  `library:symbol` when statically known (`net` counts as used for
  an HTTP `handle`). Policy verdict for CI with exit code 1 on
  violation; unknown capability names in a policy are an error,
  never a silent pass.
- **Semantic diff / fingerprint** (`pmd diff <a> <b> [--json]
  [--fail-on-diff]`, MCP `diff`): canonical SHA-256 fingerprint of
  the frame graph — per-frame hashes cover opcode, segment
  signature, operand frame hashes (Merkle-style through the SSA
  graph), and resolved immediates, so comments, source lines, SSA
  names, and pool ordering are invisible while value/operand/effect
  changes propagate downstream. The diff reports opcode-mix delta,
  capability/function/signature/global/limit changes, frames
  added/removed, and behavior-risk flags (capability widened,
  signature removed/changed, new effect sites, limits raised).
  SHA-256 is implemented in-tree (no external crates) and checked
  against the standard test vectors.
- **Budget estimate** (`pmd budget <file> [--json] [--max-frames N]
  [--max-executed-frames N] [--max-arena-bytes N]
  [--max-call-depth N] [--max-call-budget N] [--strict-unknown]`,
  MCP `budget`): frame counts, estimated executed frames (constant
  loop counts folded, including nesting and constant arithmetic;
  non-recursive calls expanded; an upper bound when jumps skip
  frames), estimated calls, static call depth, recursive functions,
  loop bounds, and arena/string/frame memory, with a verdict
  against caller-supplied budgets (exit 1 over budget). Runtime
  loop counts, recursion, and closure calls are reported as
  unknown with reasons, never as zero.
- **Documentation updated in all 12 languages:** README and
  `docs/i18n/` summaries describe the four analysis tools and the
  12-tool MCP server in each language; `SPEC.md` gains §16 (agent
  analysis tools), and `AGENTS.md`, `llms.txt`, and `llms-full.txt`
  teach agents when to reach for each tool. Benchmark figures are
  unchanged and still attributed to the recorded 1.0.2 run in
  `benchmarks/RESULTS.md`.

### Changed

- Test suite grown to 156 tests, including `tests/agent_tools.rs`
  (repair-to-pass simulation, audit policy, fingerprint/diff,
  budget verdicts, MCP tools, CLI exit codes).
- Release packaging rebuilt for 1.0.3: musl-static x86_64 and
  AArch64 tarballs, the amd64 `.deb`, and `SHA256SUMS`, via
  `scripts/package-release.sh`; `install.sh` pins 1.0.3 by default.

## [1.0.2] - 2026-12-12

Benchmarks and first-class AI-agent support: a reproducible benchmark
suite with published results, an expanded MCP server, structured
diagnostics, and agent-facing documentation. The `.pd` format (v1.2),
the 112-opcode instruction set, and the verifier rules are unchanged
from 1.0.1.

### Added

- **Benchmark suite** (`benchmarks/bench.py`): one script that measures
  the interpreter against AOT native code (recursion, strings, JSON,
  vectors, arrays, file I/O, startup), the same workloads against
  Rust (`rustc -O`), Node, and Python, Pmd Web HTTP throughput/latency,
  verifier scaling (1k/10k/100k frames), compile time, and binary
  size. Every implementation of a workload must produce identical
  output or the run aborts. Go is reported as not measured when no
  `go` binary is present.
- **Published results** (`benchmarks/RESULTS.md`): the recorded
  2026-12-12 run on a shared AMD EPYC VM (best of 5, process startup
  included), with method and limitations stated plainly. Headlines:
  native vs interpreter — fib(27) 22.4x, strings 10.7x, small-array
  churn 7.4x, JSON 2.1x, vectors 1.8x, startup 0.2 ms, and native
  loses file I/O (0.4x); Pmd Web `/api/hello` at 2,948 req/s (single
  keep-alive connection, Python client); the verifier checked a
  generated 100k-frame program in 246 ms; `pmd build` compiles a
  small program to a static native binary in ~2 ms (8.2-98 KB).
  README (English and Vietnamese) and the website carry the same
  numbers, including where Pmd loses.
- **MCP server expanded to 8 tools** (`pmd mcp`): `check`, `run`,
  `inspect`, `fmt`, and `decompile` are joined by `new` (scaffold a
  hello/web/lambda project, returning the files or writing them to an
  explicit path), `benchmark` (time interpreter vs native, with
  output-match checking), and `explain` (explain a program's
  structure, or an error's code, position, and fix). Resources now
  also include `pmd://llms`, `pmd://llms-full`, `pmd://agents`, and
  `pmd://examples/agent/*`; the `write-program`, `review-program`,
  `explain-program`, and `fix-program` prompts point at them.
- **Structured diagnostics:** assembler, verifier, and runtime errors
  are classified into a `Diagnostic` with a stable machine-readable
  code (`PMD_CAPABILITY`, `PMD_SSA_ORDER`, `PMD_LANE_MISMATCH`,
  `PMD_UNKNOWN_OPCODE`, and more), the frame and/or source-line
  position when known, and a concrete fix hint when one can be
  derived. MCP tool failures return this as `structuredContent`
  (`ok: false`, `error`, `code`, `frame`/`line`, `hint`); plain-text
  CLI errors carry the same information as `(source line N)` plus a
  `; hint: ...` suffix, and the LSP publishes the same diagnostics.
- **Agent-facing documentation:** `llms.txt` (summary) and
  `llms-full.txt` (full reference: all 112 opcodes, lanes, CLI,
  web/Lambda contracts, examples) at the repository root, and
  `AGENTS.md` — the short operating manual for writing correct
  `.pds` (core syntax, capabilities, the check/run/build workflow,
  common errors and fixes). All three are embedded as MCP resources.
- **Agent examples** (`examples/agent/`): small complete `.pds`
  programs written the way an agent should write Pmd — `hello.pds`,
  `web_handler.pds`, `json_api.pds`, and `file_io.pds` — each also
  served as an MCP resource.
- **Documentation updated in all 12 languages:** README and
  `docs/i18n/` summaries carry the 1.0.2 benchmark figures and the
  AI-support summary in each language; version references bumped
  across install guides, `CITATION.cff`, `.zenodo.json`, and the
  AWS/NVIDIA application drafts.

### Changed

- Test suite grown to 136 tests, including MCP agent-tool coverage
  (`tests/mcp_agent.rs`).
- Release packaging rebuilt for 1.0.2: musl-static x86_64 and
  AArch64 tarballs, the amd64 `.deb`, and `SHA256SUMS`, via
  `scripts/package-release.sh`; `install.sh` pins 1.0.2 by default.

## [1.0.1] - 2026-12-12

First public release of Pmd Language, by Pham Van Thuong
(&lt;thuong@pmdlang.com&gt;). Website: <https://pmdlang.com>.
Repository: <https://github.com/PMD-Lang/pmd>.

### Added

- **Language and format.** The `.pd` binary format (version 1.2): programs
  are graphs of fixed 16-byte instruction frames, with a symbolic `.pds`
  assembler form that assembles to `.pd` and decompiles back. A static
  verifier checks SSA order, bounds, type lanes, function signatures,
  recursion and call-budget limits, and capability grants before anything
  executes.
- **112 opcodes** covering arithmetic, control flow, functions with
  bounded recursion, closures with captures, module globals and constants,
  `result_i64` with error propagation, strings, bytes, arrays, and JSON.
- **Capability-gated effects.** Console, file read/write, clock, random,
  TCP networking, and C-ABI FFI are each behind an explicit capability
  grant declared in the program header and enforced by the verifier.
- **Interpreter** in the single `pmd` binary (`pmd run`, `pmd check`,
  `pmd inspect`, `pmd decompile`).
- **Native AOT compiler** (`pmd build --target x86_64` / `--target
  aarch64`) covering all 112 opcodes on both Linux targets, emitting
  static, self-contained executables, with SIMD vector code generation
  (SSE2 on x86_64, NEON on AArch64) and a huge-page-backed heap.
- **Pmd Web** (`pmd new --web`, `pmd serve`): an HTTP/1.1 server with
  keep-alive, chunked request and response bodies, custom handler
  headers, gzip, static files, and JSON APIs, with handlers written in
  Pmd. TLS is terminated by a reverse proxy; samples are included.
- **AWS Lambda** custom runtime scaffolding (`pmd new --lambda`) and a
  local runtime-API runner (`pmd lambda-run`).
- **Package manager** (`pmd install`, `pmd publish`) with path, registry,
  and git dependencies, exact version pins, immutable published versions,
  and a checksum lockfile (`pmd.lock`, verified with `--locked`).
- **Agent and editor tooling:** an MCP server over stdio (`pmd mcp`) with
  tools, resources, and prompts; an LSP server (`pmd lsp`) with
  diagnostics, formatting, completion, hover, and go-to-definition; a
  `.pds` formatter (`pmd fmt`); and a frame-level debugger and tracer
  (`pmd debug`, `pmd trace`).
- **Project scaffolding** (`pmd new`) for plain, web, and Lambda projects.
- **Release packaging:** Linux tarballs for x86_64 and AArch64, an amd64
  `.deb` package, `SHA256SUMS` for verification, and `install.sh`.
  Building from source needs only Cargo; the toolchain has no external
  crate dependencies.
- **Documentation** in 12 languages, plus `SPEC.md` as the normative
  description of the format, opcodes, and verifier rules.

### Licensing

- Dual-licensed under **MIT OR Apache-2.0**; see `LICENSE-MIT`,
  `LICENSE-APACHE`, and `NOTICE`. The Pmd name and logo are covered by
  `TRADEMARK.md`.

[Unreleased]: https://github.com/PMD-Lang/pmd/compare/v1.0.3...HEAD
[1.0.3]: https://github.com/PMD-Lang/pmd/releases/tag/v1.0.3
[1.0.2]: https://github.com/PMD-Lang/pmd/releases/tag/v1.0.2
[1.0.1]: https://github.com/PMD-Lang/pmd/releases/tag/v1.0.1
