"""2026-12-19: how-to-connect article sections for the pilot top 20 pair pages, verified against vendor docs
read that day, plus the requirement corrections those checks forced (Asana + Notion, Pipedrive + Mailchimp,
ActiveCampaign + Calendly, HubSpot + Mailchimp, Slack + Notion). COPY32 entries carry article_checked, which
switches pairfix.py to the article layout for these pairs only."""

DATE32 = "2026-12-19"
COPY32 = {'activecampaign-and-calendly': {'answer': 'Yes. ActiveCampaign builds and manages a Calendly integration: when '
                                           'someone books a Calendly meeting, the invitee is created or updated as an '
                                           'ActiveCampaign contact with the event details, tags, and any mapped '
                                           'booking answers. Data flows one way, Calendly → ActiveCampaign, and it '
                                           'needs a paid Calendly plan.',
                                 'article_checked': '2026-12-19',
                                 'checked': 'Dec 19, 2026',
                                 'how': 'Each booking creates or updates the contact and stores a Calendly Event '
                                        'object on the record (event type, date and time, location or join URL, '
                                        'details link, status), and contacts are tagged calendly-integration and '
                                        'calendly-integration-[event name]. Two automation triggers come with it — '
                                        'Calendly Meeting Created and Calendly Meeting Updated (rescheduled or '
                                        'canceled) — and mapped answers can create or update deals. Limits: it is '
                                        'one-way, past or historical bookings are not synced, shared event types do '
                                        'not sync (team event types sync only if you are on the event or a Calendly '
                                        'owner/admin), tags stay on the contact even if the meeting is canceled, and '
                                        "per ActiveCampaign's help article the integration does not add contacts to a "
                                        'list.',
                                 'limits': "Calendly's free plan does not include the integration; Calendly Standard "
                                           "or above is required. ActiveCampaign's listing names Professional, Plus "
                                           "and Enterprise, while Calendly's help page says any ActiveCampaign "
                                           'subscription works, so this page models Plus, the cheapest plan '
                                           'ActiveCampaign itself lists. Each connection syncs the event type you '
                                           'choose during setup, and past bookings do not sync.',
                                 'note': "ActiveCampaign's own Calendly listing names the Professional, Plus and "
                                         'Enterprise plans, so this page models ActiveCampaign Plus ($49/mo) with '
                                         'Calendly Standard ($12/seat/mo): $169/mo for 10 seats, with no connector '
                                         "fee. Calendly's help page says any ActiveCampaign subscription works; where "
                                         'the vendors disagree, this page prices the stricter ActiveCampaign listing.',
                                 'setup': ['Make sure you are an ActiveCampaign account admin — ActiveCampaign says '
                                           'account admins can set up the integration — and that your Calendly account '
                                           "is on a paid plan (ActiveCampaign's help article names Standard, Teams, "
                                           'and Enterprise).',
                                           'In ActiveCampaign, click your profile icon and select Apps, search for '
                                           'Calendly, and open it.',
                                           'Click Add an Account, then Connect, follow the prompts to log into '
                                           'Calendly, and click Connect to Calendly.',
                                           'Click Continue, then use the Select Event dropdown to choose the Calendly '
                                           'event type to connect. Only one event type can be selected per connection.',
                                           'Map the fields: the email address field mapping is required (meeting forms '
                                           'that do not collect an email address will not sync), and you can '
                                           'optionally map additional Calendly fields to existing ActiveCampaign '
                                           'contact, deal, account, or custom-object fields. Create any custom fields '
                                           'in ActiveCampaign first — the integration does not create new fields.',
                                           'Click Finish. Repeat with Add new resource for each additional event type '
                                           'you want to sync.'],
                                 'setup_checked': 'Dec 19, 2026',
                                 'setup_src': ('Calendly', 'https://calendly.com/help/calendly-activecampaign'),
                                 'sources': [('Calendly: ActiveCampaign integration',
                                              'https://calendly.com/help/calendly-activecampaign'),
                                             ('ActiveCampaign: Integrate Calendly',
                                              'https://help.activecampaign.com/hc/en-us/articles/360010946759'),
                                             ('ActiveCampaign: Calendly integration',
                                              'https://www.activecampaign.com/apps/calendly-integration')],
                                 'top': True},
 'asana-and-notion': {'answer': 'Yes, but in two distinct ways, and neither matches a simple "sync". Pasting an Asana '
                                'link into Notion gives a live link preview of the task that updates as Asana changes. '
                                'A real database sync of Asana projects and tasks now runs through Notion Workers, '
                                "one-way from Asana into Notion, on Notion's Business and Enterprise plans — the older "
                                'built-in synced database stopped updating on 30 October 2026. Nothing you edit in '
                                'Notion is written back to Asana.',
                      'article_checked': '2026-12-19',
                      'checked': 'Dec 19, 2026',
                      'how': 'The Worker sync creates two related databases: Projects (names, completion and archive '
                             'status, owners, teams, dates, notes, Asana links) and Tasks (names, completion, '
                             'assignees, project relations, sections, dates, notes, task types, Asana links). It runs '
                             'hourly by default; schedules from every 5 minutes to every 7 days, or manual-only, can '
                             'be requested. Notes are limited to 2,000 characters, and the guide does not include '
                             'comments, attachments or arbitrary Asana custom fields. Each refresh replaces what is in '
                             'the database, so removing a project from the configuration can remove its page and '
                             'tasks, including Notion-only information on them. Notion permissions, not Asana project '
                             'permissions, control who sees the imported records.',
                      'limits': 'The legacy synced databases stopped updating on October 30, 2026; database sync now '
                                'runs through Notion Workers on Business or Enterprise plans, and Workers will consume '
                                'paid Notion credits after the beta. Link previews of Asana tasks still work in Notion '
                                'pages, but a preview is not a sync. Notion names no Asana plan, so this page models '
                                'Asana Starter.',
                      'note': 'Database sync now sits on Notion Business or Enterprise, not Plus: the legacy synced '
                              'databases stopped updating on October 30, 2026, and the replacement Notion Workers sync '
                              'needs Business or Enterprise. With Asana Starter the 10-seat total is $374.90/mo. '
                              'Workers are free during beta on Business and Enterprise; afterwards they consume Notion '
                              'credits (typical rate $0.0023 per run, so an hourly sync is roughly $1.66/mo), which is '
                              'not included in the total.',
                      'setup': ['For a link preview:',
                                'Copy a link from Asana, paste it into a Notion page and select Paste as: Preview (or '
                                'paste as a mention for a condensed inline version).',
                                'The first time, click the button to connect and authenticate your Asana account in '
                                'the browser window Notion opens. After that, the preview updates as relevant fields '
                                'change in Asana. Note that anyone who can view the Notion page can see the preview '
                                'content. For a database sync (replacing a legacy synced database, which is the path '
                                "Notion's current guide documents):",
                                'Have ready: your existing Asana synced database, the complete list of Asana projects '
                                'to include, and an Asana account with access to every selected project and permission '
                                'to create a personal access token.',
                                'In a chat with Notion AI, @-mention the existing synced database and ask it to '
                                'replace the sync with a Notion Worker using the Asana sync Skill, creating related '
                                'Projects and Tasks databases with hourly syncs.',
                                'Confirm the full project list when asked, then create an Asana personal access token '
                                "in Asana's Developer Console and provide it through Notion's secure credential input "
                                '— not in chat. The old Asana connection does not supply this credential.',
                                'Compare the replacement databases against Asana (completed tasks, dates, assignees, '
                                'project relations), check a recent Asana change arrives after a refresh, and only '
                                'then retire the old sync. Page links, views, relations and Notion-only information do '
                                'not transfer automatically.'],
                      'setup_checked': 'Dec 19, 2026',
                      'setup_src': ('Notion', 'https://www.notion.com/en-gb/help/connect-asana'),
                      'sources': [('Notion: Connect Asana to Notion',
                                   'https://www.notion.com/en-gb/help/connect-asana'),
                                  ('Notion: Synced databases (legacy)',
                                   'https://www.notion.com/help/synced-databases-legacy'),
                                  ('Notion: Link previews', 'https://www.notion.com/en-gb/help/link-previews'),
                                  ('Notion: Pricing for Workers',
                                   'https://www.notion.com/en-gb/help/understand-pricing-for-workers')],
                      'top': True},
 'asana-and-slack': {'answer': 'Yes, Asana integrates with Slack natively through the Asana for Slack app, with no '
                               'connector fee. From Slack you can turn messages into Asana tasks, create tasks with '
                               '/asana commands, and act on tasks from notifications; from Asana, linked projects and '
                               'rules post updates back into Slack channels. It is 2-way, but it is not a full sync: '
                               'Slack conversations are not mirrored into Asana, only the messages you turn into tasks '
                               'or comments.',
                     'article_checked': '2026-12-19',
                     'checked': 'Dec 19, 2026',
                     'how': 'Tasks created from Slack link back to the original conversation. Pasting an Asana task or '
                            'project link into Slack unfurls into an actionable card, but non-members of a private '
                            'project cannot edit through it, and channel members may see link previews of shared '
                            'tasks. Personal notifications cover assignment, completion, due-date changes and '
                            'comments, and are not sent while you are active in Asana. Rules can read Slack messages '
                            'and thread replies to create or update tasks — that is how two-way comment sync is set '
                            'up. Smart chat in Slack needs both a paid Asana plan and a paid Slack plan, so it is not '
                            "part of a Slack Free setup. On Slack's Free plan, the app counts toward the 10 app "
                            'installation limit.',
                     'limits': 'Updates flow both ways but it is not a full sync: Slack conversations are not mirrored '
                               "into Asana, only the message you turn into a task. Asana's Personal plan includes the "
                               'Slack app but is limited to 2 seats, and rules with Slack actions start on Starter, so '
                               "a 10-seat team needs Starter. Slack's free plan allows up to 10 app installations.",
                     'note': "Asana's Personal plan includes integrations including Slack, but it is limited to 2 "
                             'seats per project and team, and Asana rules — including Slack rule actions — start on '
                             'the Starter plan. For a 10-seat team the minimum is therefore Asana Starter with Slack '
                             'Free, a total of $134.90/mo with no connector fee.',
                     'setup': ['Download the Asana for Slack app and log into Slack.',
                               'Follow the prompts from the Asana bot for Slack to authenticate your Asana account, '
                               'allowing Asana to send information to Slack. If you see a message that you are not '
                               'authorized to install Asana, ask your Slack admin to approve the app for the '
                               'workspace.',
                               'When the app first messages you, choose whether to turn on personal Asana '
                               'notifications in Slack. Manage them later with /asana settings.',
                               'To capture work from Slack, click the three-dot menu next to a message and choose '
                               'Create a task or Add as task comment, react to a message with the 📝 emoji to create a '
                               'task from it, or type /asana create and fill in the title, assignee, due date, project '
                               'and description.',
                               'To send project updates to a channel, open the Asana project, click Edit project '
                               'Settings, go to the Notifications tab and select Add channel under Slack, then choose '
                               'which notification types to send. Only project admins and editors can set this up, and '
                               'for a private Slack channel you must add the Asana Slackbot to the channel first.',
                               'For rule-based messages, first add the Asana app to the Slack channel (channel name → '
                               'Integrations → Add an app → search Asana → Add), then create the rule in Asana, for '
                               'example sending a channel message when a task is completed.'],
                     'setup_checked': 'Dec 19, 2026',
                     'setup_src': ('Asana help', 'https://help.asana.com/s/article/slack-and-asana'),
                     'sources': [('Asana help: Slack and Asana', 'https://help.asana.com/s/article/slack-and-asana'),
                                 ('Asana help: Personal plan details',
                                  'https://help.asana.com/s/article/asana-personal-plan-details'),
                                 ('Asana help: Rules, integrations and widgets',
                                  'https://help.asana.com/s/article/rules-integrations-and-widgets'),
                                 ('https://slack.com/help/articles/27204752526611-Feature-limitations-on-the-free-version-of-Slack',
                                  'https://slack.com/help/articles/27204752526611-Feature-limitations-on-the-free-version-of-Slack')],
                     'top': True},
 'hubspot-and-mailchimp': {'answer': 'Yes, HubSpot and Mailchimp connect natively, but there are two different '
                                     'HubSpot-built apps and they do different jobs. The Mailchimp Campaign Sync '
                                     'integration sends people who submit non-HubSpot forms into a Mailchimp list and '
                                     'shows Mailchimp email activity on HubSpot contact records. A separate Mailchimp '
                                     'Data Sync app syncs contacts one-way or two-way in the background, and HubSpot '
                                     'states that app requires Data Hub Starter or above.',
                           'article_checked': '2026-12-19',
                           'checked': 'Dec 19, 2026',
                           'how': 'Contact sync in this integration is one-way, HubSpot to Mailchimp only, and only '
                                  'for people who submit a connected non-HubSpot form. HubSpot sends only the '
                                  "contact's first name, last name and email address. It will not retroactively add "
                                  'people who submitted the form before you connected Mailchimp and customised the '
                                  'form, and it cannot sync to a Mailchimp list that has required merge tags, because '
                                  'HubSpot sends no value for those tags. Auto-response emails are triggered only '
                                  "through Mailchimp's automation feature. In the other direction, email activity — "
                                  'sends, opens, clicks and bounces — can sync back to existing HubSpot contacts every '
                                  '15 minutes, but only for campaigns sent no earlier than 30 days before connecting, '
                                  'with a non-empty subject and title, that are not part of an A/B test or a Customer '
                                  'Journey; historical activity covers only the previous month. If you need ongoing '
                                  'one- or two-way contact sync instead of form submissions, that is the separate Data '
                                  'Sync app, which does not sync groups, tags or email opens/clicks, and which '
                                  'requires Data Hub Starter or above.',
                           'limits': 'The Campaign Sync route modelled here is one-way, from HubSpot to Mailchimp. '
                                     "Background contact sync, one way or both ways, runs through HubSpot's separate "
                                     'Mailchimp Data Sync app and requires Data Hub Starter or above.',
                           'note': 'The one-way Mailchimp Campaign Sync route modelled here runs on HubSpot Free and '
                                   "Mailchimp Free, so the 10-seat total is $0/mo with no connector fee. HubSpot's "
                                   'separate Mailchimp Data Sync app, which syncs contacts in the background one way '
                                   'or both ways, requires Data Hub Starter or above and is not the route priced here.',
                           'setup': ['In HubSpot, click the Marketplace icon in the top navigation bar, then select '
                                     'HubSpot Marketplace.',
                                     'Use the search bar to locate and select the Mailchimp integration (Campaign '
                                     'Sync).',
                                     'In the top right, click Install App.',
                                     'In the dialog box, enter your Mailchimp login credentials, then click Log In.',
                                     'Review the access requested for your account, and click Allow. You are '
                                     'redirected to your integration settings.',
                                     'Go to Marketing > Forms (via More if it appears in your account).',
                                     'Hover over the non-HubSpot form you want to sync, click Actions, and select Edit '
                                     'Mailchimp lists.',
                                     'Select the Mailchimp list to sync contacts to, then click Save.',
                                     'Optional, for email activity: go to Settings > Integrations > Connected Apps, '
                                     'click Mailchimp, then Integrations > Email service provider, and turn on "Show '
                                     'Mailchimp email activities on HubSpot contact records".'],
                           'setup_checked': 'Dec 19, 2026',
                           'setup_src': ('HubSpot',
                                         'https://knowledge.hubspot.com/forms/connect-non-hubspot-forms-to-mailchimp'),
                           'sources': [("HubSpot: Use HubSpot's integration with Mailchimp",
                                        'https://knowledge.hubspot.com/forms/connect-non-hubspot-forms-to-mailchimp'),
                                       ('HubSpot Marketplace: Mailchimp Campaign Sync',
                                        'https://ecosystem.hubspot.com/marketplace/listing/mailchimp-campaign-sync'),
                                       ('HubSpot Marketplace: Mailchimp Data Sync',
                                        'https://ecosystem.hubspot.com/marketplace/listing/mailchimp-data-sync')],
                           'top': True},
 'hubspot-and-quickbooks': {'answer': 'Yes. HubSpot builds its own QuickBooks Online app, installed from the HubSpot '
                                      'Marketplace. It syncs contacts with QuickBooks customers, products with '
                                      'Products & Services, invoices, and credit memos, in the direction you choose '
                                      'for each object, and shows QuickBooks payment information on related HubSpot '
                                      'deals.',
                            'article_checked': '2026-12-19',
                            'checked': 'Dec 19, 2026',
                            'how': 'The sync pairs are Contact ⇔ Customer, Product ⇔ Products & Services, Invoice ⇔ '
                                   'Invoice, and Credit Memos ⇔ Credit Memos. HubSpot recommends syncing products '
                                   'one-way from QuickBooks Online to HubSpot; products are matched on SKU, and by '
                                   'default only products with an SKU sync. After the first sync, changes from HubSpot '
                                   'are detected within a few minutes and changes from QuickBooks every 30 minutes; a '
                                   'Sync now button forces an update. Limits that matter: the integration does not yet '
                                   'support non-U.S. QuickBooks Online accounts. Some edits to HubSpot-created '
                                   'invoices — adding or removing line items, changing pricing, removing a payment, '
                                   'adding tax — cannot be made in QuickBooks Online and must be made in HubSpot or '
                                   'the invoice fails to sync. Payments applied to more than one invoice do not sync '
                                   'to HubSpot, and only payments created after you connect the app sync. Adding your '
                                   'own field mappings needs Data Hub Starter, Professional, or Enterprise.',
                            'limits': "The integration doesn't yet support non-U.S. QuickBooks Online accounts. Some "
                                      'edits to invoices created in HubSpot, such as adding or removing line items, '
                                      'changing prices or adding tax, have to be made in HubSpot, or the invoice fails '
                                      'to sync. Adding your own field mappings needs Data Hub Starter or higher.',
                            'note': 'Minimum plans on this page: HubSpot Free ($0) and QuickBooks Online Simple Start '
                                    '($38/mo in the site data). For 10 seats the total is $38/mo, with no connector '
                                    'fee, because QuickBooks is priced per company, not per seat. The hidden costs are '
                                    'the U.S.-only account restriction and Data Hub if you need custom field mappings.',
                            'setup': ['In HubSpot, click the Marketplace icon in the top navigation bar and select '
                                      'HubSpot Marketplace.',
                                      'Search for QuickBooks Online, select the app, and click Install.',
                                      'Click Connect to QuickBooks Online and enter your QuickBooks Online login '
                                      'details. A QuickBooks sandbox account cannot be connected.',
                                      'Go to Settings > Integrations > Connected apps, click QuickBooks Online, and '
                                      'open the CRM syncs tab.',
                                      'Click Set up your sync, choose the QuickBooks Online object to sync (the '
                                      'HubSpot object updates automatically), and use the sync-direction arrows to '
                                      'pick one-way or two-way.',
                                      'Click Next, choose data conflict resolution (HubSpot data wins, or QuickBooks '
                                      'Online data wins), review the mapped fields and switch off any you do not want '
                                      'synced.',
                                      'Review the recommended filters on the Limit screen, then turn the sync on. '
                                      'Repeat for each object you want to sync.'],
                            'setup_checked': 'Dec 19, 2026',
                            'setup_src': ('HubSpot',
                                          'https://knowledge.hubspot.com/integrations/connect-hubspot-and-quickbooks-online'),
                            'sources': [('HubSpot: Connect HubSpot and QuickBooks Online',
                                         'https://knowledge.hubspot.com/integrations/connect-hubspot-and-quickbooks-online')],
                            'top': True},
 'hubspot-and-slack': {'answer': 'Yes. The HubSpot app for Slack, built by HubSpot, sends HubSpot notifications into '
                                 'Slack and lets your team work with HubSpot records without leaving Slack — for '
                                 'example turning a Slack message into a HubSpot task, ticket or note, and using slash '
                                 'commands to search and share records. You must be an administrator of the Slack '
                                 'workspace to install it, and only one Slack workspace can be connected to HubSpot '
                                 'through this integration.',
                       'article_checked': '2026-12-19',
                       'checked': 'Dec 19, 2026',
                       'how': 'This is a two-way working integration rather than a record sync: HubSpot notifications '
                              '(such as reminders, mentions, form submissions and live chat) arrive in Slack, while '
                              'Slack messages can become HubSpot tasks, tickets or notes and records can be viewed, '
                              'created and updated from Slack. HubSpot requests access to public and private channel '
                              'content to support live chat with website visitors, Slack member information to '
                              'associate Slack actions with the correct HubSpot user, and uses reactions for live-chat '
                              'message status. Only one Slack workspace connects per HubSpot account, although Slack '
                              'Connect channels can be used in the integration. Notifications go to the Slack account '
                              'your HubSpot user is mapped to, so unmapped or mismatched emails mean missed '
                              'notifications. On Slack Free, the app counts toward the limit of 10 third-party or '
                              'custom app installations, and free workspaces keep only 90 days of searchable message '
                              "and file history. Turning on Slack's Approved Apps setting prevents non-administrators "
                              'from removing the HubSpot app and disconnecting the integration unexpectedly.',
                       'limits': 'One Slack workspace can connect per HubSpot account, private channels need the app '
                                 'added to each one, and custom Slack messages sent from HubSpot workflows need a '
                                 "Professional or Enterprise subscription because workflows do. Slack's free plan "
                                 'allows up to 10 app installations.',
                       'note': 'This connection runs on HubSpot Free plus Slack Free, $0/mo for 10 seats, and nothing '
                               'in the vendor docs checked contradicts a free-tier setup. The practical ceiling is '
                               "Slack Free's 10-app limit rather than a paywall on the connector itself.",
                       'setup': ['Make sure you are an administrator for the Slack workspace you want to install the '
                                 'integration for; if not, ask your Slack administrator for access.',
                                 'In HubSpot, click the Marketplace icon in the top navigation bar, then select '
                                 'HubSpot Marketplace.',
                                 'Search for and select Slack.',
                                 'Click Install. You are redirected to Slack in a new browser tab.',
                                 'Review the requested permissions, then click Allow. You are redirected back to '
                                 'HubSpot, and Slack emails you confirmation that the HubSpot app is installed.',
                                 'If your HubSpot email differs from your Slack email, map them when prompted: enter '
                                 'your Slack email address, click Verify in Slack, then click Verify in the message '
                                 'the HubSpot app sends you in Slack (confirm within 24 hours).',
                                 'To check or change the mapping later, go to Settings > Integrations > Connected Apps '
                                 '> Slack > Settings tab > User mappings.'],
                       'setup_checked': 'Dec 19, 2026',
                       'setup_src': ('HubSpot',
                                     'https://knowledge.hubspot.com/integrations/how-do-i-use-the-slack-integration'),
                       'sources': [('HubSpot: Connect HubSpot and Slack',
                                    'https://knowledge.hubspot.com/integrations/how-do-i-use-the-slack-integration'),
                                   ('Slack: Free plan limits',
                                    'https://slack.com/help/articles/27204752526611-Feature-limitations-on-the-free-version-of-Slack')],
                       'top': True},
 'hubspot-and-xero': {'answer': 'Yes. HubSpot builds a native Xero integration, Xero by HubSpot (Data Sync), that '
                                'syncs contacts, products, invoices and payments between the two platforms. Depending '
                                'on the object you can configure a one-way or two-way sync, so customer and financial '
                                'data stay consistent across your CRM and accounting software. You must be a HubSpot '
                                'Super Admin or have App Marketplace permissions to connect it.',
                      'article_checked': '2026-12-19',
                      'checked': 'Dec 19, 2026',
                      'how': 'Contacts, Xero items/HubSpot products, invoices and payments applied to invoices can '
                             'each sync one-way or both ways; tax rates flow from Xero into HubSpot only, and later '
                             'Xero tax-rate changes do not sync automatically. HubSpot-to-Xero changes are detected '
                             'within a few minutes, Xero-to-HubSpot every 30 minutes. Invoices created in HubSpot must '
                             'be edited in HubSpot or they fail to sync; draft invoices do not sync to Xero (they must '
                             'be Open), only HubSpot-source invoices sync outbound, and only invoices created or '
                             "modified after the sync started sync to Xero. Invoices using HubSpot's automated sales "
                             'tax, or with tracked inventory items that have insufficient stock in Xero, do not sync; '
                             "changing a product's SKU after it is on a synced invoice breaks that invoice's sync "
                             'until the line item is removed and re-added. Six currencies are supported: USD, CAD, '
                             'EUR, GBP, AUD and NZD, and sync can fail if your HubSpot company currency does not match '
                             'your Xero base currency. Only payments created after connecting sync, payment sync '
                             'settings cannot be edited, and custom field mappings require Data Hub Starter or above.',
                      'limits': 'Invoices created in HubSpot have to be edited in HubSpot, or they fail to sync. Only '
                                'six currencies are supported (USD, CAD, EUR, GBP, AUD and NZD), invoices that use '
                                "HubSpot's automated sales tax don't sync to Xero, and only payments created after you "
                                'connect the app sync. Custom field mappings need Data Hub Starter or higher.',
                      'note': 'This connection runs on HubSpot Free plus Xero Early, $27/mo for 10 seats, with no '
                              'connector fee; the cost is the Xero subscription, since Xero has no free tier. The one '
                              'upgrade trigger to watch is custom field mappings, which need Data Hub Starter or '
                              'above.',
                      'setup': ['In HubSpot, click the Marketplace icon in the top navigation bar, then select HubSpot '
                                'Marketplace.',
                                'Search for and select Xero by HubSpot (Data Sync), then click Install.',
                                'In the dialog box, enter your Xero credentials, review the required permissions, and '
                                'click Accept.',
                                "Set syncs up in HubSpot's recommended order — contacts, then products, then invoices "
                                "— because Xero requires an invoice's contact and products to exist in Xero first. Go "
                                'to Settings > Integrations > Connected Apps, click Xero, open the CRM syncs tab.',
                                'Click Contact sync, choose the direction (between apps, only to HubSpot, or only to '
                                'Xero), pick which app wins conflicts, review field mappings, set filters, then click '
                                'Save and sync.',
                                'Repeat for Product Sync, then Invoice sync. Outbound or two-way invoice sync imports '
                                'your Xero tax rates into HubSpot; payment sync turns on automatically with invoice '
                                'sync.',
                                'Check the CRM syncs tab for failing or excluded records; use Sync now for an '
                                'on-demand update.'],
                      'setup_checked': 'Dec 19, 2026',
                      'setup_src': ('HubSpot',
                                    'https://knowledge.hubspot.com/integrations/connect-hubspot-and-xero-data-sync'),
                      'sources': [('HubSpot: Connect HubSpot and Xero (Data Sync)',
                                   'https://knowledge.hubspot.com/integrations/connect-hubspot-and-xero-data-sync'),
                                  ('https://apps.xero.com/function/crm/app/data-sync-by-hubspot',
                                   'https://apps.xero.com/function/crm/app/data-sync-by-hubspot')],
                      'top': True},
 'hubspot-and-zendesk': {'answer': 'Yes, HubSpot integrates with Zendesk natively through Zendesk Support for HubSpot, '
                                   'built by Zendesk, with no connector fee. Zendesk ticket events and chat '
                                   'transcripts appear on the HubSpot contact timeline, so sales and marketing can see '
                                   'support history without a Zendesk seat. Data flows one way, from Zendesk into '
                                   'HubSpot.',
                         'article_checked': '2026-12-19',
                         'checked': 'Dec 19, 2026',
                         'how': 'Three ticket types can be displayed: new tickets created, solved tickets, and solved '
                                'tickets with a CSAT rating. Each event can show the title and status, the whole '
                                'ticket conversation, a link back to the ticket in Zendesk, the CSAT rating where '
                                "applicable, the group and assignee that responded, and the ticket's tags. If a ticket "
                                'requester does not match an existing HubSpot contact, they are automatically added as '
                                'a new contact; only the email address syncs from Zendesk, not first or last name. '
                                'Tickets can only be displayed on the contact timeline, not on company or deal '
                                'records, and the ticket information shown cannot be customized. Nothing flows back: '
                                'creating Zendesk users from HubSpot contacts requires the Zendesk Support API, which '
                                'is outside this integration.',
                         'limits': 'Tickets can only be shown on the contact timeline, not on companies or deals, and '
                                   'data only flows from Zendesk into HubSpot. You need a Zendesk Suite plan from Team '
                                   'up.',
                         'note': 'The integration is available on all HubSpot subscriptions, including Free. On the '
                                 'Zendesk side, the HubSpot Marketplace listing requires a Suite plan starting at '
                                 'Suite Team. For a 10-seat team that is $550/mo in total, with no connector fee.',
                         'setup': ['Go to hubspot.zendesk-integrations.com/zendesk.',
                                   'Enter your Zendesk subdomain.',
                                   'Authorize the Zendesk app.',
                                   'Allow access to the HubSpot app.',
                                   'Authorize Zendesk to use your data, and confirm you reach the setup-complete page.',
                                   'In HubSpot, click Contacts, open any contact and select the Activities tab.',
                                   'Click Filter activity and tick Integrations → Zendesk so ticket events show on the '
                                   'timeline.',
                                   'Check the three triggers Zendesk creates automatically — Ticket Created, Ticket '
                                   'Solved and Ticket CSAT Rating Submitted — plus the HubSpot Integration webhook. '
                                   'Edit the trigger conditions to control which tickets are sent to HubSpot, or '
                                   'disable the triggers to turn the integration off.',
                                   'Do not test the HubSpot webhook in Admin Center: Zendesk warns this sends an '
                                   'invalid payload and disconnects the integration.'],
                         'setup_checked': 'Dec 19, 2026',
                         'setup_src': ('Zendesk',
                                       'https://support.zendesk.com/hc/en-us/articles/4408884090650-Setting-up-the-Zendesk-Support-for-HubSpot-integration'),
                         'sources': [('Zendesk: Zendesk Support for HubSpot',
                                      'https://support.zendesk.com/hc/en-us/articles/4408884090650-Setting-up-the-Zendesk-Support-for-HubSpot-integration'),
                                     ('HubSpot Marketplace: Zendesk',
                                      'https://ecosystem.hubspot.com/marketplace/listing/zendesk')],
                         'top': True},
 'monday-and-mailchimp': {'answer': 'Yes. monday.com builds a Mailchimp integration, set up per board from recipe '
                                    'templates: new Mailchimp subscribers can become board items, email addresses on a '
                                    'board can be added to a Mailchimp list, and campaign statistics can land on the '
                                    "board after a send. The catch is volume — integrations start on monday.com's "
                                    'Standard plan with 250 integration actions a month for the whole account, and '
                                    'monday.com itself warns that a daily two-way sync may not fit that allowance.',
                          'article_checked': '2026-12-19',
                          'checked': 'Dec 19, 2026',
                          'how': 'Subscribers flow into monday.com as new items in the group you chose; in the other '
                                 "direction, an email added to (or changed in) a board's Email Column creates a "
                                 'contact in the chosen Mailchimp list. Campaign statistics arrive as an item, with '
                                 "the stats in the item's updates section, some time after the campaign is sent. Two "
                                 'limits matter. First, the email-to-list template adds only the email address: if the '
                                 'Mailchimp list has other required fields (merge fields), the template will not work. '
                                 'Second, actions: automations and integrations are only available on Standard and up; '
                                 'Standard includes 250 automation actions and 250 integration actions per month per '
                                 'account, Pro raises both to 25,000, and monday.com notes 250 actions is typically '
                                 'exhausted within days for accounts that notify multiple people or map multiple '
                                 "columns. Mailchimp's directory lists the integration itself as free.",
                          'limits': "monday.com's Basic plan doesn't include integrations; Standard includes 250 "
                                    'integration actions a month and Pro 25,000, so a busy list may need Pro. '
                                    "monday.com's help centre can't be read from here, so the recipes come from "
                                    "monday.com's and Mailchimp's listing pages. Neither names a Mailchimp plan, so "
                                    'this page uses Mailchimp Free.',
                          'note': 'This page models Monday.com Standard and Mailchimp Free at $140/mo for 10 seats. '
                                  'That total holds only while 250 integration actions a month covers your list growth '
                                  'and campaign volume; a busy list is the realistic reason this pair ends up on '
                                  'Monday.com Pro instead.',
                          'setup': ['Open the board you want to connect and click Integrate at the upper right. On the '
                                    "board's automation page, open the Create tab and search for Mailchimp, or click "
                                    'the Mailchimp integration banner to see its templates.',
                                    'Pick a template — for example, "When contact is subscribed to this list, create '
                                    'an item in this group", or the template that adds an email from a board column to '
                                    'a Mailchimp list.',
                                    'Connect the accounts when prompted: log in with your Mailchimp credentials and '
                                    'click Allow to authorize monday.com to access your Mailchimp account.',
                                    'Fill in the template — which Mailchimp list, which board group the items or '
                                    'statistics go to, and for campaign stats, how long after sending to measure '
                                    '(hours, days or weeks) — then save/update the automation. You can set up several '
                                    'automations, for example to track different stages of the same campaign.'],
                          'setup_checked': 'Dec 19, 2026',
                          'setup_src': ('Mailchimp', 'https://mailchimp.com/integrations/monday/'),
                          'sources': [('https://support.monday.com/hc/en-us/articles/360002427080-Mailchimp-Integration',
                                       'https://support.monday.com/hc/en-us/articles/360002427080-Mailchimp-Integration'),
                                      ('https://support.monday.com/hc/en-us/articles/360002826680-Automations-and-integrations-pricing',
                                       'https://support.monday.com/hc/en-us/articles/360002826680-Automations-and-integrations-pricing'),
                                      ('Mailchimp: monday.com integration',
                                       'https://mailchimp.com/integrations/monday/')],
                          'top': True},
 'monday-and-slack': {'answer': 'Yes, Monday.com integrates with Slack natively, with no connector fee. Board activity '
                                'can post to Slack channels or specific people, and from Slack your team can create '
                                'Monday.com items and add updates to existing items. It is a 2-way connection, but it '
                                'is template- and shortcut-based, not a full mirror of your boards inside Slack.',
                      'article_checked': '2026-12-19',
                      'checked': 'Dec 19, 2026',
                      'how': 'Notifications flow from Monday.com to Slack based on the templates you set up, such as a '
                             'status changing to Done. Items and item updates flow back from Slack into Monday.com '
                             'through the shortcuts. Only channels you have joined appear as notification options. '
                             'With Slack shortcuts, one Slack workspace can connect to only one Monday.com account, '
                             'although one Monday.com account can integrate with multiple Slack workspaces from the '
                             'Monday.com side. Accounts whose data is stored in the EU have limited availability: '
                             "Slack notifications in a user's profile and Monday.com shortcuts in Slack are not "
                             'available to them. Mentioning the @monday.com agent in Slack is a separate feature and '
                             'consumes Monday AI credits. On the Slack side, the Free plan allows up to 10 app '
                             'installations, so this app uses one of those slots.',
                      'limits': 'monday.com includes integrations from its Standard plan, with 250 integration actions '
                                "a month (Pro raises this to 25,000), so the Basic plan doesn't include it. Slack's "
                                'free plan allows up to 10 app installations.',
                      'note': 'Monday.com automations and integrations start on the Standard plan, which includes 250 '
                              'integration actions a month; Pro raises that to 25,000. Slack can stay on its Free '
                              "plan. For a 10-seat team that is $140/mo in total, with no connector fee. Monday.com's "
                              'Slack help page says the integration is available on all plans, but its automations '
                              'pricing article says Standard and up; this page prices Standard until Monday.com '
                              'resolves the contradiction.',
                      'setup': ["Open the Monday.com board you want to connect and click Integrate to open the board's "
                                'Automations page.',
                                'Click the Create tab, then choose the Slack integration banner.',
                                'Pick the integration template you want to use, for example a notification when an '
                                "item's status changes.",
                                'Connect your Monday.com account to your Slack account and follow the on-screen steps '
                                'to authorize the connection. If your Slack workspace admin has app approval turned '
                                'on, the Monday.com app may need admin approval first.',
                                'In the integration window, configure the template: customize the message and choose '
                                'who receives it — specific people, everyone, or a Slack channel. You can create '
                                'multiple templates on one board, each posting to a different channel.',
                                'For a private Slack channel, first open that channel in Slack, open the channel menu, '
                                'go to Integrations → Add an App, search for "monday" and click Add. You must be a '
                                'member of the private channel, and you repeat this for each private channel you want '
                                'to use.',
                                'To work in the other direction, use the Monday.com shortcut in Slack: click the '
                                'shortcut icon and select Create a new item to create a task or project from a '
                                'conversation, or Create an item update to post an update to an existing item. You '
                                'need login credentials on the Monday.com account to do this.'],
                      'setup_checked': 'Dec 19, 2026',
                      'setup_src': ('Monday.com',
                                    'https://support.monday.com/hc/en-us/articles/360002363999-Slack-integration'),
                      'sources': [('Monday.com: Slack integration',
                                   'https://support.monday.com/hc/en-us/articles/360002363999-Slack-integration'),
                                  ('Monday.com: Automations and integrations pricing',
                                   'https://support.monday.com/hc/en-us/articles/360002826680'),
                                  ('Slack: Free plan limits',
                                   'https://slack.com/help/articles/27204752526611-Feature-limitations-on-the-free-version-of-Slack')],
                      'top': True},
 'pipedrive-and-mailchimp': {'answer': 'Yes, Pipedrive and Mailchimp sync contacts natively, in one direction or both, '
                                       'and Mailchimp email engagement can be recorded on the Pipedrive contact. But '
                                       'the integration has changed: Pipedrive states its older flow-based Mailchimp '
                                       'sync will be sunset and is not available to new users. New users get the '
                                       'current Outfunnel by Pipedrive integration, available on Growth and above; '
                                       'existing users can migrate with one click.',
                             'article_checked': '2026-12-19',
                             'checked': 'Dec 19, 2026',
                             'how': 'Contacts sync one-way or two-way as configured, deduplicated by email address — '
                                    'if several contacts share an email, the oldest is linked. A fair-use cap applies '
                                    'to synced data, and the Mailchimp API supports regular segments only, not '
                                    'advanced segments. Syncing "All contacts" from Mailchimp includes subscribed, '
                                    'unsubscribed and cleaned contacts but not archived ones; from a segment or tag, '
                                    'only subscribed contacts sync. During the initial sync, manually unsubscribed and '
                                    'archived Mailchimp contacts are resubscribed unless removed from the source '
                                    'segment; bounced and opted-out contacts are not. When a contact stops matching '
                                    'the rules, updates stop but the contact is not deleted. Some fields are read-only '
                                    'and sync one way only, and option values must exist in both apps before mapping. '
                                    'Engagement sync checks every 2 hours (or via Sync now), records only the first '
                                    'unique URL click per email per contact, and manual Mailchimp unsubscribes are not '
                                    "recorded in Pipedrive. Setup defaults to your company's shared space, where "
                                    'admins and permitted users can create connections; a shared space holds one '
                                    'Mailchimp account.',
                             'limits': 'The older flow-based Mailchimp sync is being sunset and is not available to '
                                       'new users; the current Outfunnel by Pipedrive sync requires Pipedrive Growth '
                                       "or above. Pipedrive's article names no Mailchimp plan, so this page models "
                                       'Mailchimp Free; the number of audiences you can create depends on your '
                                       'Mailchimp plan.',
                             'note': "Pipedrive's current Outfunnel by Pipedrive sync requires Pipedrive Growth or "
                                     'above; with Mailchimp Free the 10-seat total is $390/mo, with no separate '
                                     'connector fee. The older flow-based Mailchimp sync is being sunset and is not '
                                     'available to new users, so the previous Lite-based $140/mo total no longer '
                                     'describes a new setup.',
                             'setup': ['In Pipedrive, go to Settings > Tools & apps > Mailchimp. This opens a new '
                                       'window for the integration setup.',
                                       'Select Mailchimp if it is not pre-selected, and authenticate your Mailchimp '
                                       'account as instructed. No separate Outfunnel account is needed; it is created '
                                       'automatically on activation.',
                                       'Click Connect and choose Contact sync as the connection type.',
                                       'Choose two-way sync or a single direction, and select the Mailchimp audience '
                                       'to use.',
                                       'Define which contacts sync: all Pipedrive contacts or a People filter; all '
                                       'Mailchimp contacts, or a segment or tag. Start with a few test contacts.',
                                       'Set up field mapping: choose fields and direction, then which app wins if data '
                                       'conflicts.',
                                       'Activate. The initial sync merges both databases, matching by email; it '
                                       'usually takes minutes, up to a few hours.',
                                       'Optional: repeat with Engagement sync as the connection type to record '
                                       'Mailchimp opens, clicks and unsubscribes in Pipedrive.'],
                             'setup_checked': 'Dec 19, 2026',
                             'setup_src': ('Pipedrive',
                                           'https://support.pipedrive.com/en/article/pipedrive-integration-mailchimp-sync'),
                             'sources': [('Pipedrive: Mailchimp sync (legacy flows)',
                                          'https://support.pipedrive.com/en/article/pipedrive-integration-mailchimp-sync'),
                                         ('Pipedrive: Outfunnel sync for Mailchimp',
                                          'https://support.pipedrive.com/article/outfunnel-sync-pipedrive-mailchimp')],
                             'top': True},
 'pipedrive-and-slack': {'answer': "Yes, Pipedrive connects to Slack, but not as a two-way sync. Pipedrive's "
                                   'Automations feature can post a message to a Slack channel, or send a direct '
                                   'message, when something happens in Pipedrive — for example a new or won deal. That '
                                   'Automations feature is the gate: it is not on the cheapest Lite plan.',
                         'article_checked': '2026-12-19',
                         'checked': 'Dec 19, 2026',
                         'how': 'Data flows one way only, Pipedrive → Slack, and it is notifications, not records: '
                                'nothing is written back into Pipedrive from Slack, and Slack conversations are not '
                                'mirrored into Pipedrive. Direct messages go to the Slack user selected when the '
                                "integration was set up, not to each deal's owner, so a direct-message automation "
                                "cannot route alerts to different owners. The plan gate is the main limit. Pipedrive's "
                                'Slack notifications article still uses the old plan name and says "Automations '
                                'feature is only available on Advanced and higher plans." Pipedrive renamed its plans '
                                'in 2025 — Advanced became Growth, and Essential became Lite — so in current plan '
                                'names the Slack notification route needs Growth or higher, and Lite cannot send Slack '
                                'messages this way.',
                         'limits': 'Pipedrive says Automations are only available on Growth and higher plans (Advanced '
                                   "under its older plan names), so the cheapest Lite plan can't send Slack messages "
                                   "this way. Slack's free plan allows up to 10 app installations.",
                         'note': 'Minimum plans on this page: Pipedrive Growth ($39/seat/mo in the site data) and '
                                 'Slack Free ($0). For 10 seats that is $390/mo in total, with no connector fee. The '
                                 'cost trap is the forced upgrade: a team on Pipedrive Lite has to move every seat to '
                                 'Growth just to unlock Automations and its Slack action.',
                         'setup': ['In Pipedrive, install and authorize the Slack app from the Marketplace: go to '
                                   'Tools and apps > Slack > Authorize Slack account and approve access for your Slack '
                                   'workspace.',
                                   "Open Pipedrive's automation page and either create a custom automation or start "
                                   'from one of the two Slack notification templates (deal information to a channel, '
                                   'or as a private message).',
                                   'Pick the trigger — the Pipedrive event that should send the message, such as a '
                                   'deal being created or won.',
                                   'In the action step, select the Slack option, then choose whether the notification '
                                   'goes to a Slack channel or as a direct message, and pick the recipient channel.',
                                   'Fill in the Pretext and Attachment fields: use the Merge fields icon to insert '
                                   'Pipedrive field data (for example deal title or value) into the message.',
                                   'Save and activate the automation. From then on it sends the Slack notification '
                                   'automatically whenever the trigger event happens. Templated automations can be '
                                   'customized afterwards from the Created by me tab.'],
                         'setup_checked': 'Dec 19, 2026',
                         'setup_src': ('Pipedrive',
                                       'https://support.pipedrive.com/en/article/workflow-automation-slack-notifications'),
                         'sources': [('Pipedrive: Automations Slack notifications',
                                      'https://support.pipedrive.com/en/article/workflow-automation-slack-notifications'),
                                     ('Pipedrive: New Pipedrive plans',
                                      'https://support.pipedrive.com/en/article/new-pipedrive-plans')],
                         'top': True},
 'pipedrive-and-zendesk': {'answer': 'Yes. Pipedrive builds a Zendesk Support integration that gives each team a '
                                     "window into the other tool: sales sees a person's Zendesk tickets inside "
                                     "Pipedrive, and support agents see that person's Pipedrive deals beside the "
                                     'ticket in Zendesk. Pipedrive calls the sync two-way and contextual — records are '
                                     'matched by email address and displayed, not copied or overwritten. You can also '
                                     'create a Zendesk ticket from Pipedrive and a Pipedrive deal from Zendesk.',
                           'article_checked': '2026-12-19',
                           'checked': 'Dec 19, 2026',
                           'how': 'In Pipedrive, a Zendesk panel in the detail view of deals, people and organizations '
                                  'lists up to 20 tickets with subject, status, requester, priority and last update; '
                                  'clicking the subject opens the ticket in Zendesk, and Create in Zendesk opens a new '
                                  'ticket from the deal view (a comment is required, a subject optional). In Zendesk, '
                                  "the Pipedrive sidebar on each ticket shows the requester's deals — title, status, "
                                  'value and currency, creation date — and Add deal creates a deal, automatically '
                                  "creating the contact if none exists. Matching is by the person's email address: if "
                                  "the Zendesk requester's email does not match a Pipedrive contact, nothing shows, "
                                  "and adding the requester as a deal participant is Pipedrive's fix for a ticket "
                                  'missing from a deal. Editing still happens in the owning tool — open the ticket in '
                                  'Zendesk to update it, the deal in Pipedrive to change it. Only users who have the '
                                  'integration installed see the Zendesk panel in Pipedrive.',
                           'limits': "Pipedrive calls the sync two-way but contextual: each tool shows the other's "
                                     'records, and nothing is overwritten. Tickets and deals only appear when the '
                                     "requester's email matches a Pipedrive contact, the panel lists up to 20 tickets, "
                                     "and creating tickets needs the right Zendesk permissions. Neither vendor's "
                                     "article names a plan, so this page models each tool's cheapest plan.",
                           'note': 'This page models Pipedrive Lite and Zendesk Suite Team at $690/mo for 10 seats, '
                                   "with no connector fee. Neither vendor's article names a required plan, so those "
                                   'tiers are the cheapest this site prices for each tool rather than verified '
                                   'minimums — if you already pay for both tools, connecting them adds nothing.',
                           'setup': ['In the Pipedrive Marketplace, search for Zendesk and click Install now '
                                     "(Pipedrive's guide also links directly to the listing).",
                                     'Choose which Pipedrive account to connect, then click Allow and install.',
                                     'Enter your Zendesk domain, click Authenticate with Zendesk, and click Allow to '
                                     'grant Pipedrive access to your Zendesk account. A successful install returns you '
                                     'to Pipedrive.',
                                     'Finish in Zendesk: open the Pipedrive app in the Zendesk Marketplace and click '
                                     'Install, select the Zendesk account, and click Install again. Sign in if '
                                     'prompted, review the app details on the Zendesk Support apps page, and click '
                                     'Install to connect and verify the account.',
                                     'Check the result both ways: open a Pipedrive contact, organization or deal that '
                                     'has tickets, and a Zendesk ticket whose requester exists in Pipedrive. Pipedrive '
                                     'says anyone with access to both a Pipedrive and a Zendesk account can use the '
                                     'integration; creating tickets from Pipedrive additionally needs the appropriate '
                                     'Zendesk user permissions.'],
                           'setup_checked': 'Dec 19, 2026',
                           'setup_src': ('Pipedrive',
                                         'https://support.pipedrive.com/en/article/pipedrive-integration-zendesk'),
                           'sources': [('Pipedrive: Zendesk integration',
                                        'https://support.pipedrive.com/en/article/pipedrive-integration-zendesk'),
                                       ('Pipedrive: Zendesk FAQ',
                                        'https://support.pipedrive.com/en/article/zendesk-integration-faq')],
                           'top': True},
 'salesforce-and-quickbooks': {'answer': 'There is no native Salesforce-built or Intuit-built connector that syncs '
                                         'these two in the route this page models. The connection runs through '
                                         'middleware — here, Make. A Make scenario watches Salesforce for an event you '
                                         'choose and then creates or updates a record in QuickBooks Online, for '
                                         'example a new Salesforce account becoming a QuickBooks customer.',
                               'article_checked': '2026-12-19',
                               'checked': 'Dec 19, 2026',
                               'how': 'Each scenario runs one way, trigger → action; the reverse direction (for '
                                      'example new QuickBooks customers becoming Salesforce contacts, another Make '
                                      'template) needs its own scenario. What syncs is only what you build: there is '
                                      'no automatic two-way alignment of customers, products, invoices, and payments '
                                      'like a native accounting sync provides, and duplicate handling, field mapping, '
                                      'and error checking are yours to configure. Dedicated AppExchange apps exist as '
                                      'an alternative route and are priced separately; they are not included in this '
                                      "page's total.",
                               'limits': 'This calculator models Salesforce Professional with the $25/user API add-on '
                                         'plus Make Core; Enterprise includes API access without the add-on. '
                                         "Breadwinner's own price, from $310 a month, isn't included. Each Make "
                                         'scenario runs one way.',
                               'note': 'Minimum plans on this page: Salesforce Professional plus the API add-on ($100 '
                                       '+ $25 per seat/mo in the site data), QuickBooks Online Simple Start ($38/mo), '
                                       'and Make Core ($10.59/mo). For 10 seats the total is $1,298.59/mo. The hidden '
                                       'cost here is the connector itself plus the Salesforce API add-on: Enterprise '
                                       'includes API access, Professional does not.',
                               'setup': ["First check API access: Salesforce's developer docs say API access is "
                                         'enabled by default in Enterprise, Performance, Unlimited, and Developer '
                                         'Edition orgs, while Professional Edition orgs can add API access as an '
                                         'add-on. Without API access, API requests return an API_DISABLED_FOR_ORG '
                                         'error, so a Professional org needs that add-on before Make can connect.',
                                         'Log into your Make account and create a scenario.',
                                         'Add a Salesforce module as the trigger and connect your Salesforce account; '
                                         'Make asks whether you are working in a Salesforce Sandbox — set that and '
                                         'save.',
                                         'Add a QuickBooks module as the action (for example Create a Customer) and '
                                         'sign into QuickBooks to authorize the connection.',
                                         'Choose the trigger event and the QuickBooks action, map the Salesforce '
                                         'fields into the QuickBooks fields, then save and turn the scenario on. Make '
                                         'also offers templates, such as adding new Salesforce accounts to QuickBooks '
                                         'as customers.'],
                               'setup_checked': 'Dec 19, 2026',
                               'setup_src': ('Make', 'https://www.make.com/integrations/salesforce/quickbooks'),
                               'sources': [('Make: Salesforce + QuickBooks integrations',
                                            'https://www.make.com/integrations/salesforce/quickbooks'),
                                           ('Salesforce developers: Supported editions',
                                            'https://developer.salesforce.com/docs/platform/api-rest/guide/intro-rest-compatible-editions.html')],
                               'top': True},
 'salesforce-and-xero': {'answer': 'There is no native Salesforce–Xero connector built by either vendor. The route '
                                   'this page prices is Make: a scenario watches Salesforce records and creates the '
                                   'contact or invoice in Xero, one way per scenario. That needs Salesforce API '
                                   'access, which Professional Edition only gets as a paid add-on. If you want a true '
                                   "two-way sync instead, Xero's App Store lists paid partner apps that install inside "
                                   'Salesforce — priced separately from everything below.',
                         'article_checked': '2026-12-19',
                         'checked': 'Dec 19, 2026',
                         'cta': ('Setup guide: Make: Salesforce app', 'https://apps.make.com/salesforce'),
                         'how': 'Only what you build: each scenario runs one way, trigger to action, so there is no '
                                'automatic two-way reconciliation of contacts, invoices and payments, and duplicates '
                                "are your mapping's problem, not the connector's. Make's Salesforce modules cover "
                                'watching, searching, creating and updating records, so the Salesforce side is '
                                "flexible; the ceiling is your Make plan's usage and Salesforce's API access, not a "
                                'fixed sync scope. The paid alternative is real: Xero\'s App Store "Integrate Xero '
                                'with Salesforce" collection lists partner apps including TwoCanConnect — a native '
                                'Salesforce app (no middleware) syncing contacts, invoices, repeating invoices, items '
                                'and payments both ways, from A$149/month billed annually for one Xero organisation, '
                                'requiring Salesforce Professional Edition or above — and SFX Connect, which syncs '
                                'invoices, bills and credit notes. Xero reviews App Store apps but gives no '
                                'guarantees.',
                         'limits': 'This calculator models Salesforce Professional with the $25/user API add-on plus '
                                   'Make Core; Enterprise includes API access without the add-on. Partner apps from '
                                   "Xero's App Store are priced separately and aren't included. Each Make scenario "
                                   'runs one way, and real usage can push Make onto a bigger plan.',
                         'note': 'This page models Salesforce Professional (including the API add-on) plus Xero Early '
                                 'plus Make at $10.59/mo, for a 10-seat total of $1,287.59/mo. The Make fee is the '
                                 'connector cost; a partner app such as TwoCanConnect would replace it at its own '
                                 'price (in AUD, not included above), and heavier automation can push Make onto a '
                                 'bigger plan.',
                         'setup': ["Check API access first. Make's Salesforce guide warns that not all Salesforce "
                                   'editions have API access; on Professional you need the API add-on in place before '
                                   'any scenario will connect, while higher editions include it. Have a Salesforce '
                                   "admin confirm the org's edition and that the connecting user can use the API.",
                                   'In Make, create a scenario and add a Salesforce module — Watch records is the '
                                   'usual trigger (for example, watching Opportunities). Click Create a connection.',
                                   'Choose the connection type: Salesforce (then say whether you are using a Sandbox '
                                   'environment and click Save, signing in when prompted) or Salesforce (client '
                                   'credentials), which asks for your My Domain name, consumer key and consumer secret '
                                   "from a custom application. Note Make's v4 guide: new Connected App creation is "
                                   'disabled by default, so a Salesforce admin may need to enable it under Setup > '
                                   'Connected Apps, or you use an External Client App.',
                                   'Add a Xero module as the action, such as Create a Contact or Create an Invoice, '
                                   'and connect your Xero organisation when prompted.',
                                   'Map the Salesforce fields into the Xero fields (account name and email into the '
                                   'contact; amounts and line items into the invoice), test the scenario on a single '
                                   'record, and only then switch it on. Build a second, separate scenario if you also '
                                   'want Xero events — a paid invoice, say — to update Salesforce.'],
                         'setup_checked': 'Dec 19, 2026',
                         'setup_src': ('Make Help',
                                       'https://www.make.com/en/help/apps/crm-and-sales-tools/salesforce.html'),
                         'sources': [('Make Help: Salesforce app',
                                      'https://www.make.com/en/help/apps/crm-and-sales-tools/salesforce.html'),
                                     ('Xero App Store: Integrate Xero with Salesforce',
                                      'https://apps.xero.com/us/collection/integrate-xero-with-salesforce'),
                                     ('Xero App Store: TwoCanConnect', 'https://apps.xero.com/us/app/twocanconnect')],
                         'top': True},
 'salesforce-and-zendesk': {'answer': 'Yes. Zendesk builds the Salesforce integration and you configure it in Zendesk '
                                      'Admin Center. Salesforce accounts become Zendesk organizations and contacts or '
                                      'leads become Zendesk users, while Zendesk tickets sync back into Salesforce as '
                                      'Cases. Each object syncs one way.',
                            'article_checked': '2026-12-19',
                            'checked': 'Dec 19, 2026',
                            'how': 'Data sync is one-way, Salesforce → Zendesk: organizations and users are created '
                                   'and updated when Salesforce accounts, contacts, or leads are created or a mapped '
                                   'field changes, and changes made in Zendesk are not reflected back in Salesforce. '
                                   'It works between one Salesforce organization and one Zendesk account, consumes '
                                   'Salesforce streaming API governor limits, and sync filters are capped at three ALL '
                                   'and three ANY conditions. Ticket sync is one-way the other way, Zendesk → '
                                   'Salesforce Cases, using standard field mappings plus optional custom mappings. '
                                   'Ticket attachments do not sync, closed tickets do not sync, and ticket comments '
                                   'are not synced to a Case field (Ticket View can display them). If the admin who '
                                   'connected the integration is downgraded, it stops working until another admin '
                                   'reconnects it.',
                            'limits': 'It needs Salesforce Enterprise or above, or Professional with the API add-on. '
                                      'Account data syncs one way, from Salesforce to Zendesk, and ticket comments '
                                      "aren't synced to a Case field (Ticket View can display them).",
                            'note': 'Minimum plans on this page: Salesforce Professional plus the API add-on '
                                    '($125/seat/mo in the site data) and Zendesk Suite Team ($55/seat/mo). For 10 '
                                    'seats the total is $1,800/mo, with no connector fee. The trap is the API add-on: '
                                    'Professional alone is not enough, while Enterprise includes API access.',
                            'setup': ['Check editions and admins first: Zendesk says the integration works with '
                                      'Salesforce Performance, Unlimited, Enterprise, or Developer Edition, or another '
                                      'edition with Salesforce API rights — such as Professional with the API add-on. '
                                      'You must be a Zendesk Support administrator and a Salesforce administrator; an '
                                      'API-only Salesforce user cannot connect it.',
                                      'In Salesforce, open Setup > Settings > Security > Session Settings and clear '
                                      'Lock sessions to the IP address from which they originated; otherwise the '
                                      'integration disconnects when a session expires. Zendesk recommends testing in '
                                      'sandbox environments first.',
                                      'In Zendesk Admin Center, click Apps and integrations, then Integrations > '
                                      'Integrations, and click Salesforce (click Add connection if connections already '
                                      'exist).',
                                      'Select Production or Sandbox, agree to the Built by Zendesk Terms of Use, click '
                                      'Connect Salesforce, and sign in with Salesforce admin credentials. The '
                                      'connection appears with every feature still inactive.',
                                      'Open the options menu next to the connection and click Configure to turn on the '
                                      'features you need: accounts-to-organizations and contacts/leads-to-users data '
                                      'sync (with filters, matching criteria, and field mapping), and ticket sync — '
                                      'which also involves installing the ticket sync package in Admin Center and '
                                      'mapping ticket fields to Case fields.'],
                            'setup_checked': 'Dec 19, 2026',
                            'setup_src': ('Zendesk',
                                          'https://support.zendesk.com/hc/en-us/articles/4408821555482-Setting-up-the-Zendesk-for-Salesforce-integration?page=2'),
                            'sources': [('Zendesk: Setting up the Zendesk for Salesforce integration',
                                         'https://support.zendesk.com/hc/en-us/articles/4408821555482-Setting-up-the-Zendesk-for-Salesforce-integration?page=2'),
                                        ('Zendesk: Configuring data sync from Salesforce to Zendesk',
                                         'https://support.zendesk.com/hc/en-us/articles/4408828539290-Configuring-data-sync-from-Salesforce-to-Zendesk'),
                                        ('Zendesk: Setting up ticket sync from Zendesk to Salesforce',
                                         'https://support.zendesk.com/hc/en-us/articles/4408828449050-Setting-up-ticket-sync-from-Zendesk-to-Salesforce')],
                            'top': True},
 'slack-and-airtable': {'answer': "Yes. Airtable's native Slack integration posts updates to a Slack channel whenever "
                                  'changes are made to a base, to specific records, or to specific views. It is '
                                  'one-way, Airtable to Slack, and it sends notifications rather than syncing records. '
                                  'Airtable lists it as available on all plan types, so it works on Airtable Free; on '
                                  "Slack's free version it counts toward the limit of 10 third-party or custom app "
                                  'installations.',
                        'article_checked': '2026-12-19',
                        'checked': 'Dec 19, 2026',
                        'how': 'Only notifications flow, from Airtable into the chosen Slack channel; nothing is '
                               'written back into Airtable through this integration, and Airtable states it uses a '
                               'single Slack API scope, incoming-webhook, to post to the channel. Two trigger limits '
                               'matter: a record entering a view for a non-user-initiated reason (for example a '
                               'time-based filter) does not trigger a view notification, which affects automated '
                               'time-based reminders; and for view-based rules, only changes to visible fields trigger '
                               "notifications — changes to hidden fields do not. Your organisation's admins can block "
                               "the integration in Airtable's admin panel, in which case an internal IT/admin team has "
                               'to adjust the setting. Only the person who set up a rule can see, adjust or turn it '
                               'off; if that user is removed from the base, the configuration becomes inaccessible '
                               'from their account, and if they are re-added they may receive notifications that were '
                               'not sent while they were away.',
                        'limits': "It's one-way (Airtable → Slack) and only posts notifications. Your organization's "
                                  'admins can block the integration, and only the person who set up a rule can turn it '
                                  'off.',
                        'note': 'This is one of the genuinely free pairings: the native connector works on Slack Free '
                                'and Airtable Free, so the 10-seat total is $0/mo and connecting them adds nothing to '
                                "what you already pay — provided the Airtable app fits within Slack Free's 10-app "
                                'limit.',
                        'setup': ['Open the Airtable base you want notifications from. You need base access to '
                                  'configure a rule for that base.',
                                  'Click the drop-down arrow next to the base name, then the ellipsis (…) icon.',
                                  "Select Slack notifications. (Alternatively, go to Airtable's Slack notifications "
                                  'page directly and click Add a Slack notification rule.)',
                                  'Choose which base to receive updates from and what Slack channel to post them to.',
                                  'If an authorization window appears, click Allow and authenticate with your Slack '
                                  'account.',
                                  'Send a test message from the rule, or make a change in the base and watch the '
                                  'channel for the update.',
                                  'Repeat to create more rules — you can create as many as you need, so different '
                                  'bases can notify different channels.'],
                        'setup_checked': 'Dec 19, 2026',
                        'setup_src': ('Airtable',
                                      'https://support.airtable.com/docs/receiving-base-activity-notifications-in-slack'),
                        'sources': [('Airtable support: Base activity notifications in Slack',
                                     'https://support.airtable.com/docs/receiving-base-activity-notifications-in-slack'),
                                    ('https://slack.com/help/articles/27204752526611-Feature-limitations-on-the-free-version-of-Slack',
                                     'https://slack.com/help/articles/27204752526611-Feature-limitations-on-the-free-version-of-Slack')],
                        'top': True},
 'slack-and-notion': {'answer': 'Yes, Notion integrates with Slack natively, with no connector fee. A Notion database '
                                'automation, button or database button can send a Slack notification to a channel you '
                                'choose, and from Slack you can send messages into Notion databases or create Notion '
                                'tasks. Note that the full native integration works in both directions, even though '
                                'the automation notifications on their own only flow from Notion to Slack.',
                      'article_checked': '2026-12-19',
                      'checked': 'Dec 19, 2026',
                      'how': 'Database automations send one Slack notification action per automation when a page is '
                             'added or a property is edited; automations cannot be triggered by other automations, and '
                             'edits grouped within about three seconds are evaluated together. Slack messages sent to '
                             'Notion become database pages or tasks, but the /notion create and /notion task commands '
                             'only work at channel level, not inside Slack threads. Connecting is per user: one person '
                             'connecting does not turn it on for everyone, and each user connects Slack individually '
                             'to use the features. Only users with edit access to a page can set up Notion '
                             'notifications to Slack, and editing a Slack notification action requires edit access to '
                             'the connected Slack account. There is no central place to see all database notification '
                             "workflows in a workspace. On Slack's Free plan, the app counts toward the 10 app "
                             'installation limit.',
                      'limits': "Notion's Slack notification automations need a paid Notion plan; they will not run on "
                                "the Free Plan. Slack's free plan allows up to 10 app installations.",
                      'note': 'Notion database automations, including Slack notification automations, are only '
                              'available on paid plans; Free Plan users cannot create them and Slack notification '
                              'actions will not run on the Free Plan. That means Notion Plus with Slack Free, a '
                              '10-seat total of $120/mo and no connector fee.',
                      'setup': ['Open the Notion database you want alerts from. You need Full Access to the database '
                                'to set up database notifications; guests cannot create database automations.',
                                'Select ••• at the top of the database, then select Automations.',
                                'Select New automation, name it, and select Add trigger.',
                                'Choose a trigger such as Page added or Any property edited. Add more triggers with + '
                                'if needed.',
                                'Select Add action → Send Slack notification to... and choose the destination Slack '
                                'channel. If you have not connected Slack yet, Notion asks you to connect your Slack '
                                'account at this point. Private DMs cannot be selected as the destination.',
                                'Customize the notification with rich text, hyperlinks, @-mentions, dynamic variables '
                                'and Slack variables like @channel.',
                                'For personal notifications instead, go to Settings → Notifications in Notion, find '
                                'Slack notifications, click Add new account and complete the authentication flow, then '
                                'choose mentions-only or full workspace activity.',
                                'To send work the other way, type /notion create in Slack or click ⋮ next to a Slack '
                                'message and choose Send to Notion, then pick the database and title the page. /notion '
                                'task or Create task in Notion creates a task with assignee, status and due date.'],
                      'setup_checked': 'Dec 19, 2026',
                      'setup_src': ('Notion', 'https://www.notion.com/en-GB/help/slack'),
                      'sources': [('Notion: Connect Slack to Notion', 'https://www.notion.com/en-GB/help/slack'),
                                  ('Notion: Database automations',
                                   'https://www.notion.com/en-gb/help/database-automations'),
                                  ('Slack: Free plan limits',
                                   'https://slack.com/help/articles/27204752526611-Feature-limitations-on-the-free-version-of-Slack')],
                      'top': True},
 'slack-and-zendesk': {'answer': 'Yes, Slack integrates with Zendesk natively through Slack for Zendesk Support, an '
                                 'integration built by Zendesk, with no connector fee. Ticket events can notify Slack '
                                 'channels, and your team can create tickets, respond to approval requests and use '
                                 'side conversations from inside Slack. It connects one Zendesk account to one Slack '
                                 'workspace per installation.',
                       'article_checked': '2026-12-19',
                       'checked': 'Dec 19, 2026',
                       'how': 'Ticket event notifications flow from Zendesk into the Slack channels your triggers '
                              'specify. In the other direction, Slack users can create new Support tickets from Slack, '
                              'agents can start and join Slack threads from a ticket through side conversations, and '
                              'approvers can view and respond to approval requests in the connected workspace. Answer '
                              'Bot for Slack is included and suggests help-center articles in selected channels. Each '
                              'installation connects one Zendesk account to one Slack workspace; repeat the '
                              'installation for every additional connection. The integration supports multi-workspace '
                              'channels on Slack Enterprise Grid but not organization-shared channels, and approval '
                              "requests work with only one Slack workspace. Zendesk recommends turning on Slack's "
                              'Approve apps setting, because reinstalling the integration can otherwise break it. On '
                              "Slack's Free plan, this app counts toward the 10 app installation limit.",
                       'limits': 'It needs a Zendesk Suite plan from Team up. Organization-shared channels on Slack '
                                 "Enterprise Grid aren't supported, and each additional Slack workspace needs its own "
                                 'installation.',
                       'note': 'This connection runs on Slack Free and Zendesk Suite Team, for a 10-seat total of '
                               '$550/mo with no connector fee.',
                       'setup': ['Make sure you have administrative privileges in Zendesk Support and permission to '
                                 'install apps in the Slack workspace. The integration cannot be installed on a shared '
                                 'Slack workspace you were invited to as an external user.',
                                 'In Zendesk Admin Center, click Apps and integrations in the sidebar, then select '
                                 'Integrations → Integrations.',
                                 'Click the options menu next to Slack, then click View.',
                                 'Click Connect workspace.',
                                 'If your company uses multiple Slack workspaces, check the drop-down in the upper '
                                 'right shows the workspace you want to connect, then click Allow.',
                                 'Click Set up in Zendesk Admin Center to configure the connection.',
                                 'Add the Zendesk app to each Slack channel that needs ticket notifications or Answer '
                                 'Bot. Tickets can be created from any Slack channel once installed, but notifications '
                                 'only arrive in channels the app has been added to.',
                                 'Use Zendesk triggers to choose which ticket events send notifications, which Slack '
                                 'channels they go to, and what information the notification includes. Create new '
                                 'triggers when you add new connections.',
                                 'If you want side conversations in Slack, turn on side conversations for each Slack '
                                 'workspace separately.'],
                       'setup_checked': 'Dec 19, 2026',
                       'setup_src': ('Zendesk',
                                     'https://support.zendesk.com/hc/en-us/articles/4408833756698-Understanding-installing-and-configuring-the-Slack-for-Zendesk-Support-integration?page=3'),
                       'sources': [('Zendesk: Slack for Zendesk Support',
                                    'https://support.zendesk.com/hc/en-us/articles/4408833756698-Understanding-installing-and-configuring-the-Slack-for-Zendesk-Support-integration?page=3'),
                                   ('Slack: Free plan limits',
                                    'https://slack.com/help/articles/27204752526611-Feature-limitations-on-the-free-version-of-Slack')],
                       'top': True},
 'stripe-and-xero': {'answer': 'Yes, Stripe is a built-in payment service in Xero: customers pay Xero invoices online '
                               'by card, Apple Pay or Google Pay, and the payment, fee and payout come back into Xero '
                               'for reconciliation. There is no setup or monthly connector fee, but every successful '
                               'charge carries a per-transaction processing fee — 2.9% + $0.30 for US domestic cards '
                               "on Xero's US App Store listing. This is an invoice-payments connection, not a general "
                               'sync of Stripe customers, products or subscriptions into Xero.',
                     'article_checked': '2026-12-19',
                     'checked': 'Dec 19, 2026',
                     'how': 'The invoice goes out with a pay-online option; when the customer pays, the transaction '
                            'data flows into Xero and Xero matches the single bank statement line for the Stripe '
                            'payout against the individual Stripe payments and fees, so reconciliation is usually '
                            "accepting the suggested match. Xero's listing puts standard payout times at 2–3 business "
                            'days, with the first payout taking 7–10. Fees are only automated when payment is made '
                            'through Stripe as a payment service on a Xero online invoice. A payout line that includes '
                            'a refund, a chargeback or a payment completed outside Xero only partially matches: '
                            'refunds and chargebacks must be entered manually as credit notes, outside payments '
                            'entered by hand, and the fee entered manually. If the Stripe payment account and the Xero '
                            'payment account are in different currencies, the fees may not match on the invoice.',
                     'limits': "Xero's cheapest Early plan ($27/mo) accepts online invoice payments but limits you to "
                               '20 invoices, and using multiple currencies needs the top Established plan ($97/mo). '
                               "Stripe's processing fees (2.9% + $0.30 per successful U.S. domestic charge) apply on "
                               'top and are not included in the $27/mo total.',
                     'note': 'This page models Stripe Standard ($0/mo; you pay per transaction instead) and Xero '
                             'Early, for a 10-seat total of $27/mo — but that total excludes the 2.9% + $0.30 '
                             'per-charge processing fee, which is the real cost of this connection and scales with '
                             'invoice volume, not seats.',
                     'setup': ['In Xero, make sure you have the administrator or standard user role — Xero requires '
                               'one of those to add a payment service.',
                               'In the Sales menu, select Online payments. Click Add a Stripe account, or the Add a '
                               'new service tab if online payments are already set up.',
                               'Under Cards and digital wallets, click Set up cards & digital wallets, then Sign up '
                               "for Stripe or I have a Stripe account, and follow Stripe's onboarding. Note that Xero "
                               'connects one Stripe account per organisation, and that account is unique to Xero — an '
                               "existing Stripe account's details are used to create the Xero-specific account.",
                               'Back in Xero, select the bank account Stripe payouts will be deposited into, then '
                               'click Continue. Choose a real bank account: if you pick a non-bank account, you must '
                               'enter the fees manually for every Stripe payment.',
                               'Create a new expense account for Stripe fees (and pick a tax rate) or select an '
                               'existing one, then click Complete set up and Save. Until every step is finished the '
                               'Stripe account stays pending and you cannot receive customer payments. Once connected, '
                               'Stripe is added to your invoice templates automatically; on an individual invoice you '
                               'apply or remove it with the Cards checkbox.'],
                     'setup_checked': 'Dec 19, 2026',
                     'setup_src': ('Xero', 'https://central.xero.com/0/article/Stripe-AU'),
                     'sources': [('Xero: Connect Stripe to Xero', 'https://central.xero.com/0/article/Stripe-AU'),
                                 ('Xero: Reconcile Stripe payments',
                                  'https://central.xero.com/0/article/Reconcile-Stripe-payments'),
                                 ('Xero App Store: Stripe',
                                  'https://apps.xero.com/us/industry/professional-services/app/stripe')],
                     'top': True}}

PAIRS32 = {'activecampaign-and-calendly': {'native': True,
                                 'req': {'activecampaign': 'Plus', 'calendly': 'Standard'},
                                 'summary': 'Calendly bookings sync contacts and event details into ActiveCampaign one '
                                            "way, and past bookings don't sync. ActiveCampaign's own listing names its "
                                            'Professional, Plus and Enterprise plans, and Calendly needs its Standard '
                                            "plan. Requires ActiveCampaign on the 'Plus' plan and Calendly on the "
                                            "'Standard' plan.",
                                 'sync': '1-way (Calendly → ActiveCampaign)'},
 'asana-and-notion': {'native': True,
                      'req': {'asana': 'Starter', 'notion': 'Business'},
                      'summary': "Notion's Asana connection shows live previews of Asana tasks in Notion pages, and "
                                 'database sync now runs through Notion Workers on Business or Enterprise plans after '
                                 'the legacy synced databases stopped updating on October 30, 2026. Requires Asana on '
                                 "the 'Starter' plan and Notion on the 'Business' plan.",
                      'sync': '1-way (Asana → Notion)'},
 'hubspot-and-mailchimp': {'native': True,
                           'req': {'hubspot': 'Free', 'mailchimp': 'Free'},
                           'summary': "HubSpot's Mailchimp Campaign Sync app sends campaign activity into HubSpot one "
                                      'way and is eligible on Mailchimp Free, Essentials and Standard; background '
                                      'two-way contact sync is a separate Data Sync app that needs Data Hub Starter. '
                                      "Requires HubSpot on the 'Free' plan and Mailchimp on the 'Free' plan.",
                           'sync': '1-way (HubSpot → Mailchimp)'},
 'pipedrive-and-mailchimp': {'native': True,
                             'req': {'mailchimp': 'Free', 'pipedrive': 'Growth'},
                             'summary': "Pipedrive's current Mailchimp sync runs through Outfunnel by Pipedrive and "
                                        'keeps contacts in step both ways; the older flow-based sync is being sunset '
                                        "and is not available to new users. Requires Pipedrive on the 'Growth' plan "
                                        "and Mailchimp on the 'Free' plan.",
                             'sync': '2-way'},
 'slack-and-notion': {'native': True,
                      'req': {'notion': 'Plus', 'slack': 'Free'},
                      'summary': 'Notion posts Slack notifications from buttons and database automations on paid '
                                 'Notion plans, and Slack users can create Notion pages and tasks from Slack with '
                                 "/notion commands; Slack's free plan is enough. Requires Slack on the 'Free' plan and "
                                 "Notion on the 'Plus' plan.",
                      'sync': '2-way'}}

FLOW32 = {'slack-and-notion': [('notion', 'slack', 'database automation notifications'),
                      ('slack', 'notion', 'pages and tasks created with /notion commands')]}
