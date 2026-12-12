[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pmd-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/pmd-banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/pmd-banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd (`.pd`) — AI エージェントのための 128 ビットバイナリプログラミング言語

**Pmd は、AI エージェントが書き、検証し、実行するために設計されたバイナリプログラミング言語です。** プログラムは固定 16 バイトの命令フレームのグラフです。静的検証器が実行前に構造、境界、型、呼び出し制限、能力の許可を検査し、シンボリックアセンブリ形式（`.pds`）により人間にもエージェントにも読みやすくなっています。

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.5](https://img.shields.io/badge/Version-1.0.5-informational.svg)](./CHANGELOG.md)
[![Spec: 112 opcodes](https://img.shields.io/badge/Spec-112%20opcodes-success.svg)](./SPEC.md)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)


## 主な機能

- 112 個のオペコード、統一された固定フレーム形式（`.pd` v1.2）、実行前の検証
- Linux x86_64 と AArch64 を完全にカバーするネイティブ AOT コンパイラ、SIMD ベクトルコード生成
- Pmd Web：ハンドラを Pmd 自体で書く HTTP/1.1 サーバー
- AWS Lambda カスタムランタイム、パッケージマネージャ、MCP・LSP サーバー、フォーマッタ、フレーム単位のデバッガ
- 外部クレートなし。ビルドには Cargo のみが必要

**ベンチマークと AI サポート：**ネイティブとインタプリタの実測比較（5 回の最良値、起動時間込み。手法と限界の詳細は `benchmarks/RESULTS.md`、再現は `python3 benchmarks/bench.py`）：fib(27) **92.4x**、文字列 **5.2x**、JSON **2.4x**、ベクトル **1.6x**、ファイル I/O ではネイティブが**勝ち**（**1.3x**）。Pmd Web は `/api/hello` で **9,564 req/s**、検証器は 100k フレームのプログラムを **133.7 ms** で検査しました。MCP サーバーは **16 ツール**（`check`、`run`、`inspect`、`fmt`、`decompile`、`new`、`benchmark`、`explain`、`repair`、`audit`、`diff`、`budget`、`certify`、`verify_cert`、`record`、`replay`）を提供し、構造化診断（安定したエラーコード、フレーム/行位置、修正ヒント）に加え、AI エージェント向けに `llms.txt`、`llms-full.txt`、`AGENTS.md`、実行可能な `examples/agent/` を備えます。

**Pmd 1.0.3 — エージェント向け分析ツール:** `pmd repair` は壊れたプログラムを構造化診断と機械可読なパッチに変え、安全な修正（不足した capability、曖昧でない opcode/capability のタイプミス）を検証が通るまで繰り返し適用します。`pmd audit` は宣言済みと実際に使う capability と全ての副作用箇所を報告し、CI 向けに allow/deny ポリシーの判定を返します。`pmd diff` は正規化 SHA-256 フィンガープリント（コメントや SSA 名の変更は不可視）で2つのプログラムを比較し、opcode/capability/シグネチャの変更と挙動リスクを示します。`pmd budget` は実行フレーム数（定数ループを畳み込み）、呼び出し深度/回数、arena メモリを予算と比較します。4つとも MCP ツール（合計12）でもあり、`--json` と CI 向け終了コードに対応し、分析対象を実行しません。

**Pmd 1.0.5 — 11言語ベンチマークと最適化:** 同じワークロードを Pmd（インタプリタ + ネイティブ）、Rust、Go、C、C++、Java、Zig、Node、Deno、Bun、Python で実行しました（best-of-5、起動時間込み、出力は相互照合済み。完全な表はベンチマークページ）。ネイティブのファイル I/O：44B 書き込み+読み取り x2000 が 81.1 ms（0.4x）から 30.2 ms へ——Zig（28.7）に次ぐ2位で、Rust（31.3）、C（34.1）、インタプリタ（38.0）、Go（53.2）を上回ります。インタプリタの配列スキャンは 2,508.5 ms から 17.2 ms へ（約146x。読み取りのたびの配列クローンを廃止）。AOT の妥当性チェック除去とスタック引数リストにより、ネイティブ fib(27) は 20.4 ms から 4.9 ms へ。HTTP 直接ハンドラにより Pmd Web の `/api/hello` は 3,244 から 9,564 req/s へ向上しました（Go `net/http` は 10,531——Go が3エンドポイントすべてで依然速く、最も近いのは `/health` の 10,201 対 11,064）。さらに `rep movsb` によるブロックコピーとベクトルアンローリングを追加（後者については実測の改善を主張しません）。検証器は 100k フレームを 133.7 ms で検査しました。

**Pmd 1.0.4 — 証明書と決定的リプレイ:** `pmd certify` は検証済みプログラムに対して JSON 証明書を発行します（正規フィンガープリント、.pd の SHA-256、宣言された capability と実際に使われた capability、エフェクト箇所、制限、verifier のバージョン、ダイジェストシール）。`pmd verify-cert` はプログラムを再検証し全フィールドを再計算して独立に確認するため、改ざん、別プログラムへの差し替え、制限の引き上げは exit 1 で検出されます。これは暗号署名ではありません——鍵がないため、本当に検証を通るプログラムには誰でも証明書を発行できますが、別のプログラム・capability 集合・制限に対しては有効になりません。`pmd record` は clock/random/file/FFI/print の全エフェクトをハッシュチェーン付き記録に残し（`--call` 経由のハンドラも含む）、`pmd replay` は記録された出力で再実行します。時計/RNG を読まず、ファイルに触れず、FFI も呼ばず、乖離があれば exit 1 です。リプレイはインタプリタ専用で（ネイティブバイナリは record/replay 不可）、記録にはエフェクトデータが含まれるため機密として扱ってください。4 つとも MCP ツールでもあり、合計 16 ツールです（新規：`certify`、`verify_cert`、`record`、`replay`）。

## インストール

[GitHub Releases](https://github.com/PMD-Lang/pmd/releases) から Pmd 1.0.5 をダウンロードしてください。Linux x86_64 / AArch64 向け tarball と Debian パッケージがあり、`SHA256SUMS` で検証できます。

```sh
./install.sh
pmd --version
pmd run examples/functions.pds
pmd new --web myweb
pmd serve myweb
```

現在の安定版は 1.0.5 です。完全な仕様は [SPEC.md](SPEC.md)（英語）をご覧ください。本ページは要約です。

Copyright (c) 2026 Pham Van Thuong <thuong@pmdlang.com> · https://pmdlang.com
