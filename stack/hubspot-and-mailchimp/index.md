# HubSpot + Mailchimp Integration (2026): How It Works, Setup & True Cost

> How the HubSpot + Mailchimp integration works, how to set it up, and the plans it needs: HubSpot Free + Mailchimp Free, $0/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/hubspot-and-mailchimp/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / HubSpot + Mailchimp 

HubSpot's Mailchimp Campaign Sync app sends campaign activity into HubSpot one way and is eligible on Mailchimp Free, Essentials and Standard; background two-way contact sync is a separate Data Sync app that needs Data Hub Starter. Requires HubSpot on the 'Free' plan and Mailchimp on the 'Free' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 19, 2026 · Prices checked · Dec 2, 2026 · Setup steps: Dec 19, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect HubSpot and Mailchimp

**Does HubSpot integrate with Mailchimp?** Yes, HubSpot and Mailchimp connect natively, but there are two different HubSpot-built apps and they do different jobs. The Mailchimp Campaign Sync integration sends people who submit non-HubSpot forms into a Mailchimp list and shows Mailchimp email activity on HubSpot contact records. A separate Mailchimp Data Sync app syncs contacts one-way or two-way in the background, and HubSpot states that app requires Data Hub Starter or above.

[Setup guide: HubSpot: Use HubSpot's integration with Mailchimp ↗](https://knowledge.hubspot.com/forms/connect-non-hubspot-forms-to-mailchimp)

Diagram of how HubSpot and Mailchimp connect. HubSpot: Free plan · $0/mo for 10 seats. Mailchimp: Free plan · $0/mo for 10 seats. HubSpot to Mailchimp: contacts from non-HubSpot forms. Native app, 1-way, no connector fee.

Diagram: how HubSpot and Mailchimp connect, a native app. Drawn from the facts on this page.

 

### How do you set up HubSpot + Mailchimp?

1. In HubSpot, click the Marketplace icon in the top navigation bar, then select HubSpot Marketplace.
2. Use the search bar to locate and select the Mailchimp integration (Campaign Sync).
3. In the top right, click Install App.
4. In the dialog box, enter your Mailchimp login credentials, then click Log In.
5. Review the access requested for your account, and click Allow. You are redirected to your integration settings.
6. Go to Marketing > Forms (via More if it appears in your account).
7. Hover over the non-HubSpot form you want to sync, click Actions, and select Edit Mailchimp lists.
8. Select the Mailchimp list to sync contacts to, then click Save.
9. Optional, for email activity: go to Settings > Integrations > Connected Apps, click Mailchimp, then Integrations > Email service provider, and turn on "Show Mailchimp email activities on HubSpot contact records".

Steps follow [HubSpot's setup guide ↗](https://knowledge.hubspot.com/forms/connect-non-hubspot-forms-to-mailchimp), read Dec 19, 2026.

### What syncs between HubSpot and Mailchimp, and its limits

Contact sync in this integration is one-way, HubSpot to Mailchimp only, and only for people who submit a connected non-HubSpot form. HubSpot sends only the contact's first name, last name and email address. It will not retroactively add people who submitted the form before you connected Mailchimp and customised the form, and it cannot sync to a Mailchimp list that has required merge tags, because HubSpot sends no value for those tags. Auto-response emails are triggered only through Mailchimp's automation feature. In the other direction, email activity — sends, opens, clicks and bounces — can sync back to existing HubSpot contacts every 15 minutes, but only for campaigns sent no earlier than 30 days before connecting, with a non-empty subject and title, that are not part of an A/B test or a Customer Journey; historical activity covers only the previous month. If you need ongoing one- or two-way contact sync instead of form submissions, that is the separate Data Sync app, which does not sync groups, tags or email opens/clicks, and which requires Data Hub Starter or above.

### What it costs to connect HubSpot and Mailchimp

The one-way Mailchimp Campaign Sync route modelled here runs on HubSpot Free and Mailchimp Free, so the 10-seat total is $0/mo with no connector fee. HubSpot's separate Mailchimp Data Sync app, which syncs contacts in the background one way or both ways, requires Data Hub Starter or above and is not the route priced here. Model your own team size in the [HubSpot + Mailchimp integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=hubspot&b=mailchimp&seats=10).

Sources (checked Dec 19, 2026): [HubSpot: Use HubSpot's integration with Mailchimp ↗](https://knowledge.hubspot.com/forms/connect-non-hubspot-forms-to-mailchimp) · [HubSpot Marketplace: Mailchimp Campaign Sync ↗](https://ecosystem.hubspot.com/marketplace/listing/mailchimp-campaign-sync) · [HubSpot Marketplace: Mailchimp Data Sync ↗](https://ecosystem.hubspot.com/marketplace/listing/mailchimp-data-sync)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $0.00/mo ($0.00/yr)** for a 10-seat team —
HubSpot 'Free' ($0.00/mo) + Mailchimp 'Free' ($0.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($10.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for HubSpot + Mailchimp

The native connector is the cheapest route here. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: HubSpot + Mailchimp: monthly cost for 10 seats by route: Native connector $0.00; Make Core route $10.59; Zapier Professional route $29.99

Monthly cost for 10 seats by route, HubSpot + Mailchimp.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native HubSpot + Mailchimp connector | HubSpot 'Free' + Mailchimp 'Free' | $0.00 | 1-way (HubSpot → Mailchimp) |
| Make Core on the cheapest API plans | HubSpot 'Free' + Mailchimp 'Free' + Make | $10.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | HubSpot 'Free' + Mailchimp 'Free' + Zapier | $29.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [HubSpot + Mailchimp integration cost summary: $0 a month for 10 seats, nothing extra to connect; plans needed: HubSpot Free and Mailchimp Free](https://stackcostmatrix.com/og/hubspot-and-mailchimp.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Free' / 'Free' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 · Sources linked below.

## ! Plan requirements

Requires HubSpot on the 'Free' plan or higher — Requires Mailchimp on the 'Free' plan or higher.

HubSpot minimum tier
:   'Free'

Mailchimp minimum tier
:   'Free'

Middleware fee
:   None

No hidden cost: the native connector works on HubSpot 'Free' and Mailchimp 'Free', so connecting them adds nothing to what you already pay for the two tools.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | HubSpot | Mailchimp |
| --- | --- | --- |
| Connection type | Native   Source: [HubSpot docs ↗](https://developers.hubspot.com/docs/api/overview) · [Mailchimp docs ↗](https://mailchimp.com/developer/) · Verified Nov 3, 2026 | |
| Data sync direction | 1-way (HubSpot → Mailchimp) | |
| Setup time | 1–3 hours (difficulty 2/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [HubSpot API docs ↗](https://developers.hubspot.com/docs/api/overview) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Mailchimp API docs ↗](https://mailchimp.com/developer/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Free') 100 req/10 s · 250,000/day (private apps) Source: [HubSpot developers: Usage guidelines ↗](https://developers.hubspot.com/docs/developer-tooling/platform/usage-guidelines) · Verified Nov 3, 2026 | Yes  ('Free') Source: [Mailchimp: About API keys ↗](https://mailchimp.com/help/about-api-keys/) · Verified Nov 3, 2026 |
| Webhook support at required tier | No  ('Free') Workflow webhooks need Data Hub Professional Source: [HubSpot KB: Webhooks in workflows ↗](https://knowledge.hubspot.com/workflows/how-do-i-use-webhooks-with-hubspot-workflows) · Verified Nov 3, 2026 | No  ('Free') Source: [Mailchimp: About webhooks ↗](https://mailchimp.com/help/about-webhooks/) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [HubSpot API access by plan](https://stackcostmatrix.com/hubspot-api-access/) and [Mailchimp API access by plan](https://stackcostmatrix.com/mailchimp-api-access/).

[Visit HubSpot](https://stackcostmatrix.com/go/hubspot)  [Visit Mailchimp](https://stackcostmatrix.com/go/mailchimp)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## HubSpot + Mailchimp integration: frequently asked questions

### What are the minimum plan tiers required for the HubSpot + Mailchimp integration?

To unlock the native integration, HubSpot must be on the 'Free' plan or higher and Mailchimp must be on the 'Free' plan or higher. Those are each tool's cheapest plan with API access (HubSpot 'Free' at $0/mo and Mailchimp 'Free' at $0/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the HubSpot + Mailchimp stack cost per month for a 10-person team?

At 10 seats with the required tiers (HubSpot 'Free' + Mailchimp 'Free'), the stack costs $0.00 per month.

### Is the HubSpot + Mailchimp integration native, and would Make or Zapier be cheaper?

The HubSpot + Mailchimp connection is native — no third-party middleware subscription is required. Make would cost about $10.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the HubSpot + Mailchimp integration?

The Campaign Sync route modelled here is one-way, from HubSpot to Mailchimp. Background contact sync, one way or both ways, runs through HubSpot's separate Mailchimp Data Sync app and requires Data Hub Starter or above.

## Integrations related to HubSpot + Mailchimp

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 16 HubSpot integrations](https://stackcostmatrix.com/hubspot-integrations-cost/) and [all 11 Mailchimp integrations](https://stackcostmatrix.com/mailchimp-integrations-cost/).

- [Freshdesk + HubSpot](https://stackcostmatrix.com/stack/freshdesk-and-hubspot/): Native, $230.00 a month for 10 seats
- [HubSpot + Salesforce Sales Cloud](https://stackcostmatrix.com/stack/hubspot-and-salesforce/): Native, $1,750.00 a month for 10 seats
- [Intercom + HubSpot](https://stackcostmatrix.com/stack/intercom-and-hubspot/): Native, $290.00 a month for 10 seats
- [Pipedrive + Mailchimp](https://stackcostmatrix.com/stack/pipedrive-and-mailchimp/): Native, $390.00 a month for 10 seats
- [Salesforce Sales Cloud + Mailchimp](https://stackcostmatrix.com/stack/salesforce-and-mailchimp/): Middleware, $1,295.00 a month for 10 seats
- [Stripe + Mailchimp](https://stackcostmatrix.com/stack/stripe-and-mailchimp/): Middleware, $15.00 a month for 10 seats

HubSpot + Mailchimp is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/), the guide to [which HubSpot integrations need Professional](https://stackcostmatrix.com/hubspot-professional-integrations/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [HubSpot official pricing ↗](https://www.hubspot.com/pricing)
- [HubSpot API / developer docs ↗](https://developers.hubspot.com/docs/api/overview)
- [Mailchimp official pricing ↗](https://mailchimp.com/pricing/)
- [Mailchimp API / developer docs ↗](https://mailchimp.com/developer/)
