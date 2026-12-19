"""2026-12-19, idempotent: open-data sync + changelog for the versus-cost pilot price fixes.

pairfix.py renders the corrected QuickBooks (pairdata14) and Salesforce (pairdata33) tier prices
into the pair pages; this step mirrors those plan prices into data/integration-pairs.json (adding
QuickBooks Advanced), recomputes the 10-seat totals of every QuickBooks/Salesforce pair from the
pages' own calculator data, and logs the versus pages + price fixes on the About page.
Runs right after polish32.py, before hubs.py/research.py/agent17.py read the data.
"""
import copy, json, re, sys
sys.path.insert(0, "scripts")
from model import compute

n = 0
f = "data/integration-pairs.json"; s0 = open(f, encoding="utf-8").read(); D = json.loads(s0)
qb = D["tools"]["quickbooks"]["plans"]
qb["Essentials"]["monthly_base_usd"] = 85
qb["Plus"]["monthly_base_usd"] = 140
if "Advanced" not in qb:
    qb["Advanced"] = copy.deepcopy(qb["Plus"]); qb["Advanced"]["monthly_base_usd"] = 340
sf = D["tools"]["salesforce"]["plans"]
sf["Enterprise"]["monthly_per_seat_usd"] = 195
sf["Unlimited"]["monthly_per_seat_usd"] = 395
for p in D["pairs"]:
    if "quickbooks" not in p["pair"] and "salesforce" not in p["pair"]:
        continue
    s = open(f"stack/{p['pair']}/index.html", encoding="utf-8").read()
    d = json.loads(re.search(r'id="calc-data">(.*?)</script>', s, re.S).group(1))
    total = compute(d)["N"]
    p["ten_seat_monthly_cost_usd"] = int(total) if float(total).is_integer() else round(total, 2)
s = json.dumps(D, indent=1, ensure_ascii=False)
if s != s0:
    open(f, "w", encoding="utf-8").write(s); n += 1

# About changelog, newest first.
ABOUT_UL = '<ul class="mt-4 space-y-3 text-sm leading-relaxed text-slate-600"> '
LI = '<li><strong class="text-slate-800">'
s = open("about/index.html", encoding="utf-8").read()
if "Versus-cost pages: choosing one tool instead of connecting both." not in s:
    anchor = ABOUT_UL + LI + "Dec 19, 2026 — How-to-connect guides"
    assert s.count(anchor) == 1, "about changelog anchor"
    entry = (LI + "Dec 19, 2026 — Versus-cost pages: choosing one tool instead of connecting both.</strong> "
             "Four new pages price the choice itself at 5, 10 and 25 seats: HubSpot vs Salesforce, Asana vs Monday.com, "
             "QuickBooks vs Xero and ClickUp vs Monday.com, with the hidden costs (API add-ons, seat buckets, automation "
             "caps, user-count cliffs) that decide each one. Verifying their prices on the vendors' own pages corrected "
             "two stale price lists: QuickBooks Essentials is $85 a month, not $75, and Plus is $140, not $115 "
             "(Advanced $340 added); Salesforce Enterprise (now sold as Core) is $195/user/month, not $165, and "
             "Unlimited (now Advanced) is $395, not $330, which moves Salesforce + Slack to $2,037.50 a month for 10 seats.</li> ")
    s = s.replace(anchor, ABOUT_UL + entry + LI + "Dec 19, 2026 — How-to-connect guides", 1)
    open("about/index.html", "w", encoding="utf-8").write(s); n += 1

print("polish33: files changed:", n)
