"""2026-12-02: the second price re-check (the owner asked for that day's date where prices are shown as checked).
Every pricing page the calculators use was read again with the same readers as on Nov 28 (billing toggles clicked) and
compared with the open data. No price had changed:
  HubSpot: Smart CRM and all six Professional Hubs, monthly and annual; onboarding fees ($1,500 Sales and Service, $3,000
    Marketing, none shown for Smart CRM); included seats (3 Marketing, 3 Content, 1 Data Hub); and in its Product and
    Services Catalog, Core Seats at $20 / $50 / $75 (Starter / Professional / Enterprise) and free View-Only Seats.
  Intercom: Essential $39 monthly / $29 annual and Advanced $99 / $85, read after flipping its billing switch.
  Calendly, Notion, Airtable, Freshdesk, monday.com, ClickUp, Asana, Slack, ActiveCampaign, Xero: every plan the site uses.
  Stripe: no setup or monthly fees. Mailchimp: prices for 0-500 contacts. Zendesk: annual-billing prices only (Suite Team
    $55, Suite Professional $115); Suite Growth still isn't on the page, so its Nov 3 price keeps that date.
  Connectors: Zapier Professional $29.99 monthly / $19.99 annual; Data Mapper Starter $15 a month.
Still unreadable, so these keep the dates in pairdata27.OLDER27 and MAKE27: salesforce.com/sales/pricing (403),
pipedrive.com/pricing (403), quickbooks.intuit.com/pricing ("upstream request failed") and make.com/en/pricing (security
check). The pages are the same 90 as on Nov 28 (pairdata27.PAIRS27).
"""
DATE28, TXT28 = "2026-12-02", "Dec 2, 2026"
TOOLS_REREAD28 = 16   # of the 20 tools in the About table: all but Salesforce, Pipedrive, QuickBooks Online and Make
