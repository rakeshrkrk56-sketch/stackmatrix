"""2026-12-20/21: how-to-connect article sections for batch 3 (next 20 pair pages by impressions),
verified against vendor docs read Dec 20, 2026, plus wording/disclosure repairs those checks forced.
No pair repriced: every material conflict found was unverified (plan gates, annual-vs-monthly billing
basis), so modelled plans/totals are kept and the uncertainty is disclosed on-page instead.
COPY35 entries carry article_checked, which switches pairfix.py to the article layout for these pairs."""

DATE35 = "2026-12-20"
FLOW35 = {"hubspot-and-clickup": [("hubspot", "clickup", "deal events create tasks or projects"),
                                  ("clickup", "hubspot", "task changes create or update CRM objects")],
          "activecampaign-and-slack": [("activecampaign", "slack", "real-time alerts from automations"),
                                       ("slack", "activecampaign", "Bot commands write back to contacts")]}

COPY35 = {'activecampaign-and-pipedrive': {'answer': 'Yes — ActiveCampaign built a native Pipedrive integration, '
                                            'included on its Starter, Plus, Professional and Enterprise '
                                            'plans. But it is not a true two-way sync: it is two separate '
                                            'one-way options. One imports Pipedrive contacts into '
                                            'ActiveCampaign; the other is an automation action that creates '
                                            'or updates people in Pipedrive when a contact reaches it. Later '
                                            "Pipedrive edits do not flow back automatically. Pipedrive's own "
                                            'continuous two-way contact sync, Marketing sync by Outfunnel, '
                                            'is a different product and requires Pipedrive Premium or above, '
                                            'so do not budget this route as hands-off two-way sync.',
                                  'article_checked': '2026-12-20',
                                  'checked': 'Dec 20, 2026',
                                  'how': 'Inbound, Pipedrive contacts import into ActiveCampaign under a '
                                         'filter you choose, tagged pipedrive-integration plus a filter-name '
                                         'tag, but they are not added to a list, and later edits, deletions '
                                         'or filter changes need a manual Restart rescan. Auto-import checks '
                                         'for new contacts every 30 minutes. Outbound, the Pipedrive – '
                                         'Create or update people automation action runs in real time, but '
                                         'only for contacts who reach that step. Only contact fields sync, '
                                         'standard and custom, and custom fields must already exist in '
                                         'ActiveCampaign; the integration creates none.',
                                  'limits': 'Both first and last names are required outbound, so contacts '
                                            'missing either fail to sync, and the email field must be mapped '
                                            "inbound. ActiveCampaign's apps listing also claims the "
                                            'integration can add new deals to Pipedrive, which its help '
                                            'article does not describe, so that capability is unverified '
                                            "here. Neither ActiveCampaign's help article nor its listing "
                                            "states any Pipedrive plan requirement. By contrast, Outfunnel's "
                                            'true two-way sync adds continuous updates, email-engagement '
                                            'recording, conflict rules and deduplication by email, but it is '
                                            'gated to Pipedrive Premium and above.',
                                  'note': 'This page models ActiveCampaign Starter at $15/mo plus Pipedrive '
                                          'Growth at $390/mo for 10 seats, a $405/mo total with a $250/mo '
                                          'incremental cost — but treat that as modelled, not verified. No '
                                          'vendor page states that Pipedrive Growth is required, so the $250 '
                                          "forced upgrade rests on this calculator's assumption. Both prices "
                                          'are also annual-billing rates, not monthly: month-to-month they '
                                          'are $19 and $49/seat, a $509/mo total. ActiveCampaign prices by '
                                          'contacts, not seats.',
                                  'setup': ['For the inbound import, in ActiveCampaign click your profile, '
                                            'then Apps, search for Pipedrive, click it, then Import '
                                            'Contacts, then Connect.',
                                            'Log in to Pipedrive and click Continue to the App, then '
                                            'Continue back in ActiveCampaign.',
                                            'Choose the Pipedrive filter for the sync and map the Pipedrive '
                                            'email field to the ActiveCampaign email field, adding field '
                                            'mappings for anything else; custom fields must already exist in '
                                            'ActiveCampaign.',
                                            'Choose "Import contacts and auto import new contacts in the '
                                            'future" (checks every 30 minutes) or a one-time import, name '
                                            'the import, and click Finish.',
                                            'For the outbound direction, in an automation click the + node, '
                                            'choose Apps, search "Pipedrive", and add the Pipedrive – Create '
                                            'or update people action.',
                                            'Connect your Pipedrive account, map first name, last name and '
                                            'email (both names are required — contacts missing either fail '
                                            'to sync), add any extra field mappings, and click Finish.'],
                                  'setup_checked': 'Dec 20, 2026',
                                  'setup_src': ('ActiveCampaign help',
                                                'https://help.activecampaign.com/hc/en-us/articles/360013357320-Use-the-ActiveCampaign-Pipedrive-integration'),
                                  'sources': [('ActiveCampaign help: Use the ActiveCampaign Pipedrive '
                                               'integration',
                                               'https://help.activecampaign.com/hc/en-us/articles/360013357320-Use-the-ActiveCampaign-Pipedrive-integration'),
                                              ('ActiveCampaign: Pipedrive integration',
                                               'https://www.activecampaign.com/apps/pipedrive-integration'),
                                              ('Pipedrive support: Outfunnel sync for ActiveCampaign',
                                               'https://support.pipedrive.com/en/article/outfunnel-sync-pipedrive-activecampaign')],
                                  'top': True},
 'activecampaign-and-slack': {'answer': 'Yes — and there are two distinct native integrations, not one. The '
                                        'Slack CXA app posts real-time messages from ActiveCampaign '
                                        'automations to a Slack channel through a "Post Message to a Slack '
                                        'Channel" action, which is the route this page models and prices. '
                                        'Separately, the ActiveCampaign Bot for Slack lets people search, '
                                        'view, create and update ActiveCampaign contacts, deals and accounts '
                                        'from inside Slack, with changes syncing back instantly. So "alerts '
                                        'only, one-way" describes the CXA app alone, not everything '
                                        'ActiveCampaign offers inside Slack for teams that also install and '
                                        'connect the Bot.',
                              'article_checked': '2026-12-20',
                              'checked': 'Dec 20, 2026',
                              'how': 'The CXA app sends automation-triggered channel messages only: one '
                                     'channel per action, as many channels across actions as you like, with '
                                     'Personalize fields for contact, deal and account data and <@MemberID> '
                                     'mentions for colleagues. Messages post in real time as contacts pass '
                                     'the action, to public channels and private channels you can access. '
                                     'The Bot works the other way: create, update and search contacts, '
                                     'deals, accounts and tasks, add prospects to automations, and unfurl '
                                     'records in Slack, with object access depending on your ActiveCampaign '
                                     'plan.',
                              'limits': 'CXA alerts cannot send direct messages, any user with automation '
                                        'access can post to a connected channel, archived channels may '
                                        'appear in the picker, and a Slack admin may need to approve the app '
                                        "for the workspace first. The Bot's minimum ActiveCampaign plan is "
                                        'unverified — help only says access depends on your plan — and its '
                                        'full setup text was not verified in this pass, so the Bot is '
                                        'disclosed but not priced here. Slack Free is modelled; whether its '
                                        'app cap bites for this app is also unverified.',
                              'note': 'This page models the CXA alerts route: ActiveCampaign Plus ($49/mo) '
                                      'plus Slack Free ($0), $49/mo in total, an incremental $34 over '
                                      'Starter, with no connector fee; a Make route on cheaper plans would '
                                      'be $25.59/mo. The $49 Plus figure is an annual-billing rate (monthly '
                                      "billing $59), so it is not the month-to-month price. The Bot's "
                                      'Slack-to-ActiveCampaign writes are not in this total, because its '
                                      'minimum plan is unverified; the Plus requirement is kept for the '
                                      'modelled CXA route.',
                              'setup': ['Open or build the automation that should alert Slack, then click CX '
                                        'Apps in the right menu.',
                                        'Drag Post Message to a Slack Channel into the automation; in the '
                                        "modal click Connect, then Allow to authorise ActiveCampaign's "
                                        'access to Slack. A Slack admin may need to approve the app for the '
                                        'workspace first.',
                                        'Click Continue, select the channel (one channel per action), and '
                                        'compose the message, using Personalize for contact, deal or account '
                                        'fields and <@MemberID> to mention a colleague.',
                                        'Click Finish. Messages post in real time as contacts pass the '
                                        'action; manage or disconnect under Apps, then Connected Apps, then '
                                        'Slack.',
                                        'For a private channel, first add the ActiveCampaign app to that '
                                        'channel in Slack (channel Details, then More, then Add Apps), then '
                                        'refresh the channel list.',
                                        'For the Bot instead, in Slack go to Apps, then Add Apps, search '
                                        'ActiveCampaign Bot, click Add, then Connect your account and enter '
                                        'your ActiveCampaign API URL, API key and account domain, then Save. '
                                        'Bot setup happens in Slack and cannot be managed from '
                                        'ActiveCampaign.'],
                              'setup_checked': 'Dec 20, 2026',
                              'setup_src': ('ActiveCampaign help',
                                            'https://help.activecampaign.com/hc/en-us/articles/360013171739-How-to-post-messages-to-a-Slack-channel-with-ActiveCampaign'),
                              'sources': [('ActiveCampaign help: Post messages to a Slack channel',
                                           'https://help.activecampaign.com/hc/en-us/articles/360013171739-How-to-post-messages-to-a-Slack-channel-with-ActiveCampaign'),
                                          ('Slack Marketplace: ActiveCampaign Bot',
                                           'https://slack.com/marketplace/A03AZSSSNM6-activecampaign-bot'),
                                          ('ActiveCampaign: Slack integration (app directory)',
                                           'https://www.activecampaign.com/apps/slack')],
                              'top': True},
 'activecampaign-and-stripe': {'answer': "Yes. ActiveCampaign's native Stripe integration syncs Stripe "
                                         'customer, order and subscription data into ActiveCampaign through '
                                         'Stripe webhooks, creating and updating contacts and unlocking '
                                         'automation triggers such as "Stripe event received" and "Makes a '
                                         'purchase." Data flows one way, Stripe to ActiveCampaign, and what '
                                         'you actually get depends on the resource you choose during setup. '
                                         'It is a different product from the newer Stripe connector for '
                                         'Active Intelligence, whose AI prompts act inside Stripe, so do not '
                                         'confuse the two while connecting accounts or following setup '
                                         'guides for the Plus-plan route modelled below.',
                               'article_checked': '2026-12-20',
                               'checked': 'Dec 20, 2026',
                               'how': 'Customer, Invoice, Charge, Checkout Session and Subscription events '
                                      'create and update contacts, tagged stripe-integration and '
                                      'stripe-integration-EVENT_NAME. Only Checkout Session events create '
                                      'Orders and e-commerce customers; Subscription events create Recurring '
                                      'Payments, not orders, so choosing Customer at setup gives you '
                                      'contacts only. Stripe fields map to ActiveCampaign fields that '
                                      'already exist, email is required, the Stripe ID mapping is optional, '
                                      'and the customer name is split into first and last name. Pick '
                                      'Subscription for recurring-payment triggers and Checkout Session if '
                                      'you want orders created.',
                               'limits': 'Fields can only map to fields that already exist in ActiveCampaign '
                                         '— none are created for you — and only Stripe customer data is '
                                         'mappable to contacts. One-click checkout is unsupported, the '
                                         'Invoice trigger has no payment-status filter (use Subscription '
                                         'recurring-payment status for failed-payment flows), and Stripe '
                                         'caps webhooks at 16 per account, which can block saving the '
                                         'connection. The integration does not add contacts to a list, so '
                                         'add a list-subscribe step yourself. The Plus plan gate rests on '
                                         "ActiveCampaign's app directory; its help article only says an "
                                         'ActiveCampaign account.',
                               'note': 'This page models ActiveCampaign Plus ($49/mo) plus Stripe Standard '
                                       '($0/mo): $49/mo in total, an incremental $34 over Starter, with no '
                                       'connector fee; Make and Zapier routes on cheaper plans would be '
                                       '$25.59 and $44.99/mo. The $49 Plus figure is an annual-billing rate '
                                       'for 1,000 contacts — monthly-billed Plus is $59 — so $49 is not the '
                                       "month-to-month price. Stripe's per-transaction fees are excluded "
                                       'from every total on this page.',
                               'setup': ['In ActiveCampaign, click your profile, then Apps, search for '
                                         'Stripe, open it, and click Connect Account.',
                                         'Paste your Stripe Secret Key (Stripe dashboard, then Live API '
                                         'Keys, then Secret Key) and click Connect.',
                                         'Choose a Resource — Charge, Customer, Subscription, Invoice or '
                                         'Checkout Session — and a sync type, historical plus new records or '
                                         'new records only, then click Continue. Pick Subscription for '
                                         'recurring-payment triggers; pick Checkout Session if you want '
                                         'orders created.',
                                         'Map Stripe fields to existing ActiveCampaign fields (email is '
                                         'required; Stripe ID mapping is optional; the customer name splits '
                                         'into first and last name), then click Finish.',
                                         'Confirm the confirmation message, then check Apps, then Connected '
                                         'Apps, then Stripe for status and sync logs. Build automations on '
                                         'the new triggers, and add a list-subscribe step yourself because '
                                         'the integration does not add contacts to a list.'],
                               'setup_checked': 'Dec 20, 2026',
                               'setup_src': ('ActiveCampaign help',
                                             'https://help.activecampaign.com/hc/en-us/articles/360016037040-Integrate-your-Stripe-account-into-ActiveCampaign'),
                               'sources': [('ActiveCampaign help: Integrate your Stripe account into '
                                            'ActiveCampaign',
                                            'https://help.activecampaign.com/hc/en-us/articles/360016037040-Integrate-your-Stripe-account-into-ActiveCampaign'),
                                           ('ActiveCampaign: Stripe integration (app directory)',
                                            'https://www.activecampaign.com/apps/stripe'),
                                           ('ActiveCampaign pricing',
                                            'https://www.activecampaign.com/pricing')],
                               'top': True},
 'hubspot-and-calendly': {'answer': "Yes — Calendly's HubSpot integration pushes bookings into HubSpot: a "
                                    'new invitee becomes a contact, meetings log as activities on the '
                                    'contact timeline, and reschedules and cancellations update the '
                                    'activity, with canceled meetings prefixed [Canceled]. It works on any '
                                    'HubSpot plan, including Free. The upgrade trigger is routing: sending '
                                    "HubSpot form submissions to the right rep's booking page needs Calendly "
                                    'Teams or Enterprise, so budget for Teams if form routing is the point '
                                    'of connecting the two, rather than simply logging booked meetings '
                                    'against contacts after they are scheduled.',
                          'article_checked': '2026-12-20',
                          'checked': 'Dec 20, 2026',
                          'how': 'The core flow is one-way, Calendly → HubSpot: contact creation with name '
                                 'and email for new invitees, a meeting activity with name, owner, duration '
                                 "and attendee count, and custom question responses under the contact's "
                                 'Activity tab. An optional setting pushes meeting status to the HubSpot '
                                 'meeting outcome field. Teams routing is a separate flow in the other '
                                 'direction, HubSpot form → Calendly, sending a form submission to the right '
                                 "rep's booking page based on answers or email domain, which is why it sits "
                                 'behind the higher Calendly tier.',
                          'limits': "Existing contacts' details and owner are not changed, and custom "
                                    'responses do not overwrite contact properties on repeat bookings — use '
                                    'HubSpot workflows to map them. An email mismatch between Calendly and '
                                    'HubSpot leaves the meeting owner unassigned. Editing meeting length in '
                                    'HubSpot does not update Calendly, meetings under 15 minutes round up to '
                                    '15, and running both Calendly and HubSpot calendar sync can duplicate '
                                    'meetings. HubSpot Free allows only 10 custom properties, and exceeding '
                                    "that can fail syncs. By default, all organization members' meetings "
                                    'sync.',
                          'note': 'This page models HubSpot Free with Calendly Standard: $120/mo for 10 '
                                  'seats, with no connector fee, and Calendly Standard at $12/seat on '
                                  'monthly billing checks out. That covers the core booking sync only. If '
                                  'you need HubSpot-form routing, Calendly Teams is $20/seat monthly, or '
                                  '$200/mo for 10 seats, so do not budget Standard for a routing use case. '
                                  'Calendly also sells Standard Plus and Teams Plus tiers now; the Standard '
                                  'and Teams minimums are unchanged.',
                          'setup': ['Make sure you have Calendly administrator privileges and HubSpot admin '
                                    'privileges, on a HubSpot free or paid account.',
                                    'In Calendly, go to the Integrations page, select HubSpot, then select '
                                    'Connect HubSpot.',
                                    'Sign in to HubSpot if prompted; if you have multiple HubSpot accounts, '
                                    'pick one and select Choose Account.',
                                    'Review the requested permissions, tick the confirmation checkbox, and '
                                    'select Connect app. You are returned to Calendly.',
                                    'Optionally enable Push meeting status to HubSpot meeting outcome field '
                                    'on the HubSpot page in Calendly, to sync scheduled, completed, no-show '
                                    'and canceled status.',
                                    'For form routing on Teams or above: in Calendly go to Routing, then + '
                                    'New Routing form, then Import an existing form, then Connect a HubSpot '
                                    'form, and build routes from radio or dropdown answers or email domain.'],
                          'setup_checked': 'Dec 20, 2026',
                          'setup_src': ('Calendly Help',
                                        'https://marketing-dev.calendly.com/help/calendly-hubspot'),
                          'sources': [('Calendly Help: Calendly and HubSpot',
                                       'https://marketing-dev.calendly.com/help/calendly-hubspot'),
                                      ('Calendly: HubSpot integration',
                                       'https://calendly.com/blog/integration-hubspot'),
                                      ('Calendly Help: Choose the right Calendly plan for your team',
                                       'https://calendly.com/help/choose-the-right-calendly-plan-for-your-team.html')],
                          'top': True},
 'hubspot-and-clickup': {'answer': 'Yes. ClickUp builds a native HubSpot integration, but it runs on '
                                   'automations rather than a continuous field-level sync. A HubSpot deal '
                                   'can create a ClickUp Space, Folder, List or task, including from a '
                                   'template, and ClickUp Automations can create or update HubSpot contacts, '
                                   'companies, deals, tickets, line items and products when a task changes. '
                                   'Each direction is a rule you build, so both directions are buildable, '
                                   'one automation at a time. This page models HubSpot Free with ClickUp '
                                   'Core, but the plan gates behind that model are not fully verified, as '
                                   'explained below.',
                         'article_checked': '2026-12-20',
                         'checked': 'Dec 20, 2026',
                         'how': 'HubSpot triggers include a new deal creating a task or subtask, and deal, '
                                'ticket, company, contact or product property changes updating a linked '
                                'task, for example its status, assignee, due date, custom field or comments. '
                                'In the other direction, ClickUp triggers such as status, priority, due '
                                'date, assignee, task created, time tracked or custom field changes create '
                                'or update HubSpot objects. Nothing mirrors automatically: link records '
                                'deliberately, by pairing an object-created trigger with a create action, so '
                                'later property changes have a linked item to update.',
                         'limits': 'Custom-field mapping is not supported for HubSpot workflows. Inside '
                                   'ClickUp Automations, HubSpot fields map only to the equivalent ClickUp '
                                   'Custom Field type, such as email to Email, domain to Website and phone '
                                   'to Phone, and required fields need the matching Custom Field created '
                                   'first. Items created by one HubSpot Automation do not trigger other '
                                   'HubSpot Automations. Automation actions are capped per Workspace per '
                                   'month, at 100 on Free, 1,000 on Core and 10,000 on Business, and '
                                   'automations pause when the cap is exceeded, so volume matters as much as '
                                   'the plan name.',
                         'note': 'This page models HubSpot Free with ClickUp Core: $120/mo for 10 seats, '
                                 "with no connector fee. That model is unverified on both sides. ClickUp's "
                                 'Automations limits table says Automations integrations need Business or '
                                 'above, which would be $250/mo for 10 seats on monthly billing, and '
                                 "HubSpot's deal-based workflow route may need a Professional hub rather "
                                 'than Free. Neither gate was confirmed for this integration, so the total '
                                 'is kept as modelled, not presented as settled.',
                         'setup': ['As a ClickUp Workspace owner or admin, open the App Center, search for '
                                   'and select HubSpot, click Manage, then Add to HubSpot at the bottom, and '
                                   'select the HubSpot account in the authorization popup.',
                                   'For the HubSpot-to-ClickUp route, in HubSpot go to Workflows and choose '
                                   'Create workflow, then Deal-based, then Next, then Set up triggers; '
                                   'filter on Deal and save.',
                                   'Add an action, scroll to ClickUp and select Create a task, or create a '
                                   'Space, Folder or List instead. Choose the Workspace, Space, Folder and '
                                   'List, name the task, and optionally insert deal tokens such as name, '
                                   'type and amount.',
                                   'Click Review and publish, then Turn on, so new matching deals start '
                                   'creating ClickUp work.',
                                   'For the ClickUp-to-HubSpot route, activate the Automations ClickApp as a '
                                   'Workspace owner or admin, then from a List, Folder or Space click the '
                                   'robot icon and choose Add Automation.',
                                   'Select a HubSpot trigger or action, configure the trigger, conditions '
                                   'and actions, connect the HubSpot account, and click Create. Link records '
                                   'deliberately so later changes update the linked item instead of creating '
                                   'duplicates.'],
                         'setup_checked': 'Dec 20, 2026',
                         'setup_src': ('ClickUp help',
                                       'https://help.clickup.com/hc/en-us/articles/7925934313111-HubSpot-integration'),
                         'sources': [('ClickUp help: HubSpot integration',
                                      'https://help.clickup.com/hc/en-us/articles/7925934313111-HubSpot-integration'),
                                     ('ClickUp help: Automations feature availability and limits',
                                      'https://help.clickup.com/hc/en-us/articles/23477062949911-Automations-feature-availability-and-limits')],
                         'top': True},
 'hubspot-and-notion': {'answer': 'Yes — HubSpot builds a Notion data-sync app. It links a Notion database '
                                  'to a HubSpot object and can sync two-way (HubSpot ↔ Notion) or one-way in '
                                  "either direction. The catch is the plan gate: HubSpot's Marketplace "
                                  'listing states that activating a sync with Notion requires Data Hub '
                                  'Starter, and that the app requires a paid Data Hub Starter subscription. '
                                  'So this is not a free-tier connection, even though HubSpot data sync '
                                  'generally exists on free tools for other apps. The listing also requires '
                                  'a Notion subscription, without naming a tier.',
                        'article_checked': '2026-12-20',
                        'checked': 'Dec 20, 2026',
                        'how': 'The listing names HubSpot contacts, companies, deals, tickets, calls, '
                               'orders, tasks, invoices, notes, products and custom objects against records '
                               'in a Notion database. Existing records sync when the sync is turned on, then '
                               'updates sync as they happen; HubSpot checks for changes every five minutes '
                               'on its side. Matching uses identifiers such as email for contacts and name '
                               'or domain for companies. This syncs database rows and properties; whether '
                               'Notion page body content syncs was not verified from the listing, so do not '
                               'count on page notes moving across.',
                        'limits': 'Custom field mappings need Data Hub Starter or above — without it you '
                                  'cannot change the mappings. Duplicates and non-unique names can mis-match '
                                  'records, because matching leans on identifiers like email, name and '
                                  'domain. Filters only limit the initial sync; once a record has synced, it '
                                  'keeps syncing. The Notion-side gate is also unclear: the listing requires '
                                  'a Notion subscription but does not say whether Notion Free works, so the '
                                  'Plus plan modelled here is a modelling choice, not a vendor-confirmed '
                                  'minimum.',
                        'note': 'This page models HubSpot Starter with Notion Plus: $320/mo for 10 seats '
                                '($200 + $120), with no connector fee. Treat the HubSpot line as unverified: '
                                "the required product is Data Hub Starter specifically, and HubSpot's own "
                                'pricing pages have shown that SKU at figures other than the $20/seat '
                                'modelled here, so the $200 HubSpot line and the $200 incremental cost need '
                                're-verification against Data Hub Starter before relying on them. Notion '
                                'Plus at $12/seat monthly checks out.',
                        'setup': ['Confirm you are a Super Admin or have App Marketplace permissions in '
                                  'HubSpot, and that the account has Data Hub Starter.',
                                  'In HubSpot, click the Marketplace icon in the top navigation, select '
                                  'HubSpot Marketplace, search for Notion, and click Install.',
                                  'In the dialog, click Next, log in to Notion, review the requested access '
                                  'permissions, and click Allow.',
                                  'Go to Settings → Integrations → Connected Apps, open the app, and click '
                                  'Set up your sync.',
                                  'Select the Notion database; HubSpot automatically recommends a HubSpot '
                                  'object for spreadsheet-style apps including Notion. Review or change the '
                                  'recommended object.',
                                  'Choose the sync direction (bi-directional, only to HubSpot, or only to '
                                  'Notion), review field mappings, set filters and conflict rules, and turn '
                                  'the sync on.'],
                        'setup_checked': 'Dec 20, 2026',
                        'setup_src': ('HubSpot',
                                      'https://knowledge.hubspot.com/integrations/connect-and-use-hubspot-data-sync'),
                        'sources': [('HubSpot Marketplace: Notion data sync',
                                     'https://ecosystem.hubspot.com/marketplace/listing/notion-data-sync'),
                                    ('HubSpot: Connect and use HubSpot data sync',
                                     'https://knowledge.hubspot.com/integrations/connect-and-use-hubspot-data-sync'),
                                    ('HubSpot: Data Hub pricing', 'https://www.hubspot.com/pricing/data')],
                        'top': True},
 'hubspot-and-pipedrive': {'answer': 'There is no native two-way sync app between HubSpot and Pipedrive. For '
                                     'running both CRMs side by side, use middleware such as Make or Zapier: '
                                     'each scenario or Zap watches one CRM and writes to the other, so '
                                     'two-way coverage means building two automations, one per direction. '
                                     'Separately, HubSpot Smart Transfer can move Pipedrive data into '
                                     'HubSpot one-way for a migration. That distinction matters: Smart '
                                     'Transfer suits a one-time move, while middleware is the route modelled '
                                     'here for keeping both CRMs in use at the same time, with contacts and '
                                     'deals flowing between them.',
                           'article_checked': '2026-12-20',
                           'checked': 'Dec 20, 2026',
                           'how': 'On the middleware route, whatever you map moves, typically contacts and '
                                  'people, deals, and organizations and companies, trigger by trigger, and '
                                  'the bill grows with operations. Smart Transfer is different: it runs '
                                  'one-way from Pipedrive to HubSpot, mapping People to Contacts, Deals to '
                                  'Deals, Organizations to Companies, Products to Products, and activities '
                                  'to calls, emails, meetings and notes. Its background sync keeps '
                                  'transferred records updated only until cleanup turns it off, so it is a '
                                  'migration tool, not permanent coexistence between the two CRMs.',
                           'limits': 'Logged emails do not sync through Smart Transfer, and attachments, '
                                     'deal participants, line items and organization relationships move only '
                                     'in a one-time post-sync transfer that does not stay up to date. '
                                     'Syncing Pipedrive activities and custom property values through Smart '
                                     'Transfer requires a HubSpot Data Hub subscription; without it, custom '
                                     'properties are created but their values do not sync. On the middleware '
                                     'route, dedupe, stage mapping and conflict handling are yours to '
                                     "design, and Pipedrive's API and webhooks are open on every plan "
                                     'including Lite.',
                           'note': 'This page models HubSpot Free with Pipedrive Lite plus Make Core: '
                                   '$150.59/mo for 10 seats, where the $10.59/mo Make line is the whole '
                                   'hidden cost. One caution on the total: the $14/seat Lite price modelled '
                                   'here is the annual-billing rate, while monthly billing has been read at '
                                   '$24/seat, which would put the total near $250.59/mo. That price basis '
                                   "was not re-verified on Pipedrive's own page, so the modelled total is "
                                   'kept and flagged rather than repriced.',
                           'setup': ['Modelled Make click-path, not re-verified fresh on Dec 20, 2026: in '
                                     'Make, create a scenario and add a Pipedrive CRM trigger module, for '
                                     'example Watch Deals, then connect Pipedrive by choosing Create a '
                                     'connection, saving, and signing in.',
                                     'Add a HubSpot CRM action module and connect HubSpot the same way. A '
                                     'HubSpot Super Admin must pre-approve the Make app first.',
                                     'Map the action fields from the trigger output, click Run once to test, '
                                     'then switch the scenario on. The default schedule is every 15 minutes. '
                                     'Build a second, mirrored scenario for the reverse direction.',
                                     'For a one-time migration instead, use HubSpot Smart Transfer: as a '
                                     'HubSpot Super Admin, go to Data Management, then Data Integration, '
                                     'then Transfer data, search for Pipedrive, and click Transfer.',
                                     'Audit the Pipedrive data, configure the object and property mappings, '
                                     'then start the sync.',
                                     'Optionally run the one-time post-sync transfer for attachments, deal '
                                     'participants, line items and organization relationships, knowing those '
                                     'items will not stay up to date afterwards.'],
                           'setup_checked': 'Dec 20, 2026',
                           'setup_src': ('Make (modelled click-path)', 'https://apps.make.com/pipedrive'),
                           'sources': [('HubSpot Knowledge Base: Transfer data from other apps using HubSpot '
                                        'Smart Transfer',
                                        'https://knowledge.hubspot.com/integrations/transfer-data-from-other-apps-using-hubspot-smart-transfer'),
                                       ('HubSpot Knowledge Base: Supported apps for HubSpot Smart Transfer',
                                        'https://knowledge.hubspot.com/integrations/supported-apps-for-hubspot-smart-transfer'),
                                       ('Make: Pipedrive', 'https://apps.make.com/pipedrive')],
                           'top': True},
 'intercom-and-activecampaign': {'answer': 'No, there is no native Intercom–ActiveCampaign app. '
                                           "ActiveCampaign's app listing describes one automation — create "
                                           'or update an ActiveCampaign contact when a new email address is '
                                           "added to a lead in Intercom — and ActiveCampaign's own "
                                           'comparison content says that runs through Zapier. This page '
                                           'models the same job in Make instead, because Make Core is '
                                           'cheaper than Zapier Professional: an Intercom Watch Events '
                                           'trigger feeding an ActiveCampaign Create or Update a Contact '
                                           'action. Either way it is one-way per automation, Intercom event '
                                           'in and ActiveCampaign contact out, with nothing flowing back '
                                           'unless you build a second automation.',
                                 'article_checked': '2026-12-20',
                                 'checked': 'Dec 20, 2026',
                                 'how': "Only what you map moves, typically the lead's email and name, with "
                                        'email as the required match key for creating or updating the '
                                        'contact. No conversations, tags or company data move unless you add '
                                        'modules for them, and nothing flows back from ActiveCampaign to '
                                        'Intercom without a second scenario. Watch Events is a webhook '
                                        'trigger, so the scenario runs when Intercom sends the event rather '
                                        'than on a polling interval; add a filter so it only runs when an '
                                        'email address is present. Matching and duplicate handling are your '
                                        "scenario's responsibility, not a maintained sync's.",
                                 'limits': "ActiveCampaign's listing names no plan gate in the text readable "
                                           'on Dec 20, 2026, so the older claim that this is included on '
                                           'every ActiveCampaign plan is unverified and is no longer stated '
                                           "here; this page models ActiveCampaign Starter because Make's "
                                           'ActiveCampaign app needs a paid account, and Intercom Essential '
                                           'as the cheapest paid workspace. Exact Make connection button '
                                           'labels were also unverified in this pass. Connector usage bills '
                                           'by operations, so high lead volume can push you above the '
                                           'modelled Make Core tier.',
                                 'note': 'This page models Intercom Essential ($290 for 10 seats) plus '
                                         'ActiveCampaign Starter ($15) plus Make Core ($10.59): $315.59/mo, '
                                         'an incremental $10.59; the Zapier Professional route would be '
                                         '$334.99/mo. Billing basis conflicts with the page label: Starter '
                                         '$15 is an annual-billing rate (monthly billing $19), and Dec 2026 '
                                         "readings conflict on whether Intercom's $29/seat is the monthly or "
                                         'the annual-billing list price, so treat $315.59 as the modelled '
                                         'total, not a confirmed month-to-month price. Fin AI outcome fees '
                                         'are excluded.',
                                 'setup': ['In Make, create a scenario and add the Intercom Watch Events '
                                           'trigger, which Make lists as receiving notifications for all '
                                           'events.',
                                           'Create the Intercom connection, name it, save, and authorise on '
                                           'intercom.com when redirected; if the module shows an instant or '
                                           'webhook tag, create the webhook first. Exact button labels were '
                                           "unverified against Make's app guide in this pass.",
                                           'Add an ActiveCampaign Create or Update a Contact module and '
                                           'connect it with your ActiveCampaign API key and the account name '
                                           'from your API URL (Settings, then Developer, in ActiveCampaign).',
                                           "Map the Intercom lead's email (the required match key) and name "
                                           'into the contact fields, and add a filter so the scenario only '
                                           'runs when an email address is present.',
                                           'Run once to test with a real lead, check the contact in '
                                           'ActiveCampaign, then switch the scenario on. It fires from the '
                                           'Intercom webhook event; there is no 15-minute polling interval '
                                           'to set on this trigger.'],
                                 'setup_checked': 'Dec 20, 2026',
                                 'setup_src': ('Make', 'https://apps.make.com/intercom'),
                                 'sources': [('ActiveCampaign: Intercom integration',
                                              'https://www.activecampaign.com/apps/intercom-integration'),
                                             ('ActiveCampaign: best customer service software (Zapier route)',
                                              'https://www.activecampaign.com/blog/best-customer-service-software'),
                                             ('Make: Intercom integration',
                                              'https://www.make.com/integrations/intercom'),
                                             ('Make: ActiveCampaign app',
                                              'https://apps.make.com/activecampaign')],
                                 'top': True},
 'intercom-and-mailchimp': {'answer': 'Yes, but it is two separate Intercom-built apps doing two different '
                                      'jobs, not one sync. Mailchimp Subscribe captures new subscribers from '
                                      'the Messenger home or inside a conversation into a chosen Mailchimp '
                                      "list and shows existing subscribers' status in the inbox. Mailchimp "
                                      'Sync keeps unsubscribe status matched in both tools through a '
                                      'Mailchimp webhook. Install one or both depending on the job you need '
                                      'done; neither app continuously syncs Intercom user attributes into '
                                      'Mailchimp, so do not expect profile fields, tags or engagement data '
                                      'to stay matched between the two tools after sign-up.',
                            'article_checked': '2026-12-20',
                            'checked': 'Dec 20, 2026',
                            'how': 'Subscribe sends new email sign-ups into the chosen Mailchimp list, shows '
                                   'subscription status in the inbox (the app-store listing adds rating, '
                                   'open and click rates, sign-up and opt-in dates and tags, though '
                                   'field-level detail in the help article is partly unverified), and lets '
                                   'agents unsubscribe people from the inbox. Sync matches unsubscribes in '
                                   'both directions, but only for people who exist in both tools — it '
                                   'creates no Mailchimp record for someone not already there. A third app, '
                                   'Mailchimp Import, does one-off contact imports into Intercom and is not '
                                   'modelled here.',
                            'limits': 'Subscribe explicitly needs a Mailchimp account and any paid Intercom '
                                      'plan; no Mailchimp plan gate is stated in either help article, so '
                                      "Mailchimp Free is this page's model. That model is unverified for the "
                                      'Sync half: setup instructs creating a list webhook in Mailchimp, and '
                                      'whether the Free plan permits list webhooks was not confirmed — if it '
                                      'does not, Free is the wrong minimum for Sync. A list with required '
                                      'merge fields cannot be used with Subscribe until those fields are '
                                      'made optional, and Mailchimp Free is contact-capped.',
                            'note': 'This page models Intercom Essential ($290 for 10 seats) plus Mailchimp '
                                    'Free ($0): $290/mo, incremental $0, no connector fee. Two disclosures: '
                                    "Dec 2026 readings conflict on whether Intercom's $29/seat is the "
                                    'monthly or annual-billing list price, so $290 is a modelled total '
                                    'rather than a confirmed month-to-month price; and Mailchimp Free is '
                                    'contact-capped and unverified for the Sync webhook, so real lists — and '
                                    'possibly Sync itself — will pay Mailchimp separately. The Free '
                                    'requirement is kept until that is verified.',
                            'setup': ["For Subscribe: in Intercom's App Store (or Messenger settings, then "
                                      'Customize Home with apps), search Mailchimp Subscribe, select it, and '
                                      'click Install now.',
                                      'Click Connect, log in to Mailchimp if prompted, and Allow access.',
                                      'Select the Mailchimp list to sync, then write the card title, '
                                      'description, confirmation message and optional reward. A list with '
                                      'required merge fields must have those fields made optional first.',
                                      'Save and set it live so the card appears on the Messenger home; to '
                                      'send it inside chats, pin it via Inbox, then Edit apps.',
                                      'For Sync: install Mailchimp Sync, click Sync your subscribers, and '
                                      'choose the list.',
                                      "Follow the link to that list's webhook settings in Mailchimp, click "
                                      "Create new webhook, paste the Callback URL from Intercom's setup "
                                      'screen, save, and return to Intercom.'],
                            'setup_checked': 'Dec 20, 2026',
                            'setup_src': ('Intercom help',
                                          'https://www.intercom.com/help/en/articles/1829462-mailchimp-subscribe-app-capture-new-subscribers'),
                            'sources': [('Intercom help: Mailchimp Subscribe app',
                                         'https://www.intercom.com/help/en/articles/1829462-mailchimp-subscribe-app-capture-new-subscribers'),
                                        ('Intercom help: Sync unsubscribed users with the Mailchimp app',
                                         'https://www.intercom.com/help/en/articles/255-sync-unsubscribed-users-with-the-mailchimp-app'),
                                        ('Mailchimp pricing', 'https://mailchimp.com/pricing/')],
                            'top': True},
 'mailchimp-and-airtable': {'answer': 'There is no native Airtable–Mailchimp sync from either vendor. The '
                                      'usual route is middleware: a Make scenario watches an Airtable table '
                                      'and adds or updates Mailchimp subscribers from its records, mapping '
                                      "the email address and any merge fields you choose. Mailchimp's "
                                      'directory also lists dedicated third-party sync apps such as Syncgrip '
                                      'and Unito. Each Make scenario runs one way, so keeping both tools in '
                                      'step in both directions means building a second scenario or paying '
                                      "for a sync app instead. The binding constraint is Airtable's API "
                                      'quota, explained below — that quota, not a vendor plan gate, is what '
                                      'drives the modelled cost on this page.',
                            'article_checked': '2026-12-20',
                            'checked': 'Dec 20, 2026',
                            'how': 'Only the fields you map move, in the direction you build: a new or '
                                   'edited Airtable record, picked up via a Created Time or Last Modified '
                                   'Time field, becomes a Mailchimp subscriber add or update. Unsubscribes '
                                   'and engagement do not flow back to Airtable without a second automation. '
                                   'Add a filter so only opted-in contacts with a non-empty email sync, and '
                                   'grant the Airtable connection access only to the bases the scenario '
                                   "needs. Deduplication beyond Mailchimp's subscriber matching is yours to "
                                   'design.',
                            'limits': "Airtable's API quota binds first: Free allows 1,000 API calls a month "
                                      'per workspace, Team 100,000, and third-party integrations consume the '
                                      'same quota. A scenario checking every 15 minutes runs about 2,880 '
                                      'checks a month before doing any work — already over the Free quota if '
                                      'each check costs at least one call, and about 2,880 Make credits. '
                                      'Slower schedules or lower volume change that maths. On the Mailchimp '
                                      'side, Free caps the audience at 250 contacts; Essentials starts at '
                                      '$13/mo and rises with contact count.',
                            'note': 'This page models Mailchimp Essentials at $13/mo plus Airtable Team at '
                                    '$240/mo for 10 seats plus Make Core at $10.59/mo, a $263.59/mo total, '
                                    'with the same figure as incremental cost. Two assumptions sit inside '
                                    'it: no vendor page confirms Essentials is required — Mailchimp lists '
                                    'integrations as included on Free, whose real limit is the 250-contact '
                                    'cap — and Team is priced for 10 billable collaborators, which a '
                                    '10-person team may not need.',
                            'setup': ['In Make, create a scenario and add the Airtable Watch Records '
                                      'trigger. Choose the base and table, then the trigger field: Created '
                                      'Time for new records only, or a Last Modified Time field to include '
                                      'edits — the table must have one of these fields.',
                                      'Connect Airtable: choose the Airtable OAuth connection type, save, '
                                      'then add the base and click Grant access — grant only the bases the '
                                      'scenario needs.',
                                      'Add the Mailchimp Add/Update a Subscriber module, which adds an email '
                                      'address to a subscriber list. Connect Mailchimp via Create a '
                                      'connection and sign in.',
                                      'Map the subscriber email (required) and any merge fields (name, '
                                      'company, tags) from the Airtable record. Add a filter so only '
                                      'opted-in contacts with a non-empty email sync.',
                                      'Click Run once to test, then switch the scenario ON. It checks every '
                                      '15 minutes by default; lengthen the interval if volume is low.'],
                            'setup_checked': 'Dec 20, 2026',
                            'setup_src': ('Make', 'https://www.make.com/integrations/airtable/mailchimp'),
                            'sources': [('Make: Airtable and Mailchimp integration',
                                         'https://www.make.com/integrations/airtable/mailchimp'),
                                        ('Airtable: Managing API call limits',
                                         'https://support.airtable.com/articles/7735693959-managing-api-call-limits-in-airtable')],
                            'top': True},
 'pipedrive-and-intercom': {'answer': "Yes. Intercom's own Pipedrive app lets you create a Pipedrive deal "
                                      "from a lead's or user's profile while you chat, view deal details in "
                                      'the Intercom inbox, and sync later conversations into Pipedrive. It '
                                      "is free on Pipedrive's Marketplace (price $0) and can be installed "
                                      'from either the Intercom App Store or the Pipedrive Marketplace. It '
                                      'is not a true two-way sync, though: writes go from Intercom to '
                                      'Pipedrive, and what comes back is display-only deal information in '
                                      'the inbox, not Pipedrive edits updating Intercom records or keeping '
                                      "the two tools' fields continuously matched in both directions.",
                            'article_checked': '2026-12-20',
                            'checked': 'Dec 20, 2026',
                            'how': "Deal creation sends the lead's name and email only, always into the "
                                   'first stage of your default pipeline — there is no pipeline or stage '
                                   'picker and no deal value — and if the lead is not yet a Pipedrive '
                                   'person, one is created. Conversations sync only if the Intercom user '
                                   'exists in Pipedrive with a matching email, and only conversations after '
                                   'connection, with no backfill; a deal is not required for conversation '
                                   "sync. Hovering the lead's Pipedrive profile in the inbox shows the deal "
                                   'name, stage and status.',
                            'limits': 'The External profiles add-on must be added to the Inbox before the '
                                      "Create Deal button appears. Neither Intercom's article nor the "
                                      'Marketplace listing names a plan gate, so Pipedrive Lite and Intercom '
                                      'Essential here are cheapest-plan assumptions, not vendor-stated '
                                      'requirements. One point is unverified: whether conversations after a '
                                      'deal is created attach to that deal or only to the person — '
                                      "Intercom's help points to the Deal or Person activity feed, but its "
                                      'detailed sync table was not readable, so this page does not promise '
                                      'deal-level attachment.',
                            'note': 'This page models Pipedrive Lite ($140 for 10 seats) plus Intercom '
                                    'Essential ($290 for 10 seats): $430/mo, incremental $0, no middleware, '
                                    'and the app itself is $0. Billing basis conflicts with the page label: '
                                    'Lite $14/seat is an annual-billing rate (monthly billing $24/seat, '
                                    'which alone would add $100/mo), and Dec 2026 readings conflict on '
                                    "whether Intercom's $29/seat is monthly or annual-billing list, so $430 "
                                    'is an annual-billing-style modelled total, not a confirmed '
                                    'month-to-month price.',
                            'setup': ['In Intercom, go to the App Store, click the Pipedrive app, then '
                                      "Install now. Alternatively install from Pipedrive's Marketplace: "
                                      'click install now and authorise access.',
                                      'Connect and authorise your Pipedrive account when asked.',
                                      'Add the External profiles add-on to the Inbox — this is required '
                                      'before the Create Deal button appears.',
                                      'Open a lead or user profile and click Create Deal. The deal lands in '
                                      'the first stage of your default pipeline; if the lead is not yet a '
                                      'Pipedrive person, one is created.',
                                      "Hover the lead's Pipedrive profile in the inbox to see deal name, "
                                      'stage and status, and check the Deal or Person activity feed in '
                                      'Pipedrive for synced conversation transcripts.'],
                            'setup_checked': 'Dec 20, 2026',
                            'setup_src': ('Intercom help',
                                          'https://www.intercom.com/help/en/articles/2535853-pipedrive-app'),
                            'sources': [('Intercom help: Pipedrive app',
                                         'https://www.intercom.com/help/en/articles/2535853-pipedrive-app'),
                                        ('Pipedrive Marketplace: Intercom',
                                         'https://www.pipedrive.com/marketplace/app/intercom/dc268663d92c527d'),
                                        ('Pipedrive pricing', 'https://www.pipedrive.com/pricing')],
                            'top': True},
 'pipedrive-and-salesforce': {'answer': 'No native integration: neither Pipedrive nor Salesforce builds a '
                                        'connector for the other. Make, or a similar middleware tool, '
                                        'bridges both APIs — for example, a new Pipedrive deal or person '
                                        'creates a Salesforce lead, contact or opportunity. Each scenario '
                                        'runs one way, so keeping both CRMs in step needs one scenario per '
                                        'direction, plus your own deduplication and stage mapping. The '
                                        'expensive part is not Make; it is Salesforce API access, which the '
                                        'modelled Salesforce tier only gets through a paid add-on that is '
                                        'easy to miss when comparing the two CRMs.',
                              'article_checked': '2026-12-20',
                              'checked': 'Dec 20, 2026',
                              'how': 'Whatever you map moves: persons and contacts, organizations and '
                                     'accounts, deals and opportunities, leads and activities can all be '
                                     'carried across by a scenario. There is no automatic two-way sync, '
                                     'conflict resolution or stage mapping — you design the trigger, the '
                                     'action, the field mapping and the search step that updates an existing '
                                     'record instead of duplicating it. Pipedrive API rate limits rise with '
                                     'plan, and Make usage billing grows with volume, so a busy two-CRM '
                                     'setup costs more than the base Make plan.',
                              'limits': 'Salesforce API access is the hard gate: the modelled Professional '
                                        'tier needs the paid Web Services API add-on, and without API access '
                                        'the Make connection cannot work at all. Salesforce Change Data '
                                        'Capture is not on Professional, so change detection runs through '
                                        'the REST API and polling. Plan naming has also moved: Salesforce '
                                        'now headlines this tier as Pro Suite, and which of the renamed '
                                        'tiers include API access by default is unverified, so check your '
                                        'edition before building scenarios around it.',
                              'note': 'This page models Pipedrive Lite with Salesforce Professional through '
                                      'Make Core: $1,400.59/mo for 10 seats. The real hidden cost is the '
                                      'Salesforce API add-on, $25/user/mo or $250/mo at 10 users, buried '
                                      'inside the $1,250 Salesforce line — the $10.59 incremental figure is '
                                      'only Make. Billing bases are mixed: Pipedrive Lite at $14/seat and '
                                      'Salesforce at $100/user are annual-billing prices, not monthly, and '
                                      'Salesforce now calls the tier Pro Suite.',
                              'setup': ['Confirm Salesforce API access first: higher editions include it, '
                                        'while the Professional tier needs the paid Web Services API add-on. '
                                        'Without API access the Make connection cannot work.',
                                        'In Make, create a scenario and add a Salesforce module; click '
                                        'Create a connection, choose the connection type, indicate '
                                        'production or sandbox, save, and authorize. This Make click-path is '
                                        'modelled from the integration listing rather than verified step by '
                                        'step.',
                                        'Add a Pipedrive CRM module and connect Pipedrive the same way, by '
                                        'OAuth or API token.',
                                        'Pick the trigger in the source CRM, for example a new or updated '
                                        'Pipedrive deal, and the action in the other CRM, then map fields '
                                        'and add a search step so existing records update instead of '
                                        'duplicating.',
                                        'Test with Run once, check the record in the destination CRM, then '
                                        'activate. Repeat mirrored for the reverse direction if you need '
                                        'both ways.'],
                              'setup_checked': 'Dec 20, 2026',
                              'setup_src': ('Make', 'https://www.make.com/integrations/salesforce/pipedrive'),
                              'sources': [('Make: Salesforce and Pipedrive integration',
                                           'https://www.make.com/integrations/salesforce/pipedrive'),
                                          ('Salesforce: Sales Cloud pricing',
                                           'https://www.salesforce.com/sales/cloud/?bc=SOC&d=cta-body-promo-8')],
                              'top': True},
 'salesforce-and-calendly': {'answer': 'Yes. Calendly builds a native Salesforce package. As invitees book, '
                                       'cancel or reschedule, it creates and updates Salesforce records, '
                                       'leads and events by default, or any object if you customize it. It '
                                       "also stores routing-form responses and sends each user's Calendly "
                                       'links to their Salesforce user for email merge fields. The gates are '
                                       'the catch: it needs Calendly Teams or higher and Salesforce '
                                       'Enterprise edition or higher, so both tools force an upgrade before '
                                       'the native route works at all, which is why this pair carries one of '
                                       'the larger hidden costs on the site.',
                             'article_checked': '2026-12-20',
                             'checked': 'Dec 20, 2026',
                             'how': 'Data flows one way, Calendly to Salesforce. Upcoming events appear in '
                                    "the record's open activities, canceled and rescheduled events are "
                                    'tracked per invitee, and the activity is reportable inside Salesforce. '
                                    "Routing-form responses are stored with the record, and each user's "
                                    'Calendly links are sent to their Salesforce user so they can be used as '
                                    'email merge fields. Nothing flows back from Salesforce to Calendly '
                                    'through this package; Salesforce-side edits do not change bookings, '
                                    'event types or availability in Calendly at all.',
                             'limits': 'Routing by Salesforce lookup or assignment, for example routing a '
                                       'booking to the record owner, is Calendly Enterprise only, so Teams '
                                       'buyers expecting owner routing will not get it. Install errors '
                                       'typically mean a Group or Professional Salesforce edition, because '
                                       'the web service API the package needs requires Enterprise or higher. '
                                       'Calendly cannot connect a sandbox and production at the same time, '
                                       'although a sandbox test install is supported first. A dedicated '
                                       'Salesforce integration user is recommended for the connection.',
                             'note': 'This page models Salesforce Enterprise with Calendly Teams: $2,150/mo '
                                     'for 10 seats, with no connector fee, and a $900/mo hidden cost from '
                                     'the forced double upgrade. The cheaper Make alternative on this page '
                                     'assumes Calendly Standard, because the free plan was treated as having '
                                     "no webhooks. Calendly's developer docs now say webhooks and the "
                                     "Scheduling API are on all plans including Free, but whether Make's "
                                     'Calendly triggers work on Free is unverified, so that alternative is '
                                     'not repriced here.',
                             'setup': ['Confirm the prerequisites: Salesforce Enterprise edition or higher, '
                                       'Salesforce Admin access, and Calendly Teams or Enterprise with owner '
                                       'or admin permissions. A dedicated Salesforce integration user is '
                                       'recommended, and a sandbox test install is supported first.',
                                       'In Calendly, go to Automations, then Integrations & apps, and under '
                                       'Sales and CRM select Salesforce, then Connect Salesforce, and log in '
                                       'with your Salesforce credentials.',
                                       'On the Salesforce Integrations page in Calendly, select Install the '
                                       'Calendly package, choose Install for All Users, and click Install.',
                                       'Grant third-party access by choosing Yes, then Continue, and click '
                                       'Done when the installation completes.',
                                       'Return to Calendly and select Refresh to complete the connection.',
                                       "Complete Calendly's package v2 post-install steps, then customize "
                                       'the default behavior as needed, for example which Salesforce objects '
                                       'bookings create or update.'],
                             'setup_checked': 'Dec 20, 2026',
                             'setup_src': ('Calendly Help',
                                           'https://calendly.com/help/how-to-integrate-calendly-with-salesforce'),
                             'sources': [('Calendly Help: How to integrate Calendly with Salesforce',
                                          'https://calendly.com/help/how-to-integrate-calendly-with-salesforce'),
                                         ('Calendly Help: How to install and test the Calendly package in '
                                          'your Salesforce sandbox',
                                          'https://calendly.com/help/how-to-install-and-test-the-calendly-package-in-your-salesforce-sandbox')],
                             'top': True},
 'salesforce-and-stripe': {'answer': "Yes. Stripe's own app for Salesforce Platform, installed from "
                                     'AppExchange, connects the two natively. It is an integration builder, '
                                     'not a fixed sync: Stripe Billing data such as customers, invoices, '
                                     'subscriptions, charges, products, prices and payment methods can sync '
                                     'into Salesforce custom objects in real time via webhooks or on a '
                                     'schedule, and Salesforce Flow or Apex can call Stripe actions, for '
                                     'example creating a subscription when an Order activates. Installing '
                                     'the package alone syncs nothing; you still have to configure what '
                                     'flows, in which direction, and on what trigger, before any billing '
                                     'data moves between the two systems.',
                           'article_checked': '2026-12-20',
                           'checked': 'Dec 20, 2026',
                           'how': 'Billing Sync runs one way, Stripe to Salesforce, creating and updating '
                                  'records. Default mappings include Account to Customer, PricebookEntry to '
                                  'Price, and Contract or Order to Subscription or Schedule; mappings are '
                                  'extendable, custom-field mapping is currently Invoice-only, and scheduled '
                                  'sync is all objects or none. The reverse direction, Salesforce to Stripe, '
                                  'happens only through flows or templates you build or extend, such as '
                                  'opportunity, quote or order to subscription. So the pair is two-way '
                                  'capable, but the out-of-the-box billing sync itself is one-way.',
                           'limits': 'Include the idempotency key in your flows, or Salesforce-initiated '
                                     'transactions can be processed twice. Configure each org separately, '
                                     'and do not clone connections from production into sandboxes; test and '
                                     'production are separate installs. Stripe says the app works best on '
                                     'core clouds such as Sales, Revenue, Service, Commerce and Experience. '
                                     "Stripe's docs state no minimum Salesforce edition, and whether the "
                                     'package installs and runs fully on Professional, which has no general '
                                     'Apex or API access, is unverified from vendor sources.',
                           'note': 'This page models Salesforce Professional, including the $25/user/mo Web '
                                   'Services API add-on, with Stripe Standard: $1,250/mo for 10 seats, with '
                                   'no connector fee and no monthly Stripe plan fee. The incremental cost '
                                   'shows $0 only because Professional plus the add-on is treated as the '
                                   'cheapest API plan; the jump from Starter is still real. Whether '
                                   "Professional is actually sufficient for Stripe's package is unverified, "
                                   'so treat the total as modelled until the edition requirement is '
                                   'confirmed.',
                           'setup': ['Enable Lightning Web Security in Salesforce under Setup, then Session '
                                     'Management, then Session Settings. Note that test and production are '
                                     'separate installs.',
                                     'Open the AppExchange listing, log in to the target org, click '
                                     "Continue, choose Install for Admins Only, which is Stripe's "
                                     'recommendation, tick Approve Third-Party Access, and click Continue.',
                                     'Go to App Launcher, then Stripe for Salesforce Platform, then Get '
                                     'Started, then Authorise, then Allow in the new window, then Next.',
                                     'Enter your Stripe publishable key and restricted access key and click '
                                     'Add Account. OAuth was retired in version 1.17, so API keys are the '
                                     'only option.',
                                     'Pick the Stripe API version, shown as 2025-04-30 on current installs, '
                                     'click Install Package for the extension package, then Finish.',
                                     'Configure what actually syncs: in Account Management, either subscribe '
                                     'to events under All Webhook Events for Flow or Apex logic, or open the '
                                     "account's More tab, choose Stripe Billing Sync, pick Real Time or "
                                     'Scheduled Recurring, toggle it on, and select the objects.'],
                           'setup_checked': 'Dec 20, 2026',
                           'setup_src': ('Stripe docs',
                                         'https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/installation-guide?locale=en-GB'),
                           'sources': [('Stripe docs: Stripe app for Salesforce installation guide',
                                        'https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/installation-guide?locale=en-GB'),
                                       ('Stripe docs: Stripe app for Salesforce configuration',
                                        'https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/configuration?locale=en-GB'),
                                       ('Stripe docs: Stripe app for Salesforce overview',
                                        'https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/overview?locale=en-GB')],
                           'top': True},
 'stripe-and-mailchimp': {'answer': "Mailchimp's Stripe connection runs through Data Mapper for Mailchimp, a "
                                    'paid third-party app installed from the Stripe App Marketplace; there '
                                    'is no free native connector. It syncs Stripe customers into a Mailchimp '
                                    'audience you choose, one way, from Stripe to Mailchimp. The entry '
                                    'Starter plan at $15/mo covers customers plus charge, invoice and quote '
                                    'event tagging. Syncing purchase data, for purchase-based segments and '
                                    'journeys, needs Data Mapper Pro at $30/mo, so the cheapest tier does '
                                    "not buy everything Mailchimp's help article describes. Nothing flows "
                                    'back into Stripe, so check the tier against your segment and journey '
                                    'needs before paying.',
                          'article_checked': '2026-12-20',
                          'checked': 'Dec 20, 2026',
                          'how': 'Starter syncs Stripe customers automatically into the chosen audience, '
                                 'applying the marketing permission you select — Double opt-in, '
                                 'Transactional (non-subscribed) or Subscribed — and tags or fires Mailchimp '
                                 'events on charges, invoices and quotes. Pro adds purchase sync into a '
                                 'Mailchimp store, purchase-history segmentation and journeys triggered by '
                                 'live purchase data; Ultimate adds fully customisable events and tags and '
                                 'Stripe Workflows actions. Purchase sync needs products created in Stripe '
                                 'and a Mailchimp store. Email is the required customer field; the rest are '
                                 'optional.',
                          'limits': "Mailchimp's Free plan caps the audience at 250 contacts and sending "
                                    'pauses beyond plan limits, so "works on Free" only holds for very small '
                                    'lists; larger audiences need a paid Mailchimp plan on top of Data '
                                    'Mapper. Data Mapper does not publish per-plan customer-sync volume '
                                    "limits, so how Starter caps volume is unverified. Mailchimp's help "
                                    'article says the integration syncs customers and orders with no plan '
                                    "caveat, while Data Mapper's pricing gates purchase sync to Pro — check "
                                    'which tier you need before paying.',
                          'note': 'This page models Stripe Standard at $0/mo plus Mailchimp Free at $0 plus '
                                  'Data Mapper Starter at $15/mo billed monthly, a $15/mo total that is also '
                                  'the incremental cost. That buys customer sync and event tagging, not '
                                  'purchase sync: Data Mapper Pro is $30/mo, or $25.50/mo billed annually, '
                                  "and Starter is $12.75/mo billed annually. Stripe's per-transaction fees "
                                  'are excluded, as is any paid Mailchimp plan once the audience passes 250 '
                                  'contacts.',
                          'setup': ['On the Stripe integration detail page in your Mailchimp account, click '
                                    'Connect.',
                                    'On the Data Mapper for Mailchimp page in the Stripe App Marketplace, '
                                    'click Install app, review the pop-up, click Install app again, then '
                                    'Continue.',
                                    'Click Sign in to Mailchimp, log in, review the connection details and '
                                    'click Allow. If you are new to Data Mapper, choose a plan and pay at '
                                    'this point, after a 30-day free trial.',
                                    'Select the Mailchimp audience to sync with, then the marketing '
                                    'permission to apply to synced customers — Double opt-in, Transactional '
                                    '(non-subscribed), or Subscribed — and click Next.',
                                    'To sync product and purchase data too, enter a nickname for your store '
                                    'and click Next; for customers only, click Skip.',
                                    'Select the customer fields to sync (email is required, the rest '
                                    'optional), click Next, review, and click Sync. Settings can be changed '
                                    'later from the Stripe dashboard or Mailchimp Integrations, then '
                                    'Manage.'],
                          'setup_checked': 'Dec 20, 2026',
                          'setup_src': ('Mailchimp help',
                                        'https://mailchimp.com/help/connect-disconnect-mailchimp-stripe'),
                          'sources': [('Mailchimp help: Connect or disconnect Mailchimp for Stripe',
                                       'https://mailchimp.com/help/connect-disconnect-mailchimp-stripe'),
                                      ('Data Mapper for Mailchimp: Pricing',
                                       'https://data-mapper-for-mailchimp.thisdot.co/pricing'),
                                      ('Stripe App Marketplace: Mailchimp',
                                       'https://marketplace.stripe.com/apps/mailchimp')],
                          'top': True},
 'stripe-and-slack': {'answer': 'Yes — Stripe builds its own app, Stripe Workflows for Slack, which posts '
                                'Slack notifications when events happen in Stripe, such as payments, new '
                                'subscriptions and disputes. It is one way, from Stripe to Slack, needs no '
                                "middleware, and works with Slack's Free plan. You connect the workspace "
                                'once, invite the Stripe bot to each channel that should receive '
                                'notifications, then add a Send Slack Notification action to a Stripe '
                                'workflow, choosing the channel and writing the message template for each '
                                'event type you care about. Different workflows can route to different '
                                'channels.',
                      'article_checked': '2026-12-20',
                      'checked': 'Dec 20, 2026',
                      'how': 'Notifications only: a Stripe workflow trigger, such as a payment succeeding, '
                             'runs the Send Slack Notification action and posts your templated message, with '
                             'event variables inserted and an optional link back to the Stripe Dashboard, to '
                             'the channel you picked. Nothing syncs back into Stripe, and the app can only '
                             'post to channels the Stripe bot has been invited to, so a new channel needs '
                             'its own invite. Mentions in templates need Slack member IDs, not display '
                             'names, and Stripe recommends testing in a sandbox first.',
                      'limits': "Slack's Free plan allows up to 10 app integrations and 90 days of message "
                                'history, so older payment alerts stop being searchable even though new ones '
                                'keep posting. Stripe Workflows includes 10,000 steps a month across the '
                                'account; beyond that, additional steps are billed per step, so a '
                                'high-volume notification setup is not free. Each workflow is configured '
                                'separately, so routing many event types to many channels means building and '
                                'maintaining many workflows, and channel invites must be repeated as '
                                'channels are created.',
                      'note': 'This page models Stripe Standard at $0/mo plus Slack Free at $0 with no '
                              'middleware, a $0/mo total and no incremental cost. That holds only within '
                              "Stripe Workflows' included allowance of 10,000 steps a month; Stripe's "
                              'pricing lists $0.018 per additional step, so high-volume setups pay usage '
                              "fees on top. Stripe's per-transaction processing fees are excluded from the "
                              'subscription total, as is any paid Slack plan bought for longer message '
                              'history.',
                      'setup': ['In the Stripe App Marketplace, open the Slack app page, select the Stripe '
                                'account from the dropdown, and click Install.',
                                "Open the app from Stripe's right sidebar, go to its settings page (Go to "
                                'Settings or View app settings), and click Add to Slack.',
                                'Select your Slack workspace, review the permissions (read basic channel '
                                'information, send messages), and click Allow.',
                                'In Slack, type /invite @Stripe in each channel that should receive '
                                'notifications. Back in the app settings, click Test next to a channel to '
                                'confirm delivery.',
                                'In Stripe, open Workflows (left menu, under Shortcuts or Products, then '
                                'More) and click Create workflow. Add your trigger, such as Payment intent '
                                'succeeded, and any conditions or data steps.',
                                'Click Add a step, then Add action, choose Send Slack Notification, pick the '
                                'channel, write the message template (the + button inserts event variables; '
                                'mentions need Slack IDs, not display names), decide whether to include a '
                                'Dashboard link, and click Publish. Test in a sandbox first.'],
                      'setup_checked': 'Dec 20, 2026',
                      'setup_src': ('Stripe docs',
                                    'https://docs.stripe.com/use-stripe-apps/stripe-workflows-slack'),
                      'sources': [('Stripe docs: Stripe Workflows for Slack',
                                   'https://docs.stripe.com/use-stripe-apps/stripe-workflows-slack'),
                                  ('Stripe App Marketplace: Slack Workflows',
                                   'https://marketplace.stripe.com/apps/slack-workflows'),
                                  ('Stripe: Pricing', 'https://stripe.com:80/pricing'),
                                  ('Slack: Pricing', 'https://slack.com/intl/en-in/pricing')],
                      'top': True},
 'xero-and-airtable': {'answer': "No native link exists. Airtable's sync integrations do not include Xero: "
                                 'standard sync sources are Box, Google Drive and Calendar, GitHub and Miro, '
                                 "and premium sources need Business or Enterprise Scale. Xero's App Store "
                                 'shows only third-party apps such as Data Fetcher. The practical route is '
                                 'middleware, for example a Make scenario that watches Xero invoices and '
                                 'creates or updates an Airtable record with the contact, amount, status and '
                                 'dates. Each scenario runs one way, so the reverse flow needs a second '
                                 'scenario, built and maintained separately, with its own field mapping and '
                                 'its own handling for duplicates and errors.',
                       'article_checked': '2026-12-20',
                       'checked': 'Dec 20, 2026',
                       'how': 'Only what you map moves, one trigger event in one tool running one action in '
                              'the other. A typical build watches Xero invoices and writes contact, amount, '
                              'status and dates into an Airtable table. To avoid duplicates when an invoice '
                              'updates, search for an existing record by Xero invoice ID and update it '
                              'instead of always creating a new one. The reverse direction, creating Xero '
                              'invoices from Airtable records, is a separate scenario with its own mapping, '
                              'dedupe and error handling, all of which you build and maintain yourself.',
                       'limits': 'Airtable Free caps at 1,000 records per base and 1,000 API calls per '
                                 'workspace per month, so a polling scenario plus per-invoice writes can '
                                 'exhaust the allowance quickly, and invoice history will hit the base cap. '
                                 'Xero Early caps at 20 invoices and 5 bills per month, and app-initiated '
                                 'invoices may count, so volume above that forces Growing at $59/mo '
                                 'regardless of the integration. Third-party Xero apps such as Data Fetcher '
                                 'are priced separately and are excluded from the total on this page.',
                       'note': 'This page models Xero Early with Airtable Free plus Make Core: $37.59/mo, '
                               'where Xero is priced per organization, not per seat, and the $10.59/mo Make '
                               'line is the only hidden cost. That holds only if Airtable Free truly works '
                               "with Make's record modules. Make's Airtable documentation has been quoted as "
                               'gating those modules to the Team plan and above, which would add $24 per '
                               'collaborator per month on monthly billing. That gate is unverified, so the '
                               'modelled total is kept and flagged.',
                       'setup': ['Modelled Make click-path, not re-verified fresh on Dec 20, 2026: in Make, '
                                 'create a scenario and add the Xero module Watch Invoices as the trigger.',
                                 'Connect Xero by choosing Create a connection, then Save, and sign in to '
                                 'Xero if prompted. If the module has an instant tag, click Create a webhook '
                                 'first.',
                                 'Add an Airtable create-record module and connect it: choose Add next to '
                                 'Connection type, then Airtable OAuth, then Save, then Add a base, pick the '
                                 'base, and choose Grant access.',
                                 'Pick the table and map the invoice fields into its columns. Search for an '
                                 'existing record by Xero invoice ID first, and update it when one exists, '
                                 'so updated invoices do not create duplicates.',
                                 'Click Run once to test with a real invoice, check the Airtable record, '
                                 'then switch the scenario on. The default schedule is every 15 minutes.'],
                       'setup_checked': 'Dec 20, 2026',
                       'setup_src': ('Make (modelled click-path)', 'https://apps.make.com/airtable'),
                       'sources': [('Airtable support: Airtable sync integrations overview',
                                    'https://support.airtable.com/articles/8169929594-Airtable-sync-integrations-overview'),
                                   ('Airtable support: Airtable plans overview',
                                    'https://support.airtable.com/articles/2277136852-airtable-plans-overview'),
                                   ('Make: Airtable', 'https://apps.make.com/airtable')],
                       'top': True},
 'xero-and-slack': {'answer': "There is no native Xero–Slack app from either vendor. Xero's App Store lists "
                              'third-party Slack apps such as Approveit, which handles approvals from Slack, '
                              'but the general-purpose route modelled here is middleware: a Make scenario '
                              'watches Xero — for example, for new or updated invoices — and posts a message '
                              'to a Slack channel with the contact, amount due, due date and status. Each '
                              'scenario runs one way, so sending anything back from Slack into Xero needs a '
                              "second scenario. Slack's Free plan is enough for the modelled route, subject "
                              'to its app and history limits below.',
                    'article_checked': '2026-12-20',
                    'checked': 'Dec 20, 2026',
                    'how': 'Only what you build moves: one Xero trigger event, such as an invoice being '
                           'created or updated, runs one Slack action, typically posting a templated message '
                           'to a channel you choose. You map the invoice fields into the message yourself, '
                           "and nothing syncs back into Xero automatically. Make's Slack guide notes, per "
                           "this site's earlier reading, that Slack Watch modules only work with user "
                           'connections, and a workspace owner can block apps that are not in the Slack '
                           'Marketplace — Make is not listed there, so an owner may need to allow the '
                           'connection first.',
                    'limits': "Slack's Free plan allows up to 10 app integrations and 90 days of message "
                              'history, so older invoice alerts stop being searchable. A scenario checking '
                              'every 15 minutes makes about 2,880 trigger checks a month, which exceeds '
                              "Make's free 1,000 credits and is why this page models paid Make Core; whether "
                              "an instant webhook trigger could fit Make Free is unverified. Make's own app "
                              'documentation could not be read afresh on Dec 20, 2026, so the module names '
                              "and click-paths in the setup steps rest on this site's Nov 12, 2026 reading.",
                    'note': 'This page models Xero Early at $27/mo plus Slack Free at $0 plus Make Core at '
                            '$10.59/mo, a total of $37.59/mo, with the $10.59 Make fee as the incremental '
                            "cost. Xero's pages confirm Early is usually $27/mo in USD, with a promotional "
                            'price currently shown; the list price is the basis used here. Third-party Xero '
                            'App Store apps such as Approveit are priced separately and are not in this '
                            'total.',
                    'setup': ['In Make, create a scenario and add the Xero Watch Invoices module as the '
                              'trigger.',
                              'Connect Xero: click Create a connection, save, and sign in to Xero, choosing '
                              'the organisation whose invoices you want to watch. If the module is tagged '
                              'instant, create the webhook first.',
                              'Add a Slack module that sends a message to a channel. Connect Slack via '
                              'Create a connection, choosing the Slack (user) or Slack (bot) connection type '
                              'if asked, then sign in.',
                              'Write the message template, mapping values from the Xero invoice: contact, '
                              'amount due, due date and status.',
                              'Click Run once to test with a real invoice, then switch the scenario ON. '
                              'Scheduled scenarios check every 15 minutes by default; change the interval on '
                              'the scenario toolbar if needed.'],
                    'setup_checked': 'Dec 20, 2026',
                    'setup_src': ('Make', 'https://apps.make.com/xero'),
                    'sources': [('Xero App Store: Approveit',
                                 'https://apps.xero.com/id/collection/purchase-order-management-software/app/approveit'),
                                ('Xero: Accounting software features',
                                 'https://www.xero.com/us/accounting-software/all-features/'),
                                ('Slack: Pricing', 'https://slack.com/intl/en-in/pricing'),
                                ('Make: Xero app', 'https://apps.make.com/xero')],
                    'top': True},
 'zendesk-and-asana': {'answer': 'Yes — Asana builds the integration. Agents create Asana tasks, with '
                                 "attachments, or link existing tasks from a Zendesk ticket; the task's "
                                 "status and owner then show in Zendesk, and the ticket's title, number and "
                                 'assignee show in Asana. That makes it a visibility and escalation link '
                                 'between a ticket and a task, not a full record sync. It must be installed '
                                 'on both sides, and in Asana it is enabled per project, so each project '
                                 'that should receive tickets needs its own setup before agents in that '
                                 'project can use it from a ticket.',
                       'article_checked': '2026-12-20',
                       'checked': 'Dec 20, 2026',
                       'how': 'From a ticket you create an Asana task, carrying chosen attachments over, or '
                              'link an existing task by name. After that the visibility runs both ways: task '
                              'status and owner are visible in Zendesk, and ticket title, number and '
                              'assignee are visible in Asana. Asana rules can also post an internal comment '
                              'on the linked ticket, for example when the task completes. Only these listed '
                              'fields cross over — there is no custom-field sync and no bulk ticket import. '
                              'It works only with Zendesk Support.',
                       'limits': 'Call this two-way visibility, not two-way sync: records do not mirror each '
                                 'other, and only the fields Asana lists are shown across the link. The '
                                 'Zendesk plan gate is unverified — Asana requires a Zendesk Support account '
                                 'and names no Suite tier, and the Marketplace listing says it works with '
                                 'Support, so whether the modelled Suite Team plan is really required, or '
                                 "standalone Support Team installs fine, is unconfirmed. Asana's minimum is "
                                 'clearer: the integration is available on Starter and above, so a paid '
                                 'Asana plan is needed.',
                       'note': 'This page models Zendesk Suite Team with Asana Starter: $684.90/mo for 10 '
                               'seats ($550 + $134.90), with no connector fee, since the Marketplace app '
                               'itself is free. Asana Starter at $13.49/seat on monthly billing checks out. '
                               'The Zendesk line needs caution: $55/agent is the annual-billing rate, not '
                               'monthly billing, and Suite Team as the minimum is unverified because Asana '
                               'only requires a Zendesk Support account. A cheaper Support plan may cut this '
                               'total sharply.',
                       'setup': ['In Asana, open the project where tickets should land, click Customize in '
                                 'the upper right, scroll to Apps, and select + Add app.',
                                 'Select Zendesk and follow the on-screen instructions to sign in to Zendesk '
                                 'and authorize your Zendesk account in the installation wizard.',
                                 'In Zendesk, open the Asana listing in the Zendesk Marketplace and click '
                                 'Install, then select your Zendesk account and install.',
                                 'Open a ticket, open the Apps drawer, find Asana, and click Connect to '
                                 'Asana to authorize and complete installation.',
                                 'From a ticket, click Create task and fill in the details, picking '
                                 'attachments to carry over, or use Add existing to link a task by name.',
                                 'Repeat the Asana-side install for each project that should receive Zendesk '
                                 'tickets.'],
                       'setup_checked': 'Dec 20, 2026',
                       'setup_src': ('Asana help', 'https://help.asana.com/s/article/zendesk-integration'),
                       'sources': [('Asana help: Zendesk integration',
                                    'https://help.asana.com/s/article/zendesk-integration'),
                                   ('Zendesk Marketplace: Asana',
                                    'https://www.zendesk.com/marketplace/apps/support/353312/asana/'),
                                   ('Asana: Zendesk app', 'https://asana.com/apps/zendesk')],
                       'top': True},
 'zendesk-and-stripe': {'answer': 'There is no first-party Zendesk–Stripe connector from either vendor, so '
                                  'the practical route modelled here is middleware: a Make scenario watches '
                                  'Stripe events such as a failed payment, dispute or new charge and creates '
                                  'or updates a Zendesk ticket, so support sees billing problems as they '
                                  'happen. Each scenario runs one way; Stripe → Zendesk is the useful '
                                  'direction for support. Third-party Stripe apps also exist in the Zendesk '
                                  'Marketplace, but those show billing data inside a ticket rather than '
                                  'automating ticket creation, which is a different job from the alerting '
                                  'flow costed on this page.',
                        'article_checked': '2026-12-20',
                        'checked': 'Dec 20, 2026',
                        'how': 'Only what you map moves: Stripe event data such as customer email, amount, '
                               'event type and a dashboard link goes into the Zendesk ticket subject, '
                               'description and fields. Nothing syncs back to Stripe unless you build a '
                               'second scenario for that direction. Customer matching, duplicate-ticket '
                               'prevention and error handling are yours to design, for example with a search '
                               'or filter step before creating a ticket. Make bills by operations or '
                               'credits, so Stripe event volume drives cost beyond the base Make plan.',
                        'limits': 'This is trigger-to-action automation, not a maintained sync: edits and '
                                  'deletions do not reconcile themselves, and repeat events create duplicate '
                                  'tickets unless your scenario checks first. The Zendesk plan gate is '
                                  'unverified — Zendesk says webhooks are available on all Zendesk Support '
                                  'plans, so whether the modelled Suite Team plan is really the minimum, or '
                                  "standalone Support Team would work with Make's connection, is "
                                  'unconfirmed. Marketplace Stripe apps are a different route again: sidebar '
                                  'billing data and actions, not automated ticket creation.',
                        'note': 'This page models Zendesk Suite Team with Stripe Standard through Make Core: '
                                '$560.59/mo for 10 seats, of which the integration itself is just the $10.59 '
                                'Make line. Two cautions: the $55/agent Zendesk price is the annual-billing '
                                'rate, not monthly billing, so the total mixes billing bases; and Suite Team '
                                'as the minimum is unverified, since webhooks exist on all Zendesk Support '
                                'plans and a cheaper Support plan may suffice. Stripe Standard carries no '
                                'monthly plan fee.',
                        'setup': ['In Make, create a new scenario and add the Stripe Watch Events module as '
                                  'the trigger, then choose the event group and events to watch.',
                                  'Click Create a connection and connect Stripe, then save and confirm '
                                  'access if prompted; for an instant trigger, create the webhook when '
                                  'prompted. The exact connection-type click-path (API key or OAuth) is '
                                  "modelled here and was not verified from Make's own app docs.",
                                  'Add a Zendesk module that creates or updates a ticket. Create the Zendesk '
                                  'connection: choose the connection type, enter your Zendesk subdomain, '
                                  'save, and authenticate or allow access.',
                                  'Map ticket fields from the Stripe event, such as customer email, amount, '
                                  'event type and dashboard link. Add a search or filter step if you want to '
                                  'avoid duplicate tickets for repeat events.',
                                  'Run the scenario once to test it, check the ticket in Zendesk, then '
                                  'switch the scenario on.'],
                        'setup_checked': 'Dec 20, 2026',
                        'setup_src': ('Zendesk Marketplace',
                                      'https://www.zendesk.com/marketplace/apps/support/128684/make/'),
                        'sources': [('Zendesk Marketplace: Make',
                                     'https://www.zendesk.com/marketplace/apps/support/128684/make/'),
                                    ('Zendesk Support: webhooks on all Support plans',
                                     'https://support.zendesk.com/hc/en-us/articles/360002029747'),
                                    ('Zendesk Marketplace: Stripe by Canadesk',
                                     'https://www.zendesk.com/in/marketplace/apps/support/1294043/stripe-by-canadesk/')],
                        'top': True}}

PAIRS35 = {'activecampaign-and-pipedrive': {'native': True,
                                  'req': {'activecampaign': 'Starter', 'pipedrive': 'Growth'},
                                  'summary': "ActiveCampaign's native Pipedrive integration is two separate "
                                             'one-way options — importing Pipedrive contacts into '
                                             'ActiveCampaign and an automation action that creates or '
                                             'updates people in Pipedrive — not a continuous two-way sync, '
                                             'and later Pipedrive edits need a manual rescan. Requires '
                                             "ActiveCampaign on the 'Starter' plan and Pipedrive on the "
                                             "'Growth' plan. The Growth requirement is this calculator's "
                                             'assumption: no vendor page states a Pipedrive minimum, so the '
                                             'modelled forced upgrade is unconfirmed, and both modelled '
                                             'prices are annual-billing rates.',
                                  'sync': '1-way each way (two separate options; not continuous 2-way)'},
 'activecampaign-and-slack': {'native': True,
                              'req': {'activecampaign': 'Plus', 'slack': 'Free'},
                              'summary': 'Two native routes: the Slack CXA app posts automation alerts from '
                                         'ActiveCampaign to Slack channels, which is the route priced here, '
                                         'and the separate ActiveCampaign Bot lets people create and update '
                                         "contacts, deals and accounts from inside Slack. The Bot's minimum "
                                         'plan is unverified, so it is disclosed but not in the total. '
                                         "Requires ActiveCampaign on the 'Plus' plan and Slack on the 'Free' "
                                         'plan.',
                              'sync': '2-way via two apps (CXA alerts ActiveCampaign → Slack; Bot writes '
                                      'Slack → ActiveCampaign)'},
 'activecampaign-and-stripe': {'native': True,
                               'req': {'activecampaign': 'Plus', 'stripe': 'Standard'},
                               'summary': "ActiveCampaign's native Stripe integration syncs Stripe data one "
                                          'way into ActiveCampaign via webhooks, creating and updating '
                                          'contacts and automation triggers; what arrives depends on the '
                                          'resource chosen at setup — only Checkout Session events create '
                                          'orders, while Subscription events create recurring payments. '
                                          "Requires ActiveCampaign on the 'Plus' plan and Stripe on the "
                                          "'Standard' plan.",
                               'sync': '1-way (Stripe → ActiveCampaign)'},
 'hubspot-and-clickup': {'native': True,
                         'req': {'clickup': 'Core', 'hubspot': 'Free'},
                         'summary': "ClickUp's native HubSpot integration runs on automations, such as "
                                    'creating a ClickUp task when a HubSpot deal closes, and ClickUp '
                                    'Automations can write back to HubSpot, so both directions are buildable '
                                    "one automation at a time. The modelled plans are unverified: ClickUp's "
                                    'limits table gates Automations integrations to Business or above, and '
                                    "HubSpot's workflow route may need a Professional hub. Requires HubSpot "
                                    "on the 'Free' plan and ClickUp on the 'Core' plan.",
                         'sync': '1-way per automation (both directions buildable)'},
 'hubspot-and-notion': {'native': True,
                        'req': {'hubspot': 'Starter', 'notion': 'Plus'},
                        'summary': "HubSpot's own Notion data-sync app links a Notion database to a HubSpot "
                                   'object and can sync two-way or one-way, but activating a sync requires a '
                                   'paid Data Hub Starter subscription specifically, not just any Starter '
                                   'plan, and the $20/seat modelled here is unverified against that SKU. The '
                                   'listing requires a Notion subscription without naming a tier, so Notion '
                                   'Plus is modelled rather than vendor-confirmed. Requires HubSpot on the '
                                   "'Starter' plan and Notion on the 'Plus' plan.",
                        'sync': '2-way'},
 'hubspot-and-pipedrive': {'native': False,
                           'req': {'hubspot': 'Free', 'pipedrive': 'Lite'},
                           'summary': 'There is no native two-way sync app between HubSpot and Pipedrive: '
                                      'middleware such as Make or Zapier keeps both CRMs in use side by '
                                      'side, one automation per direction, while HubSpot Smart Transfer '
                                      'moves Pipedrive data into HubSpot one-way for a migration. Pipedrive '
                                      'opens its API on every plan including Lite, and HubSpot Free includes '
                                      'API access, so neither side forces a tier upgrade. Requires HubSpot '
                                      "on the 'Free' plan and Pipedrive on the 'Lite' plan. Route it through "
                                      'Make Core ($10.59/mo, or $9/mo billed annually).',
                           'sync': '1-way per automation (both directions buildable)'},
 'intercom-and-activecampaign': {'native': False,
                                 'req': {'activecampaign': 'Starter', 'intercom': 'Essential'},
                                 'summary': 'There is no native Intercom–ActiveCampaign app: '
                                            "ActiveCampaign's listing describes creating or updating a "
                                            'contact when a new email address is added to an Intercom lead, '
                                            "and ActiveCampaign's own content says that runs through Zapier. "
                                            'This page models the cheaper Make route instead, one-way per '
                                            'automation, and no longer claims inclusion on every '
                                            'ActiveCampaign plan, which the listing does not state. Requires '
                                            "Intercom on the 'Essential' plan and ActiveCampaign on the "
                                            "'Starter' plan. Route it through Make Core ($10.59/mo, or $9/mo "
                                            'billed annually).',
                                 'sync': '1-way (trigger → action)'},
 'intercom-and-mailchimp': {'native': True,
                            'req': {'intercom': 'Essential', 'mailchimp': 'Free'},
                            'summary': 'Two Intercom-built apps: Mailchimp Subscribe captures Messenger and '
                                       'chat sign-ups into a Mailchimp list (Intercom to Mailchimp), and '
                                       'Mailchimp Sync matches unsubscribes in both directions for people in '
                                       'both tools; there is no ongoing attribute sync. Whether Mailchimp '
                                       'Free permits the list webhook Sync needs is unverified, so the Free '
                                       'minimum is kept and disclosed rather than repriced. Requires '
                                       "Intercom on the 'Essential' plan and Mailchimp on the 'Free' plan.",
                            'sync': '2-way unsubscribes only; sign-ups 1-way (Intercom → Mailchimp)'},
 'mailchimp-and-airtable': {'native': False,
                            'req': {'airtable': 'Team', 'mailchimp': 'Essentials'},
                            'summary': "There's no native Airtable–Mailchimp sync; Make Core or a "
                                       "third-party sync app connects them, and Airtable's Free plan allows "
                                       'only 1,000 API calls a month, too few for 15-minute polling, so this '
                                       "models Airtable Team. Requires Mailchimp on the 'Essentials' plan "
                                       "and Airtable on the 'Team' plan. Route it through Make Core "
                                       '($10.59/mo, or $9/mo billed annually). The Essentials requirement is '
                                       'unconfirmed — Mailchimp lists integrations as included on Free, '
                                       'capped at 250 contacts — and Team is priced for 10 billable '
                                       'collaborators.',
                            'sync': '1-way per automation'},
 'pipedrive-and-intercom': {'native': True,
                            'req': {'intercom': 'Essential', 'pipedrive': 'Lite'},
                            'summary': "Intercom's own Pipedrive app (free on Pipedrive's Marketplace) "
                                       "creates Pipedrive deals from a lead's profile and syncs later "
                                       'conversations to the matching Pipedrive person; deal details shown '
                                       'back in the Intercom inbox are display-only, so this is not a true '
                                       'two-way sync. No vendor plan gate is named, so the cheapest plans '
                                       "are modelled. Requires Pipedrive on the 'Lite' plan and Intercom on "
                                       "the 'Essential' plan.",
                            'sync': '1-way (Intercom → Pipedrive) + inbox deal view'},
 'pipedrive-and-salesforce': {'native': False,
                              'req': {'pipedrive': 'Lite', 'salesforce': 'Professional'},
                              'summary': 'Neither vendor builds a connector for the other, so Make bridges '
                                         'both APIs one scenario at a time. Salesforce now headlines the '
                                         'modelled tier as Pro Suite, its $100/user price and Pipedrive Lite '
                                         'at $14/seat are annual-billing rates, and the tier needs the paid '
                                         '$25/user/mo Web Services API add-on, which is the real hidden cost '
                                         "inside the total. Requires Pipedrive on the 'Lite' plan and "
                                         "Salesforce Sales Cloud on the 'Professional' plan. Route it "
                                         'through Make ($10.59/mo).',
                              'sync': '1-way (trigger → action)'},
 'salesforce-and-stripe': {'native': True,
                           'req': {'salesforce': 'Professional', 'stripe': 'Standard'},
                           'summary': "Stripe's own app for Salesforce Platform syncs Stripe Billing data "
                                      'into Salesforce, and Salesforce Flow or Apex can call Stripe actions, '
                                      'so the pair is two-way capable while the out-of-the-box billing sync '
                                      'itself runs one way, Stripe to Salesforce. Salesforce Starter has no '
                                      'API access, and whether Professional plus the $25/user/mo API add-on '
                                      'is sufficient for the package is unverified. Requires Salesforce '
                                      "Sales Cloud on the 'Professional' plan and Stripe on the 'Standard' "
                                      'plan.',
                           'sync': '2-way capable (billing sync 1-way Stripe → Salesforce)'},
 'stripe-and-mailchimp': {'native': False,
                          'req': {'mailchimp': 'Free', 'stripe': 'Standard'},
                          'summary': "Mailchimp's Stripe connection runs through Data Mapper for Mailchimp, "
                                     'a paid third-party app: its Starter tier syncs Stripe customers and '
                                     'tags charge, invoice and quote events, while purchase-data sync needs '
                                     "Pro at $30/mo. Requires Stripe on the 'Standard' plan and Mailchimp on "
                                     "the 'Free' plan. Route it through Data Mapper for Mailchimp ($15/mo).",
                          'sync': '1-way (Stripe → Mailchimp)'},
 'stripe-and-slack': {'native': True,
                      'req': {'slack': 'Free', 'stripe': 'Standard'},
                      'summary': "Stripe's own Stripe Workflows for Slack app posts Slack notifications when "
                                 "events happen in Stripe, and Slack's free plan is enough. Requires Stripe "
                                 "on the 'Standard' plan and Slack on the 'Free' plan. The $0 total holds "
                                 "within Stripe Workflows' included 10,000 steps a month; additional steps "
                                 'are billed at $0.018 each.',
                      'sync': '1-way (Stripe → Slack)'},
 'xero-and-airtable': {'native': False,
                       'req': {'airtable': 'Free', 'xero': 'Early'},
                       'summary': "There is no native Xero and Airtable link: Airtable's sync integrations "
                                  "do not include Xero, Xero's App Store lists only third-party apps such as "
                                  'Data Fetcher, and Make Core can add a record to Airtable for each new or '
                                  "updated Xero invoice. Whether Make's Airtable record modules work on "
                                  'Airtable Free, or need the Team plan, is unverified, so Free is the '
                                  'modelled plan rather than a confirmed minimum. Requires Xero on the '
                                  "'Early' plan and Airtable on the 'Free' plan. Route it through Make Core "
                                  '($10.59/mo, or $9/mo billed annually).',
                       'sync': '1-way (trigger → action)'},
 'zendesk-and-asana': {'native': True,
                       'req': {'asana': 'Starter', 'zendesk': 'Suite Team'},
                       'summary': "Asana's integration lets agents create or link Asana tasks from a Zendesk "
                                  'ticket, with task status and owner visible in Zendesk and ticket title, '
                                  'number and assignee visible in Asana — two-way visibility, not a full '
                                  'record sync. Asana only requires a Zendesk Support account, so Suite Team '
                                  'as the minimum is unverified, and its $55/agent price is annual billing. '
                                  "Requires Zendesk on the 'Suite Team' plan and Asana on the 'Starter' "
                                  'plan.',
                       'sync': '2-way visibility (create/link tasks; status visible both ways)'},
 'zendesk-and-stripe': {'native': False,
                        'req': {'stripe': 'Standard', 'zendesk': 'Suite Team'},
                        'summary': 'No first-party Zendesk–Stripe connector exists, so the route costed here '
                                   'is a Make scenario that watches Stripe events and creates or updates '
                                   'Zendesk tickets; third-party Stripe apps in the Zendesk Marketplace show '
                                   'billing data inside a ticket instead. Suite Team as the Zendesk minimum '
                                   'is unverified, since webhooks exist on all Zendesk Support plans, and '
                                   "its $55/agent price is annual billing. Requires Zendesk on the 'Suite "
                                   "Team' plan and Stripe on the 'Standard' plan. Route it through Make "
                                   '($10.59/mo).',
                        'sync': '1-way (trigger → action)'}}
