# Xero + Slack Integration (2026): How It Works, Setup & True Cost

> How the Xero + Slack integration works, how to set it up, and the plans it needs: Xero Early + Slack Free, $37.59/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/xero-and-slack/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Xero + Slack 

There's no native Xero–Slack app: Xero's App Store shows third-party apps for Slack, such as Approveit, and Make Core can post a Slack message when a Xero invoice is created or updated. Requires Xero on the 'Early' plan and Slack on the 'Free' plan. Route it through Make Core ($10.59/mo, or $9/mo billed annually).

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 20, 2026 · Prices checked · Dec 2, 2026 (Make fee: $9 annual price Oct 17, 2026; $10.59 monthly price from third-party pricing reviews, Nov 3, 2026, as make.com blocks automated checks) · Setup steps: Dec 20, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Xero and Slack

**Does Xero integrate with Slack?** There is no native Xero–Slack app from either vendor. Xero's App Store lists third-party Slack apps such as Approveit, which handles approvals from Slack, but the general-purpose route modelled here is middleware: a Make scenario watches Xero — for example, for new or updated invoices — and posts a message to a Slack channel with the contact, amount due, due date and status. Each scenario runs one way, so sending anything back from Slack into Xero needs a second scenario. Slack's Free plan is enough for the modelled route, subject to its app and history limits below.

[Setup guide: Xero App Store: Approveit ↗](https://apps.xero.com/id/collection/purchase-order-management-software/app/approveit)

Diagram of how Xero and Slack connect. Xero: Early plan · $27/mo for 10 seats. Slack: Free plan · $0/mo for 10 seats. Xero sends a trigger (new or updated invoice) to Make Core ($10.59/mo), which performs an action in Slack (post a message). Each automation runs one way.

Diagram: how Xero and Slack connect, through Make Core, shown with the example automation described above. Drawn from the facts on this page.

 

### How do you set up Xero + Slack?

1. In Make, create a scenario and add the Xero Watch Invoices module as the trigger.
2. Connect Xero: click Create a connection, save, and sign in to Xero, choosing the organisation whose invoices you want to watch. If the module is tagged instant, create the webhook first.
3. Add a Slack module that sends a message to a channel. Connect Slack via Create a connection, choosing the Slack (user) or Slack (bot) connection type if asked, then sign in.
4. Write the message template, mapping values from the Xero invoice: contact, amount due, due date and status.
5. Click Run once to test with a real invoice, then switch the scenario ON. Scheduled scenarios check every 15 minutes by default; change the interval on the scenario toolbar if needed.

Steps follow [Make's setup guide ↗](https://apps.make.com/xero), read Dec 20, 2026.

### What syncs between Xero and Slack, and its limits

Only what you build moves: one Xero trigger event, such as an invoice being created or updated, runs one Slack action, typically posting a templated message to a channel you choose. You map the invoice fields into the message yourself, and nothing syncs back into Xero automatically. Make's Slack guide notes, per this site's earlier reading, that Slack Watch modules only work with user connections, and a workspace owner can block apps that are not in the Slack Marketplace — Make is not listed there, so an owner may need to allow the connection first.

### What it costs to connect Xero and Slack

This page models Xero Early at $27/mo plus Slack Free at $0 plus Make Core at $10.59/mo, a total of $37.59/mo, with the $10.59 Make fee as the incremental cost. Xero's pages confirm Early is usually $27/mo in USD, with a promotional price currently shown; the list price is the basis used here. Third-party Xero App Store apps such as Approveit are priced separately and are not in this total. Model your own team size in the [Xero + Slack integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=xero&b=slack&seats=10).

Sources (checked Dec 20, 2026): [Xero App Store: Approveit ↗](https://apps.xero.com/id/collection/purchase-order-management-software/app/approveit) · [Xero: Accounting software features ↗](https://www.xero.com/us/accounting-software/all-features/) · [Slack: Pricing ↗](https://slack.com/intl/en-in/pricing) · [Make: Xero app ↗](https://apps.make.com/xero)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Middleware integration costs $37.59/mo ($451.08/yr)** for a 10-seat team —
Xero 'Early' ($27.00/mo) + Slack 'Free' ($0.00/mo)
+ $10.59/mo middleware. No native connector exists for this pair.

 

## Native vs middleware for Xero + Slack

There's no native Xero + Slack connector, so a connector such as Make or Zapier is the integration rather than an alternative. Each automation runs one way (a trigger in one tool, an action in the other), and the connector's bill grows with the number of tasks or operations you run.

Chart: Xero + Slack: monthly cost for 10 seats by route: Make Core (modeled here) $37.59; Zapier Professional instead $56.99

Monthly cost for 10 seats by route, Xero + Slack.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Make Core (modeled here) | Xero 'Early' + Slack 'Free' | $37.59 | 1-way per automation |
| Zapier Professional instead | Xero 'Early' + Slack 'Free' | $56.99 | 1-way per automation |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Xero + Slack integration cost summary: $37.59 a month for 10 seats, $10.59 of it is the hidden cost to connect; plans needed: Xero Early and Slack Free](https://stackcostmatrix.com/og/xero-and-slack.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Early' / 'Free' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** No native app — connected via middleware.

Requirements checked: Dec 20, 2026; prices: Dec 2, 2026 (exceptions listed at the top) · Sources linked below.

## ! Hidden Cost Trap

Requires Xero on the 'Early' plan or higher — Requires Slack on the 'Free' plan or higher — Plus $10.59/month middleware on top of both tools.

Xero minimum tier
:   'Early'

Slack minimum tier
:   'Free'

Middleware fee
:   $10.59/mo

The hidden cost here is the connector: there's no native Xero + Slack app, so you pay for Make Core ($10.59/mo) on top of both tools.

 [Connect Xero + Slack via Make.com — the middleware this integration runs on](https://stackcostmatrix.com/go/make) 

Affiliate link — we may earn a commission at no extra cost to you.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Xero | Slack |
| --- | --- | --- |
| Connection type | Middleware   Source: [Xero docs ↗](https://developer.xero.com/) · [Slack docs ↗](https://api.slack.com/) · Verified Nov 12, 2026 | |
| Data sync direction | 1-way (trigger → action) | |
| Setup time | Under 1 hour (difficulty 1/5) | |
| Native integration supported | No — requires middleware (Zapier / Make) | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Xero API docs ↗](https://developer.xero.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Slack API docs ↗](https://api.slack.com/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Early') Limits set by the app's developer tier Source: [Xero developers: Pricing and tiers ↗](https://developer.xero.com/pricing) · Verified Nov 3, 2026 | Yes  ('Free') Source: [Slack developers: Incoming webhooks ↗](https://api.slack.com/messaging/webhooks) · Verified Nov 3, 2026 |
| Webhook support at required tier | Yes  ('Early') No plan requirement in Xero's webhook docs Source: [Xero developers: Webhooks ↗](https://developer.xero.com/documentation/guides/webhooks/overview) · Verified Nov 3, 2026 | Yes  ('Free') Incoming webhooks Source: [Slack developers: Incoming webhooks ↗](https://api.slack.com/messaging/webhooks) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Xero API access by plan](https://stackcostmatrix.com/xero-api-access/) and [Slack API access by plan](https://stackcostmatrix.com/slack-api-access/).

[Visit Xero](https://stackcostmatrix.com/go/xero)  [Visit Slack](https://stackcostmatrix.com/go/slack)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Xero + Slack integration: frequently asked questions

### What are the minimum plan tiers required for the Xero + Slack integration?

To unlock the integration, Xero must be on the 'Early' plan or higher and Slack must be on the 'Free' plan or higher. Those are each tool's cheapest plan with API access (Xero 'Early' at $27/mo and Slack 'Free' at $0/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Xero + Slack stack cost per month for a 10-person team?

At 10 seats with the required tiers (Xero 'Early' + Slack 'Free' + $10.59/month middleware), the stack costs $37.59 per month.

### Why does Xero + Slack need middleware, and what does it cost?

The Xero + Slack connection runs through middleware: neither vendor offers a native app for this pair, so this page models Make Core at $10.59 per month on top of both tools. Sync is one-way (a trigger in one tool runs an action in the other).

### What are the limitations of the Xero + Slack integration?

Slack's Free plan allows up to 10 app integrations and 90 days of message history, so older invoice alerts stop being searchable. A scenario checking every 15 minutes makes about 2,880 trigger checks a month, which exceeds Make's free 1,000 credits and is why this page models paid Make Core; whether an instant webhook trigger could fit Make Free is unverified. Make's own app documentation could not be read afresh on Dec 20, 2026, so the module names and click-paths in the setup steps rest on this site's Nov 12, 2026 reading.

## Integrations related to Xero + Slack

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 10 Xero integrations](https://stackcostmatrix.com/xero-integrations-cost/) and [all 17 Slack integrations](https://stackcostmatrix.com/slack-integrations-cost/).

- [Xero + Calendly](https://stackcostmatrix.com/stack/xero-and-calendly/): Middleware, $176.99 a month for 10 seats
- [Xero + Zendesk](https://stackcostmatrix.com/stack/xero-and-zendesk/): Middleware, $587.59 a month for 10 seats
- [Xero + Asana](https://stackcostmatrix.com/stack/xero-and-asana/): Middleware, $172.49 a month for 10 seats
- [QuickBooks Online + Slack](https://stackcostmatrix.com/stack/quickbooks-and-slack/): Middleware, $67.99 a month for 10 seats
- [Stripe + Slack](https://stackcostmatrix.com/stack/stripe-and-slack/): Native, $0.00 a month for 10 seats
- [HubSpot + Slack](https://stackcostmatrix.com/stack/hubspot-and-slack/): Native, $0.00 a month for 10 seats

Xero + Slack is also covered in the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 20, 2026; prices: Dec 2, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Xero official pricing ↗](https://www.xero.com/pricing/)
- [Xero API / developer docs ↗](https://developer.xero.com/)
- [Slack official pricing ↗](https://slack.com/pricing)
- [Slack API / developer docs ↗](https://api.slack.com/)
