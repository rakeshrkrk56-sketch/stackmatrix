"""2026-12-22, idempotent: complete the Twitter card and add theme-color sitewide.

Every page carried only twitter:card; twitter:title/description/image now mirror the
page's og:title/og:description/og:image (kept in sync on every build, so a later title
or image change cannot leave a stale Twitter tag). theme-color uses the site's indigo
(--color-indigo-600 in ui13.py). Runs after site16.py, which finalises the og tags.
"""
import glob, re

THEME = '<meta name="theme-color" content="#16223f">'
CARD = '<meta name="twitter:card" content="summary_large_image">'
n = 0
for f in sorted(glob.glob("**/*.html", recursive=True)):
    if f.startswith("go/"):
        continue
    s = open(f, encoding="utf-8").read(); s0 = s
    if 'name="viewport"' in s and "theme-color" not in s:
        s = re.sub(r'(<meta name="viewport"[^>]*>)', r"\1" + THEME, s, count=1)
    og = {k: re.search(r'<meta property="og:' + k + r'" content="([^"]*)"', s) for k in ("title", "description", "image")}
    if CARD in s and all(og.values()):
        tags = CARD + "".join(f'<meta name="twitter:{k}" content="{og[k].group(1)}">' for k in ("title", "description", "image"))
        s = re.sub(r'<meta name="twitter:(?:card|title|description|image)"[^>]*>', "", s)
        s = re.sub(r'(<meta property="og:image:alt"[^>]*>)', lambda m: m.group(1) + tags, s, count=1)
        if tags not in s:   # no og:image:alt on this page; put the card after og:image
            s = re.sub(r'(<meta property="og:image"[^>]*>)', lambda m: m.group(1) + tags, s, count=1)
        assert tags in s, f
    if s != s0:
        open(f, "w", encoding="utf-8").write(s); n += 1

print("polish38: files changed:", n)
