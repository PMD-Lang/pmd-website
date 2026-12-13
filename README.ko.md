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
[![Version: 1.0.19](https://img.shields.io/badge/Version-1.0.19-informational.svg)](./CHANGELOG.md)

**Pmd 1.0.19:** 확장 SIMD 연산자 융합(네이티브 x86_64): 최대 3개의 연속 f64 binop(외부 피연산자는 왼쪽 또는 오른쪽) 융합 체인과 선택적 cmp+select_zero 필터, reduce_sum 또는 벡터 결과로 종료. 맨 filter-reduce와 binop 1개 map-reduce 추가 — 이전에는 binop/binop/cmp/select_zero/reduce_sum만 융합됐습니다. 독립 vec cmp/select/select_zero는 이제 AVX2를 생성합니다(이전에는 SSE2 쌍 루프). SSE2/스칼라 폴백은 그대로이고 width=2는 SSE2를 강제하며 fusion=off 결과는 동일합니다. 수정: 모든 레인이 필터된 융합 합이 +0이 아닌 -0이 될 수 있었습니다. 새 opcode 없음(116), 바이너리 형식 1.2 유지, MCP 20개 도구 유지, 테스트 241 → 246. seed 20261213 difftest: 10,000/10,000개 프로그램과 네이티브 200개 통과(756 ms). 크기 1M 동일 세션 네이티브 중앙값: chain3+filter-reduce 14.6 ms 대 1.0.18의 35.0 ms, map-reduce 13.2 대 31.4, filter-reduce 13.4 대 50.0, 독립 cmp/select 72.2 대 85.9. 이미 융합됐던 이전 체인은 거의 동등하고(14.3 대 14.7) fusion=off가 느린 것은 중간 결과가 할당 후 해제되지 않기 때문이기도 합니다. 범위는 네이티브 x86_64 전용이며 AArch64 NEON은 이전 패턴을 유지하고 인터프리터는 변하지 않았습니다.

**Pmd 1.0.18:** 버전 관리 메모리 소유권: 메인 코드의 소유 `vec<f64>` 버퍼(`own NAME vec_f64 COUNT gen KIND`), generation token이 있는 불변 스냅샷(`%s = own_snapshot NAME`), token을 소비하는 mutation(`%n = own_mutate %token %vec`, 다음 세대 token 반환). 검증기는 오래된 token, 별칭 충돌, 이중 mutation, mutation 후 스냅샷, 루프 안 mutation, 조건부 mutation 후 추가 mutation을 거부합니다. 런타임 generation 검사는 항상 켜져 있으며 호스트 `OwnedVec` API는 스레드 안전합니다(하나의 token을 두고 경쟁하는 두 스레드 중 하나만 승리). 범위는 `vec<f64>` 버퍼만이며 전체 힙이 아닙니다. 새 `pmd ownership <file> [--json]` CLI와 MCP `ownership` 도구: MCP는 19개에서 20개 도구로, 테스트 스위트는 229개에서 241개 테스트로. 새 opcode 없음(116), 바이너리 형식 1.2 유지(arena kind=1과 flags 바이트; 이전 검증기는 fail-closed). seed 20261213 difftest: 10,000/10,000개 프로그램과 네이티브 200개 통과. 1.0.17과의 동일 세션 벤치마크에서는 노이즈를 넘는 후퇴가 없으며, 인터프리터 mutate 체인은 솔직히 일반 덧셈 체인보다 느립니다(약 2.1배, 복제 때문).

**Pmd 1.0.17:** 하드웨어 스케줄 힌트(선택적 `schedule width 4 chunk 8192 workers 2 align 32 locality stream fusion on` 지시문, `pmd run/build --schedule SPEC`, `PMD_SCHEDULE` 호스트 재정의; 조언일 뿐, 결과는 비트 단위 동일, 바이너리 형식 1.2 불변)와 자동 하드웨어 튜닝(`pmd autotune`, MCP 도구 `autotune`이기도 함; 후보는 승리하기 전에 스칼라 oracle로 검증되며, 승자는 CPU + 컴파일러 버전 + 워크로드 크기별로 캐시됩니다). MCP는 18개에서 19개 도구로, 테스트 스위트는 220개에서 229개 테스트로.

**Pmd 1.0.16:** Differential Testing Engine: `pmd difftest [--seed N] [--count N] [--native N] [--json]`(MCP 도구 `difftest`이기도 함)은 시드로 프로그램을 생성하고 실행 경로를 비교합니다. 인수 실측에서는 시드 20261212로 10,000개 프로그램과 네이티브 x86_64 200개 프로그램이 모두 통과했습니다. 증명 인증서 안의 정적 경계 증거: `boundsEvidence`는 어떤 접근이 `proven_safe`이고 어떤 접근이 `runtime_checked`로 남는지를 기록하며, `verify-cert`가 이를 다시 계산합니다. 이는 경계 검사에 대한 증거이지 프로그램 전체의 메모리 안전성 증명은 아닙니다. 옵트인 명령 단위 telemetry: `pmd telemetry <file>`(MCP 도구 `telemetry`이기도 함). 실측 오버헤드는 fib +1.3%/+1.5%, strings +1.3%/+0.7%, JSON은 노이즈 범위 안입니다. MCP는 16개에서 19개 도구로, 테스트 스위트는 210개에서 220개 테스트로 늘었습니다. opcode는 116개 그대로, 바이너리 포맷은 1.2 그대로입니다.

**Pmd 1.0.15:** 기술 리뷰 대응 릴리스(PMD-001..013): repair는 기본적으로 capability를 확장하지 않습니다 — 명시적 승인이 필요하고 deny가 항상 우선하며 감사 기록이 남습니다. verifier는 정적으로 증명 가능한 배열 범위 초과 인덱스를 거부하고, 타입 인식 repair, proof certificate 범위·변조 검사, SQLite 로더 진단, differential/fuzz 테스트를 추가했습니다. 한계를 정직하게 문서화하고 token 절감 수치는 주장하지 않습니다。

**Pmd 1.0.12 / 1.0.11:** 1.0.12 성능 최적화, 같은 세션 전후 비교: fib 5.14 → 3.57 ms, strings 10.41 → 6.32 ms, JSON 130.03 → 74.24 ms, small arrays 7.34 → 1.75 ms. 1.0.11에 agent harness 추가; 시뮬레이션 평가에서 50/50 작업 완료(시뮬레이션이며 실제 환경 보장은 아님). 1.0.11 공정한 vector 비교: Pmd 7.7 ms, Rust 9.2 ms, C 17.5 ms. 주의: 노이즈가 많은 공유 VM에서 같은 세션 best-of-9 — 작은 차이는 동률로 보고 본인 하드웨어에서 다시 실행하세요.
[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## 주요 기능

- 112개 오퍼코드, 통일된 고정 프레임 형식(`.pd`, 바이너리 형식 버전 1.2), 실행 전 검증
- Linux x86_64와 AArch64를 완전히 지원하는 네이티브 AOT 컴파일러, SIMD 벡터 코드 생성
- Pmd Web: 핸들러를 Pmd 자체로 작성하는 HTTP/1.1 서버
- AWS Lambda 커스텀 런타임, 패키지 매니저, MCP·LSP 서버, 포매터, 프레임 단위 디버거
- 외부 크레이트 없음. 빌드에는 Cargo만 필요

**벤치마크와 AI 지원(1.0.6):** 같은 워크로드를 11개 언어로 측정(Pmd 인터프리터/네이티브, Rust, Go, C, C++, Java, Zig, Node, Deno, Bun, Python; 시작 포함 best of 5, 시작 행은 best of 20, 출력 일치 교차 확인; 전체 방법·표·한계는 `benchmarks/RESULTS.md`, `python3 benchmarks/bench.py`로 재현). 이번 측정은 1.0.6 기록과 다른, 더 바쁜 공유 호스트(AMD EPYC 9D64)에서 수행되어 절대 수치를 릴리스 간 직접 비교할 수 없다; `benchmarks/RESULTS.md`에는 같은 세션의 최적화 전후 측정도 기록되어 있다. ~20% 미만 차이는 동률로 본다. Pmd 네이티브는 vector(7.5 ms), 시작(0.6 ms), 배열 스캔(1.3 ms)에서 가장 빠르고 파일 쓰기+읽기는 Zig와 동률(93.6 대 94.0 ms)이다; fib(8.0 ms)는 C/C++/Zig/Rust/Go에 지고 Bun/Java/Node/Deno/Python을 이긴다; 문자열(18.8 ms)은 Go/C/Zig/Bun에 지고 Rust/C++/Java/Node/Deno/Python을 이긴다; JSON(201.5 ms)은 Go/Zig/Java/Node/Deno/Python을 이기고 Bun과 수작업 Rust/C/C++ 파서에 진다(동일 조건 아님 — RESULTS.md 참조); arrays(7.1 ms)는 Rust/Go/C/Zig에 진다. 단일 keep-alive 연결 HTTP: Pmd `/api/hello` 4964 req/s 대 Go `net/http` 4893(`/health` 5790 대 4996, `/` 3713 대 4649). 검증기는 100k 프레임 프로그램을 171.4 ms에 검사했다. MCP 서버는 구조화 진단(안정적인 오류 코드, 프레임/줄 위치, 수정 힌트)과 함께 **20개 도구** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`)를 제공하고, AI 에이전트용 `llms.txt`, `llms-full.txt`, `AGENTS.md`, 실행 가능한 `examples/agent/` 프로그램도 갖춘다.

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

**Pmd 1.0.3 — 에이전트 분석 도구:** `pmd repair`는 깨진 프로그램을 구조화된 진단과 기계 판독 가능한 패치로 바꾸고, 안전한 수정(누락된 capability, 모호하지 않은 opcode/capability 오타)을 검증 통과까지 반복 적용합니다. `pmd audit`는 선언된 capability와 실제 사용, 모든 부작용 지점을 보고하고 CI용 allow/deny 정책 판정을 반환합니다. `pmd diff`는 정규화된 SHA-256 지문(주석과 SSA 이름 변경은 보이지 않음)으로 두 프로그램을 비교해 opcode/capability/시그니처 변경과 동작 위험 표시를 제공합니다. `pmd budget`은 실행 프레임 수(상수 루프 접기), 호출 깊이/횟수, arena 메모리를 예산과 비교합니다. 네 가지 모두 MCP 도구(총 12개)이기도 하며 `--json`과 CI 종료 코드를 지원하고, 분석 대상을 실행하지 않습니다.

**Pmd 1.0.4 — 증명 인증서와 결정적 재생:** `pmd certify`는 검증을 통과한 프로그램에 JSON 증명 인증서(`pmd-proof-certificate/1`)를 발급합니다. 의미 지문, 선언된 capability와 실제 사용, 부작용 지점, 호출 제한, 예산 요약을 담고 SHA-256 다이제스트로 봉인합니다. `pmd verify-cert`는 프로그램을 독립적으로 다시 검증하고 모든 필드를 재계산하므로(유효하지 않으면 종료 코드 1) 인증서가 다른 프로그램, 더 넓은 capability, 더 높은 제한을 정당화할 수 없습니다. 암호학적 서명은 아닙니다. 해당 capability로 실제로 검증을 통과하는 프로그램은 누구나 인증할 수 있습니다. `pmd record`는 인터프리터에서 프로그램을 실행하며 모든 capability 부작용(시계, 난수, 파일, FFI, 출력)을 순서대로 해시 체인으로 기록합니다. `pmd replay`는 기록된 출력을 다시 공급해 재실행하며 시계나 난수를 읽지 않고, 파일을 건드리지 않고, FFI를 호출하지 않으며, 어떤 차이든 있으면 종료 코드 1로 끝납니다. 기록에는 부작용이 반환한 데이터가 들어 있으므로 민감하게 취급하세요. 네 가지 모두 MCP 도구이기도 합니다(`certify`, `verify_cert`, `record`, `replay`; 총 16개).

**Pmd 1.0.5 — 벤치마크 확장과 성능 수정:** 스위트는 Go `net/http`와의 HTTP 비교를 포함해 11개 언어로 확장됐고, 측정된 최적화 두 라운드를 포함한다. 라운드 1: 네이티브 파일 I/O는 `fstat` 크기만큼 정확히 읽고 경로 버퍼는 스택에 둔다(이전: 64 KiB 예약 후 배가, 작은 읽기마다 힙 ~192 KiB 증가), 44B 쓰기+읽기 x2000 네이티브 81.1 ms(1.0.2, 인터프리터보다 느림) → 30.2 ms; 인터프리터의 `array_len`/`array_i64_get`/`array_f64_get`는 읽기마다 배열 전체를 복제하지 않고 슬롯을 빌려, x100k 배열 스캔 인터프리터 2508.5 → 17.2 ms(~146x); AOT는 증명된 피연산자의 유효성 검사를 생략(x86_64 + AArch64). 라운드 2: 인수 목록은 호출마다 힙이 아닌 스택에 할당 — 유효성 검사 생략과 함께 fib(27) 네이티브 20.4 ms(1.0.2) → 4.9 ms; HTTP 핸들러는 연결 스레드에서 직접 호출되며 256 MB 스택 스레드 생성도 요청별 재검증도 없다 — `/api/hello` ~2.9x인 9564 req/s, `/` ~2.3x인 7991 req/s로 Go의 10531/11139에 가깝다; 배열 copy-on-write는 `rep movsb` 사용; 벡터 루프는 SSE2 4쌍으로 언롤(8 f64/반복) — 마지막 둘은 공유 VM 노이즈에 묻혀 이득을 주장하지 않는다. vector/JSON/arrays가 네이티브 그룹에 뒤지는 이유: vector는 AVX2가 아닌 SSE2 2-wide에 융합 없는 4개 패스; JSON은 노드마다 할당; 배열은 set마다 copy-on-write. `.pd` 바이너리 형식 버전 1.2, 112개 오퍼코드, 16개 MCP 도구는 변하지 않는다.

**Pmd 1.0.6 — vector, JSON, 작은 배열 성능:** AVX2 런타임 디스패치(CPUID/OSXSAVE/XCR0, SSE2 폴백)와 binop/binop/cmp/select_zero/reduce_sum 체인 융합(단일 루프, 중간 벡터 없음; AArch64는 NEON)으로 같은 세션에서 vector 네이티브가 220.5 → 7.8 ms가 되었고 11개 언어 표에서 가장 빠른 7.5 ms를 기록했다. JSON은 네이티브 런타임에서 제로카피 문자열 슬라이스, 청크 stringify, 정수 빠른 경로, O(1) 저장 깊이를 얻었고 인터프리터에서는 Arc 공유 값과 죽은 소스 이동을 얻었다(JSON 인터프리터 같은 세션 575.8 → ~290 ms). 소스가 죽었음이 증명되면 배열을 제자리에서 set하고, 작은 비탈출 배열은 128바이트 스택 scratch를 쓴다(arrays 네이티브 같은 세션 12.2 → 7.1 ms). 단독 AVX2 cmp/select_zero는 아직 따로 발행되지 않는다. `.pd` 바이너리 형식 버전 1.2, 112 opcode, 16 MCP 도구는 변하지 않는다.

**Pmd 1.0.7 — Windows/macOS 백엔드, SQLite, WebSocket, TLS:** `pmd build --target windows-x86_64`는 PE32+ 콘솔 실행 파일(kernel32 임포트: VirtualAlloc, GetStdHandle, WriteFile, ExitProcess)을, `--target macos-arm64`는 Mach-O arm64 실행 파일(libSystem `_mmap`/`_write`/`_exit`, ad-hoc 코드 서명)을 만듭니다. 둘 다 1.0.7에서는 59개 인라인 코어 opcode 부분집합만 지원하며, 호스트 연산 opcode(문자열, JSON, 파일 I/O, FFI, SQLite, `print_str`/`print_f`)는 이름과 함께 거부됩니다. 즉 아직 완전한 Windows/macOS 동등성은 아니고, Linux x86_64/AArch64가 여전히 전체 116 opcode 대상입니다. 새 SQLite opcode 4개(`sqlite_open`/`sqlite_exec`/`sqlite_query`/`sqlite_close`, 0xd3–0xd6, capability `db`)는 인터프리터와 Linux 네이티브 바이너리에서 dlopen으로 시스템 `libsqlite3`를 사용합니다. 쿼리 결과는 객체들의 JSON 배열입니다(최대 100,000행). Pmd Web에는 RFC 6455 WebSocket echo 엔드포인트 `/ws`(텍스트/바이너리 에코, ping→pong, 종료 핸드셰이크; 프로그래밍 가능한 pub/sub 버스는 아님)와 시스템 OpenSSL 기반 내장 TLS 종료(`pmd serve --tls-cert PEM --tls-key PEM`; libssl이 없으면 시작 오류이며 조용히 평문으로 대체하지 않음)가 추가됐습니다. GitHub Actions는 이제 macOS/Windows/Ubuntu(x86_64 + ARM64) 매트릭스에서 PE/Mach-O/ELF 출력을 네이티브로 실행합니다. `.pd` 바이너리 형식 버전 1.2는 그대로이고, ISA는 116 opcode, MCP는 16개 도구입니다.

## 설치

[GitHub Releases](https://github.com/PMD-Lang/pmd/releases)에서 Pmd 1.0.19을 내려받으세요. Linux x86_64·AArch64 tarball과 Debian 패키지가 있으며 `SHA256SUMS`로 검증할 수 있습니다.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

현재 안정 버전은 1.0.19입니다. 전체 사양은 [SPEC.md](SPEC.md)(영어)를 참고하세요. 이 페이지는 요약입니다.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
