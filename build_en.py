#!/usr/bin/env python3
"""Build the English (root) Pmd website. Output: static HTML under ~/workspace/pmd-website/.
Run: python3 build_en.py. Pure generator; the site itself has no build step."""
import json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://pmdlang.com"
VER = "1.0.8"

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

FOOTER = '<footer class="site"><div class="wrap">\n<div class="foot-grid">\n<div class="foot-brand">\n<a class="brand" href="/"><span class="brand-tile"><img class="logo-dark" src="/assets/logo.svg?v=20261212d" alt="Pmd logo" width="30" height="30"><img class="logo-light" src="/assets/logo-light.svg?v=20261212d" alt="" aria-hidden="true" width="30" height="30"></span><span class="brand-name">Pmd</span><span class="pd-chip">.pd</span></a><a class="ver-pill" href="https://github.com/PMD-Lang/pmd/releases/tag/v1.0.8"><span class="ver-dot" aria-hidden="true"></span>v1.0.8</a>\n<p>A 128-bit binary programming language for AI agents.</p>\n<p class="foot-magic"><code>magic = b"PMDC"</code> · binary format 1.2 · 128-bit frames</p>\n<p><a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a></p>\n</div>\n<div><h4>Specification &amp; Docs</h4><ul><li><a href="/spec/">Binary spec v1.2</a></li><li><a href="/isa/">ISA reference card</a></li><li><a href="/cli/">CLI reference</a></li><li><a href="/mcp/">MCP server</a></li><li><a href="/stdlib/">Standard library</a></li><li><a href="/whitepaper/">Whitepaper</a></li><li><a href="/install/">Install</a></li></ul></div>\n<div><h4>AI Agent &amp; LLM Discovery</h4><div class="foot-pills"><a class="foot-pill" href="/llms.txt">/llms.txt</a><a class="foot-pill" href="/llms-full.txt">/llms-full.txt</a><a class="foot-pill" href="/.well-known/mcp.json">/.well-known/mcp.json</a><a class="foot-pill" href="/sitemap.xml">/sitemap.xml</a><a class="foot-pill" href="/robots.txt">/robots.txt</a></div>\n<ul><li><a href="/web/">Web</a></li><li><a href="/cloud/">Cloud</a></li><li><a href="/benchmark/">Benchmarks</a></li><li><a href="/roadmap/">Roadmap</a></li><li><a href="/changelog/">Changelog</a></li><li><a href="/about/">About Pmd</a></li></ul></div>\n<div><h4>GitHub</h4><ul><li><a href="https://github.com/PMD-Lang/pmd">github.com/PMD-Lang/pmd</a></li><li><a href="https://github.com/PMD-Lang/pmd">★ Star on GitHub</a></li><li><a href="https://github.com/PMD-Lang/pmd-website">github.com/PMD-Lang/pmd-website</a></li></ul></div>\n</div>\n<hr><p class="foot-note">Pmd 1.0.8 — Pmd Language. Benchmark figures were measured on 2026-12-12; see the Benchmarks page. <a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a></p>\n</div></footer>'

def json_ld(lang, slug, title, desc, body):
    """Schema.org knowledge graph: Pmd as a programming language (no invented
    Wikidata/DOI/ratings). FAQPage is emitted when the body has FAQ items."""
    import re as _re
    base = SITE
    url = base + page_url(lang, slug)
    home = base + page_url(lang, "index")
    graph = [
        {"@type":"Organization","@id":base+"/#organization","name":"Pmd Language","alternateName":"PMD-Lang","url":base+"/","logo":base+"/assets/logo.png","email":"thuong@pmdlang.com","sameAs":["https://github.com/PMD-Lang"]},
        {"@type":"WebSite","@id":base+"/#website","url":base+"/","name":"Pmd Language","alternateName":"Pmd (.pd)","inLanguage":[c for c,_,_ in LOCALES],"publisher":{"@id":base+"/#organization"},"about":{"@id":base+"/#language"}},
        {"@type":"ComputerLanguage","@id":base+"/#language","name":"Pmd","alternateName":["Pmd (.pd)",".pd","Pmd Language"],"description":desc,"url":home,"inLanguage":lang,"sameAs":["https://github.com/PMD-Lang/pmd"],"subjectOf":{"@id":base+"/#sourcecode"}},
        {"@type":"SoftwareApplication","@id":base+"/#software","name":"Pmd toolchain","applicationCategory":"DeveloperApplication","operatingSystem":"Linux, Windows, macOS","softwareVersion":VER,"downloadUrl":"https://github.com/PMD-Lang/pmd/releases/tag/v"+VER,"description":desc,"inLanguage":lang,"license":["https://opensource.org/license/mit","https://opensource.org/license/apache-2-0"],"author":{"@id":base+"/#organization"},"publisher":{"@id":base+"/#organization"},"programmingLanguage":{"@id":base+"/#language"},"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"sameAs":["https://github.com/PMD-Lang/pmd"]},
        {"@type":"SoftwareSourceCode","@id":base+"/#sourcecode","name":"PMD-Lang/pmd","codeRepository":"https://github.com/PMD-Lang/pmd","version":VER,"programmingLanguage":[{"@id":base+"/#language"},{"@type":"ComputerLanguage","name":"Rust"}],"license":["https://opensource.org/license/mit","https://opensource.org/license/apache-2-0"],"author":{"@id":base+"/#organization"},"targetProduct":{"@id":base+"/#software"},"sameAs":["https://github.com/PMD-Lang/pmd"]},
        {"@type":"WebPage","@id":url+"#webpage","url":url,"name":title,"description":desc,"inLanguage":lang,"isPartOf":{"@id":base+"/#website"},"about":{"@id":base+"/#language"},"breadcrumb":{"@id":url+"#breadcrumb"},"primaryImageOfPage":base+"/assets/og-image.png","publisher":{"@id":base+"/#organization"}},
    ]
    items=[{"@type":"ListItem","position":1,"name":"Home","item":home}]
    if slug != "index":
        items.append({"@type":"ListItem","position":2,"name":title,"item":url})
    graph.append({"@type":"BreadcrumbList","@id":url+"#breadcrumb","inLanguage":lang,"itemListElement":items})
    qa=_re.findall(r'class="faq-q">(.*?)</span>.*?<div class="faq-a-inner"><p>(.*?)</p>', body, _re.S)
    if qa:
        strip=lambda x: html.unescape(_re.sub(r"<[^>]+>","",x)).strip()
        graph.append({"@type":"FAQPage","@id":url+"#faq","url":url+"#faq","inLanguage":lang,"isPartOf":{"@id":base+"/#website"},"about":{"@id":base+"/#language"},
                      "mainEntity":[{"@type":"Question","name":strip(q),"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in qa]})
    return '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False, separators=(",",":")).replace("</","<\\/") + '</script>'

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
<link rel="stylesheet" href="/assets/style.css?v=20261212n">
<script src="/assets/site.js?v=20261212k" defer></script>
{json_ld(lang, slug, title, desc, body)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="nav">
<a class="brand" href="{page_url(lang, 'index')}"><span class="brand-tile"><img class="logo-dark" src="/assets/logo.svg?v=20261212d" alt="Pmd logo" width="30" height="30"><img class="logo-light" src="/assets/logo-light.svg?v=20261212d" alt="" aria-hidden="true" width="30" height="30"></span><span class="brand-name">Pmd</span><span class="pd-chip">.pd</span></a><a class="ver-pill" href="https://github.com/PMD-Lang/pmd/releases/tag/v1.0.8"><span class="ver-dot" aria-hidden="true"></span>v1.0.8</a>
<button class="nav-toggle" type="button" aria-label="Menu">☰</button>
<nav aria-label="Main">{nav_html(lang, slug)}</nav>
<div class="nav-actions"><div class="searchbox"><input id="site-search" data-index="/assets/search-{lang}.json" type="search" placeholder="Search…" aria-label="Search"><div class="search-results" id="search-results"></div></div>
<a class="llms-pill" href="/llms-full.txt"><span class="llms-dot" aria-hidden="true"></span>/llms-full.txt</a>
<div class="langdrop"><button class="langdrop-btn" type="button" aria-haspopup="true" aria-expanded="false" aria-label="Language"><svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18M12 3a15 15 0 0 0 0 18"/></svg><span class="lang-name">{lang_current(lang)}</span> <span class="chev" aria-hidden="true">▾</span></button><div class="langdrop-menu" role="menu">{lang_options(lang, slug)}</div></div><button class="theme-toggle" type="button" aria-label="Toggle light/dark theme" title="Toggle light/dark theme" aria-pressed="false"><svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>
<a class="gh-btn" href="https://github.com/PMD-Lang/pmd"><svg viewBox="0 0 16 16" width="17" height="17" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg><span>GitHub</span></a></div>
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
