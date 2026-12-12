#!/usr/bin/env python3
"""Build the English (root) Pmd website. Output: static HTML under ~/workspace/pmd-website/.
Run: python3 build_en.py. Pure generator; the site itself has no build step."""
import json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://pmdlang.com"
VER = "1.0.6"

LOCALES = [
    ("en", "English", ""), ("vi", "Tiếng Việt", "vi"), ("zh", "中文", "zh"),
    ("ja", "日本語", "ja"), ("ko", "한국어", "ko"), ("ru", "Русский", "ru"),
    ("de", "Deutsch", "de"), ("fr", "Français", "fr"), ("es", "Español", "es"),
    ("pt", "Português", "pt"), ("it", "Italiano", "it"), ("nl", "Nederlands", "nl"),
]
NAV = [
    ("index", "Home"), ("spec", "Spec"), ("isa", "ISA"), ("cli", "CLI"),
    ("mcp", "MCP"), ("stdlib", "Stdlib"), ("install", "Install"),
    ("web", "Web"), ("cloud", "Cloud"),
    ("benchmark", "Benchmark"), ("roadmap", "Roadmap"),
    ("changelog", "Changelog"), ("whitepaper", "Whitepaper"), ("about", "About"),
]

def page_url(lang, slug):
    prefix = "" if lang == "en" else "/" + lang
    if slug == "index":
        return prefix + "/" if prefix else "/"
    return prefix + "/" + slug + "/"

def nav_html(lang, active):
    out = []
    for slug, label in NAV:
        cls = ' class="active"' if slug == active else ""
        out.append(f'<a href="{page_url(lang, slug)}"{cls}>{label}</a>')
    return "\n".join(out)

def lang_options(lang, slug):
    out = []
    for code, name, _ in LOCALES:
        sel = ' class="active" aria-current="true"' if code == lang else ""
        out.append(f'<a href="{page_url(code, slug)}"{sel}>{name}</a>')
    return "".join(out)

def lang_current(lang):
    return [name for code, name, _ in LOCALES if code == lang][0]

def hreflang_links(slug):
    out = []
    for code, _, _ in LOCALES:
        out.append(f'<link rel="alternate" hreflang="{code}" href="{SITE}{page_url(code, slug)}">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{page_url("en", slug)}">')
    return "\n".join(out)

FOOTER = '<footer class="site"><div class="wrap"><div class="cols">\n<div><h4>Pmd (.pd)</h4><p>A 128-bit binary programming language for AI agents.</p><p><a href="/about/">About Pmd</a> · <a href="/install/">Install</a></p></div>\n<div><h4>Documentation</h4><ul><li><a href="/spec/">Binary spec v1.2</a></li><li><a href="/isa/">ISA reference card</a></li><li><a href="/cli/">CLI reference</a></li><li><a href="/mcp/">MCP server</a></li><li><a href="/stdlib/">Standard library</a></li><li><a href="/web/">Web</a></li><li><a href="/cloud/">Cloud</a></li></ul></div>\n<div><h4>Project</h4><ul><li><a href="/roadmap/">Roadmap</a></li><li><a href="/changelog/">Changelog</a></li><li><a href="/benchmark/">Benchmarks</a></li><li><a href="/whitepaper/">Whitepaper</a></li><li><a href="/about/">License &amp; attribution</a></li></ul></div>\n<div><h4>Contact</h4><ul><li><a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a></li></ul></div>\n<div><h4>Source</h4><ul><li><a href="https://github.com/PMD-Lang/pmd">github.com/PMD-Lang/pmd</a></li><li><a href="https://github.com/PMD-Lang/pmd">★ Star on GitHub</a></li><li><a href="/llms.txt">llms.txt</a> · <a href="/llms-full.txt">llms-full.txt</a></li><li><a href="/.well-known/mcp.json">.well-known/mcp.json</a></li></ul></div>\n</div><hr><p>Pmd {ver} — Pmd Language. Benchmark figures were measured on 2026-12-12; see the Benchmarks page. Contact: <a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a>.</p></div></footer>'.format(ver=VER)

def page(lang, slug, title, desc, body, search_kw=""):
    url = page_url(lang, slug)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>(function(){{try{{var t=localStorage.getItem("pmd-theme");if(t!=="light"&&t!=="dark"){{t=window.matchMedia&&window.matchMedia("(prefers-color-scheme: light)").matches?"light":"dark";}}document.documentElement.setAttribute("data-theme",t);}}catch(e){{document.documentElement.setAttribute("data-theme","dark");}}}})();</script>
<title>{html.escape(title)} — Pmd (.pd)</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{url}">
{hreflang_links(slug)}
<link rel="icon" type="image/x-icon" href="/assets/favicon.ico?v=20261212d" sizes="16x16 32x32 48x48 64x64 128x128 256x256">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg?v=20261212d">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16x16.png?v=20261212d">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png?v=20261212d">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48x48.png?v=20261212d">
<link rel="icon" type="image/png" sizes="96x96" href="/assets/favicon-96x96.png?v=20261212d">
<link rel="icon" type="image/png" sizes="192x192" href="/assets/android-chrome-192x192.png?v=20261212d">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=20261212d">
<link rel="apple-touch-icon" sizes="167x167" href="/assets/apple-touch-icon-167x167.png?v=20261212d">
<link rel="apple-touch-icon" sizes="152x152" href="/assets/apple-touch-icon-152x152.png?v=20261212d">
<link rel="apple-touch-icon" sizes="120x120" href="/assets/apple-touch-icon-120x120.png?v=20261212d">
<link rel="manifest" href="/assets/site.webmanifest">
<link rel="mask-icon" href="/assets/safari-pinned-tab.svg" color="#31BEF7">
<meta name="theme-color" content="#040812">
<meta name="msapplication-TileColor" content="#040812">
<meta name="msapplication-TileImage" content="/assets/mstile-144x144.png">
<meta name="msapplication-config" content="/assets/browserconfig.xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Pmd (.pd)">
<meta property="og:title" content="{html.escape(title)} — Pmd (.pd)">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{SITE}/assets/og-image.png?v=20261212d">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/style.css?v=20261212f">
<script src="/assets/site.js?v=20261212c" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="nav">
<a class="brand" href="{page_url(lang, 'index')}"><img class="logo-dark" src="/assets/logo.svg?v=20261212d" alt="Pmd logo" width="32" height="32"><img class="logo-light" src="/assets/logo-light.svg?v=20261212d" alt="" aria-hidden="true" width="32" height="32">Pmd <small>.pd · v{VER}</small></a>
<button class="nav-toggle" type="button" aria-label="Menu">☰</button>
<nav aria-label="Main">{nav_html(lang, slug)}</nav>
<div class="searchbox"><input id="site-search" data-index="/assets/search-{lang}.json" type="search" placeholder="Search…" aria-label="Search"><div class="search-results" id="search-results"></div></div>
<div class="langdrop"><button class="langdrop-btn" type="button" aria-haspopup="true" aria-expanded="false" aria-label="Language">{lang_current(lang)} <span class="chev" aria-hidden="true">▾</span></button><div class="langdrop-menu" role="menu">{lang_options(lang, slug)}</div></div><button class="theme-toggle" type="button" aria-label="Toggle light/dark theme" title="Toggle light/dark theme" aria-pressed="false"><svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>
</div></header>
<main id="main"><div class="wrap">
{body}
</div></main>
{FOOTER}
</body>
</html>
"""

def write_page(lang, slug, title, desc, body, kw=""):
    prefix = "" if lang == "en" else lang
    d = os.path.join(ROOT, prefix, "" if slug == "index" else slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(page(lang, slug, title, desc, body, kw))
    return page_url(lang, slug)

PAGES = []  # (slug, title, desc, keywords) for the search index

def add(lang, slug, title, desc, body, kw=""):
    write_page(lang, slug, title, desc, body, kw)
    PAGES.append({"t": title, "d": desc, "u": page_url(lang, slug), "k": kw})
