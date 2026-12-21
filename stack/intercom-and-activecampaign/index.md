# Intercom + ActiveCampaign Integration (2026): How It Works, Setup & True Cost

> How the Intercom + ActiveCampaign integration works and how to set it up, plus the plans it needs and the 10-seat cost ($315.59/mo).

Source page: https://stackcostmatrix.com/stack/intercom-and-activecampaign/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Intercom + ActiveCampaign 

There is no native Intercom–ActiveCampaign app: ActiveCampaign's listing describes creating or updating a contact when a new email address is added to an Intercom lead, and ActiveCampaign's own content says that runs through Zapier. This page models the cheaper Make route instead, one-way per automation, and no longer claims inclusion on every ActiveCampaign plan, which the listing does not state. Requires Intercom on the 'Essential' plan and ActiveCampaign on the 'Starter' plan. Route it through Make Core ($10.59/mo, or $9/mo billed annually).

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 20, 2026 · Prices checked · Dec 2, 2026 (Make fee: $9 annual price Oct 17, 2026; $10.59 monthly price from third-party pricing reviews, Nov 3, 2026, as make.com blocks automated checks) · Setup steps: Dec 20, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Intercom and ActiveCampaign

**Does Intercom integrate with ActiveCampaign?** No, there is no native Intercom–ActiveCampaign app. ActiveCampaign's app listing describes one automation — create or update an ActiveCampaign contact when a new email address is added to a lead in Intercom — and ActiveCampaign's own comparison content says that runs through Zapier. This page models the same job in Make instead, because Make Core is cheaper than Zapier Professional: an Intercom Watch Events trigger feeding an ActiveCampaign Create or Update a Contact action. Either way it is one-way per automation, Intercom event in and ActiveCampaign contact out, with nothing flowing back unless you build a second automation.

[Setup guide: ActiveCampaign: Intercom integration ↗](https://www.activecampaign.com/apps/intercom-integration)

Diagram of how Intercom and ActiveCampaign connect. Intercom: Essential plan · $290/mo for 10 seats. ActiveCampaign: Starter plan · $15/mo for 10 seats. Intercom sends a trigger (lead gets an email address) to Make Core ($10.59/mo), which performs an action in ActiveCampaign (create or update the contact). Each automation runs one way.

Diagram: how Intercom and ActiveCampaign connect, through Make Core, shown with the example automation described above. Drawn from the facts on this page.

 

### How do you set up Intercom + ActiveCampaign?

1. In Make, create a scenario and add the Intercom Watch Events trigger, which Make lists as receiving notifications for all events.
2. Create the Intercom connection, name it, save, and authorise on intercom.com when redirected; if the module shows an instant or webhook tag, create the webhook first. Exact button labels were unverified against Make's app guide in this pass.
3. Add an ActiveCampaign Create or Update a Contact module and connect it with your ActiveCampaign API key and the account name from your API URL (Settings, then Developer, in ActiveCampaign).
4. Map the Intercom lead's email (the required match key) and name into the contact fields, and add a filter so the scenario only runs when an email address is present.
5. Run once to test with a real lead, check the contact in ActiveCampaign, then switch the scenario on. It fires from the Intercom webhook event; there is no 15-minute polling interval to set on this trigger.

Steps follow [Make's setup guide ↗](https://apps.make.com/intercom), read Dec 20, 2026.

### What syncs between Intercom and ActiveCampaign, and its limits

Only what you map moves, typically the lead's email and name, with email as the required match key for creating or updating the contact. No conversations, tags or company data move unless you add modules for them, and nothing flows back from ActiveCampaign to Intercom without a second scenario. Watch Events is a webhook trigger, so the scenario runs when Intercom sends the event rather than on a polling interval; add a filter so it only runs when an email address is present. Matching and duplicate handling are your scenario's responsibility, not a maintained sync's.

### What it costs to connect Intercom and ActiveCampaign

This page models Intercom Essential ($290 for 10 seats) plus ActiveCampaign Starter ($15) plus Make Core ($10.59): $315.59/mo, an incremental $10.59; the Zapier Professional route would be $334.99/mo. Billing basis conflicts with the page label: Starter $15 is an annual-billing rate (monthly billing $19), and Dec 2026 readings conflict on whether Intercom's $29/seat is the monthly or the annual-billing list price, so treat $315.59 as the modelled total, not a confirmed month-to-month price. Fin AI outcome fees are excluded. Model your own team size in the [Intercom + ActiveCampaign integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=intercom&b=activecampaign&seats=10).

Sources (checked Dec 20, 2026): [ActiveCampaign: Intercom integration ↗](https://www.activecampaign.com/apps/intercom-integration) · [ActiveCampaign: best customer service software (Zapier route) ↗](https://www.activecampaign.com/blog/best-customer-service-software) · [Make: Intercom integration ↗](https://www.make.com/integrations/intercom) · [Make: ActiveCampaign app ↗](https://apps.make.com/activecampaign)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Middleware integration costs $315.59/mo ($3,787.08/yr)** for a 10-seat team —
Intercom 'Essential' ($290.00/mo) + ActiveCampaign 'Starter' ($15.00/mo)
+ $10.59/mo middleware. No native connector exists for this pair.

 

## Native vs middleware for Intercom + ActiveCampaign

There's no native Intercom + ActiveCampaign connector, so a connector such as Make or Zapier is the integration rather than an alternative. Each automation runs one way (a trigger in one tool, an action in the other), and the connector's bill grows with the number of tasks or operations you run.

Chart: Intercom + ActiveCampaign: monthly cost for 10 seats by route: Make Core (modeled here) $315.59; Zapier Professional instead $334.99

Monthly cost for 10 seats by route, Intercom + ActiveCampaign.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Make Core (modeled here) | Intercom 'Essential' + ActiveCampaign 'Starter' | $315.59 | 1-way per automation |
| Zapier Professional instead | Intercom 'Essential' + ActiveCampaign 'Starter' | $334.99 | 1-way per automation |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Intercom + ActiveCampaign integration cost summary: $315.59 a month for 10 seats, $10.59 of it is the hidden cost to connect; plans needed: Intercom Essential and ActiveCampaign Starter](https://stackcostmatrix.com/og/intercom-and-activecampaign.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Essential' / 'Starter' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** No native app — connected via middleware.

Requirements checked: Dec 20, 2026; prices: Dec 2, 2026 (exceptions listed at the top) · Sources linked below.

## ! Hidden Cost Trap

Requires Intercom on the 'Essential' plan or higher — Requires ActiveCampaign on the 'Starter' plan or higher — Plus $10.59/month middleware on top of both tools.

Intercom minimum tier
:   'Essential'

ActiveCampaign minimum tier
:   'Starter'

Middleware fee
:   $10.59/mo

The hidden cost here is the connector: there's no native Intercom + ActiveCampaign app, so you pay for Make Core ($10.59/mo) on top of both tools.

 [Connect Intercom + ActiveCampaign via Make.com — the middleware this integration runs on](https://stackcostmatrix.com/go/make) 

Affiliate link — we may earn a commission at no extra cost to you.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Intercom | ActiveCampaign |
| --- | --- | --- |
| Connection type | Middleware   Source: [Intercom docs ↗](https://developers.intercom.com/) · [ActiveCampaign docs ↗](https://developers.activecampaign.com/) · Verified Nov 12, 2026 | |
| Data sync direction | 1-way (trigger → action) | |
| Setup time | Under 1 hour (difficulty 1/5) | |
| Native integration supported | No — requires middleware (Zapier / Make) | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Intercom API docs ↗](https://developers.intercom.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [ActiveCampaign API docs ↗](https://developers.activecampaign.com/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Essential') Paid workspaces Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 | Yes  ('Starter') Source: [ActiveCampaign: Getting started with the API ↗](https://help.activecampaign.com/hc/en-us/articles/207317590) · Verified Nov 3, 2026 |
| Webhook support at required tier | Yes  ('Essential') Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 | Yes  ('Starter') Source: [ActiveCampaign: Use webhooks ↗](https://help.activecampaign.com/hc/en-us/articles/115001403484) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Intercom API access by plan](https://stackcostmatrix.com/intercom-api-access/) and [ActiveCampaign API access by plan](https://stackcostmatrix.com/activecampaign-api-access/).

[Visit Intercom](https://stackcostmatrix.com/go/intercom)  [Visit ActiveCampaign](https://stackcostmatrix.com/go/activecampaign)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Intercom + ActiveCampaign integration: frequently asked questions

### What are the minimum plan tiers required for the Intercom + ActiveCampaign integration?

To unlock the integration, Intercom must be on the 'Essential' plan or higher and ActiveCampaign must be on the 'Starter' plan or higher. Those are each tool's cheapest plan with API access (Intercom 'Essential' at $290/mo and ActiveCampaign 'Starter' at $15/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Intercom + ActiveCampaign stack cost per month for a 10-person team?

At 10 seats with the required tiers (Intercom 'Essential' + ActiveCampaign 'Starter' + $10.59/month middleware), the stack costs $315.59 per month.

### Why does Intercom + ActiveCampaign need middleware, and what does it cost?

The Intercom + ActiveCampaign connection runs through middleware: neither vendor offers a native app for this pair, so this page models Make Core at $10.59 per month on top of both tools. Sync is one-way (a trigger in one tool runs an action in the other).

### What are the limitations of the Intercom + ActiveCampaign integration?

ActiveCampaign's listing names no plan gate in the text readable on Dec 20, 2026, so the older claim that this is included on every ActiveCampaign plan is unverified and is no longer stated here; this page models ActiveCampaign Starter because Make's ActiveCampaign app needs a paid account, and Intercom Essential as the cheapest paid workspace. Exact Make connection button labels were also unverified in this pass. Connector usage bills by operations, so high lead volume can push you above the modelled Make Core tier.

## Integrations related to Intercom + ActiveCampaign

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 8 Intercom integrations](https://stackcostmatrix.com/intercom-integrations-cost/) and [all 10 ActiveCampaign integrations](https://stackcostmatrix.com/activecampaign-integrations-cost/).

- [Intercom + Mailchimp](https://stackcostmatrix.com/stack/intercom-and-mailchimp/): Native, $290.00 a month for 10 seats
- [Intercom + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/intercom-and-salesforce/): Native, $2,240.00 a month for 10 seats
- [Slack + Intercom](https://stackcostmatrix.com/stack/slack-and-intercom/): Native, $290.00 a month for 10 seats
- [Freshdesk + ActiveCampaign](https://stackcostmatrix.com/stack/freshdesk-and-activecampaign/): Middleware, $255.59 a month for 10 seats
- [ActiveCampaign + Slack](https://stackcostmatrix.com/stack/activecampaign-and-slack/): Native, $49.00 a month for 10 seats
- [ActiveCampaign + Calendly](https://stackcostmatrix.com/stack/activecampaign-and-calendly/): Native, $169.00 a month for 10 seats

Intercom + ActiveCampaign is also covered in the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 20, 2026; prices: Dec 2, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Intercom official pricing ↗](https://www.intercom.com/pricing)
- [Intercom API / developer docs ↗](https://developers.intercom.com/)
- [ActiveCampaign official pricing ↗](https://www.activecampaign.com/pricing)
- [ActiveCampaign API / developer docs ↗](https://developers.activecampaign.com/)
