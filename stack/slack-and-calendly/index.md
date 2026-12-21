# Slack + Calendly Integration (2026): How It Works, Setup & True Cost

> How the Slack + Calendly integration works, how to set it up, and the plans it needs: Slack Free + Calendly Free, $0/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/slack-and-calendly/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Slack + Calendly 

The Calendly app for Slack is available on all Calendly plans, including Free, with meeting alerts and a daily Home-tab breakdown; this page models Slack's free plan, which vendor pages do not explicitly confirm. Requires Slack on the 'Free' plan and Calendly on the 'Free' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 21, 2026 · Prices checked · Dec 2, 2026 · Setup steps: Dec 21, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Slack and Calendly

**Does Slack integrate with Calendly?** Yes — Calendly builds an app for Slack, available on all Calendly plans including Free. Once connected, the app messages you in Slack whenever a meeting is scheduled, rescheduled or cancelled, shows a daily breakdown of your meetings in its Home tab, and lets you share scheduling links in channels and DMs with rich meeting previews via the /Calendly shortcut. It is a notifications-and-sharing app, not a data sync: bookings still live in Calendly.

[Setup guide: Calendly help: Calendly + Slack ↗](https://calendly.com/help/calendly-slack)

Diagram of how Slack and Calendly connect. Calendly: Free plan · $0/mo for 10 seats. Slack: Free plan · $0/mo for 10 seats. Calendly to Slack: meeting scheduled, moved, cancelled alerts. Native app, 1-way, no connector fee.

Diagram: how Slack and Calendly connect, a native app. Drawn from the facts on this page.

 

### How do you set up Slack + Calendly?

1. Sign in to Slack and visit the Slack app directory; locate Calendly and select Add to Slack.
2. Select Allow to give Calendly access.
3. Select Connect to Calendly, then Open Slack to return to the app. A welcome message from the Calendly app confirms setup; the app appears under Apps in Slack's left-hand menu.
4. Teammates connect their own accounts: in Slack go to Apps, select +, search for Calendly, open its Home page, and select Connect.
5. To share a link, open a channel or DM, enter /Calendly, select Share an event type with Calendly, choose the event type, optionally add a message, and select Share. The Home tab's Share Event Type button does the same.

Steps follow [Calendly help's setup guide ↗](https://calendly.com/help/calendly-slack), read Dec 21, 2026.

### What syncs between Slack and Calendly, and its limits

Meeting scheduled, rescheduled and cancelled notifications land in the Calendly app's Messages tab in Slack — not in a channel — and the Home tab shows a daily summary of upcoming meetings. Shared links generate rich previews whether posted via /Calendly or pasted. Invitees book in their web browser via Calendly; nothing is written back from Slack into Calendly beyond the share action.

### What it costs to connect Slack and Calendly

This page models Slack Free at $0 plus Calendly Free at $0: $0/mo in total for 10 seats, $0 incremental, no connector fee — the cheapest route, with the Slack Free caveat above. Middleware only makes sense if you need channel posting or extra automation steps. Model your own team size in the [Slack + Calendly integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=slack&b=calendly&seats=10).

Sources (checked Dec 21, 2026): [Calendly help: Calendly + Slack ↗](https://calendly.com/help/calendly-slack) · [Calendly: Slack integration ↗](https://calendly.com/integration/slack) · [Slack Marketplace: Calendly ↗](https://slack.com/marketplace/A01L99LFRD1)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $0.00/mo ($0.00/yr)** for a 10-seat team —
Slack 'Free' ($0.00/mo) + Calendly 'Free' ($0.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest tiers it can use, with Calendly on 'Standard' ($130.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for Slack + Calendly

The native connector is the cheapest route here. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: Slack + Calendly: monthly cost for 10 seats by route: Native connector $0.00; Make Core route $130.59; Zapier Professional route $149.99

Monthly cost for 10 seats by route, Slack + Calendly.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Slack + Calendly connector | Slack 'Free' + Calendly 'Free' | $0.00 | 1-way (Calendly → Slack) |
| Make Core on the cheapest plans it can use | Slack 'Free' + Calendly 'Standard' + Make | $130.59 | 1-way per scenario |
| Zapier Professional on the cheapest plans it can use | Slack 'Free' + Calendly 'Standard' + Zapier | $149.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Slack + Calendly integration cost summary: $0 a month for 10 seats, nothing extra to connect; plans needed: Slack Free and Calendly Free](https://stackcostmatrix.com/og/slack-and-calendly.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Free' / 'Free' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 21, 2026; prices: Dec 2, 2026 · Sources linked below.

## ! Plan requirements

Requires Slack on the 'Free' plan or higher — Requires Calendly on the 'Free' plan or higher.

Slack minimum tier
:   'Free'

Calendly minimum tier
:   'Free'

Middleware fee
:   None

No hidden cost: the native connector works on Slack 'Free' and Calendly 'Free', so connecting them adds nothing to what you already pay for the two tools.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Slack | Calendly |
| --- | --- | --- |
| Connection type | Native   Source: [Slack docs ↗](https://api.slack.com/) · [Calendly docs ↗](https://developer.calendly.com/) · Verified Nov 3, 2026 | |
| Data sync direction | 1-way (Calendly → Slack) | |
| Setup time | Under 1 hour (difficulty 1/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Slack API docs ↗](https://api.slack.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Calendly API docs ↗](https://developer.calendly.com/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Free') Source: [Slack developers: Incoming webhooks ↗](https://api.slack.com/messaging/webhooks) · Verified Nov 3, 2026 | Yes  ('Free') Source: [Calendly: API overview ↗](https://calendly.com/help/calendly-api-overview) · Verified Nov 3, 2026 |
| Webhook support at required tier | Yes  ('Free') Incoming webhooks Source: [Slack developers: Incoming webhooks ↗](https://api.slack.com/messaging/webhooks) · Verified Nov 3, 2026 | No  ('Free') Webhooks need a paid plan Source: [Calendly: API overview ↗](https://calendly.com/help/calendly-api-overview) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Slack API access by plan](https://stackcostmatrix.com/slack-api-access/) and [Calendly API access by plan](https://stackcostmatrix.com/calendly-api-access/).

[Visit Slack](https://stackcostmatrix.com/go/slack)  [Visit Calendly](https://stackcostmatrix.com/go/calendly)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Slack + Calendly integration: frequently asked questions

### What are the minimum plan tiers required for the Slack + Calendly integration?

To unlock the native integration, Slack must be on the 'Free' plan or higher and Calendly must be on the 'Free' plan or higher. Those are each tool's cheapest plan with API access (Slack 'Free' at $0/mo and Calendly 'Free' at $0/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Slack + Calendly stack cost per month for a 10-person team?

At 10 seats with the required tiers (Slack 'Free' + Calendly 'Free'), the stack costs $0.00 per month.

### Is the Slack + Calendly integration native, and would Make or Zapier be cheaper?

The Slack + Calendly connection is native — no third-party middleware subscription is required. Make would cost about $130.59/month on the cheapest plans it can use (Calendly on 'Standard', because its free plan has no webhooks, which Make's and Zapier's Calendly triggers need), more than the native route, so it only makes sense if you already use it.

### What are the limitations of the Slack + Calendly integration?

Sharing does not work inside threads. Each teammate connects their own Calendly account individually, even when a workspace owner or admin installs the app for everyone, and your company can block app installation. For channel alerts or CRM-style automation you would need middleware instead. Calendly's help requires only a Slack account and names no Slack plan, so Slack Free working is modelled here rather than verified on Slack's side.

## Integrations related to Slack + Calendly

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 17 Slack integrations](https://stackcostmatrix.com/slack-integrations-cost/) and [all 10 Calendly integrations](https://stackcostmatrix.com/calendly-integrations-cost/).

- [Asana + Slack](https://stackcostmatrix.com/stack/asana-and-slack/): Native, $134.90 a month for 10 seats
- [Slack + Zendesk](https://stackcostmatrix.com/stack/slack-and-zendesk/): Native, $550.00 a month for 10 seats
- [ClickUp + Slack](https://stackcostmatrix.com/stack/clickup-and-slack/): Native, $0.00 a month for 10 seats
- [Notion + Calendly](https://stackcostmatrix.com/stack/notion-and-calendly/): Middleware, $250.59 a month for 10 seats
- [Intercom + Calendly](https://stackcostmatrix.com/stack/intercom-and-calendly/): Native, $290.00 a month for 10 seats
- [Xero + Calendly](https://stackcostmatrix.com/stack/xero-and-calendly/): Middleware, $176.99 a month for 10 seats

Slack + Calendly is also covered in the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 21, 2026; prices: Dec 2, 2026

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Slack official pricing ↗](https://slack.com/pricing)
- [Slack API / developer docs ↗](https://api.slack.com/)
- [Calendly official pricing ↗](https://calendly.com/pricing)
- [Calendly API / developer docs ↗](https://developer.calendly.com/)
