[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pmd-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/pmd-banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/pmd-banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — Un lenguaje de programación binario de 128 bits para agentes de IA

**Pmd es un lenguaje de programación binario diseñado para que los agentes de IA lo escriban, lo verifiquen y lo ejecuten.** Los programas son grafos de marcos de instrucciones fijos de 16 bytes. Un verificador estático comprueba la estructura, los límites, los tipos, los límites de llamadas y los permisos de capacidad antes de ejecutar, y la forma de ensamblador simbólico (`.pds`) mantiene los programas legibles para humanos y agentes.

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.5](https://img.shields.io/badge/Version-1.0.5-informational.svg)](./CHANGELOG.md)
[![Spec: 112 opcodes](https://img.shields.io/badge/Spec-112%20opcodes-success.svg)](./SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## Características

- 112 opcodes, un único formato de marco fijo (`.pd` v1.2), verificación antes de ejecutar
- Compilador AOT nativo con cobertura completa para Linux x86_64 y AArch64, generación de código vectorial SIMD
- Pmd Web: servidor HTTP/1.1 cuyos manejadores se escriben en el propio Pmd
- Runtime personalizado de AWS Lambda, gestor de paquetes, servidores MCP y LSP, formateador y depurador por marcos
- Sin crates externos; para compilar basta Cargo

**Benchmarks y soporte de IA:** comparación medida nativo vs intérprete (mejor de 5 ejecuciones, arranque incluido; método y límites completos en `benchmarks/RESULTS.md`, reproducible con `python3 benchmarks/bench.py`): fib(27) **92,4x**, cadenas **5,2x**, JSON **2,4x**, vectores **1,6x**, y el nativo **gana** en E/S de archivos (**1,3x**); Pmd Web sirvió `/api/hello` a **9.564 req/s** y el verificador comprobó un programa de 100k frames en **133,7 ms**. El servidor MCP ahora expone **16 herramientas** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`) con diagnósticos estructurados (código de error estable, posición de frame/línea, consejo de corrección), además de `llms.txt`, `llms-full.txt`, `AGENTS.md` y ejemplos ejecutables en `examples/agent/` para agentes de IA.

**Pmd 1.0.3 — herramientas de análisis para agentes:** `pmd repair` convierte un programa roto en un diagnóstico estructurado más parches legibles por máquina, aplicando correcciones seguras (capability faltante, error tipográfico inequívoco de opcode/capability) en bucle hasta que verifica; `pmd audit` informa de las capabilities declaradas frente a las realmente usadas y cada sitio de efecto, con un veredicto de política allow/deny para CI; `pmd diff` compara dos programas por huella SHA-256 canónica (comentarios y renombres SSA invisibles), con cambios de opcode/capability/firma y marcas de riesgo de comportamiento; `pmd budget` estima frames ejecutados (bucles constantes plegados), profundidad/número de llamadas y memoria de arena frente a presupuestos del llamante. Las cuatro son también herramientas MCP (12 en total), admiten `--json` y códigos de salida para CI, y nunca ejecutan el programa analizado.

**Pmd 1.0.5 — benchmarks en 11 lenguajes y optimizaciones:** las mismas cargas ahora se ejecutan en Pmd (intérprete + nativo), Rust, Go, C, C++, Java, Zig, Node, Deno, Bun y Python (best of 5, arranque incluido, salidas verificadas entre lenguajes; tabla completa en la página de Benchmarks). E/S de archivos nativa: escritura+lectura 44B x2000 pasó de 81.1 ms (0.4x) a 30.2 ms — solo detrás de Zig (28.7), por delante de Rust (31.3), C (34.1), el intérprete (38.0) y Go (53.2). El escaneo de arreglos del intérprete pasó de 2,508.5 ms a 17.2 ms (~146x; los arreglos ya no se clonan en cada lectura). La eliminación de comprobaciones de validez en AOT más las listas de argumentos en pila redujeron fib(27) nativo de 20.4 ms a 4.9 ms. Un manejador HTTP directo elevó Pmd Web `/api/hello` de 3,244 a 9,564 req/s (Go `net/http`: 10,531 — Go sigue siendo más rápido en los tres endpoints, el más ajustado `/health`, 10,201 contra 11,064). También se añadieron copias en bloque con `rep movsb` y desenrollado vectorial (sin ganancia medida reivindicada para este último). El verificador comprobó 100k marcos en 133.7 ms.

**Pmd 1.0.4 — certificados de prueba y replay determinista:** `pmd certify` emite un certificado de prueba JSON para un programa verificado (huella canónica, SHA-256 del .pd, capabilities declaradas frente a usadas, sitios de efectos, límites, versión del verificador, sello digest); `pmd verify-cert` lo comprueba de forma independiente re-verificando el programa y recalculando cada campo, así que la falsificación, otro programa o límites elevados fallan con exit 1. No es una firma criptográfica: sin clave, cualquiera puede certificar un programa que realmente verifica, pero el certificado no puede validar otro programa, conjunto de capabilities o límites. `pmd record` registra cada efecto clock/random/file/FFI/print en una grabación encadenada por hash (incluidos handlers vía `--call`); `pmd replay` vuelve a ejecutar con las salidas grabadas, sin leer el reloj/RNG, sin tocar archivos ni llamar a FFI, y sale con exit 1 si hay divergencia. El replay es solo para el intérprete (los binarios nativos no graban ni reproducen) y las grabaciones contienen datos de efectos: trátalas como sensibles. Los cuatro son también herramientas MCP: 16 en total (nuevas: `certify`, `verify_cert`, `record`, `replay`).

## Instalación

Descarga Pmd 1.0.5 desde [GitHub Releases](https://github.com/PMD-Lang/pmd/releases): paquetes tar para Linux x86_64 y AArch64 o el paquete Debian, verificables con `SHA256SUMS`.

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

La versión estable actual es 1.0.5. La especificación completa está en [SPEC.md](SPEC.md) (en inglés); esta página es un resumen.

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
