"""2026-12-19/20: how-to-connect article sections for batch 2 (next 20 pair pages by impressions),
verified against vendor docs read Dec 19, 2026, plus the requirement corrections those checks forced
(Pipedrive + Calendly native Outfunnel, Salesforce + Mailchimp Beaufort 12, Pipedrive + Xero Cloudify,
HubSpot + Stripe direction, Pipedrive + QuickBooks invoicing bridge, Monday + QuickBooks native Ultimate
disclosure, ClickUp + Salesforce native beta disclosure, Intercom Essential repriced $39 -> $29/seat).
COPY34 entries carry article_checked, which switches pairfix.py to the article layout for these pairs."""

DATE34 = "2026-12-19"
# Intercom Essential re-read Dec 19, 2026: $29/seat monthly, $19 annual (site had $39/$29).
TOOL_TIERS34 = {
 "intercom": [{"tier_name": "Essential", "base": 0, "perSeat": 29, "annualPerSeat": 19, "minSeats": 1, "api": None},
              {"tier_name": "Advanced", "base": 0, "perSeat": 99, "annualPerSeat": 85, "minSeats": 1, "api": None}],
}
# Connector fees that are not Make: Beaufort 12 from $25/mo/org; Cloudify Starter $26/mo billed annually
# (monthly-billing price not published in the research, so both fields carry the annual rate, disclosed in copy).
MW34 = {"salesforce-and-mailchimp": (25, 25), "pipedrive-and-xero": (26, 26)}
FLOW34 = {"pipedrive-and-calendly": [("calendly", "pipedrive", "bookings create or update people, deals and activities")]}
VIA34 = {"salesforce-and-mailchimp": None}

COPY34 = {'airtable-and-quickbooks': {'answer': 'Not natively: no first-party Airtable → QuickBooks connector was '
                                       "found in either vendor's documentation. Airtable's own use-case "
                                       'material shows QuickBooks data reaching Airtable via Zapier, and '
                                       "QuickBooks' app store surfaces third-party bridges rather than an "
                                       'Airtable-built app. The practical route is middleware such as Make: '
                                       'build a scenario where an Airtable trigger (for example, a record '
                                       'reaching a ready to invoice state) runs QuickBooks actions such as '
                                       'creating a bill, credit memo, or customer. Each scenario is '
                                       'one-directional, trigger to action; a second scenario is needed for '
                                       'the reverse flow.',
                             'article_checked': '2026-12-19',
                             'checked': 'Dec 19, 2026',
                             'how': 'Only what you map moves: this is trigger-to-action automation, not a '
                                    'maintained two-way sync, so edits, deletions, and duplicates are your '
                                    "scenario's responsibility, and matching on stored QuickBooks IDs is "
                                    "essential. Make's Airtable-QuickBooks page lists QuickBooks actions "
                                    'including Create a Bill, Create a Credit Card Payment, and Create a '
                                    'Credit Memo, alongside Airtable record actions such as bulk create, '
                                    'update and upsert; invoice-creation module specifics were not verified '
                                    "from Make's own page.",
                             'limits': "Airtable API limits apply because Make's requests consume your "
                                       "workspace's Public API quota: the Team plan allows 100,000 API calls "
                                       'per workspace per month (Free: 1,000), with a rate limit of 5 '
                                       'requests per second per base on all plans; exceeding the Team cap '
                                       'throttles calls to 2 requests per second until the monthly reset. '
                                       'Polling-style triggers also consume calls even when nothing changes, '
                                       'so trigger frequency is a real cost driver at volume. Airtable Team '
                                       'is a quota and practicality choice, not a documented gate, since '
                                       'Make can connect to lower Airtable plans, and no vendor page states '
                                       "a minimum QuickBooks plan for Make's modules.",
                             'note': 'This page models Airtable Team with QuickBooks Simple Start plus Make: '
                                     '$288.59/mo for 10 seats, including Make at $10.59/mo. Airtable Team is '
                                     'modelled for its API quota (100,000 calls per workspace per month '
                                     'versus 1,000 on Free), not because Make requires it, and the '
                                     'QuickBooks Simple Start minimum is modelled rather than '
                                     'vendor-confirmed.',
                             'setup': ['Register for Make (new users start on a free account) and create a '
                                       "new scenario, Make's unit of automation, built from modules "
                                       'connected by field mapping.',
                                       'Add the Airtable module as the trigger and create the connection to '
                                       'your Airtable account, then select the base and table whose records '
                                       'should drive the flow.',
                                       "Add the QuickBooks module as the action (Make's Airtable-QuickBooks "
                                       'page lists actions including Create a Bill, Create a Credit Card '
                                       'Payment, and Create a Credit Memo, alongside Airtable record actions '
                                       'such as bulk create, update and upsert) and connect your QuickBooks '
                                       'Online company.',
                                       'Map Airtable fields to the QuickBooks fields: customer, amounts, '
                                       'dates, line items. Store the QuickBooks ID returned by the action '
                                       'back on the Airtable record (an Airtable update-record step) so '
                                       'later scenarios can match records instead of creating duplicates.',
                                       'Test with a single record, check the result in QuickBooks, then '
                                       'schedule and activate the scenario. If you also need QuickBooks → '
                                       'Airtable (for example payment status), build that as a separate '
                                       'scenario with QuickBooks as the trigger.'],
                             'setup_checked': 'Dec 19, 2026',
                             'setup_src': ('Make', 'https://www.make.com/integrations/airtable/quickbooks'),
                             'sources': [('Make: Airtable and QuickBooks integration',
                                          'https://www.make.com/integrations/airtable/quickbooks'),
                                         ('Airtable: Managing API call limits',
                                          'https://support.airtable.com/articles/7735693959-managing-api-call-limits-in-airtable')],
                             'top': True},
 'asana-and-salesforce': {'answer': 'Yes, natively — inside Asana, not Salesforce. The supported route is '
                                    'the Salesforce app in Asana, built on Asana Rules: a Salesforce record '
                                    'being created or updated triggers Asana actions such as creating a task '
                                    'and keeping its fields in sync. It is available on Asana Advanced, '
                                    'Enterprise and Enterprise+. The legacy Asana app on Salesforce '
                                    'AppExchange is deprecated and unsupported, so do not install that.',
                          'article_checked': '2026-12-19',
                          'checked': 'Dec 19, 2026',
                          'how': 'Direction is Salesforce to Asana: record events create or update tasks, '
                                 'add comments or collaborators, and mapped fields stay updated when '
                                 'Salesforce changes. Field mapping is 1-to-1, and concatenated '
                                 'text-plus-variable values do not update. Supported variable types include '
                                 'string, textarea and picklist, date and datetime, currency, integer, long, '
                                 'percent and rich textarea; single- and multi-select custom fields are not '
                                 'supported in field syncing. Linking a Salesforce record to a task requires '
                                 'OAuth authorisation plus access to that record, data moves via the '
                                 'Salesforce API, and there is no Asana-to-Salesforce write-back in this '
                                 'integration.',
                          'limits': 'Asana Advanced is the confirmed minimum on the Asana side. The '
                                    'Salesforce-side minimum edition is not stated on the Asana pages '
                                    'checked on Dec 19, 2026: the user creating rules must authorise via '
                                    'OAuth and hold Salesforce permissions including Customize Application, '
                                    'Run flows, Manage flows, Modify Metadata Through Metadata API '
                                    'Functions, and Enable System Mode Flow Activation, and whether '
                                    'Salesforce Professional alone provides those permissions and API '
                                    'access, or an add-on or higher edition is needed, is unverified.',
                          'note': 'This page models Asana Advanced with Salesforce Professional, a 10-seat '
                                  'total of $1,554.90/mo with no connector fee. Asana Advanced as the '
                                  "minimum is confirmed on Asana's app page; the Salesforce Professional "
                                  "assumption is not — Asana's pages name no minimum Salesforce edition, so "
                                  'treat the total as modelled, not verified as sufficient, until the '
                                  'Salesforce-side edition and API requirements are checked.',
                          'setup': ['Work with your Salesforce admin first: the user creating rules must '
                                    'authorise via OAuth into Salesforce and hold the Salesforce permissions '
                                    'Asana lists, including Customize Application, Run flows, Manage flows, '
                                    'Modify Metadata Through Metadata API Functions, and Enable System Mode '
                                    'Flow Activation. Asana recommends its detailed installation guide for '
                                    'this part.',
                                    'In an Asana project, click Customize, then Rules, then Add.',
                                    'Under external triggers, select the Salesforce trigger "Salesforce '
                                    'record created or updated" and set conditions: object (opportunity, '
                                    'account, case, campaign, custom objects, etc.), field, and value '
                                    'conditions such as stage or amount thresholds.',
                                    'Choose an action — for example "Create a task and keep in sync" — and '
                                    'map Salesforce fields to Asana task fields and custom fields.',
                                    'Click Publish rule. For stage-specific creation (only when an '
                                    'opportunity reaches Proposal, say), Asana requires two rules: one '
                                    'creation rule at that stage and a second background sync rule for all '
                                    'opportunities.'],
                          'setup_checked': 'Dec 19, 2026',
                          'setup_src': ('Asana help',
                                        'https://help.asana.com/s/article/salesforce-in-asana-rules'),
                          'sources': [('Asana: Salesforce app', 'https://asana.com/apps/salesforce'),
                                      ('Asana help: Salesforce in Asana Rules',
                                       'https://help.asana.com/s/article/salesforce-in-asana-rules')],
                          'top': True},
 'clickup-and-salesforce': {'answer': 'Two routes exist. The cheapest verified route is middleware: a Make '
                                      'scenario watches Salesforce and creates ClickUp tasks, and it runs on '
                                      'ClickUp Free. ClickUp also offers a native Salesforce Sync '
                                      'integration, but it is in beta and only on Business Plus, Enterprise '
                                      'and Max plans; it two-way syncs accounts and opportunities with '
                                      "ClickUp tasks. ClickUp's public integration page still pitches "
                                      'setting up "in minutes with Zapier", which suggests the native sync '
                                      'is not its mainstream route yet.',
                            'article_checked': '2026-12-19',
                            'checked': 'Dec 19, 2026',
                            'how': 'On the Make route, whatever you map syncs — typically new or updated '
                                   'Salesforce opportunities becoming ClickUp tasks. Each scenario run is '
                                   'one-way, trigger to action; reverse updates need a second scenario, and '
                                   'there is no continuous two-way sync. On the native beta route, '
                                   'Salesforce accounts (only if related to an opportunity) and '
                                   'opportunities become tasks in a new Salesforce Space; account and '
                                   'opportunity names and opportunity statuses sync both ways, other fields '
                                   'land in the task description, creating a task in those Lists creates the '
                                   'Salesforce record and vice versa, the initial sync can take hours, and '
                                   'deleting a synced task stops sync without deleting the Salesforce '
                                   'record.',
                            'limits': 'The native Salesforce Sync is beta-only and gated to ClickUp Business '
                                      'Plus, Enterprise and Max, and it needs a ClickUp account whose email '
                                      'matches a Salesforce user with API access and full account and '
                                      'opportunity permissions. Whether Salesforce Professional includes '
                                      'that API access without an add-on was not confirmed on the pages '
                                      "checked on Dec 19, 2026, and neither were Make's operation limits at "
                                      "the modelled tier; Make volume is bounded by your Make plan's "
                                      'operations.',
                            'note': 'This page models the Make route: ClickUp Free with Salesforce '
                                    'Professional (modelled with the $25/user/mo API add-on) plus Make at '
                                    '$10.59/mo, a 10-seat total of $1,260.59/mo. That remains cheaper than '
                                    "the native beta sync, which would replace Make's fee with a ClickUp "
                                    'Business Plus or higher upgrade for every seat; the native route is '
                                    'disclosed here but not modelled in the total.',
                            'setup': ['For the Make route modelled here, register for Make and create a '
                                      'scenario, or start from Make\'s template "Create ClickUp tasks from '
                                      'new opportunities in Salesforce".',
                                      'Connect your Salesforce account as the trigger (for example, watch '
                                      'records created or updated in the Opportunity object) and your '
                                      'ClickUp account as the action (create a task in a chosen list).',
                                      'Map Salesforce fields (opportunity name, stage, amount, close date) '
                                      'into the ClickUp task, test with one record, then turn the scenario '
                                      'on.',
                                      'For the native beta route instead, a Workspace owner or admin on '
                                      "Business Plus or above opens ClickUp's App Center, selects Salesforce "
                                      'Sync, and submits the beta "Contact Us" form.',
                                      'Once accepted, click Manage, then Sign In with Salesforce, then '
                                      'Connect, then Start Sync, using a ClickUp account whose email matches '
                                      'a Salesforce user with API access and full account and opportunity '
                                      'permissions.'],
                            'setup_checked': 'Dec 19, 2026',
                            'setup_src': ('Make', 'https://www.make.com/integrations/clickup/salesforce'),
                            'sources': [('ClickUp: Salesforce integration',
                                         'https://clickup.com/integrations/salesforce'),
                                        ('ClickUp help: Salesforce Sync integration',
                                         'https://help.clickup.com/hc/en-us/articles/29231790107031-Salesforce-Sync-integration'),
                                        ('Make: ClickUp and Salesforce',
                                         'https://www.make.com/integrations/clickup/salesforce')],
                            'top': True},
 'clickup-and-slack': {'answer': "Yes. ClickUp's native Slack integration works on every ClickUp plan, "
                                 'including Free, with no middleware fee. It is two-way in effect: ClickUp '
                                 'activity posts into Slack channels, and tasks can be created or commented '
                                 'on from Slack. A ClickUp Workspace connects to only one Slack workspace at '
                                 'a time.',
                       'article_checked': '2026-12-19',
                       'checked': 'Dec 19, 2026',
                       'how': 'ClickUp Spaces, Folders, Subfolders and Lists can sync activity to Slack '
                              'channels; personal connections support public and private channels, while '
                              'Workspace connections support public channels only. From Slack you can create '
                              'ClickUp tasks, add a Slack message as a task comment, and see previews of '
                              'task and Doc links, although private-task links posted in a channel are '
                              'visible to everyone in it. Guests and limited members cannot use the '
                              'integration. ClickUp Brain in Slack is a paid-plan feature, so the free route '
                              'excludes it. Connected Search can index selected public channels back up to '
                              'one year, with indexing taking up to 24 hours, and new Slack channels may '
                              'take about 5 minutes to appear in ClickUp.',
                       'limits': 'A ClickUp Workspace connects to only one Slack workspace at a time, '
                                 'Workspace connections sync to public channels only, and guests and limited '
                                 'members cannot use the integration. ClickUp Brain in Slack needs a paid '
                                 "ClickUp plan, so it is not part of the $0 route. ClickUp's docs name no "
                                 'minimum Slack plan, so this page models Slack Free.',
                       'note': 'ClickUp confirms the Slack integration is available on every ClickUp plan, '
                               'and the Slack Marketplace listing confirms it is free for all ClickUp plans '
                               'including Free Forever, so this page models ClickUp Free with Slack Free: '
                               "$0/mo for 10 seats, with no connector fee. ClickUp's docs do not state a "
                               'minimum Slack plan, so Slack Free rests on the absence of a stated '
                               'requirement rather than an explicit vendor guarantee. ClickUp Brain in Slack '
                               'is a paid-plan feature and is excluded from this total.',
                       'setup': ['In ClickUp, open the App Center, search for Slack and select it.',
                                 'Select the Personal or Workspace tab (only Workspace owners and admins can '
                                 'enable a Workspace connection), click Connect, sign in to Slack to '
                                 'authorize access, and click Done.',
                                 'To sync activity, on the App Center Slack page click Add next to Sync '
                                 'ClickUp Activity to Channels, using the Workspace tab for a Workspace '
                                 'connection.',
                                 'Select a Space, Folder, Subfolder or List, then select the Slack channel '
                                 'that should receive activity messages.',
                                 'Choose the activity types to send, such as new tasks, status changes, '
                                 'comments, attachments and assignee changes, and options such as Assigned '
                                 'to me and Include Private. For a private channel under a personal '
                                 'connection, give ClickUp access with the /invite @ClickUp command in '
                                 'Slack.'],
                       'setup_checked': 'Dec 19, 2026',
                       'setup_src': ('ClickUp',
                                     'https://help.clickup.com/hc/en-us/articles/6304922742295-Intro-to-the-integration-with-Slack'),
                       'sources': [('ClickUp: Intro to the integration with Slack',
                                    'https://help.clickup.com/hc/en-us/articles/6304922742295-Intro-to-the-integration-with-Slack'),
                                   ('ClickUp: Connect an app',
                                    'https://help.clickup.com/hc/en-us/articles/31096074478359-Connect-an-app'),
                                   ('ClickUp: Sync ClickUp activity with Slack channels',
                                    'https://help.clickup.com/hc/en-us/articles/6304985978903-Sync-ClickUp-activity-with-Slack-channels')],
                       'top': True},
 'freshdesk-and-slack': {'answer': 'Yes. Install the Freshdesk app in Slack: ticket notifications land in '
                                   'mapped Slack channels, agents can create and update tickets without '
                                   'leaving Slack, and thread replies sync back to Freshdesk as private '
                                   'notes — a genuinely two-way setup. The catch is on the Freshdesk side: '
                                   'the installer needs Freshdesk admin privileges and a Freshdesk plan with '
                                   'API access, which this page models as Freshdesk Growth with Slack Free.',
                         'article_checked': '2026-12-19',
                         'checked': 'Dec 19, 2026',
                         'how': 'Mapped channels receive notifications on new tickets and ticket updates. '
                                'Agents click Collaborate to pull other Slack members (who do not need '
                                'Freshdesk accounts) into a ticket thread; replies in that thread are added '
                                'to Freshdesk as a private note with a link back to the Slack thread. In the '
                                'other direction, a reply or private note in Freshdesk sends a notification '
                                'to the mapped Slack channel, but notes and replies from Freshdesk to Slack '
                                'are truncated to 250 characters, and inline images and attachments sync as '
                                'links. Agents can quick-update agent, group, status and priority from Slack '
                                'with the Update button, create tickets from messages, shortcuts or the '
                                'search bar, and see their open and pending tickets on the app home tab. '
                                'There is no limit on how many Slack members can collaborate on a ticket.',
                         'limits': "Freshdesk's API rate-limit table gives the Free plan 0 API calls per "
                                   'minute and Growth 100 per minute, and the Slack app FAQ says "all plans '
                                   'providing API access", which supports Growth as the Freshdesk minimum. '
                                   "Slack's marketplace listing states no Slack plan requirement in the page "
                                   "text we could read, so Slack Free eligibility is this page's model, not "
                                   'vendor-confirmed. One Slack channel cannot map to multiple Freshdesk '
                                   'groups (the mapping is one channel per group), ticket filtering is by '
                                   'priority only, non-agents cannot update tickets, updates can take up to '
                                   '5 minutes to appear in Slack, and tickets cannot be linked to each other '
                                   'in Slack. Freshdesk also has an older Slack app for custom-event '
                                   'notifications; running both means duplicate notifications, and Freshdesk '
                                   'recommends against it.',
                         'note': 'This page models Freshdesk Growth with Slack Free: $230/mo for 10 seats, '
                                 "with no connector fee. Growth is supported by Freshdesk's own API "
                                 "rate-limit table (Free gets 0 API calls per minute, Growth 100); Slack's "
                                 'listing states no Slack plan requirement, so the Free floor on the Slack '
                                 'side is not vendor-confirmed.',
                         'setup': ['Log in to your Slack workspace, open Apps in the left pane, search for '
                                   '"Freshdesk" and click Add, then "Add to Slack". The installer needs '
                                   'Freshdesk admin privileges and a Freshdesk plan with API access.',
                                   'Click Allow on the permission request.',
                                   'From the app home page, open Settings and click Proceed to link your '
                                   'Freshdesk domain.',
                                   'Enter your Freshdesk domain (for example company.freshdesk.com) and a '
                                   'valid Freshdesk API key, then click OK.',
                                   'In Settings, map Freshdesk groups to Slack channels with Connect, so '
                                   'ticket notifications post to the right channels. Public and private '
                                   'channels both work, but you can only map private channels you belong to. '
                                   'This adds the Freshdesk bot to the channel; it can read and write only '
                                   'where it is added. You can optionally push only tickets of a chosen '
                                   'priority.',
                                   'Each agent then connects their own account: Apps, then Freshdesk, then '
                                   'Settings, and enter their own Freshdesk API key. Only Freshdesk admins '
                                   'can change the group-to-channel mapping.'],
                         'setup_checked': 'Dec 19, 2026',
                         'setup_src': ('Freshdesk',
                                       'https://support.freshdesk.com/support/solutions/articles/50000001687-simplifying-collaboration-using-the-latest-slack-app'),
                         'sources': [('Freshdesk: Simplifying collaboration using the latest Slack app',
                                      'https://support.freshdesk.com/support/solutions/articles/50000001687-simplifying-collaboration-using-the-latest-slack-app'),
                                     ('Freshdesk: What are the rate limits for the API calls to Freshdesk?',
                                      'https://support.freshdesk.com/support/solutions/articles/225439-what-are-the-rate-limits-for-the-api-calls-to-freshdesk'),
                                     ('Slack Marketplace: Freshdesk',
                                      'https://slack.com/marketplace/AV2AU01M2')],
                         'top': True},
 'hubspot-and-airtable': {'answer': 'Yes, but with a catch. HubSpot builds and certifies an Airtable app for '
                                    'its Data Sync engine that can sync records two-way in near real time '
                                    'with custom field mappings and historical backfill, but activating the '
                                    'sync requires a paid Data Hub Starter subscription. You can install the '
                                    'app and try field mappings without it; the sync will not turn on. A '
                                    'separate one-way alternative is HubSpot Workflows, which can create '
                                    'Airtable rows from HubSpot triggers, with no flow back from Airtable.',
                          'article_checked': '2026-12-19',
                          'checked': 'Dec 19, 2026',
                          'how': "Airtable's help page describes two use cases, contacts and companies, "
                                 "while HubSpot's marketplace listing shows a wider shared-data table "
                                 '(contacts, companies, products, calls, email activities, meetings, notes, '
                                 'tasks, tickets, plus deals, invoices and orders), so object coverage '
                                 "appears to have expanded beyond Airtable's documentation. Matching is by "
                                 'email for contacts and name/domain for companies; duplicate identifiers '
                                 'mean only the first record syncs. Filters only limit the initial sync; '
                                 'once a record is synced it keeps syncing. Deleted records can be resynced '
                                 'or restored from the sync health view, and after the initial sync, records '
                                 'sync within about 10 minutes of a change.',
                          'limits': 'A paid Data Hub Starter subscription is required to activate the sync, '
                                    'and custom field mappings also require a paid Data Hub subscription. On '
                                    'the Airtable side, third-party API usage counts against your workspace '
                                    'quota: Free allows only 1,000 API calls per workspace per month, which '
                                    'a busy two-way sync can exhaust. Exact direction support per object was '
                                    "not fully legible in HubSpot's fetched listing.",
                          'note': 'This page models HubSpot Starter with Airtable Free at $200/mo for 10 '
                                  'seats, but that $200 does not include the required paid Data Hub Starter '
                                  'subscription, so the true cost of a working two-way sync is higher and '
                                  'the sync will not activate without Data Hub Starter. The Data Hub Starter '
                                  'price was not verified for this page, so no corrected total is shown.',
                          'setup': ['Prepare the Airtable table first: HubSpot requires a Last modified time '
                                    'field (keep the default All editable fields and Include a time field '
                                    'settings), an Email field in email format if you are syncing contacts, '
                                    'and text fields formatted as Single line text to map to HubSpot '
                                    'properties.',
                                    'In HubSpot (Super Admin or App Marketplace permission required), open '
                                    'the Marketplace, search for the Airtable app, click Install, log in to '
                                    'Airtable, review permissions and click Allow.',
                                    'Go to Settings, then Integrations, then Connected Apps, open the '
                                    'Airtable app and click Set up your sync.',
                                    'Select the Airtable table and the corresponding HubSpot object (HubSpot '
                                    'recommends an object for spreadsheet-style apps; you can override it).',
                                    'Choose the sync direction: two-way, only to HubSpot, or only to '
                                    'Airtable. Set the data-conflict rule for which app wins when values '
                                    'disagree.',
                                    'Review field mappings and add custom mappings if needed (custom '
                                    'mappings also require a paid Data Hub subscription).',
                                    'On the Limit page, set filters for which records sync in each '
                                    'direction, then review and click Save and sync. The initial sync '
                                    'indexes existing records in both apps and HubSpot emails you when it '
                                    'completes; after that, records sync within about 10 minutes of a '
                                    'change. Activating the sync requires a paid Data Hub Starter '
                                    'subscription.'],
                          'setup_checked': 'Dec 19, 2026',
                          'setup_src': ('HubSpot',
                                        'https://knowledge.hubspot.com/integrations/connect-and-use-hubspot-data-sync'),
                          'sources': [('HubSpot Marketplace: Airtable Data Sync app',
                                       'https://ecosystem.hubspot.com/marketplace/apps/airtable-data-sync4'),
                                      ('Airtable: Integrating HubSpot with Airtable',
                                       'https://support.airtable.com/docs/integrating-hubspot-with-airtable'),
                                      ('HubSpot: Connect and use HubSpot Data Sync',
                                       'https://knowledge.hubspot.com/integrations/connect-and-use-hubspot-data-sync'),
                                      ('HubSpot: Data Sync authentication',
                                       'https://knowledge.hubspot.com/integrations/data-sync-authentication'),
                                      ('Airtable: Managing API call limits',
                                       'https://support.airtable.com/articles/7735693959-managing-api-call-limits-in-airtable')],
                          'top': True},
 'hubspot-and-asana': {'answer': 'Yes, natively, but it is a one-way task-creation bridge, not a data sync. '
                                 'HubSpot\'s Asana app adds a "Create an Asana task" workflow action: when a '
                                 'HubSpot record meets your workflow trigger, for example a deal or ticket '
                                 'closes, HubSpot creates a follow-up task in Asana. Nothing flows back from '
                                 'Asana into HubSpot, and there is no contact, deal or task synchronisation.',
                       'article_checked': '2026-12-19',
                       'checked': 'Dec 19, 2026',
                       'how': 'Only task creation syncs, HubSpot to Asana, through the workflow action; '
                              "HubSpot's marketplace listing describes the shared data simply as Tasks and "
                              'Workflows. The Asana user who authorises the connection is added as a '
                              'collaborator on every task the workflow creates, and that user must be a '
                              'collaborator on an Asana project for the project to appear in HubSpot. '
                              'Private Asana projects do not appear in HubSpot at all.',
                       'limits': 'Workflows themselves require a HubSpot Professional or Enterprise '
                                 "subscription, which is the real plan gate on the HubSpot side. HubSpot's "
                                 'marketplace listing still names the legacy Asana plans Premium, Business '
                                 'and Enterprise; Premium was renamed Starter, so Asana Starter is the '
                                 "minimum this page models. Reviews on HubSpot's own listing complain about "
                                 'no dynamic due dates, no custom property mapping and no subtasks — those '
                                 'are user-reported limits, not vendor-confirmed specs, and the HubSpot help '
                                 'page checked on Dec 19, 2026 does not enumerate exactly which task fields '
                                 'the workflow action can set.',
                       'note': 'The native Asana action runs inside HubSpot workflows, which need HubSpot '
                               'Professional — cheapest as Smart CRM Professional at $50/seat/mo — so this '
                               'page models HubSpot Professional with Asana Starter: $634.90/mo for 10 '
                               'seats, with no connector fee. Tasks only flow one way, from HubSpot to '
                               'Asana.',
                       'setup': ['Connect Asana to HubSpot from the App Marketplace or from within a '
                                 'workflow, authorising with the Asana user who should own the connection — '
                                 'that user is added as a collaborator on every task the workflow creates.',
                                 'In HubSpot, go to Automation, then Workflows, and open an existing '
                                 'workflow or create a new one, setting its enrollment trigger: the HubSpot '
                                 'event that should spawn work, such as a deal closing. You need Super Admin '
                                 'or Workflows permissions to use the workflows tool.',
                                 'Click the + icon to add an action and select "Create an Asana task".',
                                 'Configure the action (project and task details), click Save, then turn the '
                                 'workflow on.'],
                       'setup_checked': 'Dec 19, 2026',
                       'setup_src': ('HubSpot',
                                     'https://knowledge.hubspot.com/workflows/create-asana-tasks-with-workflows'),
                       'sources': [('HubSpot: Create Asana tasks with workflows',
                                    'https://knowledge.hubspot.com/workflows/create-asana-tasks-with-workflows'),
                                   ('HubSpot Marketplace: Asana',
                                    'https://ecosystem.hubspot.com/marketplace/listing/asana')],
                       'top': True},
 'hubspot-and-monday': {'answer': "Yes. monday.com's own HubSpot integration syncs HubSpot contacts, "
                                  'companies and deals into monday.com boards, one-way from HubSpot to '
                                  'monday.com. It needs monday.com Standard, Pro or Enterprise and a HubSpot '
                                  'Super Admin to set up. A separate HubSpot-built Data Sync app offers '
                                  'two-way sync, but it requires HubSpot Data Hub Starter or above to '
                                  'activate, so it is not the free route modelled here.',
                        'article_checked': '2026-12-19',
                        'checked': 'Dec 19, 2026',
                        'how': 'Changes to non-custom (default) HubSpot fields are reflected in monday.com. '
                               'Full-sync fields are narrow: for companies, domain name and name; for deals, '
                               'deal name, pipeline, deal stage, amount, close date and deal owner (mapped '
                               'as the owner ID, not the name); for contacts, email, first name, last name, '
                               'contact owner and job title. All fields, including custom fields, can be '
                               'mapped onto a new monday.com item, but ongoing sync occurs only for '
                               'non-custom fields. monday.com recommends no more than one HubSpot template '
                               'per board (extra templates can go on other boards), connecting the same '
                               'HubSpot portal to multiple monday.com users or accounts is not supported, '
                               "and the integration is not available on monday.com's AU server.",
                        'limits': 'The monday.com-built route modelled here is one-way, HubSpot to '
                                  'monday.com, and ongoing sync covers non-custom HubSpot fields only. '
                                  'Two-way sync is a separate HubSpot Data Sync app that requires Data Hub '
                                  "Starter or above. Neither monday.com's help article nor the "
                                  'monday.com-built Marketplace listing states a minimum HubSpot plan, so '
                                  'this page models HubSpot Free; a HubSpot Super Admin is required to set '
                                  'the integration up.',
                        'note': 'This page models HubSpot Free with monday.com Standard: $140/mo for 10 '
                                "seats, with no connector fee. monday.com's Standard minimum is verified in "
                                "monday.com's own help article; neither that article nor the "
                                'monday.com-built Marketplace listing states a minimum HubSpot plan, so '
                                'HubSpot Free is the modelled assumption rather than a vendor-confirmed '
                                'minimum. The separate two-way HubSpot Data Sync app requires Data Hub '
                                'Starter or above and is not the route priced here.',
                        'setup': ['In monday.com, open the board that should receive HubSpot data and click '
                                  'Integrate at the upper right.',
                                  'From the board Automations page, search for or scroll to the HubSpot '
                                  'integration and click it.',
                                  'Choose one of the templates offered, for contacts, companies or deals.',
                                  'Connect your monday.com account to your HubSpot account when prompted, '
                                  'logging in to HubSpot as a Super Admin.',
                                  'Customize the template and map the HubSpot contact, company or deal '
                                  'fields onto monday.com board columns.',
                                  'Finish setup. monday.com automatically adds an integration column to the '
                                  'board that maintains the connection and cannot be edited.'],
                        'setup_checked': 'Dec 19, 2026',
                        'setup_src': ('monday.com',
                                      'https://support.monday.com/hc/en-us/articles/360010254440-HubSpot-Integration'),
                        'sources': [('monday.com: HubSpot Integration',
                                     'https://support.monday.com/hc/en-us/articles/360010254440-HubSpot-Integration'),
                                    ('HubSpot Marketplace: monday.com',
                                     'https://ecosystem.hubspot.com/marketplace/listing/monday-com-203938'),
                                    ('HubSpot Marketplace: monday.com Data Sync',
                                     'https://ecosystem.hubspot.com/marketplace/listing/mondaycom-data-sync')],
                        'top': True},
 'hubspot-and-stripe': {'answer': 'Yes, natively, but there are two different HubSpot routes and they are '
                                  'not interchangeable. Connecting Stripe as a payment processor lets you '
                                  'collect one-time and recurring payments from HubSpot contracts, invoices, '
                                  'payment links, quotes and subscriptions. The separate HubSpot-built '
                                  'Stripe Data Sync app syncs Stripe records into HubSpot without enabling '
                                  'payment processing. Only customers and contacts sync both ways; the other '
                                  'synced objects flow one way, from Stripe to HubSpot, and the payments '
                                  'route carries transaction fees, so neither route is simply free two-way '
                                  'sync.',
                        'article_checked': '2026-12-19',
                        'checked': 'Dec 19, 2026',
                        'how': 'In the Data Sync app, Stripe Customers and HubSpot Contacts sync '
                               'bi-directionally, while Invoices, Products, Subscriptions (to custom '
                               'objects), Stripe data (to Data Studio) and Payment Transactions (to custom '
                               'objects) sync one way, from Stripe to HubSpot. Historical data syncs first, '
                               'then updates. On the payments route, invoices and subscriptions created in '
                               'HubSpot are not created in Stripe, although the gross amount and fees for '
                               'collected payments do sync to Stripe. HubSpot payments and Stripe cannot '
                               'both be connected at once; disconnecting one to connect the other cancels '
                               'HubSpot-managed subscriptions.',
                        'limits': 'Custom field mappings in Data Sync need Operations/Data Hub Starter or '
                                  'above, and syncing Subscriptions requires Enterprise, because it uses '
                                  'custom objects. The payments route allows one Stripe account per HubSpot '
                                  'account and vice versa, all Brands must use that account, and sandbox, '
                                  'developer and partner-demo accounts cannot be connected. Stripe payment '
                                  'processing is unavailable in several countries, including India, Brazil, '
                                  'Indonesia, Malaysia, Nigeria, South Africa, Thailand and the UAE. '
                                  'Creating and editing quotes needs a Revenue Hub subscription and seat, '
                                  'and payment workflows need Professional or Enterprise. The HubSpot '
                                  'processor page checked on Dec 19, 2026 does not state a minimum HubSpot '
                                  'plan for connecting Stripe as a payment processor.',
                        'note': 'This page models HubSpot Free with Stripe Standard, a 10-seat total of '
                                '$0/mo with no connector fee — but that excludes transaction costs. '
                                'Collecting payments through Stripe in HubSpot adds a 0.75% HubSpot platform '
                                "fee on top of Stripe's own processing fees (other fees and taxes may "
                                'apply), and that payments route is unavailable in India, among other '
                                "countries. Data Sync's default mappings may fit the $0 model, but custom "
                                'mappings force Data Hub Starter or above and subscription sync forces '
                                'Enterprise.',
                        'setup': ['For payments, in HubSpot go to Revenue, then Payments, and click Set up '
                                  'payments.',
                                  'Choose "Integrate with a Stripe payment processing account", select your '
                                  'country, agree to the Stripe Payment Processing Terms, and continue.',
                                  "On Stripe's screens, log in, complete two-factor authentication, pick or "
                                  'register your business, review your details and click Agree and submit; '
                                  'you are returned to HubSpot.',
                                  'Configure account currencies, payment methods (cards, and bank debit or '
                                  'BNPL where your Stripe merchant location allows) and the buyer checkout '
                                  'experience.',
                                  'For data sync instead, as a Super Admin or a user with App Marketplace '
                                  'permissions, open the HubSpot Marketplace, search for Stripe, click '
                                  'Install, log in to Stripe and Allow access.',
                                  'In Settings, then Integrations, then Connected Apps, open Stripe and '
                                  'click Set up your sync.',
                                  'Choose each object pair, set its direction, review the default field '
                                  'mappings and sync rules and filters, then save and sync.'],
                        'setup_checked': 'Dec 19, 2026',
                        'setup_src': ('HubSpot',
                                      'https://knowledge.hubspot.com/payment-processing/connect-your-stripe-account-as-a-payment-processor-in-hubspot'),
                        'sources': [('HubSpot: Connect Stripe as a payment processor',
                                     'https://knowledge.hubspot.com/payment-processing/connect-your-stripe-account-as-a-payment-processor-in-hubspot'),
                                    ('HubSpot Marketplace: Stripe Data Sync',
                                     'https://ecosystem.hubspot.com/marketplace/listing/stripe-data-sync'),
                                    ('HubSpot: Use Stripe with HubSpot',
                                     'https://knowledge.hubspot.com/payment-processing/use-stripe-with-hubspot'),
                                    ('HubSpot: Connect and use HubSpot Data Sync',
                                     'https://knowledge.hubspot.com/integrations/connect-and-use-hubspot-data-sync')],
                        'top': True},
 'intercom-and-hubspot': {'answer': "Yes. Install Intercom's HubSpot app: it sends Intercom leads and their "
                                    'conversations into HubSpot as contacts and timeline activities, and '
                                    'surfaces HubSpot data (owner, lifecycle stage, deal status) inside the '
                                    'Intercom inbox. You need admin access in HubSpot, and data is written '
                                    'mainly one way, Intercom to HubSpot.',
                          'article_checked': '2026-12-19',
                          'checked': 'Dec 19, 2026',
                          'how': 'Leads become HubSpot contacts, qualification details map to contact '
                                 'properties, and conversation transcripts appear as activities on the '
                                 'contact timeline. The Intercom owner becomes the HubSpot owner if that '
                                 'person exists in HubSpot; if there is no Intercom owner and you create the '
                                 "contact manually, you become the owner. HubSpot's marketplace listing also "
                                 'lists stage syncing to contact properties and status to deal properties. '
                                 'Timing matters: end-user replies sync in real time, but teammate replies '
                                 'only sync once the conversation is closed. Only one-on-one conversations '
                                 'show in HubSpot — emails sent in a Series are mass outbound and do not '
                                 'appear. Syncing Intercom conversation fields (such as the conversation '
                                 'rating updated date) to HubSpot is not available in the app; Intercom '
                                 'suggests Zapier or webhooks plus the HubSpot API for that. Uninstalling '
                                 'stops new syncing but deletes nothing in either app. HubSpot data is also '
                                 'displayed inside Intercom, so the one-way label describes the write '
                                 'direction, not everything you see.',
                          'limits': 'You need admin access in HubSpot to install. Neither vendor page we '
                                    "checked states the minimum HubSpot plan, and Intercom's current plan "
                                    'page gates the Salesforce and Marketo integrations to Advanced and '
                                    'above without mentioning HubSpot at all, so this page models Intercom '
                                    'Essential plus HubSpot Free without either minimum being '
                                    'vendor-confirmed; the HubSpot workflow-trigger feature in particular '
                                    "may need a paid HubSpot plan. HubSpot's marketplace listing still names "
                                    'old Intercom plans (Starter, Support, Engage, Convert), so it is stale '
                                    'on plan names.',
                          'note': "Intercom's plan page lists Essential at $29/seat/mo on monthly billing, "
                                  'so this page models Intercom Essential with HubSpot Free: $290/mo for 10 '
                                  'seats, with no connector fee. That corrects the $390/mo this page '
                                  'previously showed. Neither vendor states the minimum plan on its side, so '
                                  "the Essential and Free floors are this page's model, not vendor-confirmed "
                                  'requirements.',
                          'setup': ['Make sure you have admin access in your HubSpot account — Intercom '
                                    'lists this as the prerequisite.',
                                    "Install the HubSpot app from Intercom's App Store (App Store, then "
                                    'HubSpot) and follow the on-screen prompts to connect your HubSpot '
                                    'account. Intercom\'s help article has an "Install the HubSpot app" '
                                    'section, but the detailed install clicks did not render in the page '
                                    'text we could read, so follow the prompts rather than a click-by-click '
                                    'list.',
                                    'Open App Store, then HubSpot, then Settings and choose how leads are '
                                    'sent: enable "Automatic contact creation" to create a HubSpot contact '
                                    'for every Intercom lead and user with an email address, or leave it off '
                                    'and create contacts manually with the "Create contact" button in the '
                                    'HubSpot app card next to a conversation in the inbox.',
                                    'In the same settings, open "Map data sent to HubSpot" and map any extra '
                                    'Intercom qualification attributes to HubSpot contact attributes.',
                                    'Optional: use the Automation Basics "Qualify leads" tool to create '
                                    'HubSpot contacts automatically as a follow-up action when a lead is '
                                    'qualified.',
                                    'Optional: in HubSpot, build workflows triggered by Intercom '
                                    'conversations — choose "Intercom conversation" under "Intercom '
                                    'triggers" and filter on things like transcript keywords (for example, '
                                    'only conversations where the transcript contains "pricing").'],
                          'setup_checked': 'Dec 19, 2026',
                          'setup_src': ('Intercom',
                                        'https://www.intercom.com/help/en/articles/2128216-hubspot-app'),
                          'sources': [('Intercom: HubSpot app',
                                       'https://www.intercom.com/help/en/articles/2128216-hubspot-app'),
                                      ('HubSpot Marketplace: Intercom',
                                       'https://ecosystem.hubspot.com/marketplace/listing/intercom'),
                                      ('Intercom: Fin and Intercom plans explained',
                                       'https://www.intercom.com/help/en/articles/18348339-fin-and-intercom-plans-explained')],
                          'top': True},
 'intercom-and-salesforce': {'answer': "Yes. Intercom's own Salesforce app syncs leads, users and contacts "
                                       'and their attributes between the two, in a direction you choose per '
                                       'attribute, and can log conversations as Salesforce tasks and create '
                                       'cases. It requires Intercom Advanced or Expert. On the Salesforce '
                                       'side it needs an edition with API access: Enterprise or Unlimited, '
                                       'or Professional only with the paid Web Services API add-on.',
                             'article_checked': '2026-12-19',
                             'checked': 'Dec 19, 2026',
                             'how': 'Mapped attributes stay in sync automatically as they change in either '
                                    'system, subject to data-type compatibility: for example Salesforce '
                                    'string, picklist and email fields map to Intercom Text, boolean to '
                                    'true/false, numeric and currency to Number or Decimal, and datetime and '
                                    'date to Date. Reference-type fields sync as the raw Reference ID, not '
                                    'the referenced value. Duplicates resolve by priority: Intercom Users '
                                    'over Leads, Salesforce Contacts over Leads, then most recently updated. '
                                    'Salesforce lead owners are auto-mapped to Intercom teammate profiles. '
                                    'Attribute sync is per-attribute one-way, because you pick the direction '
                                    'for each attribute, so two-way means both directions are available '
                                    'across attributes, not bidirectional sync of the same field.',
                             'limits': 'The Salesforce integration is included on Intercom Advanced and '
                                       'Expert, not Essential. Salesforce Professional does not include API '
                                       'access by default, so Professional works only with the paid Web '
                                       'Services API add-on; otherwise Enterprise or Unlimited is required. '
                                       'Sync direction is chosen per attribute, so the same field does not '
                                       'sync both ways, and reference-type fields sync as raw IDs rather '
                                       'than the referenced values.',
                             'note': 'This page models Intercom Advanced ($99/seat/mo on monthly billing) '
                                     'with Salesforce Professional: $2,240/mo for 10 seats, with no '
                                     'connector fee. The Salesforce line already includes the paid Web '
                                     'Services API add-on Professional needs for API access, modelled at '
                                     '$25/user/mo on top of the $100/user plan. Enterprise or Unlimited '
                                     'include API access but cost more per seat, so Professional plus the '
                                     'add-on is the cheapest working route modelled here.',
                             'setup': ['Confirm the prerequisites first: Intercom Advanced or Expert '
                                       '(sandbox installs need Expert and a test workspace), a Salesforce '
                                       'edition with API access, and a regular, not API-only, Salesforce '
                                       'user with API Enabled, View All Data, and read/write access to '
                                       "Leads, Contacts, Accounts and Tasks. Intercom's help page did not "
                                       'expose its exact install click-path in the text checked, so the '
                                       'install step below is written only at the level verified.',
                                       'Install the Salesforce app in Intercom and connect the Salesforce '
                                       'user. To change the connected user later, disconnect and reconnect '
                                       'as the new user; do not uninstall, which clears attribute mappings.',
                                       'Map leads and contacts, either by a unique identifier present in '
                                       'both systems (recommended; only Salesforce email or text fields are '
                                       'supported as the identifier) or by email address, then save '
                                       'settings.',
                                       'Map attributes: select the leads or contacts tab, click Map new '
                                       'attribute, choose the Intercom attribute and Salesforce field with '
                                       'compatible data types, choose the sync direction (Intercom to '
                                       'Salesforce or Salesforce to Intercom), set any do-not-sync '
                                       'conditions, and click Add.',
                                       'Click Save settings. The workspace admin is emailed when the initial '
                                       'sync completes.',
                                       'Optionally enable automatic conversation-to-task creation under App '
                                       'Store, then Salesforce, then Settings, and configure case creation '
                                       'using a custom form or Salesforce Case Record Type layouts.'],
                             'setup_checked': 'Dec 19, 2026',
                             'setup_src': ('Intercom',
                                           'https://www.intercom.com/help/en/articles/4497943-install-salesforce-integration'),
                             'sources': [('Intercom: Install the Salesforce integration',
                                          'https://www.intercom.com/help/en/articles/4497943-install-salesforce-integration'),
                                         ('Intercom: Fin and Intercom plans explained',
                                          'https://www.intercom.com/help/en/articles/18348339-fin-and-intercom-plans-explained')],
                             'top': True},
 'monday-and-quickbooks': {'answer': 'There are two routes. Via Make, the route costed on this page, you '
                                     'build a trigger-to-action scenario, for example a monday.com item '
                                     'event creating a QuickBooks customer, invoice or bill, on monday.com '
                                     'Standard plus QuickBooks Simple Start plus a Make plan. But monday.com '
                                     'also has its own native QuickBooks integration, gated to the Ultimate '
                                     'plan, which sends customers from monday.com to QuickBooks and brings '
                                     'invoices and products and services back into monday.com.',
                           'article_checked': '2026-12-19',
                           'checked': 'Dec 19, 2026',
                           'how': 'Native sync is split-direction, not full two-way: monday.com to '
                                  'QuickBooks carries Customer fields only (display name required; title, '
                                  'bill-to email, phone, company, open balance, billing address, city, '
                                  'postal code and country/state optional), while QuickBooks to monday.com '
                                  'carries Invoice fields (balance, currency, customer, discount, document '
                                  'number, shareable link, private note, total and tax) and Product/Service '
                                  'fields (description, name, price, quantity on hand, SKU and type). '
                                  'Supported monday.com column types outbound are text, date, email, '
                                  'numbers, status, long text and item ID; formula, phone, connect boards, '
                                  'link, files, dropdown, location, tags and timeline columns are not '
                                  'supported. Make scenarios can do things the native route cannot, such as '
                                  'creating invoices from board items, but only what you explicitly build, '
                                  'one trigger-to-action flow at a time.',
                           'limits': "Middleware is not required: monday.com's native QuickBooks integration "
                                     'exists, but only on the Ultimate plan, and its sync is '
                                     'split-direction, customers out and invoices and products in. The Make '
                                     'route modelled here is one-way per scenario, trigger to action, and '
                                     "does only what you build. Make's page did not confirm QuickBooks "
                                     'Simple Start eligibility, monday.com Standard eligibility for Make '
                                     'triggers, or the exact module list, so this page models those plans as '
                                     'the assumed minimums.',
                           'note': 'This page models the Make route: monday.com Standard plus QuickBooks '
                                   'Simple Start plus Make at $10.59/mo, a 10-seat total of $188.59/mo '
                                   "including the connector fee. The alternative is monday.com's native "
                                   'QuickBooks integration on the Ultimate plan, with no Make fee; that '
                                   'route is not the one priced here, so compare the Ultimate upgrade '
                                   "against the Standard-plus-Make total before choosing. Make's page did "
                                   "not verify the $10.59 tier's credit allowance or the plan eligibility of "
                                   'the two apps, so treat the Make fee as the modelled connector cost.',
                           'setup': ["Make route, verified at module and scenario level only, because Make's "
                                     'page did not render its full trigger and action list or a step-by-step '
                                     'setup: register for Make (new users start on a free account) and '
                                     'create a scenario, a workflow made of modules that transfer and '
                                     'transform data between apps.',
                                     'Add a monday.com trigger module and connect your monday.com account, '
                                     'then add a QuickBooks action module (Make lists actions such as Create '
                                     'a Customer, Create a Bill and Create a Credit Memo) and connect '
                                     'QuickBooks.',
                                     'Map fields between modules, linking the data retrieved by one module '
                                     'to the next, then run and activate the scenario.',
                                     'Native route on monday.com Ultimate: first, as monday.com recommends, '
                                     'in QuickBooks turn off custom transaction numbers and turn on locking '
                                     'of closed accounting periods, and export Customers/Suppliers, Items '
                                     'and Reports to CSV and import them into a new or existing monday.com '
                                     'board.',
                                     'On the board, click Automate or Integrate, search for QuickBooks, and '
                                     'choose an integration template.',
                                     'Click QuickBooks account, then Connect, sign in via Intuit, and agree '
                                     'to the permissions.',
                                     'Back in monday.com, customize which monday.com fields connect to which '
                                     'QuickBooks fields.'],
                           'setup_checked': 'Dec 19, 2026',
                           'setup_src': ('monday.com',
                                         'https://support.monday.com/hc/en-us/articles/25274611229330-QuickBooks-Integration'),
                           'sources': [('monday.com: QuickBooks Integration',
                                        'https://support.monday.com/hc/en-us/articles/25274611229330-QuickBooks-Integration'),
                                       ('Make: QuickBooks and monday.com integrations',
                                        'https://www.make.com/integrations/quickbooks/monday')],
                           'top': True},
 'pipedrive-and-asana': {'answer': "Yes. Install the Asana integration from Pipedrive's Marketplace and "
                                   'create a rule: when a deal is won, lost, or moved to a chosen stage, '
                                   'Pipedrive creates a task or project in Asana with the deal details you '
                                   'select. It is explicitly one-directional, Pipedrive to Asana, and '
                                   'supports one rule per admin user. This page models it as native on '
                                   'Pipedrive Lite plus Asana Starter, though neither vendor page we checked '
                                   'states those plan minimums.',
                         'article_checked': '2026-12-19',
                         'checked': 'Dec 19, 2026',
                         'how': 'Only the fields you toggle on travel with the deal — deal title is always '
                                'included, and you can add deal value, contact details of a person or '
                                'organisation, pinned notes, and attachments — and nothing flows back from '
                                'Asana to Pipedrive: Pipedrive states plainly that the integration is '
                                'one-directional. Each admin user gets one rule; a company with several '
                                'Pipedrive admins can run several concurrent rules, one per admin. Beyond '
                                'the basic rule, Pipedrive offers four Asana automation templates (add tasks '
                                'when moving deals, hand over won deals, offboard lost deals, warm new '
                                'leads), but the Automations feature itself requires Pipedrive Growth or '
                                "higher, so template-based flows are not available on Lite. Asana's own app "
                                'page describes the same behaviour and notes the integration is built by a '
                                "third-party developer from Asana's perspective, with support via Pipedrive. "
                                'Asana\'s page says "create a project/task for every new deal/lead", but '
                                "Pipedrive's documented triggers for the basic rule are won, lost or moved; "
                                'new-lead creation appears only in the Growth-gated automation templates.',
                         'limits': "You need account-settings access in Pipedrive. Pipedrive's article "
                                   'states no plan requirement for the basic rule (only that Automations '
                                   "templates need Growth or higher), and Asana's app page states no plan "
                                   'requirement either, so Pipedrive Lite and Asana Starter as the floors '
                                   "are this page's model, not vendor-confirmed; whether Asana's free "
                                   'Personal plan works with this integration was not confirmed from a '
                                   'primary source.',
                         'note': 'This page models Pipedrive Lite with Asana Starter: $274.90/mo for 10 '
                                 'seats, with no connector fee. Neither vendor states a plan minimum for the '
                                 "basic rule, so both floors are this page's model rather than "
                                 "vendor-confirmed requirements; Pipedrive's Asana automation templates do "
                                 'need Pipedrive Growth or higher.',
                         'setup': ['Make sure you have account-settings access in Pipedrive.',
                                   'Go to the Asana page in Pipedrive\'s Marketplace and click "Install now" '
                                   '(or open the Marketplace directly, select Asana, and click "Authorize").',
                                   'Choose the company and who can use the integration: all users, only me, '
                                   'or specific users (select them, optionally notify by email), then click '
                                   'Next.',
                                   'Review the permissions and click "Allow and install".',
                                   'Sign in to Asana if prompted (or create an account), then click Allow to '
                                   'grant Pipedrive access to your Asana account.',
                                   'Open Account menu, then Tools and apps, then Asana in Pipedrive to '
                                   'configure the rule.',
                                   'Pick the trigger under "Pipedrive event": deal is won, deal is lost, or '
                                   'deal is moved (specify the stage). Specifying the pipeline is required.',
                                   'Choose which details transfer into Asana: deal title (always included), '
                                   'deal value, contact details of a person or organisation, pinned notes, '
                                   'and attachments — toggle off anything you do not want sent.',
                                   'Choose what gets created. For a task: select the Asana workspace or '
                                   'organisation and project, and optionally an assignee. For a project: '
                                   'select the workspace or organisation and optionally the team (note the '
                                   'attachments option switches off automatically for projects).',
                                   'Click "Save changes". Every deal matching the rule now creates the Asana '
                                   'task or project.'],
                         'setup_checked': 'Dec 19, 2026',
                         'setup_src': ('Pipedrive',
                                       'https://support.pipedrive.com/en/article/pipedrive-integration-asana'),
                         'sources': [('Pipedrive: Asana integration',
                                      'https://support.pipedrive.com/en/article/pipedrive-integration-asana'),
                                     ('Asana: Pipedrive app', 'https://asana.com/apps/pipedrive')],
                         'top': True},
 'pipedrive-and-calendly': {'answer': 'Yes, and you no longer need third-party middleware for this pair. '
                                      "Pipedrive's own help centre documents a built-in sync powered by "
                                      '"Outfunnel by Pipedrive": Calendly meetings are recorded in Pipedrive '
                                      'as contacts, leads, deals, activities or notes. It is available on '
                                      'all Pipedrive plans from Lite onwards, needs a Calendly admin on '
                                      "Standard or higher, and Outfunnel's help centre states it is included "
                                      'in your Pipedrive plan with no separate subscription. Data flows one '
                                      'way, Calendly to Pipedrive.',
                            'article_checked': '2026-12-19',
                            'checked': 'Dec 19, 2026',
                            'how': 'New contacts are added automatically, custom fields can be mapped for '
                                   'filtering, and meeting activities are recorded against the contact; '
                                   'updates link to existing records when a match is found. Ownership rules: '
                                   'a new contact and its activity go to the Calendly meeting owner; for an '
                                   'existing contact the owner does not change but the activity goes to the '
                                   "meeting owner; if the owner's email matches no Pipedrive user, "
                                   'assignment falls back to the contact owner, then to whoever '
                                   'authenticated Calendly. Rescheduled and cancelled meetings do not update '
                                   'the activity in Pipedrive. A fair-use cap applies: on Lite, up to 500 '
                                   'active contacts per month for leads and form submissions (Growth and '
                                   'above: 25,000), and a contact counts once per month however often it '
                                   'updates. Outfunnel says that from Q1 2027 you may be asked to upgrade or '
                                   'buy an add-on if you exceed the cap. A shared space holds one Calendly '
                                   'account; connect a second via your personal space.',
                            'limits': 'Pipedrive Lite or higher is required, and the Calendly side needs an '
                                      'admin account on Standard, Teams, Professional or Enterprise. '
                                      'Pipedrive\'s article title says "two-way sync", but the body only '
                                      'describes Calendly meetings flowing into Pipedrive, with no '
                                      'Pipedrive-to-Calendly write-back described, so this page treats the '
                                      'direction as Calendly to Pipedrive. The Pipedrive Marketplace listing '
                                      'still says "Try free for 14 days", which sits oddly with "included in '
                                      'your plan"; the help-centre articles are the newer source.',
                            'note': 'This page models Pipedrive Lite with Calendly Standard: $260/mo for 10 '
                                    "seats, with no connector fee, because Outfunnel's help centre states "
                                    'the sync is included in your Pipedrive plan with no separate '
                                    'subscription. That replaces the Make middleware route this page '
                                    'previously priced at $270.59/mo.',
                            'setup': ['Confirm the prerequisites: Pipedrive Lite or higher, and a Calendly '
                                      'admin account on Standard, Teams, Professional or Enterprise. No '
                                      'separate Outfunnel account is needed — it is created automatically '
                                      'when you activate, and you sign in with Pipedrive.',
                                      'In Pipedrive, go to Settings, then Tools & apps, then Calendly, '
                                      'authenticate Calendly as instructed on screen, then click "Create '
                                      'connection". Pipedrive connects automatically.',
                                      'Select the Calendly meeting type from the dropdown. If it is missing, '
                                      'click "Refresh fields" and wait a few moments. Only Calendly admins '
                                      "can see other users' and teams' meeting types.",
                                      'Map the fields and custom fields you want to sync into Pipedrive. If '
                                      'a field does not exist in Pipedrive yet, create it first.',
                                      'Define how meetings are recorded: create a contact (if one does not '
                                      'exist), an activity, a lead, a deal, and/or update a field. Updates '
                                      'link to existing records when a match is found.',
                                      'Click "Activate". Test by booking a Calendly meeting — the contact '
                                      'should be created and the meeting recorded in Pipedrive within 30 '
                                      'seconds. Use the status page to see bookings and failures.'],
                            'setup_checked': 'Dec 19, 2026',
                            'setup_src': ('Pipedrive',
                                          'https://support.pipedrive.com/en/article/outfunnel-sync-pipedrive-calendly'),
                            'sources': [('Pipedrive: Outfunnel sync for Calendly',
                                         'https://support.pipedrive.com/en/article/outfunnel-sync-pipedrive-calendly'),
                                        ('Outfunnel: How much does Outfunnel cost?',
                                         'https://support.outfunnel.com/en/articles/9662003-how-much-does-outfunnel-cost'),
                                        ('Pipedrive Marketplace: Calendly Sync',
                                         'https://www.pipedrive.com/en/marketplace/app/calendly-sync/0356741bcb89ba03'),
                                        ('Calendly: Outfunnel integration',
                                         'https://calendly.com/integration/outfunnel')],
                            'top': True},
 'pipedrive-and-quickbooks': {'answer': "Yes, through Pipedrive's QuickBooks integration app in the "
                                        'Pipedrive Marketplace. It is an invoicing bridge, not a general '
                                        'record sync: you create invoices from a Pipedrive deal and send '
                                        'them to QuickBooks Online (Desktop is not supported), and invoice '
                                        'statuses (Open, Paid, Voided, Overdue, Partially paid) flow back '
                                        'into Pipedrive so you can see payment state without leaving the '
                                        'deal. QuickBooks is no longer supported in Pipedrive Marketplace '
                                        'for France, as QuickBooks exited France on December 31, 2023.',
                              'article_checked': '2026-12-19',
                              'checked': 'Dec 19, 2026',
                              'how': 'Invoices go Pipedrive → QuickBooks and their statuses come back. From '
                                     'the deal you can download the PDF, send the invoice by email (sent '
                                     'from QuickBooks), copy a payment link (only if QuickBooks online '
                                     'payments are enabled and the invoice has an email), void, delete '
                                     '(which deletes in both systems), unlink, or open it in QuickBooks. '
                                     'Customer address, email and tax ID can optionally be pushed into '
                                     'QuickBooks. There is no general contact or deal sync.',
                              'limits': 'Product changes do not sync: editing an existing product in '
                                        'Pipedrive is not reflected in QuickBooks and vice versa, so keep '
                                        'both product lists up to date manually and expect a warning icon '
                                        'until each item is linked. Currency is mandatory and must match the '
                                        'currency saved on the QuickBooks contact; multi-currency billing '
                                        'must first be enabled in QuickBooks with contacts saved in the '
                                        "right currency. Pipedrive's article names no plan requirements on "
                                        'either side (only QuickBooks Online, not Desktop), so this page '
                                        'models Pipedrive Lite and QuickBooks Simple Start without a '
                                        'vendor-confirmed minimum.',
                              'note': 'This page models Pipedrive Lite with QuickBooks Simple Start: $178/mo '
                                      "for 10 seats, with no middleware fee. Pipedrive's documentation names "
                                      'no plan minimums, so those plan assumptions are modelled rather than '
                                      'confirmed. The connection is an invoicing bridge (invoices out, '
                                      'payment status back), not a general two-way record sync.',
                              'setup': ['In Pipedrive, open the account menu (top right), go to Tools and '
                                        'apps, then Invoicing, and click Install next to QuickBooks.',
                                        'Complete the installation in the Pipedrive Marketplace and grant '
                                        'access; after your QuickBooks login is confirmed you return to '
                                        'Pipedrive settings.',
                                        'Configure the field mapping used to auto-populate invoices: Contact '
                                        '(Pipedrive suggests Organization - Name), Address (Organization - '
                                        'Address), Email (Person - Email), optional Customer tax ID from a '
                                        'custom field, default Due date offset, Default tax rate, and '
                                        'Default income account. Tax rate and account can be overridden per '
                                        'invoice.',
                                        'Set user access (only you, or all users, can issue and manage '
                                        'invoices) and click Save.',
                                        'To invoice, open any deal, go to the Invoice tab, click + Invoice, '
                                        'and review the three sections: Customer details, Invoice details '
                                        '(tax, issue/due dates, currency, invoice number), and Invoice items '
                                        '(products linked to the deal populate automatically).',
                                        'If a warning icon shows on the customer field, link the contact to '
                                        'an existing QuickBooks customer or create a new one and click '
                                        'Confirm. Then click Create invoice to send it to QuickBooks.'],
                              'setup_checked': 'Dec 19, 2026',
                              'setup_src': ('Pipedrive',
                                            'https://support.pipedrive.com/en/article/pipedrive-integration-quickbooks'),
                              'sources': [('Pipedrive: QuickBooks integration',
                                           'https://support.pipedrive.com/en/article/pipedrive-integration-quickbooks')],
                              'top': True},
 'pipedrive-and-xero': {'answer': 'Through the Xero app in the Pipedrive Marketplace, built by Cloudify ApS '
                                  '— a third-party app, not a Pipedrive- or Xero-built native integration. '
                                  'It turns Pipedrive deals into Xero invoices and quotes, automatically at '
                                  'a chosen pipeline stage or one-click manually, and on its higher tiers '
                                  'shows live invoice status back in Pipedrive. It starts with 30 free '
                                  'syncs, then Cloudify charges its own subscription for the whole company, '
                                  'not per seat.',
                        'article_checked': '2026-12-19',
                        'checked': 'Dec 19, 2026',
                        'how': 'Deals become draft Xero invoices or quotes — never auto-sent; you review and '
                               'send them from Xero. Customer and product data sync Pipedrive to Xero only, '
                               'not back. Invoice status (draft, awaiting payment, paid) is visible in '
                               'Pipedrive on the Growth tier and above, with bulk sync from the Cloudify '
                               'dashboard, replay of failed syncs, and sync activity logged on the deal. If '
                               'a product is missing in Xero you can do nothing, use a default product, or '
                               'auto-create it. Failed attempts do not count against usage; only successful '
                               'invoice and quote creations do.',
                        'limits': 'Only one Xero organisation can be connected to one Pipedrive account at a '
                                  'time. After 30 one-time free syncs, Cloudify charges (annual billing) '
                                  '$13/mo for Customer Sync (contacts only, no invoices), $26/mo for Starter '
                                  '(100 invoice syncs/mo, no status updates or bulk sync), $42/mo for Growth '
                                  '(200/mo, adds status updates and bulk sync), $67/mo for Professional '
                                  '(400/mo, adds splitting) and $110/mo for Scale (800/mo); monthly billing '
                                  'is higher. No Pipedrive or Xero minimum-plan gate for the Cloudify app '
                                  'was stated on the pages checked on Dec 19, 2026.',
                        'note': 'This page models Pipedrive Lite with Xero Early plus Cloudify Starter at '
                                '$26/mo (annual billing), a 10-seat total of $193.59/mo. Starter is the '
                                'cheapest Cloudify tier that creates invoices — the $13/mo tier syncs '
                                'contacts only — and it covers 100 invoice syncs a month with no status '
                                'updates back in Pipedrive; seeing invoice status needs Growth at $42/mo, '
                                'which takes the total to $209.59/mo. The first 30 syncs are free.',
                        'setup': ['In the Pipedrive Marketplace, install Xero: select your Pipedrive company '
                                  'and click Allow and Install, then "Let\'s get started".',
                                  'Click Connect to Xero, sign in with your Xero credentials, select your '
                                  'organisation and allow access; you are redirected to the final setup '
                                  'screen.',
                                  'Choose "Yes, setup automation" to create rules — pick a pipeline, the '
                                  'deal stage that triggers creation, and whether to generate a draft '
                                  'invoice or draft quote, then Add Pipeline and complete setup (customer '
                                  'and product settings auto-configure, or customise them).',
                                  'Or choose "I\'ll do it manually" for one-click invoice creation from any '
                                  'deal.'],
                        'setup_checked': 'Dec 19, 2026',
                        'setup_src': ('Pipedrive Marketplace',
                                      'https://www.pipedrive.com/en/marketplace/app/xero/b217602d14d86f39'),
                        'sources': [('Pipedrive Marketplace: Xero by Cloudify',
                                     'https://www.pipedrive.com/en/marketplace/app/xero/b217602d14d86f39'),
                                    ('Cloudify docs: Choose subscription plans',
                                     'https://docs.cloudify.biz/pipedrive/xero/getting-started/choose-subscription-plans'),
                                    ('Cloudify docs: FAQs',
                                     'https://docs.cloudify.biz/pipedrive/xero/get-the-most-out-of-the-app/faqs-frequently-asked-questions')],
                        'top': True},
 'salesforce-and-airtable': {'answer': "Yes. Use Airtable's built-in Salesforce sync integration. It copies "
                                       'a Salesforce report (not Salesforce objects directly) into a new '
                                       'synced table in an Airtable base. The sync is strictly one-way, '
                                       'Salesforce → Airtable, and synced fields are read-only in Airtable. '
                                       'It is available only on Airtable Business and Enterprise Scale '
                                       'plans, and you need Owner/Creator permission in the destination '
                                       'base. Automatic sync runs about every hour, or you can sync '
                                       'manually.',
                             'article_checked': '2026-12-19',
                             'checked': 'Dec 19, 2026',
                             'how': 'Whatever columns the Salesforce report contains sync into the Airtable '
                                    'table, up to 10,000 rows and 100 columns per synced table. Joined '
                                    'reports are not supported; grouped reports sync only the first three '
                                    "grouping levels. Text values are truncated by Salesforce's API to at "
                                    'most 255 characters. Fields you add yourself in Airtable stay editable '
                                    'and survive refreshes, so use them for Airtable-side status or notes. '
                                    'Nothing edited in the synced table flows back to Salesforce; for '
                                    'targeted write-back, Airtable offers separate Salesforce automation '
                                    'actions (Create record / Update record), which should not be used to '
                                    'imitate a two-way sync, because a blank field in an update action '
                                    'clears that field in Salesforce.',
                             'limits': 'Airtable Business or Enterprise Scale is required; Free and Team '
                                       "workspaces cannot use this sync at all. Salesforce's reporting API "
                                       'allows 500 report executions per hour across all products, and each '
                                       'hourly sync of 2,000 rows counts as one execution, so many large '
                                       'synced tables can hit the quota and pause. If the connecting '
                                       "Salesforce user is deactivated, the sync stops. Airtable's page "
                                       'names no Salesforce edition, so this page models Salesforce '
                                       'Professional; whether Professional needs a paid API add-on for this '
                                       'connection was not confirmed on a vendor page.',
                             'note': 'This page models Salesforce Professional with Airtable Business: '
                                     '$1,790/mo for 10 seats, with no connector fee. The Airtable side is '
                                     'the forced upgrade, since the sync is unavailable on Airtable Free and '
                                     'Team. Airtable confirms the Business minimum; the Salesforce '
                                     "Professional assumption is modelled, not confirmed by Airtable's "
                                     'documentation.',
                             'setup': ['In Salesforce first, build (or ask your Salesforce admin to build) a '
                                       'report containing exactly the records you want in Airtable. The '
                                       'person connecting the sync must personally have both View and Run '
                                       'Report permissions on that report; a report a colleague can see is '
                                       'not enough.',
                                       'Prefer report filters that will not change. Records that stop '
                                       'matching the filter are deleted from Airtable on the next sync, '
                                       'along with comments and any extra field data added in Airtable.',
                                       'In Airtable, open the destination base and click + Add or import, '
                                       'then choose Salesforce (scroll to more sources and search if it is '
                                       'not listed).',
                                       'Link a new Salesforce account or select an already-connected one, '
                                       'and approve the OAuth access. Airtable requests the Salesforce api '
                                       'scope (plus id, refresh_token, chatter_api); there is no separate '
                                       'plugin to install in Salesforce. If your org restricts connected '
                                       'apps, this step is where it will fail, so test the account link '
                                       'before building anything else.',
                                       'Choose the report. If prompted, pick a Unique ID column that is '
                                       'truly unique and will never change; it cannot be changed after the '
                                       'table is created, and duplicate values mean some rows silently will '
                                       'not sync.',
                                       'Choose the primary field (also fixed after creation), then sync All '
                                       'fields or toggle Specific fields.',
                                       'Set sync frequency (manual or automatic, roughly hourly) and whether '
                                       'deleted source rows are removed from Airtable (default: removed), '
                                       'then click Create table.'],
                             'setup_checked': 'Dec 19, 2026',
                             'setup_src': ('Airtable',
                                           'https://support.airtable.com/docs/airtable-sync-integration-salesforce'),
                             'sources': [('Airtable: Salesforce sync integration',
                                          'https://support.airtable.com/docs/airtable-sync-integration-salesforce')],
                             'top': True},
 'salesforce-and-mailchimp': {'answer': "Yes, but read this before following any steps: Mailchimp's own help "
                                        'articles for "Mailchimp for Salesforce" now describe a legacy '
                                        'integration, one set up before 1 May 2024. For integrations set up '
                                        'on or after that date, Mailchimp points to a third-party product, '
                                        '"Salesforce Integration by Beaufort 12", which Mailchimp\'s '
                                        'integrations directory lists as paid, starting at $25 USD/month per '
                                        'Salesforce org. So the connection is bi-directional, but for new '
                                        'setups it is no longer a free native app. The steps below are the '
                                        'legacy Mailchimp-documented flow, labelled as such; Beaufort 12 '
                                        'setup steps were not verified.',
                              'article_checked': '2026-12-19',
                              'checked': 'Dec 19, 2026',
                              'how': 'With data sync on in the legacy app, Mailchimp audience changes (new '
                                     'contacts, segments) pass to Salesforce every hour, and campaign '
                                     'activity (opens, clicks) updates daily at midnight — only if the '
                                     'audience is set to a Keep Activity setting; the 50 most recent '
                                     'activity instances per lead or contact are passed. Only Regular Email '
                                     'and RSS campaigns appear in Salesforce. Salesforce data always wins: '
                                     'edits in Mailchimp do not overwrite Salesforce, while Salesforce edits '
                                     'overwrite Mailchimp on the next sync. Deleting a contact or audience '
                                     'in Mailchimp does not affect Salesforce records; opting out in '
                                     'Salesforce does not unsubscribe the person in Mailchimp, and '
                                     "unsubscribing in Mailchimp does not change Salesforce's Email Opt Out "
                                     'field. Changing an email address on either side creates a new contact. '
                                     'Groups must be created in Mailchimp, not Salesforce; tags applied via '
                                     'Query Builder are not removed automatically when someone stops '
                                     'matching. Mailchimp Premium accounts can map up to 80 fields. The '
                                     'Beaufort 12 replacement advertises bi-directional sync, advanced '
                                     'mapping and any-object support, but its setup steps were not verified.',
                              'limits': 'For the legacy app, Salesforce Professional is the verified floor '
                                        '(Enterprise, Unlimited, Force.com, Developer and Performance '
                                        'editions also work), and on Professional your Salesforce Account '
                                        'Executive must enable API access first; whether Beaufort 12 has the '
                                        'same edition requirements is unverified. No Mailchimp plan gate for '
                                        'the integration was found in the pages we checked — the only '
                                        "plan-specific fact is Premium's 80-field mapping cap — so this page "
                                        'models Mailchimp Standard without that minimum being '
                                        'vendor-confirmed. New setups pay Beaufort 12 from $25/mo per '
                                        'Salesforce org on top of both subscriptions.',
                              'note': 'This page models Salesforce Professional with Mailchimp Standard at '
                                      "$1,270/mo for 10 seats, plus Beaufort 12's starting $25/mo per "
                                      'Salesforce org for new setups: $1,295/mo in total. That replaces the '
                                      'native, no-fee model this page previously showed, which now only '
                                      'describes legacy integrations set up before 1 May 2024. The Mailchimp '
                                      "Standard floor is this page's model, not vendor-confirmed, and "
                                      "Beaufort 12's own edition requirements are unverified.",
                              'setup': ["First check which route applies to you: Mailchimp's help articles "
                                        'cover integrations set up before 1 May 2024, and Mailchimp directs '
                                        'newer setups to the Beaufort 12 listing in its integrations '
                                        'directory. Beaufort 12 setup steps were not verified for this page, '
                                        'so the steps below are the legacy Mailchimp-documented flow only.',
                                        'Legacy prerequisites: Salesforce Enterprise, Unlimited, Force.com, '
                                        'Developer, Performance or Professional edition (on Professional, '
                                        'ask your Salesforce Account Executive to enable API access first); '
                                        'a Trailblazer.me account; and a Mailchimp user with Manager access '
                                        'or higher to connect and maintain the integration.',
                                        'Legacy install: legacy customers get the Salesforce AppExchange '
                                        'link from Mailchimp Support; click Get it Now, log in with '
                                        'Trailblazer.me, choose Install in Production, accept the terms, '
                                        'choose "Install for All Users", and approve third-party access.',
                                        'Legacy authentication: in Salesforce, open App Launcher, then '
                                        'Mailchimp for Salesforce, then the MC Setup tab, then Login, and '
                                        'sign in to Mailchimp. One Salesforce account connects to a single '
                                        'Mailchimp account.',
                                        'Legacy lead creation: tick "Allow Mailchimp to create Leads in '
                                        'Salesforce?" if Mailchimp contacts who are not yet Salesforce leads '
                                        'should become leads, then click "I am Ready to Map Fields".',
                                        'Legacy field mapping: map Salesforce lead and contact fields to '
                                        'Mailchimp audience fields (add new audience fields where needed) '
                                        'and Save, for each audience.',
                                        'Legacy permission sets: Mailchimp Users can view Mailchimp data in '
                                        'Salesforce; Mailchimp Admins can also use the Query Builder. '
                                        'Mailchimp recommends both for anyone working with the integration.',
                                        'Legacy sync settings: choose per audience (Keep Activity syncs '
                                        'opens, clicks and sends; Sync Subscribers Only syncs audience and '
                                        'group data), Save, then on the Settings tab toggle Data Sync on — '
                                        'and the lead-creation toggle if you want it.'],
                              'setup_checked': 'Dec 19, 2026',
                              'setup_src': ('Mailchimp',
                                            'https://mailchimp.com/help/connect-mailchimp-for-salesforce/'),
                              'sources': [('Mailchimp: Connect Mailchimp for Salesforce',
                                           'https://mailchimp.com/help/connect-mailchimp-for-salesforce/'),
                                          ('Mailchimp: About Mailchimp for Salesforce',
                                           'https://mailchimp.com/help/about-mailchimp-for-salesforce/'),
                                          ('Mailchimp integrations directory: Salesforce',
                                           'https://mailchimp.com/integrations/salesforce/')],
                              'top': True},
 'slack-and-intercom': {'answer': "Yes. Intercom's native Slack channel integration turns messages in "
                                  'connected Slack channels, including private Slack Connect channels, into '
                                  'Intercom Inbox conversations, and replies from Fin or teammates post back '
                                  'into the same Slack thread. Slack integration is included on every '
                                  'Intercom plan, including Essential. Each channel is set as conversational '
                                  'or notification-only.',
                        'article_checked': '2026-12-19',
                        'checked': 'Dec 19, 2026',
                        'how': 'Customer Slack messages create Inbox conversations, and Fin and teammate '
                               'replies post back to the same thread with name and avatar, with threads '
                               'mirroring attachments and rich formatting. Teammates can authenticate their '
                               'own Slack account, which needs the Can manage workspace data permission, to '
                               'reply as themselves. Bot replies in connected channels do not sync to '
                               'Intercom by default, although support can enable bot-reply syncing. Slack '
                               'canvases can sync into Knowledge for Fin and Copilot. By default only one '
                               'Intercom workspace can be the conversational workspace per Slack team; '
                               'multi-workspace mode, a self-serve toggle, lets channels be claimed by '
                               'different Intercom workspaces, claimable only by workspace admins. '
                               'Broadcasts to Slack channels and ticket creation and management from Slack '
                               'are also supported.',
                        'limits': 'Conversational channels are genuinely two-way, Slack to Inbox and replies '
                                  'back to the Slack thread, but notification-only channels do not work that '
                                  "way, and bot replies do not sync to Intercom by default. Intercom's help "
                                  'page did not expose a Slack-plan minimum in the text checked, so this '
                                  'page models Slack Free. Fin answering in Slack is charged per outcome on '
                                  'top of the seat price.',
                        'note': "Intercom's plan table confirms Slack integration is included on Essential, "
                                'now $29/seat/mo on monthly billing ($19/seat/mo on annual billing), so with '
                                'Slack Free the corrected 10-seat total is $290/mo, with no connector fee. '
                                "This replaces the earlier $390/mo total, which was based on Intercom's old "
                                '$39/seat Essential price. Fin per-outcome charges, from $0.99 each, are '
                                'extra if Fin answers in Slack and are not included in the $290 total. '
                                'Intercom names no minimum Slack plan in the text checked, so this page '
                                'models Slack Free.',
                        'setup': ['Connect and authenticate your Slack workspace in Intercom; afterwards it '
                                  'appears under Settings, then Channels, then Slack, with the channels Fin '
                                  "has been added to. Intercom's help page did not expose the exact connect "
                                  'click-path in the text checked, so this step is written only at the level '
                                  'verified.',
                                  'Add or remove channels from Intercom settings or from Slack; added '
                                  'channels appear in Settings, then Channels, then Slack.',
                                  'In Settings, then Channels, then Slack, configure identity handling: '
                                  "always create a new lead, or match the sender's email to an existing "
                                  'Intercom user, creating a lead if there is no match.',
                                  'Configure conversation triggers. By default every message in a connected '
                                  'channel creates a conversation; this can be narrowed to chosen triggers.',
                                  "Set each channel's purpose, conversational or notification-only, and "
                                  'optionally add excluded senders, up to 100 people and domains per list, '
                                  "so teammates' messages never start conversations.",
                                  'Optionally deploy Fin over Slack via Fin AI Agent, then Deploy, then '
                                  'Chat, or use the Use Fin AI Agent over Slack workflow template if you do '
                                  'not want to install the Messenger.'],
                        'setup_checked': 'Dec 19, 2026',
                        'setup_src': ('Intercom',
                                      'https://www.intercom.com/help/en/articles/11534476-connect-your-slack-channel'),
                        'sources': [('Intercom: Connect your Slack channel',
                                     'https://www.intercom.com/help/en/articles/11534476-connect-your-slack-channel'),
                                    ('Intercom: Fin and Intercom plans explained',
                                     'https://www.intercom.com/help/en/articles/18348339-fin-and-intercom-plans-explained')],
                        'top': True},
 'zendesk-and-airtable': {'answer': "Yes. Use Airtable's built-in Zendesk sync integration. It copies "
                                    'tickets from a Zendesk view you choose into a synced table in an '
                                    'Airtable base, one-way Zendesk → Airtable; changes in Airtable never '
                                    'flow back. It requires Airtable Business or Enterprise Scale and '
                                    'Owner/Creator permission in the destination base. Sync manually or '
                                    'automatically about every hour.',
                          'article_checked': '2026-12-19',
                          'checked': 'Dec 19, 2026',
                          'how': 'Ticket fields from the chosen Zendesk view sync into Airtable, up to '
                                 '10,000 records per synced table. A view with more than 10,000 tickets '
                                 'syncs incompletely with no batching, so split it into multiple views of '
                                 '10,000 tickets or fewer, each synced as its own table, and watch your '
                                 "Airtable plan's per-base record limit too. The default Zendesk "
                                 'Organization field does not sync even with All fields selected, because it '
                                 'stores a reference to a separate organization record rather than a text '
                                 'value, so do not expect company name on every ticket row.',
                          'limits': 'Airtable Business or Enterprise Scale is required; Free and Team '
                                    'workspaces cannot use this sync. Airtable can only display the oldest '
                                    '1,000 views the connecting user can access, so a newer view may not '
                                    'appear in the picker. If the user who set up the sync is deactivated or '
                                    'deleted, the sync stops until someone reconnects it under their own '
                                    "login. Airtable's page names no Zendesk plan, so this page models "
                                    'Zendesk Suite Team; nothing found contradicts Team, but no vendor page '
                                    'confirms it is sufficient.',
                          'note': 'This page models Zendesk Suite Team with Airtable Business: $1,090/mo for '
                                  '10 seats, with no connector fee. The Airtable Business requirement is the '
                                  'forced upgrade, since the sync is unavailable on Airtable Free and Team. '
                                  'Airtable confirms the Business minimum; the Zendesk Suite Team assumption '
                                  "is modelled, not confirmed by Airtable's documentation.",
                          'setup': ['In Zendesk, create or pick a filtered ticket view containing exactly '
                                    'the tickets you want in Airtable; the view is the sync source, so its '
                                    'conditions decide what lands in the base.',
                                    'In Airtable, open the destination base, click + Add or import, scroll '
                                    'to more sources, search for and click Zendesk.',
                                    'Select a previously connected Zendesk account, or click + Connect new '
                                    "Zendesk account, enter your company's Zendesk subdomain, and complete "
                                    'the authentication window (username/password depending on your sign-in '
                                    'setup).',
                                    'Click the Select View dropdown and choose your Zendesk view.',
                                    'Choose All fields (including custom fields and fields added later) or '
                                    'Specific fields, the default, with 14 common ticket fields pre-toggled: '
                                    'Subject, Status, Assignee, Description, Type, Priority, Created, '
                                    'Updated, Requester, Via, Tags, Followers, ID, and Due date (Due date '
                                    'exists only on Task tickets).',
                                    'Set sync frequency (manual or automatic, about hourly) and whether '
                                    'records deleted or hidden in the view are removed from Airtable '
                                    '(default: removed), then click Create table.'],
                          'setup_checked': 'Dec 19, 2026',
                          'setup_src': ('Airtable',
                                        'https://support.airtable.com/docs/airtable-sync-integration-zendesk'),
                          'sources': [('Airtable: Zendesk sync integration',
                                       'https://support.airtable.com/docs/airtable-sync-integration-zendesk')],
                          'top': True}}

PAIRS34 = {'clickup-and-salesforce': {'native': False,
                            'req': {'clickup': 'Free', 'salesforce': 'Professional'},
                            'summary': 'ClickUp now has a native Salesforce Sync, but it is in beta and '
                                       'needs Business Plus or above, so this page models the cheaper Make '
                                       "route on ClickUp Free, linking through Salesforce's API, which "
                                       'Professional Edition gets only as a paid add-on. Requires ClickUp on '
                                       "the 'Free' plan and Salesforce Sales Cloud on the 'Professional' "
                                       'plan. Route it through Make Core ($10.59/mo, or $9/mo billed '
                                       'annually).',
                            'sync': '1-way (trigger → action)'},
 'hubspot-and-airtable': {'native': True,
                          'req': {'airtable': 'Free', 'hubspot': 'Starter'},
                          'summary': "HubSpot's certified Airtable Data Sync app syncs records two-way in "
                                     'near real time, but activating the sync requires a paid Data Hub '
                                     'Starter subscription on top of the plans modelled here. The $200/mo '
                                     'total for HubSpot Starter plus Airtable Free does not include Data Hub '
                                     'Starter, and the sync will not activate without it. Requires HubSpot '
                                     "on the 'Starter' plan and Airtable on the 'Free' plan, plus paid Data "
                                     'Hub Starter.',
                          'sync': '2-way'},
 'hubspot-and-stripe': {'native': True,
                        'req': {'hubspot': 'Free', 'stripe': 'Standard'},
                        'summary': 'Stripe connects natively in two ways: as a payment processor for quotes, '
                                   'invoices and payment links (a 0.75% HubSpot platform fee applies on top '
                                   "of Stripe's fees, and the route is unavailable in India), and via the "
                                   'Stripe Data Sync app, where only Customers and Contacts sync both ways '
                                   'and invoices, products, subscriptions and payment transactions flow one '
                                   "way from Stripe to HubSpot. Requires HubSpot on the 'Free' plan and "
                                   "Stripe on the 'Standard' plan.",
                        'sync': '2-way (Customers ↔ Contacts only; other objects 1-way Stripe → HubSpot)'},
 'intercom-and-salesforce': {'native': True,
                             'req': {'intercom': 'Advanced', 'salesforce': 'Professional'},
                             'summary': "Intercom's own Salesforce app syncs leads, contacts and their "
                                        'attributes, with the sync direction chosen per attribute, and can '
                                        'log conversations as Salesforce tasks and create cases; it is only '
                                        "on Intercom's Advanced and Expert plans. Salesforce Professional "
                                        'needs the paid Web Services API add-on at $25/user/mo for API '
                                        'access, and that add-on is included in the Salesforce line on this '
                                        "page. Requires Intercom on the 'Advanced' plan and Salesforce Sales "
                                        "Cloud on the 'Professional' plan.",
                             'sync': '2-way (direction chosen per attribute)'},
 'monday-and-quickbooks': {'native': False,
                           'req': {'monday': 'Standard', 'quickbooks': 'Simple Start'},
                           'summary': 'monday.com has a native QuickBooks integration, but only on its '
                                      'Ultimate plan; the route costed here instead routes monday.com '
                                      'Standard and QuickBooks Simple Start through Make, building one '
                                      'trigger-to-action scenario at a time, for example creating a '
                                      'QuickBooks invoice or customer from a monday.com item event. Requires '
                                      "Monday.com on the 'Standard' plan and QuickBooks Online on the "
                                      "'Simple Start' plan. Route it through Make ($10.59/mo).",
                           'sync': '1-way (trigger → action)'},
 'pipedrive-and-calendly': {'native': True,
                            'req': {'calendly': 'Standard', 'pipedrive': 'Lite'},
                            'summary': "Pipedrive's built-in Outfunnel sync records Calendly meetings in "
                                       'Pipedrive as contacts, leads, deals, activities or notes, included '
                                       'in Pipedrive plans from Lite onwards with no separate subscription, '
                                       "so no Make or Zapier fee applies. Requires Pipedrive on the 'Lite' "
                                       "plan and Calendly on the 'Standard' plan.",
                            'sync': '1-way (Calendly → Pipedrive)'},
 'pipedrive-and-quickbooks': {'native': True,
                              'req': {'pipedrive': 'Lite', 'quickbooks': 'Simple Start'},
                              'summary': "Pipedrive's QuickBooks app is an invoicing bridge, not a general "
                                         'record sync: invoices created from a Pipedrive deal are sent to '
                                         'QuickBooks Online and invoice payment statuses flow back into '
                                         'Pipedrive, while product edits do not sync in either direction. '
                                         "Requires Pipedrive on the 'Lite' plan and QuickBooks on the "
                                         "'Simple Start' plan.",
                              'sync': '2-way (invoices Pipedrive → QuickBooks, payment status back)'},
 'pipedrive-and-xero': {'cta': False,
                        'native': False,
                        'req': {'pipedrive': 'Lite', 'xero': 'Early'},
                        'summary': "Pipedrive's own Xero integration is no longer available; the Xero app in "
                                   "Pipedrive's Marketplace is a paid third-party app by Cloudify (free for "
                                   'the first 30 syncs), turning deals into draft Xero invoices, so this '
                                   'models Cloudify Starter, its cheapest invoice tier. Requires Pipedrive '
                                   "on the 'Lite' plan and Xero on the 'Early' plan. Route it through "
                                   'Cloudify Starter ($26/mo billed annually).',
                        'sync': '1-way (Pipedrive → Xero)'},
 'salesforce-and-mailchimp': {'cta': False,
                              'mw': 25,
                              'native': False,
                              'req': {'mailchimp': 'Standard', 'salesforce': 'Professional'},
                              'summary': "Mailchimp's native Salesforce app is legacy-only for integrations "
                                         'set up before 1 May 2024; new setups use the paid Beaufort 12 '
                                         'connector, from $25/mo per Salesforce org, for bi-directional '
                                         "sync. Requires Salesforce on the 'Professional' plan and Mailchimp "
                                         "on the 'Standard' plan. Route it through Salesforce Integration by "
                                         'Beaufort 12 (from $25/mo per org).',
                              'sync': '2-way'}}
