"""English page bodies, part 2: isa, cli, mcp, stdlib, install, benchmark,
roadmap, changelog, whitepaper, about. <!--OPCODES--> is replaced by the
generator with the 105-opcode table from assets/opcodes.json."""

ISA = """
<h1>ISA reference card — 105 frozen opcodes</h1>
<p><span class="badge green">FROZEN v1.0</span> <span class="badge">0x01–0x92</span> <span class="badge">14 ProofRuleKinds</span></p>
<p>Every Pmd program is a flat, single-pass forward SSA graph of fixed 16-byte <code>NodeFrame</code> instructions. Every operand must point to a strictly earlier node (or a function-relative node inside <code>Func</code>..<code>End</code>). Use the table below as the authoritative quick reference; the normative text is the <a href="/spec/">v1.0 spec</a>.</p>
<div class="toc"><strong>Opcode groups</strong><ul>
<li><a href="#g-data">Data, constants &amp; locals — 0x01–0x09 (9)</a></li>
<li><a href="#g-arith">Arithmetic, math, reductions &amp; bitwise — 0x10–0x2F, 0x38–0x39 (34)</a></li>
<li><a href="#g-io">Hardware I/O &amp; contract — 0x30, 0x40 (2)</a></li>
<li><a href="#g-control">Control flow, functions &amp; dispatch — 0x50–0x5C (13)</a></li>
<li><a href="#g-region">Regions, typestate &amp; columnar bridge — 0x60–0x6B (12)</a></li>
<li><a href="#g-syscall">OS arguments, filesystem, clock &amp; exit — 0x70–0x78 (9)</a></li>
<li><a href="#g-net">Sockets &amp; epoll — 0x79–0x84 (12)</a></li>
<li><a href="#g-chan">Channels, eventfd &amp; worker tasks — 0x85–0x90 (12)</a></li>
<li><a href="#g-ffi">C-ABI FFI — 0x91–0x92 (2)</a></li>
</ul></div>
<p><label>Filter opcodes: <input id="isa-filter" type="search" placeholder="e.g. RegionLoad, 0x63, epoll…" style="background:#111827;border:1px solid #1e293b;color:#f8fafc;border-radius:8px;padding:7px 10px;width:280px"></label></p>
<!--OPCODES-->
<h2>Node syntax</h2>
<pre><code>node $&lt;name&gt; = &lt;Opcode&gt; &lt;lane&gt; [fg=0] [pol=l1|simd|multicore|gpu] [proof=0] [tok=pure|read(a,v)|consume(a,v)] &lt;operands&gt;
output $&lt;label&gt;</code></pre>
<ul>
<li><strong>Type lanes</strong>: <code>f64x1</code>, <code>f64x4</code>, <code>f64x8</code>, <code>i64x1</code>, <code>u8x1</code>, <code>maskx1</code>, <code>maskx4</code>, <code>maskx8</code>.</li>
<li><strong>Schedule hints</strong>: <code>fg=0..63</code> (fusion group), <code>pol=l1</code> (AutoL1Tile), <code>pol=simd</code> (SimdStream), <code>pol=multicore</code> (MultiCore), <code>pol=gpu</code> (GpuDispatch).</li>
<li><strong>Linear tokens</strong>: <code>tok=pure</code>, <code>tok=read(arena, ver)</code>, <code>tok=consume(arena, ver)</code> — version starts at 1; a mutation consumes it and advances to ver + 1.</li>
<li><strong>Header directives</strong>: <code>cap</code>, <code>arena</code>, <code>export</code>/<code>import</code>, <code>data seg</code>, <code>br_table</code>, <code>call_table</code>, <code>chan</code>, <code>ffi</code>, <code>const</code>, <code>record</code>. <code>output $label</code> must be last.</li>
</ul>
<h2>Worked examples</h2>
<p>Three minimal programs covering the main tiers. Paste them into <code>.pds</code> files and run <code>pmd check</code> / <code>pmd run</code>.</p>
<pre><code># Tier A — columnar SIMD: sum x &gt; 5.0
cap 0x0
arena 0 len=8 lane=f64x8
node $x = ArenaInput f64x8 fg=1 pol=simd tok=read(0,1) a=0 b=0
node $c = ConstF64 f64x1 fg=1 pol=simd const=5.0
node $m = CmpGt maskx8 fg=1 pol=simd a=$x b=$c
node $s = SelectZero f64x8 fg=1 pol=simd a=$m b=$x
node $r = ReduceSum f64x1 fg=1 pol=simd a=$s b=0
node $o = AssertContract f64x1 fg=1 pol=simd a=$r b=0
output $o</code></pre>
<pre><code># Tier B — structured core: sum bytes in u8:input
cap 0x0
proof 1 rule=loop_bound target=0 lo=0 hi=1024 witness=0
proof 2 rule=region_decl target=0 lo=0 hi=1024 witness=u8:input
node $z = ConstI64 i64x1 const_i64=0
node $one = ConstI64 i64x1 const_i64=1
node $n = RegionLen i64x1 a=0 b=0
node $s0 = LocalSet i64x1 a=0 b=$z
node $s1 = LocalSet i64x1 a=1 b=$z
node $blk = Block i64x1 a=0 b=0
node $lp = Loop i64x1 proof=1 a=0 b=0
node $i = LocalGet i64x1 a=0 b=0
node $lt = CmpLt maskx1 a=$i b=$n
node $done = MaskNot maskx1 a=$lt b=0
node $exit = BrIf i64x1 a=$done b=1
node $b = RegionLoad u8x1 a=0 b=$i
node $bi = Cast i64x1 a=$b b=0
node $acc = LocalGet i64x1 a=1 b=0
node $acc2 = Add i64x1 a=$acc b=$bi
node $sa = LocalSet i64x1 a=1 b=$acc2
node $i2 = Add i64x1 a=$i b=$one
node $si = LocalSet i64x1 a=0 b=$i2
node $cont = Br i64x1 a=0 b=0
node $e1 = End i64x1 a=0 b=0
node $e2 = End i64x1 a=0 b=0
node $res = LocalGet i64x1 a=1 b=0
output $res</code></pre>
<pre><code># Tier D — CLI args &amp; exit (cap STDIO)
cap STDIO
proof 1 rule=region_decl target=0 lo=0 hi=64 witness=u8:plain
node $n64 = ConstI64 i64x1 const_i64=64
node $z = ConstI64 i64x1 const_i64=0
node $fd1 = ConstI64 i64x1 const_i64=1
node $rn = RegionNew u8x1 a=0 b=$n64
node $len = SysArgv i64x1 a=$z b=0 c=$z d=$n64
node $w = SysWrite i64x1 a=$fd1 b=0 c=$z d=$len
node $ex = SysExit i64x1 a=$z b=0
output $z</code></pre>
<script>
(function(){var f=document.getElementById("isa-filter");if(!f)return;
f.addEventListener("input",function(){var q=f.value.trim().toLowerCase();
document.querySelectorAll("table.opcodes tbody tr").forEach(function(r){
r.style.display=(!q||r.textContent.toLowerCase().indexOf(q)>=0)?"":"none";});});})();
</script>
"""

CLI = """
<h1>CLI reference — <code>pmd</code></h1>
<p>The standalone <code>pmd</code> toolchain needs no Cargo or rustc once installed. Every command verifies before it executes; failures are reported as structured <code>PMD-E001..PMD-E093</code> diagnostics (add <code>--json</code> where supported).</p>
<div class="toc"><strong>Commands</strong><ul>
<li><a href="#new">pmd new</a> · <a href="#check">pmd check</a> · <a href="#link">pmd link</a> · <a href="#build">pmd build</a> · <a href="#run">pmd run</a> · <a href="#autotune">pmd autotune</a> · <a href="#trace">pmd trace</a> · <a href="#inspect">pmd inspect</a> · <a href="#decompile">pmd decompile</a> · <a href="#report">pmd report-issue</a> · <a href="#version">pmd version</a></li>
</ul></div>
<pre><code>pmd &lt;COMMAND&gt; [ARGS]

new &lt;dir&gt;             Create a new pure Pmd project (pmd.toml, src/main.pds, data/arena_0.bin)
check [--module] [--json] [file]
                      Run the single-pass O(N) static verifier (defaults to src/main.pds)
link [--json] &lt;mods...&gt; -o &lt;out.pd&gt; [--entry &lt;name&gt;] [--cap &lt;hex&gt;]
                      Verify and link modular .pd/.pds files into one verified .pd executable
build [--target x86_64|aarch64|aarch64-macos|x86_64-windows] [file]
                      Pack .pds -&gt; build/*.pd and compile a standalone native binary
run [--tier0 | --diff-ro] [file] [-- &lt;args...&gt;]
                      Verify and execute (.pd/.pds); dual Tier 0 == AOT for pure compute
autotune [file]       Autotune the hardware ScheduleHint (AutoL1Tile, SimdStream, MultiCore)
trace [file]          Execute in white-box trace mode (per-node min/max/sum/NaN/samples)
inspect &lt;file&gt;      Disassemble a .pd or .pds file into a 128-bit NodeFrame table
decompile &lt;file.pd&gt; Decompile a binary .pd graph into lossless .pds symbolic text
report-issue [OPTS]   Draft, deduplicate, sanitize, confirmation-gate GitHub issue reports
version               Print the Pmd toolchain version</code></pre>

<h2 id="new">pmd new</h2>
<pre><code>$ pmd new my-ai-pipeline &amp;&amp; cd my-ai-pipeline
[PMD NEW] Created pure Pmd (.pd) project `my-ai-pipeline`
  ├── pmd.toml          (Pmd project manifest)
  ├── src/main.pds      (7-node 128-bit symbolic SSA-DAG program)
  └── data/arena_0.bin  (32768 bytes = 4,096 x f64 columnar arena)</code></pre>
<p><code>pmd.toml</code> declares name, version, entry (<code>src/main.pds</code>), binary and native outputs and the arena file. There is no <code>[dependencies]</code> section yet — modules are linked by explicit file paths (see <a href="#link">pmd link</a> and the <a href="/roadmap/">roadmap</a>).</p>

<h2 id="check">pmd check</h2>
<pre><code>$ pmd check
[PMD CHECK OK] src/main.pds | Nodes=7 | FusionGroups=1 | OutputShape=Scalar | ZeroBoundsChecks=true | Cost(steps=20482, depth=1, stack_units=0, stack_bytes=0, region_bytes=32768)</code></pre>
<p>Runs the single-pass O(N) verifier: topology, AffineToken ownership, region typestate, bounds proofs and capability gating. Use <code>--module</code> for linkable library modules and <code>--json</code> for structured <code>PMD-E*</code> diagnostics. <code>pmd check --shared</code> validates a C-ABI shared-library module.</p>

<h2 id="link">pmd link</h2>
<pre><code>$ pmd link stdlib/vec.pds lib.pds -o build/lib.pd --entry app::main
$ pmd link --shared stdlib/vec.pds lib.pds -o build/lib.pd   # Section 5d PDFX shared library</code></pre>
<p>Verifies every input module, enforces zero capability escalation, checks exact FuncSig / region / channel agreement, relocates slots and proofs, strips Section 5b and re-verifies the linked executable. Order modules library-first, entry-last. Auto-windows proof tables beyond 1,000 proofs.</p>

<h2 id="build">pmd build</h2>
<pre><code>$ pmd build
[PMD BUILD OK] src/main.pds -&gt; build/main.pd (192 B) + build/main (884 B ELF64 x86_64, SIMD=true, AVX2=true)
$ pmd build --target aarch64-macos
$ pmd build --shared --header build/lib.h -o build/libdemo.so build/lib.pd</code></pre>
<p>Targets: <code>x86_64</code> (Linux ELF64), <code>aarch64</code> (Linux ELF64), <code>aarch64-macos</code> (Mach-O 64), <code>x86_64-windows</code> (PE32+). Zero LLVM, zero external linker. <code>--shared</code> emits a position-independent C-ABI shared library (<code>.so</code> / <code>.dylib</code> / <code>.dll</code>) with trap-isolated <code>pmd_abi_result_t</code> landing pads; <code>--header</code> generates the matching C header.</p>

<h2 id="run">pmd run</h2>
<pre><code>$ pmd run
[PMD RUN OK] Output=77999800.000000 (Tier0 Oracle=77999800.000000, Native ELF64=77999800.000000 in 342.1 us)
$ pmd run --tier0 app.pd -- --input data.bin
$ pmd run --diff-ro app.pd</code></pre>
<p>Pure-compute programs run dual Tier 0 == AOT and compare results; OS-I/O programs run as a single native AOT binary. Arguments after <code>--</code> are passed to the guest program as <code>SysArgv</code>.</p>

<h2 id="autotune">pmd autotune</h2>
<pre><code>$ pmd autotune
[PMD AUTOTUNE] best=MultiCore (0x12) reward=51.53 GB/s — tuned schedule written back to src/main.pds</code></pre>
<p>Sweeps AutoL1Tile (0x10), SimdStream (0x11) and MultiCore (0x12) and keeps the fastest hardware schedule — the same one-byte mutation demonstrated on the <a href="/">homepage</a>.</p>

<h2 id="trace">pmd trace</h2>
<pre><code>$ pmd trace
NODE  OPCODE        KIND       LEN     MIN        MAX        SUM/TRUES    NAN  SAMPLE[0..4]
#0    ArenaInput    ColumnF64  4096    0.5000     249.5000   504608.0000  0    [0.500, 1.500, 2.500, 3.500]
#3    Mul           ColumnF64  4096    0.2500     62250.2500 83627904.0  0    [0.250, 2.250, 6.250, 12.250]
#5    ReduceSum     Scalar     1       77999800.0 77999800.0 77999800.0 0    [77999800.000]</code></pre>

<h2 id="inspect">pmd inspect · pmd decompile</h2>
<pre><code>$ pmd inspect build/main.pd     # 128-bit NodeFrame table
$ pmd decompile build/main.pd   # lossless .pds symbolic text</code></pre>
<p>Inspect anything, trust nothing blindly: any <code>.pd</code> binary can be disassembled and decompiled back to readable text at any time.</p>

<h2 id="report">pmd report-issue</h2>
<p>Drafts a GitHub issue with secret redaction, deduplication (fingerprint <code>pmd-fp:&lt;16-hex&gt;</code>) and a confirmation token. Preview by default; submission requires <code>--submit --confirm-token &lt;tok&gt; --yes</code>. Toolchain bugs route to the Pmd repository; application bugs route to the current project.</p>

<h2 id="version">pmd version</h2>
<pre><code>$ pmd --version
pmd 0.1.0 (128-bit schedule- and proof-carrying binary toolchain)</code></pre>
<p>Companion binaries: <code>pmd-mcp</code> (MCP server — see <a href="/mcp/">MCP</a>) and <code>pmd-bench</code> (benchmarks and fuzzing, including <code>--fuzz</code>).</p>
"""

MCP = """
<h1>MCP server — <code>pmd-mcp</code></h1>
<p><span class="badge">stdio JSON-RPC 2.0</span> <span class="badge">11 tools</span> <span class="badge">14 resources</span></p>
<p><code>pmd-mcp</code> is a zero-dependency stdio MCP server that plugs straight into AI agent clients (Claude Code, Cursor, MCP-compatible harnesses). Agents assemble, verify, test, autotune and compile <code>.pd</code> programs without leaving the conversation — and every operation goes through the same O(N) verifier as the CLI. The server manifest is published at <a href="/.well-known/mcp.json">/.well-known/mcp.json</a>.</p>
<h2>Configuration</h2>
<pre><code>{
  "mcpServers": {
    "pmd": {
      "command": "pmd-mcp",
      "args": [],
      "transport": "stdio"
    }
  }
}</code></pre>
<div class="notice"><b>Note:</b> <code>pmd-mcp</code> has no <code>--help</code> flag — it is a stdio server and blocks waiting on stdin. Configure it in an MCP client; do not run it bare in a terminal.</div>
<h2>The 11 tools</h2>
<table>
<tr><th>Tool</th><th>What it does</th></tr>
<tr><td><code>pmd_isa_reference</code></td><td>Read the embedded 105-opcode ISA card, filter by topic or opcode name, or inspect any of the 11 stdlib modules with ready-to-paste caller templates.</td></tr>
<tr><td><code>pmd_assemble_and_verify</code></td><td>Assemble <code>.pds</code> text into a <code>.pd</code> binary and run the O(N) verifier (&lt; 0.1 ms). Modes: executable / module; text / JSON output.</td></tr>
<tr><td><code>pmd_diagnose_and_repair_hint</code></td><td>Return a deterministic JSON diagnostic with a stable <code>PMD-E*</code> code, expected/actual context, a repair hint and a concrete <code>.pds</code> example fix.</td></tr>
<tr><td><code>pmd_link_modules</code></td><td>Verify and deterministically link 1–32 <code>.pds</code> modules (stdlib prependable), with zero-escalation capability enforcement; supports shared-library (<code>PDFX</code>) linking and <code>.pd</code> file output.</td></tr>
<tr><td><code>pmd_decompile_and_inspect</code></td><td>Decode, verify and losslessly decompile (<code>.pds</code>) or disassemble (NodeFrame table) a <code>.pd</code> binary from hex, path or <code>.pds</code> source.</td></tr>
<tr><td><code>pmd_test_differential</code></td><td>Prove Tier 0 == native AOT (structured programs) or Tier 0/1/2 equivalence on synthetic arenas (columnar pipelines). Accepts <code>.pds</code>, <code>.pd</code> path or hex.</td></tr>
<tr><td><code>pmd_autotune_schedule</code></td><td>Sweep AutoL1Tile / SimdStream / MultiCore on synthetic arenas and return the tuned <code>.pds</code>.</td></tr>
<tr><td><code>pmd_compile_standalone</code></td><td>Compile to a standalone native executable (Linux ELF64, macOS Mach-O 64, Windows PE32+ .exe) or a C-ABI shared library, optionally with a C header.</td></tr>
<tr><td><code>pmd_trace</code></td><td>White-box trace: per-node min, max, sum/trues, NaN/Inf count and samples.</td></tr>
<tr><td><code>pmd_cas_intrinsics</code></td><td>List verified 64-bit content-addressed intrinsics (I64 sort, hash join, group-by, U8 SIMD scan).</td></tr>
<tr><td><code>pmd_report_issue</code></td><td>Confirmation-gated issue reporter (preview by default; submit needs a matching token and explicit confirmation).</td></tr>
</table>
<h2>Embedded resources (14)</h2>
<ul>
<li><code>pmd://spec/isa-card</code> — complete 105-opcode ISA card.</li>
<li><code>pmd://spec/diagnostics</code> — <code>PMD-E001..PMD-E093</code> diagnostics guide and repair loop.</li>
<li><code>pmd://stdlib/catalog</code> — summary of all 11 stdlib modules.</li>
<li><code>pmd://stdlib/{vec,string,hashmap,io,http,sqlite,slab,json_tape,http_client,ws_frame,tls}</code> — verbatim <code>.pds</code> source of each module.</li>
</ul>
<h2>Typical agent workflow</h2>
<pre><code>1. pmd_isa_reference(topic="isa_card")            # learn the format
2. pmd_assemble_and_verify(pds_source="...")       # verify the draft
3. pmd_diagnose_and_repair_hint(...)              # fix PMD-E* errors in one turn
4. pmd_test_differential(...)                     # prove Tier 0 == AOT
5. pmd_compile_standalone(...)                    # ship a native binary</code></pre>
<p>Large stdlib links can exceed inline tool-output buffers: prefer the zero-token-copy <code>.pd</code> handoff — <code>pmd_link_modules(output_pd_path=…)</code>, then pass the <code>.pd</code> path to test / compile / trace.</p>
"""

STDLIB = """
<h1>Standard library — 11 modules, zero new opcodes</h1>
<p>Every stdlib module is written in pure <code>.pds</code> and embedded in <code>pmd-mcp</code>, so agents can use them cold-start with no checkout. Pass short names in <code>pmd_link_modules</code>' <code>stdlib</code> array (<code>["vec"]</code>, <code>["slab", "json_tape"]</code>), or inspect verbatim source via <code>pmd://stdlib/&lt;name&gt;</code>.</p>
<table>
<tr><th>Module</th><th>Capability</th><th>What it provides</th></tr>
<tr><td><code>vec</code></td><td>CAP_NONE</td><td>Growable typed vector over regions: push, pop, get/set, length, iteration helpers.</td></tr>
<tr><td><code>string</code></td><td>CAP_NONE</td><td>UTF-8 string handling on byte regions: length, compare, search, slice, append.</td></tr>
<tr><td><code>hashmap</code></td><td>CAP_NONE</td><td>Open-addressing hash map with deterministic iteration and bounded probes.</td></tr>
<tr><td><code>io</code></td><td>STDIO</td><td>Line and buffer I/O helpers over stdin/stdout with explicit error codes.</td></tr>
<tr><td><code>http</code></td><td>NET</td><td>HTTP/1.1 server primitives: request parsing, routing, response writing.</td></tr>
<tr><td><code>sqlite</code></td><td>FFI</td><td>SQLite3 via C-ABI FFI: open, prepare, bind, step, column reads, finalize, close.</td></tr>
<tr><td><code>slab</code></td><td>CAP_NONE</td><td>Generational 64-bit <code>GenHandle</code> record allocator (O(1) free-list, ABA-safe, trap 71 on stale handles).</td></tr>
<tr><td><code>json_tape</code></td><td>CAP_NONE</td><td>RFC 8259 JSON indexer: flat 64-bit structural tape, O(1) subtree skip, UTF-16 surrogate unescaping.</td></tr>
<tr><td><code>http_client</code></td><td>CAP_NONE</td><td>Injection-safe HTTP/1.1 request and WebSocket-upgrade serializer; streaming chunked response parser (RFC 9112 smuggling rejection).</td></tr>
<tr><td><code>ws_frame</code></td><td>CAP_NONE</td><td>RFC 6455 WebSocket framing: 7/16/64-bit lengths, 32-bit XOR masking.</td></tr>
<tr><td><code>tls</code></td><td>FFI | DIVERGE</td><td>OpenSSL 3 Memory-BIO TLS 1.2/1.3 wrapper (libssl + libcrypto), cross-mapped across Linux, macOS and Windows.</td></tr>
</table>
<h2>Example: link with stdlib</h2>
<pre><code>// via MCP
pmd_link_modules({ modules: [myApp], stdlib: ["vec", "string"], entry: "app::main" })

// via CLI
pmd link stdlib/vec.pds stdlib/string.pds app.pds -o build/app.pd --entry app::main</code></pre>
<p>Missing as first-class stdlib today: regex, datetime/timezone, random, crypto (SHA-256 currently only via FFI/OpenSSL), fuller filesystem/process/env APIs, logging and metrics. See the <a href="/roadmap/">roadmap</a>.</p>
"""

INSTALL = """
<h1>Install Pmd</h1>
<p><span class="badge amber">Release pipeline in progress</span></p>
<div class="notice"><b>Status — read before installing:</b> the Pmd 0.1.0 release pipeline is not published yet. The GitHub repository <code>github.com/PMD-Lang/pmd</code> and the domain <code>pmdlang.com</code> are being set up; prebuilt release tarballs do not exist yet, so the one-line installer below will fail until the first release is cut. The source build below works today.</div>
<h2>Option A — build from source (works today)</h2>
<pre><code># 1. Install Rust (stable)
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
export PATH="$HOME/.cargo/bin:$PATH"

# 2. Get the source (once the repository is public)
git clone https://github.com/PMD-Lang/pmd.git
cd pmd

# 3. Build and check
cargo build --release
./target/release/pmd --version   # pmd 0.1.0

# 4. Optional: install to ~/.cargo/bin
cargo install --path .</code></pre>
<h2>Option B — one-line installer (after the first release)</h2>
<pre><code>curl -fsSL https://raw.githubusercontent.com/PMD-Lang/pmd/main/install.sh | sh
pmd --version</code></pre>
<p>The installer will fetch a prebuilt tarball for your platform and verify its SHA-256 checksum. Planned archives: <code>pmd-linux-x86_64.tar.gz</code>, <code>pmd-linux-aarch64.tar.gz</code>, <code>pmd-macos-aarch64.tar.gz</code>, <code>pmd-windows-x86_64.zip</code> — each with a <code>.sha256</code> file. Binaries are static musl builds with zero dynamic dependencies.</p>
<h2>Requirements</h2>
<ul>
<li><strong>Linux</strong> x86_64 or AArch64 (kernel 4.x+), <strong>macOS</strong> Apple Silicon, or <strong>Windows</strong> x86_64.</li>
<li>For building from source: Rust stable (tested with 1.100.1), ~500 MB disk for the toolchain and target directory.</li>
<li>For running <code>.pd</code> programs: nothing — the <code>pmd</code> binary is self-contained; guest programs need no runtime.</li>
</ul>
<h2>First run (30 seconds)</h2>
<pre><code>pmd new hello_pmd &amp;&amp; cd hello_pmd
pmd check
pmd build
pmd run        # Output=77999800.000000</code></pre>
<p>Questions or problems? Mail <a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a> or open an issue in the repository once it is public.</p>
"""

BENCHMARK = """
<h1>Benchmarks</h1>
<div class="notice"><b>Honesty note:</b> every figure on this page is a <strong>reference measurement</strong> published with Pmd 0.1.0. <strong>None of it has been independently re-run for this release yet.</strong> Treat the numbers as reference results, not as independently verified Pmd results. Re-measurement on neutral hardware is tracked on the <a href="/roadmap/">roadmap</a>.</div>
<h2>Filter–square–sum: one byte, 4.72×</h2>
<p>Workload: 10,000,000 f64 values (80 MB) — filter &gt; 1000.0, square, sum. Changing only byte 2 (<code>schedule_hint</code>) of the multiply node:</p>
<table>
<tr><th>Implementation</th><th>Time</th><th>Throughput</th><th>vs C</th></tr>
<tr><td>Imperative AoS + Vec::collect()</td><td>70.66 ms</td><td>1.13 GB/s</td><td>0.10×</td></tr>
<tr><td>Idiomatic Rust SoA</td><td>19.12 ms</td><td>4.18 GB/s</td><td>0.38×</td></tr>
<tr><td>Hand-written C/Rust, 8 accumulators</td><td>7.32 ms</td><td>10.92 GB/s</td><td>1.00×</td></tr>
<tr><td>Pmd Tier 2 fused SIMD (0x11)</td><td>5.91 ms</td><td>13.53 GB/s</td><td>1.24×</td></tr>
<tr><td>Pmd Tier 2 MultiCore (0x12)</td><td>3.19 ms</td><td>25.04 GB/s</td><td>2.29×</td></tr>
<tr><td><strong>Pmd Tier 2 MultiCore + ZoneMap</strong></td><td><strong>1.55 ms</strong></td><td><strong>51.53 GB/s</strong></td><td><strong>4.72×</strong></td></tr>
</table>
<h2>Deep pipeline: Horner-50</h2>
<p>50-step polynomial, 104 SSA nodes, 80 MB: the linear-scan YMM register allocator compiles a 3,872-byte standalone ELF64 binary in ~20.4 µs and executes in 106.58 ms — matching hand-written 8-accumulator C/Rust (107.96 ms), with zero LLVM.</p>
<h2>HTTP key–value server</h2>
<p>Standalone ≤ 64 KiB ELF64 on x86_64 and AArch64, &lt; 1.0 ms AOT codegen. Reference head-to-head: <strong>1.73×–2.84× requests/s vs Go <code>net/http</code></strong> and <strong>1.10×–2.30× vs Rust <code>axum</code></strong> on the reference bench.</p>
<h2>Pmd-50: LLM synthesis benchmark</h2>
<p>50 tasks (tiers A–E: columnar SIMD → structured core → ownership → OS syscalls → FFI/tasks), each with reference <code>.pds</code> solutions and oracles in <code>bench/pmd50/</code>. Reference result: <strong>pass@1 = 96% (48/50)</strong>, one-turn verifier-guided <strong>pass@2 = 98% (49/50)</strong>.</p>
<h2>Conformance</h2>
<p>64-program cross-architecture suite (50 Pmd-50 tasks + 14 exit programs: brainfuck, fib, quicksort, sieve, sha256, json_parser, kv_store, wc/grep/cat, csv_agg, http_kv_server, sqlite_service) — every program round-trips through <code>.pd</code>, cross-compiles to both x86_64 and AArch64 Linux, and executes natively matching Tier 0. Verify/codegen scales linearly (≤ 50 ns/node at 60k nodes).</p>
<h2>How to reproduce</h2>
<pre><code>cargo test --release --lib        # conformance + differential suites
pmd-bench --fuzz                  # 250,000-iteration adversarial/differential fuzz
pmd-bench                         # Pmd-50 + service benchmarks</code></pre>
<p>Methodology, hardware and full result tables will be published with the re-measurement run. If you re-run any of this, please share the numbers — mail <a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a>.</p>
"""

ROADMAP = """
<h1>Roadmap</h1>
<p>Pmd 0.1.0 ships with the full feature set below. The work ahead is packaging, stdlib depth, tooling and proof.</p>
<h2>Shipped in 0.1.0</h2>
<table>
<tr><th>Area</th><th>Delivered</th></tr>
<tr><td>Core ISA</td><td>105-opcode frozen v1.0 ISA, single-pass O(N) verifier, 14 ProofRuleKinds.</td></tr>
<tr><td>Control flow &amp; data</td><td>Structured control flow, functions, typed locals, growable regions, region ownership typestate.</td></tr>
<tr><td>Systems I/O</td><td>Capability-gated OS syscalls, TCP/UDP sockets, epoll/kqueue/WSAPoll, channels and worker tasks.</td></tr>
<tr><td>Services</td><td>HTTP KV server, SQLite service, C-ABI FFI and shared libraries.</td></tr>
<tr><td>Backends</td><td>Four zero-LLVM native AOT targets: Linux ELF64 x86_64 + AArch64, macOS Mach-O 64 ARM64, Windows PE32+ x86_64.</td></tr>
<tr><td>Agents</td><td>11-module stdlib, 11-tool MCP server, Kani proofs, 64-program conformance suite, Pmd-50 benchmark.</td></tr>
</table>
<h2>Pmd phases</h2>
<table>
<tr><th>Phase</th><th>Version</th><th>Work</th></tr>
<tr><td>0 — done</td><td>0.1.0</td><td>First public release: build, smoke test, this website.</td></tr>
<tr><td>1 — publish</td><td>0.1.x</td><td>Create <code>PMD-Lang/pmd</code> on GitHub, enable CI, finish the full test suite on a normal runner, cut the first release tarball, fix <code>install.sh</code>.</td></tr>
<tr><td>2 — packaging</td><td>0.2.0</td><td><code>pmd.toml</code> dependencies + lockfile + registry index; <code>pmd add</code> / <code>pmd publish</code>.</td></tr>
<tr><td>3 — stdlib</td><td>0.3.0</td><td>Regex, time, rand, crypto, env/process, fuller FS; decide the arity &gt; 4 story (struct args vs a versioned format bump — never silent).</td></tr>
<tr><td>4 — targets &amp; tooling</td><td>0.4.0</td><td>WASI backend, LSP + formatter, a real debugger on top of <code>pmd trace</code>.</td></tr>
<tr><td>5 — proof</td><td>1.0.0</td><td>Re-run all benchmarks + Pmd-50 on neutral hardware, publish reproducible results, and only then claim parity with Rust/Go for a defined workload class.</td></tr>
</table>
<h2>Non-goals</h2>
<ul>
<li><strong>No backtracking solvers</strong> — verification stays single-pass O(N).</li>
<li><strong>No garbage collector</strong> — ownership is linear and compile-time.</li>
<li><strong>No silent fallbacks</strong> — unknown versions, opcodes or capabilities fail closed.</li>
<li><strong>No weakening the verifier</strong> — any change to safety guarantees needs a versioned format bump and a regression test.</li>
</ul>
<p>Discussion and corrections: <a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a>.</p>
"""

CHANGELOG = """
<h1>Changelog</h1>
<p>All notable changes to the Pmd binary format, verifier, execution engine and native AOT compilers. Pmd 0.1.0 is the first public release.</p>
<h2>[0.1.0] — 2026-12-11 — First public release</h2>
<ul>
<li><strong>Frozen v1.0 binary format</strong>: 105 opcodes (0x01–0x92), 14 ProofRuleKinds, <code>PD_MAGIC</code>, <code>.pd</code> / <code>.pds</code> files, sections 5a–5d (<code>const_data</code>, <code>PDMK</code>, <code>PDFF</code>, <code>PDFX</code>).</li>
<li><strong>Toolchain</strong>: <code>pmd</code> CLI (<code>new/check/link/build/run/autotune/trace/inspect/decompile/report-issue/version</code>), <code>pmd-mcp</code> server (11 tools, 14 resources), <code>pmd-bench</code> (benchmarks + fuzzing).</li>
<li><strong>Language</strong>: structured control flow, functions and recursion, typed locals, growable regions with ownership typestate, verified module linking, capability-gated OS I/O, channels and 1:1 worker tasks, C-ABI FFI and shared libraries.</li>
<li><strong>Backends</strong>: four zero-LLVM native AOT targets — Linux ELF64 x86_64 + AArch64, macOS Mach-O 64 ARM64, Windows PE32+ x86_64 — with 105/105 opcode parity.</li>
<li><strong>Stdlib</strong>: 11 zero-new-opcode modules (<code>vec, string, hashmap, io, http, sqlite, slab, json_tape, http_client, ws_frame, tls</code>).</li>
<li><strong>Verification</strong>: single-pass O(N) verifier, <code>PMD-E001..PMD-E093</code> structured diagnostics, Kani bounded model-checking proofs, deterministic adversarial/differential fuzzing, 64-program cross-architecture conformance suite.</li>
<li><strong>Benchmarks</strong>: Pmd-50 reference result pass@1 = 96% (48/50), pass@2 = 98% (49/50); HTTP KV server reference 1.73×–2.84× vs Go <code>net/http</code>.</li>
<li><strong>Quality</strong>: <code>cargo build</code> passes; <code>pmd new/check/run</code> smoke test passes (output 77999800, Tier 0 == native ELF64). Full test suite: 159 lib tests, 142 passing after fixes; the remaining network tests need a machine where UDP loopback works.</li>
</ul>
<h2>What comes next</h2>
<p>See the <a href="/roadmap/">roadmap</a>: publish the repository and first release tarballs (0.1.x), then packaging (0.2.0), stdlib (0.3.0), targets &amp; tooling (0.4.0) and proof (1.0.0).</p>
"""

WHITEPAPER = """
<h1>Whitepaper — first principles of a binary language for AI agents</h1>
<p><span class="badge">v0.1</span> <span class="badge">Open Archive</span></p>
<div class="notice"><b>About this paper:</b> the Pmd whitepaper v0.1 states the first principles behind the language. The full text is <code>docs/WHITEPAPER_PMD_V0_1.md</code> in the Pmd repository.</div>
<h2>Abstract</h2>
<p>AI agents think in numbers; CPUs execute binary. Yet every mainstream language forces AI to serialise its intent into human text, then pays a compiler seconds to parse it back into a graph, guess the schedule and prove memory safety. This paper proposes the opposite: a flat binary instruction set where each fixed 16-byte frame already carries the operation, the hardware schedule and the safety witness — so verification is a single linear pass and compilation is a direct stencil-to-native translation.</p>
<h2>First principles</h2>
<ol>
<li><strong>Binary is the native interface.</strong> An agent that knows what to compute should emit machine-checkable structure, not prose that must be re-parsed.</li>
<li><strong>Schedule is data, not inference.</strong> One schedule byte per instruction (SIMD vs multi-core vs GPU) removes the optimiser's guessing game.</li>
<li><strong>Safety is a ticket, not a solver.</strong> Versioned memory tickets make ownership a local O(1) check instead of a global constraint problem.</li>
<li><strong>Trust is auditable.</strong> Any binary decompiles losslessly to readable text and traces every value; humans keep control without typing binary.</li>
</ol>
<h2>Results (reference measurements)</h2>
<p>On the 80 MB filter–square–sum workload the design reaches 51.53 GB/s (4.72× vs hand-written single-core C) by mutating one schedule byte; verification costs ~5.8 ns per instruction; standalone ELF64 compilation takes ~6.4 µs. These are reference figures, not yet independently re-run for this release — see <a href="/benchmark/">Benchmarks</a>.</p>
<h2>Citation</h2>
<pre><code>@misc{pmd_whitepaper_v01,
  title        = {Pmd (.pd) — A 128-Bit Binary Programming Language for AI Agents},
  note         = {Pmd whitepaper v0.1},
  year         = {2026},
  url          = {https://pmdlang.com/whitepaper/}
}</code></pre>
<h2>About this paper</h2>
<p>The whitepaper is the design record for Pmd: why a binary instruction set, why the schedule is data, why safety is a ticket, and what the measured results are. It is a living document — corrections and re-measurements go to <a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a>.</p>
"""

ABOUT = """
<h1>About Pmd</h1>
<p>Pmd (.pd) is a 128-bit binary programming language for AI agents: instead of typing human text, an agent emits fixed 16-byte instructions that already carry the algorithm, the CPU schedule and the memory-safety proof. It is designed to replace Rust and Go for AI-generated systems software — with the honesty that version 0.1.0 is the start of that road, not the finish line.</p>
<h2>History</h2>
<div class="callout"><p><strong>Pmd 0.1.0 is the first public release</strong> (2026-12-11) of Pmd Language. It ships the frozen v1.0 binary format, the 105-opcode ISA, the O(N) verifier, four zero-LLVM native backends, 11 stdlib modules and the MCP server — a complete foundation for AI-generated systems software, with packaging, WASI, a thicker stdlib and editor tooling still to come (see the <a href="/roadmap/">roadmap</a>).</p></div>
<h2>What Pmd is (and is not)</h2>
<ul>
<li><strong>Is:</strong> a binary-first ISA with a frozen v1.0 format, an O(N) verifier, four zero-LLVM native backends, 11 stdlib modules and an MCP server for agents.</li>
<li><strong>Is not:</strong> a production-ready Rust/Go replacement yet, or a claim that the reference benchmarks have been independently re-run.</li>
<li><strong>Will become:</strong> a general-purpose language with a package manager, WASI, thicker stdlib and editor tooling — see the <a href="/roadmap/">roadmap</a>.</li>
</ul>
<h2>License</h2>
<p>Pmd is dual-licensed <strong>MIT OR Apache-2.0</strong>. You may use, modify and distribute it under either license, provided the <code>NOTICE</code> attribution in the repository is preserved in copies and derivative works.</p>
<h2>Contact</h2>
<ul>
<li>Email: <a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a></li>
<li>Source (to be created): <a href="https://github.com/PMD-Lang/pmd">github.com/PMD-Lang/pmd</a></li>
<li>Website: <a href="https://pmdlang.com/">pmdlang.com</a></li>
</ul>
<h2>Trademarks</h2>
<p>"Pmd" and the Pmd mark are the identifiers of Pmd Language.</p>
"""
