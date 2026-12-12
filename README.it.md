[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pmd-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/pmd-banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/pmd-banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Un linguaggio di programmazione binario a 128 bit per agenti IA

**Pmd è un linguaggio di programmazione binario progettato perché gli agenti IA lo scrivano, lo verifichino e lo eseguano.** I programmi sono grafi di frame di istruzioni fissi da 16 byte. Un verificatore statico controlla struttura, limiti, tipi, limiti di chiamata e permessi di capacità prima dell'esecuzione, e la forma assembler simbolica (`.pds`) mantiene i programmi leggibili per umani e agenti.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.5](https://img.shields.io/badge/Version-1.0.5-informational.svg)](./CHANGELOG.md)
[![Spec: 112 opcodes](https://img.shields.io/badge/Spec-112%20opcodes-success.svg)](./SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Funzionalità

- 112 opcode, un unico formato di frame fisso (`.pd` v1.2), verifica prima dell'esecuzione
- Compilatore AOT nativo con copertura completa per Linux x86_64 e AArch64, generazione di codice vettoriale SIMD
- Pmd Web: server HTTP/1.1 i cui handler sono scritti in Pmd stesso
- Runtime personalizzato AWS Lambda, gestore di pacchetti, server MCP e LSP, formattatore e debugger per frame
- Nessuna crate esterna; per compilare basta Cargo

**Benchmark e supporto IA:** confronto misurato nativo vs interprete (migliore di 5 esecuzioni, avvio incluso; metodo e limiti completi in `benchmarks/RESULTS.md`, riproducibile con `python3 benchmarks/bench.py`): fib(27) **92,4x**, stringhe **5,2x**, JSON **2,4x**, vettori **1,6x**, e il nativo **vince** sull'I/O su file (**1,3x**); Pmd Web ha servito `/api/hello` a **9.564 req/s** e il verificatore ha controllato un programma da 100k frame in **133,7 ms**. Il server MCP espone ora **16 strumenti** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`) con diagnostica strutturata (codice di errore stabile, posizione frame/riga, suggerimento di correzione), più `llms.txt`, `llms-full.txt`, `AGENTS.md` ed esempi eseguibili in `examples/agent/` per gli agenti IA.

**Pmd 1.0.3 — strumenti di analisi per agenti:** `pmd repair` trasforma un programma rotto in una diagnostica strutturata più patch leggibili da macchina, applicando correzioni sicure (capability mancante, refuso opcode/capability non ambiguo) in un ciclo finché la verifica passa; `pmd audit` riporta le capability dichiarate rispetto a quelle realmente usate e ogni sito di effetto, con un verdetto di policy allow/deny per CI; `pmd diff` confronta due programmi tramite impronta SHA-256 canonica (commenti e rinominazioni SSA invisibili), con modifiche di opcode/capability/firma e flag di rischio comportamentale; `pmd budget` stima i frame eseguiti (cicli costanti ripiegati), profondità/numero di chiamate e memoria arena rispetto ai budget del chiamante. Tutti e quattro sono anche strumenti MCP (12 in totale), supportano `--json` e codici di uscita CI, e non eseguono mai il programma analizzato.

**Pmd 1.0.5 — benchmark in 11 linguaggi e ottimizzazioni:** gli stessi carichi ora girano in Pmd (interprete + nativo), Rust, Go, C, C++, Java, Zig, Node, Deno, Bun e Python (best of 5, avvio incluso, output verificati tra linguaggi; tabella completa nella pagina Benchmark). I/O su file nativo: scrittura+lettura 44B x2000 è passata da 81.1 ms (0.4x) a 30.2 ms — secondo solo a Zig (28.7), davanti a Rust (31.3), C (34.1), interprete (38.0) e Go (53.2). La scansione degli array dell'interprete è passata da 2,508.5 ms a 17.2 ms (~146x; gli array non vengono più clonati a ogni lettura). L'eliminazione dei controlli di validità AOT più le liste di argomenti sullo stack hanno ridotto fib(27) nativo da 20.4 ms a 4.9 ms. Un gestore HTTP diretto ha portato Pmd Web `/api/hello` da 3,244 a 9,564 req/s (Go `net/http`: 10,531 — Go resta più veloce su tutti e tre gli endpoint, il più tirato è `/health`, 10,201 contro 11,064). Aggiunte anche copie in blocco con `rep movsb` e srotolamento vettoriale (nessun guadagno misurato rivendicato per quest'ultimo). Il verificatore ha controllato 100k frame in 133.7 ms.

**Pmd 1.0.4 — certificati di prova e replay deterministico:** `pmd certify` emette un certificato di prova JSON per un programma verificato (fingerprint canonico, SHA-256 del .pd, capability dichiarate vs usate, siti degli effetti, limiti, versione del verifier, sigillo digest); `pmd verify-cert` lo controlla in modo indipendente ri-verificando il programma e ricalcolando ogni campo: manomissione, un altro programma o limiti alzati falliscono con exit 1. Non è una firma crittografica — senza chiave, chiunque può certificare un programma che verifica davvero, ma il certificato non può convalidare un altro programma, insieme di capability o limiti. `pmd record` registra ogni effetto clock/random/file/FFI/print in una registrazione concatenata con hash (inclusi gli handler via `--call`); `pmd replay` riesegue con gli output registrati, senza leggere clock/RNG, senza toccare file né chiamare FFI, ed esce con exit 1 in caso di divergenza. Il replay è solo per l'interprete (i binari nativi non registrano né riproducono) e le registrazioni contengono dati degli effetti: trattale come sensibili. Tutti e quattro sono anche strumenti MCP — 16 in totale (nuovi: `certify`, `verify_cert`, `record`, `replay`).

## Installazione

Scarica Pmd 1.0.5 da [GitHub Releases](https://github.com/PMD-Lang/pmd/releases): archivi tar per Linux x86_64 e AArch64 o pacchetto Debian, verificabili con `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

La versione stabile attuale è 1.0.5. La specifica completa è in [SPEC.md](SPEC.md) (in inglese); questa pagina è un riassunto.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
