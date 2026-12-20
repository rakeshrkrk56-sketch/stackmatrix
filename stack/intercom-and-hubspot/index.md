# Intercom + HubSpot Integration (2026): How It Works, Setup & True Cost

> How the Intercom + HubSpot integration works, how to set it up, and the plans it needs: Intercom Essential + HubSpot Free, $290/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/intercom-and-hubspot/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Intercom + HubSpot 

Intercom's HubSpot app works on Intercom Essential and any HubSpot plan, but it only syncs one way, from Intercom into HubSpot. Requires Intercom on the 'Essential' plan and HubSpot on the 'Free' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 19, 2026 · Prices checked · Dec 2, 2026 · Setup steps: Dec 19, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Intercom and HubSpot

**Does Intercom integrate with HubSpot?** Yes. Install Intercom's HubSpot app: it sends Intercom leads and their conversations into HubSpot as contacts and timeline activities, and surfaces HubSpot data (owner, lifecycle stage, deal status) inside the Intercom inbox. You need admin access in HubSpot, and data is written mainly one way, Intercom to HubSpot.

[Setup guide: Intercom: HubSpot app ↗](https://www.intercom.com/help/en/articles/2128216-hubspot-app)

Diagram of how Intercom and HubSpot connect. Intercom: Essential plan · $290/mo for 10 seats. HubSpot: Free plan · $0/mo for 10 seats. Intercom to HubSpot: leads as contacts, conversations logged. Native app, 1-way, no connector fee.

Diagram: how Intercom and HubSpot connect, a native app. Drawn from the facts on this page.

 

### How do you set up Intercom + HubSpot?

1. Make sure you have admin access in your HubSpot account — Intercom lists this as the prerequisite.
2. Install the HubSpot app from Intercom's App Store (App Store, then HubSpot) and follow the on-screen prompts to connect your HubSpot account. Intercom's help article has an "Install the HubSpot app" section, but the detailed install clicks did not render in the page text we could read, so follow the prompts rather than a click-by-click list.
3. Open App Store, then HubSpot, then Settings and choose how leads are sent: enable "Automatic contact creation" to create a HubSpot contact for every Intercom lead and user with an email address, or leave it off and create contacts manually with the "Create contact" button in the HubSpot app card next to a conversation in the inbox.
4. In the same settings, open "Map data sent to HubSpot" and map any extra Intercom qualification attributes to HubSpot contact attributes.
5. Optional: use the Automation Basics "Qualify leads" tool to create HubSpot contacts automatically as a follow-up action when a lead is qualified.
6. Optional: in HubSpot, build workflows triggered by Intercom conversations — choose "Intercom conversation" under "Intercom triggers" and filter on things like transcript keywords (for example, only conversations where the transcript contains "pricing").

Steps follow [Intercom's setup guide ↗](https://www.intercom.com/help/en/articles/2128216-hubspot-app), read Dec 19, 2026.

### What syncs between Intercom and HubSpot, and its limits

Leads become HubSpot contacts, qualification details map to contact properties, and conversation transcripts appear as activities on the contact timeline. The Intercom owner becomes the HubSpot owner if that person exists in HubSpot; if there is no Intercom owner and you create the contact manually, you become the owner. HubSpot's marketplace listing also lists stage syncing to contact properties and status to deal properties. Timing matters: end-user replies sync in real time, but teammate replies only sync once the conversation is closed. Only one-on-one conversations show in HubSpot — emails sent in a Series are mass outbound and do not appear. Syncing Intercom conversation fields (such as the conversation rating updated date) to HubSpot is not available in the app; Intercom suggests Zapier or webhooks plus the HubSpot API for that. Uninstalling stops new syncing but deletes nothing in either app. HubSpot data is also displayed inside Intercom, so the one-way label describes the write direction, not everything you see.

### What it costs to connect Intercom and HubSpot

Intercom's plan page lists Essential at $29/seat/mo on monthly billing, so this page models Intercom Essential with HubSpot Free: $290/mo for 10 seats, with no connector fee. That corrects the $390/mo this page previously showed. Neither vendor states the minimum plan on its side, so the Essential and Free floors are this page's model, not vendor-confirmed requirements. Model your own team size in the [Intercom + HubSpot integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=intercom&b=hubspot&seats=10).

Sources (checked Dec 19, 2026): [Intercom: HubSpot app ↗](https://www.intercom.com/help/en/articles/2128216-hubspot-app) · [HubSpot Marketplace: Intercom ↗](https://ecosystem.hubspot.com/marketplace/listing/intercom) · [Intercom: Fin and Intercom plans explained ↗](https://www.intercom.com/help/en/articles/18348339-fin-and-intercom-plans-explained)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $290.00/mo ($3,480.00/yr)** for a 10-seat team —
Intercom 'Essential' ($290.00/mo) + HubSpot 'Free' ($0.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($300.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for Intercom + HubSpot

The native connector is the cheapest route here. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: Intercom + HubSpot: monthly cost for 10 seats by route: Native connector $290.00; Make Core route $300.59; Zapier Professional route $319.99

Monthly cost for 10 seats by route, Intercom + HubSpot.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Intercom + HubSpot connector | Intercom 'Essential' + HubSpot 'Free' | $290.00 | 1-way (Intercom → HubSpot) |
| Make Core on the cheapest API plans | Intercom 'Essential' + HubSpot 'Free' + Make | $300.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | Intercom 'Essential' + HubSpot 'Free' + Zapier | $319.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Intercom + HubSpot integration cost summary: $290 a month for 10 seats, nothing extra to connect; plans needed: Intercom Essential and HubSpot Free](https://stackcostmatrix.com/og/intercom-and-hubspot.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Essential' / 'Free' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 · Sources linked below.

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

To unlock the native integration, Intercom must be on the 'Essential' plan or higher and HubSpot must be on the 'Free' plan or higher. Those are each tool's cheapest plan with API access (Intercom 'Essential' at $290/mo and HubSpot 'Free' at $0/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Intercom + HubSpot stack cost per month for a 10-person team?

At 10 seats with the required tiers (Intercom 'Essential' + HubSpot 'Free'), the stack costs $290.00 per month.

### Is the Intercom + HubSpot integration native, and would Make or Zapier be cheaper?

The Intercom + HubSpot connection is native — no third-party middleware subscription is required. Make would cost about $300.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the Intercom + HubSpot integration?

You need admin access in HubSpot to install. Neither vendor page we checked states the minimum HubSpot plan, and Intercom's current plan page gates the Salesforce and Marketo integrations to Advanced and above without mentioning HubSpot at all, so this page models Intercom Essential plus HubSpot Free without either minimum being vendor-confirmed; the HubSpot workflow-trigger feature in particular may need a paid HubSpot plan. HubSpot's marketplace listing still names old Intercom plans (Starter, Support, Engage, Convert), so it is stale on plan names.

## Integrations related to Intercom + HubSpot

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 8 Intercom integrations](https://stackcostmatrix.com/intercom-integrations-cost/) and [all 16 HubSpot integrations](https://stackcostmatrix.com/hubspot-integrations-cost/).

- [Pipedrive + Intercom](https://stackcostmatrix.com/stack/pipedrive-and-intercom/): Native, $430.00 a month for 10 seats
- [Intercom + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/intercom-and-salesforce/): Native, $2,240.00 a month for 10 seats
- [Intercom + Stripe](https://stackcostmatrix.com/stack/intercom-and-stripe/): Native, $290.00 a month for 10 seats
- [HubSpot + Zendesk](https://stackcostmatrix.com/stack/hubspot-and-zendesk/): Native, $550.00 a month for 10 seats
- [Freshdesk + HubSpot](https://stackcostmatrix.com/stack/freshdesk-and-hubspot/): Native, $230.00 a month for 10 seats
- [HubSpot + Slack](https://stackcostmatrix.com/stack/hubspot-and-slack/): Native, $0.00 a month for 10 seats

Intercom + HubSpot is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/), the guide to [which HubSpot integrations need Professional](https://stackcostmatrix.com/hubspot-professional-integrations/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Intercom official pricing ↗](https://www.intercom.com/pricing)
- [Intercom API / developer docs ↗](https://developers.intercom.com/)
- [HubSpot official pricing ↗](https://www.hubspot.com/pricing)
- [HubSpot API / developer docs ↗](https://developers.hubspot.com/docs/api/overview)
