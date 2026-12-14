[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — AI 에이전트를 위한 128비트 바이너리 프로그래밍 언어

**Pmd는 AI 에이전트가 작성하고, 검증하고, 실행하도록 설계된 바이너리 프로그래밍 언어입니다.** 프로그램은 고정 16바이트 명령 프레임의 그래프입니다. 정적 검증기가 실행 전에 구조, 경계, 타입, 호출 제한, 권한 부여를 검사하며, 기호 어셈블리 형식(`.pds`) 덕분에 사람과 에이전트 모두 읽기 쉽습니다.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.28](https://img.shields.io/badge/Version-1.0.28-informational.svg)](./CHANGELOG.md)

## 버전 기록

현재 릴리스: **Pmd 1.0.28**. 자세한 내용은 [CHANGELOG.md](./CHANGELOG.md)를 참조하세요.

| 버전 | 요약 |
|---|---|
| 1.0.28 | Cross-platform distribution: Windows x86_64 zip + macOS arm64/x86_64 tarballs in every release, Homebrew tap, Scoop bucket, install.ps1 with checksum verification, prepared winget/Chocolatey/AUR/Snap/nixpkgs manifests; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.27 | AI agent extensions: portable skill, Claude Code plugin + self-hosted marketplace, Codex plugin/skill, Cursor rules, VS Code extension (.vsix with LSP client + MCP provider), Gemini CLI extension, Cline rules; MCP tool annotations (read-only analysis vs destructive/open-world execution), pmd new scaffolds AGENTS.md + .mcp.json, MCP config samples fixed to command "pmd" + args ["mcp"]; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.26 | Correctness fixes: repair capability policy reads declared caps from the assembled program (cap whitespace variants cannot bypass --deny), native frame stack sized from declared call depth, MCP run keeps partial stdout, JSON -0 keeps its sign, arena seq_mod validation, suggest-only number-to-path/SQL conversions, packaged-asset audit; 293 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.25 | Repair-loop hardening measured on a 48-program broken-code corpus (oracle-judged, 54/54 with MCP parity); SQLite linked statically (vendored public-domain amalgamation 3.55.0) so cap db works in musl builds, AArch64 glibc asset, kv_store/repair_lab example apps, version-consistency audit gate; 285 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.24 | Application-hardening fixes and example applications: native x86_64 host-effect opcodes inside functions no longer segfault (segment stack alignment), interpreter stdout streams as lines print (survives runtime errors and FFI exit, ordered against FFI write), ZoneMap site detection no longer drops prunable sites after derived-vector filter-reduce, and examples/apps adds a REST+SQLite web app, CLI/JSON/FFI tools, and a data pipeline with independent acceptance suites; no new opcodes (116), binary format 1.2 unchanged, MCP still 22 tools, 301 tests. |
| 1.0.23 | Formal soundness verification: 21-opcode i64/bool core fragment with a typing-derivation proof object (`pmd-formal-proof/1`) re-derived by an independent checker (forged/resealed proofs rejected); theorem `core-soundness/1` — never stuck, completes or defined error within `(call_budget + 1) * frames` steps; `pmd formal`, MCP `formal`, certificate `formalEvidence`. Other 95 opcodes, native AOT, and host memory safety explicitly not covered; proof sketch, not a proof-assistant development. Full assessment of 100,000 frames about 92.7 ms, no run-time cost; MCP 22 tools, 273 tests, 116 opcodes, format 1.2. |
| 1.0.22 | Columnar execution: host typed-column engine over JSON/SQLite rows and arena buffers (f64/i64/bool/dictionary strings, validity bitmaps, zone-map block skipping, batched filter+aggregate, bit-identical sums, PMD_COLUMNAR=off row fallback; conversion cost and ~5-query break-even at 1M rows measured); MCP 21 tools, 265 tests, 116 opcodes, format 1.2. |
| 1.0.21 | ZoneMap block skipping (interpreter min/max metadata, generation-keyed, bit-identical, PMD_ZONEMAP=off); glibc dynamic Linux build + .deb Depends (musl dlopen limitation documented); empty-main AOT panic fix; MCP 20 tools, 258 tests, 116 opcodes, format 1.2. |
| 1.0.20 | 선형 스캔 레지스터 할당(네이티브 x86_64): 스칼라 값을 r8–r11에 배치, frame slot 스필, slot 저장 제거, `PMD_REGALLOC=off` 폴백; AArch64 그대로. 스칼라 커널 중앙값 11.19 → 10.25 ms(약 8%), 코드 크기 −2.3%(2,000 frame), 컴파일 +0.8 ms; difftest 10,000 + 네이티브 400. MCP 20개 도구, 251개 테스트, 116개 opcode, 포맷 1.2. |
| 1.0.19 | 확장 SIMD 연산자 융합(네이티브 x86_64): 최대 3개 f64 binop 융합 체인, filter-reduce와 map-reduce, 독립 AVX2 cmp/select; 전부 필터된 합 -0 수정. MCP 20개 도구, 246개 테스트. |
| 1.0.18 | 메인 코드 `vec<f64>` 버퍼의 버전 관리 메모리 소유권(`own`/`own_snapshot`/`own_mutate`, generation token); `pmd ownership` CLI + MCP `ownership`. MCP 20개 도구, 241개 테스트. |
| 1.0.17 | 하드웨어 스케줄 힌트 + 자동 하드웨어 튜닝(`pmd autotune`, oracle 검증 후보, CPU별 캐시). MCP 19개 도구, 229개 테스트. |
| 1.0.16 | Differential Testing Engine(`pmd difftest`), 증명 인증서의 bounds 증거, opt-in 명령별 telemetry. MCP 16 → 18개 도구, 테스트 210 → 220. |
| 1.0.15 | 기술 리뷰 릴리스(PMD-001..013): repair capability 승인, verifier 범위 밖 거부, 타입 인식 repair, 인증서 범위/변조 검사. |
| 1.0.12 / 1.0.11 | 성능 최적화(같은 세션: fib 5.14 → 3.57 ms, strings 10.41 → 6.32 ms, JSON 130.03 → 74.24 ms, 작은 배열 7.34 → 1.75 ms); agent harness(시뮬레이션 50/50)와 공정한 vector 비교. |
| 1.0.7 | Windows PE / macOS Mach-O 코어 부분집합 백엔드(59개 opcode), SQLite opcode, WebSocket echo `/ws`, `pmd serve` TLS 종료; ISA 116개 opcode, MCP 16개 도구. |
| | vector/JSON/작은 배열 성능: SSE2 폴백이 있는 AVX2 디스패치, 융합 reduce 체인; 11개 언어 벤치마크 기록. |
| 1.0.5 | Go `net/http`와의 HTTP 비교를 포함한 11개 언어 벤치마크, 실측 성능 수정. |
| 1.0.4 | 증명 인증서(`pmd certify`/`verify-cert`, 암호 서명 아님)와 결정적 record/replay. |
| 1.0.3 | 에이전트 분석 도구(`repair`/`audit`/`diff`/`budget`, 분석 대상을 실행하지 않음); MCP 12개 도구, 구조화된 진단, llms/AGENTS. |

[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## 주요 기능

- 112개 오퍼코드, 통일된 고정 프레임 형식(`.pd`, 바이너리 형식 버전 1.2), 실행 전 검증
- Linux x86_64와 AArch64를 완전히 지원하는 네이티브 AOT 컴파일러, SIMD 벡터 코드 생성
- Pmd Web: 핸들러를 Pmd 자체로 작성하는 HTTP/1.1 서버
- AWS Lambda 커스텀 런타임, 패키지 매니저, MCP·LSP 서버, 포매터, 프레임 단위 디버거
- 외부 크레이트 없음. 빌드에는 Cargo만 필요

**벤치마크와 AI 지원:** 같은 워크로드를 11개 언어로 측정(Pmd 인터프리터/네이티브, Rust, Go, C, C++, Java, Zig, Node, Deno, Bun, Python; 시작 포함 best of 5, 시작 행은 best of 20, 출력 일치 교차 확인; 전체 방법·표·한계는 `benchmarks/RESULTS.md`, `python3 benchmarks/bench.py`로 재현). 이번 측정은 기록과 다른, 더 바쁜 공유 호스트(AMD EPYC 9D64)에서 수행되어 절대 수치를 릴리스 간 직접 비교할 수 없다; `benchmarks/RESULTS.md`에는 같은 세션의 최적화 전후 측정도 기록되어 있다. ~20% 미만 차이는 동률로 본다. Pmd 네이티브는 vector(7.5 ms), 시작(0.6 ms), 배열 스캔(1.3 ms)에서 가장 빠르고 파일 쓰기+읽기는 Zig와 동률(93.6 대 94.0 ms)이다; fib(8.0 ms)는 C/C++/Zig/Rust/Go에 지고 Bun/Java/Node/Deno/Python을 이긴다; 문자열(18.8 ms)은 Go/C/Zig/Bun에 지고 Rust/C++/Java/Node/Deno/Python을 이긴다; JSON(201.5 ms)은 Go/Zig/Java/Node/Deno/Python을 이기고 Bun과 수작업 Rust/C/C++ 파서에 진다(동일 조건 아님 — RESULTS.md 참조); arrays(7.1 ms)는 Rust/Go/C/Zig에 진다. 단일 keep-alive 연결 HTTP: Pmd `/api/hello` 4964 req/s 대 Go `net/http` 4893(`/health` 5790 대 4996, `/` 3713 대 4649). 검증기는 100k 프레임 프로그램을 171.4 ms에 검사했다. MCP 서버는 구조화 진단(안정적인 오류 코드, 프레임/줄 위치, 수정 힌트)과 함께 **20개 도구** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`, `columnar`, `formal`)를 제공하고, AI 에이전트용 `llms.txt`, `llms-full.txt`, `AGENTS.md`, 실행 가능한 `examples/agent/` 프로그램도 갖춘다.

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


## 설치

[GitHub Releases](https://github.com/PMD-Lang/pmd/releases)에서 Pmd 1.0.28을 내려받으세요. Linux x86_64·AArch64 tarball과 Debian 패키지가 있으며 `SHA256SUMS`로 검증할 수 있습니다.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

현재 안정 버전은 1.0.28입니다. 전체 사양은 [SPEC.md](SPEC.md)(영어)를 참고하세요. 이 페이지는 요약입니다.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
