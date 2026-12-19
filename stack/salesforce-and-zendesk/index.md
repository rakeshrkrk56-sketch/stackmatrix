# Salesforce Sales Cloud + Zendesk Integration (2026): How It Works, Setup & True Cost

> How the Salesforce Sales Cloud + Zendesk integration works and how to set it up, plus the plans it needs and the 10-seat cost ($1,800/mo).

Source page: https://stackcostmatrix.com/stack/salesforce-and-zendesk/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Salesforce Sales Cloud + Zendesk 

Zendesk's Salesforce integration works on every Zendesk Suite plan from Team up, but Salesforce Professional still needs the $25/user API add-on. Requires Salesforce Sales Cloud on the 'Professional' plan and Zendesk on the 'Suite Team' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 19, 2026 · Prices checked · Dec 2, 2026 (Salesforce prices: Oct 17, 2026; Zendesk Suite Growth price: Nov 3, 2026, as its pricing page does not list that plan) · Setup steps: Dec 19, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Salesforce Sales Cloud and Zendesk

**Does Salesforce Sales Cloud integrate with Zendesk?** Yes. Zendesk builds the Salesforce integration and you configure it in Zendesk Admin Center. Salesforce accounts become Zendesk organizations and contacts or leads become Zendesk users, while Zendesk tickets sync back into Salesforce as Cases. Each object syncs one way.

[Setup guide: Zendesk: Setting up the Zendesk for Salesforce integration ↗](https://support.zendesk.com/hc/en-us/articles/4408821555482-Setting-up-the-Zendesk-for-Salesforce-integration?page=2)

Diagram of how Salesforce Sales Cloud and Zendesk connect. Salesforce Sales Cloud: Professional + API add-on · $1,250/mo for 10 seats. Zendesk: Suite Team plan · $550/mo for 10 seats. Salesforce Sales Cloud to Zendesk: accounts become organizations. Zendesk to Salesforce Sales Cloud: tickets sync to Cases. Native app, 1-way per object, no connector fee.

Diagram: how Salesforce Sales Cloud and Zendesk connect, a native app. Drawn from the facts on this page.

 

### How do you set up Salesforce Sales Cloud + Zendesk?

1. Check editions and admins first: Zendesk says the integration works with Salesforce Performance, Unlimited, Enterprise, or Developer Edition, or another edition with Salesforce API rights — such as Professional with the API add-on. You must be a Zendesk Support administrator and a Salesforce administrator; an API-only Salesforce user cannot connect it.
2. In Salesforce, open Setup > Settings > Security > Session Settings and clear Lock sessions to the IP address from which they originated; otherwise the integration disconnects when a session expires. Zendesk recommends testing in sandbox environments first.
3. In Zendesk Admin Center, click Apps and integrations, then Integrations > Integrations, and click Salesforce (click Add connection if connections already exist).
4. Select Production or Sandbox, agree to the Built by Zendesk Terms of Use, click Connect Salesforce, and sign in with Salesforce admin credentials. The connection appears with every feature still inactive.
5. Open the options menu next to the connection and click Configure to turn on the features you need: accounts-to-organizations and contacts/leads-to-users data sync (with filters, matching criteria, and field mapping), and ticket sync — which also involves installing the ticket sync package in Admin Center and mapping ticket fields to Case fields.

Steps follow [Zendesk's setup guide ↗](https://support.zendesk.com/hc/en-us/articles/4408821555482-Setting-up-the-Zendesk-for-Salesforce-integration?page=2), read Dec 19, 2026.

### What syncs between Salesforce Sales Cloud and Zendesk, and its limits

Data sync is one-way, Salesforce → Zendesk: organizations and users are created and updated when Salesforce accounts, contacts, or leads are created or a mapped field changes, and changes made in Zendesk are not reflected back in Salesforce. It works between one Salesforce organization and one Zendesk account, consumes Salesforce streaming API governor limits, and sync filters are capped at three ALL and three ANY conditions. Ticket sync is one-way the other way, Zendesk → Salesforce Cases, using standard field mappings plus optional custom mappings. Ticket attachments do not sync, closed tickets do not sync, and ticket comments are not synced to a Case field (Ticket View can display them). If the admin who connected the integration is downgraded, it stops working until another admin reconnects it.

### What it costs to connect Salesforce Sales Cloud and Zendesk

Minimum plans on this page: Salesforce Professional plus the API add-on ($125/seat/mo in the site data) and Zendesk Suite Team ($55/seat/mo). For 10 seats the total is $1,800/mo, with no connector fee. The trap is the API add-on: Professional alone is not enough, while Enterprise includes API access. Model your own team size in the [Salesforce Sales Cloud + Zendesk integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=salesforce&b=zendesk&seats=10).

Sources (checked Dec 19, 2026): [Zendesk: Setting up the Zendesk for Salesforce integration ↗](https://support.zendesk.com/hc/en-us/articles/4408821555482-Setting-up-the-Zendesk-for-Salesforce-integration?page=2) · [Zendesk: Configuring data sync from Salesforce to Zendesk ↗](https://support.zendesk.com/hc/en-us/articles/4408828539290-Configuring-data-sync-from-Salesforce-to-Zendesk) · [Zendesk: Setting up ticket sync from Zendesk to Salesforce ↗](https://support.zendesk.com/hc/en-us/articles/4408828449050-Setting-up-ticket-sync-from-Zendesk-to-Salesforce)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $1,800.00/mo ($21,600.00/yr)** for a 10-seat team —
Salesforce Sales Cloud 'Professional' ($1,250.00/mo) + Zendesk 'Suite Team' ($550.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($1,810.59/mo all-in) — the native path is cheaper. Salesforce's $1,250.00 is the Professional plan ($100/user) plus the API add-on, which Salesforce sells through an account executive; this page models it at $25/user ($250 at 10 seats).

 

## Native vs middleware for Salesforce Sales Cloud + Zendesk

The native connector is the cheapest route here. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: Salesforce Sales Cloud + Zendesk: monthly cost for 10 seats by route: Native connector $1,800.00; Make Core route $1,810.59; Zapier Professional route $1,829.99

Monthly cost for 10 seats by route, Salesforce Sales Cloud + Zendesk.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Salesforce Sales Cloud + Zendesk connector | Salesforce Sales Cloud 'Professional' + Zendesk 'Suite Team' | $1,800.00 | 1-way per object (accounts → Zendesk, tickets → Salesforce) |
| Make Core on the cheapest API plans | Salesforce Sales Cloud 'Professional' + Zendesk 'Suite Team' + Make | $1,810.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | Salesforce Sales Cloud 'Professional' + Zendesk 'Suite Team' + Zapier | $1,829.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Salesforce Sales Cloud + Zendesk integration cost summary: $1,800 a month for 10 seats, nothing extra to connect; plans needed: Salesforce Sales Cloud Professional and Zendesk Suite Team](https://stackcostmatrix.com/og/salesforce-and-zendesk.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Professional' / 'Suite Team' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 (exceptions listed at the top) · Sources linked below.

## ! Plan requirements

Requires Salesforce Sales Cloud on the 'Professional' plan or higher — Requires Zendesk on the 'Suite Team' plan or higher.

Salesforce Sales Cloud minimum tier
:   'Professional'

Zendesk minimum tier
:   'Suite Team'

Middleware fee
:   None

No hidden cost: the native connector works on Salesforce Sales Cloud 'Professional' and Zendesk 'Suite Team', so connecting them adds nothing to what you already pay for the two tools.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Salesforce Sales Cloud | Zendesk |
| --- | --- | --- |
| Connection type | Native   Source: [Salesforce Sales Cloud docs ↗](https://developer.salesforce.com/) · [Zendesk docs ↗](https://developer.zendesk.com/) · Verified Nov 3, 2026 | |
| Data sync direction | 1-way per object (accounts → Zendesk, tickets → Salesforce) | |
| Setup time | 1–3 hours (difficulty 2/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Salesforce Sales Cloud API docs ↗](https://developer.salesforce.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Zendesk API docs ↗](https://developer.zendesk.com/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Professional') Web Services API add-on (modeled at $25/user) Source: [Salesforce developers: Supported editions ↗](https://developer.salesforce.com/docs/platform/api-rest/guide/intro-rest-compatible-editions.html) · Verified Nov 3, 2026 | Yes  ('Suite Team') 200 requests/min Source: [Zendesk developers: Rate limits ↗](https://developer.zendesk.com/api-reference/introduction/rate-limits/) · Verified Nov 3, 2026 |
| Webhook support at required tier | No  ('Professional') Change Data Capture (Salesforce's change-event feed) isn't available on Professional, so sync runs through the REST API. Source: [Salesforce developers: Change Data Capture ↗](https://developer.salesforce.com/docs/atlas.en-us.change_data_capture.meta/change_data_capture/cdc_intro.htm) · Verified Nov 8, 2026 | Yes  ('Suite Team') Source: [Zendesk: Creating webhooks ↗](https://support.zendesk.com/hc/en-us/articles/4408839108378) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Salesforce API access by plan](https://stackcostmatrix.com/salesforce-api-access/) and [Zendesk API access by plan](https://stackcostmatrix.com/zendesk-api-access/).

[Visit Salesforce Sales Cloud](https://stackcostmatrix.com/go/salesforce)  [Visit Zendesk](https://stackcostmatrix.com/go/zendesk)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Salesforce Sales Cloud + Zendesk integration: frequently asked questions

### What are the minimum plan tiers required for the Salesforce Sales Cloud + Zendesk integration?

To unlock the native integration, Salesforce Sales Cloud must be on the 'Professional' plan or higher and Zendesk must be on the 'Suite Team' plan or higher. Those are each tool's cheapest plan with API access (Salesforce Sales Cloud 'Professional' at $1,250/mo and Zendesk 'Suite Team' at $550/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Salesforce Sales Cloud + Zendesk stack cost per month for a 10-person team?

At 10 seats with the required tiers (Salesforce Sales Cloud 'Professional' + Zendesk 'Suite Team'), the stack costs $1,800.00 per month.

### Is the Salesforce Sales Cloud + Zendesk integration native, and would Make or Zapier be cheaper?

The Salesforce Sales Cloud + Zendesk connection is native — no third-party middleware subscription is required. Make would cost about $1,810.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the Salesforce Sales Cloud + Zendesk integration?

It needs Salesforce Enterprise or above, or Professional with the API add-on. Account data syncs one way, from Salesforce to Zendesk, and ticket comments aren't synced to a Case field (Ticket View can display them).

## Integrations related to Salesforce Sales Cloud + Zendesk

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 13 Salesforce integrations](https://stackcostmatrix.com/salesforce-integrations-cost/) and [all 11 Zendesk integrations](https://stackcostmatrix.com/zendesk-integrations-cost/).

- [Intercom + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/intercom-and-salesforce/): Native, $2,240.00 a month for 10 seats
- [Salesforce Sales Cloud + Slack](https://stackcostmatrix.com/stack/salesforce-and-slack/): Native, $1,737.50 a month for 10 seats
- [Salesforce Sales Cloud + Calendly](https://stackcostmatrix.com/stack/salesforce-and-calendly/): Native, $1,850.00 a month for 10 seats
- [Pipedrive + Zendesk](https://stackcostmatrix.com/stack/pipedrive-and-zendesk/): Native, $690.00 a month for 10 seats
- [Slack + Zendesk](https://stackcostmatrix.com/stack/slack-and-zendesk/): Native, $550.00 a month for 10 seats
- [Zendesk + Asana](https://stackcostmatrix.com/stack/zendesk-and-asana/): Native, $684.90 a month for 10 seats

Salesforce Sales Cloud + Zendesk is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Salesforce Sales Cloud official pricing ↗](https://www.salesforce.com/sales/pricing/)
- [Salesforce Sales Cloud API / developer docs ↗](https://developer.salesforce.com/)
- [Zendesk official pricing ↗](https://www.zendesk.com/pricing/)
- [Zendesk API / developer docs ↗](https://developer.zendesk.com/)
