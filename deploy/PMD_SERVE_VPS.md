# Serving pmdlang.com with Pmd Web (prepared, traffic not switched)

Verified locally with pmd 1.0.7 `pmd serve . --port 18099` on this repo:
`/`, `/vi/`, `/isa/`, CSS/JS assets, `/llms.txt`, `/llms-full.txt`,
`/sitemap.xml`, `/robots.txt`, `/health`, `/metrics` all 200; gzip works;
unknown paths return the site 404 page; path traversal is blocked.

Known limit: `/.well-known/mcp.json` returns 403 (dotfile paths are
blocked), so keep that file served by LiteSpeed, or fix the dotfile rule
in Pmd Web before switching all traffic. Cache-Control is `no-cache`.

Plan (do not run without an explicit decision to switch traffic):
1. Install the musl-static pmd 1.0.14 binary at `/home/pmdlang.com/pmd`.
2. Install `pmd-website.service.example` as a systemd unit (port 18080,
   localhost only, user pmdla3003, read-only docroot).
3. Reverse-proxy only the pmdlang.com vhost to 127.0.0.1:18080, keeping
   `/.well-known/` on LiteSpeed; back up the vhost config first and keep
   a one-step rollback. Do not touch CyberPanel or other sites.
