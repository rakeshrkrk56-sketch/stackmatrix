"""Route-specific terms; a fee alone cannot identify the connector or its limits."""
DATE = '2026-12-24'
ASANA = 'asana-and-mailchimp'
SALES = 'salesforce-and-mailchimp'
XERO = 'pipedrive-and-xero'
CAL = 'pipedrive-and-calendly'
STRIPE = 'stripe-and-mailchimp'
ZAPIER = {ASANA, 'xero-and-calendly', 'zendesk-and-notion', 'quickbooks-and-slack'}
CONNECTORS = {**dict.fromkeys(ZAPIER, 'Zapier Professional'), SALES: 'Beaufort 12',
              XERO: 'Cloudify Starter', STRIPE: 'Data Mapper for Mailchimp'}
OFFER = ('Intercom Essential: new customers see $29 per seat monthly or $19 with annual billing. '
         'The comparison rates are $39 and $29 respectively. Check your renewal quote; Fin usage is extra.')
NOTES = {
    SALES: 'Beaufort 12 starts at $25 per Salesforce org for up to 10,000 active audience members. Mailchimp Free allows one user and 250 contacts. Confirm your Salesforce API entitlement before buying.',
    XERO: 'Cloudify Starter includes 100 invoice syncs per month after a one-time 30-sync trial. Xero Early has a separate 20-invoice limit. Cloudify lists a 15% annual-billing discount; its published annual rate is $26 a month.',
    ASANA: 'Paid example, not a minimum. Asana Personal supports two people; Mailchimp Free allows 250 contacts. Check whether a two-step Zap under 100 tasks a month fits the free plan.',
    CAL: 'Outfunnel sync is included with Pipedrive Lite. Pipedrive’s setup guide specifies a Calendly Standard admin account for this route; the general Outfunnel listing also mentions Free.',
    STRIPE: 'Starter syncs customers. For purchase history, Data Mapper Pro starts at $30 a month. Stripe transaction fees are separate.',
}
INTERCOM = {
    'slack-and-intercom': 'Ten Essential seats with Slack Free cost $290 a month on the offer. For automatic notifications about new conversations, budget for Advanced instead.',
    'intercom-and-hubspot': 'The $290 example uses HubSpot Free. Check whether your workflow needs paid HubSpot features before comparing that figure with your renewal.',
    'intercom-and-calendly': 'Ten Essential seats account for the entire $290 example. Calendly Free is a planning assumption for a single event type, not a guarantee for team scheduling.',
    'intercom-and-mailchimp': 'The $290 example assumes a single Mailchimp user and no more than 250 contacts. Price a larger audience separately.',
    'intercom-and-stripe': 'The $290 example covers ten Intercom seats. Stripe charges by transaction, so a $0 subscription line does not mean free payment processing.',
    'pipedrive-and-intercom': 'Ten Pipedrive Lite seats at the annual rate ($140 per month) plus ten monthly Essential seats ($290) come to $430. There is no separate connector fee in this example.',
    'intercom-and-activecampaign': 'Ten Essential seats ($290), ActiveCampaign Starter at its annual rate ($15) and Make Core ($10.59) total $315.59 per month. Allow for a larger contact list or more operations.',
}


def revise(pairs, copy, modified):
    for slug in NOTES.keys() | INTERCOM.keys():
        copy[slug]['checked'] = CHECKED[slug]
        modified[slug] = DATE
    for slug, note in INTERCOM.items():
        copy[slug]['note'] = note + ' ' + OFFER
        copy[slug]['sources'].append(('Intercom: new customer pricing', 'https://www.intercom.com/pricing'))
    pairs[XERO].update(mw=30, summary='A won deal can become a draft invoice in Xero. Cloudify Starter costs $30 a month after 30 free syncs. For ten Pipedrive Lite users and one Xero Early organisation, budget $197 a month.')
    copy[XERO].update(
        answer='Use the Xero app by Cloudify in the Pipedrive Marketplace. If you only need contact updates, choose Customer Sync instead. It does not create invoices.',
        how='Start with a single draft invoice. Check the customer, tax rate and product mapping in Xero before you let a pipeline stage create invoices automatically. A successful sync does not tell you whether the invoice is ready to send.',
        limits=NOTES[XERO],
        note='Ten Lite seats at the annual rate ($140 a month), Xero Early ($27) and monthly Cloudify Starter ($30) total $197. Paying Cloudify annually reduces its share to $26 a month. The same stack then costs $193 a month. '+NOTES[XERO])
    copy[XERO]['sources'].append(('Xero: US plan limits', 'https://www.xero.com/us/pricing-plans/'))
    pairs[SALES].update(req={'salesforce':'Professional','mailchimp':'Free'},summary='Beaufort 12 connects Salesforce to every Mailchimp plan, including Free. The connector starts at $25 a month per Salesforce org. An existing Mailchimp customer need not upgrade to Standard just to connect.')
    guide = 'https://www.beaufort12.com/mailchimp/support/setup-guide'
    copy[SALES].update(
        answer='For a new connection, use Beaufort 12. Mailchimp’s older setup instructions are for installations made before May 1, 2024. Check which package your Salesforce admin has installed before following either guide.',
        how='Beaufort 12 matches audience members to Salesforce contacts or leads by email. Test an address that already exists in both systems. Check the matched record and subscription status before enabling any rule that creates new leads.',
        setup=['Confirm your Salesforce edition. Beaufort 12 lists Professional, Enterprise, Performance and Unlimited. Ask your admin which API permissions are already included.',
               'Install the Beaufort 12 package using the vendor guide below. If you have a sandbox, test the connection there first.',
               'Connect Mailchimp and select the audience to sync. Map one field you can recognise, such as the lead’s company.',
               'Run a test with one known contact. Confirm the field value and check for duplicates before scheduling the next import.'],
        setup_src=('Beaufort 12',guide), setup_checked='Dec 24, 2026', checked='Dec 24, 2026',
        limits=NOTES[SALES]+' An address in two audiences counts twice toward the Beaufort 12 allowance.',
        note='The $1,275 example includes ten Professional seats at $100, a $25 API add-on per seat, Mailchimp Free and one $25 connector subscription. The two $25 charges are different: the API line scales with seats, the connector starts per org. Subtract the API line if your contract already includes access.',
        sources=[('Beaufort 12: supported plans and setup',guide),('Beaufort 12: audience pricing','https://www.beaufort12.com/mailchimp/pricing'),('Mailchimp: plan limits','https://mailchimp.com/help/about-mailchimp-pricing-plans/'),('Mailchimp: legacy installations','https://mailchimp.com/help/connect-mailchimp-for-salesforce/'),('Salesforce: API access by edition','https://developer.salesforce.com/docs/platform/api-rest/guide/intro-rest-compatible-editions.html')])
    pairs[ASANA]['summary']='You can connect free Asana and Mailchimp accounts through Zapier. The $177.89 monthly example is for ten Asana users on a paid setup. It is not the price of switching the integration on.'
    copy[ASANA].update(answer='Yes. For example, create a follow-up task in Asana when someone joins a Mailchimp audience. Start with that single action before paying for a multi-step workflow.',
        how='A new subscriber can create a task. The reverse direction needs its own Zap. If both automations write to the same list, filter out records they created themselves. Test with an address you control and keep unsubscribed contacts out of marketing sends.',
        limits=NOTES[ASANA],
        note='Ten Asana Starter users at $13.49 cost $134.90. Add the example Mailchimp Essentials budget ($13) and Zapier Professional ($29.99) to reach $177.89 per month. The extra $42.99 is a budget choice, not a mandatory upgrade. Count completed actions, not just signups, when comparing Zapier plans.')
    copy[ASANA]['sources'].extend([('Asana: team sizes','https://asana.com/pricing'),('Mailchimp: free limits','https://mailchimp.com/help/about-mailchimp-pricing-plans/'),('Zapier: tasks and billing','https://zapier.com/pricing')])
    copy[CAL]['note']='Ten Pipedrive Lite seats at the annual rate ($140 a month) and ten monthly Calendly Standard seats ($120) total $260. No separate Make or Zapier subscription is needed. The general Calendly listing mentions Free, but Pipedrive’s instructions for this sync specify Standard or above.'
    copy[STRIPE]['note']='For names and email addresses, Starter costs $15 monthly, or $153 a year at the regular annual rate. If you want to email buyers based on what they bought, budget for Pro ($30 monthly). A successful customer sync alone does not import purchase history.'

# The new citations were re-read on this date; these listed per-seat or per-org figures were re-checked too.
CHECKED = {ASANA:'Dec 24, 2026', SALES:'Dec 24, 2026', XERO:'Dec 24, 2026', CAL:'Dec 24, 2026', STRIPE:'Dec 24, 2026',
           **dict.fromkeys(INTERCOM,'Dec 24, 2026')}
