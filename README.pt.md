[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pmd-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/pmd-banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/pmd-banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Uma linguagem de programação binária de 128 bits para agentes de IA

**Pmd é uma linguagem de programação binária projetada para agentes de IA escreverem, verificarem e executarem.** Os programas são grafos de quadros de instruções fixos de 16 bytes. Um verificador estático confere estrutura, limites, tipos, limites de chamadas e permissões de capacidade antes da execução, e a forma de montagem simbólica (`.pds`) mantém os programas legíveis para humanos e agentes.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.5](https://img.shields.io/badge/Version-1.0.5-informational.svg)](./CHANGELOG.md)
[![Spec: 112 opcodes](https://img.shields.io/badge/Spec-112%20opcodes-success.svg)](./SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Recursos

- 112 opcodes, um único formato de quadro fixo (`.pd` v1.2), verificação antes da execução
- Compilador AOT nativo com cobertura completa para Linux x86_64 e AArch64, geração de código vetorial SIMD
- Pmd Web: servidor HTTP/1.1 cujos manipuladores são escritos no próprio Pmd
- Runtime personalizado da AWS Lambda, gerenciador de pacotes, servidores MCP e LSP, formatador e depurador por quadros
- Sem crates externos; para compilar basta o Cargo

**Benchmarks e suporte a IA:** comparação medida nativo vs interpretador (melhor de 5 execuções, arranque incluído; método e limites completos em `benchmarks/RESULTS.md`, reproduzível com `python3 benchmarks/bench.py`): fib(27) **92,4x**, strings **5,2x**, JSON **2,4x**, vetores **1,6x**, e o nativo **ganha** no I/O de ficheiros (**1,3x**); o Pmd Web serviu `/api/hello` a **9.564 req/s** e o verificador verificou um programa de 100k frames em **133,7 ms**. O servidor MCP expõe agora **16 ferramentas** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`) com diagnósticos estruturados (código de erro estável, posição de frame/linha, dica de correção), além de `llms.txt`, `llms-full.txt`, `AGENTS.md` e exemplos executáveis em `examples/agent/` para agentes de IA.

**Pmd 1.0.3 — ferramentas de análise para agentes:** `pmd repair` transforma um programa quebrado em diagnóstico estruturado mais patches legíveis por máquina, aplicando correções seguras (capability ausente, erro de digitação inequívoco de opcode/capability) em loop até verificar; `pmd audit` relata capabilities declaradas versus realmente usadas e cada local de efeito, com veredito de política allow/deny para CI; `pmd diff` compara dois programas por impressão digital SHA-256 canónica (comentários e renomeações SSA invisíveis), com mudanças de opcode/capability/assinatura e sinalizadores de risco de comportamento; `pmd budget` estima frames executados (loops constantes dobrados), profundidade/número de chamadas e memória de arena em relação aos orçamentos do chamador. As quatro também são ferramentas MCP (12 no total), suportam `--json` e códigos de saída para CI, e nunca executam o programa analisado.

**Pmd 1.0.5 — benchmarks em 11 linguagens e otimizações:** as mesmas cargas agora rodam em Pmd (interpretador + nativo), Rust, Go, C, C++, Java, Zig, Node, Deno, Bun e Python (best of 5, inicialização incluída, saídas conferidas entre linguagens; tabela completa na página de Benchmarks). I/O de arquivo nativo: escrita+leitura 44B x2000 foi de 81.1 ms (0.4x) para 30.2 ms — só atrás do Zig (28.7), à frente de Rust (31.3), C (34.1), do interpretador (38.0) e de Go (53.2). A varredura de arrays do interpretador foi de 2,508.5 ms para 17.2 ms (~146x; arrays não são mais clonados a cada leitura). A eliminação das verificações de validade no AOT mais listas de argumentos na pilha reduziram o fib(27) nativo de 20.4 ms para 4.9 ms. Um manipulador HTTP direto elevou o Pmd Web `/api/hello` de 3,244 para 9,564 req/s (Go `net/http`: 10,531 — Go continua mais rápido nos três endpoints, o mais apertado é `/health`, 10,201 contra 11,064). Também foram adicionadas cópias em bloco com `rep movsb` e desenrolamento vetorial (sem ganho medido reivindicado para este último). O verificador conferiu 100k quadros em 133.7 ms.

**Pmd 1.0.4 — certificados de prova e replay determinístico:** `pmd certify` emite um certificado de prova JSON para um programa verificado (fingerprint canónico, SHA-256 do .pd, capabilities declaradas vs. usadas, locais de efeitos, limites, versão do verificador, selo digest); `pmd verify-cert` verifica-o de forma independente, re-verificando o programa e recalculando cada campo — adulteração, outro programa ou limites elevados falham com exit 1. Não é uma assinatura criptográfica: sem chave, qualquer pessoa pode certificar um programa que realmente verifica, mas o certificado não valida outro programa, conjunto de capabilities ou limites. `pmd record` grava cada efeito clock/random/file/FFI/print numa gravação encadeada por hash (incluindo handlers via `--call`); `pmd replay` volta a executar com as saídas gravadas, sem ler o relógio/RNG, sem tocar em ficheiros nem chamar FFI, e sai com exit 1 em caso de divergência. O replay é só para o interpretador (binários nativos não gravam nem reproduzem) e as gravações contêm dados de efeitos: trate-as como sensíveis. Os quatro são também ferramentas MCP — 16 no total (novas: `certify`, `verify_cert`, `record`, `replay`).

## Instalação

Baixe o Pmd 1.0.5 em [GitHub Releases](https://github.com/PMD-Lang/pmd/releases): pacotes tar para Linux x86_64 e AArch64 ou o pacote Debian, verificáveis com `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

A versão estável atual é 1.0.5. A especificação completa está em [SPEC.md](SPEC.md) (em inglês); esta página é um resumo.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
