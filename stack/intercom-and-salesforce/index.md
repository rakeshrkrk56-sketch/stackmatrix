# Intercom + Salesforce Sales Cloud Integration (2026): How It Works, Setup & True Cost

> How the Intercom + Salesforce Sales Cloud integration works and how to set it up, plus the plans it needs and the 10-seat cost ($2,240/mo).

Source page: https://stackcostmatrix.com/stack/intercom-and-salesforce/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Intercom + Salesforce Sales Cloud 

Intercom's own Salesforce app syncs leads, contacts and their attributes, with the sync direction chosen per attribute, and can log conversations as Salesforce tasks and create cases; it is only on Intercom's Advanced and Expert plans. Salesforce Professional needs the paid Web Services API add-on at $25/user/mo for API access, and that add-on is included in the Salesforce line on this page. Requires Intercom on the 'Advanced' plan and Salesforce Sales Cloud on the 'Professional' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 19, 2026 · Prices checked · Dec 2, 2026 (Salesforce prices: Oct 17, 2026) · Setup steps: Dec 19, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Intercom and Salesforce Sales Cloud

**Does Intercom integrate with Salesforce Sales Cloud?** Yes. Intercom's own Salesforce app syncs leads, users and contacts and their attributes between the two, in a direction you choose per attribute, and can log conversations as Salesforce tasks and create cases. It requires Intercom Advanced or Expert. On the Salesforce side it needs an edition with API access: Enterprise or Unlimited, or Professional only with the paid Web Services API add-on.

[Setup guide: Intercom: Install the Salesforce integration ↗](https://www.intercom.com/help/en/articles/4497943-install-salesforce-integration)

Diagram of how Intercom and Salesforce Sales Cloud connect. Intercom: Advanced plan · $990/mo for 10 seats. Salesforce Sales Cloud: Professional + API add-on · $1,250/mo for 10 seats. Intercom to Salesforce Sales Cloud: new leads, data and conversations. Salesforce Sales Cloud to Intercom: lead, account and opportunity details. Native app, 2-way, no connector fee.

Diagram: how Intercom and Salesforce Sales Cloud connect, a native app. Drawn from the facts on this page.

 

### How do you set up Intercom + Salesforce Sales Cloud?

1. Confirm the prerequisites first: Intercom Advanced or Expert (sandbox installs need Expert and a test workspace), a Salesforce edition with API access, and a regular, not API-only, Salesforce user with API Enabled, View All Data, and read/write access to Leads, Contacts, Accounts and Tasks. Intercom's help page did not expose its exact install click-path in the text checked, so the install step below is written only at the level verified.
2. Install the Salesforce app in Intercom and connect the Salesforce user. To change the connected user later, disconnect and reconnect as the new user; do not uninstall, which clears attribute mappings.
3. Map leads and contacts, either by a unique identifier present in both systems (recommended; only Salesforce email or text fields are supported as the identifier) or by email address, then save settings.
4. Map attributes: select the leads or contacts tab, click Map new attribute, choose the Intercom attribute and Salesforce field with compatible data types, choose the sync direction (Intercom to Salesforce or Salesforce to Intercom), set any do-not-sync conditions, and click Add.
5. Click Save settings. The workspace admin is emailed when the initial sync completes.
6. Optionally enable automatic conversation-to-task creation under App Store, then Salesforce, then Settings, and configure case creation using a custom form or Salesforce Case Record Type layouts.

Steps follow [Intercom's setup guide ↗](https://www.intercom.com/help/en/articles/4497943-install-salesforce-integration), read Dec 19, 2026.

### What syncs between Intercom and Salesforce Sales Cloud, and its limits

Mapped attributes stay in sync automatically as they change in either system, subject to data-type compatibility: for example Salesforce string, picklist and email fields map to Intercom Text, boolean to true/false, numeric and currency to Number or Decimal, and datetime and date to Date. Reference-type fields sync as the raw Reference ID, not the referenced value. Duplicates resolve by priority: Intercom Users over Leads, Salesforce Contacts over Leads, then most recently updated. Salesforce lead owners are auto-mapped to Intercom teammate profiles. Attribute sync is per-attribute one-way, because you pick the direction for each attribute, so two-way means both directions are available across attributes, not bidirectional sync of the same field.

### What it costs to connect Intercom and Salesforce Sales Cloud

This page models Intercom Advanced ($99/seat/mo on monthly billing) with Salesforce Professional: $2,240/mo for 10 seats, with no connector fee. The Salesforce line already includes the paid Web Services API add-on Professional needs for API access, modelled at $25/user/mo on top of the $100/user plan. Enterprise or Unlimited include API access but cost more per seat, so Professional plus the add-on is the cheapest working route modelled here. Model your own team size in the [Intercom + Salesforce Sales Cloud integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=intercom&b=salesforce&seats=10).

Sources (checked Dec 19, 2026): [Intercom: Install the Salesforce integration ↗](https://www.intercom.com/help/en/articles/4497943-install-salesforce-integration) · [Intercom: Fin and Intercom plans explained ↗](https://www.intercom.com/help/en/articles/18348339-fin-and-intercom-plans-explained)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $2,240.00/mo ($26,880.00/yr)** for a 10-seat team —
Intercom 'Advanced' ($990.00/mo) + Salesforce Sales Cloud 'Professional' ($1,250.00/mo),
no middleware required.
Alternative: skip the native tier upgrade and run via Make/Zapier middleware for ~$1,550.59/mo all-in (adds a third-party dependency). Salesforce's $1,250.00 is the Professional plan ($100/user) plus the API add-on, which Salesforce sells through an account executive; this page models it at $25/user ($250 at 10 seats).

 

## Native vs middleware for Intercom + Salesforce Sales Cloud

The connector routes are cheaper on paper because they skip the forced plan upgrade. The trade-off: you swap the native connector for a third-party automation you build and maintain, sync stays 1-way per automation, and the connector bills by usage.

Chart: Intercom + Salesforce Sales Cloud: monthly cost for 10 seats by route: Native connector $2,240.00; Make Core route $1,550.59; Zapier Professional route $1,569.99

Monthly cost for 10 seats by route, Intercom + Salesforce Sales Cloud.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Intercom + Salesforce Sales Cloud connector | Intercom 'Advanced' + Salesforce Sales Cloud 'Professional' | $2,240.00 | 2-way (direction chosen per attribute) |
| Make Core on the cheapest API plans | Intercom 'Essential' + Salesforce Sales Cloud 'Professional' + Make | $1,550.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | Intercom 'Essential' + Salesforce Sales Cloud 'Professional' + Zapier | $1,569.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Intercom + Salesforce Sales Cloud integration cost summary: $2,240 a month for 10 seats, $700 of it is the hidden cost to connect; plans needed: Intercom Advanced and Salesforce Sales Cloud Professional](https://stackcostmatrix.com/og/intercom-and-salesforce.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Advanced' / 'Professional' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 (exceptions listed at the top) · Sources linked below.

## ! Hidden Cost Trap

Requires Intercom on the 'Advanced' plan or higher — Requires Salesforce Sales Cloud on the 'Professional' plan or higher.

Intercom minimum tier
:   'Advanced'

Salesforce Sales Cloud minimum tier
:   'Professional'

Middleware fee
:   None

The hidden cost is a forced plan upgrade: Intercom needs 'Advanced', $700/mo more than 'Essential', its cheapest plan with API access. That adds $700/mo for 10 seats just to connect the two tools. Running the same connection through Make on the cheapest API plans would cost about $1,550.59/mo in total instead of $2,240/mo, but you'd give up the native connector.

 [Skip the native tier upgrade: connect Intercom + Salesforce Sales Cloud via Make.com middleware instead](https://stackcostmatrix.com/go/make) 

Affiliate link — we may earn a commission at no extra cost to you.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Intercom | Salesforce Sales Cloud |
| --- | --- | --- |
| Connection type | Native   Source: [Intercom docs ↗](https://developers.intercom.com/) · [Salesforce Sales Cloud docs ↗](https://developer.salesforce.com/) · Verified Nov 12, 2026 | |
| Data sync direction | 2-way (direction chosen per attribute) | |
| Setup time | Half a day (difficulty 3/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Intercom API docs ↗](https://developers.intercom.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Salesforce Sales Cloud API docs ↗](https://developer.salesforce.com/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Advanced') Paid workspaces Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 | Yes  ('Professional') Web Services API add-on (modeled at $25/user) Source: [Salesforce developers: Supported editions ↗](https://developer.salesforce.com/docs/platform/api-rest/guide/intro-rest-compatible-editions.html) · Verified Nov 3, 2026 |
| Webhook support at required tier | Yes  ('Advanced') Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 | No  ('Professional') Change Data Capture (Salesforce's change-event feed) isn't available on Professional, so sync runs through the REST API. Source: [Salesforce developers: Change Data Capture ↗](https://developer.salesforce.com/docs/atlas.en-us.change_data_capture.meta/change_data_capture/cdc_intro.htm) · Verified Nov 8, 2026 |

API and webhook access can change with the plan you are on: see [Intercom API access by plan](https://stackcostmatrix.com/intercom-api-access/) and [Salesforce API access by plan](https://stackcostmatrix.com/salesforce-api-access/).

[Visit Intercom](https://stackcostmatrix.com/go/intercom)  [Visit Salesforce Sales Cloud](https://stackcostmatrix.com/go/salesforce)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Intercom + Salesforce Sales Cloud integration: frequently asked questions

### What are the minimum plan tiers required for the Intercom + Salesforce Sales Cloud integration?

To unlock the native integration, Intercom must be on the 'Advanced' plan or higher and Salesforce Sales Cloud must be on the 'Professional' plan or higher. Intercom's cheapest plan with API access is 'Essential', so 'Advanced' is a $700/mo upgrade at 10 seats.

### How much does the Intercom + Salesforce Sales Cloud stack cost per month for a 10-person team?

At 10 seats with the required tiers (Intercom 'Advanced' + Salesforce Sales Cloud 'Professional'), the stack costs $2,240.00 per month.

### Is the Intercom + Salesforce Sales Cloud integration native, and would Make or Zapier be cheaper?

The Intercom + Salesforce Sales Cloud connection is native — no third-party middleware subscription is required. Connecting through Make on the cheapest API plans would cost about $1,550.59/month in total instead of $2,240.00, but you'd replace the native connector with a third-party automation.

### What are the limitations of the Intercom + Salesforce Sales Cloud integration?

The Salesforce integration is included on Intercom Advanced and Expert, not Essential. Salesforce Professional does not include API access by default, so Professional works only with the paid Web Services API add-on; otherwise Enterprise or Unlimited is required. Sync direction is chosen per attribute, so the same field does not sync both ways, and reference-type fields sync as raw IDs rather than the referenced values.

## Integrations related to Intercom + Salesforce Sales Cloud

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 8 Intercom integrations](https://stackcostmatrix.com/intercom-integrations-cost/) and [all 13 Salesforce integrations](https://stackcostmatrix.com/salesforce-integrations-cost/).

- [Pipedrive + Intercom](https://stackcostmatrix.com/stack/pipedrive-and-intercom/): Native, $430.00 a month for 10 seats
- [Intercom + ActiveCampaign](https://stackcostmatrix.com/stack/intercom-and-activecampaign/): Middleware, $315.59 a month for 10 seats
- [Intercom + Mailchimp](https://stackcostmatrix.com/stack/intercom-and-mailchimp/): Native, $290.00 a month for 10 seats
- [Salesforce Sales Cloud + Zendesk](https://stackcostmatrix.com/stack/salesforce-and-zendesk/): Native, $1,800.00 a month for 10 seats
- [Salesforce Sales Cloud + Mailchimp](https://stackcostmatrix.com/stack/salesforce-and-mailchimp/): Middleware, $1,295.00 a month for 10 seats
- [Salesforce Sales Cloud + Slack](https://stackcostmatrix.com/stack/salesforce-and-slack/): Native, $2,037.50 a month for 10 seats

Intercom + Salesforce Sales Cloud is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Intercom official pricing ↗](https://www.intercom.com/pricing)
- [Intercom API / developer docs ↗](https://developers.intercom.com/)
- [Salesforce Sales Cloud official pricing ↗](https://www.salesforce.com/sales/pricing/)
- [Salesforce Sales Cloud API / developer docs ↗](https://developer.salesforce.com/)
