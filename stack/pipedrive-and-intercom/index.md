# Pipedrive + Intercom Integration (2026): How It Works, Setup & True Cost

> How the Pipedrive + Intercom integration works, how to set it up, and the plans it needs: Pipedrive Lite + Intercom Essential, $430/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/pipedrive-and-intercom/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Pipedrive + Intercom 

Intercom's own Pipedrive app (free on Pipedrive's Marketplace) creates Pipedrive deals from a lead's profile and syncs later conversations to the matching Pipedrive person; deal details shown back in the Intercom inbox are display-only, so this is not a true two-way sync. No vendor plan gate is named, so the cheapest plans are modelled. Requires Pipedrive on the 'Lite' plan and Intercom on the 'Essential' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 20, 2026 · Prices checked · Dec 2, 2026 (Pipedrive prices: from an indexed copy of its pricing page) · Setup steps: Dec 20, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Pipedrive and Intercom

**Does Pipedrive integrate with Intercom?** Yes. Intercom's own Pipedrive app lets you create a Pipedrive deal from a lead's or user's profile while you chat, view deal details in the Intercom inbox, and sync later conversations into Pipedrive. It is free on Pipedrive's Marketplace (price $0) and can be installed from either the Intercom App Store or the Pipedrive Marketplace. It is not a true two-way sync, though: writes go from Intercom to Pipedrive, and what comes back is display-only deal information in the inbox, not Pipedrive edits updating Intercom records or keeping the two tools' fields continuously matched in both directions.

[Setup guide: Intercom help: Pipedrive app ↗](https://www.intercom.com/help/en/articles/2535853-pipedrive-app)

Diagram of how Pipedrive and Intercom connect. Pipedrive: Lite plan · $140/mo for 10 seats. Intercom: Essential plan · $290/mo for 10 seats. Intercom to Pipedrive: deals and conversations. Pipedrive to Intercom: deal details in the inbox. Native app, 1-way, no connector fee.

Diagram: how Pipedrive and Intercom connect, a native app. Drawn from the facts on this page.

 

### How do you set up Pipedrive + Intercom?

1. In Intercom, go to the App Store, click the Pipedrive app, then Install now. Alternatively install from Pipedrive's Marketplace: click install now and authorise access.
2. Connect and authorise your Pipedrive account when asked.
3. Add the External profiles add-on to the Inbox — this is required before the Create Deal button appears.
4. Open a lead or user profile and click Create Deal. The deal lands in the first stage of your default pipeline; if the lead is not yet a Pipedrive person, one is created.
5. Hover the lead's Pipedrive profile in the inbox to see deal name, stage and status, and check the Deal or Person activity feed in Pipedrive for synced conversation transcripts.

Steps follow [Intercom help's setup guide ↗](https://www.intercom.com/help/en/articles/2535853-pipedrive-app), read Dec 20, 2026.

### What syncs between Pipedrive and Intercom, and its limits

Deal creation sends the lead's name and email only, always into the first stage of your default pipeline — there is no pipeline or stage picker and no deal value — and if the lead is not yet a Pipedrive person, one is created. Conversations sync only if the Intercom user exists in Pipedrive with a matching email, and only conversations after connection, with no backfill; a deal is not required for conversation sync. Hovering the lead's Pipedrive profile in the inbox shows the deal name, stage and status.

### What it costs to connect Pipedrive and Intercom

This page models Pipedrive Lite ($140 for 10 seats) plus Intercom Essential ($290 for 10 seats): $430/mo, incremental $0, no middleware, and the app itself is $0. Billing basis conflicts with the page label: Lite $14/seat is an annual-billing rate (monthly billing $24/seat, which alone would add $100/mo), and Dec 2026 readings conflict on whether Intercom's $29/seat is monthly or annual-billing list, so $430 is an annual-billing-style modelled total, not a confirmed month-to-month price. Model your own team size in the [Pipedrive + Intercom integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=pipedrive&b=intercom&seats=10).

Sources (checked Dec 20, 2026): [Intercom help: Pipedrive app ↗](https://www.intercom.com/help/en/articles/2535853-pipedrive-app) · [Pipedrive Marketplace: Intercom ↗](https://www.pipedrive.com/marketplace/app/intercom/dc268663d92c527d) · [Pipedrive pricing ↗](https://www.pipedrive.com/pricing)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $430.00/mo ($5,160.00/yr)** for a 10-seat team —
Pipedrive 'Lite' ($140.00/mo) + Intercom 'Essential' ($290.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($440.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for Pipedrive + Intercom

The native connector is the cheapest route here. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: Pipedrive + Intercom: monthly cost for 10 seats by route: Native connector $430.00; Make Core route $440.59; Zapier Professional route $459.99

Monthly cost for 10 seats by route, Pipedrive + Intercom.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Pipedrive + Intercom connector | Pipedrive 'Lite' + Intercom 'Essential' | $430.00 | 1-way (Intercom → Pipedrive) + inbox deal view |
| Make Core on the cheapest API plans | Pipedrive 'Lite' + Intercom 'Essential' + Make | $440.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | Pipedrive 'Lite' + Intercom 'Essential' + Zapier | $459.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Pipedrive + Intercom integration cost summary: $430 a month for 10 seats, nothing extra to connect; plans needed: Pipedrive Lite and Intercom Essential](https://stackcostmatrix.com/og/pipedrive-and-intercom.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Lite' / 'Essential' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 20, 2026; prices: Dec 2, 2026 (exceptions listed at the top) · Sources linked below.

## ! Plan requirements

Requires Pipedrive on the 'Lite' plan or higher — Requires Intercom on the 'Essential' plan or higher.

Pipedrive minimum tier
:   'Lite'

Intercom minimum tier
:   'Essential'

Middleware fee
:   None

No hidden cost: the native connector works on Pipedrive 'Lite' and Intercom 'Essential', so connecting them adds nothing to what you already pay for the two tools.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Pipedrive | Intercom |
| --- | --- | --- |
| Connection type | Native   Source: [Pipedrive docs ↗](https://developers.pipedrive.com/docs/api/v1) · [Intercom docs ↗](https://developers.intercom.com/) · Verified Nov 12, 2026 | |
| Data sync direction | 1-way (Intercom → Pipedrive) + inbox deal view | |
| Setup time | Under 1 hour (difficulty 1/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Pipedrive API docs ↗](https://developers.pipedrive.com/docs/api/v1) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Intercom API docs ↗](https://developers.intercom.com/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Lite') 20 req/2 s · daily budget ×1 Source: [Pipedrive developers: Rate limiting ↗](https://pipedrive.readme.io/docs/core-api-concepts-rate-limiting) · Verified Nov 3, 2026 | Yes  ('Essential') Paid workspaces Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 |
| Webhook support at required tier | Yes  ('Lite') Source: [Pipedrive: Automations webhook requests ↗](https://support.pipedrive.com/en/article/automations-webhook-requests) · Verified Nov 3, 2026 | Yes  ('Essential') Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Pipedrive API access by plan](https://stackcostmatrix.com/pipedrive-api-access/) and [Intercom API access by plan](https://stackcostmatrix.com/intercom-api-access/).

[Visit Pipedrive](https://stackcostmatrix.com/go/pipedrive)  [Visit Intercom](https://stackcostmatrix.com/go/intercom)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Pipedrive + Intercom integration: frequently asked questions

### What are the minimum plan tiers required for the Pipedrive + Intercom integration?

To unlock the native integration, Pipedrive must be on the 'Lite' plan or higher and Intercom must be on the 'Essential' plan or higher. Those are each tool's cheapest plan with API access (Pipedrive 'Lite' at $140/mo and Intercom 'Essential' at $290/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Pipedrive + Intercom stack cost per month for a 10-person team?

At 10 seats with the required tiers (Pipedrive 'Lite' + Intercom 'Essential'), the stack costs $430.00 per month.

### Is the Pipedrive + Intercom integration native, and would Make or Zapier be cheaper?

The Pipedrive + Intercom connection is native — no third-party middleware subscription is required. Make would cost about $440.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the Pipedrive + Intercom integration?

The External profiles add-on must be added to the Inbox before the Create Deal button appears. Neither Intercom's article nor the Marketplace listing names a plan gate, so Pipedrive Lite and Intercom Essential here are cheapest-plan assumptions, not vendor-stated requirements. One point is unverified: whether conversations after a deal is created attach to that deal or only to the person — Intercom's help points to the Deal or Person activity feed, but its detailed sync table was not readable, so this page does not promise deal-level attachment.

## Integrations related to Pipedrive + Intercom

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 11 Pipedrive integrations](https://stackcostmatrix.com/pipedrive-integrations-cost/) and [all 8 Intercom integrations](https://stackcostmatrix.com/intercom-integrations-cost/).

- [Pipedrive + Zendesk](https://stackcostmatrix.com/stack/pipedrive-and-zendesk/): Native, $690.00 a month for 10 seats
- [Pipedrive + Mailchimp](https://stackcostmatrix.com/stack/pipedrive-and-mailchimp/): Native, $390.00 a month for 10 seats
- [Pipedrive + Slack](https://stackcostmatrix.com/stack/pipedrive-and-slack/): Native, $390.00 a month for 10 seats
- [Intercom + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/intercom-and-salesforce/): Native, $2,240.00 a month for 10 seats
- [Intercom + HubSpot](https://stackcostmatrix.com/stack/intercom-and-hubspot/): Native, $290.00 a month for 10 seats
- [Intercom + ActiveCampaign](https://stackcostmatrix.com/stack/intercom-and-activecampaign/): Middleware, $315.59 a month for 10 seats

Pipedrive + Intercom is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 20, 2026; prices: Dec 2, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Pipedrive official pricing ↗](https://www.pipedrive.com/pricing)
- [Pipedrive API / developer docs ↗](https://developers.pipedrive.com/docs/api/v1)
- [Intercom official pricing ↗](https://www.intercom.com/pricing)
- [Intercom API / developer docs ↗](https://developers.intercom.com/)
