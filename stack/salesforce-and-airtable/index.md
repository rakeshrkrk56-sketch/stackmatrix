# Salesforce Sales Cloud + Airtable Integration (2026): How It Works, Setup & True Cost

> How the Salesforce Sales Cloud + Airtable integration works and how to set it up, plus the plans it needs and the 10-seat cost ($1,790/mo).

Source page: https://stackcostmatrix.com/stack/salesforce-and-airtable/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Salesforce Sales Cloud + Airtable 

Airtable's own Salesforce sync copies a Salesforce report into an Airtable table, one way, manually or about every hour; it's only on Airtable's Business and Enterprise Scale plans. Requires Salesforce Sales Cloud on the 'Professional' plan and Airtable on the 'Business' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 19, 2026 · Prices checked · Dec 2, 2026 (Salesforce prices: Oct 17, 2026) · Setup steps: Dec 19, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Salesforce Sales Cloud and Airtable

**Does Salesforce Sales Cloud integrate with Airtable?** Yes. Use Airtable's built-in Salesforce sync integration. It copies a Salesforce report (not Salesforce objects directly) into a new synced table in an Airtable base. The sync is strictly one-way, Salesforce → Airtable, and synced fields are read-only in Airtable. It is available only on Airtable Business and Enterprise Scale plans, and you need Owner/Creator permission in the destination base. Automatic sync runs about every hour, or you can sync manually.

[Setup guide: Airtable: Salesforce sync integration ↗](https://support.airtable.com/docs/airtable-sync-integration-salesforce)

Diagram of how Salesforce Sales Cloud and Airtable connect. Salesforce Sales Cloud: Professional + API add-on · $1,250/mo for 10 seats. Airtable: Business plan · $540/mo for 10 seats. Salesforce Sales Cloud to Airtable: a Salesforce report as a synced table. Native app, 1-way, no connector fee.

Diagram: how Salesforce Sales Cloud and Airtable connect, a native app. Drawn from the facts on this page.

 

### How do you set up Salesforce Sales Cloud + Airtable?

1. In Salesforce first, build (or ask your Salesforce admin to build) a report containing exactly the records you want in Airtable. The person connecting the sync must personally have both View and Run Report permissions on that report; a report a colleague can see is not enough.
2. Prefer report filters that will not change. Records that stop matching the filter are deleted from Airtable on the next sync, along with comments and any extra field data added in Airtable.
3. In Airtable, open the destination base and click + Add or import, then choose Salesforce (scroll to more sources and search if it is not listed).
4. Link a new Salesforce account or select an already-connected one, and approve the OAuth access. Airtable requests the Salesforce api scope (plus id, refresh\_token, chatter\_api); there is no separate plugin to install in Salesforce. If your org restricts connected apps, this step is where it will fail, so test the account link before building anything else.
5. Choose the report. If prompted, pick a Unique ID column that is truly unique and will never change; it cannot be changed after the table is created, and duplicate values mean some rows silently will not sync.
6. Choose the primary field (also fixed after creation), then sync All fields or toggle Specific fields.
7. Set sync frequency (manual or automatic, roughly hourly) and whether deleted source rows are removed from Airtable (default: removed), then click Create table.

Steps follow [Airtable's setup guide ↗](https://support.airtable.com/docs/airtable-sync-integration-salesforce), read Dec 19, 2026.

### What syncs between Salesforce Sales Cloud and Airtable, and its limits

Whatever columns the Salesforce report contains sync into the Airtable table, up to 10,000 rows and 100 columns per synced table. Joined reports are not supported; grouped reports sync only the first three grouping levels. Text values are truncated by Salesforce's API to at most 255 characters. Fields you add yourself in Airtable stay editable and survive refreshes, so use them for Airtable-side status or notes. Nothing edited in the synced table flows back to Salesforce; for targeted write-back, Airtable offers separate Salesforce automation actions (Create record / Update record), which should not be used to imitate a two-way sync, because a blank field in an update action clears that field in Salesforce.

### What it costs to connect Salesforce Sales Cloud and Airtable

This page models Salesforce Professional with Airtable Business: $1,790/mo for 10 seats, with no connector fee. The Airtable side is the forced upgrade, since the sync is unavailable on Airtable Free and Team. Airtable confirms the Business minimum; the Salesforce Professional assumption is modelled, not confirmed by Airtable's documentation. Model your own team size in the [Salesforce Sales Cloud + Airtable integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=salesforce&b=airtable&seats=10).

Sources (checked Dec 19, 2026): [Airtable: Salesforce sync integration ↗](https://support.airtable.com/docs/airtable-sync-integration-salesforce)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $1,790.00/mo ($21,480.00/yr)** for a 10-seat team —
Salesforce Sales Cloud 'Professional' ($1,250.00/mo) + Airtable 'Business' ($540.00/mo),
no middleware required.
Alternative: skip the native tier upgrade and run via Make/Zapier middleware for ~$1,260.59/mo all-in (adds a third-party dependency). Salesforce's $1,250.00 is the Professional plan ($100/user) plus the API add-on, which Salesforce sells through an account executive; this page models it at $25/user ($250 at 10 seats).

 

## Native vs middleware for Salesforce Sales Cloud + Airtable

The connector routes are cheaper on paper because they skip the forced plan upgrade. The trade-off: you swap the native connector for a third-party automation you build and maintain, sync stays 1-way per automation, and the connector bills by usage.

Chart: Salesforce Sales Cloud + Airtable: monthly cost for 10 seats by route: Native connector $1,790.00; Make Core route $1,260.59; Zapier Professional route $1,279.99

Monthly cost for 10 seats by route, Salesforce Sales Cloud + Airtable.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Salesforce Sales Cloud + Airtable connector | Salesforce Sales Cloud 'Professional' + Airtable 'Business' | $1,790.00 | 1-way (Salesforce → Airtable) |
| Make Core on the cheapest API plans | Salesforce Sales Cloud 'Professional' + Airtable 'Free' + Make | $1,260.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | Salesforce Sales Cloud 'Professional' + Airtable 'Free' + Zapier | $1,279.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Salesforce Sales Cloud + Airtable integration cost summary: $1,790 a month for 10 seats, $540 of it is the hidden cost to connect; plans needed: Salesforce Sales Cloud Professional and Airtable Business](https://stackcostmatrix.com/og/salesforce-and-airtable.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Professional' / 'Business' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 (exceptions listed at the top) · Sources linked below.

## ! Hidden Cost Trap

Requires Salesforce Sales Cloud on the 'Professional' plan or higher — Requires Airtable on the 'Business' plan or higher.

Salesforce Sales Cloud minimum tier
:   'Professional'

Airtable minimum tier
:   'Business'

Middleware fee
:   None

The hidden cost is a forced plan upgrade: Airtable needs 'Business', $540/mo more than 'Free', its cheapest plan with API access. That adds $540/mo for 10 seats just to connect the two tools. Running the same connection through Make on the cheapest API plans would cost about $1,260.59/mo in total instead of $1,790/mo, but you'd give up the native connector.

 [Skip the native tier upgrade: connect Salesforce Sales Cloud + Airtable via Make.com middleware instead](https://stackcostmatrix.com/go/make) 

Affiliate link — we may earn a commission at no extra cost to you.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Salesforce Sales Cloud | Airtable |
| --- | --- | --- |
| Connection type | Native   Source: [Salesforce Sales Cloud docs ↗](https://developer.salesforce.com/) · [Airtable docs ↗](https://airtable.com/developers/web/api/introduction) · Verified Nov 12, 2026 | |
| Data sync direction | 1-way (Salesforce → Airtable) | |
| Setup time | 1–3 hours (difficulty 2/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Salesforce Sales Cloud API docs ↗](https://developer.salesforce.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Airtable API docs ↗](https://airtable.com/developers/web/api/introduction) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Professional') Web Services API add-on (modeled at $25/user) Source: [Salesforce developers: Supported editions ↗](https://developer.salesforce.com/docs/platform/api-rest/guide/intro-rest-compatible-editions.html) · Verified Nov 3, 2026 | Yes  ('Business') Not stated in the article we read Source: [Airtable: Managing API call limits ↗](https://support.airtable.com/articles/7735693959-managing-api-call-limits-in-airtable) · Verified Nov 3, 2026 |
| Webhook support at required tier | No  ('Professional') Change Data Capture (Salesforce's change-event feed) isn't available on Professional, so sync runs through the REST API. Source: [Salesforce developers: Change Data Capture ↗](https://developer.salesforce.com/docs/atlas.en-us.change_data_capture.meta/change_data_capture/cdc_intro.htm) · Verified Nov 8, 2026 | Yes  ('Business') Source: [Airtable: Create a webhook ↗](https://airtable.com/developers/web/api/create-a-webhook) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Salesforce API access by plan](https://stackcostmatrix.com/salesforce-api-access/) and [Airtable API access by plan](https://stackcostmatrix.com/airtable-api-access/).

[Visit Salesforce Sales Cloud](https://stackcostmatrix.com/go/salesforce)  [Visit Airtable](https://stackcostmatrix.com/go/airtable)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Salesforce Sales Cloud + Airtable integration: frequently asked questions

### What are the minimum plan tiers required for the Salesforce Sales Cloud + Airtable integration?

To unlock the native integration, Salesforce Sales Cloud must be on the 'Professional' plan or higher and Airtable must be on the 'Business' plan or higher. Airtable's cheapest plan with API access is 'Free', so 'Business' is a $540/mo upgrade at 10 seats.

### How much does the Salesforce Sales Cloud + Airtable stack cost per month for a 10-person team?

At 10 seats with the required tiers (Salesforce Sales Cloud 'Professional' + Airtable 'Business'), the stack costs $1,790.00 per month.

### Is the Salesforce Sales Cloud + Airtable integration native, and would Make or Zapier be cheaper?

The Salesforce Sales Cloud + Airtable connection is native — no third-party middleware subscription is required. Connecting through Make on the cheapest API plans would cost about $1,260.59/month in total instead of $1,790.00, but you'd replace the native connector with a third-party automation.

### What are the limitations of the Salesforce Sales Cloud + Airtable integration?

Airtable Business or Enterprise Scale is required; Free and Team workspaces cannot use this sync at all. Salesforce's reporting API allows 500 report executions per hour across all products, and each hourly sync of 2,000 rows counts as one execution, so many large synced tables can hit the quota and pause. If the connecting Salesforce user is deactivated, the sync stops. Airtable's page names no Salesforce edition, so this page models Salesforce Professional; whether Professional needs a paid API add-on for this connection was not confirmed on a vendor page.

## Integrations related to Salesforce Sales Cloud + Airtable

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 13 Salesforce integrations](https://stackcostmatrix.com/salesforce-integrations-cost/) and [all 8 Airtable integrations](https://stackcostmatrix.com/airtable-integrations-cost/).

- [Salesforce Sales Cloud + QuickBooks Online](https://stackcostmatrix.com/stack/salesforce-and-quickbooks/): Middleware, $1,298.59 a month for 10 seats
- [ClickUp + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/clickup-and-salesforce/): Middleware, $1,260.59 a month for 10 seats
- [Salesforce Sales Cloud + Xero](https://stackcostmatrix.com/stack/salesforce-and-xero/): Middleware, $1,287.59 a month for 10 seats
- [HubSpot + Airtable](https://stackcostmatrix.com/stack/hubspot-and-airtable/): Native, $200.00 a month for 10 seats
- [Mailchimp + Airtable](https://stackcostmatrix.com/stack/mailchimp-and-airtable/): Middleware, $263.59 a month for 10 seats
- [Zendesk + Airtable](https://stackcostmatrix.com/stack/zendesk-and-airtable/): Native, $1,090.00 a month for 10 seats

Salesforce Sales Cloud + Airtable is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Salesforce Sales Cloud official pricing ↗](https://www.salesforce.com/sales/pricing/)
- [Salesforce Sales Cloud API / developer docs ↗](https://developer.salesforce.com/)
- [Airtable official pricing ↗](https://www.airtable.com/pricing)
- [Airtable API / developer docs ↗](https://airtable.com/developers/web/api/introduction)
