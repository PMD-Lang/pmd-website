[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Uma linguagem de programação binária de 128 bits para agentes de IA

**Pmd é uma linguagem de programação binária projetada para agentes de IA escreverem, verificarem e executarem.** Os programas são grafos de quadros de instruções fixos de 16 bytes. Um verificador estático confere estrutura, limites, tipos, limites de chamadas e permissões de capacidade antes da execução, e a forma de montagem simbólica (`.pds`) mantém os programas legíveis para humanos e agentes.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.28](https://img.shields.io/badge/Version-1.0.28-informational.svg)](./CHANGELOG.md)

## Histórico de versões

Versão atual: **Pmd 1.0.28**. Detalhes completos em [CHANGELOG.md](./CHANGELOG.md).

| Versão | Resumo |
|---|---|
| 1.0.28 | Cross-platform distribution: Windows x86_64 zip + macOS arm64/x86_64 tarballs in every release, Homebrew tap, Scoop bucket, install.ps1 with checksum verification, prepared winget/Chocolatey/AUR/Snap/nixpkgs manifests; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.27 | AI agent extensions: portable skill, Claude Code plugin + self-hosted marketplace, Codex plugin/skill, Cursor rules, VS Code extension (.vsix with LSP client + MCP provider), Gemini CLI extension, Cline rules; MCP tool annotations (read-only analysis vs destructive/open-world execution), pmd new scaffolds AGENTS.md + .mcp.json, MCP config samples fixed to command "pmd" + args ["mcp"]; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.26 | Correctness fixes: repair capability policy reads declared caps from the assembled program (cap whitespace variants cannot bypass --deny), native frame stack sized from declared call depth, MCP run keeps partial stdout, JSON -0 keeps its sign, arena seq_mod validation, suggest-only number-to-path/SQL conversions, packaged-asset audit; 293 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.25 | Repair-loop hardening measured on a 48-program broken-code corpus (oracle-judged, 54/54 with MCP parity); SQLite linked statically (vendored public-domain amalgamation 3.55.0) so cap db works in musl builds, AArch64 glibc asset, kv_store/repair_lab example apps, version-consistency audit gate; 285 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.24 | Application-hardening fixes and example applications: native x86_64 host-effect opcodes inside functions no longer segfault (segment stack alignment), interpreter stdout streams as lines print (survives runtime errors and FFI exit, ordered against FFI write), ZoneMap site detection no longer drops prunable sites after derived-vector filter-reduce, and examples/apps adds a REST+SQLite web app, CLI/JSON/FFI tools, and a data pipeline with independent acceptance suites; no new opcodes (116), binary format 1.2 unchanged, MCP still 22 tools, 301 tests. |
| 1.0.23 | Formal soundness verification: 21-opcode i64/bool core fragment with a typing-derivation proof object (`pmd-formal-proof/1`) re-derived by an independent checker (forged/resealed proofs rejected); theorem `core-soundness/1` — never stuck, completes or defined error within `(call_budget + 1) * frames` steps; `pmd formal`, MCP `formal`, certificate `formalEvidence`. Other 95 opcodes, native AOT, and host memory safety explicitly not covered; proof sketch, not a proof-assistant development. Full assessment of 100,000 frames about 92.7 ms, no run-time cost; MCP 22 tools, 273 tests, 116 opcodes, format 1.2. |
| 1.0.22 | Columnar execution: host typed-column engine over JSON/SQLite rows and arena buffers (f64/i64/bool/dictionary strings, validity bitmaps, zone-map block skipping, batched filter+aggregate, bit-identical sums, PMD_COLUMNAR=off row fallback; conversion cost and ~5-query break-even at 1M rows measured); MCP 21 tools, 265 tests, 116 opcodes, format 1.2. |
| 1.0.21 | ZoneMap block skipping (interpreter min/max metadata, generation-keyed, bit-identical, PMD_ZONEMAP=off); glibc dynamic Linux build + .deb Depends (musl dlopen limitation documented); empty-main AOT panic fix; MCP 20 tools, 258 tests, 116 opcodes, format 1.2. |
| 1.0.20 | Alocação de registos linear-scan (x86_64 nativo): valores escalares em r8–r11, transbordo para frame slot, eliminação de armazenamentos de slot, alternativa `PMD_REGALLOC=off`; AArch64 inalterado. Mediana do kernel escalar 11.19 → 10.25 ms (~8 %), tamanho de código −2.3 % (2.000 frames), compilação +0.8 ms; difftest 10.000 + 400 nativos. MCP 20 ferramentas, 251 testes, 116 opcodes, formato 1.2. |
| 1.0.19 | Fusão de operadores SIMD expandida (x86_64 nativo): cadeias fundidas até três binop f64, filter-reduce e map-reduce, AVX2 autónomo cmp/select; correção da soma -0 com todas as vias filtradas. MCP 20 ferramentas, 246 testes. |
| 1.0.18 | Propriedade de memória versionada para buffers `vec<f64>` no código principal (`own`/`own_snapshot`/`own_mutate`, tokens de geração); CLI `pmd ownership` + MCP `ownership`. MCP 20 ferramentas, 241 testes. |
| 1.0.17 | Dicas de agendamento de hardware + ajuste automático de hardware (`pmd autotune`, candidatos verificados por oráculo, cache por CPU). MCP 19 ferramentas, 229 testes. |
| 1.0.16 | Differential Testing Engine (`pmd difftest`), evidência de bounds em certificados de prova, telemetria por instrução opt-in. MCP 16 → 18 ferramentas, testes 210 → 220. |
| 1.0.15 | Versão de revisão técnica (PMD-001..013): aprovação de capabilities no repair, rejeição do verifier fora dos limites, repair com tipos, controlos de âmbito/adulteração de certificados. |
| 1.0.12 / 1.0.11 | Otimizações de desempenho (mesma sessão: fib 5.14 → 3.57 ms, strings 10.41 → 6.32 ms, JSON 130.03 → 74.24 ms, arrays pequenos 7.34 → 1.75 ms); agent harness (simulado 50/50) e comparação vector justa. |
| 1.0.7 | Backends Windows PE / macOS Mach-O para o subconjunto núcleo (59 opcodes), opcodes SQLite, eco WebSocket `/ws`, terminação TLS no `pmd serve`; ISA 116 opcodes, MCP 16 ferramentas. |
| | Desempenho vector/JSON/arrays pequenos: dispatch AVX2 com alternativa SSE2, cadeia reduce fundida; recorde de benchmarks em 11 linguagens. |
| 1.0.5 | Benchmarks em 11 linguagens com comparação HTTP contra Go `net/http`, correções de desempenho medidas. |
| 1.0.4 | Certificados de prova (`pmd certify`/`verify-cert`, não é assinatura criptográfica) e record/replay determinista. |
| 1.0.3 | Ferramentas de análise para agentes (`repair`/`audit`/`diff`/`budget`, nunca executam o programa analisado); MCP 12 ferramentas, diagnósticos estruturados, llms/AGENTS. |

[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Recursos

- 116 opcodes, um único formato de quadro fixo (`.pd`, formato binário versão 1.2), verificação antes da execução
- Compilador AOT nativo com cobertura completa para Linux x86_64 e AArch64, geração de código vetorial SIMD
- Pmd Web: servidor HTTP/1.1 cujos manipuladores são escritos no próprio Pmd
- Runtime personalizado da AWS Lambda, gerenciador de pacotes, servidores MCP e LSP, formatador e depurador por quadros
- Sem crates externos; para compilar basta o Cargo

**Benchmarks e suporte a IA:** as mesmas cargas medidas em 11 linguagens (Pmd interpretador/nativo, Rust, Go, C, C++, Java, Zig, Node, Deno, Bun, Python; melhor de 5 incluindo arranque, linha de arranque melhor de 20, saídas conferidas iguais; método, tabelas e limites completos em `benchmarks/RESULTS.md`, reproduzível com `python3 benchmarks/bench.py`). Esta medição correu num host partilhado diferente e mais ocupado (AMD EPYC 9D64) do que o registo, por isso os números absolutos não são diretamente comparáveis entre versões; `benchmarks/RESULTS.md` também regista medições antes/depois da mesma sessão. Diferenças abaixo de ~20 % são empates. O Pmd nativo é o mais rápido em vector (7.5 ms), arranque (0.6 ms) e varredura de arrays (1.3 ms), e empata com o Zig em escrita+leitura de ficheiro (93.6 contra 94.0 ms); fib (8.0 ms) perde para C/C++/Zig/Rust/Go e ganha de Bun/Java/Node/Deno/Python; strings (18.8 ms) perdem para Go/C/Zig/Bun e ganham de Rust/C++/Java/Node/Deno/Python; JSON (201.5 ms) ganha de Go/Zig/Java/Node/Deno/Python e perde para Bun e os parsers Rust/C/C++ feitos à mão (não comparável — ver RESULTS.md); arrays (7.1 ms) perdem para Rust/Go/C/Zig. HTTP numa única ligação keep-alive: Pmd `/api/hello` 4964 req/s contra Go `net/http` 4893 (`/health` 5790 contra 4996, `/` 3713 contra 4649). O verificador verificou um programa de 100k frames em 171.4 ms. O servidor MCP expõe **21 ferramentas** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`, `columnar`, `formal`) com diagnósticos estruturados (código de erro estável, posição frame/linha, dica de correção), mais `llms.txt`, `llms-full.txt`, `AGENTS.md` e programas executáveis `examples/agent/` para agentes de IA.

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


## Instalação

Baixe o Pmd 1.0.28 em [GitHub Releases](https://github.com/PMD-Lang/pmd/releases): pacotes tar para Linux x86_64 e AArch64 ou o pacote Debian, verificáveis com `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

A versão estável atual é 1.0.28. A especificação completa está em [SPEC.md](SPEC.md) (em inglês); esta página é um resumo.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
