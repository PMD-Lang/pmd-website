[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Un langage de programmation binaire 128 bits pour agents IA

**Pmd est un langage de programmation binaire conçu pour que les agents IA écrivent des logiciels avec, les vérifient et les exécutent.** Les programmes sont des graphes de trames d'instructions fixes de 16 octets. Un vérificateur statique contrôle la structure, les bornes, les types, les limites d'appel et les autorisations avant toute exécution, et la forme assembleur symbolique (`.pds`) garde les programmes lisibles pour les humains comme pour les agents.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.28](https://img.shields.io/badge/Version-1.0.28-informational.svg)](./CHANGELOG.md)

## Historique des versions

Version actuelle : **Pmd 1.0.28**. Détails complets dans [CHANGELOG.md](./CHANGELOG.md).

| Version | Résumé |
|---|---|
| 1.0.28 | Cross-platform distribution: Windows x86_64 zip + macOS arm64/x86_64 tarballs in every release, Homebrew tap, Scoop bucket, install.ps1 with checksum verification, prepared winget/Chocolatey/AUR/Snap/nixpkgs manifests; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.27 | AI agent extensions: portable skill, Claude Code plugin + self-hosted marketplace, Codex plugin/skill, Cursor rules, VS Code extension (.vsix with LSP client + MCP provider), Gemini CLI extension, Cline rules; MCP tool annotations (read-only analysis vs destructive/open-world execution), pmd new scaffolds AGENTS.md + .mcp.json, MCP config samples fixed to command "pmd" + args ["mcp"]; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.26 | Correctness fixes: repair capability policy reads declared caps from the assembled program (cap whitespace variants cannot bypass --deny), native frame stack sized from declared call depth, MCP run keeps partial stdout, JSON -0 keeps its sign, arena seq_mod validation, suggest-only number-to-path/SQL conversions, packaged-asset audit; 293 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.25 | Repair-loop hardening measured on a 48-program broken-code corpus (oracle-judged, 54/54 with MCP parity); SQLite linked statically (vendored public-domain amalgamation 3.55.0) so cap db works in musl builds, AArch64 glibc asset, kv_store/repair_lab example apps, version-consistency audit gate; 285 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.24 | Application-hardening fixes and example applications: native x86_64 host-effect opcodes inside functions no longer segfault (segment stack alignment), interpreter stdout streams as lines print (survives runtime errors and FFI exit, ordered against FFI write), ZoneMap site detection no longer drops prunable sites after derived-vector filter-reduce, and examples/apps adds a REST+SQLite web app, CLI/JSON/FFI tools, and a data pipeline with independent acceptance suites; no new opcodes (116), binary format 1.2 unchanged, MCP still 22 tools, 301 tests. |
| 1.0.23 | Formal soundness verification: 21-opcode i64/bool core fragment with a typing-derivation proof object (`pmd-formal-proof/1`) re-derived by an independent checker (forged/resealed proofs rejected); theorem `core-soundness/1` — never stuck, completes or defined error within `(call_budget + 1) * frames` steps; `pmd formal`, MCP `formal`, certificate `formalEvidence`. Other 95 opcodes, native AOT, and host memory safety explicitly not covered; proof sketch, not a proof-assistant development. Full assessment of 100,000 frames about 92.7 ms, no run-time cost; MCP 22 tools, 273 tests, 116 opcodes, format 1.2. |
| 1.0.22 | Columnar execution: host typed-column engine over JSON/SQLite rows and arena buffers (f64/i64/bool/dictionary strings, validity bitmaps, zone-map block skipping, batched filter+aggregate, bit-identical sums, PMD_COLUMNAR=off row fallback; conversion cost and ~5-query break-even at 1M rows measured); MCP 21 tools, 265 tests, 116 opcodes, format 1.2. |
| 1.0.21 | ZoneMap block skipping (interpreter min/max metadata, generation-keyed, bit-identical, PMD_ZONEMAP=off); glibc dynamic Linux build + .deb Depends (musl dlopen limitation documented); empty-main AOT panic fix; MCP 20 tools, 258 tests, 116 opcodes, format 1.2. |
| 1.0.20 | Allocation de registres linear-scan (x86_64 natif) : valeurs scalaires dans r8–r11, débordement frame-slot, élimination des stockages de slot, repli `PMD_REGALLOC=off` ; AArch64 inchangé. Médiane du noyau scalaire 11.19 → 10.25 ms (~8 %), taille de code −2.3 % (2 000 frames), compilation +0.8 ms ; difftest 10 000 + 400 natifs. MCP 20 outils, 251 tests, 116 opcodes, format 1.2. |
| 1.0.19 | Fusion d'opérateurs SIMD étendue (x86_64 natif) : chaînes fusionnées jusqu'à trois binop f64, filter-reduce et map-reduce, AVX2 autonome cmp/select ; correction de la somme -0 quand toutes les voies sont filtrées. MCP 20 outils, 246 tests. |
| 1.0.18 | Propriété mémoire versionnée pour les tampons `vec<f64>` du code principal (`own`/`own_snapshot`/`own_mutate`, jetons de génération) ; CLI `pmd ownership` + MCP `ownership`. MCP 20 outils, 241 tests. |
| 1.0.17 | Indications de planification matérielle + ajustement matériel automatique (`pmd autotune`, candidats vérifiés par oracle, cache par CPU). MCP 19 outils, 229 tests. |
| 1.0.16 | Differential Testing Engine (`pmd difftest`), preuves de bounds dans les certificats, télémétrie par instruction en opt-in. MCP 16 → 18 outils, tests 210 → 220. |
| 1.0.15 | Version issue de la revue technique (PMD-001..013) : approbation des capabilities dans repair, rejet verifier hors limites, repair typé, contrôles de portée/falsification des certificats. |
| 1.0.12 / 1.0.11 | Optimisations de performance (même session : fib 5.14 → 3.57 ms, strings 10.41 → 6.32 ms, JSON 130.03 → 74.24 ms, petits tableaux 7.34 → 1.75 ms) ; agent harness (simulé 50/50) et comparaison vector équitable. |
| 1.0.7 | Backends Windows PE / macOS Mach-O pour le sous-ensemble cœur (59 opcodes), opcodes SQLite, écho WebSocket `/ws`, terminaison TLS dans `pmd serve` ; ISA 116 opcodes, MCP 16 outils. |
| | Performance vector/JSON/petits tableaux : dispatch AVX2 avec repli SSE2, chaîne reduce fusionnée ; record de benchmarks 11 langages. |
| 1.0.5 | Benchmarks 11 langages avec comparaison HTTP contre Go `net/http`, correctifs de performance mesurés. |
| 1.0.4 | Certificats de preuve (`pmd certify`/`verify-cert`, pas une signature cryptographique) et record/replay déterministe. |
| 1.0.3 | Outils d'analyse pour agents (`repair`/`audit`/`diff`/`budget`, n'exécutent jamais le programme analysé) ; MCP 12 outils, diagnostics structurés, llms/AGENTS. |

[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Fonctionnalités

- 116 opcodes, un format de trame fixe unique (`.pd`, format binaire version 1.2), vérification avant exécution
- Compilateur AOT natif couvrant intégralement Linux x86_64 et AArch64, génération de code vectoriel SIMD
- Pmd Web : serveur HTTP/1.1 dont les gestionnaires sont écrits en Pmd même
- Runtime personnalisé AWS Lambda, gestionnaire de paquets, serveurs MCP et LSP, formateur et débogueur par trame
- Aucune crate externe ; Cargo suffit pour compiler

**Benchmarks et support IA :** les mêmes charges mesurées dans 11 langages (Pmd interpréteur/natif, Rust, Go, C, C++, Java, Zig, Node, Deno, Bun, Python ; meilleur de 5 démarrage inclus, ligne de démarrage meilleur de 20, sorties vérifiées égales ; méthode, tableaux et limites complets dans `benchmarks/RESULTS.md`, reproductible avec `python3 benchmarks/bench.py`). Cette mesure a tourné sur un hôte partagé différent et plus chargé (AMD EPYC 9D64) que l'enregistrement, donc les chiffres absolus ne sont pas directement comparables entre versions ; `benchmarks/RESULTS.md` contient aussi des mesures avant/après de la même session. Les écarts sous ~20 % sont des égalités. Pmd natif est le plus rapide en vector (7.5 ms), au démarrage (0.6 ms) et au balayage de tableau (1.3 ms), et à égalité avec Zig en écriture+lecture de fichier (93.6 contre 94.0 ms) ; fib (8.0 ms) perd contre C/C++/Zig/Rust/Go et bat Bun/Java/Node/Deno/Python ; les chaînes (18.8 ms) perdent contre Go/C/Zig/Bun et battent Rust/C++/Java/Node/Deno/Python ; JSON (201.5 ms) bat Go/Zig/Java/Node/Deno/Python et perd contre Bun et les parseurs Rust/C/C++ écrits à la main (non comparable — voir RESULTS.md) ; arrays (7.1 ms) perdent contre Rust/Go/C/Zig. HTTP sur une seule connexion keep-alive : Pmd `/api/hello` 4964 req/s contre Go `net/http` 4893 (`/health` 5790 contre 4996, `/` 3713 contre 4649). Le vérifieur a contrôlé un programme de 100k frames en 171.4 ms. Le serveur MCP expose **21 outils** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`, `columnar`, `formal`) avec diagnostics structurés (code d'erreur stable, position frame/ligne, conseil de correction), plus `llms.txt`, `llms-full.txt`, `AGENTS.md` et des programmes `examples/agent/` exécutables pour les agents IA.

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


## Installation

Téléchargez Pmd 1.0.28 depuis les [GitHub Releases](https://github.com/PMD-Lang/pmd/releases) : archives pour Linux x86_64 et AArch64 ou paquet Debian, vérifiables avec `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

La version stable actuelle est 1.0.28. La spécification complète se trouve dans [SPEC.md](SPEC.md) (en anglais) ; cette page est un résumé.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
