# Salesforce Sales Cloud + QuickBooks Online Integration (2026): How It Works, Setup & True Cost

> How the Salesforce Sales Cloud + QuickBooks Online integration works and how to set it up, plus the plans it needs and the 10-seat cost ($1,298.59/mo).

Source page: https://stackcostmatrix.com/stack/salesforce-and-quickbooks/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Salesforce Sales Cloud + QuickBooks Online 

Salesforce doesn't build a QuickBooks connector; AppExchange apps such as Breadwinner (from $310/mo) or Make Core link them through Salesforce's API, which Professional Edition gets only as a paid add-on. Requires Salesforce Sales Cloud on the 'Professional' plan and QuickBooks Online on the 'Simple Start' plan. Route it through Make Core ($10.59/mo, or $9/mo billed annually).

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 19, 2026 · Prices checked · Nov 3, 2026 (Salesforce prices: Oct 17, 2026; QuickBooks prices: Nov 4, 2026; Make fee: $9 annual price Oct 17, 2026; $10.59 monthly price from third-party pricing reviews, Nov 3, 2026, as make.com blocks automated checks) · Setup steps: Dec 19, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Salesforce Sales Cloud and QuickBooks Online

**Does Salesforce Sales Cloud integrate with QuickBooks Online?** There is no native Salesforce-built or Intuit-built connector that syncs these two in the route this page models. The connection runs through middleware — here, Make. A Make scenario watches Salesforce for an event you choose and then creates or updates a record in QuickBooks Online, for example a new Salesforce account becoming a QuickBooks customer.

[Setup guide: Make: Salesforce + QuickBooks integrations ↗](https://www.make.com/integrations/salesforce/quickbooks)

Diagram of how Salesforce Sales Cloud and QuickBooks Online connect. Salesforce Sales Cloud: Professional + API add-on · $1,250/mo for 10 seats. QuickBooks Online: Simple Start plan · $38/mo for 10 seats. Salesforce Sales Cloud sends a trigger (opportunity won) to Make Core ($10.59/mo), which performs an action in QuickBooks Online (create the customer or invoice). Each automation runs one way.

Diagram: how Salesforce Sales Cloud and QuickBooks Online connect, through Make Core, shown with the example automation described above. Drawn from the facts on this page.

 

### How do you set up Salesforce Sales Cloud + QuickBooks Online?

1. First check API access: Salesforce's developer docs say API access is enabled by default in Enterprise, Performance, Unlimited, and Developer Edition orgs, while Professional Edition orgs can add API access as an add-on. Without API access, API requests return an API\_DISABLED\_FOR\_ORG error, so a Professional org needs that add-on before Make can connect.
2. Log into your Make account and create a scenario.
3. Add a Salesforce module as the trigger and connect your Salesforce account; Make asks whether you are working in a Salesforce Sandbox — set that and save.
4. Add a QuickBooks module as the action (for example Create a Customer) and sign into QuickBooks to authorize the connection.
5. Choose the trigger event and the QuickBooks action, map the Salesforce fields into the QuickBooks fields, then save and turn the scenario on. Make also offers templates, such as adding new Salesforce accounts to QuickBooks as customers.

Steps follow [Make's setup guide ↗](https://www.make.com/integrations/salesforce/quickbooks), read Dec 19, 2026.

### What syncs between Salesforce Sales Cloud and QuickBooks Online, and its limits

Each scenario runs one way, trigger → action; the reverse direction (for example new QuickBooks customers becoming Salesforce contacts, another Make template) needs its own scenario. What syncs is only what you build: there is no automatic two-way alignment of customers, products, invoices, and payments like a native accounting sync provides, and duplicate handling, field mapping, and error checking are yours to configure. Dedicated AppExchange apps exist as an alternative route and are priced separately; they are not included in this page's total.

### What it costs to connect Salesforce Sales Cloud and QuickBooks Online

Minimum plans on this page: Salesforce Professional plus the API add-on ($100 + $25 per seat/mo in the site data), QuickBooks Online Simple Start ($38/mo), and Make Core ($10.59/mo). For 10 seats the total is $1,298.59/mo. The hidden cost here is the connector itself plus the Salesforce API add-on: Enterprise includes API access, Professional does not. Model your own team size in the [Salesforce Sales Cloud + QuickBooks Online integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=salesforce&b=quickbooks&seats=10).

Sources (checked Dec 19, 2026): [Make: Salesforce + QuickBooks integrations ↗](https://www.make.com/integrations/salesforce/quickbooks) · [Salesforce developers: Supported editions ↗](https://developer.salesforce.com/docs/platform/api-rest/guide/intro-rest-compatible-editions.html)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Middleware integration costs $1,298.59/mo ($15,583.08/yr)** for a 10-seat team —
Salesforce Sales Cloud 'Professional' ($1,250.00/mo) + QuickBooks Online 'Simple Start' ($38.00/mo)
+ $10.59/mo middleware. No native connector exists for this pair.
Salesforce's $1,250.00 is the Professional plan ($100/user) plus the API add-on, which Salesforce sells through an account executive; this page models it at $25/user ($250 at 10 seats).

 

## Native vs middleware for Salesforce Sales Cloud + QuickBooks Online

There's no native Salesforce Sales Cloud + QuickBooks Online connector, so a connector such as Make or Zapier is the integration rather than an alternative. Each automation runs one way (a trigger in one tool, an action in the other), and the connector's bill grows with the number of tasks or operations you run.

Chart: Salesforce Sales Cloud + QuickBooks Online: monthly cost for 10 seats by route: Make Core (modeled here) $1,298.59; Zapier Professional instead $1,317.99

Monthly cost for 10 seats by route, Salesforce Sales Cloud + QuickBooks Online.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Make Core (modeled here) | Salesforce Sales Cloud 'Professional' + QuickBooks Online 'Simple Start' | $1,298.59 | 1-way per automation |
| Zapier Professional instead | Salesforce Sales Cloud 'Professional' + QuickBooks Online 'Simple Start' | $1,317.99 | 1-way per automation |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Salesforce Sales Cloud + QuickBooks Online integration cost summary: $1,298.59 a month for 10 seats, $10.59 of it is the hidden cost to connect; plans needed: Salesforce Sales Cloud Professional and QuickBooks Online Simple Start](https://stackcostmatrix.com/og/salesforce-and-quickbooks.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Professional' / 'Simple Start' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** No native app — connected via middleware.

Requirements checked: Dec 19, 2026; prices: Nov 3, 2026 (exceptions listed at the top) · Sources linked below.

## ! Hidden Cost Trap

Requires Salesforce Sales Cloud on the 'Professional' plan or higher — Requires QuickBooks Online on the 'Simple Start' plan or higher — Plus $10.59/month middleware on top of both tools.

Salesforce Sales Cloud minimum tier
:   'Professional'

QuickBooks Online minimum tier
:   'Simple Start'

Middleware fee
:   $10.59/mo

The hidden cost here is the connector: there's no native Salesforce Sales Cloud + QuickBooks Online app, so you pay for Make Core ($10.59/mo) on top of both tools.

 [Connect Salesforce Sales Cloud + QuickBooks Online via Make.com — the middleware this integration runs on](https://stackcostmatrix.com/go/make) 

Affiliate link — we may earn a commission at no extra cost to you.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Salesforce Sales Cloud | QuickBooks Online |
| --- | --- | --- |
| Connection type | Middleware   Source: [Salesforce Sales Cloud docs ↗](https://developer.salesforce.com/) · [QuickBooks Online docs ↗](https://developer.intuit.com/app/developer/qbo/docs/get-started) · Verified Nov 4, 2026 | |
| Data sync direction | 1-way (trigger → action) | |
| Setup time | Half a day (difficulty 3/5) | |
| Native integration supported | No — requires middleware (Zapier / Make) | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Salesforce Sales Cloud API docs ↗](https://developer.salesforce.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [QuickBooks Online API docs ↗](https://developer.intuit.com/app/developer/qbo/docs/get-started) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Professional') Web Services API add-on (modeled at $25/user) Source: [Salesforce developers: Supported editions ↗](https://developer.salesforce.com/docs/platform/api-rest/guide/intro-rest-compatible-editions.html) · Verified Nov 3, 2026 | Yes  ('Simple Start') Any paid plan (Zapier, Make and Mailchimp name no tier) Source: [Zapier help: QuickBooks Online API prerequisites ↗](https://help.zapier.com/hc/en-us/articles/8495935103885) · Verified Nov 3, 2026 |
| Webhook support at required tier | No  ('Professional') Change Data Capture (Salesforce's change-event feed) isn't available on Professional, so sync runs through the REST API. Source: [Salesforce developers: Change Data Capture ↗](https://developer.salesforce.com/docs/atlas.en-us.change_data_capture.meta/change_data_capture/cdc_intro.htm) · Verified Nov 8, 2026 | Yes  ('Simple Start') App-level webhooks Source: [Intuit developers: Webhooks ↗](https://developer.intuit.com/app/developer/qbo/docs/develop/webhooks) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Salesforce API access by plan](https://stackcostmatrix.com/salesforce-api-access/) and [QuickBooks API access by plan](https://stackcostmatrix.com/quickbooks-api-access/).

[Visit Salesforce Sales Cloud](https://stackcostmatrix.com/go/salesforce)  [Visit QuickBooks Online](https://stackcostmatrix.com/go/quickbooks)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Salesforce Sales Cloud + QuickBooks Online integration: frequently asked questions

### What are the minimum plan tiers required for the Salesforce Sales Cloud + QuickBooks Online integration?

To unlock the integration, Salesforce Sales Cloud must be on the 'Professional' plan or higher and QuickBooks Online must be on the 'Simple Start' plan or higher. Those are each tool's cheapest plan with API access (Salesforce Sales Cloud 'Professional' at $1,250/mo and QuickBooks Online 'Simple Start' at $38/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Salesforce Sales Cloud + QuickBooks Online stack cost per month for a 10-person team?

At 10 seats with the required tiers (Salesforce Sales Cloud 'Professional' + QuickBooks Online 'Simple Start' + $10.59/month middleware), the stack costs $1,298.59 per month.

### Why does Salesforce Sales Cloud + QuickBooks Online need middleware, and what does it cost?

The Salesforce Sales Cloud + QuickBooks Online connection runs through middleware: neither vendor offers a native app for this pair, so this page models Make Core at $10.59 per month on top of both tools. Sync is one-way (a trigger in one tool runs an action in the other).

### What are the limitations of the Salesforce Sales Cloud + QuickBooks Online integration?

This calculator models Salesforce Professional with the $25/user API add-on plus Make Core; Enterprise includes API access without the add-on. Breadwinner's own price, from $310 a month, isn't included. Each Make scenario runs one way.

## Integrations related to Salesforce Sales Cloud + QuickBooks Online

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 13 Salesforce integrations](https://stackcostmatrix.com/salesforce-integrations-cost/) and [all 9 QuickBooks integrations](https://stackcostmatrix.com/quickbooks-integrations-cost/).

- [Salesforce Sales Cloud + Xero](https://stackcostmatrix.com/stack/salesforce-and-xero/): Middleware, $1,287.59 a month for 10 seats
- [Salesforce Sales Cloud + Airtable](https://stackcostmatrix.com/stack/salesforce-and-airtable/): Native, $1,790.00 a month for 10 seats
- [Salesforce Sales Cloud + Stripe](https://stackcostmatrix.com/stack/salesforce-and-stripe/): Native, $1,250.00 a month for 10 seats
- [Pipedrive + QuickBooks Online](https://stackcostmatrix.com/stack/pipedrive-and-quickbooks/): Native, $178.00 a month for 10 seats
- [QuickBooks Online + Mailchimp](https://stackcostmatrix.com/stack/quickbooks-and-mailchimp/): Native, $38.00 a month for 10 seats
- [QuickBooks Online + Slack](https://stackcostmatrix.com/stack/quickbooks-and-slack/): Middleware, $67.99 a month for 10 seats

Salesforce Sales Cloud + QuickBooks Online is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 19, 2026; prices: Nov 3, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Salesforce Sales Cloud official pricing ↗](https://www.salesforce.com/sales/pricing/)
- [Salesforce Sales Cloud API / developer docs ↗](https://developer.salesforce.com/)
- [QuickBooks Online official pricing ↗](https://quickbooks.intuit.com/pricing/)
- [QuickBooks Online API / developer docs ↗](https://developer.intuit.com/app/developer/qbo/docs/get-started)
