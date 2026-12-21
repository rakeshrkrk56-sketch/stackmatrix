# Intercom + Mailchimp Integration (2026): How It Works, Setup & True Cost

> How the Intercom + Mailchimp integration works, how to set it up, and the plans it needs: Intercom Essential + Mailchimp Free, $290/mo for 10 seats.

Source page: https://stackcostmatrix.com/stack/intercom-and-mailchimp/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

[Home](https://stackcostmatrix.com/) / Intercom + Mailchimp 

Two Intercom-built apps: Mailchimp Subscribe captures Messenger and chat sign-ups into a Mailchimp list (Intercom to Mailchimp), and Mailchimp Sync matches unsubscribes in both directions for people in both tools; there is no ongoing attribute sync. Whether Mailchimp Free permits the list webhook Sync needs is unverified, so the Free minimum is kept and disclosed rather than repriced. Requires Intercom on the 'Essential' plan and Mailchimp on the 'Free' plan.

Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor), founder of StackCostMatrix | Integration requirements checked against official vendor docs · Dec 20, 2026 · Prices checked · Dec 2, 2026 · Setup steps: Dec 20, 2026 | [Spot an outdated price? Report a correction →](mailto:admin@stackcostmatrix.com?subject=Price%20Correction)

## How to connect Intercom and Mailchimp

**Does Intercom integrate with Mailchimp?** Yes, but it is two separate Intercom-built apps doing two different jobs, not one sync. Mailchimp Subscribe captures new subscribers from the Messenger home or inside a conversation into a chosen Mailchimp list and shows existing subscribers' status in the inbox. Mailchimp Sync keeps unsubscribe status matched in both tools through a Mailchimp webhook. Install one or both depending on the job you need done; neither app continuously syncs Intercom user attributes into Mailchimp, so do not expect profile fields, tags or engagement data to stay matched between the two tools after sign-up.

[Setup guide: Intercom help: Mailchimp Subscribe app ↗](https://www.intercom.com/help/en/articles/1829462-mailchimp-subscribe-app-capture-new-subscribers)

Diagram of how Intercom and Mailchimp connect. Intercom: Essential plan · $290/mo for 10 seats. Mailchimp: Free plan · $0/mo for 10 seats. Intercom to Mailchimp: new subscribers from the Messenger. Both ways: unsubscribes (Mailchimp Sync). Native app, 2-way unsubscribes only; sign-ups 1-way, no connector fee.

Diagram: how Intercom and Mailchimp connect, a native app. Drawn from the facts on this page.

 

### How do you set up Intercom + Mailchimp?

1. For Subscribe: in Intercom's App Store (or Messenger settings, then Customize Home with apps), search Mailchimp Subscribe, select it, and click Install now.
2. Click Connect, log in to Mailchimp if prompted, and Allow access.
3. Select the Mailchimp list to sync, then write the card title, description, confirmation message and optional reward. A list with required merge fields must have those fields made optional first.
4. Save and set it live so the card appears on the Messenger home; to send it inside chats, pin it via Inbox, then Edit apps.
5. For Sync: install Mailchimp Sync, click Sync your subscribers, and choose the list.
6. Follow the link to that list's webhook settings in Mailchimp, click Create new webhook, paste the Callback URL from Intercom's setup screen, save, and return to Intercom.

Steps follow [Intercom help's setup guide ↗](https://www.intercom.com/help/en/articles/1829462-mailchimp-subscribe-app-capture-new-subscribers), read Dec 20, 2026.

### What syncs between Intercom and Mailchimp, and its limits

Subscribe sends new email sign-ups into the chosen Mailchimp list, shows subscription status in the inbox (the app-store listing adds rating, open and click rates, sign-up and opt-in dates and tags, though field-level detail in the help article is partly unverified), and lets agents unsubscribe people from the inbox. Sync matches unsubscribes in both directions, but only for people who exist in both tools — it creates no Mailchimp record for someone not already there. A third app, Mailchimp Import, does one-off contact imports into Intercom and is not modelled here.

### What it costs to connect Intercom and Mailchimp

This page models Intercom Essential ($290 for 10 seats) plus Mailchimp Free ($0): $290/mo, incremental $0, no connector fee. Two disclosures: Dec 2026 readings conflict on whether Intercom's $29/seat is the monthly or annual-billing list price, so $290 is a modelled total rather than a confirmed month-to-month price; and Mailchimp Free is contact-capped and unverified for the Sync webhook, so real lists — and possibly Sync itself — will pay Mailchimp separately. The Free requirement is kept until that is verified. Model your own team size in the [Intercom + Mailchimp integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/?a=intercom&b=mailchimp&seats=10).

Sources (checked Dec 20, 2026): [Intercom help: Mailchimp Subscribe app ↗](https://www.intercom.com/help/en/articles/1829462-mailchimp-subscribe-app-capture-new-subscribers) · [Intercom help: Sync unsubscribed users with the Mailchimp app ↗](https://www.intercom.com/help/en/articles/255-sync-unsubscribed-users-with-the-mailchimp-app) · [Mailchimp pricing ↗](https://mailchimp.com/pricing/)

*Interactive cost calculator: open the web page to change team size, billing and add-ons.*

## Default 10-seat TCO summary

**Native integration costs $290.00/mo ($3,480.00/yr)** for a 10-seat team —
Intercom 'Essential' ($290.00/mo) + Mailchimp 'Free' ($0.00/mo),
no middleware required.
Middleware via Make/Zapier would add ~$10.59/mo on top of the cheapest API-capable tiers ($300.59/mo all-in) — the native path is cheaper.

 

## Native vs middleware for Intercom + Mailchimp

The native connector is the cheapest route here. Make or Zapier only makes sense if you already run other automations through it, or need a step the native app doesn't offer.

Chart: Intercom + Mailchimp: monthly cost for 10 seats by route: Native connector $290.00; Make Core route $300.59; Zapier Professional route $319.99

Monthly cost for 10 seats by route, Intercom + Mailchimp.

 

Integration routes compared for a 10-seat team

| Route | Plans | 10 seats / month | Sync |
| --- | --- | --- | --- |
| Native Intercom + Mailchimp connector | Intercom 'Essential' + Mailchimp 'Free' | $290.00 | 2-way unsubscribes only; sign-ups 1-way (Intercom → Mailchimp) |
| Make Core on the cheapest API plans | Intercom 'Essential' + Mailchimp 'Free' + Make | $300.59 | 1-way per scenario |
| Zapier Professional on the cheapest API plans | Intercom 'Essential' + Mailchimp 'Free' + Zapier | $319.99 | 1-way per Zap |

Connector prices are monthly-billing list prices: Zapier Professional $29.99 (zapier.com/pricing) and Make Core $10.59 (from third-party pricing reviews, because make.com blocks automated checks). Both bill by usage, so high volumes cost more.

Image: [Intercom + Mailchimp integration cost summary: $290 a month for 10 seats, nothing extra to connect; plans needed: Intercom Essential and Mailchimp Free](https://stackcostmatrix.com/og/intercom-and-mailchimp.jpg)

## ✓ Verified Vendor Facts

- **Plan prices:** from each vendor's pricing page; any exception is flagged next to the date at the top.
- **Required tiers:** 'Essential' / 'Free' — the minimum plans this integration needs.
- **API & webhook gates:** audited in official developer docs (see spec matrix).
- **Native app availability:** Native app available in vendor marketplace.

Requirements checked: Dec 20, 2026; prices: Dec 2, 2026 · Sources linked below.

## ! Plan requirements

Requires Intercom on the 'Essential' plan or higher — Requires Mailchimp on the 'Free' plan or higher.

Intercom minimum tier
:   'Essential'

Mailchimp minimum tier
:   'Free'

Middleware fee
:   None

No hidden cost: the native connector works on Intercom 'Essential' and Mailchimp 'Free', so connecting them adds nothing to what you already pay for the two tools.

## Side-by-side spec matrix

Side-by-side spec matrix

| Spec | Intercom | Mailchimp |
| --- | --- | --- |
| Connection type | Native   Source: [Intercom docs ↗](https://developers.intercom.com/) · [Mailchimp docs ↗](https://mailchimp.com/developer/) · Verified Nov 12, 2026 | |
| Data sync direction | 2-way unsubscribes only; sign-ups 1-way (Intercom → Mailchimp) | |
| Setup time | Under 1 hour (difficulty 1/5) | |
| Native integration supported | Yes — official native app/connector | |
| API available (distinct from native app) | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Intercom API docs ↗](https://developers.intercom.com/) · Verified Oct 17, 2026 | Yes  — API ≠ native UI; API enables custom/middleware builds Source: [Mailchimp API docs ↗](https://mailchimp.com/developer/) · Verified Oct 17, 2026 |
| API access at required tier | Yes  ('Essential') Paid workspaces Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 | Yes  ('Free') No plan requirement in Mailchimp's API key article Source: [Mailchimp: About API keys ↗](https://mailchimp.com/help/about-api-keys/) · Verified Nov 3, 2026 |
| Webhook support at required tier | Yes  ('Essential') Source: [Intercom developers: Webhooks ↗](https://developers.intercom.com/docs/webhooks) · Verified Nov 3, 2026 | No  ('Free') Webhook automation step needs Standard Source: [Mailchimp: About webhooks ↗](https://mailchimp.com/help/about-webhooks/) · Verified Nov 3, 2026 |

API and webhook access can change with the plan you are on: see [Intercom API access by plan](https://stackcostmatrix.com/intercom-api-access/) and [Mailchimp API access by plan](https://stackcostmatrix.com/mailchimp-api-access/).

[Visit Intercom](https://stackcostmatrix.com/go/intercom)  [Visit Mailchimp](https://stackcostmatrix.com/go/mailchimp)

Some outbound links may earn us a referral commission at no extra cost to you. [Read our affiliate disclosure](https://stackcostmatrix.com/about/).

## Intercom + Mailchimp integration: frequently asked questions

### What are the minimum plan tiers required for the Intercom + Mailchimp integration?

To unlock the native integration, Intercom must be on the 'Essential' plan or higher and Mailchimp must be on the 'Free' plan or higher. Those are each tool's cheapest plan with API access (Intercom 'Essential' at $290/mo and Mailchimp 'Free' at $0/mo for 10 seats), so the integration doesn't force an upgrade.

### How much does the Intercom + Mailchimp stack cost per month for a 10-person team?

At 10 seats with the required tiers (Intercom 'Essential' + Mailchimp 'Free'), the stack costs $290.00 per month.

### Is the Intercom + Mailchimp integration native, and would Make or Zapier be cheaper?

The Intercom + Mailchimp connection is native — no third-party middleware subscription is required. Make would cost about $300.59/month on the cheapest API plans, more than the native route, so it only makes sense if you already use it.

### What are the limitations of the Intercom + Mailchimp integration?

Subscribe explicitly needs a Mailchimp account and any paid Intercom plan; no Mailchimp plan gate is stated in either help article, so Mailchimp Free is this page's model. That model is unverified for the Sync half: setup instructs creating a list webhook in Mailchimp, and whether the Free plan permits list webhooks was not confirmed — if it does not, Free is the wrong minimum for Sync. A list with required merge fields cannot be used with Subscribe until those fields are made optional, and Mailchimp Free is contact-capped.

## Integrations related to Intercom + Mailchimp

More integrations for the same two tools, each with its connection type and what it costs a 10-person team. The full lists: [all 8 Intercom integrations](https://stackcostmatrix.com/intercom-integrations-cost/) and [all 11 Mailchimp integrations](https://stackcostmatrix.com/mailchimp-integrations-cost/).

- [Intercom + ActiveCampaign](https://stackcostmatrix.com/stack/intercom-and-activecampaign/): Middleware, $315.59 a month for 10 seats
- [Slack + Intercom](https://stackcostmatrix.com/stack/slack-and-intercom/): Native, $290.00 a month for 10 seats
- [Intercom + Calendly](https://stackcostmatrix.com/stack/intercom-and-calendly/): Native, $290.00 a month for 10 seats
- [Mailchimp + Slack](https://stackcostmatrix.com/stack/mailchimp-and-slack/): Native, $0.00 a month for 10 seats
- [Salesforce Sales Cloud + Mailchimp](https://stackcostmatrix.com/stack/salesforce-and-mailchimp/): Middleware, $1,295.00 a month for 10 seats
- [Mailchimp + Calendly](https://stackcostmatrix.com/stack/mailchimp-and-calendly/): Native, $120.00 a month for 10 seats

Intercom + Mailchimp is also covered in the [Integration Tax 2026 report](https://stackcostmatrix.com/integration-tax-2026/), which adds up the hidden costs of all 90 pairs.

Requirements checked: Dec 20, 2026; prices: Dec 2, 2026

## Verified sources

Every figure on this page links to its source below; prices that don't come straight from the vendor's page are flagged next to the date:

- [Intercom official pricing ↗](https://www.intercom.com/pricing)
- [Intercom API / developer docs ↗](https://developers.intercom.com/)
- [Mailchimp official pricing ↗](https://mailchimp.com/pricing/)
- [Mailchimp API / developer docs ↗](https://mailchimp.com/developer/)
