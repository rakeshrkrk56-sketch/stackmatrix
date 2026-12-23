"""2026-12-23, idempotent: TechArticle schema on the 90 pair pages + terms meta.

Site-audit fix: pair pages carried WebPage+FAQPage+Breadcrumb only, so the audit
flagged "Article schema missing" (90) and a rich-results error from the nested
SoftwareApplication in WebPage.about (Google expects rating/review there; we do
not invent ratings). Now: about entries become generic Thing (name+url kept),
lastReviewed follows each page's dateModified (the article check date, not the
stale 2026-11-03), and a TechArticle block mirrors the WebPage fields. Terms
meta description was 65 chars; lengthened. Runs before polish38.py so the
Twitter tags mirror the new terms description.
"""
import glob, json, re

LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
n = 0
for f in sorted(glob.glob("stack/*/index.html")):
    s = open(f, encoding="utf-8").read(); s0 = s
    blocks = []
    for m in LD.finditer(s):
        try:
            blocks.append((m, json.loads(m.group(1))))
        except json.JSONDecodeError:
            pass
    web = next((b for _, b in blocks if b.get("@type") == "WebPage"), None)
    assert web, f
    web["about"] = [{"@type": "Thing", "name": a["name"], "url": a["url"]}
                    for a in web.get("about", [])]
    web["lastReviewed"] = web["dateModified"]
    article = {
        "@context": "https://schema.org", "@type": "TechArticle",
        "headline": web["name"], "description": web["description"],
        "url": web["url"], "inLanguage": "en",
        "dateModified": web["dateModified"],
        "author": {"@type": "Person", "@id": "https://stackcostmatrix.com/about/#editor",
                   "name": "Rakesh Kumar", "url": "https://stackcostmatrix.com/about/#editor"},
        "publisher": web["publisher"],
        "image": web["primaryImageOfPage"],
        "mainEntityOfPage": {"@id": web["@id"]},
        "about": web["about"],
    }
    # Rebuild the JSON-LD run: WebPage (updated), TechArticle, then the rest unchanged.
    kept = [json.dumps(b, separators=(",", ":"), ensure_ascii=False)
            for _, b in blocks if b.get("@type") not in ("WebPage", "TechArticle")]
    new_ld = "".join(
        '<script type="application/ld+json">' + x + "</script>"
        for x in [json.dumps(web, separators=(",", ":"), ensure_ascii=False),
                  json.dumps(article, separators=(",", ":"), ensure_ascii=False)] + kept)
    s = LD.sub("", s)
    # Insert where the first block was: right before </head> is not guaranteed;
    # anchor on the canonical link instead, which every pair page carries.
    s, cnt = re.subn(r'(<link rel="canonical"[^>]*>)', lambda m: m.group(1) + new_ld, s, count=1)
    assert cnt == 1, f
    if s != s0:
        open(f, "w", encoding="utf-8").write(s); n += 1

terms = "terms/index.html"
s = open(terms, encoding="utf-8").read(); s0 = s
s = s.replace("StackCostMatrix terms of service and pricing accuracy disclaimer.",
              "StackCostMatrix terms of service: how the integration cost data may be used, "
              "pricing accuracy limits, affiliate disclosure, and liability terms.")
if s != s0:
    open(terms, "w", encoding="utf-8").write(s); n += 1

print("polish39: files changed:", n)
