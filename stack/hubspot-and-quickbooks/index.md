# HubSpot + QuickBooks Online Integration (2026): How It Works, Setup & True Cost

> How the HubSpot + QuickBooks Online integration works and how to set it up, plus the plans it needs and the 10-seat cost ($38/mo).

Source page: https://stackcostmatrix.com/stack/hubspot-and-quickbooks/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / HubSpot + QuickBooks Online 

HubSpot's own QuickBooks Online integration syncs contacts, products and invoices on every HubSpot plan, including the free CRM, and shows QuickBooks payments on HubSpot deals; it supports U.S. QuickBooks accounts only. Requires HubSpot on the 'Free' plan and QuickBooks Online on the 'Simple Start' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 19, 2026 · Prices checked · Dec 2, 2026 (QuickBooks prices: Nov 4, 2026) · Setup steps: Dec 19, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect HubSpot and QuickBooks Online

**Does HubSpot integrate with QuickBooks Online?** Yes. HubSpot builds its own QuickBooks Online app, installed from the HubSpot Marketplace. It syncs contacts with QuickBooks customers, products with Products & Services, invoices, and credit memos, in the direction you choose for each object, and shows QuickBooks payment information on related HubSpot deals.

[Setup guide: HubSpot: Connect HubSpot and QuickBooks Online ↗](https://knowledge.hubspot.com/integrations/connect-hubspot-and-quickbooks-online)

Diagram of how HubSpot and QuickBooks Online connect. HubSpot: Free plan · $0/mo for 10 seats. QuickBooks Online: Simple Start plan · $38/mo for 10 seats. Both ways: contacts, products, invoices. Native app, 2-way, no connector fee.

Diagram: how HubSpot and QuickBooks Online connect, a native app. Drawn from the facts on this page.

 

### How do you set up HubSpot + QuickBooks Online?

1. In HubSpot, click the Marketplace icon in the top navigation bar and select HubSpot Marketplace.
2. Search for QuickBooks Online, select the app, and click Install.
3. Click Connect to QuickBooks Online and enter your QuickBooks Online login details. A QuickBooks sandbox account cannot be connected.
4. Go to Settings > Integrations > Connected apps, click QuickBooks Online, and open the CRM syncs tab.
5. Click Set up your sync, choose the QuickBooks Online object to sync (the HubSpot object updates automatically), and use the sync-direction arrows to pick one-way or two-way.
6. Click Next, choose data conflict resolution (HubSpot data wins, or QuickBooks Online data wins), review the mapped fields and switch off any you do not want synced.
7. Review the recommended filters on the Limit screen, then turn the sync on. Repeat for each object you want to sync.

Steps follow [HubSpot's setup guide ↗](https://knowledge.hubspot.com/integrations/connect-hubspot-and-quickbooks-online), read Dec 19, 2026.

### What syncs between HubSpot and QuickBooks Online, and its limits

The sync pairs are Contact ⇔ Customer, Product ⇔ Products & Services, Invoice ⇔ Invoice, and Credit Memos ⇔ Credit Memos. HubSpot recommends syncing products one-way from QuickBooks Online to HubSpot; products are matched on SKU, and by default only products with an SKU sync. After the first sync, changes from HubSpot are detected within a few minutes and changes from QuickBooks every 30 minutes; a Sync now button forces an update. Limits that matter: the integration does not yet support non-U.S. QuickBooks Online accounts. Some edits to HubSpot-created invoices — adding or removing line items, changing pricing, removing a payment, adding tax — cannot be made in QuickBooks Online and must be made in HubSpot or the invoice fails to sync. Payments applied to more than one invoice do not sync to HubSpot, and only payments created after you connect the app sync. Adding your own field mappings needs Data Hub Starter, Professional, or Enterprise.

### What it costs to connect HubSpot and QuickBooks Online

Minimum plans on this page: HubSpot Free ($0) and QuickBooks Online Simple Start ($38/mo in the site data). For 10 seats the total is $38/mo, with no connector fee, because QuickBooks is priced per company, not per seat. The hidden costs are the U.S.-only account restriction and Data Hub if you need custom field mappings. Model your own team size in the [HubSpot + QuickBooks Online integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=hubspot&b=quickbooks&seats=10).

Sources (checked Dec 19, 2026): [HubSpot: Connect HubSpot and QuickBooks Online ↗](https://knowledge.hubspot.com/integrations/connect-hubspot-and-quickbooks-online)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $38.00/mo ($456.00/yr)** for a 10-seat team —
HubSpot 'Free' ($0.00/mo) + QuickBooks Online 'Simple Start' ($38.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($48.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for HubSpot + QuickBooks Online

The native connector is the cheapest route here and the only one with 2-way sync. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: HubSpot + QuickBooks Online: monthly cost for 10 seats by route: Native connector $38.00; Make Core route $48.59; Zapier Professional route $67.99

Monthly cost for 10 seats by route, HubSpot + QuickBooks Online.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native HubSpot + QuickBooks Online connector | HubSpot 'Free' + QuickBooks Online 'Simple Start' | $38.00 | 2-way |
| Make Core on the cheapest API plans | HubSpot 'Free' + QuickBooks Online 'Simple Start' + Make | $48.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | HubSpot 'Free' + QuickBooks Online 'Simple Start' + Zapier | $67.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [HubSpot + QuickBooks Online integration cost summary: $38 a month for 10 seats, nothing extra to connect; plans needed: HubSpot Free and QuickBooks Online Simple Start](https://stackcostmatrix.com/og/hubspot-and-quickbooks.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Free' / 'Simple Start' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 (exceptions listed at the top) · Sources linked below.

## ! Plan requirements

Requires HubSpot on the 'Free' plan or higher — Requires QuickBooks Online on the 'Simple Start' plan or higher.

HubSpot minimum tier
:   'Free'

QuickBooks Online minimum tier
:   'Simple Start'

Middleware fee
:   None

No hidden cost: the native connector works on HubSpot 'Free' and QuickBooks Online 'Simple Start', so connecting them adds nothing to what you already pay for the two tools.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | HubSpot | QuickBooks Online |
| --- | --- | --- |
| Connection type | Native   Source: [HubSpot docs ↗](https://developers.hubspot.com/docs/api/overview) · [QuickBooks Online docs ↗](https://developer.intuit.com/app/developer/qbo/docs/get-started) · Verified Nov 4, 2026 | |
| Data sync direction | 2-way | |
| Setup time | 1–3 hours (difficulty 2/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [HubSpot API docs ↗](https://developers.hubspot.com/docs/api/overview) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [QuickBooks Online API docs ↗](https://developer.intuit.com/app/developer/qbo/docs/get-started) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Free') 100 req/10 s · 250,000/day (private apps) Source: [HubSpot developers: Usage guidelines ↗](https://developers.hubspot.com/docs/developer-tooling/platform/usage-guidelines) · Verified Nov 3, 2026 | Yes  ('Simple Start') Any paid plan (Zapier, Make and Mailchimp name no tier) Source: [Zapier help: QuickBooks Online API prerequisites ↗](https://help.zapier.com/hc/en-us/articles/8495935103885) · Verified Nov 3, 2026 |
| Webhook support at required tier | No  ('Free') Workflow webhooks need Data Hub Professional Source: [HubSpot KB: Webhooks in workflows ↗](https://knowledge.hubspot.com/workflows/how-do-i-use-webhooks-with-hubspot-workflows) · Verified Nov 3, 2026 | Yes  ('Simple Start') App-level webhooks Source: [Intuit developers: Webhooks ↗](https://developer.intuit.com/app/developer/qbo/docs/develop/webhooks) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [HubSpot API access by plan](https://stackcostmatrix.com/hubspot-api-access/) and [QuickBooks API access by plan](https://stackcostmatrix.com/quickbooks-api-access/).

[Visit HubSpot](https://stackcostmatrix.com/go/hubspot)  [Visit QuickBooks Online](https://stackcostmatrix.com/go/quickbooks)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## HubSpot + QuickBooks Online integration: frequently asked questions

### What are the minimum plan tiers required for the HubSpot + QuickBooks Online integration?

To unlock the native integration, HubSpot must be on the 'Free' plan or higher and QuickBooks Online must be on the 'Simple Start' plan or higher. Those are each tool's cheapest plan with API access (HubSpot 'Free' at $0/mo and QuickBooks Online 'Simple Start' at $38/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the HubSpot + QuickBooks Online stack cost per month for a 10-person team?

At 10 seats with the required tiers (HubSpot 'Free' + QuickBooks Online 'Simple Start'), the stack costs $38.00 per month.

### Is the HubSpot + QuickBooks Online integration native, and would Make or Zapier be cheaper?

The HubSpot + QuickBooks Online connection is native — no third-party middleware subscription is required. Make would cost about $48.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the HubSpot + QuickBooks Online integration?

The integration doesn't yet support non-U.S. QuickBooks Online accounts. Some edits to invoices created in HubSpot, such as adding or removing line items, changing prices or adding tax, have to be made in HubSpot, or the invoice fails to sync. Adding your own field mappings needs Data Hub Starter or higher.

## Integrations related to HubSpot + QuickBooks Online

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 16 HubSpot integrations](https://stackcostmatrix.com/hubspot-integrations-cost/) and [all 9 QuickBooks integrations](https://stackcostmatrix.com/quickbooks-integrations-cost/).

- [HubSpot + Xero](https://stackcostmatrix.com/stack/hubspot-and-xero/): Native, $27.00 a month for 10 seats
- [HubSpot + Notion](https://stackcostmatrix.com/stack/hubspot-and-notion/): Native, $320.00 a month for 10 seats
- [HubSpot + Stripe](https://stackcostmatrix.com/stack/hubspot-and-stripe/): Native, $0.00 a month for 10 seats
- [Pipedrive + QuickBooks Online](https://stackcostmatrix.com/stack/pipedrive-and-quickbooks/): Native, $178.00 a month for 10 seats
- [Salesforce Sales Cloud + QuickBooks Online](https://stackcostmatrix.com/stack/salesforce-and-quickbooks/): Middleware, $1,298.59 a month for 10 seats
- [Stripe + QuickBooks Online](https://stackcostmatrix.com/stack/stripe-and-quickbooks/): Middleware, $48.59 a month for 10 seats

HubSpot + QuickBooks Online is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/), the guide to [which HubSpot integrations need Professional](https://stackcostmatrix.com/hubspot-professional-integrations/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [HubSpot official pricing ↗](https://www.hubspot.com/pricing)
- [HubSpot API / developer docs ↗](https://developers.hubspot.com/docs/api/overview)
- [QuickBooks Online official pricing ↗](https://quickbooks.intuit.com/pricing/)
- [QuickBooks Online API / developer docs ↗](https://developer.intuit.com/app/developer/qbo/docs/get-started)
