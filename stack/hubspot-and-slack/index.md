# HubSpot + Slack Integration (2026): How It Works, Setup & True Cost

> How the HubSpot + Slack integration works, how to set it up, and the plans it needs: HubSpot Free + Slack Free, $0/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/hubspot-and-slack/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / HubSpot + Slack 

Notifications and record actions work on HubSpot's free CRM and Slack's free plan; custom Slack messages from workflows need a HubSpot Professional subscription (from $50 per seat a month). Requires HubSpot on the 'Free' plan and Slack on the 'Free' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 19, 2026 · Prices checked · Dec 2, 2026 · Setup steps: Dec 19, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect HubSpot and Slack

**Does HubSpot integrate with Slack?** Yes. The HubSpot app for Slack, built by HubSpot, sends HubSpot notifications into Slack and lets your team work with HubSpot records without leaving Slack — for example turning a Slack message into a HubSpot task, ticket or note, and using slash commands to search and share records. You must be an administrator of the Slack workspace to install it, and only one Slack workspace can be connected to HubSpot through this integration.

[Setup guide: HubSpot: Connect HubSpot and Slack ↗](https://knowledge.hubspot.com/integrations/how-do-i-use-the-slack-integration)

Diagram of how HubSpot and Slack connect. HubSpot: Free plan · $0/mo for 10 seats. Slack: Free plan · $0/mo for 10 seats. HubSpot to Slack: notifications. Slack to HubSpot: messages become tasks, tickets, notes. Native app, 2-way, no connector fee.

Diagram: how HubSpot and Slack connect, a native app. Drawn from the facts on this page.

 

### How do you set up HubSpot + Slack?

1. Make sure you are an administrator for the Slack workspace you want to install the integration for; if not, ask your Slack administrator for access.
2. In HubSpot, click the Marketplace icon in the top navigation bar, then select HubSpot Marketplace.
3. Search for and select Slack.
4. Click Install. You are redirected to Slack in a new browser tab.
5. Review the requested permissions, then click Allow. You are redirected back to HubSpot, and Slack emails you confirmation that the HubSpot app is installed.
6. If your HubSpot email differs from your Slack email, map them when prompted: enter your Slack email address, click Verify in Slack, then click Verify in the message the HubSpot app sends you in Slack (confirm within 24 hours).
7. To check or change the mapping later, go to Settings > Integrations > Connected Apps > Slack > Settings tab > User mappings.

Steps follow [HubSpot's setup guide ↗](https://knowledge.hubspot.com/integrations/how-do-i-use-the-slack-integration), read Dec 19, 2026.

### What syncs between HubSpot and Slack, and its limits

This is a two-way working integration rather than a record sync: HubSpot notifications (such as reminders, mentions, form submissions and live chat) arrive in Slack, while Slack messages can become HubSpot tasks, tickets or notes and records can be viewed, created and updated from Slack. HubSpot requests access to public and private channel content to support live chat with website visitors, Slack member information to associate Slack actions with the correct HubSpot user, and uses reactions for live-chat message status. Only one Slack workspace connects per HubSpot account, although Slack Connect channels can be used in the integration. Notifications go to the Slack account your HubSpot user is mapped to, so unmapped or mismatched emails mean missed notifications. On Slack Free, the app counts toward the limit of 10 third-party or custom app installations, and free workspaces keep only 90 days of searchable message and file history. Turning on Slack's Approved Apps setting prevents non-administrators from removing the HubSpot app and disconnecting the integration unexpectedly.

### What it costs to connect HubSpot and Slack

This connection runs on HubSpot Free plus Slack Free, $0/mo for 10 seats, and nothing in the vendor docs checked contradicts a free-tier setup. The practical ceiling is Slack Free's 10-app limit rather than a paywall on the connector itself. Model your own team size in the [HubSpot + Slack integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=hubspot&b=slack&seats=10).

Sources (checked Dec 19, 2026): [HubSpot: Connect HubSpot and Slack ↗](https://knowledge.hubspot.com/integrations/how-do-i-use-the-slack-integration) · [Slack: Free plan limits ↗](https://slack.com/help/articles/27204752526611-Feature-limitations-on-the-free-version-of-Slack)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $0.00/mo ($0.00/yr)** for a 10-seat team —
HubSpot 'Free' ($0.00/mo) + Slack 'Free' ($0.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($10.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for HubSpot + Slack

The native connector is the cheapest route here and the only one with 2-way sync. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: HubSpot + Slack: monthly cost for 10 seats by route: Native connector $0.00; Make Core route $10.59; Zapier Professional route $29.99

Monthly cost for 10 seats by route, HubSpot + Slack.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native HubSpot + Slack connector | HubSpot 'Free' + Slack 'Free' | $0.00 | 2-way |
| Make Core on the cheapest API plans | HubSpot 'Free' + Slack 'Free' + Make | $10.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | HubSpot 'Free' + Slack 'Free' + Zapier | $29.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [HubSpot + Slack integration cost summary: $0 a month for 10 seats, nothing extra to connect; plans needed: HubSpot Free and Slack Free](https://stackcostmatrix.com/og/hubspot-and-slack.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Free' / 'Free' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026 · Sources linked below.

## ! Plan requirements

Requires HubSpot on the 'Free' plan or higher — Requires Slack on the 'Free' plan or higher.

HubSpot minimum tier
:   'Free'

Slack minimum tier
:   'Free'

Middleware fee
:   None

No hidden cost: the native connector works on HubSpot 'Free' and Slack 'Free', so connecting them adds nothing to what you already pay for the two tools.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | HubSpot | Slack |
| --- | --- | --- |
| Connection type | Native   Source: [HubSpot docs ↗](https://developers.hubspot.com/docs/api/overview) · [Slack docs ↗](https://api.slack.com/) · Verified Nov 3, 2026 | |
| Data sync direction | 2-way | |
| Setup time | Under 1 hour (difficulty 1/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [HubSpot API docs ↗](https://developers.hubspot.com/docs/api/overview) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Slack API docs ↗](https://api.slack.com/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Free') 100 req/10 s · 250,000/day (private apps) Source: [HubSpot developers: Usage guidelines ↗](https://developers.hubspot.com/docs/developer-tooling/platform/usage-guidelines) · Verified Nov 3, 2026 | Yes  ('Free') Source: [Slack developers: Incoming webhooks ↗](https://api.slack.com/messaging/webhooks) · Verified Nov 3, 2026 |
| Webhook support at required tier | No  ('Free') Workflow webhooks need Data Hub Professional Source: [HubSpot KB: Webhooks in workflows ↗](https://knowledge.hubspot.com/workflows/how-do-i-use-webhooks-with-hubspot-workflows) · Verified Nov 3, 2026 | Yes  ('Free') Incoming webhooks Source: [Slack developers: Incoming webhooks ↗](https://api.slack.com/messaging/webhooks) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [HubSpot API access by plan](https://stackcostmatrix.com/hubspot-api-access/) and [Slack API access by plan](https://stackcostmatrix.com/slack-api-access/).

[Visit HubSpot](https://stackcostmatrix.com/go/hubspot)  [Visit Slack](https://stackcostmatrix.com/go/slack)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## HubSpot + Slack integration: frequently asked questions

### What are the minimum plan tiers required for the HubSpot + Slack integration?

To unlock the native integration, HubSpot must be on the 'Free' plan or higher and Slack must be on the 'Free' plan or higher. Those are each tool's cheapest plan with API access (HubSpot 'Free' at $0/mo and Slack 'Free' at $0/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the HubSpot + Slack stack cost per month for a 10-person team?

At 10 seats with the required tiers (HubSpot 'Free' + Slack 'Free'), the stack costs $0.00 per month.

### Is the HubSpot + Slack integration native, and would Make or Zapier be cheaper?

The HubSpot + Slack connection is native — no third-party middleware subscription is required. Make would cost about $10.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the HubSpot + Slack integration?

One Slack workspace can connect per HubSpot account, private channels need the app added to each one, and custom Slack messages sent from HubSpot workflows need a Professional or Enterprise subscription because workflows do. Slack's free plan allows up to 10 app installations.

## Integrations related to HubSpot + Slack

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 16 HubSpot integrations](https://stackcostmatrix.com/hubspot-integrations-cost/) and [all 17 Slack integrations](https://stackcostmatrix.com/slack-integrations-cost/).

- [HubSpot + Calendly](https://stackcostmatrix.com/stack/hubspot-and-calendly/): Native, $120.00 a month for 10 seats
- [HubSpot + Zendesk](https://stackcostmatrix.com/stack/hubspot-and-zendesk/): Native, $550.00 a month for 10 seats
- [HubSpot + Asana](https://stackcostmatrix.com/stack/hubspot-and-asana/): Native, $634.90 a month for 10 seats
- [Pipedrive + Slack](https://stackcostmatrix.com/stack/pipedrive-and-slack/): Native, $390.00 a month for 10 seats
- [Salesforce Sales Cloud + Slack](https://stackcostmatrix.com/stack/salesforce-and-slack/): Native, $2,037.50 a month for 10 seats
- [Stripe + Slack](https://stackcostmatrix.com/stack/stripe-and-slack/): Native, $0.00 a month for 10 seats

HubSpot + Slack is also covered in the [CRM integration hidden-costs guide](https://stackcostmatrix.com/crm-integration-pricing-guide/), the guide to [which HubSpot integrations need Professional](https://stackcostmatrix.com/hubspot-professional-integrations/) and the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 19, 2026; prices: Dec 2, 2026

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [HubSpot official pricing ↗](https://www.hubspot.com/pricing)
- [HubSpot API / developer docs ↗](https://developers.hubspot.com/docs/api/overview)
- [Slack official pricing ↗](https://slack.com/pricing)
- [Slack API / developer docs ↗](https://api.slack.com/)
