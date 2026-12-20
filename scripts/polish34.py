"""2026-12-20, idempotent: dates and open-data sync for how-to-connect batch 2 (pairdata34.py).

pairfix.py renders the article sections and corrected requirements; prices27.py keeps each page's
requirement/setup dates from its byline. This step moves the batch-2 pages' requirement and setup
dates to Dec 19, 2026 (the day the vendor docs were re-read), mirrors the corrected minimum plans, sync direction and sources into
data/integration-pairs.json, and logs the change on the About page. Runs right after polish33.py,
so hubs.py, research.py and agent17.py read the new lines on the first pass.
"""
import html, json, re, sys
sys.path.insert(0, "scripts")
from model import compute
from pairdata34 import COPY34

BY_RE = re.compile(r"<span>((?:Integration requirements|Prices checked)[^<]*)</span>")
LC_RE = re.compile(r"Requirements checked: [^<;]*; prices: ([^<·]*?)(?= \(exceptions| · Sources|</p>)")
n = 0
bylines = {}
for pair in COPY34:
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
ic = D["tools"]["intercom"]["plans"]["Essential"]
ic["monthly_per_seat_usd"] = 29
if "annual_per_seat_usd" in ic: ic["annual_per_seat_usd"] = 19
for p in D["pairs"]:
    pair = p["pair"]
    if pair not in COPY34:
        continue
    s = open(f"stack/{pair}/index.html", encoding="utf-8").read()
    d = json.loads(re.search(r'id="calc-data">(.*?)</script>', s, re.S).group(1))
    p["minimum_plans"] = {t["name"]: t["required"] for t in d["tools"]}
    p["sync_direction"] = html.unescape(
        re.search(r'Data sync direction</td> <td class="px-4 py-3" colspan="2">(.*?)</td>', s, re.S).group(1).strip())
    p["sources"] = [{"title": t, "url": u} for t, u in COPY34[pair]["sources"]]
    p["verification"] = bylines[pair]
    p["last_reviewed"] = p["date_modified"] = "2026-12-19"
    total = compute(d)["N"]
    p["ten_seat_monthly_cost_usd"] = int(total) if float(total).is_integer() else round(total, 2)
for p in D["pairs"]:   # Intercom Essential repricing moves every Intercom pair total
    if "intercom" not in p["pair"] or p["pair"] in COPY34:
        continue
    s_ = open(f"stack/{p['pair']}/index.html", encoding="utf-8").read()
    d_ = json.loads(re.search(r'id="calc-data">(.*?)</script>', s_, re.S).group(1))
    total_ = compute(d_)["N"]
    p["ten_seat_monthly_cost_usd"] = int(total_) if float(total_).is_integer() else round(total_, 2)
s = json.dumps(D, indent=1, ensure_ascii=False)
if s != s0:
    open(f, "w", encoding="utf-8").write(s); n += 1

# About changelog, newest first.
ABOUT_UL = '<ul class="mt-4 space-y-3 text-sm leading-relaxed text-slate-600"> '
LI = '<li><strong class="text-slate-800">'
s = open("about/index.html", encoding="utf-8").read()
if "How-to-connect guides for the next 20 integrations." not in s:
    anchor = ABOUT_UL + LI + "Dec 19, 2026 \u2014 Versus-cost pages"
    assert s.count(anchor) == 1, "about changelog anchor"
    entry = (LI + "Dec 20, 2026 \u2014 How-to-connect guides for the next 20 integrations.</strong> "
             "The next 20 pair pages by readership now open with the same verified how-to-connect guide as the first 20. "
             "Re-reading the vendor docs corrected several routes: Pipedrive + Calendly syncs natively through Outfunnel by Pipedrive, "
             "so no Make fee is needed ($270.59 \u2192 $260 a month for 10 seats); Salesforce + Mailchimp's native app is legacy-only, so new "
             "setups are modelled through Beaufort 12 from $25 a month ($1,270 \u2192 $1,295); Pipedrive + Xero runs through the Cloudify "
             "Marketplace app ($177.59 \u2192 $193.59); Intercom Essential is $29 a seat, not $39, so Slack + Intercom and Intercom + HubSpot "
             "drop from $390 to $290; HubSpot + Airtable's $200 total does not include the paid Data Hub Starter subscription its sync needs "
             "to activate; and the Monday + QuickBooks and ClickUp + Salesforce pages now disclose their native routes alongside the cheaper "
             "Make model.</li> ")
    s = s.replace(anchor, ABOUT_UL + entry + LI + "Dec 19, 2026 \u2014 Versus-cost pages", 1)
    open("about/index.html", "w", encoding="utf-8").write(s); n += 1

print("polish34: files changed:", n)
