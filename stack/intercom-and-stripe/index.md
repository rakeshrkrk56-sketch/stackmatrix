# Intercom + Stripe Integration (2026): How It Works, Setup & True Cost

> How the Intercom + Stripe integration works, how to set it up, and the plans it needs: Intercom Essential + Stripe Standard, $390/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/intercom-and-stripe/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Intercom + Stripe 

Billing data enriches chat profiles on base plans. Requires Intercom on the 'Essential' plan and Stripe on the 'Standard' plan for full 2-way sync.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Nov 3, 2026 · Prices checked · Nov 28, 2026 · Setup steps: Nov 10, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How the Intercom + Stripe integration works

Install Stripe from the Intercom App Store and turn on sync. Intercom imports each customer's Stripe data, such as plan, interval, account balance and delinquency, as custom attributes, so you can segment and message customers by billing status. Agents can see Stripe details in the inbox and add or link a customer to Stripe without leaving Intercom.

[Setup guide: Intercom help: Stripe app ↗](https://www.intercom.com/help/en/articles/1829591-stripe-app)

Diagram of how Intercom and Stripe connect. Intercom: Essential plan · $390/mo for 10 seats. Stripe: Standard plan · $0/mo for 10 seats. Stripe to Intercom: plan, balance, delinquency attributes. Intercom to Stripe: customers added or linked from the inbox. Native app, 2-way, no connector fee.

Diagram: how Intercom and Stripe connect, a native app. Drawn from the facts on this page.

 

### How do you set up Intercom + Stripe?

1. Find Stripe in the Intercom App Store and click Install now. You need to be an admin in Stripe; a Stripe developer account can't connect third-party apps.
2. Connect your Stripe account. To add another account later, go to App Store > Stripe > Settings and click Add new account.
3. Turn on sync to import your Stripe customer data into Intercom.
4. In the inbox, click Edit apps in the right sidebar and pin Stripe so agents see billing details next to each conversation.

Steps follow [Intercom's setup guide ↗](https://www.intercom.com/help/en/articles/1829591-stripe-app), read Nov 10, 2026.

**Limitations:** Customers are matched by email address. Only live-mode Stripe data syncs, not test mode, and extra Stripe accounts sync attributes only, not the inbox app. You need to be a Stripe admin to connect it.

Sources (checked Nov 8, 2026; setup guide read again for the steps on Nov 10, 2026): [Intercom help: Stripe app ↗](https://www.intercom.com/help/en/articles/1829591-stripe-app)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $390.00/mo ($4,680.00/yr)** for a 10-seat team —
Intercom 'Essential' ($390.00/mo) + Stripe 'Standard' ($0.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($400.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for Intercom + Stripe

The native connector is the cheapest route here and the only one with 2-way sync. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: Intercom + Stripe: monthly cost for 10 seats by route: Native connector $390.00; Make Core route $400.59; Zapier Professional route $419.99

Monthly cost for 10 seats by route, Intercom + Stripe.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Intercom + Stripe connector | Intercom 'Essential' + Stripe 'Standard' | $390.00 | 2-way |
| Make Core on the cheapest API plans | Intercom 'Essential' + Stripe 'Standard' + Make | $400.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | Intercom 'Essential' + Stripe 'Standard' + Zapier | $419.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Intercom + Stripe integration cost summary: $390 a month for 10 seats, nothing extra to connect; plans needed: Intercom Essential and Stripe Standard](https://stackcostmatrix.com/og/intercom-and-stripe.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Essential' / 'Standard' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Nov 3, 2026; prices: Nov 28, 2026 · Sources linked below.

## ! Plan requirements

Requires Intercom on the 'Essential' plan or higher — Requires Stripe on the 'Standard' plan or higher.

Intercom minimum tier
:   'Essential'

Stripe minimum tier
:   'Standard'

Middleware fee
:   None

No hidden cost: the native connector works on Intercom 'Essential' and Stripe 'Standard', so connecting them adds nothing to what you already pay for the two tools. Stripe has no monthly plan fee; it charges per transaction, so it counts as $0/month here.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Intercom | Stripe |
| --- | --- | --- |
| Connection type | Native   Source: [Intercom docs ↗](https://developers.intercom.com/) · [Stripe docs ↗](https://docs.stripe.com/api) · Verified Nov 3, 2026 | |
| Data sync direction | 2-way | |
| Setup time | Under 1 hour (difficulty 1/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Intercom API docs ↗](https://developers.intercom.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Stripe API docs ↗](https://docs.stripe.com/api) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Essential') Paid workspaces Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 | Yes  ('Standard') Source: [Stripe pricing ↗](https://stripe.com/pricing) · Verified Oct 17, 2026 |
| Webhook support at required tier | Yes  ('Essential') Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 | Yes  ('Standard') Source: [Stripe API docs ↗](https://docs.stripe.com/api) · Verified Oct 17, 2026 |

API and webhook access can change with the plan you are on: see [Intercom API access by plan](https://stackcostmatrix.com/intercom-api-access/) and [Stripe API access by plan](https://stackcostmatrix.com/stripe-api-access/).

[Visit Intercom](https://stackcostmatrix.com/go/intercom)  [Visit Stripe](https://stackcostmatrix.com/go/stripe)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Intercom + Stripe integration: frequently asked questions

### What are the minimum plan tiers required for the Intercom + Stripe integration?

To unlock the native integration, Intercom must be on the 'Essential' plan or higher and Stripe must be on the 'Standard' plan or higher. Those are each tool's cheapest plan with API access (Intercom 'Essential' at $390/mo and Stripe 'Standard' at $0/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Intercom + Stripe stack cost per month for a 10-person team?

At 10 seats with the required tiers (Intercom 'Essential' + Stripe 'Standard'), the stack costs $390.00 per month.

### Is the Intercom + Stripe integration native, and would Make or Zapier be cheaper?

The Intercom + Stripe connection is native — no third-party middleware subscription is required. Make would cost about $400.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the Intercom + Stripe integration?

Customers are matched by email address. Only live-mode Stripe data syncs, not test mode, and extra Stripe accounts sync attributes only, not the inbox app. You need to be a Stripe admin to connect it.

## Integrations related to Intercom + Stripe

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 8 Intercom integrations](https://stackcostmatrix.com/intercom-integrations-cost/) and [all 13 Stripe integrations](https://stackcostmatrix.com/stripe-integrations-cost/).

- [Intercom + HubSpot](https://stackcostmatrix.com/stack/intercom-and-hubspot/): Native, $390.00 a month for 10 seats
- [Intercom + Calendly](https://stackcostmatrix.com/stack/intercom-and-calendly/): Native, $390.00 a month for 10 seats
- [Pipedrive + Intercom](https://stackcostmatrix.com/stack/pipedrive-and-intercom/): Native, $530.00 a month for 10 seats
- [Zendesk + Stripe](https://stackcostmatrix.com/stack/zendesk-and-stripe/): Middleware, $560.59 a month for 10 seats
- [Stripe + Mailchimp](https://stackcostmatrix.com/stack/stripe-and-mailchimp/): Middleware, $15.00 a month for 10 seats
- [Stripe + Slack](https://stackcostmatrix.com/stack/stripe-and-slack/): Native, $0.00 a month for 10 seats

Intercom + Stripe is also covered in the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Nov 3, 2026; prices: Nov 28, 2026

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Intercom official pricing ↗](https://www.intercom.com/pricing)
- [Intercom API / developer docs ↗](https://developers.intercom.com/)
- [Stripe official pricing ↗](https://stripe.com/pricing)
- [Stripe API / developer docs ↗](https://docs.stripe.com/api)
