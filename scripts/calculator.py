"""Build /integration-cost-calculator/ from the live pair pages. Run from repo root.

The dataset (tools, tiers, required plans, connector fees) is read from each pair
page's calc-data block, so a price change that reaches the pair pages reaches this
calculator on the next build. Nothing here is hand-priced. The page shell (header,
footer, theme) comes from a hub page via hubs.render, like research.py.
"""
import glob, json, os, re, sys
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pairdata40 import NOTES, OFFER, INTERCOM
from hubs import render, read, esc, SITE
from model import MAKE_MONTHLY
from pricecheck import TXT as PRICES_TXT

SLUG = "integration-cost-calculator"
URL = f"{SITE}/{SLUG}/"
MAKE_ANNUAL = 9          # Make Core billed annually (model.py notes the monthly price)
PUBLISHED = "2026-12-19"

STYLE = Path(__file__).with_suffix('.css').read_text()
SCRIPT = Path(__file__).with_suffix('.js').read_text()


def icon(name):
    paths = {
        'reset': 'M3 11a9 9 0 1 1 3 8M3 4v7h7',
        'swap': 'M7 3v18l-4-4m14 4V3l4 4',
        'link': 'M10 14l4-4m-5 0 4-4a4 4 0 1 1 6 6l-3 3m-1-1-4 4a4 4 0 1 1-6-6l3-3',
        'save': 'M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4',
        'chart': 'M4 20v-6h3v6zM11 20V9h3v11zM18 20V4h3v16z',
        'settings': 'M3 7h5m4 0h9M3 17h9m4 0h5M8 5h4v4H8zM12 15h4v4h-4z',
        'down': 'M6 9l6 6 6-6',
        'minus': 'M6 12h12', 'plus': 'M6 12h12M12 6v12',
    }
    return f'<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" stroke="currentColor" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{paths[name]}"/></svg>'


def dataset():
    tools, pairs = {}, {}
    for f in sorted(glob.glob("stack/*/index.html")):
        slug = f.split("/")[1]
        d = json.loads(re.search(r'id="calc-data">(.*?)</script>', read(f), re.S).group(1))
        a, b = d["tools"]
        for t in (a, b):
            entry = dict(name=t["name"], tiers=t["tiers"])
            if t["slug"] in tools:
                assert tools[t["slug"]] == entry, f"tier data for {t['slug']} differs between pair pages"
            tools[t["slug"]] = entry
        pairs[slug] = dict(a=a["slug"], b=b["slug"], reqA=a["required"], reqB=b["required"],
                           note=OFFER if slug in INTERCOM else NOTES.get(slug, ""),
                           connector=d["middlewareLabel"] if d["middleware"] else None,
                           mw=d["middleware"], mwAnnual=d.get("middlewareAnnual", d["middleware"]))
    note = (f"Scenario prices use the last recorded vendor or listed price checks: {PRICES_TXT} (Salesforce Oct 17, 2026; QuickBooks Nov 4, 2026; "
            f"Zendesk Suite Growth Nov 3, 2026; Make monthly price from third-party pricing reviews).")
    return dict(tools=dict(sorted(tools.items())), pairs=pairs,
                makeMonthly=MAKE_MONTHLY, makeAnnual=MAKE_ANNUAL, dataNote=note), note

def options(tools):
    return "".join(f'<option value="{s}">{esc(t["name"])}</option>'
                   for s, t in sorted(tools.items(), key=lambda kv: kv[1]["name"].lower()))

def build():
    D, note = dataset()
    n_pairs, n_tools = len(D["pairs"]), len(D["tools"])
    n_possible = n_tools * (n_tools - 1) // 2
    title = "SaaS Integration Cost Calculator | Compare 90 Pairs"
    desc = (f"Free calculator: pick two of {n_tools} B2B tools and a team size to see the plans they use, "
            f"connector fees, monthly and annual totals, and the extra cost of connecting them.")
    faqs = [
        ("What does this calculator measure?",
         "It adds the plans in the selected scenario and its connector fee, "
         "and compares them with the lowest API-enabled plans. The difference is an estimate, not necessarily a required upgrade."),
        ("Why do some pairs show no verified native route?",
         f"The index covers {n_pairs} of the {n_possible} possible pairs among {n_tools} tools. For a pair outside the index we have not verified "
         "the native plan requirements against vendor docs, so the calculator shows only a middleware-route estimate from the cheapest "
         "API-capable plans and labels it as unverified."),
        ("Are the prices current?",
         f"Plan prices were checked on {PRICES_TXT}, with route updates and per-org connector terms checked Dec 24, 2026; Salesforce (Oct 17, 2026), QuickBooks (Nov 4, 2026) and "
         "Zendesk Suite Growth (Nov 3, 2026). Vendors change prices without notice, so confirm on the vendor pricing page before buying."),
        ("Can I embed this calculator on my site?",
         "Yes. Copy the embed snippet below. It loads this page in an iframe and includes an attribution link to StackCostMatrix, "
         "which is how the free calculator is licensed for reuse."),
    ]
    faq_html = ('<section class="mt-10 rounded-xl border border-slate-200 bg-white p-6 shadow-sm sm:p-8 scm-hide-embed" aria-label="FAQ"> '
                '<h2 class="text-xl font-bold">FAQ</h2><div class="mt-2">' +
                "".join(f'<details class="scm-faq"><summary class="cursor-pointer font-semibold text-slate-900">{esc(q)}</summary> '
                        f'<p class="mt-2 text-sm leading-relaxed text-slate-600">{esc(a)}</p></details>' for q, a in faqs) +
                '</div> </section>')
    opts = options(D["tools"])
    body = f"""<div class="scm-studio">
<div class="scm-head scm-hide-embed">
<h1>Integration cost calculator</h1>
<p>Choose two tools to see your full subscription cost and what you pay just to connect them.</p>
</div>
<div class="scm-workspace">
<section class="scm-controls scm-box" aria-label="Estimate settings">
<div class="scm-inline"><h2>{icon('settings')} Your stack</h2><button id="reset">{icon('reset')} Reset</button></div>
<div class="scm-fields">
<label for="tool-a">First tool</label>
<div class="scm-select"><span id="mark-a" aria-hidden="true"></span><select id="tool-a">{opts}</select>{icon('down')}</div>
<button id="swap" aria-label="Swap tools" title="Swap tools">{icon('swap')}</button>
<label for="tool-b">Second tool</label>
<div class="scm-select"><span id="mark-b" aria-hidden="true"></span><select id="tool-b">{opts}</select>{icon('down')}</div>
</div>
<div class="scm-inline scm-team"><label for="seats">Team size <small>seats</small></label>
<div class="scm-step"><button aria-label="Remove a seat" id="minus">{icon('minus')}</button><input id="seats" type="number" inputmode="numeric" min="1" max="10000" step="1" value="10" aria-describedby="seat-error"><button aria-label="Add a seat" id="plus">{icon('plus')}</button></div></div>
<input id="scale" aria-label="Quick team size" type="range" min="1" max="100" value="10">
<div class="scm-inline scm-scale" aria-hidden="true"><span>1</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
<p id="seat-error" role="alert" hidden></p>
<fieldset><legend>Billing cycle</legend><div class="scm-switch"><button id="monthly" aria-pressed="true">Monthly</button><button id="annual" aria-pressed="false">Annual</button></div></fieldset>
<p id="billing-copy"></p>
</section>
<section class="scm-box scm-estimate" aria-label="Cost estimate">
<div id="result" aria-live="polite" aria-atomic="true"><noscript>Enable JavaScript for live estimates, or <a href="/#pairs">browse the cost guides</a>.</noscript></div>
<div class="scm-actions scm-hide-embed"><button id="copy-link">{icon('link')} Copy link</button><button id="export">{icon('save')} Export CSV</button></div>
<p id="copy-status" role="status"></p>
</section></div>
<div id="route-notes"></div>
<div class="scm-more scm-hide-embed">
<h2>How the numbers work</h2>
<p>Each total combines two subscriptions and any connector charge. The extra cost is the selected total minus each tool’s lowest API-enabled plan for the same seat count. It includes both any chosen higher plan and the connector fee. A $30 connector on two baseline plans adds $30, but choosing a higher plan also adds that upgrade.</p>
<p>Annual billing shows a monthly equivalent. Where no second rate is available, the listed price stays the same. Pipedrive, ActiveCampaign and Zendesk use annual rates in both views. Salesforce Professional includes an assumed $25 per seat for API access. The Make comparison keeps the selected plans and is not shown for non-Make connectors. It estimates a separate workflow, which may need different triggers or actions.</p>
<p>{esc(note)} See the <a href="/integration-tax-2026/">research covering {n_pairs} integrations</a> or <a href="/data/integration-pairs.json">download the dataset</a>.</p>
<h2>Frequently asked questions</h2>{faq_html[faq_html.index('<div class="mt-2">'):faq_html.index('</section>')].strip()}
<details class="scm-faq"><summary>Embed this calculator</summary><p>Copy this snippet to share the current estimate with attribution (CC BY 4.0).</p><textarea id="embed-code" aria-label="Embed code" readonly></textarea><button id="copy-embed">Copy embed code</button></details>
<p class="scm-shares">Share this estimate: <a id="share-x" target="_blank" rel="noopener">X</a> · <a id="share-li" target="_blank" rel="noopener">LinkedIn</a></p>
</div></div>
<style>{STYLE}</style>
<script type="application/json" id="calc-dataset">{json.dumps(D, ensure_ascii=False, separators=(",", ":"))}</script>
<script>{SCRIPT}</script>"""
    ld = [
        {"@context": "https://schema.org", "@type": "WebApplication", "name": "Integration cost calculator", "url": URL,
         "applicationCategory": "BusinessApplication", "operatingSystem": "Web",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "publisher": {"@type": "Organization", "name": "StackCostMatrix", "url": f"{SITE}/"},
         "datePublished": PUBLISHED, "dateModified": "2026-12-24"},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Integration cost calculator", "item": URL}]},
    ]
    from site16 import fix_ld
    page = dict(title=title, desc=desc, url=URL, body=body, ld=fix_ld(ld))
    os.makedirs(SLUG, exist_ok=True)
    open(f"{SLUG}/index.html", "w", encoding="utf-8").write(render(read("hubspot-integrations-cost/index.html"), page))
    print(f"calculator: {n_tools} tools, {n_pairs} pairs -> {SLUG}/index.html")

if __name__ == "__main__":
    build()
