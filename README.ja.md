[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — AI エージェントのための 128 ビットバイナリプログラミング言語

**Pmd は、AI エージェントが書き、検証し、実行するために設計されたバイナリプログラミング言語です。** プログラムは固定 16 バイトの命令フレームのグラフです。静的検証器が実行前に構造、境界、型、呼び出し制限、能力の許可を検査し、シンボリックアセンブリ形式（`.pds`）により人間にもエージェントにも読みやすくなっています。

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.28](https://img.shields.io/badge/Version-1.0.28-informational.svg)](./CHANGELOG.md)

## バージョン履歴

現行リリース：**Pmd 1.0.28**。詳細は [CHANGELOG.md](./CHANGELOG.md) を参照してください。

| バージョン | 概要 |
|---|---|
| 1.0.28 | Cross-platform distribution: Windows x86_64 zip + macOS arm64/x86_64 tarballs in every release, Homebrew tap, Scoop bucket, install.ps1 with checksum verification, prepared winget/Chocolatey/AUR/Snap/nixpkgs manifests; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.27 | AI agent extensions: portable skill, Claude Code plugin + self-hosted marketplace, Codex plugin/skill, Cursor rules, VS Code extension (.vsix with LSP client + MCP provider), Gemini CLI extension, Cline rules; MCP tool annotations (read-only analysis vs destructive/open-world execution), pmd new scaffolds AGENTS.md + .mcp.json, MCP config samples fixed to command "pmd" + args ["mcp"]; 301 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.26 | Correctness fixes: repair capability policy reads declared caps from the assembled program (cap whitespace variants cannot bypass --deny), native frame stack sized from declared call depth, MCP run keeps partial stdout, JSON -0 keeps its sign, arena seq_mod validation, suggest-only number-to-path/SQL conversions, packaged-asset audit; 293 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.25 | Repair-loop hardening measured on a 48-program broken-code corpus (oracle-judged, 54/54 with MCP parity); SQLite linked statically (vendored public-domain amalgamation 3.55.0) so cap db works in musl builds, AArch64 glibc asset, kv_store/repair_lab example apps, version-consistency audit gate; 285 tests, MCP 22 tools, 116 opcodes, binary format 1.2. |
| 1.0.24 | Application-hardening fixes and example applications: native x86_64 host-effect opcodes inside functions no longer segfault (segment stack alignment), interpreter stdout streams as lines print (survives runtime errors and FFI exit, ordered against FFI write), ZoneMap site detection no longer drops prunable sites after derived-vector filter-reduce, and examples/apps adds a REST+SQLite web app, CLI/JSON/FFI tools, and a data pipeline with independent acceptance suites; no new opcodes (116), binary format 1.2 unchanged, MCP still 22 tools, 301 tests. |
| 1.0.23 | Formal soundness verification: 21-opcode i64/bool core fragment with a typing-derivation proof object (`pmd-formal-proof/1`) re-derived by an independent checker (forged/resealed proofs rejected); theorem `core-soundness/1` — never stuck, completes or defined error within `(call_budget + 1) * frames` steps; `pmd formal`, MCP `formal`, certificate `formalEvidence`. Other 95 opcodes, native AOT, and host memory safety explicitly not covered; proof sketch, not a proof-assistant development. Full assessment of 100,000 frames about 92.7 ms, no run-time cost; MCP 22 tools, 273 tests, 116 opcodes, format 1.2. |
| 1.0.22 | Columnar execution: host typed-column engine over JSON/SQLite rows and arena buffers (f64/i64/bool/dictionary strings, validity bitmaps, zone-map block skipping, batched filter+aggregate, bit-identical sums, PMD_COLUMNAR=off row fallback; conversion cost and ~5-query break-even at 1M rows measured); MCP 21 tools, 265 tests, 116 opcodes, format 1.2. |
| 1.0.21 | ZoneMap block skipping (interpreter min/max metadata, generation-keyed, bit-identical, PMD_ZONEMAP=off); glibc dynamic Linux build + .deb Depends (musl dlopen limitation documented); empty-main AOT panic fix; MCP 20 tools, 258 tests, 116 opcodes, format 1.2. |
| 1.0.20 | 線形スキャンレジスタ割り当て（ネイティブ x86_64）：スカラー値を r8–r11 に配置、frame slot へスピル、slot ストア除去、`PMD_REGALLOC=off` で復帰；AArch64 は不変。スカラーカーネル中央値 11.19 → 10.25 ms（約 8%）、コードサイズ −2.3%（2,000 frame）、コンパイル +0.8 ms；difftest 10,000 + ネイティブ 400。MCP 20 ツール、251 テスト、116 opcode、形式 1.2。 |
| 1.0.19 | 拡張 SIMD 演算子融合（ネイティブ x86_64）：最大3つの f64 binop の融合チェーン、filter-reduce と map-reduce、独立 AVX2 cmp/select；全フィルタ合計の -0 修正。MCP 20 ツール、246 テスト。 |
| 1.0.18 | メインコードの `vec<f64>` バッファのバージョン付きメモリ所有権（`own`/`own_snapshot`/`own_mutate`、generation token）；`pmd ownership` CLI + MCP `ownership`。MCP 20 ツール、241 テスト。 |
| 1.0.17 | ハードウェア・スケジュール・ヒント + 自動ハードウェアチューニング（`pmd autotune`、oracle 検証候補、CPU ごとキャッシュ）。MCP 19 ツール、229 テスト。 |
| 1.0.16 | Differential Testing Engine（`pmd difftest`）、証明証明書の bounds 証拠、opt-in 逐命令 telemetry。MCP 16 → 18 ツール、テスト 210 → 220。 |
| 1.0.15 | 技術レビュー版（PMD-001..013）：repair の capability 承認、verifier の範囲外拒否、型対応 repair、証明書範囲/改ざんチェック。 |
| 1.0.12 / 1.0.11 | 性能最適化（同一セッション：fib 5.14 → 3.57 ms、strings 10.41 → 6.32 ms、JSON 130.03 → 74.24 ms、小配列 7.34 → 1.75 ms）；agent harness（シミュレーション 50/50）と公平な vector 比較。 |
| 1.0.7 | Windows PE / macOS Mach-O コア部分集合バックエンド（59 opcode）、SQLite opcode、WebSocket echo `/ws`、`pmd serve` の TLS 終端；ISA 116 opcode、MCP 16 ツール。 |
| | vector/JSON/小配列性能：SSE2 フォールバック付き AVX2 ディスパッチ、融合 reduce チェーン；11 言語ベンチマーク記録。 |
| 1.0.5 | Go `net/http` との HTTP 比較を含む 11 言語ベンチマーク、実測性能修正。 |
| 1.0.4 | 証明証明書（`pmd certify`/`verify-cert`、暗号署名ではない）と決定的 record/replay。 |
| 1.0.3 | エージェント分析ツール（`repair`/`audit`/`diff`/`budget`、分析対象を実行しない）；MCP 12 ツール、構造化診断、llms/AGENTS。 |

[![Spec: 116 opcodes](https://img.shields.io/badge/Spec-116%20opcodes-success.svg)](https://github.com/PMD-Lang/pmd/blob/main/SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## 主な機能

- 116 個のオペコード、統一された固定フレーム形式（`.pd`, バイナリ形式バージョン 1.2）、実行前の検証
- Linux x86_64 と AArch64 を完全にカバーするネイティブ AOT コンパイラ、SIMD ベクトルコード生成
- Pmd Web：ハンドラを Pmd 自体で書く HTTP/1.1 サーバー
- AWS Lambda カスタムランタイム、パッケージマネージャ、MCP・LSP サーバー、フォーマッタ、フレーム単位のデバッガ
- 外部クレートなし。ビルドには Cargo のみが必要

**ベンチマークと AI サポート：**同じワークロードを 11 言語で測定（Pmd インタプリタ/ネイティブ、Rust、Go、C、C++、Java、Zig、Node、Deno、Bun、Python；起動込み best of 5、起動行は best of 20、出力は一致を相互確認；完全な手法・表・制限は `benchmarks/RESULTS.md`、`python3 benchmarks/bench.py` で再現可能）。今回は の記録とは別の、より混雑した共有ホスト（AMD EPYC 9D64）で測定したため、絶対値はリリース間で直接比較できない；`benchmarks/RESULTS.md` には同一セッションでの最適化前後の測定も記録している。~20% 未満の差は同等とみなす。Pmd ネイティブは vector（7.5 ms）、起動（0.6 ms）、配列スキャン（1.3 ms）で最速、ファイル書き込み+読み取りは Zig と同等（93.6 対 94.0 ms）；fib（8.0 ms）は C/C++/Zig/Rust/Go に負け、Bun/Java/Node/Deno/Python に勝つ；文字列（18.8 ms）は Go/C/Zig/Bun に負け、Rust/C++/Java/Node/Deno/Python に勝つ；JSON（201.5 ms）は Go/Zig/Java/Node/Deno/Python に勝ち、Bun と手書き Rust/C/C++ パーサに負ける（同条件ではない——RESULTS.md 参照）；arrays（7.1 ms）は Rust/Go/C/Zig に負ける。単一 keep-alive 接続の HTTP：Pmd `/api/hello` 4964 req/s 対 Go `net/http` 4893（`/health` 5790 対 4996、`/` 3713 対 4649）。検証器は 100k フレームのプログラムを 171.4 ms で検査した。MCP サーバは **22 ツール** (`check`, `run`, `inspect`, `fmt`, `decompile`, `new`, `benchmark`, `explain`, `repair`, `audit`, `diff`, `budget`, `certify`, `verify_cert`, `record`, `replay`, `difftest`, `telemetry`, `autotune`, `ownership`, `columnar`, `formal`) を構造化診断（安定したエラーコード、フレーム/行位置、修正ヒント）とともに提供し、`llms.txt`、`llms-full.txt`、`AGENTS.md`、実行可能な `examples/agent/` プログラムも AI エージェント向けに備える。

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


## インストール

[GitHub Releases](https://github.com/PMD-Lang/pmd/releases) から Pmd 1.0.28 をダウンロードしてください。Linux x86_64 / AArch64 向け tarball と Debian パッケージがあり、`SHA256SUMS` で検証できます。

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

現在の安定版は 1.0.28 です。完全な仕様は [SPEC.md](SPEC.md)（英語）をご覧ください。本ページは要約です。

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
