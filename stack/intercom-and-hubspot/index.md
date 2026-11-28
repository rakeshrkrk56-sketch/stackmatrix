# Intercom + HubSpot Integration (2026): How It Works, Setup & True Cost

> How the Intercom + HubSpot integration works, how to set it up, and the plans it needs: Intercom Essential + HubSpot Free, $390/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/intercom-and-hubspot/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Intercom + HubSpot 

Intercom's HubSpot app works on Intercom Essential and any HubSpot plan, but it only syncs one way, from Intercom into HubSpot. Requires Intercom on the 'Essential' plan and HubSpot on the 'Free' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Nov 3, 2026 · Prices checked · Nov 28, 2026 · Setup steps: Nov 10, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How the Intercom + HubSpot integration works

**Does Intercom integrate with HubSpot?** Yes. Intercom's HubSpot app, available on Intercom's Essential, Advanced and Expert plans, sends leads from Intercom to HubSpot as contacts and logs their conversations on the HubSpot timeline.

Intercom's HubSpot app sends leads captured in Intercom to HubSpot as contacts and logs Intercom conversations on their HubSpot activity timeline, so sales can pick up where a chat left off.

[Setup guide: Intercom: HubSpot app ↗](https://www.intercom.com/help/en/articles/2128216-hubspot-app)

Diagram of how Intercom and HubSpot connect. Intercom: Essential plan · $390/mo for 10 seats. HubSpot: Free plan · $0/mo for 10 seats. Intercom to HubSpot: leads as contacts, conversations logged. Native app, 1-way, no connector fee.

Diagram: how Intercom and HubSpot connect, a native app. Drawn from the facts on this page.

 

### How do you set up Intercom + HubSpot?

1. Make sure you have admin access in HubSpot.
2. In Intercom, open the App Store, find HubSpot and click Install now.
3. Connect your HubSpot account when prompted.
4. In App Store > HubSpot > Settings, choose how leads and their conversations are sent to HubSpot.

Steps follow [Intercom's setup guide ↗](https://www.intercom.com/help/en/articles/2128216-hubspot-app), read Nov 10, 2026.

**Limitations:** It only sends data one way, from Intercom to HubSpot. Customer replies sync in real time but teammate replies sync only once the conversation is closed, and company attributes other than the company name aren't sent. For HubSpot data in Intercom you need HubSpot's separate Data Sync app.

Sources (checked Nov 3, 2026; setup guide read again for the steps on Nov 10, 2026): [Intercom: HubSpot app ↗](https://www.intercom.com/help/en/articles/2128216-hubspot-app) · [HubSpot Marketplace: Intercom ↗](https://ecosystem.hubspot.com/marketplace/listing/intercom)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $390.00/mo ($4,680.00/yr)** for a 10-seat team —
Intercom 'Essential' ($390.00/mo) + HubSpot 'Free' ($0.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($400.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for Intercom + HubSpot

The native connector is the cheapest route here. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: Intercom + HubSpot: monthly cost for 10 seats by route: Native connector $390.00; Make Core route $400.59; Zapier Professional route $419.99

Monthly cost for 10 seats by route, Intercom + HubSpot.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Intercom + HubSpot connector | Intercom 'Essential' + HubSpot 'Free' | $390.00 | 1-way (Intercom → HubSpot) |
| Make Core on the cheapest API plans | Intercom 'Essential' + HubSpot 'Free' + Make | $400.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | Intercom 'Essential' + HubSpot 'Free' + Zapier | $419.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Intercom + HubSpot integration cost summary: $390 a month for 10 seats, nothing extra to connect; plans needed: Intercom Essential and HubSpot Free](https://stackcostmatrix.com/og/intercom-and-hubspot.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Essential' / 'Free' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Nov 3, 2026; prices: Nov 28, 2026 · Sources linked below.

## ! Plan requirements

Requires Intercom on the 'Essential' plan or higher — Requires HubSpot on the 'Free' plan or higher.

Intercom minimum tier
:   'Essential'

HubSpot minimum tier
:   'Free'

Middleware fee
:   None

No hidden cost: the native connector works on Intercom 'Essential' and HubSpot 'Free', so connecting them adds nothing to what you already pay for the two tools.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Intercom | HubSpot |
| --- | --- | --- |
| Connection type | Native   Source: [Intercom docs ↗](https://developers.intercom.com/) · [HubSpot docs ↗](https://developers.hubspot.com/docs/api/overview) · Verified Nov 3, 2026 | |
| Data sync direction | 1-way (Intercom → HubSpot) | |
| Setup time | Half a day (difficulty 3/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Intercom API docs ↗](https://developers.intercom.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [HubSpot API docs ↗](https://developers.hubspot.com/docs/api/overview) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Essential') Paid workspaces Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 | Yes  ('Free') 100 req/10 s · 250,000/day (private apps) Source: [HubSpot developers: Usage guidelines ↗](https://developers.hubspot.com/docs/developer-tooling/platform/usage-guidelines) · Verified Nov 3, 2026 |
| Webhook support at required tier | Yes  ('Essential') Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 | No  ('Free') Workflow webhooks need Data Hub Professional Source: [HubSpot KB: Webhooks in workflows ↗](https://knowledge.hubspot.com/workflows/how-do-i-use-webhooks-with-hubspot-workflows) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Intercom API access by plan](https://stackcostmatrix.com/intercom-api-access/) and [HubSpot API access by plan](https://stackcostmatrix.com/hubspot-api-access/).

[Visit Intercom](https://stackcostmatrix.com/go/intercom)  [Visit HubSpot](https://stackcostmatrix.com/go/hubspot)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Intercom + HubSpot integration: frequently asked questions

### What are the minimum plan tiers required for the Intercom + HubSpot integration?

To unlock the native integration, Intercom must be on the 'Essential' plan or higher and HubSpot must be on the 'Free' plan or higher. Those are each tool's cheapest plan with API access (Intercom 'Essential' at $390/mo and HubSpot 'Free' at $0/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Intercom + HubSpot stack cost per month for a 10-person team?

At 10 seats with the required tiers (Intercom 'Essential' + HubSpot 'Free'), the stack costs $390.00 per month.

### Is the Intercom + HubSpot integration native, and would Make or Zapier be cheaper?

The Intercom + HubSpot connection is native — no third-party middleware subscription is required. Make would cost about $400.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the Intercom + HubSpot integration?

It only sends data one way, from Intercom to HubSpot. Customer replies sync in real time but teammate replies sync only once the conversation is closed, and company attributes other than the company name aren't sent. For HubSpot data in Intercom you need HubSpot's separate Data Sync app.

## Integrations related to Intercom + HubSpot

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 8 Intercom integrations](https://stackcostmatrix.com/intercom-integrations-cost/) and [all 16 HubSpot integrations](https://stackcostmatrix.com/hubspot-integrations-cost/).

- [Pipedrive + Intercom](https://stackcostmatrix.com/stack/pipedrive-and-intercom/): Native, $530.00 a month for 10 seats
- [Intercom + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/intercom-and-salesforce/): Native, $2,240.00 a month for 10 seats
- [Intercom + Stripe](https://stackcostmatrix.com/stack/intercom-and-stripe/): Native, $390.00 a month for 10 seats
- [HubSpot + Zendesk](https://stackcostmatrix.com/stack/hubspot-and-zendesk/): Native, $690.00 a month for 10 seats
- [Freshdesk + HubSpot](https://stackcostmatrix.com/stack/freshdesk-and-hubspot/): Native, $230.00 a month for 10 seats
- [HubSpot + Slack](https://stackcostmatrix.com/stack/hubspot-and-slack/): Native, $0.00 a month for 10 seats

Intercom + HubSpot is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/), the guide to [which HubSpot integrations need Professional](https://stackcostmatrix.com/hubspot-professional-integrations/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Nov 3, 2026; prices: Nov 28, 2026

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Intercom official pricing ↗](https://www.intercom.com/pricing)
- [Intercom API / developer docs ↗](https://developers.intercom.com/)
- [HubSpot official pricing ↗](https://www.hubspot.com/pricing)
- [HubSpot API / developer docs ↗](https://developers.hubspot.com/docs/api/overview)
