"""2026-12-19, idempotent: dates and open-data sync for the how-to-connect pilot (pairdata32.py).

pairfix.py renders the article sections and corrected requirements; prices27.py keeps each page's
requirement/setup dates from its byline. This step moves the pilot pages' requirement and setup
dates to Dec 19, 2026 (the day the vendor docs were re-read), drops the resolved "Mailchimp plan
unconfirmed" flag, mirrors the corrected minimum plans, sync direction and sources into
data/integration-pairs.json, and logs the change on the About page. Runs right after prices27.py,
so hubs.py, research.py and agent17.py read the new lines on the first pass.
"""
import html, json, re, sys
sys.path.insert(0, "scripts")
from model import compute
from pairdata32 import COPY32

BY_RE = re.compile(r"<span>((?:Integration requirements|Prices checked)[^<]*)</span>")
LC_RE = re.compile(r"Requirements checked: [^<;]*; prices: ([^<·]*?)(?= \(exceptions| · Sources|</p>)")
n = 0
bylines = {}
for pair in COPY32:
    path = f"stack/{pair}/index.html"
    s = open(path, encoding="utf-8").read(); s0 = s
    m = BY_RE.search(s); assert m, pair
    old = m.group(1)
    prices = re.search(r"Prices checked · ([^·(]+(?:\([^)]*\))?)", old)
    assert prices, (pair, old)
    by = ("Integration requirements checked against official vendor docs · Dec 19, 2026"
          f" · Prices checked · {prices.group(1).strip()} · Setup steps: Dec 19, 2026")
    s = s[:m.start(1)] + by + s[m.end(1):]
    s, k = LC_RE.subn(lambda mm: f"Requirements checked: Dec 19, 2026; prices: {mm.group(1)}", s)
    if k == 0:   # prices never re-read for this pair: the line still says "Last checked: <date>"
        price_date = re.search(r"Prices checked · ([^·(]+)", old).group(1).strip()
        s, k = re.subn(r"Last checked: [^<·(]*", f"Requirements checked: Dec 19, 2026; prices: {price_date} ", s)
    assert k == 2, (pair, k)
    bylines[pair] = html.unescape(by)
    if s != s0:
        open(path, "w", encoding="utf-8").write(s); n += 1

# Open data: minimum plans, sync direction, sources and dates follow the pages.
f = "data/integration-pairs.json"; s0 = open(f, encoding="utf-8").read(); D = json.loads(s0)
for p in D["pairs"]:
    pair = p["pair"]
    if pair not in COPY32:
        continue
    s = open(f"stack/{pair}/index.html", encoding="utf-8").read()
    d = json.loads(re.search(r'id="calc-data">(.*?)</script>', s, re.S).group(1))
    p["minimum_plans"] = {t["name"]: t["required"] for t in d["tools"]}
    p["sync_direction"] = html.unescape(
        re.search(r'Data sync direction</td> <td class="px-4 py-3" colspan="2">(.*?)</td>', s, re.S).group(1).strip())
    p["sources"] = [{"title": t, "url": u} for t, u in COPY32[pair]["sources"]]
    p["verification"] = bylines[pair]
    p["last_reviewed"] = p["date_modified"] = "2026-12-19"
    total = compute(d)["N"]
    p["ten_seat_monthly_cost_usd"] = int(total) if float(total).is_integer() else round(total, 2)
s = json.dumps(D, indent=1, ensure_ascii=False)
if s != s0:
    open(f, "w", encoding="utf-8").write(s); n += 1

# About changelog, newest first.
ABOUT_UL = '<ul class="mt-4 space-y-3 text-sm leading-relaxed text-slate-600"> '
LI = '<li><strong class="text-slate-800">'
s = open("about/index.html", encoding="utf-8").read()
if "How-to-connect guides for the 20 most-read integrations." not in s:
    anchor = ABOUT_UL + LI + "Dec 19, 2026 — Calculator now opens on the hidden cost."
    assert s.count(anchor) == 1, "about changelog anchor"
    entry = (LI + "Dec 19, 2026 — How-to-connect guides for the 20 most-read integrations.</strong> "
             "Each of those pair pages now opens with a verified how-to-connect guide: quick answer, numbered setup steps, "
             "what syncs and its limits, then the cost. Re-reading the vendor docs corrected five requirements: "
             "Asana + Notion database sync needs Notion Business, not Plus ($254.90 → $374.90 a month for 10 seats); "
             "Pipedrive + Mailchimp now runs through Outfunnel by Pipedrive on Growth or above, not Lite ($140 → $390); "
             "ActiveCampaign + Calendly needs ActiveCampaign Plus, not Starter ($135 → $169); "
             "HubSpot + Mailchimp Campaign Sync is eligible on Mailchimp Free, not Standard ($20 → $0); "
             "and Slack + Notion is two-way, not one-way. The Integration Tax headline moved from 53 of 90 integrations "
             "hiding a cost (28 forced upgrades, 37 free) to 54 of 90 (29 forced upgrades, 36 free).</li> ")
    s = s.replace(anchor, ABOUT_UL + entry + LI + "Dec 19, 2026 — Calculator now opens on the hidden cost.", 1)
    open("about/index.html", "w", encoding="utf-8").write(s); n += 1

print("polish32: files changed:", n)
