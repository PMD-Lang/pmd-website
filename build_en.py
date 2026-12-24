#!/usr/bin/env python3
"""Build the English (root) Pmd website. Output: static HTML under ~/workspace/pmd-website/.
Run: python3 build_en.py. Pure generator; the site itself has no build step.
DEPRECATED (2026-12-13): the page bodies in the
build_en* templates predate the current live design/content.
Do not run them to regenerate the live site without first
re-syncing the bodies from the live HTML; layout/content would
regress. Version/current strings below are kept at 1.0.28 /
22 MCP tools / 301 tests so an accidental run does not
reintroduce old version numbers.
"""
import json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://pmdlang.com"
VER = "1.0.28"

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

FOOTER = '<footer class="site"><div class="wrap">\n<div class="foot-grid">\n<div class="foot-brand">\n<a class="brand" href="/"><span class="brand-tile"><img class="logo-dark" src="/assets/logo.svg?v=20261212d" alt="Pmd logo" width="30" height="30"><img class="logo-light" src="/assets/logo-light.svg?v=20261212d" alt="" aria-hidden="true" width="30" height="30"></span><span class="brand-name">Pmd</span><span class="pd-chip">.pd</span></a><a class="ver-pill" href="https://github.com/PMD-Lang/pmd/releases/tag/v1.0.28"><span class="ver-dot" aria-hidden="true"></span>v1.0.28</a>\n<p>A 128-bit binary programming language for AI agents.</p>\n<p class="foot-magic"><span class="magic-pill">magic = b"PMDC" · binary format 1.2 · 128-bit frames</span></p>\n<p><a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a></p>\n</div>\n<div><h3>Specification &amp; Docs</h3><ul><li><a href="/spec/">Binary spec v1.2</a></li><li><a href="/isa/">ISA reference card</a></li><li><a href="/cli/">CLI reference</a></li><li><a href="/mcp/">MCP server</a></li><li><a href="/stdlib/">Standard library</a></li><li><a href="/whitepaper/">Whitepaper</a></li><li><a href="/install/">Install</a></li></ul></div>\n<div><h3>AI Agent &amp; LLM Discovery</h3><div class="foot-pills"><a class="foot-pill" href="/llms.txt">/llms.txt</a><a class="foot-pill" href="/llms-full.txt">/llms-full.txt</a><a class="foot-pill" href="/.well-known/mcp.json">/.well-known/mcp.json</a><a class="foot-pill" href="/sitemap.xml">/sitemap.xml</a><a class="foot-pill" href="/robots.txt">/robots.txt</a></div>\n<ul><li><a href="/web/">Web</a></li><li><a href="/cloud/">Cloud</a></li><li><a href="/benchmark/">Benchmarks</a></li><li><a href="/roadmap/">Roadmap</a></li><li><a href="/changelog/">Changelog</a></li><li><a href="/about/">About Pmd</a></li><li><a href="/privacy/">Privacy</a></li><li><a href="/contact/">Contact</a></li></ul></div>\n<div><h3>GitHub</h3><ul><li><a href="https://github.com/PMD-Lang/pmd">github.com/PMD-Lang/pmd</a></li><li><a href="https://github.com/PMD-Lang/pmd">★ Star on GitHub</a></li><li><a href="https://github.com/PMD-Lang/pmd-website">github.com/PMD-Lang/pmd-website</a></li></ul></div>\n</div>\n<hr><p class="foot-note">Pmd 1.0.28 — Pmd Language. Benchmark figures were measured on 2026-12-13; see the Benchmarks page. <a href="mailto:thuong@pmdlang.com">thuong@pmdlang.com</a></p>\n</div></footer>'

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

# Critical CSS inlined in <head> (theme vars, header/nav, hero, buttons);
# full stylesheet loads async via preload+onload with <noscript> fallback.
# Cloudflare beacon/email-decode scripts are injected by Cloudflare, not in this repo.
CRITICAL_CSS = ':root{color-scheme:dark;--bg:#090d16;--bg2:#0d1322;--surface:#111827;--surface2:#16203a;--text:#f8fafc;--muted:#94a3b8;--muted2:#64748b;--border:#1e293b;--accent:#38bdf8;--accent2:#7dd3fc;--green:#34d399;--amber:#fbbf24;--red:#f87171;--code-bg:#0b1120;--header-bg:rgba(9,13,22,.92);--accent-soft:rgba(56,189,248,.13);--accent-ring:rgba(56,189,248,.35);--on-accent:#082f49;--shadow:rgba(0,0,0,.35);--shadow-lg:rgba(0,0,0,.55);--radius:12px;--max:1080px;--font:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;--mono:ui-monospace,"SF Mono","Cascadia Code",Menlo,Consolas,"DejaVu Sans Mono",monospace}:root[data-theme="light"]{color-scheme:light;--bg:#f8fafc;--bg2:#eef4f8;--surface:#ffffff;--surface2:#e8eef5;--text:#0f172a;--muted:#475569;--muted2:#64748b;--border:#cbd5e1;--accent:#0369a1;--accent2:#075985;--green:#047857;--amber:#b45309;--red:#b91c1c;--code-bg:#eef2f7;--header-bg:rgba(248,250,252,.92);--accent-soft:rgba(3,105,161,.10);--accent-ring:rgba(3,105,161,.35);--on-accent:#ffffff;--shadow:rgba(15,23,42,.12);--shadow-lg:rgba(15,23,42,.22)}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--text);font-family:var(--font);line-height:1.65;font-size:17px}a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}img{max-width:100%;height:auto}h1,h2,h3,h4{line-height:1.25;margin:1.4em 0 .5em}h1{font-size:2.4rem}p{margin:.7em 0}.wrap{max-width:var(--max);margin:0 auto;padding:0 20px}header.site{position:sticky;top:0;z-index:50;background:var(--header-bg);backdrop-filter:blur(10px);border-bottom:1px solid var(--border);box-shadow:0 6px 24px var(--shadow)}.nav{display:flex;align-items:center;gap:14px;max-width:1340px;margin:0 auto;padding:9px 18px}.nav .brand{display:flex;align-items:center;gap:9px;color:var(--text);font-weight:700;font-size:1.08rem;white-space:nowrap;flex:none}.nav .brand:hover{text-decoration:none}.nav .brand img{width:32px;height:32px;border-radius:8px}.nav .brand small{color:var(--muted);font-weight:400;font-size:.82rem}.nav nav{margin-left:auto;display:flex;gap:1px;flex-wrap:nowrap;align-items:center}.nav nav a{color:var(--muted);padding:6px 8px;border-radius:999px;font-size:14px;line-height:1.2;white-space:nowrap;transition:color .15s,background .15s}.nav nav a:hover{color:var(--text);background:var(--surface);text-decoration:none}.nav nav a.active{color:var(--accent2);background:var(--accent-soft);box-shadow:inset 0 0 0 1px var(--accent-ring);text-decoration:none}.langdrop-btn{border:1px solid var(--border);border-radius:999px;background:var(--surface);color:var(--text);padding:6px 12px;font-size:13.5px;cursor:pointer;white-space:nowrap;font-family:inherit}.langdrop-btn:hover{border-color:var(--accent)}.langdrop-btn .chev{color:var(--muted);font-size:11px}.nav-toggle{display:none;background:var(--surface);border:1px solid var(--border);color:var(--text);border-radius:8px;padding:6px 12px;cursor:pointer;font-size:16px;line-height:1}.hero{padding:64px 0 40px;text-align:left}.hero h1{font-size:2.8rem;margin:.2em 0}.hero .tagline{font-size:1.25rem;color:var(--muted);max-width:760px}.hero .cta{margin-top:24px;display:flex;gap:12px;flex-wrap:wrap}.btn{display:inline-block;background:var(--accent);color:var(--on-accent);font-weight:700;padding:11px 20px;border-radius:10px;border:0;cursor:pointer}.btn:hover{text-decoration:none;filter:brightness(1.1)}.btn.ghost{background:transparent;color:var(--text);border:1px solid var(--border)}.btn.ghost:hover{border-color:var(--accent)}.searchbox input{background:var(--surface);border:1px solid var(--border);color:var(--text);border-radius:999px;padding:7px 12px;font-size:13.5px;width:132px;outline:none;transition:border-color .15s,width .2s}.searchbox input:focus{border-color:var(--accent);width:168px}.skip{position:absolute;left:-9999px}.skip:focus{position:static;background:var(--accent);color:var(--on-accent);padding:8px}@media (max-width:1280px){.nav .brand small{display:none}.searchbox input{width:104px}.searchbox input:focus{width:140px}}@media (max-width:1080px){.nav{flex-wrap:wrap;gap:10px}.nav nav{display:none;width:100%;flex-direction:column;align-items:stretch;order:5;padding:6px 0 10px;border-top:1px solid var(--border)}.nav nav.open{display:flex}.nav nav a{padding:9px 12px;font-size:15px;border-radius:9px}.nav-toggle{display:block;margin-left:auto}}@media (max-width:820px){h1{font-size:1.9rem}.hero h1{font-size:2rem}body{font-size:16px}}html,body{overflow-x:hidden}@media (max-width:820px){h1{font-size:1.9rem}.wrap{padding:0 14px}}.theme-toggle{flex:none;display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;border:1px solid var(--border);border-radius:999px;background:var(--surface);color:var(--text);cursor:pointer;padding:0}.theme-toggle:hover{border-color:var(--accent);color:var(--accent2)}.theme-toggle svg{width:17px;height:17px}.theme-toggle .icon-sun{display:none}:root[data-theme="light"] .theme-toggle .icon-sun{display:block}:root[data-theme="light"] .theme-toggle .icon-moon{display:none}.nav .brand .logo-light{display:none}:root[data-theme="light"] .nav .brand .logo-dark{display:none}:root[data-theme="light"] .nav .brand .logo-light{display:block}@media (max-width:1080px){.nav-toggle{order:2}.theme-toggle{order:4}.nav nav{order:6}}:root{--max:1140px;--radius:16px;--font:Inter,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}body{font-size:16.5px;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}.wrap{max-width:var(--max);margin-inline:auto;padding-inline:24px}.nav{max-width:var(--max);padding-inline:24px}h1{font-size:2.35rem}.duo-body{overflow-x:auto;padding:10px 0;font-family:var(--mono);font-size:13px;line-height:1.5}@media(max-width:820px){.wrap,.nav{padding-inline:16px}h1{font-size:1.85rem}}header.site{box-shadow:0 1px 0 var(--border),0 10px 30px -22px var(--shadow-lg)}.nav{max-width:1440px;padding:10px 20px;gap:16px}.brand{gap:8px}.brand-tile{display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:11px;background:linear-gradient(145deg,var(--surface2),var(--surface));border:1px solid var(--border);box-shadow:inset 0 1px 0 var(--accent-soft)}.brand-tile img{width:30px;height:30px;border-radius:8px}.brand-name{font-size:1.15rem;font-weight:800;letter-spacing:-.02em}.pd-chip{font-family:var(--mono);font-size:12px;font-weight:700;color:var(--on-accent);background:linear-gradient(135deg,#38bdf8,#0284c7);border-radius:7px;padding:2px 7px;line-height:1.5}.ver-pill{text-decoration:none;margin-left:2px;flex:none;display:inline-flex;align-items:center;gap:6px;font-family:var(--mono);font-size:12px;color:var(--muted);border:1px solid var(--border);background:var(--surface);border-radius:999px;padding:4px 10px;white-space:nowrap}.nav nav{margin-left:0;flex:1 1 auto;min-width:0;overflow-x:auto;scrollbar-width:none;background:var(--surface);border:1px solid var(--border);border-radius:999px;padding:4px;gap:2px}.nav nav::-webkit-scrollbar{display:none}.nav nav a{padding:6px 11px;font-size:13.5px;font-weight:550}.nav nav a.active{color:var(--on-accent);background:linear-gradient(135deg,#38bdf8,#0284c7);box-shadow:none;font-weight:700}.nav-actions{display:flex;align-items:center;gap:9px;flex:none;margin-left:auto}.llms-pill{display:inline-flex;align-items:center;gap:7px;font-family:var(--mono);font-size:12.5px;color:var(--accent2);background:var(--accent-soft);border:1px solid var(--accent-ring);border-radius:999px;padding:7px 13px;white-space:nowrap}.llms-pill:hover{text-decoration:none;border-color:var(--accent)}.langdrop-btn{display:inline-flex;align-items:center;gap:7px;padding:7px 13px}.gh-btn{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:14px;color:#fff;background:linear-gradient(135deg,#0ea5e9,#0369a1);border-radius:999px;padding:8px 16px;white-space:nowrap;box-shadow:0 6px 16px -8px var(--accent)}.gh-btn:hover{text-decoration:none;filter:brightness(1.12)}.theme-toggle{width:37px;height:37px}.searchbox input{width:118px;padding:8px 13px}@media(max-width:1180px){.ver-pill{display:none}}@media(max-width:1080px){.nav{flex-wrap:wrap}.nav-toggle{order:2;margin-left:auto;border-radius:999px;padding:8px 14px}.nav-actions{order:3;margin-left:0}.nav nav{order:4;flex-basis:100%;display:none;border-radius:18px;padding:8px;overflow:visible}.nav nav.open{display:flex;flex-direction:column;align-items:stretch}.nav nav a{padding:10px 14px;font-size:15px}.llms-pill{display:none}}@media(max-width:640px){.nav{padding-inline:14px;gap:10px}.pd-chip{display:none}.langdrop-btn{padding:8px 11px}.gh-btn span{display:none}.gh-btn{padding:9px 12px}}.foot-brand .brand{display:inline-flex;align-items:center;gap:8px;color:var(--text);font-weight:700}.foot-brand .brand:hover{text-decoration:none}:root[data-theme="light"] .foot-brand .logo-dark{display:none}:root[data-theme="light"] .foot-brand .logo-light{display:block}.hero2{padding:44px 0 36px}.hero-pills{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:30px}.magic-pill{display:inline-block;max-width:100%;box-sizing:border-box;font-family:var(--mono);font-size:12.5px;line-height:1.5;padding:7px 13px;border:1px solid var(--border);border-radius:999px;background:var(--surface);color:var(--muted);overflow-wrap:break-word}footer.site .foot-magic{max-width:none;margin:0 0 14px}.foot-magic .magic-pill{font-size:11px;padding:6px 11px;text-align:center}.release-pill{margin-left:auto;font-family:var(--mono);font-size:12.5px;font-weight:700;padding:7px 13px;border-radius:999px;background:var(--accent-soft);border:1px solid var(--accent-ring);color:var(--green);display:inline-flex;gap:8px;align-items:center}.hero-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:36px;align-items:start}.hero2 h1{font-size:clamp(2.3rem,5vw,3.6rem);letter-spacing:-.03em;line-height:1.08;margin:0 0 18px}.hero2 .tagline{font-size:1.13rem;max-width:560px}@media(max-width:900px){.hero-grid{grid-template-columns:1fr}.release-pill{margin-left:0}}.nav nav{overflow:visible;flex:none}.nav nav a{padding:6px 9px;font-size:13px}.nav-more{position:relative;display:inline-flex}.nav-more-btn{border:0;background:transparent;color:var(--muted);font:inherit;font-size:13px;font-weight:550;padding:6px 9px;border-radius:999px;cursor:pointer;white-space:nowrap}.nav-more-btn:hover{color:var(--text);background:var(--bg2)}.nav-more-btn.active{color:var(--on-accent);background:linear-gradient(135deg,#38bdf8,#0284c7);font-weight:700}@media(max-width:1500px){.llms-pill{display:none}}@media(max-width:1080px){.nav-more{display:flex;flex-direction:column}.nav-more-btn{text-align:left;padding:10px 14px;font-size:15px}}a.ver-pill:hover{color:var(--accent);border-color:var(--accent)}.cta{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:24px}.home-cta .cta{justify-content:center;margin-top:20px}.btn{border:1px solid transparent;line-height:1.35;text-align:center;transition:filter .15s,border-color .15s,transform .1s}.btn.ghost{border-color:var(--border)}.btn:active{transform:translateY(1px)}a{overflow-wrap:break-word}main>.wrap>h1:first-child,main>.wrap>section:first-child>h1:first-child{margin-top:36px}.home-sec h2,.home-cta h2,.hero2 h1{border-bottom:0;padding-bottom:0}.hero-pills{gap:10px}.nav-actions{flex-wrap:wrap;justify-content:flex-end}img{vertical-align:middle}@media(max-width:640px){.cta{gap:10px}.cta .btn{flex:1 1 auto}.home-cta .cta .btn{flex:1 1 30%}.hero2{padding-top:32px}}@media(max-width:400px){.home-cta .cta .btn{flex-basis:100%}.brand-name{font-size:1.05rem}.nav{gap:8px}.nav-actions{gap:7px}}'
GH_LABELS = {'en':'Pmd on GitHub','vi':'Pmd trên GitHub','zh':'GitHub 上的 Pmd','ja':'GitHub の Pmd','ko':'GitHub의 Pmd','ru':'Pmd на GitHub','de':'Pmd auf GitHub','fr':'Pmd sur GitHub','es':'Pmd en GitHub','pt':'Pmd no GitHub','it':'Pmd su GitHub','nl':'Pmd op GitHub'}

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
<style>{CRITICAL_CSS}</style>
<link rel="preload" href="/assets/style.css?v=20261213e" as="style" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="/assets/style.css?v=20261213e"></noscript>
<script src="/assets/site.js?v=20261213a" defer></script>
{json_ld(lang, slug, title, desc, body)}
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5310660814776195"
     crossorigin="anonymous"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="nav">
<a class="brand" href="{page_url(lang, 'index')}"><span class="brand-tile"><img class="logo-dark" src="/assets/logo.svg?v=20261212d" alt="Pmd logo" width="30" height="30"><img class="logo-light" src="/assets/logo-light.svg?v=20261212d" alt="" aria-hidden="true" width="30" height="30"></span><span class="brand-name">Pmd</span><span class="pd-chip">.pd</span></a><a class="ver-pill" href="https://github.com/PMD-Lang/pmd/releases/tag/v1.0.28"><span class="ver-dot" aria-hidden="true"></span>v1.0.28</a>
<button class="nav-toggle" type="button" aria-label="Menu">☰</button>
<nav aria-label="Main">{nav_html(lang, slug)}</nav>
<div class="nav-actions"><div class="searchbox"><input id="site-search" data-index="/assets/search-{lang}.json" type="search" placeholder="Search…" aria-label="Search"><div class="search-results" id="search-results"></div></div>
<a class="llms-pill" href="/llms-full.txt"><span class="llms-dot" aria-hidden="true"></span>/llms-full.txt</a>
<div class="langdrop"><button class="langdrop-btn" type="button" aria-haspopup="true" aria-expanded="false" aria-label="Language"><svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18M12 3a15 15 0 0 0 0 18"/></svg><span class="lang-name">{lang_current(lang)}</span> <span class="chev" aria-hidden="true">▾</span></button><div class="langdrop-menu" role="menu">{lang_options(lang, slug)}</div></div><button class="theme-toggle" type="button" aria-label="Toggle light/dark theme" title="Toggle light/dark theme" aria-pressed="false"><svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>
<a class="gh-btn" href="https://github.com/PMD-Lang/pmd" aria-label="{GH_LABELS.get(lang, 'Pmd on GitHub')}"><svg viewBox="0 0 16 16" width="17" height="17" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg><span>GitHub</span></a></div>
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
