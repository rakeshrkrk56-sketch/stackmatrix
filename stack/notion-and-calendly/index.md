# Notion + Calendly Integration Cost (2026): True Price, Minimum Plan & Hidden API Fees

> How the Notion + Calendly integration works, how to set it up, and the plans it needs: Notion Plus + Calendly Standard, $250.59/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/notion-and-calendly/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Notion + Calendly 

Notion can embed Calendly booking pages natively, but logging bookings in a Notion database needs Make or Zapier. Requires Notion on the 'Plus' plan and Calendly on the 'Standard' plan. Route it through Make Core ($10.59/mo, or $9/mo billed annually). Both gates are modelled, not verified: Calendly now says webhooks work on Free, while Make still says its module needs a paid plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 21, 2026 · Prices checked · Dec 2, 2026 (Make fee: $9 annual price Oct 17, 2026; $10.59 monthly price from third-party pricing reviews, Nov 3, 2026, as make.com blocks automated checks) · Setup steps: Dec 21, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Notion and Calendly

**Does Notion integrate with Calendly?** Two different things hide under this pair. Booking from Notion is native: Notion's own Calendly connection (Made by Notion) embeds a Calendly booking page in a Notion page. Logging bookings into a Notion database is not native — that needs middleware such as Make, with a Calendly trigger creating a Notion database item, one way per scenario, and that is the route this page models. There is also a newer Calendly MCP connection for Notion AI on Business/Enterprise plans, which lets Notion AI review event types, availability and scheduled events; it is not a database sync.

[Setup guide: Notion: Calendly integration ↗](https://www.notion.com/integrations/calendly)

Diagram of how Notion and Calendly connect. Calendly: Standard plan · $120/mo for 10 seats. Notion: Plus plan · $120/mo for 10 seats. Calendly sends a trigger (meeting booked) to Make Core ($10.59/mo), which performs an action in Notion (log it in a database). Each automation runs one way.

Diagram: how Notion and Calendly connect, through Make Core, shown with the example automation described above. Drawn from the facts on this page.

 

### How do you set up Notion + Calendly?

1. For the native embed, copy a Calendly event booking page link or profile page link, paste it into a Notion page and select Create embed. That is the whole setup.
2. To log bookings in Notion via Make, first create a Notion integration: Settings & Members, then Connections, then Develop or manage integrations, click New Integration, name it and submit, then under Secrets click Show and copy the internal integration token. A workspace owner is required.
3. Share the target database with that integration: open the database, click the ... menu, then Add connections, search for the integration and click Confirm. Without this the database does not appear in Make.
4. In Make, create a scenario and add the Calendly Watch events module, which triggers when an event is created or canceled. For an instant module, click Create a webhook, then Create a connection, click Save, and authenticate to Calendly if prompted.
5. Add a Notion module that creates a database item. Click Create a connection, set Connection type to Notion Internal, paste the token, click Save, then map Calendly event and invitee fields into the database properties.
6. Click Run once to test, then switch the scenario on.

Steps follow [Make's Calendly and Notion documentation's setup guide ↗](https://apps.make.com/calendly), read Dec 21, 2026.

### What syncs between Notion and Calendly, and its limits

The embed syncs nothing — it is a booking window, and bookings still live in Calendly. The Make route syncs only the fields you map, Calendly to Notion, per scenario; cancellations arrive as their own trigger event, so updating or deleting the matching Notion row needs a second scenario or filter you build yourself.

### What it costs to connect Notion and Calendly

This page models Notion Plus at $120/mo and Calendly Standard at $120/mo for 10 seats, plus Make Core at $10.59/mo ($9 billed annually): $250.59/mo in total, a $130.59 incremental cost. Treat both plan lines as modelled, not verified minimums, for the reasons above: if Calendly Free webhooks work in Make and Notion Free connections suffice, the same route could cost little more than the connector fee. The embed-only route needs no connector at all. Model your own team size in the [Notion + Calendly integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=notion&b=calendly&seats=10).

Sources (checked Dec 21, 2026): [Notion: Calendly integration ↗](https://www.notion.com/integrations/calendly) · [Calendly help: Calendly API overview ↗](https://calendly.com/help/calendly-api-overview) · [Make: Calendly app documentation ↗](https://apps.make.com/calendly) · [Notion developers: Internal connections ↗](https://developers.notion.com/guides/connections-and-tokens/internal-connections)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Middleware integration costs $250.59/mo ($3,007.08/yr)** for a 10-seat team —
Notion 'Plus' ($120.00/mo) + Calendly 'Standard' ($120.00/mo)
+ $10.59/mo middleware. No native connector exists for this pair.

 

## Native vs middleware for Notion + Calendly

There's no native Notion + Calendly connector, so a connector such as Make or Zapier is the integration rather than an alternative. Each automation runs one way (a trigger in one tool, an action in the other), and the connector's bill grows with the number of tasks or operations you run.

Chart: Notion + Calendly: monthly cost for 10 seats by route: Make Core (modeled here) $250.59; Zapier Professional instead $269.99

Monthly cost for 10 seats by route, Notion + Calendly.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Make Core (modeled here) | Notion 'Plus' + Calendly 'Standard' | $250.59 | 1-way per automation |
| Zapier Professional instead | Notion 'Plus' + Calendly 'Standard' | $269.99 | 1-way per automation |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Notion + Calendly integration cost summary: $250.59 a month for 10 seats, $130.59 of it is the hidden cost to connect; plans needed: Notion Plus and Calendly Standard](https://stackcostmatrix.com/og/notion-and-calendly.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Plus' / 'Standard' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** No native app — connected via middleware.

Requirements checked: Dec 21, 2026; prices: Dec 2, 2026 (exceptions listed at the top) · Sources linked below.

## ! Hidden Cost Trap

Requires Notion on the 'Plus' plan or higher — Requires Calendly on the 'Standard' plan or higher — Plus $10.59/month middleware on top of both tools.

Notion minimum tier
:   'Plus'

Calendly minimum tier
:   'Standard'

Middleware fee
:   $10.59/mo

The hidden cost here is the connector: there's no native Notion + Calendly app, so you pay for Make Core ($10.59/mo) on top of both tools. On top of that, Calendly needs 'Standard', $120/mo more than 'Free', its cheapest plan with API access.

 [Connect Notion + Calendly via Make.com — the middleware this integration runs on](https://stackcostmatrix.com/go/make) 

Affiliate link — we may earn a commission at no extra cost to you.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Notion | Calendly |
| --- | --- | --- |
| Connection type | Middleware   Source: [Notion docs ↗](https://developers.notion.com/) · [Calendly docs ↗](https://developer.calendly.com/) · Verified Nov 3, 2026 | |
| Data sync direction | 1-way (trigger → action) | |
| Setup time | Under 1 hour (difficulty 1/5) | |
| Native integration supported | No — requires middleware (Zapier / Make) | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Notion API docs ↗](https://developers.notion.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Calendly API docs ↗](https://developer.calendly.com/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Plus') Source: [Notion developers: Webhooks ↗](https://developers.notion.com/reference/webhooks) · Verified Nov 3, 2026 | Yes  ('Standard') Source: [Calendly: API overview ↗](https://calendly.com/help/calendly-api-overview) · Verified Nov 3, 2026 |
| Webhook support at required tier | Yes  ('Plus') Source: [Notion developers: Webhooks ↗](https://developers.notion.com/reference/webhooks) · Verified Nov 3, 2026 | Yes  ('Standard') Source: [Calendly: API overview ↗](https://calendly.com/help/calendly-api-overview) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Notion API access by plan](https://stackcostmatrix.com/notion-api-access/) and [Calendly API access by plan](https://stackcostmatrix.com/calendly-api-access/).

[Visit Notion](https://stackcostmatrix.com/go/notion)  [Visit Calendly](https://stackcostmatrix.com/go/calendly)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Notion + Calendly integration: frequently asked questions

### What are the minimum plan tiers required for the Notion + Calendly integration?

To unlock the integration, Notion must be on the 'Plus' plan or higher and Calendly must be on the 'Standard' plan or higher. Calendly's cheapest plan with API access is 'Free', so 'Standard' is a $120/mo upgrade at 10 seats.

### How much does the Notion + Calendly stack cost per month for a 10-person team?

At 10 seats with the required tiers (Notion 'Plus' + Calendly 'Standard' + $10.59/month middleware), the stack costs $250.59 per month.

### Why does Notion + Calendly need middleware, and what does it cost?

The Notion + Calendly connection runs through middleware: neither vendor offers a native app for this pair, so this page models Make Core at $10.59 per month on top of both tools. Sync is one-way (a trigger in one tool runs an action in the other).

### What are the limitations of the Notion + Calendly integration?

Make bills by operations, so booking volume drives cost past the base plan. The plan gates are unsettled: Calendly's help now says webhooks and the Scheduling API are available on all Calendly plans, including Free, and its November 2026 developer release note announces webhooks on all plans, while Make's Calendly documentation still says the Watch events module requires a paid Calendly subscription — whether Make's module works on Calendly Free today is unverified. Notion Plus as a requirement is likewise unverified: the embed listing names no plan, Make requires only a Notion account with admin permissions, and Notion help says workspace owners on Free and Plus can create connections.

## Integrations related to Notion + Calendly

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 7 Notion integrations](https://stackcostmatrix.com/notion-integrations-cost/) and [all 10 Calendly integrations](https://stackcostmatrix.com/calendly-integrations-cost/).

- [Asana + Notion](https://stackcostmatrix.com/stack/asana-and-notion/): Native, $374.90 a month for 10 seats
- [Slack + Notion](https://stackcostmatrix.com/stack/slack-and-notion/): Native, $120.00 a month for 10 seats
- [ClickUp + Notion](https://stackcostmatrix.com/stack/clickup-and-notion/): Native, $120.00 a month for 10 seats
- [Xero + Calendly](https://stackcostmatrix.com/stack/xero-and-calendly/): Middleware, $176.99 a month for 10 seats
- [Slack + Calendly](https://stackcostmatrix.com/stack/slack-and-calendly/): Native, $0.00 a month for 10 seats
- [Stripe + Calendly](https://stackcostmatrix.com/stack/stripe-and-calendly/): Native, $120.00 a month for 10 seats

Notion + Calendly is also covered in the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 21, 2026; prices: Dec 2, 2026 (exceptions listed at the top)

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Notion official pricing ↗](https://www.notion.so/pricing)
- [Notion API / developer docs ↗](https://developers.notion.com/)
- [Calendly official pricing ↗](https://calendly.com/pricing)
- [Calendly API / developer docs ↗](https://developer.calendly.com/)
