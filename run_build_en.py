#!/usr/bin/env python3
"""Render the English Pmd site + shared machine-readable files.
DEPRECATED (2026-12-13, Pmd 1.0.24): the page bodies in the
build_en* templates predate the current live design/content.
Do not run them to regenerate the live site without first
re-syncing the bodies from the live HTML; layout/content would
regress. Version/current strings below are kept at 1.0.24 /
22 MCP tools / 285 tests so an accidental run does not
reintroduce old version numbers.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_en as B
from build_en_pages1 import HOME, SPEC
from build_en_pages2 import ISA, CLI, MCP, STDLIB, INSTALL, BENCHMARK, ROADMAP, CHANGELOG, WHITEPAPER, ABOUT

GROUP_LABELS = [
    ('core', 'Constants, arena and functions', "0x01–0x0b", 11),
    ('arith', 'Arithmetic', "0x10–0x1b", 9),
    ('cmp', 'Comparison', "0x20–0x25", 6),
    ('select', 'Selection and reduction', "0x30–0x41", 4),
    ('print', 'Assertions and printing', "0x50–0x52", 3),
    ('control', 'Control flow', "0x60–0x63", 4),
    ('strings', 'Strings and bytes', "0x70–0x82", 19),
    ('arrays', 'Arrays', "0x88–0x8e", 7),
    ('convert', 'Conversions and logic', "0x90–0x94", 5),
    ('json', 'JSON', "0xa0–0xb0", 17),
    ('stdlib', 'Time, random and file I/O', "0xb8–0xc0", 9),
    ('routing', 'Routing helpers', "0xc1–0xc4", 4),
    ('closure', 'Closures, globals, result and FFI', "0xc5–0xd2", 14),
    ('sqlite', 'SQLite', "0xd3–0xd6", 4),
]

def opcode_table():
    with open(os.path.join(B.ROOT, "assets", "opcodes.json")) as f:
        ops = json.load(f)
    parts = []
    for gid, label, rng, _n in GROUP_LABELS:
        rows = [o for o in ops if o["group"] == gid]
        trs = "".join(
            f'<tr><td><code>{o["hex"]}</code></td><td><code>{o["name"]}</code></td><td>{label}</td>'
            f'<td>{("<code>"+o["cap"]+"</code>") if o.get("cap") else "—"}</td></tr>'
            for o in rows)
        parts.append(
            f'<h2 id="g-{gid}">{label} — {rng} ({len(rows)})</h2>'
            f'<table class="opcodes"><tr><th>Code</th><th>Opcode</th><th>Group</th><th>Capability</th></tr>{trs}</table>')
    return "\n".join(parts)

def main():
    isa = ISA.replace("<!--OPCODES-->", opcode_table())
    B.add("en", "index", "Pmd (.pd) — A 128-Bit Binary Programming Language for AI Agents",
          "Pmd (.pd) 1.0.24: fixed 16-byte SSA binary instructions, typed lanes, declared capabilities, static verification, interpreter and native Linux AOT, MCP server with 22 tools.",
          HOME, "pmd binary language ai agents 128-bit opcode verifier")
    B.add("en", "spec", 'Pmd Binary Specification — .pd Format v1.2',
          'Summary of the current Pmd specification: PMDC magic, 64-byte header, 16-byte SSA frames, typed lanes, capabilities, verifier, limits, MCP 22 tools, proof certificates and deterministic replay.',
          SPEC, 'spec binary format PMDC frame verifier capabilities')
    B.add("en", "isa", 'ISA Reference Card — 116 Opcodes',
          'Complete 116-opcode reference for Pmd (.pd) format v1.2: constants and functions, arithmetic, strings, arrays, JSON, stdlib effects, closures, globals, result and FFI, with required capabilities.',
          isa, "isa opcode reference card 116")
    B.add("en", "cli", "CLI Reference — pmd",
          "Complete reference for the pmd command line: new, check, run, build, serve, inspect, decompile, fmt, install, repair, audit, diff, budget, certify, verify-cert, record, replay, difftest, telemetry, debug, trace, mcp, lsp.",
          CLI, "cli pmd new check build run trace")
    B.add("en", "mcp", "MCP Server — pmd mcp",
          "pmd mcp: a stdio JSON-RPC 2.0 MCP server with 22 tools and 14 embedded resources for AI agents.",
          MCP, "mcp server pmd mcp tools json-rpc")
    B.add("en", "stdlib", 'Standard Library — Built-in Opcodes',
          'The Pmd standard library as built into the 116-opcode ISA: JSON, strings and bytes, arrays, time, random, file I/O and routing helpers, gated by capabilities.',
          STDLIB, 'stdlib json strings arrays file io')
    B.add("en", "install", "Install Pmd",
          "Install Pmd 1.0.25 on Ubuntu/Debian with the .deb package, the Linux tarball, install.sh, or cargo — plus a web server example and the apt repository roadmap.",
          INSTALL, "install download pmd install.sh")
    B.add("en", "benchmark", "Benchmarks",
          "Pmd 1.0.24 benchmarks: cross-language table vs Rust, Go, C, C++, Java, Zig, Node, Deno, Bun and Python, HTTP Pmd vs Go, method and caveats.",
          BENCHMARK, "benchmark performance cross-language http 1.0.24 formal columnar 1.0.21 1.0.19 1.0.11 agent harness fair vector")
    B.add("en", "roadmap", "Roadmap",
          'Pmd 1.0.25 ships the feature set below. The work ahead is depth and reach, in that order — nothing here is claimed before it is measured.',
          ROADMAP, "roadmap milestones phases")
    B.add("en", "changelog", "Changelog",
          "Pmd changelog: 1.0.24; 1.0.22; 1.0.21; 1.0.20; 1.0.20; 1.0.19; 1.0.18; 1.0.17; 1.0.16; 1.0.15; 1.0.14; 1.0.13; 1.0.12; 1.0.11; 1.0.10; 1.0.9; 1.0.8; 1.0.7; 1.0.6 11-language benchmarks + optimizations; 1.0.4 proof certificates + deterministic replay (certify, verify-cert, record, replay; MCP 16 tools); 1.0.3 agent analysis tools; 1.0.2 benchmarks + AI support.",
          CHANGELOG, "changelog release history 1.0.24 formal 1.0.21 1.0.19 1.0.18 1.0.17 1.0.16 1.0.15 1.0.14 1.0.13 1.0.12 1.0.11")
    B.add("en", "whitepaper", "Whitepaper — First Principles of a Binary Language for AI Agents",
          'First principles of Pmd (.pd): fixed 16-byte SSA frames, static verification, declared capabilities, bounded deterministic execution, proof certificates and replay, with measured 1.0.6 results and honest limits.',
          WHITEPAPER, "whitepaper first principles citation")
    B.add("en", "about", "About Pmd",
          "About Pmd (.pd): Pmd Language, MIT OR Apache-2.0. License and contact: thuong@pmdlang.com.",
          ABOUT, "about license contact")

    # NOTE: assets/search-*.json, llms.txt, llms-full.txt and
    # .well-known/mcp.json are curated/synchronized separately (20 MCP tools) and are intentionally NOT overwritten here, so a
    # rebuild cannot regress them. Web/Cloud pages are likewise kept.

    print(f"Built {len(B.PAGES)} English pages + robots.txt + 404.html (curated llms/mcp.json/search preserved)")

if __name__ == "__main__":
    main()
