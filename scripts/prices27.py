"""Writes the latest price-check date (pricecheck.py) wherever the pair pages and the open data state it, and the About and
homepage lines that sum it up, with a dated changelog entry for each check (first written for the Nov 28, 2026 check).
Idempotent: the dates it keeps (integration requirements, setup steps, a plan still unconfirmed) are read back from each
page's own byline, the summary sentences are matched by pattern (so any earlier version is replaced), and changelog
entries are inserted once.

A pair page says when it was checked in two places: the byline under the heading and the line before its sources
("Requirements checked: ...; prices: ..."). Both get the new price date, followed by the prices that keep an older one.
data/integration-pairs.json gets each page's byline as its 'verification' field and the 10-seat total its calculator shows,
so they can't drift apart, and the plan prices in TIERS (Zendesk at its annual-billing rates since Nov 28).
Runs right after pairfix.py apply, so hubs.py, research.py and agent17.py read the new lines on the first pass, and
before site16.py, which reads the newest changelog date:   python3 scripts/prices27.py
"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pricecheck import DATE, TXT, TOOLS_REREAD, PAIRS, OLDER, PARTLY, MAKE, TIERS, exceptions, reread
from model import compute

D_RE = r"(?:Oct|Nov|Dec) \d{1,2}, 2026"
BY_RE = re.compile(r"<span>((?:Integration requirements|Prices checked)[^<]*)</span>")
LC_RE = re.compile(r"(?:Prices last checked|Last checked|Requirements checked): [^<·]*?(?= · Sources linked below\.|\s*</p>)")
assert not re.search(r"[&<>'\"]", "".join(list(OLDER.values()) + list(PARTLY.values()) + [MAKE]))   # written unescaped

def read(f): return open(f, encoding="utf-8").read()

def save(f, s, s0):
    if s == s0: return 0
    open(f, "w", encoding="utf-8").write(s); return 1

SHORT = TXT.rsplit(",", 1)[0]   # "Dec 2"

def resub(s, pattern, new, where):
    """Replace the one sentence that matches pattern (an earlier version or the current one) with the new text."""
    assert len(re.findall(pattern, s)) == 1, f"{where}: expected one sentence to match"
    s = re.sub(pattern, lambda _: new, s, count=1)
    assert s.count(new) == 1, f"{where}: new text not found once"
    return s

def lines(old, tools, mw):
    """The byline and the 'checked' line of a page whose prices were read again on DATE."""
    req = re.search(r"· (" + D_RE + ")", old).group(1)
    unc = re.search(r"\(([^()]*unconfirmed)\)", old)
    setup = re.search(r"[Ss]etup steps: (" + D_RE + ")", old)
    ex = exceptions(tools, mw)
    by = f"Integration requirements checked · {req} ({unc.group(1)})" if unc else f"Integration requirements checked against official vendor docs · {req}"
    by += f" · Prices checked · {TXT}" + (f" ({'; '.join(ex)})" if ex else "") + (f" · Setup steps: {setup.group(1)}" if setup else "")
    return by, f"Requirements checked: {req}; prices: {TXT}" + (" (exceptions listed at the top)" if ex else "")

def pair_pages():
    ver, changed, n, tot = {}, set(), 0, {}
    for f in sorted(glob.glob("stack/*/index.html")):
        pair = f.split("/")[1]; s0 = s = read(f)
        d = json.loads(re.search(r'id="calc-data">(.*?)</script>', s, re.S).group(1)); tools = [t["slug"] for t in d["tools"]]
        tot[pair] = compute(d)["N"]
        m = BY_RE.search(s); assert m and len(BY_RE.findall(s)) == 1, f"{pair}: byline not found once"
        if reread(pair, tools, d["middleware"]):
            by, line = lines(m.group(1), tools, d["middleware"])
            s = s[:m.start(1)] + by + s[m.end(1):]
            s, k = LC_RE.subn(lambda _: line, s); assert k == 2, f"{pair}: {k} 'checked' lines, expected 2"
            changed.add(pair)
        ver[pair] = html.unescape(BY_RE.search(s).group(1))
        n += save(f, s, s0)
    assert set(PAIRS) <= set(ver), "a page listed in PAIRS is missing"
    return ver, changed, n, tot

NOTE_START = "Modeled assumptions:"
NOTE = ("Modeled assumptions: HubSpot Professional and Enterprise are Smart CRM Professional and Enterprise, the cheapest subscriptions "
        "at each level (any Professional Hub unlocks the integrations that need Professional, per HubSpot's knowledge base on 2026-11-05; "
        f"prices checked {DATE}); ActiveCampaign, Pipedrive and Zendesk list annual-billing rates only (Zendesk since 2026-11-28, when "
        f"its pricing page showed no monthly prices). Prices were re-checked on the vendors' pricing pages on {DATE} and none had "
        "changed, except these, which keep their earlier dates: Salesforce (last verified 2026-10-17), QuickBooks Online (2026-11-04), "
        "Zendesk Suite Growth (2026-11-03; not on Zendesk's pricing page), Pipedrive (from an indexed copy of its pricing page) and Make "
        "Core's monthly price (from third-party reviews).")

def dataset(ver, changed, tot):
    f = "data/integration-pairs.json"; s0 = read(f); D = json.loads(s0)
    i = [k for k, x in enumerate(D["notes"]) if x.startswith(NOTE_START)]; assert len(i) == 1, "modelled-assumptions note not found once"
    D["notes"][i[0]] = NOTE
    for slug, rows in TIERS.items():   # the plan prices the calculators now use
        plans = D["tools"][slug]["plans"]
        for name, base, seat, ann in rows:
            pl = plans[name]; pl["monthly_base_usd"], pl["monthly_per_seat_usd"] = base, seat
            if ann is None: pl.pop("annual_billing_per_seat_usd_per_month", None)
            else: pl["annual_billing_per_seat_usd_per_month"] = ann
    for p in D["pairs"]:
        p["verification"] = ver[p["pair"]]
        if p["pair"] in changed: p["last_reviewed"] = p["date_modified"] = DATE
        n = tot[p["pair"]]   # the 10-seat total the page's calculator shows
        if abs(p["ten_seat_monthly_cost_usd"] - n) > 0.005: p["ten_seat_monthly_cost_usd"] = int(n) if float(n).is_integer() else round(n, 2)
    return save(f, json.dumps(D, indent=1, ensure_ascii=False), s0)

# ---------- About page and homepage ----------
UL_A = '<ul class="mt-4 space-y-3 text-sm leading-relaxed text-slate-600"> '
UL_H = '<ul class="mt-5 space-y-3 text-sm leading-relaxed text-slate-600"> '
LI = '<li><strong class="text-slate-800">'
ABOUT_RE = r"Pricing pages for \d+ of the 20 tools below were re-checked (?:between|on) <strong>[^<]+</strong>.*?last audited in <strong>October 2026</strong>\."
ABOUT_NEW = (f"Pricing pages for {TOOLS_REREAD} of the 20 tools below were re-checked on <strong>{TXT}</strong>, and no price had changed. "
             "Zendesk is priced at its annual-billing rates, the only prices its pricing page shows, as ActiveCampaign and Pipedrive are. "
             f"The pricing pages of Salesforce, Pipedrive, QuickBooks Online and Make couldn&#39;t be read on {SHORT}, so their prices keep "
             "the dates in the table below. API documentation was last audited in <strong>October 2026</strong>.")
INTRO_RE = r"Last audited: <strong>pricing [^<]*</strong>"
INTRO_NEW = f"Last audited: <strong>pricing {TXT} for {TOOLS_REREAD} tools; other prices and API docs Oct to Nov 2026</strong>"
CELL = {"HubSpot": f"Pricing {TXT} (all plans) · API docs Oct 2026",
        "Zendesk": f"Pricing {TXT} (annual-billing rates) · API docs Oct 2026"}
CELL.update({t: f"Pricing {TXT} · API docs Oct 2026" for t in ("Monday.com", "ClickUp", "Asana", "Slack", "Stripe", "ActiveCampaign",
             "Mailchimp", "Freshdesk", "Intercom", "Notion", "Airtable", "Zapier", "Xero", "Calendly")})
ROW_RE = re.compile(r'(<td class="px-4 py-3 font-medium">)([^<]+)(</td>(?:(?!</tr>).)*?<td class="px-4 py-3 text-slate-500">)([^<]*)(</td> </tr>)', re.S)
HOME_RE = r"Pricing pages for \d+ of 20 tools were re-checked on <strong>[^<]+</strong>.*?because their pricing pages block automated checks\."
HOME_NEW = (f"Pricing pages for {TOOLS_REREAD} of 20 tools were re-checked on <strong>{TXT}</strong>, with no price changes; Zendesk is priced at "
            "its annual-billing rates, the only ones its page shows. Salesforce prices were last checked in October 2026 and QuickBooks Online "
            "prices on Nov 4; Pipedrive and Make prices come from an indexed copy and third-party reviews because their pricing pages block "
            "automated checks.")

def entries():
    about = (LI + 'Nov 28, 2026 — Prices re-checked, no changes.</strong> The pricing pages of 15 of the 20 tools were read again: HubSpot '
             '(Smart CRM, all six Professional Hubs and the seat prices in its product catalog), Calendly, Notion, Airtable, Zapier, Intercom, '
             'Freshdesk, monday.com, ClickUp, Asana, Slack, Stripe, ActiveCampaign, Mailchimp and Xero, and the Data Mapper connector for '
             'Mailchimp. No price had changed, so only the dates moved: 87 integration pages, the cost pages of 14 tools, the HubSpot '
             'Professional guide and the Integration Tax report now say prices were checked on Nov 28, 2026. Zendesk&#39;s pricing page now shows '
             'annual-billing prices only; those match, and its monthly prices keep their Nov 3 date. The pricing pages of Salesforce, Pipedrive, '
             'QuickBooks Online and Make couldn&#39;t be read, so their prices keep their earlier dates, and so do the three integration pages '
             'that use only those tools. Plan requirements weren&#39;t re-checked, so their dates stay as they were.</li> ')
    home = (LI + 'Nov 28, 2026</strong> — Prices re-checked on the vendors&#39; own pages for 15 of 20 tools: none had changed, so only the '
            'checked dates moved. Salesforce, Pipedrive, QuickBooks Online, Make and Zendesk&#39;s monthly prices keep their earlier dates.</li> ')
    return about, home

# the same day, the owner's decision: Zendesk at its annual-billing rates (pairdata27.TIERS27); written out as a dated record
ZEN_A = (LI + 'Nov 28, 2026 — Zendesk priced at its annual-billing rates.</strong> Zendesk&#39;s pricing page shows only annual-billing '
         'prices, so the 11 Zendesk integrations now use them, as the ActiveCampaign and Pipedrive integrations do: Suite Team is $55 per '
         'agent a month, billed yearly, instead of the $69 monthly price read on Nov 3. Each of those integrations now costs $140 a month '
         'less for 10 people. Hidden costs don&#39;t change, because Suite Team is still Zendesk&#39;s cheapest plan with API access.</li> ')
ZEN_H = (LI + 'Nov 28, 2026</strong> — The 11 Zendesk integrations now use Zendesk&#39;s annual-billing rates, the only prices its pricing '
         'page shows: each costs $140 a month less for 10 people. Hidden costs are unchanged.</li> ')

# Dec 2, 2026: the second price check (pairdata28.py); written out as a dated record
DEC2_A = (LI + 'Dec 2, 2026 — Prices re-checked again, no changes.</strong> The pricing pages of 16 of the 20 tools were read again: '
          'HubSpot (Smart CRM, all six Professional Hubs and the seat prices in its product catalog), Calendly, Notion, Airtable, Zapier, '
          'Intercom, Freshdesk, monday.com, ClickUp, Asana, Slack, Stripe, ActiveCampaign, Mailchimp, Xero and Zendesk, and the Data Mapper '
          'connector for Mailchimp. No price had changed, so only the dates moved, on the same pages as on Nov 28. The pricing pages of '
          'Salesforce, Pipedrive, QuickBooks Online and Make still couldn&#39;t be read, so their prices keep their earlier dates.</li> ')
DEC2_H = (LI + 'Dec 2, 2026</strong> — Prices re-checked on the vendors&#39; own pages for 16 of 20 tools: none had changed, so only the '
          'checked dates moved.</li> ')

def changelog(s, ul, entry, mark, before, where):
    """Insert the entry before the newest older one, or refresh it if it's already there (so its text can be corrected)."""
    i = s.find(mark)
    if i >= 0:
        a = s.rfind(LI, 0, i); b = s.index("</li> ", i) + len("</li> ")
        return s[:a] + entry + s[b:]
    a = ul + LI + before; assert s.count(a) == 1, f"{where}: changelog anchor not found once"
    return s.replace(a, ul + entry + LI + before, 1)

def summaries():
    about, home = entries(); n = 0
    f = "about/index.html"; s0 = s = read(f)
    s = resub(s, ABOUT_RE, ABOUT_NEW, "about"); s = resub(s, INTRO_RE, INTRO_NEW, "about intro")
    seen = []
    def cell(m):
        if m.group(2) not in CELL: return m.group(0)
        seen.append(m.group(2)); return m.group(1) + m.group(2) + m.group(3) + CELL[m.group(2)] + m.group(5)
    s = ROW_RE.sub(cell, s); assert sorted(seen) == sorted(CELL), f"about table rows: {sorted(set(CELL) - set(seen))} not found"
    s = changelog(s, UL_A, about, "Nov 28, 2026 — Prices re-checked, no changes.", "Nov 17, 2026", "about")
    s = changelog(s, UL_A, ZEN_A, "Nov 28, 2026 — Zendesk priced at its annual-billing rates.", "Nov 28, 2026 — Prices re-checked, no changes.", "about")
    s = changelog(s, UL_A, DEC2_A, "Dec 2, 2026 — Prices re-checked again, no changes.", "Nov 28, 2026 — Zendesk priced at its annual-billing rates.", "about")
    n += save(f, s, s0)
    f = "index.html"; s0 = s = read(f)
    s = resub(s, HOME_RE, HOME_NEW, "homepage")
    s = changelog(s, UL_H, home, "Nov 28, 2026</strong> — Prices re-checked", "Nov 17, 2026</strong>", "homepage")
    s = changelog(s, UL_H, ZEN_H, "Nov 28, 2026</strong> — The 11 Zendesk integrations now use", "Nov 28, 2026</strong> — Prices re-checked", "homepage")
    s = changelog(s, UL_H, DEC2_H, "Dec 2, 2026</strong> — Prices re-checked", "Nov 28, 2026</strong> — The 11 Zendesk integrations now use", "homepage")
    return n + save(f, s, s0)

def main():
    ver, changed, n, tot = pair_pages()
    assert len(changed) == 87, f"{len(changed)} pair pages with prices read again; the changelog entries say 87"
    n_data = dataset(ver, changed, tot)
    n_sum = summaries()
    print(f"prices27: {len(changed)} pair pages carry prices checked {TXT}; files changed: {n} pair pages, {n_data} dataset, {n_sum} summary pages")

if __name__ == "__main__":
    main()
