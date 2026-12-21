# Intercom + Stripe Integration (2026): How It Works, Setup & True Cost

> How the Intercom + Stripe integration works, how to set it up, and the plans it needs: Intercom Essential + Stripe Standard, $290/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/intercom-and-stripe/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Intercom + Stripe 

Intercom's Stripe app shows billing data in the inbox and imports Stripe attributes onto Intercom users; agents can create or look up Stripe customers from Intercom, but it is not a full two-way sync. Requires Intercom on the 'Essential' plan and Stripe on the 'Standard' plan. Intercom's pages disagree on whether $29 a seat is annual or monthly billing, and its App Store labels Stripe a paid app.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 21, 2026 · Prices checked · Dec 2, 2026 · Setup steps: Dec 21, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Intercom and Stripe

**Does Intercom integrate with Stripe?** Yes — Intercom's own Stripe app puts billing data inside the inbox: agents see a customer's Stripe details, active subscriptions and three most recent payments next to the conversation, and Stripe attributes such as subscription plan, account balance and delinquency are imported onto Intercom users as custom data for segmentation. Fin AI Agent can also access that Stripe data. It is mostly a Stripe-to-Intercom flow with a few write-backs — you can create or look up Stripe customers from Intercom — rather than a full two-way sync of both systems.

[Setup guide: Intercom help: Stripe app ↗](https://www.intercom.com/help/en/articles/1829591-stripe-app)

Diagram of how Intercom and Stripe connect. Intercom: Essential plan · $290/mo for 10 seats. Stripe: Standard plan · $0/mo for 10 seats. Stripe to Intercom: customer, subscription and payment data. Intercom to Stripe: create or look up customers from the inbox. Native app, 1-way, no connector fee.

Diagram: how Intercom and Stripe connect, a native app. Drawn from the facts on this page.

 

### How do you set up Intercom + Stripe?

1. Go to the Intercom App Store, select the Stripe app and click Install now, then follow the instructions provided.
2. Connect your Stripe account when prompted.
3. In the inbox, select Edit apps from the inbox sidebar and click the pin icon next to the Stripe app so agents see billing details during conversations.
4. Decide how Intercom users get created from Stripe customers: by default both an email address and a metadata user ID are required; enabling 'Allow user creation with email only' relaxes that, and you can name the metadata field that supplies the user ID.
5. Test in a conversation: confirm the customer's details, subscriptions and recent payments appear, and use Create new customer or Lookup in Stripe for anyone missing.

Steps follow [Intercom help's setup guide ↗](https://www.intercom.com/help/en/articles/1829591-stripe-app), read Dec 21, 2026.

### What syncs between Intercom and Stripe, and its limits

Stripe customer data is imported into Intercom and kept in sync as it changes; Stripe's marketplace listing says key details like subscription status, card expiry, delinquency and balance are stored as custom attributes, with invoice and subscription events syncing instantly. The inbox view shows the three most recent payments, not full payment history.

### What it costs to connect Intercom and Stripe

This page models Intercom Essential at $290/mo for 10 seats plus Stripe Standard at $0: $290/mo in total, $0 incremental, with no connector fee modelled. Treat that as modelled, not settled: Intercom's own pages disagree on whether $29 a seat is the annual or monthly Essential price — its pricing FAQs give $39 a seat billed monthly, which would make the total $390/mo — and the 'Paid app' label above is unresolved. Fin outcomes at $0.99 each and Stripe transaction fees sit outside this total either way. Model your own team size in the [Intercom + Stripe integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=intercom&b=stripe&seats=10).

Sources (checked Dec 21, 2026): [Intercom help: Stripe app ↗](https://www.intercom.com/help/en/articles/1829591-stripe-app) · [Stripe Marketplace: Intercom ↗](https://marketplace.stripe.com/apps/intercom)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $290.00/mo ($3,480.00/yr)** for a 10-seat team —
Intercom 'Essential' ($290.00/mo) + Stripe 'Standard' ($0.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($300.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for Intercom + Stripe

The native connector is the cheapest route here. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: Intercom + Stripe: monthly cost for 10 seats by route: Native connector $290.00; Make Core route $300.59; Zapier Professional route $319.99

Monthly cost for 10 seats by route, Intercom + Stripe.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Intercom + Stripe connector | Intercom 'Essential' + Stripe 'Standard' | $290.00 | 1-way (Stripe → Intercom) + create/lookup from inbox |
| Make Core on the cheapest API plans | Intercom 'Essential' + Stripe 'Standard' + Make | $300.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | Intercom 'Essential' + Stripe 'Standard' + Zapier | $319.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Intercom + Stripe integration cost summary: $290 a month for 10 seats, nothing extra to connect; plans needed: Intercom Essential and Stripe Standard](https://stackcostmatrix.com/og/intercom-and-stripe.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Essential' / 'Standard' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 21, 2026; prices: Dec 2, 2026 · Sources linked below.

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
| Data sync direction | 1-way (Stripe → Intercom) + create/lookup from inbox | |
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

To unlock the native integration, Intercom must be on the 'Essential' plan or higher and Stripe must be on the 'Standard' plan or higher. Those are each tool's cheapest plan with API access (Intercom 'Essential' at $290/mo and Stripe 'Standard' at $0/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Intercom + Stripe stack cost per month for a 10-person team?

At 10 seats with the required tiers (Intercom 'Essential' + Stripe 'Standard'), the stack costs $290.00 per month.

### Is the Intercom + Stripe integration native, and would Make or Zapier be cheaper?

The Intercom + Stripe connection is native — no third-party middleware subscription is required. Make would cost about $300.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the Intercom + Stripe integration?

User creation is the sharp edge: by default an Intercom user is created only when both an email address and a user ID (from a Stripe customer metadata field) are available, so Stripe customers lacking that metadata will not become Intercom users automatically unless you enable 'Allow user creation with email only'. Intercom's App Store labels Stripe a 'Paid app' with no price shown, so whether there is an app fee, or the label only means a paid Intercom plan is required, is unverified. Live-mode-only data, multi-account behaviour and the exact attribute list were also not re-verified in this pass.

## Integrations related to Intercom + Stripe

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 8 Intercom integrations](https://stackcostmatrix.com/intercom-integrations-cost/) and [all 13 Stripe integrations](https://stackcostmatrix.com/stripe-integrations-cost/).

- [Intercom + HubSpot](https://stackcostmatrix.com/stack/intercom-and-hubspot/): Native, $290.00 a month for 10 seats
- [Intercom + Calendly](https://stackcostmatrix.com/stack/intercom-and-calendly/): Native, $290.00 a month for 10 seats
- [Pipedrive + Intercom](https://stackcostmatrix.com/stack/pipedrive-and-intercom/): Native, $430.00 a month for 10 seats
- [Zendesk + Stripe](https://stackcostmatrix.com/stack/zendesk-and-stripe/): Middleware, $560.59 a month for 10 seats
- [Stripe + Mailchimp](https://stackcostmatrix.com/stack/stripe-and-mailchimp/): Middleware, $15.00 a month for 10 seats
- [Stripe + Slack](https://stackcostmatrix.com/stack/stripe-and-slack/): Native, $0.00 a month for 10 seats

Intercom + Stripe is also covered in the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 21, 2026; prices: Dec 2, 2026

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Intercom official pricing ↗](https://www.intercom.com/pricing)
- [Intercom API / developer docs ↗](https://developers.intercom.com/)
- [Stripe official pricing ↗](https://stripe.com/pricing)
- [Stripe API / developer docs ↗](https://docs.stripe.com/api)
