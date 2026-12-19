# The Integration Tax 2026: What Connecting SaaS Tools Really Costs

> Original research: 54 of 90 SaaS integrations add a hidden monthly cost, usually $120–$264/mo when a plan upgrade is forced.

Source page: https://stackcostmatrix.com/integration-tax-2026/  
Publisher: StackCostMatrix · Editor: Rakesh Kumar · Data licence: CC BY 4.0 (credit StackCostMatrix and link to https://stackcostmatrix.com)

---

StackCostMatrix · Published Nov 3, 2026 · Updated Dec 19, 2026: added the integration cost calculator and the middleware comparison, and corrected five plan requirements after re-reading the vendor docs for the how-to-connect guides (Asana + Notion, Pipedrive + Mailchimp, ActiveCampaign + Calendly, HubSpot + Mailchimp, Slack + Notion), which moved the headline from 53 to 54 of 90 integrations hiding a cost; Nov 14, 2026: covers all 90 integrations in the index (35 added since publication), so every figure changed; the earlier figures are in the About page changelog · Prices re-checked Dec 2, 2026, with no changes; Zendesk is priced at its annual-billing rates, the only ones its page shows (each pair page names any older date); plan requirements checked Nov 3 to Dec 19, 2026 · Edited by [Rakesh Kumar](https://stackcostmatrix.com/about/#editor)

We priced 90 of the most common B2B software integrations at the plans each one actually requires, then compared that with the cheapest plans that still include API access. The difference, plus any connector fee for Make or Zapier, is the **integration tax**: what you pay every month only because two tools need to talk to each other.

## Check your pair

The [True Cost of Integration Calculator](https://stackcostmatrix.com/integration-cost-calculator/) prices any two of the 18 tools at your team size: the plans the integration really needs, any connector fee, and the hidden cost. It is free to embed on your own site with attribution.

Integrations with a hidden cost

54 of 90

29 force a plan upgrade (27 on confirmed requirements); 25 only need a connector

When a plan upgrade is forced

$120–$264/mo

middle half of 29 integrations · median $200.00 · 10 seats

When only a connector is needed

$10.59–$29.99/mo

25 integrations (Make, Zapier, Data Mapper)

Highest integration tax

$600/mo

Intercom + Salesforce and Salesforce + Calendly

Image: [Bar chart: the 8 most expensive SaaS integrations by monthly integration tax for a 10-seat team, led by Intercom + Salesforce at $600 a month](https://stackcostmatrix.com/og/integration-tax-2026.jpg)

## Key findings

**Plan upgrades, not connectors, are the real cost.** Forced upgrades make up 94% of the total integration tax, and across all 90 stacks the integration tax is 19% of what they cost in total. Connector fees are small by comparison: $10.59, $15, $29.99 a month at monthly billing.

**The tax is concentrated.** The three most expensive integrations account for 23% of all the integration tax in the index. Intercom + Salesforce and Salesforce + Calendly each cost $600 a month extra: Intercom + Salesforce needs Intercom Advanced; Salesforce + Calendly needs Salesforce Enterprise and Calendly Teams. The integrations that need a HubSpot Professional subscription add $500: Smart CRM Professional, the cheapest one, is $50 per seat a month ([compare the Professional plans](https://stackcostmatrix.com/hubspot-professional-integrations/)).

**Calendly's paid plans are the most common trigger.** 8 integrations need a paid Calendly plan (Standard or Teams), because Calendly's webhooks, which connectors rely on, and several of its own integrations aren't on the free plan; that's at least $120 a month for 10 seats.

**36 of 90 integrations cost nothing extra.** They work on each tool's cheapest plan with API access and need no connector, so connecting them is free on top of the plans you already pay for.

Three examples at 10 seats: [Monday.com + Slack](https://stackcostmatrix.com/stack/monday-and-slack/) is native and needs Monday Standard with Slack Free, $140 a month in total and nothing extra to connect; [ClickUp + Slack](https://stackcostmatrix.com/stack/clickup-and-slack/) and [Slack + Calendly](https://stackcostmatrix.com/stack/slack-and-calendly/) run on both tools' free plans, so the whole stack is $0 a month.

Chart: Where the integration tax comes from across 90 integrations, per month for 10 seats: Forced plan upgrades $7,035.50; Connector fees (Make, Zapier, Data Mapper) $420.89

Total monthly integration tax across all 90 integrations, by source: forced upgrades are 94% of it.

 

## Three kinds of integration cost

“What does a SaaS integration cost?” can mean three different bills. This report measures the first two, because they're the ones a buyer of these tools actually meets.

1. **Plan upgrades (measured here).** The integration only works on a higher plan of one of the tools. That's 94% of the integration tax in this index, typically $120 to $264 a month for 10 seats when an upgrade is forced. A clear case is [Salesforce Sales Cloud + Slack](https://stackcostmatrix.com/stack/salesforce-and-slack/): Salesforce's Slack apps need the Enterprise edition, so with Slack Pro the stack is about $1,738 a month for 10 seats.
2. **Connector fees (measured here).** There's no native app, so you pay for Make, Zapier or a similar service: $10.59 to $29.99 a month at list price, more at high volumes. For example, [Stripe + Mailchimp](https://stackcostmatrix.com/stack/stripe-and-mailchimp/) runs through Data Mapper for Mailchimp at $15 a month, and [Xero + ActiveCampaign](https://stackcostmatrix.com/stack/xero-and-activecampaign/) runs through Make, $52.59 a month in total for 10 seats.
3. **Building it yourself (not measured here).** If no native app or connector fits, someone writes and maintains a custom integration against both APIs. We don't measure that. For scale, Albato, an integration-platform vendor and so not a neutral source, cites Chift's cost analysis for roughly $10,000 to $22,000 in the first year for one in-house API integration, development plus maintenance ([Albato ↗](https://albato.com/blog/publications/embedded-ipaas-roi), read Nov 10, 2026).

## The 15 most expensive integrations

Monthly integration tax for a 10-seat team, split into forced plan upgrades and connector fees. Hover or focus a bar for the breakdown.

Forced plan upgradeConnector fee (Make, Zapier, Data Mapper)

[Intercom + Salesforce](https://stackcostmatrix.com/stack/intercom-and-salesforce/)$600.00/mo

[Salesforce + Calendly](https://stackcostmatrix.com/stack/salesforce-and-calendly/)$600.00/mo

[Salesforce + Airtable](https://stackcostmatrix.com/stack/salesforce-and-airtable/)$540.00/mo

[Zendesk + Airtable](https://stackcostmatrix.com/stack/zendesk-and-airtable/)$540.00/mo

[HubSpot + Asana](https://stackcostmatrix.com/stack/hubspot-and-asana/)$500.00/mo

[HubSpot + Salesforce](https://stackcostmatrix.com/stack/hubspot-and-salesforce/)$500.00/mo

[Salesforce + Slack](https://stackcostmatrix.com/stack/salesforce-and-slack/)$487.50/mo

[Mailchimp + Airtable](https://stackcostmatrix.com/stack/mailchimp-and-airtable/)$263.59/mo

[Airtable + QuickBooks](https://stackcostmatrix.com/stack/airtable-and-quickbooks/)$250.59/mo

[Airtable + Stripe](https://stackcostmatrix.com/stack/airtable-and-stripe/)$250.59/mo

[ActiveCampaign + Pipedrive](https://stackcostmatrix.com/stack/activecampaign-and-pipedrive/)$250.00/mo

[Pipedrive + Mailchimp](https://stackcostmatrix.com/stack/pipedrive-and-mailchimp/)$250.00/mo

[Pipedrive + Slack](https://stackcostmatrix.com/stack/pipedrive-and-slack/)$250.00/mo

[HubSpot + Airtable](https://stackcostmatrix.com/stack/hubspot-and-airtable/)$200.00/mo

[HubSpot + Notion](https://stackcostmatrix.com/stack/hubspot-and-notion/)$200.00/mo

## Which tools force the upgrade

Number of integrations in which each tool requires a plan above its cheapest plan with API access, with the median extra cost. "Unconfirmed" counts upgrades whose plan requirement is still due for a re-check.

[Calendly](https://stackcostmatrix.com/calendly-integrations-cost/)8 · median +$120/mo

[Airtable](https://stackcostmatrix.com/airtable-integrations-cost/)5 · median +$240/mo

[HubSpot](https://stackcostmatrix.com/hubspot-integrations-cost/)4 · median +$350/mo

[Mailchimp](https://stackcostmatrix.com/mailchimp-integrations-cost/)3 · median +$13/mo · 1 unconfirmed

[Pipedrive](https://stackcostmatrix.com/pipedrive-integrations-cost/)3 · median +$250/mo · 1 unconfirmed

[ActiveCampaign](https://stackcostmatrix.com/activecampaign-integrations-cost/)3 · median +$34/mo

[Salesforce](https://stackcostmatrix.com/salesforce-integrations-cost/)2 · median +$400/mo · 1 unconfirmed

[Intercom](https://stackcostmatrix.com/intercom-integrations-cost/)1 · median +$600/mo

[Slack](https://stackcostmatrix.com/slack-integrations-cost/)1 · median +$87.50/mo

[Asana](https://stackcostmatrix.com/asana-integrations-cost/)1 · median +$170/mo

[Notion](https://stackcostmatrix.com/notion-integrations-cost/)1 · median +$120/mo

[ClickUp](https://stackcostmatrix.com/clickup-integrations-cost/)1 · median +$120/mo · 1 unconfirmed

## When middleware beats native

Native is usually sold as the grown-up option, but 19 of the 58 native integrations in this index are cheaper on paper routed through Make: each tool stays on the cheapest plan a connector can use, plus Make Core at $10.59 a month, instead of upgrading for the native connector. The biggest saving is Intercom + Salesforce at $589.41 a month for 10 seats. The trade-offs are real: sync is usually one-way per automation, connector bills grow with task volume, and a third party sits between your tools. The [integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/) shows both routes for every pair at your team size.

When middleware beats native

| Integration | Native total / mo | Via Make / mo | Saving / mo |
| --- | --- | --- | --- |
| [Intercom + Salesforce](https://stackcostmatrix.com/stack/intercom-and-salesforce/) | $2,240.00 | $1,650.59 | **$589.41** |
| [Salesforce + Airtable](https://stackcostmatrix.com/stack/salesforce-and-airtable/) | $1,790.00 | $1,260.59 | **$529.41** |
| [Zendesk + Airtable](https://stackcostmatrix.com/stack/zendesk-and-airtable/) | $1,090.00 | $560.59 | **$529.41** |
| [HubSpot + Salesforce](https://stackcostmatrix.com/stack/hubspot-and-salesforce/) | $1,750.00 | $1,260.59 | **$489.41** |
| [HubSpot + Asana](https://stackcostmatrix.com/stack/hubspot-and-asana/) | $634.90 | $145.49 | **$489.41** |
| [Salesforce + Slack](https://stackcostmatrix.com/stack/salesforce-and-slack/) | $1,737.50 | $1,260.59 | **$476.91** |
| [Salesforce + Calendly](https://stackcostmatrix.com/stack/salesforce-and-calendly/) | $1,850.00 | $1,380.59 | **$469.41** |
| [ActiveCampaign + Pipedrive](https://stackcostmatrix.com/stack/activecampaign-and-pipedrive/) | $405.00 | $165.59 | **$239.41** |

Top 8 of 19, 10 seats, monthly-billing list prices. Make Core task limits not modelled.

## All 90 integrations

Sorted by integration tax. Every row links to the calculator, where you can change team size and billing.

All 90 integrations

| Integration | Type | Forced upgrade | Connector fee | Integration tax / mo | Per year | Requirements |
| --- | --- | --- | --- | --- | --- | --- |
| [Intercom + Salesforce](https://stackcostmatrix.com/stack/intercom-and-salesforce/) | Native | $600.00 | $0.00 | **$600.00** | $7,200.00 | Confirmed |
| [Salesforce + Calendly](https://stackcostmatrix.com/stack/salesforce-and-calendly/) | Native | $600.00 | $0.00 | **$600.00** | $7,200.00 | Confirmed |
| [Salesforce + Airtable](https://stackcostmatrix.com/stack/salesforce-and-airtable/) | Native | $540.00 | $0.00 | **$540.00** | $6,480.00 | Confirmed |
| [Zendesk + Airtable](https://stackcostmatrix.com/stack/zendesk-and-airtable/) | Native | $540.00 | $0.00 | **$540.00** | $6,480.00 | Confirmed |
| [HubSpot + Asana](https://stackcostmatrix.com/stack/hubspot-and-asana/) | Native | $500.00 | $0.00 | **$500.00** | $6,000.00 | Confirmed |
| [HubSpot + Salesforce](https://stackcostmatrix.com/stack/hubspot-and-salesforce/) | Native | $500.00 | $0.00 | **$500.00** | $6,000.00 | Confirmed |
| [Salesforce + Slack](https://stackcostmatrix.com/stack/salesforce-and-slack/) | Native | $487.50 | $0.00 | **$487.50** | $5,850.00 | Salesforce plan unconfirmed |
| [Mailchimp + Airtable](https://stackcostmatrix.com/stack/mailchimp-and-airtable/) | Middleware | $253.00 | $10.59 | **$263.59** | $3,163.08 | Mailchimp plan unconfirmed |
| [Airtable + QuickBooks](https://stackcostmatrix.com/stack/airtable-and-quickbooks/) | Middleware | $240.00 | $10.59 | **$250.59** | $3,007.08 | Confirmed |
| [Airtable + Stripe](https://stackcostmatrix.com/stack/airtable-and-stripe/) | Middleware | $240.00 | $10.59 | **$250.59** | $3,007.08 | Confirmed |
| [ActiveCampaign + Pipedrive](https://stackcostmatrix.com/stack/activecampaign-and-pipedrive/) | Native | $250.00 | $0.00 | **$250.00** | $3,000.00 | Pipedrive plan unconfirmed |
| [Pipedrive + Mailchimp](https://stackcostmatrix.com/stack/pipedrive-and-mailchimp/) | Native | $250.00 | $0.00 | **$250.00** | $3,000.00 | Confirmed |
| [Pipedrive + Slack](https://stackcostmatrix.com/stack/pipedrive-and-slack/) | Native | $250.00 | $0.00 | **$250.00** | $3,000.00 | Confirmed |
| [HubSpot + Airtable](https://stackcostmatrix.com/stack/hubspot-and-airtable/) | Native | $200.00 | $0.00 | **$200.00** | $2,400.00 | Confirmed |
| [HubSpot + Notion](https://stackcostmatrix.com/stack/hubspot-and-notion/) | Native | $200.00 | $0.00 | **$200.00** | $2,400.00 | Confirmed |
| [Asana + Salesforce](https://stackcostmatrix.com/stack/asana-and-salesforce/) | Native | $170.00 | $0.00 | **$170.00** | $2,040.00 | Confirmed |
| [ActiveCampaign + Calendly](https://stackcostmatrix.com/stack/activecampaign-and-calendly/) | Native | $154.00 | $0.00 | **$154.00** | $1,848.00 | Confirmed |
| [Xero + Calendly](https://stackcostmatrix.com/stack/xero-and-calendly/) | Middleware | $120.00 | $29.99 | **$149.99** | $1,799.88 | Confirmed |
| [Notion + Calendly](https://stackcostmatrix.com/stack/notion-and-calendly/) | Middleware | $120.00 | $10.59 | **$130.59** | $1,567.08 | Confirmed |
| [Pipedrive + Calendly](https://stackcostmatrix.com/stack/pipedrive-and-calendly/) | Middleware | $120.00 | $10.59 | **$130.59** | $1,567.08 | Pipedrive plan unconfirmed |
| [Asana + Notion](https://stackcostmatrix.com/stack/asana-and-notion/) | Native | $120.00 | $0.00 | **$120.00** | $1,440.00 | Confirmed |
| [HubSpot + Calendly](https://stackcostmatrix.com/stack/hubspot-and-calendly/) | Native | $120.00 | $0.00 | **$120.00** | $1,440.00 | Confirmed |
| [HubSpot + ClickUp](https://stackcostmatrix.com/stack/hubspot-and-clickup/) | Native | $120.00 | $0.00 | **$120.00** | $1,440.00 | ClickUp plan unconfirmed |
| [Mailchimp + Calendly](https://stackcostmatrix.com/stack/mailchimp-and-calendly/) | Native | $120.00 | $0.00 | **$120.00** | $1,440.00 | Confirmed |
| [Stripe + Calendly](https://stackcostmatrix.com/stack/stripe-and-calendly/) | Native | $120.00 | $0.00 | **$120.00** | $1,440.00 | Confirmed |
| [Asana + Mailchimp](https://stackcostmatrix.com/stack/asana-and-mailchimp/) | Middleware | $13.00 | $29.99 | **$42.99** | $515.88 | Confirmed |
| [ActiveCampaign + Slack](https://stackcostmatrix.com/stack/activecampaign-and-slack/) | Native | $34.00 | $0.00 | **$34.00** | $408.00 | Confirmed |
| [ActiveCampaign + Stripe](https://stackcostmatrix.com/stack/activecampaign-and-stripe/) | Native | $34.00 | $0.00 | **$34.00** | $408.00 | Confirmed |
| [QuickBooks + Slack](https://stackcostmatrix.com/stack/quickbooks-and-slack/) | Middleware | $0.00 | $29.99 | **$29.99** | $359.88 | Confirmed |
| [Zendesk + Notion](https://stackcostmatrix.com/stack/zendesk-and-notion/) | Middleware | $0.00 | $29.99 | **$29.99** | $359.88 | Notion plan unconfirmed |
| [Salesforce + Mailchimp](https://stackcostmatrix.com/stack/salesforce-and-mailchimp/) | Native | $20.00 | $0.00 | **$20.00** | $240.00 | Confirmed |
| [Stripe + Mailchimp](https://stackcostmatrix.com/stack/stripe-and-mailchimp/) | Middleware | $0.00 | $15.00 | **$15.00** | $180.00 | Confirmed |
| [Asana + ActiveCampaign](https://stackcostmatrix.com/stack/asana-and-activecampaign/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Asana + QuickBooks](https://stackcostmatrix.com/stack/asana-and-quickbooks/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [ClickUp + ActiveCampaign](https://stackcostmatrix.com/stack/clickup-and-activecampaign/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [ClickUp + Salesforce](https://stackcostmatrix.com/stack/clickup-and-salesforce/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [ClickUp + Stripe](https://stackcostmatrix.com/stack/clickup-and-stripe/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Freshdesk + ActiveCampaign](https://stackcostmatrix.com/stack/freshdesk-and-activecampaign/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [HubSpot + Pipedrive](https://stackcostmatrix.com/stack/hubspot-and-pipedrive/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Intercom + ActiveCampaign](https://stackcostmatrix.com/stack/intercom-and-activecampaign/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Monday.com + ActiveCampaign](https://stackcostmatrix.com/stack/monday-and-activecampaign/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Monday.com + QuickBooks](https://stackcostmatrix.com/stack/monday-and-quickbooks/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Notion + Stripe](https://stackcostmatrix.com/stack/notion-and-stripe/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Notion plan unconfirmed |
| [Pipedrive + Salesforce](https://stackcostmatrix.com/stack/pipedrive-and-salesforce/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Pipedrive + Xero](https://stackcostmatrix.com/stack/pipedrive-and-xero/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Salesforce + QuickBooks](https://stackcostmatrix.com/stack/salesforce-and-quickbooks/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Salesforce + Xero](https://stackcostmatrix.com/stack/salesforce-and-xero/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Stripe + QuickBooks](https://stackcostmatrix.com/stack/stripe-and-quickbooks/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Xero + ActiveCampaign](https://stackcostmatrix.com/stack/xero-and-activecampaign/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Xero + Airtable](https://stackcostmatrix.com/stack/xero-and-airtable/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Xero + Asana](https://stackcostmatrix.com/stack/xero-and-asana/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Xero + Slack](https://stackcostmatrix.com/stack/xero-and-slack/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Xero + Zendesk](https://stackcostmatrix.com/stack/xero-and-zendesk/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Zendesk + Stripe](https://stackcostmatrix.com/stack/zendesk-and-stripe/) | Middleware | $0.00 | $10.59 | **$10.59** | $127.08 | Confirmed |
| [Asana + Slack](https://stackcostmatrix.com/stack/asana-and-slack/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [ClickUp + Notion](https://stackcostmatrix.com/stack/clickup-and-notion/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [ClickUp + Slack](https://stackcostmatrix.com/stack/clickup-and-slack/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [ClickUp + Zendesk](https://stackcostmatrix.com/stack/clickup-and-zendesk/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Freshdesk + HubSpot](https://stackcostmatrix.com/stack/freshdesk-and-hubspot/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Freshdesk plan unconfirmed |
| [Freshdesk + Slack](https://stackcostmatrix.com/stack/freshdesk-and-slack/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [HubSpot + Mailchimp](https://stackcostmatrix.com/stack/hubspot-and-mailchimp/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [HubSpot + Monday.com](https://stackcostmatrix.com/stack/hubspot-and-monday/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [HubSpot + QuickBooks](https://stackcostmatrix.com/stack/hubspot-and-quickbooks/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [HubSpot + Slack](https://stackcostmatrix.com/stack/hubspot-and-slack/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [HubSpot + Stripe](https://stackcostmatrix.com/stack/hubspot-and-stripe/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [HubSpot + Xero](https://stackcostmatrix.com/stack/hubspot-and-xero/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [HubSpot + Zendesk](https://stackcostmatrix.com/stack/hubspot-and-zendesk/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Intercom + Calendly](https://stackcostmatrix.com/stack/intercom-and-calendly/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Intercom + HubSpot](https://stackcostmatrix.com/stack/intercom-and-hubspot/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Intercom + Mailchimp](https://stackcostmatrix.com/stack/intercom-and-mailchimp/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Intercom + Stripe](https://stackcostmatrix.com/stack/intercom-and-stripe/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Mailchimp + Slack](https://stackcostmatrix.com/stack/mailchimp-and-slack/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Monday.com + Mailchimp](https://stackcostmatrix.com/stack/monday-and-mailchimp/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Monday.com + Slack](https://stackcostmatrix.com/stack/monday-and-slack/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Monday.com + Zendesk](https://stackcostmatrix.com/stack/monday-and-zendesk/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Pipedrive + Asana](https://stackcostmatrix.com/stack/pipedrive-and-asana/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Pipedrive + Intercom](https://stackcostmatrix.com/stack/pipedrive-and-intercom/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Pipedrive + QuickBooks](https://stackcostmatrix.com/stack/pipedrive-and-quickbooks/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Pipedrive + Zendesk](https://stackcostmatrix.com/stack/pipedrive-and-zendesk/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [QuickBooks + Mailchimp](https://stackcostmatrix.com/stack/quickbooks-and-mailchimp/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Salesforce + Stripe](https://stackcostmatrix.com/stack/salesforce-and-stripe/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Salesforce edition unconfirmed |
| [Salesforce + Zendesk](https://stackcostmatrix.com/stack/salesforce-and-zendesk/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Slack + Airtable](https://stackcostmatrix.com/stack/slack-and-airtable/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Slack + Calendly](https://stackcostmatrix.com/stack/slack-and-calendly/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Slack + Intercom](https://stackcostmatrix.com/stack/slack-and-intercom/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Slack + Notion](https://stackcostmatrix.com/stack/slack-and-notion/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Slack + Zendesk](https://stackcostmatrix.com/stack/slack-and-zendesk/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Stripe + Slack](https://stackcostmatrix.com/stack/stripe-and-slack/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Stripe + Xero](https://stackcostmatrix.com/stack/stripe-and-xero/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |
| [Zendesk + Asana](https://stackcostmatrix.com/stack/zendesk-and-asana/) | Native | $0.00 | $0.00 | **$0.00** | $0.00 | Confirmed |

## Methodology

**Integration tax** = (each tool's minimum plan for the integration − that tool's cheapest plan with API access) + the connector fee, for a 10-seat team at monthly-billing list prices (ActiveCampaign, Pipedrive, Salesforce and Zendesk publish annual-billing rates only, so those rates are used). The report covers all 90 integrations in the index on Nov 14, 2026: the 55 it was published with on Nov 3 and the 35 added between Nov 4 and Nov 12. Minimum plans, connector fees and prices come from the pair calculators; every figure there links to the vendor's pricing page, help center or developer docs, with the date it was checked (prices re-checked Dec 2, 2026, except those a page names with an older date; plan requirements Nov 3 to Nov 12, 2026).

**Baseline plans** (cheapest plan with API access, 10 seats): ActiveCampaign Starter ($15/mo); Airtable Free ($0/mo); Asana Starter ($134.90/mo); Calendly Free ($0/mo); ClickUp Free ($0/mo); Freshdesk Growth ($230/mo); HubSpot Free ($0/mo); Intercom Essential ($390/mo); Mailchimp Free ($0/mo); Monday.com Standard ($140/mo); Notion Plus ($120/mo); Pipedrive Lite ($140/mo); QuickBooks Simple Start ($38/mo); Salesforce Professional ($1,250/mo); Slack Free ($0/mo); Stripe Standard ($0/mo); Xero Early ($27/mo); Zendesk Suite Team ($550/mo).

**Limitations.** HubSpot Professional is modeled as Smart CRM Professional ($50 per seat a month, $45 on annual billing), the cheapest subscription that unlocks the Salesforce connector and the Asana workflow action; other Professional Hubs cost more. Make Core's $10.59 monthly price comes from third-party pricing reviews, because make.com blocks automated checks. Salesforce's baseline includes the $25/user API add-on that Professional needs. Stripe has no plan fee, so its baseline is $0. 4 integrations include an upgrade that rests on a plan requirement we haven't confirmed yet (Salesforce + Slack, Mailchimp + Airtable, ActiveCampaign + Pipedrive, HubSpot + ClickUp), worth $783 a month in total; counting only confirmed requirements, 27 of 90 integrations force an upgrade instead of 29. Usage-based charges (Zapier tasks, Make credits, API overages) aren't included.

**Why the headline is split.** Integrations that force a plan upgrade and those that only need a connector differ by an order of magnitude, so a single median across both swings between the two groups whenever one row changes. The figures are therefore reported per group: the range covers the middle half of the integrations in each group.

## Use this research

The data is open under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): reuse it, including commercially, with a credit and a link. Download the full dataset: [integration-pairs.json](https://stackcostmatrix.com/data/integration-pairs.json).

Embed the [integration cost calculator](https://stackcostmatrix.com/integration-cost-calculator/) on your site: the snippet on that page loads it in an iframe with an attribution link back here.

**Suggested citation:** StackCostMatrix, “The Integration Tax 2026: Hidden Costs of SaaS Integrations,” November 3, 2026 (updated December 19, 2026), https://stackcostmatrix.com/integration-tax-2026/

## Integration tax: frequently asked questions

### What is the integration tax?

It's the extra monthly cost of connecting two SaaS tools: any plan upgrade an integration forces above each tool's cheapest plan with API access, plus any connector fee for a service such as Make or Zapier. Across 90 popular integrations, 54 have one.

### How much does a SaaS integration cost per month?

It depends on whether the integration forces a plan upgrade. For a 10-person team, the 29 integrations here that force one usually add $120 to $264 a month (median $200.00), while the 25 that only need a connector add $10.59 to $29.99. 36 of 90 integrations cost nothing extra, and the most expensive, Intercom + Salesforce and Salesforce + Calendly, cost $600.00 a month.

### Is it cheaper to use Zapier or Make than a native integration?

It can be. Connector fees in this index are $10.59, $15, $29.99 a month, while forced plan upgrades make up 94% of the total integration tax, so when a native connector needs a higher plan and the middleware route works on a cheaper one, middleware usually wins. Each pair's calculator compares the native and middleware totals at your team size.
