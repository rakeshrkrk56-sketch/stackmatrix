"""2026-11-28: prices re-checked on every pricing page the calculators use (the owner asked for today's date where prices
were checked again). Each page was read that day, with its monthly/annual billing toggle clicked where it has one, and
compared with the open data. No price had changed:
  HubSpot (Smart CRM and all six Professional Hubs, their onboarding fees and included seats, and the Core Seat and
  View-Only Seat prices in HubSpot's Product and Services Catalog), Calendly, Notion, Airtable, Zapier, Intercom,
  Freshdesk, monday.com, ClickUp, Asana, Slack, Stripe, ActiveCampaign, Mailchimp, Xero and Data Mapper.
Promotions seen that day (the site keeps list prices): HubSpot new-customer discounts, Slack 50% off for 3 months,
Mailchimp 15% off Premium, Xero 90% off for 6 months, a monday.com annual offer, Data Mapper 20% off the first year.

These prices couldn't be read again, so they keep the date they already had, named after the date on each page:
  Salesforce   salesforce.com/sales/pricing answered 403 here: prices as read on Oct 17, 2026
  Pipedrive    pipedrive.com/pricing answered 403: prices from an indexed copy of the page, as before
  QuickBooks   quickbooks.intuit.com/pricing answered 502: prices as read on Nov 4, 2026
  Make         make.com/en/pricing answered 403: $9 annual price Oct 17, $10.59 monthly price from third-party reviews Nov 3
  Zendesk      the page now shows annual-billing prices only, and those match (Suite Team $55, Suite Professional $115).
               The owner then chose (same day) to price Zendesk at those rates, as ActiveCampaign and Pipedrive already
               are: TIERS27 below, so the totals no longer use the monthly prices read on Nov 3. Suite Growth isn't on the
               page's default view (it wasn't on Nov 3 either: its $89 came from Zendesk's pricing-update article), so its
               price keeps the Nov 3 date. No pair needs Suite Growth.
A page whose prices all come from that list keeps its dates (three pages). Integration requirements and setup steps
weren't re-read, so their dates stay as they are.

Used by prices27.py (pair pages and the open data) and pairfix.py (dateModified). PAIRS27 is the 90 pages that existed
that day: a pair added later carries its own dates. Next price check: copy this file with the new date and findings.
"""
DATE27, TXT27 = "2026-11-28", "Nov 28, 2026"
PAIRS27 = """activecampaign-and-calendly activecampaign-and-pipedrive activecampaign-and-slack activecampaign-and-stripe
airtable-and-quickbooks airtable-and-stripe asana-and-activecampaign asana-and-mailchimp asana-and-notion
asana-and-quickbooks asana-and-salesforce asana-and-slack clickup-and-activecampaign clickup-and-notion
clickup-and-salesforce clickup-and-slack clickup-and-stripe clickup-and-zendesk freshdesk-and-activecampaign
freshdesk-and-hubspot freshdesk-and-slack hubspot-and-airtable hubspot-and-asana hubspot-and-calendly
hubspot-and-clickup hubspot-and-mailchimp hubspot-and-monday hubspot-and-notion hubspot-and-pipedrive
hubspot-and-quickbooks hubspot-and-salesforce hubspot-and-slack hubspot-and-stripe hubspot-and-xero
hubspot-and-zendesk intercom-and-activecampaign intercom-and-calendly intercom-and-hubspot intercom-and-mailchimp
intercom-and-salesforce intercom-and-stripe mailchimp-and-airtable mailchimp-and-calendly mailchimp-and-slack
monday-and-activecampaign monday-and-mailchimp monday-and-quickbooks monday-and-slack monday-and-zendesk
notion-and-calendly notion-and-stripe pipedrive-and-asana pipedrive-and-calendly pipedrive-and-intercom
pipedrive-and-mailchimp pipedrive-and-quickbooks pipedrive-and-salesforce pipedrive-and-slack pipedrive-and-xero
pipedrive-and-zendesk quickbooks-and-mailchimp quickbooks-and-slack salesforce-and-airtable salesforce-and-calendly
salesforce-and-mailchimp salesforce-and-quickbooks salesforce-and-slack salesforce-and-stripe salesforce-and-xero
salesforce-and-zendesk slack-and-airtable slack-and-calendly slack-and-intercom slack-and-notion slack-and-zendesk
stripe-and-calendly stripe-and-mailchimp stripe-and-quickbooks stripe-and-slack stripe-and-xero
xero-and-activecampaign xero-and-airtable xero-and-asana xero-and-calendly xero-and-slack xero-and-zendesk
zendesk-and-airtable zendesk-and-asana zendesk-and-notion zendesk-and-stripe""".split()
assert len(PAIRS27) == len(set(PAIRS27)) == 90

# prices not read again on DATE27, with the date or source they keep (wording as on the pages before)
OLDER27 = {"salesforce": "Salesforce prices: Oct 17, 2026",
           "pipedrive": "Pipedrive prices: from an indexed copy of its pricing page",
           "quickbooks": "QuickBooks prices: Nov 4, 2026"}
PARTLY27 = {"zendesk": "Zendesk Suite Growth price: Nov 3, 2026, as its pricing page does not list that plan"}
# Zendesk at its annual-billing rates, per month (no separate annual price: the calculator's annual option uses the same rate)
TIERS27 = {"zendesk": [("Suite Team", 0, 55, None), ("Suite Growth", 0, 89, None), ("Suite Professional", 0, 115, None)]}
MAKE_FEE = 10.59   # Make Core; Zapier Professional (29.99) and Data Mapper (15) were read again
MAKE27 = ("Make fee: $9 annual price Oct 17, 2026; $10.59 monthly price from third-party pricing reviews, Nov 3, 2026, "
          "as make.com blocks automated checks")

def exceptions27(tools, middleware):
    """The prices on a page that keep an older date, in the order the page names its tools, then the connector."""
    return [OLDER27.get(t) or PARTLY27[t] for t in tools if t in OLDER27 or t in PARTLY27] + ([MAKE27] if middleware == MAKE_FEE else [])

def reread27(pair, tools, middleware):
    """True when at least one price on the page was read again on DATE27."""
    return pair in PAIRS27 and (any(t not in OLDER27 for t in tools) or middleware not in (0, MAKE_FEE))
