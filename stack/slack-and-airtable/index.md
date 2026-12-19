# Slack + Airtable Integration (2026): How It Works, Setup & True Cost

> How the Slack + Airtable integration works, how to set it up, and the plans it needs: Slack Free + Airtable Free, $0/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/slack-and-airtable/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Slack + Airtable 

Airtable's Slack features work on all Airtable plan types, including Free, and on Slack's free plan. Requires Slack on the 'Free' plan and Airtable on the 'Free' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 19, 2026 · Prices checked · Dec 2, 2026 · Setup steps: Dec 19, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Slack and Airtable

**Does Slack integrate with Airtable?** Yes. Airtable's native Slack integration posts updates to a Slack channel whenever changes are made to a base, to specific records, or to specific views. It is one-way, Airtable to Slack, and it sends notifications rather than syncing records. Airtable lists it as available on all plan types, so it works on Airtable Free; on Slack's free version it counts toward the limit of 10 third-party or custom app installations.

[Setup guide: Airtable support: Base activity notifications in Slack ↗](https://support.airtable.com/docs/receiving-base-activity-notifications-in-slack)

Diagram of how Slack and Airtable connect. Airtable: Free plan · $0/mo for 10 seats. Slack: Free plan · $0/mo for 10 seats. Airtable to Slack: base and record changes. Native app, 1-way, no connector fee.

Diagram: how Slack and Airtable connect, a native app. Drawn from the facts on this page.

 

### How do you set up Slack + Airtable?

1. Open the Airtable base you want notifications from. You need base access to configure a rule for that base.
2. Click the drop-down arrow next to the base name, then the ellipsis (…) icon.
3. Select Slack notifications. (Alternatively, go to Airtable's Slack notifications page directly and click Add a Slack notification rule.)
4. Choose which base to receive updates from and what Slack channel to post them to.
5. If an authorization window appears, click Allow and authenticate with your Slack account.
6. Send a test message from the rule, or make a change in the base and watch the channel for the update.
7. Repeat to create more rules — you can create as many as you need, so different bases can notify different channels.

Steps follow [Airtable's setup guide ↗](https://support.airtable.com/docs/receiving-base-activity-notifications-in-slack), read Dec 19, 2026.

### What syncs between Slack and Airtable, and its limits

Only notifications flow, from Airtable into the chosen Slack channel; nothing is written back into Airtable through this integration, and Airtable states it uses a single Slack API scope, incoming-webhook, to post to the channel. Two trigger limits matter: a record entering a view for a non-user-initiated reason (for example a time-based filter) does not trigger a view notification, which affects automated time-based reminders; and for view-based rules, only changes to visible fields trigger notifications — changes to hidden fields do not. Your organisation's admins can block the integration in Airtable's admin panel, in which case an internal IT/admin team has to adjust the setting. Only the person who set up a rule can see, adjust or turn it off; if that user is removed from the base, the configuration becomes inaccessible from their account, and if they are re-added they may receive notifications that were not sent while they were away.

### What it costs to connect Slack and Airtable

This is one of the genuinely free pairings: the native connector works on Slack Free and Airtable Free, so the 10-seat total is $0/mo and connecting them adds nothing to what you already pay — provided the Airtable app fits within Slack Free's 10-app limit. Model your own team size in the [Slack + Airtable integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=slack&b=airtable&seats=10).

Sources (checked Dec 19, 2026): [Airtable support: Base activity notifications in Slack ↗](https://support.airtable.com/docs/receiving-base-activity-notifications-in-slack) · [https://slack.com/help/articles/27204752526611-Feature-limitations-on-the-free-version-of-Slack ↗](https://slack.com/help/articles/27204752526611-Feature-limitations-on-the-free-version-of-Slack)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $0.00/mo ($0.00/yr)** for a 10-seat team —
Slack 'Free' ($0.00/mo) + Airtable 'Free' ($0.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($10.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for Slack + Airtable

The native connector is the cheapest route here. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: Slack + Airtable: monthly cost for 10 seats by route: Native connector $0.00; Make Core route $10.59; Zapier Professional route $29.99

Monthly cost for 10 seats by route, Slack + Airtable.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Slack + Airtable connector | Slack 'Free' + Airtable 'Free' | $0.00 | 1-way (Airtable → Slack) |
| Make Core on the cheapest API plans | Slack 'Free' + Airtable 'Free' + Make | $10.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | Slack 'Free' + Airtable 'Free' + Zapier | $29.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Slack + Airtable integration cost summary: $0 a month for 10 seats, nothing extra to connect; plans needed: Slack Free and Airtable Free](https://stackcostmatrix.com/og/slack-and-airtable.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Free' / 'Free' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 · Sources linked below.

## ! Plan requirements

Requires Slack on the 'Free' plan or higher — Requires Airtable on the 'Free' plan or higher.

Slack minimum tier
:   'Free'

Airtable minimum tier
:   'Free'

Middleware fee
:   None

No hidden cost: the native connector works on Slack 'Free' and Airtable 'Free', so connecting them adds nothing to what you already pay for the two tools.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Slack | Airtable |
| --- | --- | --- |
| Connection type | Native   Source: [Slack docs ↗](https://api.slack.com/) · [Airtable docs ↗](https://airtable.com/developers/web/api/introduction) · Verified Nov 3, 2026 | |
| Data sync direction | 1-way (Airtable → Slack) | |
| Setup time | Under 1 hour (difficulty 1/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Slack API docs ↗](https://api.slack.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Airtable API docs ↗](https://airtable.com/developers/web/api/introduction) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Free') Source: [Slack developers: Incoming webhooks ↗](https://api.slack.com/messaging/webhooks) · Verified Nov 3, 2026 | Yes  ('Free') 1,000 API calls a month Source: [Airtable: Managing API call limits ↗](https://support.airtable.com/articles/7735693959-managing-api-call-limits-in-airtable) · Verified Nov 3, 2026 |
| Webhook support at required tier | Yes  ('Free') Incoming webhooks Source: [Slack developers: Incoming webhooks ↗](https://api.slack.com/messaging/webhooks) · Verified Nov 3, 2026 | Yes  ('Free') Source: [Airtable: Create a webhook ↗](https://airtable.com/developers/web/api/create-a-webhook) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Slack API access by plan](https://stackcostmatrix.com/slack-api-access/) and [Airtable API access by plan](https://stackcostmatrix.com/airtable-api-access/).

[Visit Slack](https://stackcostmatrix.com/go/slack)  [Visit Airtable](https://stackcostmatrix.com/go/airtable)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Slack + Airtable integration: frequently asked questions

### What are the minimum plan tiers required for the Slack + Airtable integration?

To unlock the native integration, Slack must be on the 'Free' plan or higher and Airtable must be on the 'Free' plan or higher. Those are each tool's cheapest plan with API access (Slack 'Free' at $0/mo and Airtable 'Free' at $0/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Slack + Airtable stack cost per month for a 10-person team?

At 10 seats with the required tiers (Slack 'Free' + Airtable 'Free'), the stack costs $0.00 per month.

### Is the Slack + Airtable integration native, and would Make or Zapier be cheaper?

The Slack + Airtable connection is native — no third-party middleware subscription is required. Make would cost about $10.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the Slack + Airtable integration?

It's one-way (Airtable → Slack) and only posts notifications. Your organization's admins can block the integration, and only the person who set up a rule can turn it off.

## Integrations related to Slack + Airtable

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 17 Slack integrations](https://stackcostmatrix.com/slack-integrations-cost/) and [all 8 Airtable integrations](https://stackcostmatrix.com/airtable-integrations-cost/).

- [Slack + Notion](https://stackcostmatrix.com/stack/slack-and-notion/): Native, $120.00 a month for 10 seats
- [Monday.com + Slack](https://stackcostmatrix.com/stack/monday-and-slack/): Native, $140.00 a month for 10 seats
- [QuickBooks Online + Slack](https://stackcostmatrix.com/stack/quickbooks-and-slack/): Middleware, $67.99 a month for 10 seats
- [Airtable + QuickBooks Online](https://stackcostmatrix.com/stack/airtable-and-quickbooks/): Middleware, $288.59 a month for 10 seats
- [Zendesk + Airtable](https://stackcostmatrix.com/stack/zendesk-and-airtable/): Native, $1,090.00 a month for 10 seats
- [Xero + Airtable](https://stackcostmatrix.com/stack/xero-and-airtable/): Middleware, $37.59 a month for 10 seats

Slack + Airtable is also covered in the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Slack official pricing ↗](https://slack.com/pricing)
- [Slack API / developer docs ↗](https://api.slack.com/)
- [Airtable official pricing ↗](https://www.airtable.com/pricing)
- [Airtable API / developer docs ↗](https://airtable.com/developers/web/api/introduction)
