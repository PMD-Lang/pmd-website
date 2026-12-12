"""English page bodies, part 1: home, spec, isa, cli. Imported by build_en.py."""
HOME = """
<section class="hero">
<p><span class="badge">Pmd 1.0.1</span> <span class="badge green">First public release</span> <span class="badge">112-opcode ISA · .pd format v1.2</span></p>
<h1>Pmd (.pd) — a 128-bit binary programming language for AI agents</h1>
<p class="tagline">AI thinks in numbers and CPUs run binary — yet C, Go and Rust still make AI type human text and wait seconds for a compiler to guess what it meant. Pmd deletes the text middleman: AI emits fixed 16-byte binary instructions that already carry the algorithm, the CPU schedule and the memory-safety proof.</p>
<div class="cta"><a class="btn" href="/install/">Install Pmd</a><a class="btn ghost" href="/spec/">Read the v1.0 spec</a><a class="btn ghost" href="/isa/">112-opcode ISA</a></div>
<div class="stats">
<div class="stat"><b>~5.8 ns</b><span>verifier time per instruction (reference measurement)</span></div>
<div class="stat"><b>16 bytes</b><span>one fixed instruction = algorithm + schedule + proof</span></div>
<div class="stat"><b>112</b><span>frozen opcodes, 0x01–0xd2</span></div>
<div class="stat"><b>4</b><span>zero-LLVM native targets: Linux x86_64 / AArch64, macOS ARM64, Windows x86_64</span></div>
<div class="stat"><b>11</b><span>stdlib modules, zero new opcodes</span></div>
<div class="stat"><b>11</b><span>MCP tools for AI agents</span></div>
</div>
</section>

<section class="workbench">
<h2>Live .pd binary image · 7 SSA nodes = 208 bytes → 884-byte ELF64</h2>
<p>Click any 16-byte instruction frame below to decode its bits, its verifier proof and its trace. This is the exact program from <code>pmd new</code>: it sums <code>x²</code> for all <code>x &gt; 100.0</code> over a 4,096-element f64 arena. Verified result: <strong>77,999,800</strong> — identical in Tier 0 and in native ELF64.</p>
<div class="wb-frames">
<button class="wb-frame sel" data-node="0" type="button">#0 ArenaInput</button>
<button class="wb-frame" data-node="1" type="button">#1 ConstF64</button>
<button class="wb-frame" data-node="2" type="button">#2 CmpGt</button>
<button class="wb-frame" data-node="3" type="button">#3 Mul</button>
<button class="wb-frame" data-node="4" type="button">#4 SelectZero</button>
<button class="wb-frame" data-node="5" type="button">#5 ReduceSum</button>
<button class="wb-frame" data-node="6" type="button">#6 AssertContract</button>
</div>
<div class="wb-detail" id="wb-detail">Node #0 — ArenaInput f64x8
opcode 0x01 · type_lane f64x8 · schedule simd (fg=1) · proof 0 · tok=read(0,1)
Loads the 4,096-element f64 column from arena 0. Pure columnar input; no bounds check needed (shape-proven).</div>
<pre><code># src/main.pds — 7-node 128-bit symbolic SSA-DAG program
cap 0x0
arena 0 len=4096 lane=f64x8 mut=false align=64 ver=1
node $n0 = ArenaInput f64x8 fg=1 pol=simd proof=0 tok=read(0,1) a=0 b=0
node $n1 = ConstF64 f64x1 fg=1 pol=simd proof=0 tok=pure const=100.0
node $n2 = CmpGt maskx8 fg=1 pol=simd proof=0 tok=pure a=$n0 b=$n1
node $n3 = Mul f64x8 fg=1 pol=simd proof=0 tok=pure a=$n0 b=$n0
node $n4 = SelectZero f64x8 fg=1 pol=simd proof=0 tok=pure a=$n2 b=$n3
node $n5 = ReduceSum f64x1 fg=1 pol=simd proof=0 tok=pure a=$n4 b=0
node $n6 = AssertContract f64x1 fg=1 pol=simd proof=0 tok=pure a=$n5 b=0
output $n6</code></pre>
<pre><code>$ pmd new hello_pmd &amp;&amp; cd hello_pmd
$ pmd check
[PMD CHECK OK] src/main.pds | Nodes=7 | ZeroBoundsChecks=true
$ pmd run
[PMD RUN OK] Output=77999800.000000 (Tier0 Oracle=77999800.000000, Native ELF64=77999800.000000)</code></pre>
</section>

<section>
<h2>One 16-byte instruction = algorithm + schedule + proof</h2>
<div class="grid">
<div class="card"><h3>1 · Zero text parsing</h3><p>AI emits 16-byte binary bricks directly — or assembles flat <code>.pds</code> listings in microseconds. A 7-step pipeline over 10 million numbers is 208 bytes as <code>.pd</code> and compiles to a standalone 884-byte Linux ELF64 executable. No lexer, no AST, no syntax errors.</p></div>
<div class="card"><h3>2 · Versioned memory tickets</h3><p>Every arena is a room with a numbered ticket starting at version 1. Many instructions may read version 1 together (<code>ReadLease</code>). An in-place mutation needs <code>AffineConsume</code>, bumps the room to version 2, and any stale version-1 ticket is rejected at load time in O(1) — Rust-grade safety without a borrow checker.</p></div>
<div class="card"><h3>3 · Zero-trust sandbox</h3><p>Bounds certificates (<code>ProofEntry</code>) are presented at load time for slices and gathers. The 64-bit <code>CapabilityMask</code> in the file header is a hardware permission switch: with <code>cap 0x0</code> the binary is physically blocked from touching the network or disk.</p></div>
<div class="card"><h3>4 · White-box auditability</h3><p>Humans never type binary to stay in control: they set the data layout, the capability mask and the output contract; AI regenerates the <code>.pd</code> binary. <code>pmd decompile</code> gives readable text, <code>pmd trace</code> shows exact min, max, sum and NaN counts at every step.</p></div>
</div>
</section>

<section>
<h2>Mutate one byte, change the hardware schedule — not the algorithm</h2>
<p>On an 80&nbsp;MB workload (10,000,000 f64 values: filter &gt; 1000.0, square, sum), changing only byte 2 (<code>schedule_hint</code>) of the multiply node changes how the same algorithm runs. Figures below are <strong>reference measurements, not yet independently re-run for this release</strong>.</p>
<table>
<tr><th>Implementation</th><th>Time</th><th>Throughput</th></tr>
<tr><td>Imperative AoS + Vec::collect()</td><td>70.66 ms</td><td>1.13 GB/s</td></tr>
<tr><td>Idiomatic Rust SoA (filter/map/sum)</td><td>19.12 ms</td><td>4.18 GB/s</td></tr>
<tr><td>Hand-written C/Rust, 8 accumulators</td><td>7.32 ms</td><td>10.92 GB/s</td></tr>
<tr><td>Pmd Tier 2 fused SIMD (0x11)</td><td>5.91 ms</td><td>13.53 GB/s</td></tr>
<tr><td>Pmd Tier 2 MultiCore (0x12)</td><td>3.19 ms</td><td>25.04 GB/s</td></tr>
<tr><td><strong>Pmd Tier 2 MultiCore + ZoneMap</strong></td><td><strong>1.55 ms</strong></td><td><strong>51.53 GB/s</strong></td></tr>
</table>
<p class="muted">ZoneMap block min/max metadata lets the engine skip cold 1,024-element tiles in O(1) without DRAM reads. Reference claim: 4.72× faster than hand-written single-core C on this workload.</p>
</section>

<section>
<h2>C vs Go vs Rust vs Pmd</h2>
<table>
<tr><th>Dimension</th><th>C</th><th>Go</th><th>Rust</th><th>Pmd (.pd)</th></tr>
<tr><td>Primary author</td><td>Human programmer</td><td>Engineering teams</td><td>Systems engineers</td><td>AI agents (human-auditable)</td></tr>
<tr><td>Artifact</td><td>Text (.c)</td><td>Text (.go)</td><td>Text (.rs)</td><td>Flat binary .pd (16-byte instructions)</td></tr>
<tr><td>Parse overhead</td><td>High</td><td>Medium</td><td>Very high</td><td>0 ms (zero-copy binary mmap)</td></tr>
<tr><td>Memory safety</td><td>None (manual pointers)</td><td>Garbage collector</td><td>Borrow checker</td><td>Versioned TokenOp (O(1) per node)</td></tr>
<tr><td>Bounds checks</td><td>Unchecked</td><td>Runtime branch</td><td>Runtime branch (unless elided)</td><td>Load-time shape + ProofEntry</td></tr>
<tr><td>Verify + compile</td><td>Seconds</td><td>Sub-second to seconds</td><td>Seconds to minutes</td><td>~5.8 ns/node verify + ~6.4 µs ELF64 AOT (reference measurement)</td></tr>
<tr><td>Sandbox</td><td>Full OS process</td><td>Full OS process</td><td>Full OS process</td><td>64-bit CapabilityMask in the header</td></tr>
</table>
</section>

<section>
<h2>Built-in MCP server (<code>pmd mcp</code>)</h2>
<p>A zero-dependency stdio JSON-RPC 2.0 server that gives autonomous AI agents 11 native tools — assemble and verify, differential testing, autotuning, AOT compilation, tracing, module linking, diagnostics with repair hints, decompile/inspect, CAS intrinsics and a confirmation-gated issue reporter — plus 14 embedded resources (<code>pmd://spec/*</code>, <code>pmd://stdlib/*</code>). See <a href="/mcp/">the MCP page</a> and <a href="/.well-known/mcp.json">.well-known/mcp.json</a>.</p>
</section>

<section>
<h2>From columnar engine to general-purpose language</h2>
<p>Pmd 1.0.1 ships the complete feature set: the 112-opcode frozen ISA, structured control flow and functions, region ownership, verified module linking, capability-gated OS I/O, channels and worker tasks, C-ABI FFI and shared libraries, 11 stdlib modules, four zero-LLVM native backends and the MCP server. What is still missing to credibly replace Rust/Go — a package manager, WASI, wider function arity, a thicker stdlib, LSP/debugger tooling and independently re-run benchmarks — is tracked openly on the <a href="/roadmap/">roadmap</a>.</p>
<div class="cta"><a class="btn" href="/roadmap/">See the roadmap</a><a class="btn ghost" href="/about/">About Pmd</a></div>
</section>

<section class="faq">
<h2>Frequently asked questions</h2>
<details><summary>What is Pmd (.pd) and why a 16-byte binary format instead of human text?</summary><p>AI thinks in numbers and CPUs run binary, yet C, Go and Rust force AI to type thousands of human words and wait for a compiler to translate them back. Pmd deletes the middleman: AI emits fixed 16-byte (128-bit) instructions carrying the algorithm, CPU schedule and safety ticket up front — no text parsing (0 ms) and standalone ELF64 compilation in microseconds.</p></details>
<details><summary>How does Pmd verify Rust-grade memory safety in ~5.8 ns per instruction?</summary><p>Each arena carries a version ticket. Shared reads use <code>ReadLease</code>; an in-place mutation needs <code>AffineConsume</code>, which bumps the version. A later instruction holding a stale ticket is rejected in O(1) during a single forward pass — no multi-second borrow-checker solver. (Reference measurement.)</p></details>
<details><summary>If humans don't write .pd by hand, how do teams debug Pmd systems?</summary><p>Humans set the rules up front — data schemas (<code>ArenaDescriptor</code>), permission switches (<code>CapabilityMask</code>) and acceptance checks (<code>AssertContract</code>) — while AI regenerates the verified binary. <code>pmd decompile</code> turns any <code>.pd</code> file back into readable <code>.pds</code> text, and <code>pmd trace</code> prints exact min, max, sum and NaN counts at every step.</p></details>
<details><summary>Why is the Pmd toolchain written in Rust if Pmd is meant to replace text languages?</summary><p>Every new language needs a bootstrap host language — the first C compiler was written in assembly, the first Rust compiler in OCaml. The Pmd verifier, engine and ELF64 compiler are dependency-free Rust under <code>#![forbid(unsafe_code)]</code>. Once the standalone <code>pmd</code> binary is installed, users and agents build and run <code>.pd</code> programs without rustc, Cargo or LLVM.</p></details>
<details><summary>Can Pmd replace Rust and Go for backend and systems software?</summary><p>That is the stated goal, and the 1.0.1 base already covers control flow, ownership, OS I/O, concurrency, FFI and four native backends. The honest gaps — package management, WASI, arity &gt; 4, stdlib breadth, editor tooling and independently re-measured benchmarks — are listed on the <a href="/roadmap/">roadmap</a>. Pmd 1.0.1 does not claim parity yet.</p></details>
<details><summary>Is the .pd format stable across Pmd versions?</summary><p>Yes. The v1.0 format — magic, header, frame layouts, all 112 opcodes, capability bits and trap codes — is permanently frozen for every v1.x release. Minor releases may only add previously unassigned opcodes, proof kinds or capability bits, and must bump the minor version byte. Any incompatible change requires major version 2.</p></details>
</section>
"""

SPEC = """
<h1>Pmd binary specification v1.0 (frozen)</h1>
<p><span class="badge green">FROZEN</span> <span class="badge">112 opcodes · 0x01–0xd2</span> <span class="badge">13 ProofRuleKinds (+ v1.1 FuncProofBase)</span></p>
<p>This is the normative summary of the frozen <code>.pd</code> v1.0 binary format (<code>PD_MAGIC = b"PMD\\x00\\x01\\x00\\x00\\x00"</code>, major 1, minor 0), shipped with Pmd 1.0.1. The full text lives in the repository as <code>docs/pmd_spec_v1.md</code> (and the pre-freeze history in <code>docs/pmd_spec_v0.md</code>). Core equation: <strong>artifact (.pd) = algorithm + schedule + proof</strong>; compiler = linear verifier O(N) + tiered AOT engine O(N).</p>
<div class="toc"><strong>On this page</strong><ul><li><a href="#layout">Container layout</a></li><li><a href="#header">PmdHeader (64 bytes)</a></li><li><a href="#frame">128-bit NodeFrame layout</a></li><li><a href="#proofs">ProofEntry kinds</a></li><li><a href="#sections">Sections 5a / 5b / 5c</a></li><li><a href="#verify">Verification &amp; linking</a></li><li><a href="#compat">Compatibility contract</a></li></ul></div>
<h2 id="layout">Container layout</h2>
<p>A <code>.pd</code> image is 4 mandatory sections followed by 3 optional trailing sections:</p>
<pre><code>+--------------------------------------------------------------+
| 1. PmdHeader (64 bytes, 64-byte aligned)                    |
+--------------------------------------------------------------+
| 2. ArenaDescriptor table (arena_count x 16 bytes)            |
+--------------------------------------------------------------+
| 3. ProofEntry sidecar table (proof_count x 16 bytes)         |
+--------------------------------------------------------------+
| 4. NodeFrame table (node_count x 16 bytes)                   |
+--------------------------------------------------------------+
| 5a. const_data (max 8 MiB)                                   |
+--------------------------------------------------------------+
| 5b. link_meta, PDMK v1 (max 2 MiB)                           |
+--------------------------------------------------------------+
| 5c. ffi_meta, PDFF v1/v2 (max 2 MiB)                         |
+--------------------------------------------------------------+</code></pre>
<p><code>len(.pd) = 64 + 16 · (arena_count + proof_count + node_count) + const_data_bytes + link_meta_bytes + ffi_meta_bytes</code></p>
<h2 id="header">PmdHeader (64 bytes, little-endian)</h2>
<table>
<tr><th>Bytes</th><th>Field</th><th>Description</th></tr>
<tr><td>0–8</td><td><code>magic</code></td><td><code>b"PMD\\x00\\x01\\x00\\x00\\x00"</code> — prefix <code>"PMD\\x00"</code>, major 1, minor 0. Anything else fails closed with <code>BadMagic</code>.</td></tr>
<tr><td>8–16</td><td><code>graph_hash</code></td><td>64-bit FNV-1a hash (offset <code>0xcbf29ce484222325</code>, prime <code>0x0100000001b3</code>) over sections 2–4, with domain-separated folding (<code>0xD5/0xD6/0xD7</code>) for non-empty trailing sections. Mismatch fails closed with <code>HashMismatch</code>.</td></tr>
<tr><td>16–24</td><td><code>capability_mask</code></td><td>Hardware &amp; OS capability bitmask (see below).</td></tr>
<tr><td>24–28</td><td><code>arena_count</code></td><td>Number of ArenaDescriptor entries (≤ 1,000,000).</td></tr>
<tr><td>28–32</td><td><code>proof_count</code></td><td>Number of ProofEntry records (≤ 1,000,000).</td></tr>
<tr><td>32–36</td><td><code>node_count</code></td><td>Number of 128-bit NodeFrame instructions (≤ 1,000,000).</td></tr>
<tr><td>36–40</td><td><code>output_node</code></td><td>0-based index of the primary output node (or entry Func).</td></tr>
<tr><td>40–44</td><td><code>const_data_bytes</code></td><td>Section 5a length (≤ 8 MiB).</td></tr>
<tr><td>44–48</td><td><code>link_meta_bytes</code></td><td>Section 5b length, PDMK v1 (≤ 2 MiB).</td></tr>
<tr><td>48–52</td><td><code>ffi_meta_bytes</code></td><td>Section 5c length, PDFF v1/v2 (≤ 2 MiB).</td></tr>
<tr><td>52–64</td><td><code>reserved</code></td><td>Must be all zeros; any non-zero byte fails closed with <code>InvalidReservedHeader</code>.</td></tr>
</table>
<h3>Capability mask</h3>
<table>
<tr><th>Bit</th><th>Flag</th><th>Meaning</th></tr>
<tr><td>0x00</td><td><code>NONE</code></td><td>Pure compute only; enables static cost bounds.</td></tr>
<tr><td>0x01</td><td><code>NET_RING</code></td><td>Hardware NIC ring enqueue.</td></tr>
<tr><td>0x02</td><td><code>STORAGE_DMA</code></td><td>Direct storage DMA reservation.</td></tr>
<tr><td>0x04</td><td><code>GPU_DISPATCH</code></td><td>Heterogeneous GPU/NPU dispatch reservation.</td></tr>
<tr><td>0x08</td><td><code>DIVERGE</code></td><td>Unbounded loops, blocking channels/tasks, call cycles.</td></tr>
<tr><td>0x10</td><td><code>FS_READ</code></td><td>Read-only filesystem syscalls.</td></tr>
<tr><td>0x20</td><td><code>FS_WRITE</code></td><td>Mutating filesystem syscalls.</td></tr>
<tr><td>0x40</td><td><code>NET</code></td><td>TCP/UDP sockets, epoll, eventfd.</td></tr>
<tr><td>0x80</td><td><code>CLOCK</code></td><td>OS clock.</td></tr>
<tr><td>0x100</td><td><code>STDIO</code></td><td>Standard streams, CLI args, clean exit.</td></tr>
<tr><td>0x200</td><td><code>TASK</code></td><td>Bounded MPMC channels and 1:1 worker tasks.</td></tr>
<tr><td>0x400</td><td><code>FFI</code></td><td>Dynamic C-ABI foreign function calls.</td></tr>
</table>
<h2 id="frame">128-bit NodeFrame layout (16 bytes)</h2>
<pre><code>Byte:  0          1            2            3            4..7 (32-bit)
     +----------+------------+------------+------------+------------------------+
     | opcode   | type_lane  | schedule   | proof_idx  | token_op (32 bits)     |
     | (u8)     | (u8)       | _hint (u8) | (u8)       | [mode:2b|id:14b|ver:16]|
     +----------+------------+------------+------------+------------------------+
     | in_a (u32)                         | in_b (u32)                          |
     +------------------------------------+-------------------------------------+</code></pre>
<ul>
<li><strong>type_lane</strong>: high 4 bits = ElemType (<code>0x1</code> F64, <code>0x2</code> I64, <code>0x3</code> BoolMask, <code>0x5</code> U8); low 4 bits = SIMD width (<code>0x1</code> scalar, <code>0x4</code> lane4, <code>0x8</code> lane8).</li>
<li><strong>schedule_hint</strong>: high 4 bits = fusion group (0 unfused, 1–15); low 4 bits = exec policy (0 AutoL1Tile, 1 SimdStream, 2 MultiCore, 3 GpuDma).</li>
<li><strong>token_op</strong>: high 2 bits = TokenMode (<code>00</code> PureValue, <code>01</code> ReadLease, <code>10</code> AffineConsume); middle 14 bits = arena_id; low 16 bits = version.</li>
</ul>
<p>Every node operand must reference an earlier visible node (<code>&lt; i</code>), which guarantees single-pass O(N) verification with zero backtracking. See the full 112-opcode catalog on the <a href="/isa/">ISA page</a>.</p>
<h2 id="proofs">ProofEntry kinds (16 bytes each)</h2>
<p>Each <code>ProofEntry</code> is <code>(rule_kind: u16, target: u16, bound_lo: u32, bound_hi: u32, witness: u32)</code>. <code>proof_idx = 0</code> means <code>TRIVIAL_BY_SHAPE</code>.</p>
<table>
<tr><th>Kind</th><th>Name</th><th>Certifies</th></tr>
<tr><td>1</td><td>SliceBounds</td><td><code>[lo..hi]</code> lies within an arena.</td></tr>
<tr><td>2</td><td>GatherIndexInBounds</td><td>Gather indices &lt; target length.</td></tr>
<tr><td>3</td><td>BlockSig</td><td>Block arena version transition / typed result.</td></tr>
<tr><td>4</td><td>LoopBound</td><td>Max back-edge iterations (1–1,000,000); required on every Loop without DIVERGE.</td></tr>
<tr><td>5</td><td>FuncSig</td><td>Function signature (arity 0–4).</td></tr>
<tr><td>6</td><td>RegionDecl</td><td>Bounded growable region slot 0–63 (≤ 256 MiB).</td></tr>
<tr><td>7</td><td>RegionIndexInBounds</td><td>Elides runtime bounds checks on RegionLoad/Store.</td></tr>
<tr><td>8</td><td>FuncRegionEffect</td><td>Frame-rule region footprint and typestate transition.</td></tr>
<tr><td>9</td><td>ConstDataSeg</td><td>Read-only const_data segment (auto-emitted by <code>data seg</code>).</td></tr>
<tr><td>10</td><td>ConstDataInBounds</td><td>Certifies ConstDataLoad index.</td></tr>
<tr><td>11</td><td>BrTableSpec</td><td>Dense switch target table (auto-emitted).</td></tr>
<tr><td>12</td><td>CallTable</td><td>Typed indirect call table (auto-emitted).</td></tr>
<tr><td>13</td><td>ChanDecl</td><td>Bounded channel declaration (auto-emitted).</td></tr>
<tr><td>14</td><td>FuncProofBase (v1.1)</td><td>Per-function proof window; enables &gt; 1,000 proofs across linked modules.</td></tr>
</table>
<h2 id="sections">Sections 5a / 5b / 5c</h2>
<ul>
<li><strong>5a const_data (≤ 8 MiB)</strong>: immutable payloads referenced by ConstDataSeg, BrTableSpec and CallTable proofs. Ranges must be strictly ascending and non-overlapping.</li>
<li><strong>5b link_meta, PDMK v1 (≤ 2 MiB)</strong>: header <code>b"PDMK"</code>, version 1, ≤ 4096 entries of <code>(direction, kind, local_id, name_len, name_ascii)</code>. Stripped after verified linking.</li>
<li><strong>5c ffi_meta, PDFF v1/v2 (≤ 2 MiB)</strong>: 12-byte header <code>(b"PDFF", version, lib_count, import_count)</code>, SONAME table and FfiImport entries (arity 0–6). v2 adds per-import <code>import_flags</code> (worker_safe). Any invalid discriminant or trailing byte fails closed.</li>
<li><strong>Section 5d (v1.1, PDFX v1)</strong>: C-ABI shared-library export metadata, gated by <code>PD_MAGIC_V1_1</code> (minor = 1). See <a href="/isa/">ISA §6.4</a> and <a href="/cli/">pmd build --shared</a>.</li>
</ul>
<h2 id="verify">Verification &amp; linking</h2>
<p>The verifier runs in a single forward pass: topological SSA and scope sealing, multi-arena AffineToken ownership via an ArenaVersionTrie (O(N + A)), region typestate with frame-rule composition, and capability gating. Verified linking (<code>pmd link</code>) enforces zero silent capability escalation (<code>(mod.cap &amp; !final_cap) == 0</code>), exact FuncSig/FuncRegionContract agreement, SONAME/import deduplication, deterministic topological ordering, and re-verifies the linked executable. Every assembler, format, verifier and linker error maps to a structured <code>PMD-E001..PMD-E093</code> JSON diagnostic with a repair hint and an example fix.</p>
<h3>Fail-closed trap exit codes</h3>
<p>User <code>SysExit</code> codes are 0–63. ISA traps are disjoint: <strong>70</strong> AssertContract/LoopBound · <strong>71</strong> out-of-bounds Gather/Region/ConstData/FfiBuf · <strong>72</strong> checked Div/Rem · <strong>73</strong> float-to-int Cast · <strong>74</strong> region allocation limit · <strong>75</strong> call-depth/stack overflow · <strong>76</strong> CallIndirect out of bounds.</p>
<h2 id="compat">Compatibility contract</h2>
<p>Across all v1.x releases, the magic, header, frame layouts, sections 5a–5c, graph_hash algorithm, all 112 opcodes, all 13 ProofRuleKinds, capability bits and trap codes are <strong>permanently frozen</strong>. Minor v1.y releases may only assign previously unassigned opcodes, proof kinds (≥ 14), capability bits (≥ 0x800) or reserved header bytes — and must bump the minor version byte. Any incompatible change requires major version 2.</p>
"""
