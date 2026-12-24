"""2026-12-02. Ahrefs Web Analytics, asked for by the owner: its script tag on every page, and the privacy page saying so.

What the script does, read on Dec 2, 2026 in https://analytics.ahrefs.com/analytics.js and on ahrefs.com/web-analytics:
- on each page view it posts to https://analytics.ahrefs.com/api/event (errors go to /api/error): the page's address and
  title, the referrer, the browser's languages, the screen size and pixel ratio, and the site's data-key;
- it sets no cookies and uses no browser storage (no document.cookie, localStorage or sessionStorage in the script);
- it sends nothing on localhost or from automated browsers (navigator.webdriver), so check_all's browser checks send nothing;
- Ahrefs calls it "cookie-free", with "No IP addresses stored with analytics data".
security.py allows https://analytics.ahrefs.com in script-src and connect-src. The data-key is public by design: it sits in
every page's HTML, like the IndexNow key.

Two steps, both idempotent:
    python3 scripts/analytics29.py text   # privacy page and About changelog; run before og17/site16/agent17 (they read pages)
    python3 scripts/analytics29.py tag    # the tag on every page, just before </head>; run after site16 and agent17, before
                                          # sitemap16 (a page without dateModified gets today's lastmod once its file changes)
The tag is removed and put back each time, so it stays last in <head> whatever earlier scripts did there.
"""
import glob, re, sys

TAG = '<script src="https://analytics.ahrefs.com/analytics.js" data-key="8emwxZxCWT//O4L8q35m/w" async></script>'
TAG_RE = re.compile(r'<script src="https://analytics\.ahrefs\.com/analytics\.js"[^>]*></script>')
SKIP = {"googlefec91e27bb84e108.html", "google0a02c9b49f3e4aad.html"}   # Search Console verification file, left byte for byte (as in security.py)

LINK = 'rel="noopener" class="font-medium text-indigo-600 underline"'
WHAT = ("Very little. StackCostMatrix is a static informational website. There are no accounts, forms or sign-ups, and we don&#39;t "
        "collect names, email addresses or payment details. The cost calculator and the integration finder run entirely in your browser, "
        "so the numbers you enter never leave your device. The only thing recorded is a count of page visits, described in section 2.")
COOKIES = ("We count page visits with Ahrefs Web Analytics, to see which pages people read and which sites send them here. Ahrefs "
           "describes it as cookie-free, with &ldquo;No IP addresses stored with analytics data&rdquo; (see "
           f'<a href="https://ahrefs.com/web-analytics" {LINK}>Ahrefs Web Analytics</a>). Its script sets no cookies and stores nothing '
           "in your browser. When a page loads, it sends Ahrefs the page&#39;s address and title, the address of the page that linked to "
           "it, your browser&#39;s language settings and your screen size; like any request your browser makes, that request also carries "
           "your IP address and browser details. We don&#39;t use advertising or any other tracking. Because nothing is stored on your "
           "device, there&#39;s no cookie banner. A content blocker that blocks analytics.ahrefs.com stops the count for your visits.")
SECTION = r'(<h2 class="text-lg font-bold text-slate-900">{}</h2> <p class="mt-2">\n)(.*?)(\n</p>)'
ABOUT_UL = '<ul class="mt-4 space-y-3 text-sm leading-relaxed text-slate-600"> '
LI = '<li><strong class="text-slate-800">'
ENTRY = (LI + 'Dec 2, 2026 — Visits are now counted with Ahrefs Web Analytics.</strong> Its script sets no cookies and stores nothing '
         'in your browser; the <a href="/privacy/" class="font-medium text-indigo-600 hover:underline">privacy policy</a> says what it '
         'sends.</li> ')
MARK, BEFORE = "Dec 2, 2026 — Visits are now counted with Ahrefs Web Analytics.", "Dec 2, 2026 — Prices re-checked again, no changes."

def text():
    f = "privacy/index.html"; s0 = s = open(f, encoding="utf-8").read()
    for head, body in (("1. What we collect", WHAT), ("2. Cookies &amp; analytics", COOKIES)):
        s, k = re.subn(SECTION.format(re.escape(head)), lambda m: m.group(1) + body + m.group(3), s, count=1, flags=re.S)
        assert k == 1, f"privacy: section {head!r} not found"
    s = s.replace("Last updated: November 8, 2026", "Last updated: December 2, 2026")
    assert "Last updated: December 2, 2026" in s
    n = s != s0
    if n: open(f, "w", encoding="utf-8").write(s)
    f = "about/index.html"; s0 = s = open(f, encoding="utf-8").read()
    i = s.find(MARK)
    if i >= 0:   # already there: refresh it, so a corrected text replaces the old one
        a = s.rfind(LI, 0, i); b = s.index("</li> ", i) + len("</li> "); s = s[:a] + ENTRY + s[b:]
    else:
        a = ABOUT_UL + LI + BEFORE; assert s.count(a) == 1, "about: changelog anchor not found once"
        s = s.replace(a, ABOUT_UL + ENTRY + LI + BEFORE, 1)
    if s != s0: open(f, "w", encoding="utf-8").write(s); n += 1
    print("analytics29 text: files changed", int(n))

def tag():
    n = 0
    for f in sorted(set(glob.glob("*.html") + glob.glob("*/index.html") + glob.glob("*/*/index.html"))):
        if f in SKIP or f.startswith(("go/", "site/", "scripts/", "agent_scripts/")): continue
        s0 = open(f, encoding="utf-8").read()
        assert s0.count("</head>") == 1, f"{f}: </head> not found once"
        s = TAG_RE.sub("", s0).replace("</head>", TAG + "</head>", 1)
        if s != s0: open(f, "w", encoding="utf-8").write(s); n += 1
    print("analytics29 tag: pages changed", n)

if __name__ == "__main__":
    {"text": text, "tag": tag}[sys.argv[1]]()
