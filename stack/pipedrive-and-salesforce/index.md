# Pipedrive + Salesforce Sales Cloud Integration (2026): How It Works, Setup & True Cost

> How the Pipedrive + Salesforce Sales Cloud integration works and how to set it up, plus the plans it needs and the 10-seat cost ($1,400.59/mo).

Source page: https://stackcostmatrix.com/stack/pipedrive-and-salesforce/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Pipedrive + Salesforce Sales Cloud 

Neither vendor builds a connector for the other, so Make bridges both APIs one scenario at a time. Salesforce now headlines the modelled tier as Pro Suite, its $100/user price and Pipedrive Lite at $14/seat are annual-billing rates, and the tier needs the paid $25/user/mo Web Services API add-on, which is the real hidden cost inside the total. Requires Pipedrive on the 'Lite' plan and Salesforce Sales Cloud on the 'Professional' plan. Route it through Make ($10.59/mo).

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 20, 2026 · Prices checked · Nov 3, 2026 (Pipedrive prices: from an indexed copy of its pricing page; Salesforce prices: Oct 17, 2026; Make fee: $9 annual price Oct 17, 2026; $10.59 monthly price from third-party pricing reviews, Nov 3, 2026, as make.com blocks automated checks) · Setup steps: Dec 20, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Pipedrive and Salesforce Sales Cloud

**Does Pipedrive integrate with Salesforce Sales Cloud?** No native integration: neither Pipedrive nor Salesforce builds a connector for the other. Make, or a similar middleware tool, bridges both APIs — for example, a new Pipedrive deal or person creates a Salesforce lead, contact or opportunity. Each scenario runs one way, so keeping both CRMs in step needs one scenario per direction, plus your own deduplication and stage mapping. The expensive part is not Make; it is Salesforce API access, which the modelled Salesforce tier only gets through a paid add-on that is easy to miss when comparing the two CRMs.

[Setup guide: Make: Salesforce and Pipedrive integration ↗](https://www.make.com/integrations/salesforce/pipedrive)

Diagram of how Pipedrive and Salesforce Sales Cloud connect. Pipedrive: Lite plan · $140/mo for 10 seats. Salesforce Sales Cloud: Professional + API add-on · $1,250/mo for 10 seats. Pipedrive sends a trigger (deal or person added) to Make Core ($10.59/mo), which performs an action in Salesforce Sales Cloud (create a lead or contact). Each automation runs one way.

Diagram: how Pipedrive and Salesforce Sales Cloud connect, through Make Core, shown with the example automation described above. Drawn from the facts on this page.

 

### How do you set up Pipedrive + Salesforce Sales Cloud?

1. Confirm Salesforce API access first: higher editions include it, while the Professional tier needs the paid Web Services API add-on. Without API access the Make connection cannot work.
2. In Make, create a scenario and add a Salesforce module; click Create a connection, choose the connection type, indicate production or sandbox, save, and authorize. This Make click-path is modelled from the integration listing rather than verified step by step.
3. Add a Pipedrive CRM module and connect Pipedrive the same way, by OAuth or API token.
4. Pick the trigger in the source CRM, for example a new or updated Pipedrive deal, and the action in the other CRM, then map fields and add a search step so existing records update instead of duplicating.
5. Test with Run once, check the record in the destination CRM, then activate. Repeat mirrored for the reverse direction if you need both ways.

Steps follow [Make's setup guide ↗](https://www.make.com/integrations/salesforce/pipedrive), read Dec 20, 2026.

### What syncs between Pipedrive and Salesforce Sales Cloud, and its limits

Whatever you map moves: persons and contacts, organizations and accounts, deals and opportunities, leads and activities can all be carried across by a scenario. There is no automatic two-way sync, conflict resolution or stage mapping — you design the trigger, the action, the field mapping and the search step that updates an existing record instead of duplicating it. Pipedrive API rate limits rise with plan, and Make usage billing grows with volume, so a busy two-CRM setup costs more than the base Make plan.

### What it costs to connect Pipedrive and Salesforce Sales Cloud

This page models Pipedrive Lite with Salesforce Professional through Make Core: $1,400.59/mo for 10 seats. The real hidden cost is the Salesforce API add-on, $25/user/mo or $250/mo at 10 users, buried inside the $1,250 Salesforce line — the $10.59 incremental figure is only Make. Billing bases are mixed: Pipedrive Lite at $14/seat and Salesforce at $100/user are annual-billing prices, not monthly, and Salesforce now calls the tier Pro Suite. Model your own team size in the [Pipedrive + Salesforce Sales Cloud integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=pipedrive&b=salesforce&seats=10).

Sources (checked Dec 20, 2026): [Make: Salesforce and Pipedrive integration ↗](https://www.make.com/integrations/salesforce/pipedrive) · [Salesforce: Sales Cloud pricing ↗](https://www.salesforce.com/sales/cloud/?bc=SOC&d=cta-body-promo-8)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Middleware integration costs $1,400.59/mo ($16,807.08/yr)** for a 10-seat team —
Pipedrive 'Lite' ($140.00/mo) + Salesforce Sales Cloud 'Professional' ($1,250.00/mo)
+ $10.59/mo middleware. No native connector exists for this pair.
Salesforce's $1,250.00 is the Professional plan ($100/user) plus the API add-on, which Salesforce sells through an account executive; this page models it at $25/user ($250 at 10 seats).

 

## Native vs middleware for Pipedrive + Salesforce Sales Cloud

There's no native Pipedrive + Salesforce Sales Cloud connector, so a connector such as Make or Zapier is the integration rather than an alternative. Each automation runs one way (a trigger in one tool, an action in the other), and the connector's bill grows with the number of tasks or operations you run.

Chart: Pipedrive + Salesforce Sales Cloud: monthly cost for 10 seats by route: Make Core (modeled here) $1,400.59; Zapier Professional instead $1,419.99

Monthly cost for 10 seats by route, Pipedrive + Salesforce Sales Cloud.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Make Core (modeled here) | Pipedrive 'Lite' + Salesforce Sales Cloud 'Professional' | $1,400.59 | 1-way per automation |
| Zapier Professional instead | Pipedrive 'Lite' + Salesforce Sales Cloud 'Professional' | $1,419.99 | 1-way per automation |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Pipedrive + Salesforce Sales Cloud integration cost summary: $1,400.59 a month for 10 seats, $10.59 of it is the hidden cost to connect; plans needed: Pipedrive Lite and Salesforce Sales Cloud Professional](https://stackcostmatrix.com/og/pipedrive-and-salesforce.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Lite' / 'Professional' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** No native app — connected via middleware.

Requirements checked: Dec 20, 2026; prices: Nov 3, 2026 (exceptions listed at the top) · Sources linked below.

## ! Hidden Cost Trap

Requires Pipedrive on the 'Lite' plan or higher — Requires Salesforce Sales Cloud on the 'Professional' plan or higher — Plus $10.59/month middleware on top of both tools.

Pipedrive minimum tier
:   'Lite'

Salesforce Sales Cloud minimum tier
:   'Professional'

Middleware fee
:   $10.59/mo

The hidden cost here is the connector: there's no native Pipedrive + Salesforce Sales Cloud app, so you pay for Make Core ($10.59/mo) on top of both tools.

 [Connect Pipedrive + Salesforce Sales Cloud via Make.com — the middleware this integration runs on](https://stackcostmatrix.com/go/make) 

Affiliate link — we may earn a commission at no extra cost to you.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Pipedrive | Salesforce Sales Cloud |
| --- | --- | --- |
| Connection type | Middleware   Source: [Pipedrive docs ↗](https://developers.pipedrive.com/docs/api/v1) · [Salesforce Sales Cloud docs ↗](https://developer.salesforce.com/) · Verified Nov 4, 2026 | |
| Data sync direction | 1-way (trigger → action) | |
| Setup time | Under 1 hour (difficulty 1/5) | |
| Native integration supported | No — requires middleware (Zapier / Make) | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Pipedrive API docs ↗](https://developers.pipedrive.com/docs/api/v1) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Salesforce Sales Cloud API docs ↗](https://developer.salesforce.com/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Lite') 20 req/2 s · daily budget ×1 Source: [Pipedrive developers: Rate limiting ↗](https://pipedrive.readme.io/docs/core-api-concepts-rate-limiting) · Verified Nov 3, 2026 | Yes  ('Professional') Web Services API add-on (modeled at $25/user) Source: [Salesforce developers: Supported editions ↗](https://developer.salesforce.com/docs/platform/api-rest/guide/intro-rest-compatible-editions.html) · Verified Nov 3, 2026 |
| Webhook support at required tier | Yes  ('Lite') Source: [Pipedrive: Automations webhook requests ↗](https://support.pipedrive.com/en/article/automations-webhook-requests) · Verified Nov 3, 2026 | No  ('Professional') Change Data Capture (Salesforce's change-event feed) isn't available on Professional, so sync runs through the REST API. Source: [Salesforce developers: Change Data Capture ↗](https://developer.salesforce.com/docs/atlas.en-us.change_data_capture.meta/change_data_capture/cdc_intro.htm) · Verified Nov 8, 2026 |

API and webhook access can change with the plan you are on: see [Pipedrive API access by plan](https://stackcostmatrix.com/pipedrive-api-access/) and [Salesforce API access by plan](https://stackcostmatrix.com/salesforce-api-access/).

[Visit Pipedrive](https://stackcostmatrix.com/go/pipedrive)  [Visit Salesforce Sales Cloud](https://stackcostmatrix.com/go/salesforce)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Pipedrive + Salesforce Sales Cloud integration: frequently asked questions

### What are the minimum plan tiers required for the Pipedrive + Salesforce Sales Cloud integration?

To unlock the integration, Pipedrive must be on the 'Lite' plan or higher and Salesforce Sales Cloud must be on the 'Professional' plan or higher. Those are each tool's cheapest plan with API access (Pipedrive 'Lite' at $140/mo and Salesforce Sales Cloud 'Professional' at $1,250/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Pipedrive + Salesforce Sales Cloud stack cost per month for a 10-person team?

At 10 seats with the required tiers (Pipedrive 'Lite' + Salesforce Sales Cloud 'Professional' + $10.59/month middleware), the stack costs $1,400.59 per month.

### Why does Pipedrive + Salesforce Sales Cloud need middleware, and what does it cost?

The Pipedrive + Salesforce Sales Cloud connection runs through middleware: neither vendor offers a native app for this pair, so this page models Make Core at $10.59 per month on top of both tools. Sync is one-way (a trigger in one tool runs an action in the other).

### What are the limitations of the Pipedrive + Salesforce Sales Cloud integration?

Salesforce API access is the hard gate: the modelled Professional tier needs the paid Web Services API add-on, and without API access the Make connection cannot work at all. Salesforce Change Data Capture is not on Professional, so change detection runs through the REST API and polling. Plan naming has also moved: Salesforce now headlines this tier as Pro Suite, and which of the renamed tiers include API access by default is unverified, so check your edition before building scenarios around it.

## Integrations related to Pipedrive + Salesforce Sales Cloud

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 11 Pipedrive integrations](https://stackcostmatrix.com/pipedrive-integrations-cost/) and [all 13 Salesforce integrations](https://stackcostmatrix.com/salesforce-integrations-cost/).

- [HubSpot + Pipedrive](https://stackcostmatrix.com/stack/hubspot-and-pipedrive/): Middleware, $150.59 a month for 10 seats
- [ActiveCampaign + Pipedrive](https://stackcostmatrix.com/stack/activecampaign-and-pipedrive/): Native, $405.00 a month for 10 seats
- [Pipedrive + Mailchimp](https://stackcostmatrix.com/stack/pipedrive-and-mailchimp/): Native, $390.00 a month for 10 seats
- [HubSpot + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/hubspot-and-salesforce/): Native, $1,750.00 a month for 10 seats
- [Salesforce Sales Cloud + Mailchimp](https://stackcostmatrix.com/stack/salesforce-and-mailchimp/): Middleware, $1,295.00 a month for 10 seats
- [Intercom + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/intercom-and-salesforce/): Native, $2,240.00 a month for 10 seats

Pipedrive + Salesforce Sales Cloud is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 20, 2026; prices: Nov 3, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Pipedrive official pricing ↗](https://www.pipedrive.com/pricing)
- [Pipedrive API / developer docs ↗](https://developers.pipedrive.com/docs/api/v1)
- [Salesforce Sales Cloud official pricing ↗](https://www.salesforce.com/sales/pricing/)
- [Salesforce Sales Cloud API / developer docs ↗](https://developer.salesforce.com/)
