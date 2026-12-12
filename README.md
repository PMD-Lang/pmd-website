[English](README.md) | [Tiếng Việt](README.vi.md) | [中文](README.zh.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Русский](README.ru.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg">
    <img alt="Pmd (.pd) — AI-Native 128-Bit Binary Programming Language" src="./assets/banner-dark.svg" width="100%">
  </picture>
</p>

# Pmd Language Website — pmdlang.com

**The official website of Pmd (`.pd`), a 128-bit binary programming
language for AI agents.** This repository contains the complete static
website served at <https://pmdlang.com>: 14 pages in 12 languages,
169 HTML files, no build step required to serve it.

- Website: <https://pmdlang.com>
- Language repository: <https://github.com/PMD-Lang/pmd>
- Website repository: <https://github.com/PMD-Lang/pmd-website>
- Contact: <thuong@pmdlang.com>
- Current language release: **Pmd 1.0.1**
- License: **MIT OR Apache-2.0**

[![License: MIT OR Apache-2.0](https://img.shields.io/badge/License-MIT%20OR%20Apache--2.0-blue.svg)](./LICENSE-APACHE)
[![Version: 1.0.1](https://img.shields.io/badge/Version-1.0.1-informational.svg)](./CHANGELOG.md)
[![Pages: 14 x 12 languages](https://img.shields.io/badge/Pages-14%20x%2012%20languages-success.svg)](https://pmdlang.com)
[![Website: pmdlang.com](https://img.shields.io/badge/Website-pmdlang.com-blue.svg)](https://pmdlang.com)

## Pages

Every page exists in all 12 languages (English at the root, the other
11 under `/<lang>/`):

| Page | Path | Content |
| :--- | :--- | :--- |
| Home | `/` | Overview, highlights, install |
| Specification | `/spec/` | Binary format and verifier |
| ISA | `/isa/` | All 112 opcodes |
| CLI | `/cli/` | Command-line reference |
| MCP | `/mcp/` | Model Context Protocol server |
| Standard Library | `/stdlib/` | Library modules |
| Install | `/install/` | .deb, tarballs, install script |
| Benchmarks | `/benchmark/` | Measured results |
| Roadmap | `/roadmap/` | Project roadmap |
| Changelog | `/changelog/` | Release history |
| Whitepaper | `/whitepaper/` | Design whitepaper |
| About | `/about/` | About Pmd Language |
| Pmd Web | `/web/` | Web server and framework |
| Pmd Cloud | `/cloud/` | Lambda and cloud deployment |

Languages: English, Tiếng Việt, 中文， 日本語， 한국어, Русский,
Deutsch, Français, Español, Português, Italiano, Nederlands.

Plus `404.html`, `robots.txt`, `sitemap.xml`, `llms.txt`,
`llms-full.txt`, and `.well-known/mcp.json` for AI agents and crawlers.

## Repository structure

```text
pmd-website/
├── index.html            # English home page
├── spec/ isa/ cli/ ...   # English pages (14 total)
├── vi/ zh/ ja/ ko/ ...   # 11 translated trees, same 14 pages each
├── assets/               # Logo, favicon set, banners, CSS, JS, search index
├── build_en.py           # Page generators (Python)
├── build_en_pages1.py
├── build_en_pages2.py
├── build_cloud.py
├── run_build_en.py
├── llms.txt              # AI-agent summary
├── llms-full.txt         # Full AI-agent reference
├── sitemap.xml
├── robots.txt
├── DEPLOY_VPS.md         # Full VPS deployment guide (Vietnamese)
└── CHANGELOG.md
```

## Build

The site is plain HTML/CSS/JS. The Python generators in the repository
root regenerate the English pages and shared assets:

```sh
python3 run_build_en.py
```

Translated pages live in their language directories and are kept in
sync with the English source. After editing, check that every internal
link resolves and the HTML count stays at 169.

## Deploy

Serve the repository root with any static web server. The full
step-by-step VPS guide (Ubuntu, Nginx or CyberPanel/OpenLiteSpeed,
HTTPS, updates, backup, hardening, troubleshooting) is in
[DEPLOY_VPS.md](DEPLOY_VPS.md).

Quick local preview:

```sh
python3 -m http.server 8000
# open http://localhost:8000
```

## Contributing

Corrections, translations, and accessibility fixes are welcome. Please
keep all 12 languages in sync when content changes, keep numbers
consistent with the current Pmd release, and see
[CONTRIBUTING.md](CONTRIBUTING.md). Security reports:
[SECURITY.md](SECURITY.md). Support: [SUPPORT.md](SUPPORT.md).

## License and Contact

MIT OR Apache-2.0 — see [LICENSE-MIT](LICENSE-MIT),
[LICENSE-APACHE](LICENSE-APACHE), and [NOTICE](NOTICE). The Pmd name
and logo are trademarks of Pham Van Thuong; see
[TRADEMARK.md](TRADEMARK.md). Citation metadata:
[CITATION.cff](CITATION.cff).

Contact: <thuong@pmdlang.com> · <https://pmdlang.com>
