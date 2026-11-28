# HubSpot + Pipedrive Integration Cost (2026): True Price, Minimum Plan & Hidden API Fees

> HubSpot + Pipedrive runs via middleware (+$10.59/mo) on HubSpot Free and Pipedrive Lite: $150.59/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/hubspot-and-pipedrive/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / HubSpot + Pipedrive 

Pipedrive opens its REST API on every plan including Lite ($14/seat), and HubSpot Free includes API access — so middleware (Make or Zapier) syncs contacts and deals both ways without forcing a tier upgrade on either side. Minimum viable stack: HubSpot 'Free' + Pipedrive 'Lite' + ~$10.59/mo middleware ($9/mo billed annually).

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Nov 3, 2026 · Prices checked · Nov 28, 2026 (Pipedrive prices: from an indexed copy of its pricing page; Make fee: $9 annual price Oct 17, 2026; $10.59 monthly price from third-party pricing reviews, Nov 3, 2026, as make.com blocks automated checks) · Setup steps: Nov 11, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How the HubSpot + Pipedrive integration works

There's no first-party integration that keeps HubSpot and Pipedrive in sync. HubSpot Smart Transfer can import Pipedrive data into HubSpot, which suits a one-time move rather than running both CRMs side by side.

Diagram of how HubSpot and Pipedrive connect. HubSpot: Free plan · $0/mo for 10 seats. Pipedrive: Lite plan · $140/mo for 10 seats. Make Core ($10.59/mo) watches for a trigger in one tool and performs an action in the other. Each automation runs one way.

Diagram: how HubSpot and Pipedrive connect, through Make Core. Drawn from the facts on this page.

 

### How do you set up HubSpot + Pipedrive?

1. Log in to Make and create a scenario. Add a trigger module from the CRM you want to watch, for example the Pipedrive CRM module Watch Deals.
2. Connect Pipedrive: click Create a connection, click Save and sign in to Pipedrive if prompted.
3. Add a HubSpot CRM module for the action. Connect HubSpot: click Create a connection, click Save and sign in to HubSpot if prompted. A HubSpot Super Admin has to pre-approve the Make app first.
4. Fill in the action module's fields with values from the trigger.
5. Click Run once in the toolbar to test it, then activate the scenario with the ON/OFF button on its details page. It runs every 15 minutes by default; click Every 15 minutes on the toolbar to change that. Each scenario runs one way, so build a second one if you need the other direction.

Steps follow [Make's setup guide ↗](https://apps.make.com/pipedrive), read Nov 11, 2026.

**Limitations:** For ongoing sync you need middleware such as Make or Zapier, which works trigger by trigger; your real middleware bill depends on task volume.

[Setup guide: Make: Pipedrive app ↗](https://apps.make.com/pipedrive)

Sources (checked Nov 3, 2026; Make's guides for the steps read on Nov 11, 2026): [HubSpot: Supported apps for Smart Transfer ↗](https://knowledge.hubspot.com/integrations/supported-apps-for-hubspot-smart-transfer) · [Make: Pipedrive app ↗](https://apps.make.com/pipedrive) · [Make: HubSpot app ↗](https://apps.make.com/hubspotcrm) · [Make Help: Active and inactive scenarios ↗](https://help.make.com/active-and-inactive-scenarios) · [Make Help: Schedule a scenario ↗](https://help.make.com/schedule-a-scenario)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Middleware integration costs $150.59/mo ($1,807.08/yr)** for a 10-seat team —
HubSpot 'Free' ($0.00/mo) + Pipedrive 'Lite' ($140.00/mo)
+ $10.59/mo middleware. No native connector exists for this pair.

 

## Native vs middleware for HubSpot + Pipedrive

There's no native HubSpot + Pipedrive connector, so a connector such as Make or Zapier is the integration rather than an alternative. Each automation runs one way (a trigger in one tool, an action in the other), and the connector's bill grows with the number of tasks or operations you run.

Chart: HubSpot + Pipedrive: monthly cost for 10 seats by route: Make Core (modeled here) $150.59; Zapier Professional instead $169.99

Monthly cost for 10 seats by route, HubSpot + Pipedrive.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Make Core (modeled here) | HubSpot 'Free' + Pipedrive 'Lite' | $150.59 | 1-way per automation |
| Zapier Professional instead | HubSpot 'Free' + Pipedrive 'Lite' | $169.99 | 1-way per automation |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [HubSpot + Pipedrive integration cost summary: $150.59 a month for 10 seats, $10.59 of it is the hidden cost to connect; plans needed: HubSpot Free and Pipedrive Lite](https://stackcostmatrix.com/og/hubspot-and-pipedrive.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Free' / 'Lite' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** No native app — connected via middleware.

Requirements checked: Nov 3, 2026; prices: Nov 28, 2026 (exceptions listed at the top) · Sources linked below.

## ! Hidden Cost Trap

Requires HubSpot on the 'Free' plan or higher — Requires Pipedrive on the 'Lite' plan or higher — Plus $10.59/month middleware on top of both tools.

HubSpot minimum tier
:   'Free'

Pipedrive minimum tier
:   'Lite'

Middleware fee
:   $10.59/mo

The hidden cost here is the connector: there's no native HubSpot + Pipedrive app, so you pay for Make Core ($10.59/mo) on top of both tools.

 [Connect HubSpot + Pipedrive via Make.com — the middleware this integration runs on](https://stackcostmatrix.com/go/make) 

Affiliate link — we may earn a commission at no extra cost to you.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | HubSpot | Pipedrive |
| --- | --- | --- |
| Connection type | Middleware   Source: [HubSpot docs ↗](https://developers.hubspot.com/docs/api/overview) · [Pipedrive docs ↗](https://developers.pipedrive.com/docs/api/v1) · Verified Nov 3, 2026 | |
| Data sync direction | 1-way (trigger → action) | |
| Setup time | Half a day (difficulty 3/5) | |
| Native integration supported | No — requires middleware (Zapier / Make) | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [HubSpot API docs ↗](https://developers.hubspot.com/docs/api/overview) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Pipedrive API docs ↗](https://developers.pipedrive.com/docs/api/v1) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Free') 100 req/10 s · 250,000/day (private apps) Source: [HubSpot developers: Usage guidelines ↗](https://developers.hubspot.com/docs/developer-tooling/platform/usage-guidelines) · Verified Nov 3, 2026 | Yes  ('Lite') 20 req/2 s · daily budget ×1 Source: [Pipedrive developers: Rate limiting ↗](https://pipedrive.readme.io/docs/core-api-concepts-rate-limiting) · Verified Nov 3, 2026 |
| Webhook support at required tier | No  ('Free') Workflow webhooks need Data Hub Professional Source: [HubSpot KB: Webhooks in workflows ↗](https://knowledge.hubspot.com/workflows/how-do-i-use-webhooks-with-hubspot-workflows) · Verified Nov 3, 2026 | Yes  ('Lite') Source: [Pipedrive: Automations webhook requests ↗](https://support.pipedrive.com/en/article/automations-webhook-requests) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [HubSpot API access by plan](https://stackcostmatrix.com/hubspot-api-access/) and [Pipedrive API access by plan](https://stackcostmatrix.com/pipedrive-api-access/).

[Visit HubSpot](https://stackcostmatrix.com/go/hubspot)  [Visit Pipedrive](https://stackcostmatrix.com/go/pipedrive)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## HubSpot + Pipedrive integration: frequently asked questions

### What are the minimum plan tiers required for the HubSpot + Pipedrive integration?

To unlock the integration, HubSpot must be on the 'Free' plan or higher and Pipedrive must be on the 'Lite' plan or higher. Those are each tool's cheapest plan with API access (HubSpot 'Free' at $0/mo and Pipedrive 'Lite' at $140/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the HubSpot + Pipedrive stack cost per month for a 10-person team?

At 10 seats with the required tiers (HubSpot 'Free' + Pipedrive 'Lite' + $10.59/month middleware), the stack costs $150.59 per month.

### Why does HubSpot + Pipedrive need middleware, and what does it cost?

The HubSpot + Pipedrive connection runs through middleware: neither vendor offers a native app for this pair, so this page models Make Core at $10.59 per month on top of both tools. Sync is one-way (a trigger in one tool runs an action in the other).

### What are the limitations of the HubSpot + Pipedrive integration?

For ongoing sync you need middleware such as Make or Zapier, which works trigger by trigger; your real middleware bill depends on task volume.

## Integrations related to HubSpot + Pipedrive

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 16 HubSpot integrations](https://stackcostmatrix.com/hubspot-integrations-cost/) and [all 11 Pipedrive integrations](https://stackcostmatrix.com/pipedrive-integrations-cost/).

- [HubSpot + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/hubspot-and-salesforce/): Native, $1,750.00 a month for 10 seats
- [HubSpot + Stripe](https://stackcostmatrix.com/stack/hubspot-and-stripe/): Native, $0.00 a month for 10 seats
- [HubSpot + Mailchimp](https://stackcostmatrix.com/stack/hubspot-and-mailchimp/): Native, $20.00 a month for 10 seats
- [Pipedrive + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/pipedrive-and-salesforce/): Middleware, $1,400.59 a month for 10 seats
- [Pipedrive + Xero](https://stackcostmatrix.com/stack/pipedrive-and-xero/): Middleware, $177.59 a month for 10 seats
- [ActiveCampaign + Pipedrive](https://stackcostmatrix.com/stack/activecampaign-and-pipedrive/): Native, $405.00 a month for 10 seats

HubSpot + Pipedrive is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/), the guide to [which HubSpot integrations need Professional](https://stackcostmatrix.com/hubspot-professional-integrations/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Nov 3, 2026; prices: Nov 28, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [HubSpot official pricing ↗](https://www.hubspot.com/pricing)
- [HubSpot API / developer docs ↗](https://developers.hubspot.com/docs/api/overview)
- [Pipedrive official pricing ↗](https://www.pipedrive.com/pricing)
- [Pipedrive API / developer docs ↗](https://developers.pipedrive.com/docs/api/v1)
