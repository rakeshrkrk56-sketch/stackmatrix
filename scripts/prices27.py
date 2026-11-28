"""2026-11-28. Writes the price-check date from pairdata27.py wherever the pair pages and the open data state it, and the
About and homepage lines that sum it up, with a changelog entry on each. Idempotent: the dates it keeps (integration
requirements, setup steps, a plan still unconfirmed) are read back from each page's own byline, and the summary texts
are swapped or inserted once.

A pair page says when it was checked in two places: the byline under the heading and the line before its sources
("Requirements checked: ...; prices: ..."). Both get the new price date, followed by the prices that keep an older one.
data/integration-pairs.json gets each page's byline as its 'verification' field, so the two can't drift apart.
Runs right after pairfix.py apply, so hubs.py, research.py and agent17.py read the new lines on the first pass, and
before site16.py, which reads the newest changelog date:   python3 scripts/prices27.py
"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pairdata27 import DATE27, TXT27, PAIRS27, OLDER27, PARTLY27, MAKE27, exceptions27, reread27

D_RE = r"(?:Oct|Nov|Dec) \d{1,2}, 2026"
BY_RE = re.compile(r"<span>((?:Integration requirements|Prices checked)[^<]*)</span>")
LC_RE = re.compile(r"(?:Prices last checked|Last checked|Requirements checked): [^<·]*?(?= · Sources linked below\.|\s*</p>)")
assert not re.search(r"[&<>'\"]", "".join(list(OLDER27.values()) + list(PARTLY27.values()) + [MAKE27]))   # written unescaped

def read(f): return open(f, encoding="utf-8").read()

def save(f, s, s0):
    if s == s0: return 0
    open(f, "w", encoding="utf-8").write(s); return 1

def swap(s, old, new, where):
    """Replace a sentence once; on later runs the new one must already be there."""
    if old in s: s = s.replace(old, new, 1)
    assert s.count(new) == 1, f"{where}: expected text not found"
    return s

def lines(old, tools, mw):
    """The byline and the 'checked' line of a page whose prices were read again on DATE27."""
    req = re.search(r"· (" + D_RE + ")", old).group(1)
    unc = re.search(r"\(([^()]*unconfirmed)\)", old)
    setup = re.search(r"[Ss]etup steps: (" + D_RE + ")", old)
    ex = exceptions27(tools, mw)
    by = f"Integration requirements checked · {req} ({unc.group(1)})" if unc else f"Integration requirements checked against official vendor docs · {req}"
    by += f" · Prices checked · {TXT27}" + (f" ({'; '.join(ex)})" if ex else "") + (f" · Setup steps: {setup.group(1)}" if setup else "")
    return by, f"Requirements checked: {req}; prices: {TXT27}" + (" (exceptions listed at the top)" if ex else "")

def pair_pages():
    ver, changed, n = {}, set(), 0
    for f in sorted(glob.glob("stack/*/index.html")):
        pair = f.split("/")[1]; s0 = s = read(f)
        d = json.loads(re.search(r'id="calc-data">(.*?)</script>', s, re.S).group(1)); tools = [t["slug"] for t in d["tools"]]
        m = BY_RE.search(s); assert m and len(BY_RE.findall(s)) == 1, f"{pair}: byline not found once"
        if reread27(pair, tools, d["middleware"]):
            by, line = lines(m.group(1), tools, d["middleware"])
            s = s[:m.start(1)] + by + s[m.end(1):]
            s, k = LC_RE.subn(lambda _: line, s); assert k == 2, f"{pair}: {k} 'checked' lines, expected 2"
            changed.add(pair)
        ver[pair] = html.unescape(BY_RE.search(s).group(1))
        n += save(f, s, s0)
    assert set(PAIRS27) <= set(ver), "a page listed in PAIRS27 is missing"
    return ver, changed, n

NOTE_START = "Modeled assumptions:"
NOTE = ("Modeled assumptions: HubSpot Professional and Enterprise are Smart CRM Professional and Enterprise, the cheapest subscriptions "
        "at each level (any Professional Hub unlocks the integrations that need Professional, per HubSpot's knowledge base on 2026-11-05; "
        "prices checked 2026-11-28); ActiveCampaign and Pipedrive list annual-billing rates only. Prices were re-checked on the vendors' "
        "pricing pages on 2026-11-28 and none had changed, except these, which keep their earlier dates: Salesforce (last verified "
        "2026-10-17), QuickBooks Online (2026-11-04), Zendesk's monthly prices (2026-11-03; its pricing page now shows annual-billing "
        "prices only), Pipedrive (from an indexed copy of its pricing page) and Make Core's monthly price (from third-party reviews).")

def dataset(ver, changed):
    f = "data/integration-pairs.json"; s0 = read(f); D = json.loads(s0)
    i = [k for k, x in enumerate(D["notes"]) if x.startswith(NOTE_START)]; assert len(i) == 1, "modelled-assumptions note not found once"
    D["notes"][i[0]] = NOTE
    for p in D["pairs"]:
        p["verification"] = ver[p["pair"]]
        if p["pair"] in changed: p["last_reviewed"] = p["date_modified"] = DATE27
    return save(f, json.dumps(D, indent=1, ensure_ascii=False), s0)

# ---------- About page and homepage ----------
UL_A = '<ul class="mt-4 space-y-3 text-sm leading-relaxed text-slate-600"> '
UL_H = '<ul class="mt-5 space-y-3 text-sm leading-relaxed text-slate-600"> '
LI = '<li><strong class="text-slate-800">'
ABOUT_OLD = ("Pricing pages for 17 of the 20 tools below were re-checked between <strong>Nov 3 and Nov 5, 2026</strong>; API documentation "
             "and the remaining pricing pages were last audited in <strong>October 2026</strong>.")
ABOUT_NEW = ("Pricing pages for 15 of the 20 tools below were re-checked on <strong>Nov 28, 2026</strong>, and no price had changed. "
             "Zendesk&#39;s page now shows annual-billing prices only: those were re-checked too, and its monthly prices are as read on Nov 3. "
             "The pricing pages of Salesforce, Pipedrive, QuickBooks Online and Make couldn&#39;t be read on Nov 28, so their prices keep "
             "the dates in the table below. API documentation was last audited in <strong>October 2026</strong>.")
INTRO_OLD = "Last audited: <strong>pricing Nov 2026 for 17 tools; API docs and other pricing Oct 2026</strong>"
INTRO_NEW = "Last audited: <strong>pricing Nov 28, 2026 for 15 tools; other prices and API docs Oct to Nov 2026</strong>"
CELL = {"HubSpot": "Pricing Nov 28, 2026 (all plans) · API docs Oct 2026",
        "Zendesk": "Pricing Nov 28, 2026 (annual prices; monthly prices Nov 3, 2026) · API docs Oct 2026"}
CELL.update({t: "Pricing Nov 28, 2026 · API docs Oct 2026" for t in ("Monday.com", "ClickUp", "Asana", "Slack", "Stripe", "ActiveCampaign",
             "Mailchimp", "Freshdesk", "Intercom", "Notion", "Airtable", "Zapier", "Xero", "Calendly")})
ROW_RE = re.compile(r'(<td class="px-4 py-3 font-medium">)([^<]+)(</td>(?:(?!</tr>).)*?<td class="px-4 py-3 text-slate-500">)([^<]*)(</td> </tr>)', re.S)
HOME_OLD = ("Pricing pages for 17 of 20 tools were re-checked on <strong>Nov 3–5, 2026</strong>; Salesforce was last checked in October 2026, "
            "and Pipedrive and Make prices come from an indexed copy and third-party reviews because their pricing pages block automated checks.")
HOME_NEW = ("Pricing pages for 15 of 20 tools were re-checked on <strong>Nov 28, 2026</strong>, with no price changes. Salesforce prices were "
            "last checked in October 2026, QuickBooks Online prices on Nov 4 and Zendesk&#39;s monthly prices on Nov 3 (its page now shows "
            "annual prices only); Pipedrive and Make prices come from an indexed copy and third-party reviews because their pricing pages "
            "block automated checks.")

def entries(n_pages):
    about = (LI + 'Nov 28, 2026 — Prices re-checked, no changes.</strong> The pricing pages of 15 of the 20 tools were read again: HubSpot '
             '(Smart CRM, all six Professional Hubs and the seat prices in its product catalog), Calendly, Notion, Airtable, Zapier, Intercom, '
             'Freshdesk, monday.com, ClickUp, Asana, Slack, Stripe, ActiveCampaign, Mailchimp and Xero, and the Data Mapper connector for '
             f'Mailchimp. No price had changed, so only the dates moved: {n_pages} integration pages, the cost pages of 14 tools, the HubSpot '
             'Professional guide and the Integration Tax report now say prices were checked on Nov 28, 2026. Zendesk&#39;s pricing page now shows '
             'annual-billing prices only; those match, and its monthly prices keep their Nov 3 date. The pricing pages of Salesforce, Pipedrive, '
             'QuickBooks Online and Make couldn&#39;t be read, so their prices keep their earlier dates, and so do the three integration pages '
             'that use only those tools. Plan requirements weren&#39;t re-checked, so their dates stay as they were.</li> ')
    home = (LI + 'Nov 28, 2026</strong> — Prices re-checked on the vendors&#39; own pages for 15 of 20 tools: none had changed, so only the '
            'checked dates moved. Salesforce, Pipedrive, QuickBooks Online, Make and Zendesk&#39;s monthly prices keep their earlier dates.</li> ')
    return about, home

def changelog(s, ul, entry, mark, before, where):
    """Insert the entry before the newest older one, or refresh it if it's already there (so its text can be corrected)."""
    i = s.find(mark)
    if i >= 0:
        a = s.rfind(LI, 0, i); b = s.index("</li> ", i) + len("</li> ")
        return s[:a] + entry + s[b:]
    a = ul + LI + before; assert s.count(a) == 1, f"{where}: changelog anchor not found once"
    return s.replace(a, ul + entry + LI + before, 1)

def summaries(n_pages):
    about, home = entries(n_pages); n = 0
    f = "about/index.html"; s0 = s = read(f)
    s = swap(s, ABOUT_OLD, ABOUT_NEW, "about"); s = swap(s, INTRO_OLD, INTRO_NEW, "about intro")
    seen = []
    def cell(m):
        if m.group(2) not in CELL: return m.group(0)
        seen.append(m.group(2)); return m.group(1) + m.group(2) + m.group(3) + CELL[m.group(2)] + m.group(5)
    s = ROW_RE.sub(cell, s); assert sorted(seen) == sorted(CELL), f"about table rows: {sorted(set(CELL) - set(seen))} not found"
    s = changelog(s, UL_A, about, "Nov 28, 2026 — Prices re-checked, no changes.", "Nov 17, 2026", "about")
    n += save(f, s, s0)
    f = "index.html"; s0 = s = read(f)
    s = swap(s, HOME_OLD, HOME_NEW, "homepage")
    s = changelog(s, UL_H, home, "Nov 28, 2026</strong> — Prices re-checked", "Nov 17, 2026</strong>", "homepage")
    return n + save(f, s, s0)

def main():
    ver, changed, n = pair_pages()
    assert len(changed) == 87, f"{len(changed)} pair pages with prices read again; the changelog text says 87"
    n_data = dataset(ver, changed)
    n_sum = summaries(len(changed))
    print(f"prices27: {len(changed)} pair pages carry prices checked {TXT27}; files changed: {n} pair pages, {n_data} dataset, {n_sum} summary pages")

if __name__ == "__main__":
    main()
