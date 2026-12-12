[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pmd-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/pmd-banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/pmd-banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — AI 에이전트를 위한 128비트 바이너리 프로그래밍 언어

**Pmd는 AI 에이전트가 작성하고, 검증하고, 실행하도록 설계된 바이너리 프로그래밍 언어입니다.** 프로그램은 고정 16바이트 명령 프레임의 그래프입니다. 정적 검증기가 실행 전에 구조, 경계, 타입, 호출 제한, 권한 부여를 검사하며, 기호 어셈블리 형식(`.pds`) 덕분에 사람과 에이전트 모두 읽기 쉽습니다.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.5](https://img.shields.io/badge/Version-1.0.5-informational.svg)](./CHANGELOG.md)
[![Spec: 112 opcodes](https://img.shields.io/badge/Spec-112%20opcodes-success.svg)](./SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## 주요 기능

- 112개 오퍼코드, 통일된 고정 프레임 형식(`.pd` v1.2), 실행 전 검증
- Linux x86_64와 AArch64를 완전히 지원하는 네이티브 AOT 컴파일러, SIMD 벡터 코드 생성
- Pmd Web: 핸들러를 Pmd 자체로 작성하는 HTTP/1.1 서버
- AWS Lambda 커스텀 런타임, 패키지 매니저, MCP·LSP 서버, 포매터, 프레임 단위 디버거
- 외부 크레이트 없음. 빌드에는 Cargo만 필요

**벤치마크와 AI 지원:** 네이티브와 인터프리터의 실측 비교(5회 중 최고, 시작 시간 포함; 전체 방법과 한계는 `benchmarks/RESULTS.md`, 재현은 `python3 benchmarks/bench.py`): fib(27) **92.4x**, 문자열 **5.2x**, JSON **2.4x**, 벡터 **1.6x**, 파일 I/O에서는 네이티브가 **승리**(**1.3x**); Pmd Web은 `/api/hello`에서 **9,564 req/s**를 기록했고 검증기는 100k 프레임 프로그램을 **133.7 ms**에 검사했습니다. MCP 서버는 이제 **16개 도구**(`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`)와 구조화된 진단(안정적인 오류 코드, 프레임/줄 위치, 수정 힌트)을 제공하며, AI 에이전트용 `llms.txt`, `llms-full.txt`, `AGENTS.md`, 실행 가능한 `examples/agent/`도 함께 제공합니다.

**Pmd 1.0.3 — 에이전트 분석 도구:** `pmd repair`는 깨진 프로그램을 구조화된 진단과 기계 판독 가능한 패치로 바꾸고, 안전한 수정(누락된 capability, 모호하지 않은 opcode/capability 오타)을 검증 통과까지 반복 적용합니다. `pmd audit`는 선언된 capability와 실제 사용, 모든 부작용 지점을 보고하고 CI용 allow/deny 정책 판정을 반환합니다. `pmd diff`는 정규화된 SHA-256 지문(주석과 SSA 이름 변경은 보이지 않음)으로 두 프로그램을 비교해 opcode/capability/시그니처 변경과 동작 위험 표시를 제공합니다. `pmd budget`은 실행 프레임 수(상수 루프 접기), 호출 깊이/횟수, arena 메모리를 예산과 비교합니다. 네 가지 모두 MCP 도구(총 12개)이기도 하며 `--json`과 CI 종료 코드를 지원하고, 분석 대상을 실행하지 않습니다.

**Pmd 1.0.5 — 11개 언어 벤치마크와 최적화:** 같은 워크로드가 이제 Pmd(인터프리터 + 네이티브), Rust, Go, C, C++, Java, Zig, Node, Deno, Bun, Python에서 실행됩니다(best-of-5, 시작 시간 포함, 출력 교차 검증 완료; 전체 표는 벤치마크 페이지). 네이티브 파일 I/O: 44B 쓰기+읽기 x2000이 81.1 ms(0.4x)에서 30.2 ms로 — Zig(28.7)에 이어 2위이며 Rust(31.3), C(34.1), 인터프리터(38.0), Go(53.2)보다 앞섭니다. 인터프리터 배열 스캔은 2,508.5 ms에서 17.2 ms로(약 146x; 읽을 때마다 배열을 복제하지 않음). AOT 유효성 검사 제거와 스택 인수 목록으로 네이티브 fib(27)이 20.4 ms에서 4.9 ms로 줄었습니다. HTTP 직접 핸들러로 Pmd Web `/api/hello`가 3,244에서 9,564 req/s로 올랐습니다(Go `net/http`: 10,531 — Go가 세 엔드포인트 모두에서 여전히 빠르며 가장 근접한 것은 `/health` 10,201 대 11,064). `rep movsb` 블록 복사와 벡터 언롤링도 추가했습니다(후자는 측정된 이득을 주장하지 않음). 검증기는 100k 프레임을 133.7 ms에 검사했습니다.

**Pmd 1.0.4 — 증명 인증서와 결정적 리플레이:** `pmd certify`는 검증된 프로그램에 JSON 증명 인증서를 발급합니다(정규 지문, .pd의 SHA-256, 선언된 capability와 실제 사용된 capability, 이펙트 위치, 제한, verifier 버전, 다이제스트 봉인). `pmd verify-cert`는 프로그램을 다시 검증하고 모든 필드를 재계산해 독립적으로 확인하므로, 변조, 다른 프로그램으로의 교체, 제한 상향은 exit 1로 탐지됩니다. 이것은 암호 서명이 아닙니다 — 키가 없어 실제로 검증을 통과하는 프로그램에는 누구나 인증서를 발급할 수 있지만, 다른 프로그램·capability 집합·제한에 대해서는 유효하지 않습니다. `pmd record`는 clock/random/file/FFI/print 이펙트를 모두 해시 체인 기록에 남기고(`--call` 핸들러 포함), `pmd replay`는 기록된 출력으로 다시 실행합니다. 시계/RNG를 읽지 않고, 파일을 건드리지 않으며, FFI를 호출하지 않고, divergence가 있으면 exit 1입니다. 리플레이는 인터프리터 전용이며(네이티브 바이너리는 record/replay 불가), 기록에는 이펙트 데이터가 포함되므로 민감하게 취급하세요. 네 가지 모두 MCP 도구이기도 하며 총 16개입니다(신규: `certify`, `verify_cert`, `record`, `replay`).

## 설치

[GitHub Releases](https://github.com/PMD-Lang/pmd/releases)에서 Pmd 1.0.5을 내려받으세요. Linux x86_64·AArch64 tarball과 Debian 패키지가 있으며 `SHA256SUMS`로 검증할 수 있습니다.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

현재 안정 버전은 1.0.5입니다. 전체 사양은 [SPEC.md](SPEC.md)(영어)를 참고하세요. 이 페이지는 요약입니다.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
