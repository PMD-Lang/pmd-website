[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pmd-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/pmd-banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/pmd-banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Eine 128-Bit-Binärprogrammiersprache für KI-Agenten

**Pmd ist eine binäre Programmiersprache, die KI-Agenten schreiben, verifizieren und ausführen.** Programme sind Graphen aus festen 16-Byte-Befehlsrahmen. Ein statischer Verifizierer prüft vor jeder Ausführung Struktur, Grenzen, Typen, Aufruflimits und Fähigkeitsrechte, und die symbolische Assemblerform (`.pds`) hält Programme für Menschen und Agenten gleichermaßen lesbar.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.5](https://img.shields.io/badge/Version-1.0.5-informational.svg)](./CHANGELOG.md)
[![Spec: 112 opcodes](https://img.shields.io/badge/Spec-112%20opcodes-success.svg)](./SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Funktionen

- 112 Opcodes, ein einheitliches festes Rahmenformat (`.pd` v1.2), Verifizierung vor der Ausführung
- Nativer AOT-Compiler mit vollständiger Abdeckung für Linux x86_64 und AArch64, SIMD-Vektorcode
- Pmd Web: HTTP/1.1-Server, dessen Handler in Pmd selbst geschrieben werden
- AWS-Lambda-Custom-Runtime, Paketmanager, MCP- und LSP-Server, Formatierer und Rahmen-Debugger
- Keine externen Crates; zum Bauen genügt Cargo

**Benchmarks und KI-Unterstützung:** gemessener Vergleich nativ vs. Interpreter (best of 5, inklusive Startzeit; Methode und Grenzen vollständig in `benchmarks/RESULTS.md`, reproduzierbar mit `python3 benchmarks/bench.py`): fib(27) **92,4x**, Strings **5,2x**, JSON **2,4x**, Vektoren **1,6x**, und nativ **gewinnt** bei Datei-I/O (**1,3x**); Pmd Web lieferte `/api/hello` mit **9.564 req/s**, und der Verifier prüfte ein Programm mit 100k Frames in **133,7 ms**. Der MCP-Server bietet jetzt **16 Tools** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`) mit strukturierter Diagnose (stabiler Fehlercode, Frame-/Zeilenposition, Korrekturhinweis) plus `llms.txt`, `llms-full.txt`, `AGENTS.md` und lauffähigen `examples/agent/`-Programmen für KI-Agenten.

**Pmd 1.0.3 — Analyse-Tools für Agenten:** `pmd repair` verwandelt ein defektes Programm in eine strukturierte Diagnose plus maschinenlesbare Patches und wendet sichere Korrekturen (fehlende Capability, eindeutiger Opcode-/Capability-Tippfehler) in einer Schleife an, bis die Verifikation besteht; `pmd audit` meldet deklarierte gegenüber tatsächlich genutzten Capabilities und jede Effektstelle, mit Allow/Deny-Policy-Urteil für CI; `pmd diff` vergleicht zwei Programme per kanonischem SHA-256-Fingerabdruck (Kommentare und SSA-Umbenennungen sind unsichtbar), mit Opcode-/Capability-/Signaturänderungen und Verhaltensrisiko-Flags; `pmd budget` schätzt ausgeführte Frames (konstante Schleifen gefaltet), Aufruftiefe/-anzahl und Arena-Speicher gegen Caller-Budgets. Alle vier sind auch MCP-Tools (12 insgesamt), unterstützen `--json` und CI-Exit-Codes und führen das analysierte Programm nie aus.

**Pmd 1.0.5 — Benchmarks in 11 Sprachen und Optimierungen:** dieselben Workloads laufen jetzt in Pmd (Interpreter + nativ), Rust, Go, C, C++, Java, Zig, Node, Deno, Bun und Python (best of 5, inklusive Startzeit, Ausgaben sprachübergreifend geprüft; vollständige Tabelle auf der Benchmark-Seite). Native Datei-I/O: Schreiben+Lesen 44B x2000 ging von 81.1 ms (0.4x) auf 30.2 ms — nur hinter Zig (28.7), vor Rust (31.3), C (34.1), dem Interpreter (38.0) und Go (53.2). Der Array-Scan des Interpreters ging von 2,508.5 ms auf 17.2 ms (~146x; Arrays werden beim Lesen nicht mehr geklont). Das Entfernen der Gültigkeitsprüfungen im AOT plus Argumentlisten auf dem Stack senkte natives fib(27) von 20.4 ms auf 4.9 ms. Ein direkter HTTP-Handler hob Pmd Web `/api/hello` von 3,244 auf 9,564 req/s (Go `net/http`: 10,531 — Go ist auf allen drei Endpunkten weiterhin schneller, am knappsten bei `/health`, 10,201 gegen 11,064). Außerdem neu: Blockkopien per `rep movsb` und Vektor-Unrolling (für Letzteres wird kein gemessener Gewinn behauptet). Der Verifier prüfte 100k Frames in 133.7 ms.

**Pmd 1.0.4 — Proof-Zertifikate und deterministisches Replay:** `pmd certify` stellt für ein verifiziertes Programm ein JSON-Proof-Zertifikat aus (kanonischer Fingerprint, SHA-256 der .pd-Datei, deklarierte vs. tatsächlich genutzte Capabilities, Effektstellen, Limits, Verifier-Version, Digest-Siegel); `pmd verify-cert` prüft es unabhängig, indem es das Programm erneut verifiziert und jedes Feld neu berechnet — Manipulation, ein anderes Programm oder erhöhte Limits fallen mit Exit 1 auf. Es ist keine kryptografische Signatur: Ohne Schlüssel kann jeder ein Zertifikat für ein Programm ausstellen, das wirklich verifiziert, aber es gilt nicht für ein anderes Programm, Capability-Set oder andere Limits. `pmd record` zeichnet jeden Clock/Random/File/FFI/Print-Effekt in einer Hash-verketteten Aufzeichnung auf (auch Handler über `--call`); `pmd replay` führt das Programm mit den aufgezeichneten Ausgaben erneut aus, ohne Uhr/RNG zu lesen, Dateien anzufassen oder FFI aufzurufen, und endet bei Divergenz mit Exit 1. Replay läuft nur im Interpreter (native Binaries können nicht recorden/replayen), und Aufzeichnungen enthalten Effektdaten — behandeln Sie sie als sensibel. Alle vier sind auch MCP-Tools, insgesamt 16 (neu: `certify`, `verify_cert`, `record`, `replay`).

## Installation

Laden Sie Pmd 1.0.5 von den [GitHub Releases](https://github.com/PMD-Lang/pmd/releases) herunter: Tarballs für Linux x86_64 und AArch64 oder das Debian-Paket, prüfbar über `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

Die aktuelle stabile Version ist 1.0.5. Die vollständige Spezifikation steht in [SPEC.md](SPEC.md) (Englisch); diese Seite ist eine Zusammenfassung.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
