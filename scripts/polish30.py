"""2026-12-19. One-time, idempotent: contextual sentence links to the ten priority pair pages.

Why these ten: the highest-impression pairs (Monday.com + Slack, Slack + Zendesk,
Salesforce + Slack) and the low-competition pairs closest to page 1 in the November
Search Console exports (Xero + ActiveCampaign, Intercom + Stripe, Zendesk + Stripe,
ActiveCampaign + Stripe, Stripe + Mailchimp, Slack + Calendly, ClickUp + Slack).
The report and hubs already linked every pair from their tables; what was missing was
a link inside a sentence that says what the pair costs, which is the style links24.py
enforces everywhere else. No fact, price or checked date changes: every figure below
is the pair page's own 10-seat total, read from the index on Dec 19, 2026.

Pair pages already open with a summary answer, so no short-answer line is added there.
Run after polish26.py and before links24.py (build_all.sh order), so linkcheck.py sees
the new links and agent17.py copies them into the Markdown versions.
"""
LINK = 'class="font-medium text-indigo-600 hover:underline"'
P = '<p class="mt-4 leading-relaxed text-slate-600">'
n = 0

def edit(path, marker, anchor, replacement):
    """Insert/replace once; a second run finds the marker and does nothing."""
    global n
    s = open(path, encoding="utf-8").read(); s0 = s
    if marker not in s:
        assert s.count(anchor) == 1, f"{path}: anchor not found once: {anchor[:80]!r}"
        s = s.replace(anchor, replacement, 1)
    if s != s0:
        open(path, "w", encoding="utf-8").write(s); n += 1

# --- Integration Tax report: three places, six pairs, each inside its own point ---
REPORT = "integration-tax-2026/index.html"

edit(REPORT,
     "Three examples at 10 seats",
     "so connecting them is free on top of the plans you already pay for.</p>",
     "so connecting them is free on top of the plans you already pay for.</p>"
     + P + "Three examples at 10 seats: "
     f'<a href="/stack/monday-and-slack/" {LINK}>Monday.com + Slack</a> is native and needs Monday '
     "Standard with Slack Free, $140 a month in total and nothing extra to connect; "
     f'<a href="/stack/clickup-and-slack/" {LINK}>ClickUp + Slack</a> and '
     f'<a href="/stack/slack-and-calendly/" {LINK}>Slack + Calendly</a> run on both tools&#39; free '
     "plans, so the whole stack is $0 a month.</p>")

edit(REPORT,
     "A clear case is Salesforce",
     "A separate paid example adds $42.99; Pipedrive + Calendly prices a conditional $120 Calendly upgrade.",
     "A separate paid example adds $42.99; Pipedrive + Calendly prices a conditional $120 Calendly upgrade. "
     f'A clear case is <a href="/stack/salesforce-and-slack/" {LINK}>Salesforce Sales Cloud + Slack</a>: '
     "Salesforce&#39;s Slack apps need the Enterprise edition, so with Slack Pro the stack is about "
     "$2,038 a month for 10 seats.")

edit(REPORT,
     "runs through Data Mapper for Mailchimp at $15 a month",
     "more at high volumes.</li>",
     "more at high volumes. For example, "
     f'<a href="/stack/stripe-and-mailchimp/" {LINK}>Stripe + Mailchimp</a> runs through Data Mapper '
     "for Mailchimp at $15 a month, and "
     f'<a href="/stack/xero-and-activecampaign/" {LINK}>Xero + ActiveCampaign</a> runs through Make, '
     "$52.59 a month in total for 10 seats.</li>")

# --- Slack hub: the two highest-impression Slack pairs, after the intro ---
edit("slack-integrations-cost/index.html",
     "Slack Free is enough for most of these",
     "to $2,037.50/mo (Salesforce + Slack).\n</p>",
     "to $2,037.50/mo (Salesforce + Slack).\n</p>"
     + P + "Slack Free is enough for most of these. "
     f'<a href="/stack/monday-and-slack/" {LINK}>Monday.com + Slack</a> is native: it needs Monday '
     "Standard, Slack stays on Free, and the stack is $140 a month for 10 seats. "
     f'<a href="/stack/slack-and-zendesk/" {LINK}>Slack + Zendesk</a> is native too, on Slack Free '
     "with Zendesk Suite Team, $550 a month for 10 seats.</p>")

# --- Stripe hub: native vs middleware among the pairs closest to page 1 ---
edit("stripe-integrations-cost/index.html",
     "The native Stripe pairs need no connector fee",
     "to $1,250.00/mo (Salesforce + Stripe).\n</p>",
     "to $1,250.00/mo (Salesforce + Stripe).\n</p>"
     + P + "The native Stripe pairs need no connector fee: "
     f'<a href="/stack/intercom-and-stripe/" {LINK}>Intercom + Stripe</a> needs Intercom Essential '
     "with Stripe Standard, $390 a month for 10 seats, and "
     f'<a href="/stack/activecampaign-and-stripe/" {LINK}>ActiveCampaign + Stripe</a> needs '
     "ActiveCampaign Plus with Stripe Standard, $49 a month. Where there is no native app, a "
     f'connector fills the gap: <a href="/stack/zendesk-and-stripe/" {LINK}>Zendesk + Stripe</a> '
     "runs through Make, $560.59 a month in total for 10 seats.</p>")

# --- About changelog, newest first ---
ABOUT_UL = '<ul class="mt-4 space-y-3 text-sm leading-relaxed text-slate-600"> '
LI = '<li><strong class="text-slate-800">'
edit("about/index.html",
     "Dec 19, 2026 — Sentence links to ten pair pages.",
     ABOUT_UL + LI + "Dec 2, 2026 — Visits are now counted",
     ABOUT_UL + LI + "Dec 19, 2026 — Sentence links to ten pair pages.</strong> The Integration Tax "
     "report and the Slack and Stripe hubs now link in their text, not only in their tables, to the "
     "ten pair pages readers reach most or that sit closest to Google&#39;s first page. No price, "
     "plan requirement or checked date changed.</li> "
     + LI + "Dec 2, 2026 — Visits are now counted")

print("polish30: pages changed:", n)
