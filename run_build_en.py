#!/usr/bin/env python3
"""Render the English Pmd site + shared machine-readable files."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_en as B
from build_en_pages1 import HOME, SPEC
from build_en_pages2 import ISA, CLI, MCP, STDLIB, INSTALL, BENCHMARK, ROADMAP, CHANGELOG, WHITEPAPER, ABOUT

GROUP_LABELS = [
    ("data", "Data, constants & locals", "0x01–0xd2", 9),
    ("arith", "Arithmetic, math, reductions & bitwise", "0x10–0x2F, 0x38–0x39", 34),
    ("io", "Hardware I/O & contract", "0x30, 0x40", 2),
    ("control", "Control flow, functions & dispatch", "0x50–0x5C", 13),
    ("region", "Regions, typestate & columnar bridge", "0x60–0x6B", 12),
    ("syscall", "OS arguments, filesystem, clock & exit", "0x70–0x78", 9),
    ("net", "Sockets & epoll", "0x79–0x84", 12),
    ("chan", "Channels, eventfd & worker tasks", "0x85–0x90", 12),
    ("ffi", "C-ABI FFI", "0x91–0x92", 2),
]

def opcode_table():
    with open(os.path.join(B.ROOT, "assets", "opcodes.json")) as f:
        ops = json.load(f)
    parts = []
    for gid, label, rng, _n in GROUP_LABELS:
        rows = [o for o in ops if o["group"] == gid]
        trs = "".join(
            f'<tr><td><code>{o["hex"]}</code></td><td><code>{o["name"]}</code></td><td>{o["desc"]}</td></tr>'
            for o in rows)
        parts.append(
            f'<h2 id="g-{gid}">{label} — {rng} ({len(rows)})</h2>'
            f'<table class="opcodes"><tr><th>Opcode</th><th>Name</th><th>Description</th></tr>{trs}</table>')
    return "\n".join(parts)

def main():
    isa = ISA.replace("<!--OPCODES-->", opcode_table())
    B.add("en", "index", "Pmd (.pd) — A 128-Bit Binary Programming Language for AI Agents",
          "Pmd (.pd) is a 128-bit binary programming language for AI agents: fixed 16-byte instructions carrying algorithm, CPU schedule and memory-safety proof.",
          HOME, "pmd binary language ai agents 128-bit opcode verifier")
    B.add("en", "spec", "Pmd Binary Specification v1.0 (Frozen)",
          "Normative summary of the .pd format v1.2 binary format: PmdHeader, NodeFrame layout, ProofEntry kinds, sections 5a/5b/5c, verification and compatibility contract.",
          SPEC, "spec binary format PmdHeader NodeFrame ProofEntry")
    B.add("en", "isa", "ISA Reference Card — 112 Frozen Opcodes",
          "Complete 112-opcode v1.2 ISA reference card for Pmd (.pd): data, arithmetic, control flow, regions, syscalls, sockets, channels, FFI.",
          isa, "isa opcode reference card 112")
    B.add("en", "cli", "CLI Reference — pmd",
          "Complete reference for the pmd command line: new, check, link, build, run, autotune, trace, inspect, decompile, report-issue, certify, verify-cert, record, replay, version.",
          CLI, "cli pmd new check build run trace")
    B.add("en", "mcp", "MCP Server — pmd mcp",
          "pmd mcp: a stdio JSON-RPC 2.0 MCP server with 16 tools and 14 embedded resources for AI agents.",
          MCP, "mcp server pmd mcp tools json-rpc")
    B.add("en", "stdlib", "Standard Library — 11 Modules",
          "The Pmd standard library: 11 zero-new-opcode modules (vec, string, hashmap, io, http, sqlite, slab, json_tape, http_client, ws_frame, tls).",
          STDLIB, "stdlib vec string hashmap http sqlite tls")
    B.add("en", "install", "Install Pmd",
          "Install the Pmd (.pd) toolchain: build from source today, or the one-line installer after the first release.",
          INSTALL, "install download pmd install.sh")
    B.add("en", "benchmark", "Benchmarks",
          "Pmd benchmarks: reference measurements (filter-square-sum 51.53 GB/s, HTTP KV server, Pmd-50 96% pass@1) — not yet independently re-run for this release.",
          BENCHMARK, "benchmark performance GB/s Pmd-50")
    B.add("en", "roadmap", "Roadmap",
          "Pmd roadmap: features shipped in 1.0.3, and Pmd phases 1–5 (publish, packaging, stdlib, tooling, proof).",
          ROADMAP, "roadmap milestones phases")
    B.add("en", "changelog", "Changelog",
          "Pmd changelog: 1.0.4 proof certificates + deterministic replay (certify, verify-cert, record, replay; MCP 16 tools); 1.0.3 agent analysis tools; 1.0.2 benchmarks + AI support.",
          CHANGELOG, "changelog release history")
    B.add("en", "whitepaper", "Whitepaper — First Principles of a Binary Language for AI Agents",
          "Summary of the Pmd whitepaper v0.1: first principles, results and citation. The original Zenodo DOI belongs to the original publication.",
          WHITEPAPER, "whitepaper first principles citation")
    B.add("en", "about", "About Pmd",
          "About Pmd (.pd): Pmd Language, MIT OR Apache-2.0. License and contact: thuong@pmdlang.com.",
          ABOUT, "about license contact")

    # search index (English)
    with open(os.path.join(B.ROOT, "assets", "search-en.json"), "w") as f:
        json.dump(B.PAGES, f, indent=1)

    # robots.txt
    robots = """User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-Web
Allow: /

User-agent: anthropic-ai
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot-Extended
Allow: /

Sitemap: https://pmdlang.com/sitemap.xml
"""
    with open(os.path.join(B.ROOT, "robots.txt"), "w") as f:
        f.write(robots)

    # 404 page
    body_404 = """<h1>404 — Page not found</h1>
<p>The page you are looking for does not exist on pmdlang.com. It may have moved, or the link may be wrong.</p>
<div class="cta"><a class="btn" href="/">Go to the homepage</a><a class="btn ghost" href="/spec/">Read the spec</a><a class="btn ghost" href="/isa/">ISA reference</a></div>
<p class="muted">If you followed a link from this site, please report it to <a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a>.</p>"""
    with open(os.path.join(B.ROOT, "404.html"), "w") as f:
        f.write(B.page("en", "index", "404 — Page Not Found",
                       "The page you are looking for does not exist on pmdlang.com.", body_404))

    # llms.txt
    llms = """# Pmd (.pd)

> Pmd (.pd) is a 128-bit binary programming language for AI agents: fixed 16-byte
> instructions carrying algorithm, CPU schedule and memory-safety proof.
> Domain: https://pmdlang.com — Contact: thuong@pmdlang.com

## Quickstart

```bash
# Build from source (release tarballs come with the first public release)
git clone https://github.com/PMD-Lang/pmd.git && cd pmd
cargo build --release
./target/release/pmd new hello_pmd && cd hello_pmd
./target/release/pmd check
./target/release/pmd run   # Output=77999800.000000
```

## Docs

- [Pmd homepage](https://pmdlang.com/)
- [Binary spec v1.2 (frozen)](https://pmdlang.com/spec/)
- [ISA reference card — 112 opcodes](https://pmdlang.com/isa/)
- [CLI reference](https://pmdlang.com/cli/)
- [MCP server](https://pmdlang.com/mcp/)
- [Standard library](https://pmdlang.com/stdlib/)
- [Install](https://pmdlang.com/install/)
- [Pmd Web — build and deploy websites](https://pmdlang.com/web/)
- [Pmd Cloud — deploy on AWS (Lambda, Fargate, App Runner, EC2 Graviton)](https://pmdlang.com/cloud/)
- [Benchmarks (reference measurements)](https://pmdlang.com/benchmark/)
- [Roadmap](https://pmdlang.com/roadmap/)
- [Changelog](https://pmdlang.com/changelog/)
- [Whitepaper](https://pmdlang.com/whitepaper/)
- [About Pmd](https://pmdlang.com/about/)

## MCP server (pmd mcp)

- Manifest: https://pmdlang.com/.well-known/mcp.json
- Transport: stdio JSON-RPC 2.0, command `pmd mcp`
- 11 tools: pmd_isa_reference, pmd_assemble_and_verify, pmd_diagnose_and_repair_hint,
  pmd_link_modules, pmd_decompile_and_inspect, pmd_test_differential,
  pmd_autotune_schedule, pmd_compile_standalone, pmd_trace, pmd_cas_intrinsics,
  pmd_report_issue
- 14 resources: pmd://spec/isa-card, pmd://spec/diagnostics, pmd://stdlib/catalog,
  pmd://stdlib/{vec,string,hashmap,io,http,sqlite,slab,json_tape,http_client,ws_frame,tls}

## Key facts

- 112 frozen opcodes (0x01..=0x92), 14 ProofRuleKinds, PD_MAGIC = b"PMD\\x00\\x01\\x00\\x00\\x00"
- File extensions: .pd (binary), .pds (symbolic text)
- CLI: pmd new/check/link/build/run/autotune/trace/inspect/decompile/report-issue/version
- AOT targets (zero LLVM): Linux x86_64 + AArch64 ELF64, macOS AArch64 Mach-O 64, Windows x86_64 PE32+
- License: MIT OR Apache-2.0.
"""
    with open(os.path.join(B.ROOT, "llms.txt"), "w") as f:
        f.write(llms)

    # llms-full.txt — 1-shot full reference for AI agents
    llms_full = llms + """
## Binary format v1.0 (frozen)

- Magic: PD_MAGIC = b"PMD\\x00\\x01\\x00\\x00\\x00" (major 1, minor 0)
- Layout: PmdHeader 64 B | ArenaDescriptor table (16 B each) | ProofEntry table
  (16 B each) | NodeFrame table (16 B each) | const_data | link_meta (PDMK v1) |
  ffi_meta (PDFF v1/v2)
- NodeFrame (16 B): opcode u8 | type_lane u8 | schedule_hint u8 | proof_idx u8 |
  token_op u32 [mode:2b|id:14b|ver:16b] | in_a u32 | in_b u32
- 112 opcodes 0x01..=0x92. 14 ProofRuleKinds. CapabilityMask: NONE 0x00,
  NET_RING 0x01, STORAGE_DMA 0x02, GPU_DISPATCH 0x04, DIVERGE 0x08, FS_READ 0x10,
  FS_WRITE 0x20, NET 0x40, CLOCK 0x80, STDIO 0x100, TASK 0x200, FFI 0x400.
- Trap exits (disjoint from SysExit 0..63): 70 contract/loop, 71 bounds,
  72 div/rem, 73 cast, 74 region limit, 75 call depth/stack, 76 CallIndirect.
- Every operand references an earlier node (< i): single-pass O(N) verification.

## Example .pds program (7 nodes, sums x^2 for x > 100.0)

```
cap 0x0
arena 0 len=4096 lane=f64x8 mut=false align=64 ver=1
node $n0 = ArenaInput f64x8 fg=1 pol=simd proof=0 tok=read(0,1) a=0 b=0
node $n1 = ConstF64 f64x1 fg=1 pol=simd proof=0 tok=pure const=100.0
node $n2 = CmpGt maskx8 fg=1 pol=simd proof=0 tok=pure a=$n0 b=$n1
node $n3 = Mul f64x8 fg=1 pol=simd proof=0 tok=pure a=$n0 b=$n0
node $n4 = SelectZero f64x8 fg=1 pol=simd proof=0 tok=pure a=$n2 b=$n3
node $n5 = ReduceSum f64x1 fg=1 pol=simd proof=0 tok=pure a=$n4 b=0
node $n6 = AssertContract f64x1 fg=1 pol=simd proof=0 tok=pure a=$n5 b=0
output $n6
```

## Full pages

All pages at https://pmdlang.com/ (see llms.txt for the list) plus this file.
Contact: thuong@pmdlang.com — Repository: https://github.com/PMD-Lang/pmd
"""
    with open(os.path.join(B.ROOT, "llms-full.txt"), "w") as f:
        f.write(llms_full)

    # .well-known/mcp.json
    mcp = {
        "schemaVersion": "1.0",
        "name": "pmd mcp",
        "version": "1.0.4",
        "description": "Pmd (.pd) MCP server — 16 tools for AI agents to check, run, inspect, format, decompile, scaffold, benchmark, explain, repair, audit, diff, budget, certify, verify certificates, record and replay .pd/.pds programs. Pmd MCP server.",
        "transport": {"type": "stdio", "command": "pmd mcp"},
        "installCommand": "cargo install --git https://github.com/PMD-Lang/pmd.git pmd mcp",
        "homepage": "https://pmdlang.com/mcp/",
        "repository": "https://github.com/PMD-Lang/pmd",
        "contact": "thuong@pmdlang.com",
        "tools": [
            {"name": "pmd_isa_reference", "description": "Read the embedded Pmd v1.0 112-opcode ISA Reference Card or inspect a stdlib module."},
            {"name": "pmd_assemble_and_verify", "description": "Assemble .pds text into a .pd binary and run the O(N) linear verifier."},
            {"name": "pmd_diagnose_and_repair_hint", "description": "Return a structured PMD-E* diagnostic with repair hint and example fix."},
            {"name": "pmd_link_modules", "description": "Verify and deterministically link 1-32 .pds modules (stdlib prependable)."},
            {"name": "pmd_decompile_and_inspect", "description": "Decompile (.pds) or disassemble (NodeFrame table) a .pd binary."},
            {"name": "pmd_test_differential", "description": "Prove Tier 0 == native AOT (structured) or Tier 0/1/2 equivalence (columnar)."},
            {"name": "pmd_autotune_schedule", "description": "Sweep schedule hints and return the tuned .pds program."},
            {"name": "pmd_compile_standalone", "description": "Compile to a standalone native executable or C-ABI shared library."},
            {"name": "pmd_trace", "description": "White-box trace: per-node min, max, sum/trues, NaN/Inf count, samples."},
            {"name": "pmd_cas_intrinsics", "description": "List verified 64-bit content-addressed intrinsics."},
            {"name": "pmd_report_issue", "description": "Confirmation-gated GitHub issue reporter (preview by default)."}
        ],
        "resources": [
            "pmd://spec/isa-card", "pmd://spec/diagnostics", "pmd://stdlib/catalog",
            "pmd://stdlib/vec", "pmd://stdlib/string", "pmd://stdlib/hashmap",
            "pmd://stdlib/io", "pmd://stdlib/http", "pmd://stdlib/sqlite",
            "pmd://stdlib/slab", "pmd://stdlib/json_tape", "pmd://stdlib/http_client",
            "pmd://stdlib/ws_frame", "pmd://stdlib/tls"
        ]
    }
    wk = os.path.join(B.ROOT, ".well-known")
    os.makedirs(wk, exist_ok=True)
    with open(os.path.join(wk, "mcp.json"), "w") as f:
        json.dump(mcp, f, indent=2)

    print(f"Built {len(B.PAGES)} English pages + robots.txt + 404.html + llms.txt + .well-known/mcp.json")

if __name__ == "__main__":
    main()
