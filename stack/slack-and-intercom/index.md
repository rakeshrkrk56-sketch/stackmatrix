# Slack + Intercom Integration (2026): How It Works, Setup & True Cost

> How the Slack + Intercom integration works, how to set it up, and the plans it needs: Slack Free + Intercom Essential, $290/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/slack-and-intercom/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Slack + Intercom 

Intercom's native Slack integration is on every Intercom plan and works with Slack's free plan, but automatic Slack alerts for new conversations need Intercom Advanced. Requires Slack on the 'Free' plan and Intercom on the 'Essential' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 19, 2026 · Prices checked · Dec 2, 2026 · Setup steps: Dec 19, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Slack and Intercom

**Does Slack integrate with Intercom?** Yes. Intercom's native Slack channel integration turns messages in connected Slack channels, including private Slack Connect channels, into Intercom Inbox conversations, and replies from Fin or teammates post back into the same Slack thread. Slack integration is included on every Intercom plan, including Essential. Each channel is set as conversational or notification-only.

[Setup guide: Intercom: Connect your Slack channel ↗](https://www.intercom.com/help/en/articles/11534476-connect-your-slack-channel)

Diagram of how Slack and Intercom connect. Slack: Free plan · $0/mo for 10 seats. Intercom: Essential plan · $290/mo for 10 seats. Slack to Intercom: conversations and tickets. Intercom to Slack: replies from your team. Native app, 2-way, no connector fee.

Diagram: how Slack and Intercom connect, a native app. Drawn from the facts on this page.

 

### How do you set up Slack + Intercom?

1. Connect and authenticate your Slack workspace in Intercom; afterwards it appears under Settings, then Channels, then Slack, with the channels Fin has been added to. Intercom's help page did not expose the exact connect click-path in the text checked, so this step is written only at the level verified.
2. Add or remove channels from Intercom settings or from Slack; added channels appear in Settings, then Channels, then Slack.
3. In Settings, then Channels, then Slack, configure identity handling: always create a new lead, or match the sender's email to an existing Intercom user, creating a lead if there is no match.
4. Configure conversation triggers. By default every message in a connected channel creates a conversation; this can be narrowed to chosen triggers.
5. Set each channel's purpose, conversational or notification-only, and optionally add excluded senders, up to 100 people and domains per list, so teammates' messages never start conversations.
6. Optionally deploy Fin over Slack via Fin AI Agent, then Deploy, then Chat, or use the Use Fin AI Agent over Slack workflow template if you do not want to install the Messenger.

Steps follow [Intercom's setup guide ↗](https://www.intercom.com/help/en/articles/11534476-connect-your-slack-channel), read Dec 19, 2026.

### What syncs between Slack and Intercom, and its limits

Customer Slack messages create Inbox conversations, and Fin and teammate replies post back to the same thread with name and avatar, with threads mirroring attachments and rich formatting. Teammates can authenticate their own Slack account, which needs the Can manage workspace data permission, to reply as themselves. Bot replies in connected channels do not sync to Intercom by default, although support can enable bot-reply syncing. Slack canvases can sync into Knowledge for Fin and Copilot. By default only one Intercom workspace can be the conversational workspace per Slack team; multi-workspace mode, a self-serve toggle, lets channels be claimed by different Intercom workspaces, claimable only by workspace admins. Broadcasts to Slack channels and ticket creation and management from Slack are also supported.

### What it costs to connect Slack and Intercom

Intercom's plan table confirms Slack integration is included on Essential, now $29/seat/mo on monthly billing ($19/seat/mo on annual billing), so with Slack Free the corrected 10-seat total is $290/mo, with no connector fee. This replaces the earlier $390/mo total, which was based on Intercom's old $39/seat Essential price. Fin per-outcome charges, from $0.99 each, are extra if Fin answers in Slack and are not included in the $290 total. Intercom names no minimum Slack plan in the text checked, so this page models Slack Free. Model your own team size in the [Slack + Intercom integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=slack&b=intercom&seats=10).

Sources (checked Dec 19, 2026): [Intercom: Connect your Slack channel ↗](https://www.intercom.com/help/en/articles/11534476-connect-your-slack-channel) · [Intercom: Fin and Intercom plans explained ↗](https://www.intercom.com/help/en/articles/18348339-fin-and-intercom-plans-explained)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $290.00/mo ($3,480.00/yr)** for a 10-seat team —
Slack 'Free' ($0.00/mo) + Intercom 'Essential' ($290.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($300.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for Slack + Intercom

The native connector is the cheapest route here and the only one with 2-way sync. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: Slack + Intercom: monthly cost for 10 seats by route: Native connector $290.00; Make Core route $300.59; Zapier Professional route $319.99

Monthly cost for 10 seats by route, Slack + Intercom.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Slack + Intercom connector | Slack 'Free' + Intercom 'Essential' | $290.00 | 2-way |
| Make Core on the cheapest API plans | Slack 'Free' + Intercom 'Essential' + Make | $300.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | Slack 'Free' + Intercom 'Essential' + Zapier | $319.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Slack + Intercom integration cost summary: $290 a month for 10 seats, nothing extra to connect; plans needed: Slack Free and Intercom Essential](https://stackcostmatrix.com/og/slack-and-intercom.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Free' / 'Essential' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 · Sources linked below.

## ! Plan requirements

Requires Slack on the 'Free' plan or higher — Requires Intercom on the 'Essential' plan or higher.

Slack minimum tier
:   'Free'

Intercom minimum tier
:   'Essential'

Middleware fee
:   None

No hidden cost: the native connector works on Slack 'Free' and Intercom 'Essential', so connecting them adds nothing to what you already pay for the two tools.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Slack | Intercom |
| --- | --- | --- |
| Connection type | Native   Source: [Slack docs ↗](https://api.slack.com/) · [Intercom docs ↗](https://developers.intercom.com/) · Verified Nov 3, 2026 | |
| Data sync direction | 2-way | |
| Setup time | Under 1 hour (difficulty 1/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Slack API docs ↗](https://api.slack.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Intercom API docs ↗](https://developers.intercom.com/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Free') Source: [Slack developers: Incoming webhooks ↗](https://api.slack.com/messaging/webhooks) · Verified Nov 3, 2026 | Yes  ('Essential') Paid workspaces Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 |
| Webhook support at required tier | Yes  ('Free') Incoming webhooks Source: [Slack developers: Incoming webhooks ↗](https://api.slack.com/messaging/webhooks) · Verified Nov 3, 2026 | Yes  ('Essential') Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Slack API access by plan](https://stackcostmatrix.com/slack-api-access/) and [Intercom API access by plan](https://stackcostmatrix.com/intercom-api-access/).

[Visit Slack](https://stackcostmatrix.com/go/slack)  [Visit Intercom](https://stackcostmatrix.com/go/intercom)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Slack + Intercom integration: frequently asked questions

### What are the minimum plan tiers required for the Slack + Intercom integration?

To unlock the native integration, Slack must be on the 'Free' plan or higher and Intercom must be on the 'Essential' plan or higher. Those are each tool's cheapest plan with API access (Slack 'Free' at $0/mo and Intercom 'Essential' at $290/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Slack + Intercom stack cost per month for a 10-person team?

At 10 seats with the required tiers (Slack 'Free' + Intercom 'Essential'), the stack costs $290.00 per month.

### Is the Slack + Intercom integration native, and would Make or Zapier be cheaper?

The Slack + Intercom connection is native — no third-party middleware subscription is required. Make would cost about $300.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the Slack + Intercom integration?

Conversational channels are genuinely two-way, Slack to Inbox and replies back to the Slack thread, but notification-only channels do not work that way, and bot replies do not sync to Intercom by default. Intercom's help page did not expose a Slack-plan minimum in the text checked, so this page models Slack Free. Fin answering in Slack is charged per outcome on top of the seat price.

## Integrations related to Slack + Intercom

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 17 Slack integrations](https://stackcostmatrix.com/slack-integrations-cost/) and [all 8 Intercom integrations](https://stackcostmatrix.com/intercom-integrations-cost/).

- [Slack + Zendesk](https://stackcostmatrix.com/stack/slack-and-zendesk/): Native, $550.00 a month for 10 seats
- [Freshdesk + Slack](https://stackcostmatrix.com/stack/freshdesk-and-slack/): Native, $230.00 a month for 10 seats
- [Slack + Calendly](https://stackcostmatrix.com/stack/slack-and-calendly/): Native, $0.00 a month for 10 seats
- [Intercom + Calendly](https://stackcostmatrix.com/stack/intercom-and-calendly/): Native, $290.00 a month for 10 seats
- [Intercom + Mailchimp](https://stackcostmatrix.com/stack/intercom-and-mailchimp/): Native, $290.00 a month for 10 seats
- [Intercom + Stripe](https://stackcostmatrix.com/stack/intercom-and-stripe/): Native, $290.00 a month for 10 seats

Slack + Intercom is also covered in the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Slack official pricing ↗](https://slack.com/pricing)
- [Slack API / developer docs ↗](https://api.slack.com/)
- [Intercom official pricing ↗](https://www.intercom.com/pricing)
- [Intercom API / developer docs ↗](https://developers.intercom.com/)
