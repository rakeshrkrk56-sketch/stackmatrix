# HubSpot + Salesforce Sales Cloud Integration Cost (2026): True Price, Minimum Plan & Hidden API Fees

> How the HubSpot + Salesforce Sales Cloud integration works and how to set it up, plus the plans it needs and the 10-seat cost ($1,750/mo).

Source page: https://stackcostmatrix.com/stack/hubspot-and-salesforce/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / HubSpot + Salesforce Sales Cloud 

Big trap: HubSpot's native Salesforce connector needs a HubSpot Professional or Enterprise subscription — the free CRM can't use it — and custom object sync is Enterprise only. The cheapest route is Smart CRM Professional at $50 per seat a month ($45 on annual billing). Requires HubSpot on the 'Professional' plan and Salesforce Sales Cloud on the 'Professional' plan for full 2-way sync. Whether Salesforce's current $100 Pro Suite tier satisfies HubSpot is unverified.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 21, 2026 · Prices checked · Dec 2, 2026 (Salesforce prices: Oct 17, 2026) · Setup steps: Dec 21, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect HubSpot and Salesforce Sales Cloud

**Does HubSpot integrate with Salesforce Sales Cloud?** Yes — HubSpot builds its own Salesforce connector, and it is a genuine two-way sync: contacts, companies, deals, activities and other supported data move between both CRMs based on your settings. The trap is the plan gate. Salesforce integration appears on HubSpot's Smart CRM Professional and Enterprise tiers — not Starter, and not the free CRM — with limits of 500 field mappings per object, 10,000 Salesforce owners and one Salesforce account at a time. On the Salesforce side you need an edition with API access, or Salesforce Professional; Group Edition is not supported.

[Setup guide: HubSpot Knowledge Base: Install the HubSpot-Salesforce integration ↗](https://knowledge.hubspot.com/salesforce/install-the-hubspot-salesforce-integration)

Diagram of how HubSpot and Salesforce Sales Cloud connect. HubSpot: Professional plan · $500/mo for 10 seats. Salesforce Sales Cloud: Professional + API add-on · $1,250/mo for 10 seats. Both ways: leads, contacts, accounts, opportunities. Native app, 2-way, no connector fee.

Diagram: how HubSpot and Salesforce Sales Cloud connect, a native app. Drawn from the facts on this page.

 

### How do you set up HubSpot + Salesforce Sales Cloud?

1. In HubSpot, click the Marketplace icon in the top navigation bar, then select HubSpot Marketplace.
2. In the search bar, search for and select the Salesforce app, then click Install.
3. If you are connecting a Salesforce sandbox, select the 'Yes, this will connect to a sandbox' checkbox, then click Install again.
4. In the pop-up window, enter your Salesforce credentials and click Log In. You are redirected back to HubSpot.
5. Import your Salesforce records into HubSpot, or let them sync gradually as automatic sync triggers fire; installing alone does not sync existing records.

Steps follow [HubSpot Knowledge Base's setup guide ↗](https://knowledge.hubspot.com/salesforce/install-the-hubspot-salesforce-integration), read Dec 21, 2026.

### What syncs between HubSpot and Salesforce Sales Cloud, and its limits

Leads and contacts sync to HubSpot contacts, accounts to companies, opportunities to deals, plus tasks and cases-to-tickets. Records do not sync automatically just because you installed the app — import your Salesforce records into HubSpot, or let them sync gradually as automatic sync triggers fire. The Salesforce user who connects the integration matters, because their permissions decide what HubSpot can do in Salesforce: HubSpot requires a system administrator with API Enabled, View Setup and Configuration, Modify All on the objects you sync, Download AppExchange Packages and Customize Application, plus Modify Metadata for the Embed window and deal sync, and the Task Type field set to Visible. You also need Account Access permissions in HubSpot.

### What it costs to connect HubSpot and Salesforce Sales Cloud

This page models HubSpot Professional at $500/mo for 10 seats (Smart CRM Professional at $50 a seat, $45 on annual billing) plus Salesforce at $1,250/mo including the $25-per-user Web Services API add-on on the $100 tier: $1,750/mo in total, a $500 incremental cost. Treat the Salesforce line as modelled, not verified: Salesforce now names its $100 tier Pro Suite (Core at $195 is the Professional Edition successor), while HubSpot still says Salesforce Professional/Enterprise is required, so whether Pro Suite plus the API add-on satisfies HubSpot is unverified — if Core is required, the total becomes $2,450/mo. Ask Salesforce before paying the add-on. Model your own team size in the [HubSpot + Salesforce Sales Cloud integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=hubspot&b=salesforce&seats=10).

Sources (checked Dec 21, 2026): [HubSpot Knowledge Base: Install the HubSpot-Salesforce integration ↗](https://knowledge.hubspot.com/salesforce/install-the-hubspot-salesforce-integration) · [HubSpot Marketplace: Salesforce ↗](https://ecosystem.hubspot.com/marketplace/apps/salesforce)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $1,750.00/mo ($21,000.00/yr)** for a 10-seat team —
HubSpot 'Professional' ($500.00/mo) + Salesforce Sales Cloud 'Professional' ($1,250.00/mo),
no middleware required.
Alternative: skip the native tier upgrade and run via Make/Zapier middleware for ~$1,260.59/mo all-in (adds a third-party dependency). Salesforce's $1,250.00 is the Professional plan ($100/user) plus the API add-on, which Salesforce sells through an account executive; this page models it at $25/user ($250 at 10 seats).

 

## Native vs middleware for HubSpot + Salesforce Sales Cloud

The connector routes are cheaper on paper because they skip the forced plan upgrade. The trade-off: you swap the native connector for a third-party automation you build and maintain, sync drops from 2-way to 1-way per automation, and the connector bills by usage.

Chart: HubSpot + Salesforce Sales Cloud: monthly cost for 10 seats by route: Native connector $1,750.00; Make Core route $1,260.59; Zapier Professional route $1,279.99

Monthly cost for 10 seats by route, HubSpot + Salesforce Sales Cloud.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native HubSpot + Salesforce Sales Cloud connector | HubSpot 'Professional' + Salesforce Sales Cloud 'Professional' | $1,750.00 | 2-way |
| Make Core on the cheapest API plans | HubSpot 'Free' + Salesforce Sales Cloud 'Professional' + Make | $1,260.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | HubSpot 'Free' + Salesforce Sales Cloud 'Professional' + Zapier | $1,279.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [HubSpot + Salesforce Sales Cloud integration cost summary: $1,750 a month for 10 seats, $500 of it is the hidden cost to connect; plans needed: HubSpot Professional and Salesforce Sales Cloud Professional](https://stackcostmatrix.com/og/hubspot-and-salesforce.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Professional' / 'Professional' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 21, 2026; prices: Dec 2, 2026 (exceptions listed at the top) · Sources linked below.

## ! Hidden Cost Trap

Requires HubSpot on the 'Professional' plan or higher — Requires Salesforce Sales Cloud on the 'Professional' plan or higher.

HubSpot minimum tier
:   'Professional'

Salesforce Sales Cloud minimum tier
:   'Professional'

Middleware fee
:   None

The hidden cost is a forced plan upgrade: HubSpot needs 'Professional', $500/mo more than 'Free', its cheapest plan with API access. That adds $500/mo for 10 seats just to connect the two tools. Running the same connection through Make on the cheapest API plans would cost about $1,260.59/mo in total instead of $1,750/mo, but you'd give up the native connector.

 [Skip the native tier upgrade: connect HubSpot + Salesforce Sales Cloud via Make.com middleware instead](https://stackcostmatrix.com/go/make) 

Affiliate link — we may earn a commission at no extra cost to you.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | HubSpot | Salesforce Sales Cloud |
| --- | --- | --- |
| Connection type | Native   Source: [HubSpot docs ↗](https://developers.hubspot.com/docs/api/overview) · [Salesforce Sales Cloud docs ↗](https://developer.salesforce.com/) · Verified Nov 3, 2026 | |
| Data sync direction | 2-way | |
| Setup time | Half a day (difficulty 3/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [HubSpot API docs ↗](https://developers.hubspot.com/docs/api/overview) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Salesforce Sales Cloud API docs ↗](https://developer.salesforce.com/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Professional') 190 req/10 s · 625,000/day (private apps) Source: [HubSpot developers: Usage guidelines ↗](https://developers.hubspot.com/docs/developer-tooling/platform/usage-guidelines) · Verified Nov 3, 2026 | Yes  ('Professional') Web Services API add-on (modeled at $25/user) Source: [Salesforce developers: Supported editions ↗](https://developer.salesforce.com/docs/platform/api-rest/guide/intro-rest-compatible-editions.html) · Verified Nov 3, 2026 |
| Webhook support at required tier | No  ('Professional') Only with Data Hub Professional Source: [HubSpot KB: Webhooks in workflows ↗](https://knowledge.hubspot.com/workflows/how-do-i-use-webhooks-with-hubspot-workflows) · Verified Nov 3, 2026 | No  ('Professional') Change Data Capture (Salesforce's change-event feed) isn't available on Professional, so sync runs through the REST API. Source: [Salesforce developers: Change Data Capture ↗](https://developer.salesforce.com/docs/atlas.en-us.change_data_capture.meta/change_data_capture/cdc_intro.htm) · Verified Nov 8, 2026 |

API and webhook access can change with the plan you are on: see [HubSpot API access by plan](https://stackcostmatrix.com/hubspot-api-access/) and [Salesforce API access by plan](https://stackcostmatrix.com/salesforce-api-access/).

[Visit HubSpot](https://stackcostmatrix.com/go/hubspot)  [Visit Salesforce Sales Cloud](https://stackcostmatrix.com/go/salesforce)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## HubSpot + Salesforce Sales Cloud integration: frequently asked questions

### What are the minimum plan tiers required for the HubSpot + Salesforce Sales Cloud integration?

To unlock the native integration, HubSpot must be on the 'Professional' plan or higher and Salesforce Sales Cloud must be on the 'Professional' plan or higher. HubSpot's cheapest plan with API access is 'Free', so 'Professional' is a $500/mo upgrade at 10 seats.

### How much does the HubSpot + Salesforce Sales Cloud stack cost per month for a 10-person team?

At 10 seats with the required tiers (HubSpot 'Professional' + Salesforce Sales Cloud 'Professional'), the stack costs $1,750.00 per month.

### Is the HubSpot + Salesforce Sales Cloud integration native, and would Make or Zapier be cheaper?

The HubSpot + Salesforce Sales Cloud connection is native — no third-party middleware subscription is required. Connecting through Make on the cheapest API plans would cost about $1,260.59/month in total instead of $1,750.00, but you'd replace the native connector with a third-party automation.

### What are the limitations of the HubSpot + Salesforce Sales Cloud integration?

Custom object sync is an Enterprise-level capability in HubSpot's product catalog, so do not budget Professional expecting it. Every sync consumes Salesforce API calls, and a single contact sync can take up to four calls per record, so large imports need API headroom. You can connect only one Salesforce instance per HubSpot account, and login IP restrictions in Salesforce can block HubSpot from connecting unless you relax IP restrictions for the HubSpot app.

## Integrations related to HubSpot + Salesforce Sales Cloud

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 16 HubSpot integrations](https://stackcostmatrix.com/hubspot-integrations-cost/) and [all 13 Salesforce integrations](https://stackcostmatrix.com/salesforce-integrations-cost/).

- [HubSpot + Pipedrive](https://stackcostmatrix.com/stack/hubspot-and-pipedrive/): Middleware, $150.59 a month for 10 seats
- [HubSpot + Mailchimp](https://stackcostmatrix.com/stack/hubspot-and-mailchimp/): Native, $0.00 a month for 10 seats
- [Freshdesk + HubSpot](https://stackcostmatrix.com/stack/freshdesk-and-hubspot/): Native, $230.00 a month for 10 seats
- [Pipedrive + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/pipedrive-and-salesforce/): Middleware, $1,400.59 a month for 10 seats
- [Salesforce Sales Cloud + Stripe](https://stackcostmatrix.com/stack/salesforce-and-stripe/): Native, $1,250.00 a month for 10 seats
- [Salesforce Sales Cloud + Mailchimp](https://stackcostmatrix.com/stack/salesforce-and-mailchimp/): Middleware, $1,295.00 a month for 10 seats

HubSpot + Salesforce Sales Cloud is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/), the guide to [which HubSpot integrations need Professional](https://stackcostmatrix.com/hubspot-professional-integrations/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 21, 2026; prices: Dec 2, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [HubSpot official pricing ↗](https://www.hubspot.com/pricing)
- [HubSpot API / developer docs ↗](https://developers.hubspot.com/docs/api/overview)
- [Salesforce Sales Cloud official pricing ↗](https://www.salesforce.com/sales/pricing/)
- [Salesforce Sales Cloud API / developer docs ↗](https://developer.salesforce.com/)

## Compare costs

Choosing between them instead of connecting both? See [HubSpot vs Salesforce cost](https://stackcostmatrix.com/hubspot-vs-salesforce-cost/) for the true price at 5, 10 and 25 seats.
