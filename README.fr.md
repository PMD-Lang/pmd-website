[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pmd-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/pmd-banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/pmd-banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Un langage de programmation binaire 128 bits pour agents IA

**Pmd est un langage de programmation binaire conçu pour être écrit, vérifié et exécuté par des agents IA.** Les programmes sont des graphes de trames d'instructions fixes de 16 octets. Un vérificateur statique contrôle la structure, les bornes, les types, les limites d'appel et les autorisations avant toute exécution, et la forme assembleur symbolique (`.pds`) garde les programmes lisibles pour les humains comme pour les agents.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.5](https://img.shields.io/badge/Version-1.0.5-informational.svg)](./CHANGELOG.md)
[![Spec: 112 opcodes](https://img.shields.io/badge/Spec-112%20opcodes-success.svg)](./SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Fonctionnalités

- 112 opcodes, un format de trame fixe unique (`.pd` v1.2), vérification avant exécution
- Compilateur AOT natif couvrant intégralement Linux x86_64 et AArch64, génération de code vectoriel SIMD
- Pmd Web : serveur HTTP/1.1 dont les gestionnaires sont écrits en Pmd même
- Runtime personnalisé AWS Lambda, gestionnaire de paquets, serveurs MCP et LSP, formateur et débogueur par trame
- Aucune crate externe ; Cargo suffit pour compiler

**Benchmarks et support IA :** comparaison mesurée natif vs interpréteur (meilleur de 5 exécutions, démarrage inclus ; méthode et limites complètes dans `benchmarks/RESULTS.md`, reproductible avec `python3 benchmarks/bench.py`) : fib(27) **92,4x**, chaînes **5,2x**, JSON **2,4x**, vecteurs **1,6x**, et le natif **gagne** sur les E/S fichier (**1,3x**) ; Pmd Web a servi `/api/hello` à **9 564 req/s** et le vérificateur a contrôlé un programme de 100k frames en **133,7 ms**. Le serveur MCP expose désormais **16 outils** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`) avec des diagnostics structurés (code d'erreur stable, position frame/ligne, conseil de correction), plus `llms.txt`, `llms-full.txt`, `AGENTS.md` et des exemples exécutables `examples/agent/` pour les agents IA.

**Pmd 1.0.3 — outils d'analyse pour agents :** `pmd repair` transforme un programme cassé en diagnostic structuré plus correctifs lisibles par machine, en appliquant les corrections sûres (capability manquante, faute de frappe opcode/capability sans ambiguïté) en boucle jusqu'à vérification ; `pmd audit` rapporte les capabilities déclarées par rapport à celles réellement utilisées et chaque site d'effet, avec un verdict de politique allow/deny pour la CI ; `pmd diff` compare deux programmes par empreinte SHA-256 canonique (commentaires et renommages SSA invisibles), avec changements d'opcode/capability/signature et drapeaux de risque comportemental ; `pmd budget` estime les frames exécutées (boucles constantes pliées), la profondeur/le nombre d'appels et la mémoire d'arena par rapport aux budgets de l'appelant. Les quatre sont aussi des outils MCP (12 au total), prennent en charge `--json` et les codes de sortie CI, et n'exécutent jamais le programme analysé.

**Pmd 1.0.5 — benchmarks 11 langages et optimisations:** les mêmes charges tournent désormais en Pmd (interpréteur + natif), Rust, Go, C, C++, Java, Zig, Node, Deno, Bun et Python (best of 5, démarrage inclus, sorties vérifiées entre langages ; tableau complet sur la page Benchmarks). E/S fichier native : écriture+lecture 44B x2000 passe de 81.1 ms (0.4x) à 30.2 ms — deuxième derrière Zig (28.7), devant Rust (31.3), C (34.1), l'interpréteur (38.0) et Go (53.2). Le balayage de tableau de l'interpréteur passe de 2,508.5 ms à 17.2 ms (~146x ; les tableaux ne sont plus clonés à chaque lecture). L'élimination des contrôles de validité AOT et les listes d'arguments sur la pile réduisent fib(27) natif de 20.4 ms à 4.9 ms. Un gestionnaire HTTP direct fait passer Pmd Web `/api/hello` de 3,244 à 9,564 req/s (Go `net/http` : 10,531 — Go reste plus rapide sur les trois endpoints, le plus serré étant `/health`, 10,201 contre 11,064). Ajouts : copies en bloc `rep movsb` et déroulement vectoriel (aucun gain mesuré revendiqué pour ce dernier). Le vérificateur a contrôlé 100k trames en 133.7 ms.

**Pmd 1.0.4 — certificats de preuve et replay déterministe:** `pmd certify` émet un certificat de preuve JSON pour un programme vérifié (empreinte canonique, SHA-256 du .pd, capabilities déclarées vs utilisées, sites d'effets, limites, version du vérificateur, scellé digest) ; `pmd verify-cert` le contrôle indépendamment en re-vérifiant le programme et en recalculant chaque champ : falsification, autre programme ou limites relevées échouent avec exit 1. Ce n'est pas une signature cryptographique — sans clé, n'importe qui peut certifier un programme qui vérifie vraiment, mais le certificat ne peut pas valider un autre programme, un autre ensemble de capabilities ou d'autres limites. `pmd record` enregistre chaque effet clock/random/file/FFI/print dans un enregistrement chaîné par hash (y compris les handlers via `--call`) ; `pmd replay` réexécute à partir des sorties enregistrées, sans lire l'horloge/RNG, sans toucher aux fichiers ni appeler FFI, et sort en exit 1 en cas de divergence. Le replay est réservé à l'interpréteur (les binaires natifs ne font ni record ni replay) et les enregistrements contiennent des données d'effets : traitez-les comme sensibles. Les quatre sont aussi des outils MCP — 16 au total (nouveaux : `certify`, `verify_cert`, `record`, `replay`).

## Installation

Téléchargez Pmd 1.0.5 depuis les [GitHub Releases](https://github.com/PMD-Lang/pmd/releases) : archives pour Linux x86_64 et AArch64 ou paquet Debian, vérifiables avec `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

La version stable actuelle est 1.0.5. La spécification complète se trouve dans [SPEC.md](SPEC.md) (en anglais) ; cette page est un résumé.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
