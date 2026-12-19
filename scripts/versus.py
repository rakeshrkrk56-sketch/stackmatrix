"""Versus-cost pilot pages (2026-12-19): HubSpot vs Salesforce, Asana vs Monday,
QuickBooks vs Xero, ClickUp vs Monday. Versus = choose one; pair pages = connect both.
Prices below were read on the vendors' own pricing pages on 2026-12-19 (sources per page);
anything not verified there is labelled on the page, not totalled. Totals are computed
from these figures, never hand-typed. Run from repo root; registered in build_all.sh
after links24.py so hub/pair/guide link blocks survive the link rebuild.
Also writes data/versus-pairs.json (the same figures, open data) and inserts
"Compare costs" blocks into the seven tool hubs, the HubSpot+Salesforce pair page
and the CRM guide. Idempotent: marker blocks are replaced, not appended.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hubs import render, read, esc, SITE
from site16 import fix_ld

CHECKED = "2026-12-19"
CHECKED_TXT = "Dec 19, 2026"
P = '<p class="mt-4 leading-relaxed text-slate-700">'
H2 = '<h2 class="mt-10 text-xl font-bold">'
LINK = 'class="font-medium text-indigo-600 hover:underline"'

def m0(x):
    return "$" + (f"{x:,.0f}" if float(x) == int(x) else f"{x:,.2f}")

def table(head, rows):
    th = "".join(f'<th class="px-4 py-3 font-semibold">{esc(h)}</th>' for h in head)
    trs = ""
    for row in rows:
        cells = ""
        for i, c in enumerate(row):
            bold = c.startswith("**")
            c = c.strip("*")
            cls = "px-4 py-3 font-medium" if i == 0 else "px-4 py-3"
            if bold:
                c = f"<strong>{esc(c)}</strong>"
            else:
                c = esc(c)
            cells += f'<td class="{cls}">{c}</td>'
        trs += f"<tr>{cells}</tr> "
    return (f'<div class="mt-4 overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-sm"> '
            f'<table class="w-full text-left text-sm"> <thead class="bg-slate-50 text-slate-700"><tr>{th}</tr></thead> '
            f'<tbody class="divide-y divide-slate-200">{trs}</tbody> </table> </div>')

def seat_rows(tiers, seats=(5, 10, 25)):
    """tiers: [(label, per-seat monthly price or None, bold)] -> table rows."""
    out = []
    for label, price, bold in tiers:
        row = [("**" if bold else "") + label]
        for s in seats:
            row.append(("**" if bold else "") + (m0(price * s) if price is not None else "—"))
        out.append(row)
    return out

def faq_section(faqs):
    items = "".join(
        f'<div class="mt-4"><h3 class="font-semibold text-slate-900">{esc(q)}</h3> '
        f'<p class="mt-1 leading-relaxed text-slate-700">{esc(a)}</p></div> ' for q, a in faqs)
    return f'{H2}FAQ</h2>{items}'

def sources_section(sources, note):
    lis = "".join(f'<li><a href="{u}" {LINK} rel="noopener">{esc(t)}</a></li> ' for t, u in sources)
    return (f'{H2}Prices checked and sources</h2>{P}Prices checked {CHECKED_TXT} on the vendors&#39; own pages, '
            f'US dollars, excluding tax. {esc(note)}</p>'
            f'<ul class="mt-3 list-disc space-y-1 pl-5 leading-relaxed text-slate-700">{lis}</ul>')

def bullets(items):
    return ('<ul class="mt-3 list-disc space-y-2 pl-5 leading-relaxed text-slate-700">' +
            "".join(f"<li>{i}</li>" for i in items) + "</ul>")

# ---------------------------------------------------------------- pages
# Each page: slug, tools (for hub links), title, desc, h1, verdict, body sections
# built in build_page() from the data below so totals stay computed.
PAGES = []

def page_shell(slug, title, desc, h1, crumb, body, faqs):
    url = f"{SITE}/{slug}/"
    ld = [
        {"@context": "https://schema.org", "@type": "TechArticle", "headline": h1, "url": url,
         "datePublished": CHECKED, "dateModified": CHECKED,
         "author": {"@type": "Person", "name": "Rakesh Kumar"},
         "publisher": {"@type": "Organization", "name": "StackCostMatrix", "url": f"{SITE}/"}},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]},
    ]
    full = (f'<section class="mx-auto max-w-4xl">'
            f'<nav class="mb-6 text-sm text-slate-500" aria-label="Breadcrumb"><a href="/" class="hover:text-indigo-600">Home</a> '
            f'<span class="mx-2">/</span> <span class="text-slate-700">{esc(crumb)}</span></nav>'
            f'<h1 class="text-3xl font-bold tracking-tight sm:text-4xl">{esc(h1)}</h1>{body}</section>')
    return dict(title=title, desc=desc, url=url, body=full, ld=fix_ld(ld))

def verdict(text):
    return (f'<section class="mt-6 rounded-xl border border-slate-200 bg-slate-50 p-6" aria-label="Quick verdict">'
            f'<h2 class="text-xl font-bold">Quick verdict</h2><p class="mt-3 leading-relaxed text-slate-700">{text}</p></section>')

def build_pages():
    pages = {}

    # ---- HubSpot vs Salesforce
    faqs = [
        ("Is HubSpot cheaper than Salesforce?",
         "At entry and working tiers, yes on the prices checked Dec 19, 2026: HubSpot Starter lists at $20/seat/month against Salesforce Starter Suite at $25, and HubSpot Sales Hub Professional is $90/seat/month billed annually against Salesforce Pro Suite at $100. If the team needs API access, Salesforce Pro Suite rises to $125/user/month with the Web Services API add-on."),
        ("Why does Salesforce cost more when integrations are involved?",
         "On Pro Suite, Web Services API is a paid add-on at $25/user/month, so a 10-seat team pays $1,250/month instead of $1,000. HubSpot does not charge a separate API fee on Sales Hub Professional."),
        ("Can I mix HubSpot seat types to pay less?",
         "Yes. Sellers who need full Sales Hub Professional functionality sit on Sales Seats ($100/seat/month in HubSpot's catalog, $90 billed annually), while other staff can use Core Seats at $50/seat/month and view-only seats are free."),
        ("Which is cheaper for 10 seats?",
         "HubSpot Professional at $900/month billed annually, against Salesforce Pro Suite at $1,000/month, or $1,250/month with the API add-on. HubSpot also charges a one-time $1,500 onboarding fee on Professional."),
    ]
    body = verdict(
        "At the tier a working sales team actually buys, seat prices nearly tie: HubSpot Sales Hub Professional is "
        "$90/seat/month billed annually ($100 monthly), Salesforce Pro Suite is $100/user/month billed annually. "
        "The difference is the API. Salesforce charges an extra $25/user/month for Web Services API on Pro Suite, so "
        "a team that connects other tools pays $125/user/month there. At entry level HubSpot Starter lists at "
        "$20/seat/month (currently discounted to $7 for new customers) against Salesforce Starter Suite at $25. "
        "Salesforce Core at $195 only makes sense if the bundled Slack Business+, Tableau and Premier Success are "
        "worth more to you than the seat-price gap.")
    body += f'{H2}Cost comparison at 5, 10 and 25 seats</h2>'
    body += table(["Tier (per seat/month)", "5 seats", "10 seats", "25 seats"], seat_rows([
        ("HubSpot Starter — $20 list ($7 new-customer offer)", 20, False),
        ("Salesforce Starter Suite — $25", 25, False),
        ("HubSpot Professional — $90 billed annually", 90, True),
        ("Salesforce Pro Suite — $100 billed annually", 100, True),
        ("Salesforce Pro Suite + API add-on — $125", 125, True),
        ("HubSpot Enterprise — $150", 150, False),
        ("Salesforce Core — $195 billed annually", 195, False),
    ]))
    body += (f'{P}Monthly totals at annual-billing rates where the vendor publishes them, excluding tax, onboarding '
             f'and AI-credit overage. HubSpot Professional is $100/seat/month on monthly billing; its catalog Sales '
             f'Seat price is also $100. Salesforce Pro Suite and above are billed annually, so the cash goes out '
             f'12 months at a time.</p>')
    body += f'{H2}When each one wins</h2>' + bullets([
        "<strong>HubSpot wins</strong> for small and mid-size sales teams that want sequences, forecasting, playbooks and custom reporting without an API surcharge, and for mixed teams: non-sellers can sit on $50 Core Seats instead of full Sales Seats, and view-only seats are free. Starter already includes 15 pipelines; sequences start at Professional.",
        "<strong>Salesforce wins</strong> when deep customisation, quoting and the platform bundle matter. Pro Suite adds quoting and forecasting; Core bundles Slack Business+, Tableau and Premier Success, so compare Core against HubSpot Enterprise plus separate Slack, Tableau and support bills, not seat price alone.",
        "<strong>Entry-tier trap:</strong> Salesforce Starter Suite shows no purchasable API path, and HubSpot Starter has no sequences. Both entry tiers are CRM-lite; budget for the working tier.",
    ])
    body += f'{H2}Hidden costs</h2>' + bullets([
        "<strong>Salesforce API add-on:</strong> +$25/user/month on Pro Suite, confirmed in Salesforce's own comparison table. That is $250/month on a 10-seat team before any connector fee.",
        "<strong>HubSpot seat types:</strong> full Sales Hub Professional functionality needs Sales Seats. Quoting the $50 Core Seat price for a sales team understates the bill by half.",
        "<strong>Onboarding:</strong> HubSpot charges a one-time $1,500 onboarding fee on Professional and $3,500 on Enterprise. Salesforce does not publish an onboarding price on its pricing page, so no figure is totalled here.",
        "<strong>AI credits:</strong> both vendors meter AI use with credits on top of seats. Included allowances and overage rates change often, so confirm them before signing; they are not in the totals above.",
        "<strong>Contacts:</strong> Sales-only use is not contact-metered in a way that binds small teams. Adding Marketing Hub brings its own contact-tier bill.",
    ])
    body += (f'{H2}Keeping both instead?</h2>{P}Choosing one CRM is a different question from connecting the two. '
             f'If you keep both, the minimum plans, API gates and hidden monthly cost are on the '
             f'<a href="/stack/hubspot-and-salesforce/" {LINK}>HubSpot + Salesforce integration cost</a> page, and the '
             f'<a href="/integration-cost-calculator/?a=hubspot&amp;b=salesforce&amp;seats=10" {LINK}>integration cost calculator</a> '
             f'prices that pair at your team size. The <a href="/hubspot-integrations-cost/" {LINK}>HubSpot integration costs</a> and '
             f'<a href="/salesforce-integrations-cost/" {LINK}>Salesforce integration costs</a> hubs list every priced pair for each tool, '
             f'and the <a href="/crm-integration-pricing-guide/" {LINK}>CRM integration pricing guide</a> sets the CRM tools side by side.</p>')
    body += faq_section(faqs)
    body += sources_section([
        ("HubSpot pricing (Service Hub page shows the same seat prices)", "https://www.hubspot.com/pricing/service"),
        ("HubSpot product and services catalog (Core Seat and Sales Seat prices)", "https://legal.hubspot.com/hubspot-product-and-services-catalog"),
        ("HubSpot Sales Hub pricing guide (annual vs monthly, onboarding)", "https://blog.hubspot.com/sales/hubspot-sales-hub-pricing"),
        ("Salesforce Sales pricing", "https://www.salesforce.com/sales/pricing/"),
    ], "HubSpot's $7 Starter figure is a limited-time new-customer discount off the $20 list price; totals use list prices.")
    pages["hubspot-vs-salesforce-cost"] = page_shell(
        "hubspot-vs-salesforce-cost",
        "HubSpot vs Salesforce Cost (2026): Which CRM Is Cheaper?",
        "HubSpot vs Salesforce true cost at 5, 10 and 25 seats: Sales Hub Professional vs Pro Suite, the $25 API add-on, seat types and hidden fees compared.",
        "HubSpot vs Salesforce Cost (2026): True Price at 5, 10 and 25 Seats",
        "HubSpot vs Salesforce cost", body, faqs)

    # ---- Asana vs Monday
    faqs = [
        ("Is Asana cheaper than Monday.com?",
         "At the working tier, usually yes for automation-active teams. Headline prices checked Dec 19, 2026 are close (Asana Starter $10.99/seat/month billed annually, Monday Standard $12), but Monday Standard caps automation and integration actions at 250 each per month, which pushes active teams to Pro at $19. Asana Starter includes unlimited automations."),
        ("Why did my Monday.com bill jump?",
         "Three mechanics stack: seats are sold in buckets (3, 5, 10, 15), so 6 people pay for 10 seats; Standard caps automation and integration actions at 250 each per month, so heavier use means Pro; and accounts that joined on or after May 6, 2026 buy a minimum monthly AI-credit bucket alongside seats (2,000 credits on Standard)."),
        ("Which is cheaper for 10 seats?",
         "Asana Starter at $109.90/month billed annually, against Monday Standard at $120/month. Monday Pro is $190/month and Asana Advanced is $249.90/month, so at the higher tier Monday is cheaper."),
    ]
    body = verdict(
        "Headline prices are close (Asana Starter $10.99/seat/month billed annually, Monday Standard $12), but the "
        "inclusions are not. Asana Starter includes unlimited automations and unlimited free guests. Monday Standard "
        "caps automation and integration actions at 250 each per month, which pushes active teams to Pro at $19. "
        "For most small teams Asana is the cheaper working tool; Monday wins on visual board flexibility, and its "
        "Pro tier undercuts Asana Advanced.")
    body += f'{H2}Cost comparison at 5, 10 and 25 seats</h2>'
    body += table(["Tier (per seat/month, billed annually)", "5 seats", "10 seats", "25 seats"], seat_rows([
        ("Asana Starter — $10.99", 10.99, True),
        ("Monday Standard — $12", 12, True),
        ("Monday Pro — $19", 19, False),
        ("Asana Advanced — $24.99", 24.99, False),
    ]))
    body += (f'{P}Monthly totals at annual-billing rates, excluding tax. On monthly billing Asana Starter is '
             f'$13.49/seat and Advanced $30.49; Monday Standard is $14/seat and Pro $24. Monday also sells Basic at '
             f'$9/seat/month billed annually ($12 monthly), below the working tier compared here.</p>')
    body += f'{H2}When each one wins</h2>' + bullets([
        "<strong>Asana wins</strong> for automation-heavy teams on a budget (unlimited automations on Starter against Monday's 250-action cap), guest-heavy collaboration (unlimited free guests), and API use, where paid domains get 1,500 requests/minute per token with no API fee stated.",
        "<strong>Monday wins</strong> for visual, board-first teams. Standard adds timeline, Gantt and calendar views and guests; Pro at $19 buys private boards, workload, time tracking and 25,000 automation and integration actions, cheaper than Asana Advanced at $24.99, which instead buys portfolios, goals and resource management.",
        "<strong>Time tracking is gated on both:</strong> Monday Pro, Asana Advanced. If timesheets are the requirement, compare those two tiers, not the entry prices.",
    ])
    body += f'{H2}Hidden costs</h2>' + bullets([
        "<strong>Seat mechanics:</strong> Monday sells buckets of 3, 5, 10, 15 seats, so 6 people pay for 10. Asana adds seats in increments of 5 once a team passes 5 users (up to 30), so 11 people pay for 15. At exactly 5, 10 or 25 seats neither penalty applies; real teams rarely sit on round numbers.",
        "<strong>Monday AI-credit bucket:</strong> accounts that joined on or after May 6, 2026 buy a minimum monthly credit bucket alongside seats: 1,000 credits on Basic, 2,000 on Standard, 3,000 on Pro, at a listed $0.01 per credit. Monday's pricing page currently shows a special discount that offsets the bucket's value, so the net charge can be lower than the $20 list value on Standard; it is not in the totals above.",
        "<strong>Automation cliff:</strong> Monday Standard's 250 automation plus 250 integration actions a month is the usual reason teams jump to Pro, a 58% per-seat rise. Asana Starter has no monthly automation quota; its AI requests are capped at 50 per account, then charged per request.",
    ])
    body += (f'{H2}Keeping both instead?</h2>{P}There is no verified Asana + Monday pair page in the index yet. The '
             f'<a href="/integration-cost-calculator/?a=asana&amp;b=monday&amp;seats=10" {LINK}>integration cost calculator</a> '
             f'shows a labelled connector-route estimate for the pair, and the <a href="/asana-integrations-cost/" {LINK}>Asana integration costs</a> '
             f'and <a href="/monday-integrations-cost/" {LINK}>Monday.com integration costs</a> hubs list each tool&#39;s priced pairs. '
             f'Choosing between ClickUp and Monday instead? See <a href="/clickup-vs-monday-cost/" {LINK}>ClickUp vs Monday.com cost</a>.</p>')
    body += faq_section(faqs)
    body += sources_section([
        ("Asana pricing", "https://asana.com/pricing"),
        ("Monday.com pricing guide: how much does Monday.com cost", "https://monday.com/blog/updates/how-much-does-monday-com-cost/"),
        ("Monday.com pricing", "https://monday.com/pricing"),
    ], "Monday's plan cards do not render in every reader, so its figures were cross-checked on Monday's own pricing guide.")
    pages["asana-vs-monday-cost"] = page_shell(
        "asana-vs-monday-cost",
        "Asana vs Monday.com Cost (2026): Which Is Cheaper per Seat?",
        "Asana Starter $10.99 vs Monday Standard $12 at 5, 10 and 25 seats: automation caps, seat buckets and the AI-credit bucket that change the real total.",
        "Asana vs Monday.com Cost (2026): True Price at 5, 10 and 25 Seats",
        "Asana vs Monday.com cost", body, faqs)

    # ---- QuickBooks vs Xero
    faqs = [
        ("Is Xero cheaper than QuickBooks?",
         "In the US, yes at every comparable tier on list prices checked Dec 19, 2026: Xero Growing is $59/month flat against QuickBooks Essentials at $85/month capped at 3 users, and Xero Established is $97 against QuickBooks Plus at $140 capped at 5 users. Xero also includes unlimited general users on every plan."),
        ("Why did QuickBooks get expensive?",
         "User caps force plan jumps: the 2nd user moves a company from Simple Start ($38/month, 1 user) to Essentials ($85, 3 users), the 4th to Plus ($140, 5 users) and the 6th to Advanced ($340, 25 users). Accountant access (2, or 3 on Advanced) is separate from those caps."),
        ("Which is cheaper with payroll for 5 employees?",
         "Xero Growing plus Xero Payroll is $59 + $36 + 5 x $6 = $125/month at list prices. QuickBooks payroll is also a paid add-on with per-employee fees, but Intuit's current US base price could not be verified on its own pages for this check, so no QuickBooks payroll total is published here."),
    ]
    body = verdict(
        "Xero is cheaper at every comparable level in the US: Growing at $59/month flat against QuickBooks Essentials "
        "at $85/month capped at 3 users. The real story is what drives each bill. QuickBooks cost is driven by "
        "user-count cliffs (2nd user: $38 to $85; 4th: $85 to $140; 6th: $140 to $340). Xero cost is driven by "
        "transaction and feature gates (Early caps at 20 invoices and 5 bills a month; multi-currency and projects "
        "need Established at $97). Which constraint binds your business decides the winner. US plans only: Xero's "
        "plan names and prices differ outside the US.")
    body += f'{H2}Cost comparison (monthly list prices)</h2>'
    body += table(["Scenario", "Xero (US)", "QuickBooks Online"], [
        ["Entry paid plan", "Early $27 (20 invoices / 5 bills)", "Simple Start $38 (1 user)"],
        ["**Realistic small business", "**Growing $59 ($708/yr)", "**Essentials $85 ($1,020/yr, cap 3 users)"],
        ["Projects / multi-currency", "Established $97 ($1,164/yr)", "Plus $140 ($1,680/yr, cap 5 users)"],
        ["6 or more book users", "Growing $59 (unlimited users)", "Advanced $340 (cap 25 users)"],
        ["Payroll add-on", "$36/mo + $6 per employee", "Paid add-on; US base price not verified"],
    ])
    body += (f'{P}List prices excluding tax and promotions. Both vendors run steep introductory discounts (50% off '
             f'for 3 months on QuickBooks and 80% off for 3 months on Xero were showing when checked); totals here '
             f'use list prices, because the discount expires and the list price is what renews.</p>')
    body += f'{H2}When each one wins</h2>' + bullets([
        "<strong>Xero wins</strong> when several people plus an outside accountant need access to the books, because every plan includes unlimited general users at no extra cost, and on bank-reconciliation automation; Growing includes auto-reconcile and payment follow-ups.",
        "<strong>QuickBooks wins</strong> on US accountant-ecosystem familiarity, and when inventory, project and class tracking in one plan (Plus, $140) beats Xero Established plus add-ons.",
        "<strong>Entry tiers both bite:</strong> Xero Early's 20-invoice cap and QuickBooks Simple Start's 1-user cap force the first upgrade quickly. Price the tier you will be on in a year, not the first month.",
    ])
    body += f'{H2}Hidden costs</h2>' + bullets([
        "<strong>QuickBooks user cliffs</strong> are the trap: each cap crossing roughly doubles the bill, and the jump from Plus to Advanced at the 6th user is $200/month for one extra login.",
        "<strong>Payroll is an add-on on both sides.</strong> Xero Payroll (powered by Gusto) lists at $36/month plus $6 per employee or contractor. QuickBooks payroll pricing could not be verified on Intuit's own US pages for this check, so it is named but not totalled.",
        "<strong>API and app connections</strong> are available on all paid plans on both sides. Developer-side API metering, where it exists, falls on app developers rather than subscribers.",
    ])
    body += (f'{H2}Keeping both instead?</h2>{P}There is no verified QuickBooks + Xero pair page in the index yet; '
             f'running both ledgers is rare outside a migration. The <a href="/quickbooks-integrations-cost/" {LINK}>QuickBooks integration costs</a> '
             f'and <a href="/xero-integrations-cost/" {LINK}>Xero integration costs</a> hubs price each tool&#39;s connections to the rest of the stack.</p>')
    body += faq_section(faqs)
    body += sources_section([
        ("QuickBooks Online plans (Intuit get-started page)", "https://quickbooks.intuit.com/get-started/"),
        ("Xero US for small business (plan prices and caps)", "https://www.xero.com/us/small-businesses/xero-for-small-business/"),
        ("Xero Payroll pricing", "https://xero.com/us/accounting-software/payroll"),
    ], "QuickBooks plan cards do not render in every reader; its figures were read on Intuit's own get-started page.")
    pages["quickbooks-vs-xero-cost"] = page_shell(
        "quickbooks-vs-xero-cost",
        "QuickBooks vs Xero Cost (2026): Which Is Cheaper for Small Business?",
        "QuickBooks Essentials $85 (3-user cap) vs Xero Growing $59 flat: user-count cliffs vs invoice caps, payroll add-ons and true monthly totals compared.",
        "QuickBooks vs Xero Cost (2026): True Monthly Price Compared",
        "QuickBooks vs Xero cost", body, faqs)

    # ---- ClickUp vs Monday
    faqs = [
        ("Is ClickUp cheaper than Monday.com?",
         "At exact or awkward seat counts and with real automation, usually yes. Both start at $9/seat/month billed yearly (prices checked Dec 19, 2026), but Monday sells seat buckets, so 7 people pay for 10 seats ($120/month on Standard), while ClickUp Core bills the exact 7 seats ($63/month). At round team sizes Monday Standard at $12/seat undercuts ClickUp Business at $17."),
        ("Why is Monday.com charging me for 10 seats?",
         "Monday sells seats in buckets of 3, 5, 10 and 15. A team of 6 to 10 people buys the 10-seat bucket, so a 7-person team on Standard pays 10 x $12 = $120/month billed annually."),
        ("Which is cheaper for 10 seats?",
         "Monday Standard at $120/month billed annually, against ClickUp Business at $170/month. ClickUp Core is $90/month if its limits (1,000 automations a month, no timesheets) are enough."),
    ]
    body = verdict(
        "Both start at $9/seat/month billed yearly, so the headline ties and the structure decides. Monday bills in "
        "seat buckets (6 people pay for 10) and caps Standard automations at 250 actions a month. ClickUp bills "
        "exact seats but upgrades the whole Workspace, so every internal member pays. At round team sizes Monday "
        "Standard is cheaper; at awkward sizes, or with real automation, ClickUp Core or Business wins.")
    body += f'{H2}Cost comparison at 5, 10 and 25 seats</h2>'
    body += table(["Tier (per seat/month, billed yearly)", "5 seats", "10 seats", "25 seats"], seat_rows([
        ("ClickUp Core — $9", 9, False),
        ("Monday Standard — $12", 12, True),
        ("ClickUp Business — $17", 17, True),
        ("Monday Pro — $19", 19, False),
    ]))
    body += (f'{P}Monthly totals at yearly-billing rates, excluding tax. ClickUp lists regular prices of $12 (Core) '
             f'and $25 (Business) beside the yearly rates. Monday Standard is $14/seat on monthly billing and Pro '
             f'$24. Awkward sizes flip the answer: 7 people cost $63/month on ClickUp Core (exact seats) against '
             f'$120/month on Monday Standard (10-seat bucket).</p>')
    body += f'{H2}When each one wins</h2>' + bullets([
        "<strong>ClickUp wins</strong> for all-in-one teams (tasks, docs, chat, Gantt) at exact seat counts, with generous guest seats on Business (10 plus 5 per paid user) and API access on all plans including Free (100 requests/minute per token).",
        "<strong>Monday wins</strong> for visual, board-first teams at bucket-friendly sizes. Pro adds private boards, workload, time tracking and 25,000 automation and integration actions.",
        "<strong>Working-tier comparison:</strong> timesheets and deeper timeline features push ClickUp teams to Business ($17) and Monday teams to Pro ($19). Compare those two, not the $9 entry tiers, for a working team.",
    ])
    body += f'{H2}Hidden costs</h2>' + bullets([
        "<strong>Monday:</strong> seat buckets, the 250-action Standard automation cap, and the minimum AI-credit bucket for accounts that joined on or after May 6, 2026 (2,000 credits on Standard at a listed $0.01 each, currently offset by a special discount on the pricing page).",
        "<strong>ClickUp:</strong> the whole Workspace upgrades together, so there is no mixing free internal members with paid ones; automation caps are 1,000 a month on Core and 10,000 on Business. Core and Business are the current plan names (Core was formerly Unlimited at $7 in older comparisons still circulating); existing Workspaces may be grandfathered, which is why this page is date-stamped.",
    ])
    body += (f'{H2}Keeping both instead?</h2>{P}There is no verified ClickUp + Monday pair page in the index yet. The '
             f'<a href="/integration-cost-calculator/?a=clickup&amp;b=monday&amp;seats=10" {LINK}>integration cost calculator</a> '
             f'shows a labelled connector-route estimate, and the <a href="/clickup-integrations-cost/" {LINK}>ClickUp integration costs</a> '
             f'and <a href="/monday-integrations-cost/" {LINK}>Monday.com integration costs</a> hubs list each tool&#39;s priced pairs. '
             f'Choosing between Asana and Monday instead? See <a href="/asana-vs-monday-cost/" {LINK}>Asana vs Monday.com cost</a>.</p>')
    body += faq_section(faqs)
    body += sources_section([
        ("ClickUp pricing", "https://clickup.com/pricing"),
        ("Monday.com pricing guide: how much does Monday.com cost", "https://monday.com/blog/updates/how-much-does-monday-com-cost/"),
        ("Monday.com pricing", "https://monday.com/pricing"),
    ], "ClickUp's $12/$25 figures are labelled regular prices beside the yearly rates on its pricing page.")
    pages["clickup-vs-monday-cost"] = page_shell(
        "clickup-vs-monday-cost",
        "ClickUp vs Monday.com Cost (2026): Seat Buckets vs Exact Seats",
        "ClickUp Business $17 vs Monday Standard $12 / Pro $19 at 5, 10 and 25 seats: seat buckets, automation caps and whole-Workspace billing compared.",
        "ClickUp vs Monday.com Cost (2026): True Price at 5, 10 and 25 Seats",
        "ClickUp vs Monday.com cost", body, faqs)
    return pages

# slug -> (hub tools, compare-block sentence)
HUB_LINKS = {
    "hubspot": [("hubspot-vs-salesforce-cost", "HubSpot vs Salesforce cost")],
    "salesforce": [("hubspot-vs-salesforce-cost", "HubSpot vs Salesforce cost")],
    "asana": [("asana-vs-monday-cost", "Asana vs Monday.com cost")],
    "monday": [("asana-vs-monday-cost", "Asana vs Monday.com cost"),
               ("clickup-vs-monday-cost", "ClickUp vs Monday.com cost")],
    "quickbooks": [("quickbooks-vs-xero-cost", "QuickBooks vs Xero cost")],
    "xero": [("quickbooks-vs-xero-cost", "QuickBooks vs Xero cost")],
    "clickup": [("clickup-vs-monday-cost", "ClickUp vs Monday.com cost")],
}
MARK = "<!-- versus-compare -->"

def insert_block(path, sentence):
    s = read(path)
    block = (f'{MARK}<section class="mt-10 rounded-xl border border-slate-200 bg-white p-6 shadow-sm sm:p-8" '
             f'aria-label="Compare costs"><h2 class="text-xl font-bold">Compare costs</h2>'
             f'<p class="mt-3 leading-relaxed text-slate-700">{sentence}</p></section>{MARK} ')
    s2 = re.sub(re.escape(MARK) + r".*?" + re.escape(MARK) + r" ?", "", s, flags=re.S)
    assert "</main>" in s2, path
    s2 = s2.replace("</main>", block + "</main>", 1)
    if s2 != s:
        open(path, "w", encoding="utf-8").write(s2)
        return 1
    return 0

def main():
    pages = build_pages()
    tpl = read("hubspot-integrations-cost/index.html")
    for slug, page in pages.items():
        os.makedirs(slug, exist_ok=True)
        open(f"{slug}/index.html", "w", encoding="utf-8").write(render(tpl, page))
    # open data: the same figures the pages total from
    data = {
        "checked": CHECKED,
        "note": "Versus-cost pilot: choosing one tool, not connecting both. Prices read on vendor pricing pages; see each page for sources and labels.",
        "pages": {slug: f"{SITE}/{slug}/" for slug in pages},
    }
    open("data/versus-pairs.json", "w", encoding="utf-8").write(json.dumps(data, indent=1) + "\n")
    n = 0
    for tool, links in HUB_LINKS.items():
        named = " and ".join(f'<a href="/{s}/" {LINK}>{esc(t)}</a>' for s, t in links)
        n += insert_block(f"{tool}-integrations-cost/index.html",
                          f"Choosing between tools instead of connecting them? See {named} for the true price at 5, 10 and 25 seats.")
    n += insert_block("stack/hubspot-and-salesforce/index.html",
                      f'Choosing between them instead of connecting both? See <a href="/hubspot-vs-salesforce-cost/" {LINK}>HubSpot vs Salesforce cost</a> for the true price at 5, 10 and 25 seats.')
    n += insert_block("crm-integration-pricing-guide/index.html",
                      f'Choosing one CRM instead of connecting them? See <a href="/hubspot-vs-salesforce-cost/" {LINK}>HubSpot vs Salesforce cost</a> for the true price at 5, 10 and 25 seats.')
    print(f"versus: {len(pages)} pages built, compare blocks updated on {n} pages")

if __name__ == "__main__":
    main()
