[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pmd-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/pmd-banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/pmd-banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Een 128-bits binaire programmeertaal voor AI-agenten

**Pmd is een binaire programmeertaal die AI-agenten schrijven, verifiëren en uitvoeren.** Programma's zijn grafen van vaste instructieframes van 16 bytes. Een statische verificator controleert vóór uitvoering de structuur, grenzen, typen, aanroeplimieten en capaciteitsrechten, en de symbolische assemblervorm (`.pds`) houdt programma's leesbaar voor mensen en agenten.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.5](https://img.shields.io/badge/Version-1.0.5-informational.svg)](./CHANGELOG.md)
[![Spec: 112 opcodes](https://img.shields.io/badge/Spec-112%20opcodes-success.svg)](./SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Functies

- 112 opcodes, één vast frameformaat (`.pd` v1.2), verificatie vóór uitvoering
- Native AOT-compiler met volledige dekking voor Linux x86_64 en AArch64, SIMD-vectorcode
- Pmd Web: HTTP/1.1-server waarvan de handlers in Pmd zelf worden geschreven
- AWS Lambda custom runtime, pakketbeheerder, MCP- en LSP-servers, formatter en frame-debugger
- Geen externe crates; bouwen kan met alleen Cargo

**Benchmarks en AI-ondersteuning:** gemeten vergelijking native vs interpreter (beste van 5 runs, inclusief opstarttijd; volledige methode en beperkingen in `benchmarks/RESULTS.md`, reproduceerbaar met `python3 benchmarks/bench.py`): fib(27) **92,4x**, strings **5,2x**, JSON **2,4x**, vectoren **1,6x**, en native **wint** bij bestands-I/O (**1,3x**); Pmd Web serveerde `/api/hello` met **9.564 req/s** en de verifier controleerde een programma van 100k frames in **133,7 ms**. De MCP-server biedt nu **16 tools** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`) met gestructureerde diagnostiek (stabiele foutcode, frame-/regelpositie, hersteltip), plus `llms.txt`, `llms-full.txt`, `AGENTS.md` en uitvoerbare `examples/agent/`-programma's voor AI-agents.

**Pmd 1.0.3 — analysetools voor agents:** `pmd repair` verandert een kapot programma in een gestructureerde diagnose plus machineleesbare patches en past veilige correcties (ontbrekende capability, ondubbelzinnige opcode-/capability-typo) in een lus toe tot verificatie slaagt; `pmd audit` rapporteert gedeclareerde versus werkelijk gebruikte capabilities en elke effectplek, met een allow/deny-policyoordeel voor CI; `pmd diff` vergelijkt twee programma's via een canonieke SHA-256-vingerafdruk (commentaar en SSA-hernoemingen zijn onzichtbaar), met opcode-/capability-/signatuurwijzigingen en gedragsrisicovlaggen; `pmd budget` schat uitgevoerde frames (constante lussen gevouwen), aanroepdiepte/-aantal en arena-geheugen tegen caller-budgetten. Alle vier zijn ook MCP-tools (12 in totaal), ondersteunen `--json` en CI-exitcodes, en voeren het geanalyseerde programma nooit uit.

**Pmd 1.0.5 — benchmarks in 11 talen en optimalisaties:** dezelfde workloads draaien nu in Pmd (interpreter + native), Rust, Go, C, C++, Java, Zig, Node, Deno, Bun en Python (best of 5, inclusief opstarttijd, uitvoer tussen talen gecontroleerd; volledige tabel op de Benchmarks-pagina). Native bestands-I/O: schrijven+lezen 44B x2000 ging van 81.1 ms (0.4x) naar 30.2 ms — alleen achter Zig (28.7), voor Rust (31.3), C (34.1), de interpreter (38.0) en Go (53.2). De array-scan van de interpreter ging van 2,508.5 ms naar 17.2 ms (~146x; arrays worden bij het lezen niet meer gekloond). Het verwijderen van geldigheidscontroles in de AOT plus argumentlijsten op de stack bracht native fib(27) van 20.4 ms naar 4.9 ms. Een directe HTTP-handler tilde Pmd Web `/api/hello` van 3,244 naar 9,564 req/s (Go `net/http`: 10,531 — Go is nog steeds sneller op alle drie de endpoints, het dichtst bij op `/health`, 10,201 tegen 11,064). Ook toegevoegd: blokkopieën met `rep movsb` en vector-unrolling (voor dat laatste wordt geen gemeten winst geclaimd). De verifier controleerde 100k frames in 133.7 ms.

**Pmd 1.0.4 — proof-certificaten en deterministische replay:** `pmd certify` geeft een JSON-proof-certificaat uit voor een geverifieerd programma (canonieke fingerprint, SHA-256 van de .pd, gedeclareerde vs. gebruikte capabilities, effectlocaties, limieten, verifier-versie, digest-zegel); `pmd verify-cert` controleert het onafhankelijk door het programma opnieuw te verifiëren en elk veld opnieuw te berekenen — vervalsing, een ander programma of verhoogde limieten falen met exit 1. Het is geen cryptografische handtekening: zonder sleutel kan iedereen een certificaat uitgeven voor een programma dat echt verifieert, maar het certificaat geldt niet voor een ander programma, capability-set of andere limieten. `pmd record` legt elk clock/random/file/FFI/print-effect vast in een hash-geketende opname (inclusief handlers via `--call`); `pmd replay` draait opnieuw met de opgenomen outputs, zonder klok/RNG te lezen, bestanden aan te raken of FFI aan te roepen, en eindigt met exit 1 bij divergentie. Replay is alleen voor de interpreter (native binaries kunnen niet opnemen/afspelen) en opnames bevatten effectdata — behandel ze als gevoelig. Alle vier zijn ook MCP-tools, 16 in totaal (nieuw: `certify`, `verify_cert`, `record`, `replay`).

## Installatie

Download Pmd 1.0.5 van [GitHub Releases](https://github.com/PMD-Lang/pmd/releases): tarballs voor Linux x86_64 en AArch64 of het Debian-pakket, te verifiëren met `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

De huidige stabiele versie is 1.0.5. De volledige specificatie staat in [SPEC.md](SPEC.md) (Engels); deze pagina is een samenvatting.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
