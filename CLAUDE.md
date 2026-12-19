# StackCostMatrix: working memory for Claude

Read this first. It is the short version of what earlier sessions learned, so a new session doesn't have to
rediscover it. Details live in `scripts/README.md`. Update the "State" section at the end of each piece of work.

## What this is
- https://stackcostmatrix.com: an independent index of what B2B software integrations really cost.
- Static HTML, served by GitHub Pages straight from `main`. No build step, no framework.
- 90 pair pages (`stack/<a>-and-<b>/`), 18 tool hubs, 18 API pages, a research report, an integration cost calculator, guides. 135 pages in all.
- 18 tools, so 153 possible pairs; 90 are covered. The plan (owner agreed Nov 12, 2026): fill the grid in batches of
  15 to 25 verified pairs, one PR each, then add tools a few at a time (35 to 40 tools at most, not hundreds).

## The owner's standing rules
- Reply to the owner in the language they write in: short, direct, no jargon. Commits, PRs and site text stay in plain English.
- Always open a PR. Merge only when the owner says "merge PR #N" (squash merge). Never merge or deploy on your own.
- Every fact comes from the vendor's own page, read that day. Never move a "checked" date unless that fact was re-read.
- No invented evidence: no imitation screenshots, no made-up credentials, no "we tested" claims.
- Never put the owner's email or other personal details into requests to outside services.
- Keep token use low. Don't re-run audits after small changes. Don't re-read what this file already covers.

## How to change the site (every time)
1. Change data or a generator in `scripts/`. Don't hand-edit generated pages; the next build overwrites them.
2. `bash scripts/build_all.sh` runs the whole pipeline twice and must print `BUILD OK (repeatable)`.
3. `bash scripts/check_all.sh` must print `ALL CHECKS PASSED`.
4. Commit, push to the work branch, open a PR. After the owner merges: reset the branch to `origin/main`, then check the
   live site matches the repo (`curl` a few changed files and `cmp` them).

## Where things live
| Thing | File |
|---|---|
| Pair page rendering | `scripts/pairfix.py` (data in `pairdata*.py`, later files override earlier ones) |
| Cost model | `scripts/model.py` (also the SVG bar chart and connection diagram) |
| Setup steps | `pairdata19.py` (native pairs), `pairdata21.py` (Make, Zapier, Data Mapper pairs) |
| New pairs, batches 1 and 2 (all their facts, steps and diagram labels) | `pairdata22.py`, `pairdata23.py`; pages built once by `newpairs22/23.py`, wired by `wire22/23.py` |
| Diagram labels | `pairdata20.py` |
| Hubs, API pages, HubSpot guide, report | `hubs.py`, `apipages.py` + `apidata.py`, `hspro.py`, `research.py` |
| Integration cost calculator (`/integration-cost-calculator/`, embeddable) | `calculator.py` (dataset read from the pair pages' calc-data, so prices follow the pair pages) |
| Theme, navigation, homepage chart and finder | `ui13.py` (see "Theme" in `scripts/README.md`) |
| About page "How this site is made" (keep every sentence true) | `about25.py` |
| Links between pages: related cards, link lists, guide tables, footer | `links24.py` (rules in `scripts/README.md`, "Links between pages"); checked by `linkcheck.py` |
| Jump links, guide figures | `ux18.py` |
| Editor, schema graph, share-image tags | `site16.py` |
| Markdown copies, llms.txt | `agent17.py` |
| Share images, icons | `og17.py`, `icons.py` |
| One-time text edits | `polish18.py` to `polish22.py`, `polish26.py`, `polish30.py`, `polish31.py` (all idempotent; keep them in the build) |
| Price-check dates: pair bylines, open data, About and homepage summaries | `prices27.py` (runs right after `pairfix.py apply`); the date of the latest check comes from `pricecheck.py` (now `pairdata28.py`), the exceptions from `pairdata27.py` |
| Ahrefs Web Analytics tag and the privacy text about it | `analytics29.py` (`text` and `tag` steps); its host is allowed in `security.py` |
| Security policy (always last) | `security.py` |

## Things that went wrong before (don't repeat)
- A polish script's regex re-matched after its own edit and pushed "Verified" dates forward on every run. Any
  one-time edit must be idempotent; `build_all.sh` catches it by running twice.
- The homepage links to each pair twice (chart cell and card). Find the card with `href="/stack/<pair>/" data-search=`.
- Every class used in HTML must exist in the CSS or start with `scm-`, or `check_all.sh` fails.
- `security.py` must run last after any change to a page's scripts.
- `pairfix.py selftest` must reproduce every pair page byte for byte. If a later script adds markup to pair pages,
  put it where pairfix's patterns don't reach (see `ux18.py`).
- A `newpairs` script copies a template page and swaps tool names. That rewrote the footer's first link on seven new pages, and nothing noticed for
  days. Links that are written once go stale: `links24.py` now rebuilds them on every build and `linkcheck.py` fails when a footer differs.
- Don't bring back link text like "Calculator →" or rows of links joined with "·". Link text names its target; links sit in sentences.
- Calculators left out free plans that have API access, so 14 pages showed a smaller hidden cost than the report and five said
  "No hidden cost" (fixed Nov 17). `pairfix.py` now adds such a free plan itself and stops the build for a page not in
  `pairdata26.FREE26`. The Make/Zapier comparison prices each tool at the plan those connectors can use (`model.MW_FLOOR`:
  Calendly Standard). Read the connector's own app page (apps.make.com/<app>) before letting a free plan into that comparison.
- No link exchanges. Google's spam policy lists "Excessive link exchanges" and "Exchanging goods or services for links" as link
  spam unless the link carries rel="nofollow" or "sponsored". Any link given in return for something (directory badges, a
  partner's mention) gets one of those; `links24.py` puts nofollow on the footer badges and `linkcheck.py` fails on a footer
  link to another site without it. A tool outside the index doesn't get a paragraph on our pages in return for a link.
- New pairs: `hspro.py` asserts every HubSpot pair needs Free, Starter or Professional, and a tool's Free tier must be in
  the calculator data whenever the tool's other pages list it (Airtable, HubSpot), or the forced-upgrade amount is wrong.
  Likewise a tier's API flag must match the tool's other pages (monday.com Basic has none), which `newpairs23.py` copies.

## Reading vendor pages
- `node scripts/docread.js <outdir> name=https://...` saves a page's text (Playwright).
- Can't be read from here, so leave those facts and dates alone: help.clickup.com, support.monday.com,
  help.activecampaign.com (bot check: don't try to get round it), help.salesforce.com, salesforce.com/sales/pricing (403),
  make.com/pricing, quickbooks.intuit.com/pricing (502 on Nov 28), pipedrive.com/pricing.
- Readable: apps.make.com/<app> and help.make.com (Make), help.zapier.com and zapier.com/apps/... (Zapier),
  knowledge.hubspot.com, calendly.com/help, docs.stripe.com, support.zendesk.com, intercom.com/help, mailchimp.com/help,
  the other tools' pricing pages (click the monthly/annual toggle; HubSpot's and Intercom's need a custom click) and
  legal.hubspot.com/hubspot-product-and-services-catalog (seat prices). Zendesk's pricing page shows annual prices only (Nov 28).

## Audits (claude-seo plugin)
- Sub-agent audits are expensive. Run only the categories a change could move, and resume an earlier auditor
  with SendMessage instead of starting a new one. Use the same rubric each round so scores stay comparable.
- Scores on Nov 15, 2026 (round 5), live site, with the authority/backlink part left out (the owner's chosen measure):
  Technical 94, Sitemap 96, Performance 100, AI agents 93, Schema 94, Visual 91, GEO 92, Content 89, SXO 76
  (Nov 11: 94, 96, 100, 92, 92, 90, 91, 89, 76). With authority counted: GEO 86, Content 85, SXO 72.
- How each was measured, so the next round matches: Content "with Authoritativeness removed"; GEO "excluding Authority & Brand,
  re-normalised"; SXO "without the Authority dimension", same five query/page pairs; Sitemap and Performance were measured
  directly (all sitemap URLs fetched; Lighthouse on /, /stack/hubspot-and-salesforce/, /integration-tax-2026/ and
  /hubspot-api-access/, phone and desktop). The auditors' findings files live in the session scratchpad and vanish with it.
- Check an auditor's numbers before acting on them. On Nov 15 the visual auditor reported a 0.24 layout shift and 36px menu
  links on phones; 54 page loads showed no shift and the links measure 44x47. The technical auditor missed that IndexNow had
  been used that day.
- Content needs first-hand evidence to pass 90: real screenshots from the owner. These pairs cost $0 to connect, so
  they can be tested for free: HubSpot + Slack, Stripe + Slack, Slack + Airtable, Slack + Calendly, ClickUp + Slack,
  HubSpot + Stripe.
- SXO can't reach 90 from on-site work: it leans on authority and on the homepage's search intent. The redesign moved it
  too (the homepage), not only Visual.

## Search Console access
- `.mcp.json` starts a Search Console MCP server through `scripts/gsc_mcp.sh` (PyPI `mcp-search-console`, pinned to
  0.4.2, code reviewed Nov 11, 2026: it only talks to Google's APIs). Its tools appear as `mcp__search-console__*`.
- It works only when the owner has saved a Google service-account key in the cloud environment's settings, under
  Environment variables, as `GSC_SERVICE_ACCOUNT_JSON='<the whole key file>'` (the single quotes keep its line
  breaks), and has added that service account as a user on the Search Console property.
- The key is a secret. Never ask for it in chat and never print it: no `env`, `printenv` or `set` output. To see
  whether it is there: `[ -n "${GSC_SERVICE_ACCOUNT_JSON:-}" ] && echo set`.
- A session reads environment variables when its VM starts: a new value shows up in a new session, or in an old one
  after it has sat idle for a few minutes.
- Tools missing? Run `bash scripts/gsc_mcp.sh < /dev/null`. It prints the reason (variable not set, key cut off at
  the first line break because the quotes were left out, key incomplete) and exits with 0 when the key is fine.
  If the owner can't get past it, ask for a Search Console export instead (Performance report as CSV, and the Pages
  indexing report).
- The connection is read-only: the server asks Google for the read-only scope, so it can't submit a sitemap or
  change the property. Writing needs `GSC_ALLOW_DESTRUCTIVE=true`, which also switches on the delete tools. Don't
  set it unless the owner asks.

## What Search Console showed (export of Nov 12, 2026: Oct 17 to Nov 10)
- No figures are kept here: this file is public. For the next comparison ask the owner for a Performance export
  with the date range "Last 3 months"; its Chart sheet lists every day, so the trend can be read from it.
- Indexing is not the problem. 98 of 101 sitemap pages had impressions. The three without: `/stack/asana-and-slack/`
  and `/stack/salesforce-and-zendesk/` (live since Oct 19) and `/pipedrive-integrations-cost/` (new on Nov 3).
- Ranking is the limit. The average position sits around page 6 and did not move in three weeks, so clicks are
  negligible. Nearly nine in ten impressions come from "<tool> <tool> integration" searches, where the vendors'
  own pages hold page 1. Titles and headings already match those searches: more on-page work won't change this.
  The domain's age (first seen Oct 18) and the lack of links will.
- Where the site already sits on pages 2 to 4: pairs with little competition (Xero + ActiveCampaign, Intercom +
  Stripe, Zendesk + Stripe, ActiveCampaign + Stripe, Stripe + Mailchimp, Slack + Calendly, ActiveCampaign +
  Calendly, monday.com + Slack), the Salesforce hub and the CRM guide. Question-style cost searches and a few API
  pages reach page 1, with very few searches behind them.
- Impressions from page 6 and deeper are mostly not people (rank-checking tools page that deep). Judge progress by
  position and clicks, not by the impression count.
- Export of Nov 17, 2026 ("Last 3 months", data to Nov 14): impressions per day kept rising week by week, the average
  position stayed around page 6, and clicks are still negligible (almost all on the homepage, from India, likely the owner's
  own visits). Monday.com + Slack is the page closest to page 1. Long question-style searches put the site in the top 6.
  The Nov 10 core update was still running, so judge only after it ends. The owner was advised to hold off on affiliate
  programs until real clicks come in.
- Of the seven pairs without setup steps, ActiveCampaign + Stripe and ClickUp + Slack are the closest to page 1:
  ask for those two help texts first.

## What Google says now (its own pages, read Nov 14 and 15, 2026)
- A core update began on Nov 10, 2026 and was still running on Nov 15 (status.search.google.com). Don't read anything into rankings until it has
  been finished for a week or two. Earlier in 2026: core updates on Mar 27 and May 21, spam updates in Mar, Jun, Aug and Sep.
- "Optimizing your website for generative AI features" (added May 2026): the same SEO basics decide AI Overviews and AI Mode. What counts most is
  content that isn't a commodity (here: the verified costs and the report). Not needed for Google: llms.txt, special markup, "chunking". llms.txt
  neither helps nor harms, so `agent17.py` stays as it is. Making a page for every variation of a search is scaled content abuse: the reason the
  grid grows in verified batches and not by the hundred.
- Measuring: Search Console has a "Generative AI performance" report. The preferred-sources page says a site must be "included in Search generative
  AI features in Search Console" to show as a preferred source in AI Mode and AI Overviews. The owner should check both (ask for a screenshot).
- FAQ rich results ended in May 2026 (documentation removed in June). The FAQ markup is harmless and stays; don't promise FAQ results in Google.
- Links: link text should describe the target, links shouldn't be chained next to each other, and every page worth finding needs a link from
  another page. That is what `links24.py` implements.
- AI-written content: Google asks for manual fact-checking (titles, descriptions and structured data included) and suggests telling readers how
  content was made. The first is the vendor-page rule above. The second is an open question for the owner (see "Still open").
- Bing: Webmaster Tools has an "AI Performance" report (Copilot citations) once the site is verified, and Bing wants IndexNow (`indexnow.py`).

## Design (since Nov 11, 2026)
- Idea: a printed fare chart. White paper, navy ink, Barlow type, thin rules. The homepage opens with a chart of
  every pair's 10-seat cost.
- Yellow means one thing only: money the sticker price doesn't show (a forced upgrade or a connector fee).
- Skills used for it: `example-skills:frontend-design` and `ui-ux-pro-max`. Not done yet, on purpose: removing the
  "→" on link text and the "A · B · C" date lines (pairfix patterns depend on them; do it carefully or not at all).

## Decisions the owner has made
- Editor is shown as Rakesh Kumar, with LinkedIn and GitHub links and "five years of experience across SaaS tools,
  sales and marketing operations, digital marketing and SEO, and web development" (the owner's own words).
- HubSpot + Salesforce keeps the Salesforce API add-on in its total, with the note explaining HubSpot's wording.
- No imitation screenshots. Diagrams drawn from page facts are fine and are labelled as diagrams.
- Design choices are left to Claude's judgment.
- Zendesk is priced at its annual-billing rates (Nov 28, 2026), because its pricing page shows no monthly prices. Suite Growth ($89, Nov 3)
  stays in the Zendesk calculators although that page doesn't list it and no pair needs it: the owner chose to keep it.
- Ahrefs Web Analytics runs on every page (Dec 2, 2026, the owner's request). The privacy page says what it sends; there's no cookie
  banner because it sets no cookies and stores nothing in the browser. Whether some visitors' laws still want consent is the owner's call.

## Still open
- Batch 3 candidates: the 63 empty cells. Readable directories that settle a pair: activecampaign.com/apps/<app> (who built it,
  which plans include it), notion.com/integrations/<app>, Airtable's sync articles, mailchimp.com/integrations/<app>,
  apps.xero.com search, monday.com/integrations/mailchimp and monday.com/pricing. clickup.com/integrations/<app> answers a
  few requests, then returns 403: don't push it. Left out of batch 2: Xero + Mailchimp (Mailchimp lists a Xero-built app
  that Xero's App Store doesn't show), Intercom + Notion (Fin per-resolution pricing), ClickUp + Intercom and ClickUp +
  Calendly (route and plan not stated), monday.com + Salesforce and ActiveCampaign + Salesforce or Zendesk (Enterprise only).
  Left out of batch 1 for a reason: Zendesk + QuickBooks and Airtable + Calendly
  (no readable vendor page says whether a native integration exists; zendesk.com/marketplace has a bot check),
  Pipedrive + Stripe (third-party Marketplace apps, pricing not read), Asana + Intercom (asana.com/apps/intercom is 404),
  Notion + Salesforce (needs Notion Enterprise, which the site doesn't price). help.asana.com doesn't render here.
- Eight native pairs have no setup steps because their help centres can't be read: activecampaign-and-pipedrive,
  activecampaign-and-slack, activecampaign-and-stripe, clickup-and-slack, clickup-and-zendesk, hubspot-and-clickup,
  hubspot-and-monday, monday-and-zendesk. The owner can paste the help text.
- Owner tasks: the GitHub repo description says 90 integrations (the owner updated it on Nov 15; update it after each batch); real
  screenshots from the free pairs; a fresh Search
  Console export in about a month ("Last 3 months"). The Google key only if the owner wants live access later.
- IndexNow (`python3 scripts/indexnow.py --since <date>`, then `--send`): the owner said yes for the Nov 15 changes. It contacts an outside
  service, so ask again before sending for a later change.
- Optional, only if the owner asks: a short captioned video for the Integration Tax report.
- A scheduled task re-checks prices on the 1st of each month (10:47 IST; it ran on Dec 1, next on Jan 1). It only reports. Moving the
  checked dates is a separate PR when the owner asks for it (they did on Nov 28 and Dec 2): see "Monthly price re-check" in `scripts/README.md`.

## State (update this)
- Nov 11, 2026: PRs #24 to #29 are merged and live. #24 to #28: setup steps on 52 of 59 pairs, diagrams, editor
  background, question headings. #29: the redesign (theme, homepage chart, share images, icons, `build_all.sh`, this file).
- Checked after #29 went live: 20 of 20 sampled files match the repo, fonts load, no console errors, Lighthouse
  100 / 100 / 100 / 100 with CLS 0 on the homepage, a pair page and a hub.
- Nov 12, 2026: the owner asked for Search Console access through github.com/AminForou/mcp-gsc. The repo side is
  done in PR #30 (`.mcp.json`, `scripts/gsc_mcp.sh`; tested with a throwaway key in nine saved shapes, and the real
  server starts through the script and lists 21 tools). The owner then chose to skip the key ("leave it") and
  uploaded a Performance export instead, so the connection stays inactive: the server shows "failed to connect",
  which is expected, not a bug. The owner's steps for the key are in PR #30's description if it is wanted later.
- Nov 12, 2026: read the owner's Search Console export; the findings are in "What Search Console showed". No site
  change came out of it. Suggested to the owner: URL Inspection on the three pages without impressions, and
  getting the Integration Tax report mentioned on other sites, which is the lever the data points to.
- Nov 12, 2026: batch 1 of the grid expansion: 17 new pairs (15 native, 2 through Make), each read on the vendors' pages
  that day; pages say so where a vendor names no plan. Merged with the Search Console setup as PR #30 and live: 25 of 25
  sampled files match the repo, every new page returns 200, no console errors, fonts load, no overflow at phone width.
- Nov 12, 2026, later: batch 2: 14 more pairs (5 native, 9 through Make), read the same day; 90 pairs in all. Merged as
  PR #31 and live: 26 of 26 sampled files match the repo, every new page returns 200, no console errors, no overflow.
- `robots.txt` now also keeps crawlers away from `/CLAUDE.md` and `/.mcp.json`. GitHub Pages serves every file in
  the repository, so working files that sit in the root need a Disallow line (`/scripts/` already had one).
- Nov 14, 2026: the owner asked for the Integration Tax report to cover all 90 pairs (AI search still quoted the old
  counts). `research.py` no longer excludes later pairs; the report follows the index. New headline: 53 of 90 carry a
  hidden cost, max $600. Merged as PR #32 and live (10 of 10 files match, no console errors). Known gap, not fixed: 14 pair pages show a lower extra cost than the report, because their
  calculators leave out the free plan of Calendly, Mailchimp, ClickUp or Slack; the report says so in its limitations.
  Fixing the pages would turn about 10 more cells yellow, so ask the owner first. (The owner said yes; fixed Nov 17, see below.)
- Nov 14, 2026: health check after the 31 new pairs (scripted, not the claude-seo auditors, so no new category scores):
  133 sitemap URLs all 200, self-canonical, unique titles/descriptions/H1s, schema parses, no broken links or orphans;
  Lighthouse 100/100/100/100 on the homepage, two new pair pages and the report. New pages are as unique as the older
  ones (about 23% of 5-word runs appear on no other pair page; closest page pair shares 59%). The Make-route pages are
  the most alike: don't add many more of that kind without something specific to say on each.
- Nov 14, 2026: the owner set up Bing Webmaster Tools; `BingSiteAuth.xml` in the root is its verification file (keep it,
  like the `google*.html` one). Bing's Backlinks and Keyword Research reports are the free source for that data.
- Nov 15, 2026: the owner asked for "next level" SEO: current guidance, all internal linking fixed, everything checked. Read Google's own pages
  (section above), mapped every internal link, then built `links24.py`. Before and after, pair pages: links from other pair pages went from a
  median of 9 for old pairs and 2 for new ones (nine pairs had none) to 5 to 7 for every pair; 51 of 59 older pages now link to a newer pair (was
  0); 217 links with the text "Calculator →" or "True-cost calculator →" are gone; the Freshdesk hub is linked from the homepage and 22 more pages
  (it was missing from the homepage, three guides and its own pairs); the HubSpot Professional guide is linked from 20 pages plus every footer
  (was 3); the report is linked in the text of 112 pages (was 3). Found and fixed on the way: seven new pair pages had a wrong first link in the
  footer. Every page is now one click from the homepage. `build_all.sh` and `check_all.sh` (now with `linkcheck.py`) pass.
- Nov 15, 2026: merged as PR #35 and live: 25 of 25 sampled files match the repo; seven pages at desktop and phone width in a browser: no console
  errors, no overflow, fonts load. With the owner's yes, the 131 URLs changed that day went to IndexNow (HTTP 200, accepted).
- Nov 15, 2026: the owner asked for the "How this site is made" note (`about25.py`): AI tools help read vendor pages, draft text and write the
  scripts; facts come from vendor pages with dates and links; Rakesh approves every change. Merged with the audit fixes below as PR #36 and live
  (12 of 12 files match; four changed pages fine in a browser). The four changed URLs went to IndexNow (HTTP 200).
- Nov 15, 2026: the owner asked for fresh claude-seo scores: round 5 above (seven auditors resumed after a usage-limit
  pause; Sitemap and Performance measured directly). Fixed from its findings, in PR #36 with the About note: the CRM guide
  still quoted the report's old upgrade range ($120-$251; `research.py` now writes the current one there), the homepage
  Dataset's dates (`site16.py` DATA_MODIFIED), the Salesforce API page's schema headline, and the About note now names the
  Pipedrive and Make price exceptions. Left for later: the webhook explainer is the same text on all 18 API pages; repo
  files such as /CLAUDE.md are served by GitHub Pages (moving to a deploy from a build folder needs the owner's settings).
- Nov 17, 2026: the owner asked whether iPads need extra work. Checked 7 pages at six iPad sizes (mini, Pro 11, Pro 12.9; portrait and
  landscape) in Chromium with touch: no overflow, menu links 47px tall, no console errors. Only change: the homepage's side-by-side hero
  (text beside the chart) needed a mouse (`pointer:fine`), so a 12.9" iPad in landscape got the stacked layout with empty space; the
  rule in `ui13.py` now needs only 1200px of width. Safari itself (WebKit) isn't installed here, so a look on a real iPad is still worth it.
- Nov 17, 2026: the owner asked for the 14-page fix. The 14 calculators now list the free plan of Calendly, Mailchimp, ClickUp
  or Slack (all have API access in the open data), so every page's hidden cost matches the report: 53 of 90 yellow on the
  homepage (was 48), the report's limitations note about the gap is gone. Found on the way: with Calendly Free listed, five
  native Calendly pages would have offered "Skip the native tier upgrade: connect via Make" for $10.59, but Make's Calendly
  trigger needs a paid Calendly plan (apps.make.com/calendly, read that day), so `model.MW_FLOOR` prices the Make and Zapier
  route at Calendly Standard ($130.59, more than native; the button doesn't show). 16 pair pages changed (the 14 plus
  intercom-and-calendly and slack-and-calendly, whose Make row went from $10.59 to $130.59), dated Nov 17; no checked date
  moved, no price changed. Changelog entries by `polish26.py`.
- Nov 17, 2026: PR #38 merged and live (13 of 13 files match; five changed pages fine in a browser). With the owner's yes, the
  19 URLs it changed went to IndexNow (HTTP 200); privacy and terms were left out (their sitemap date moved with the iPad CSS only).
- Nov 17, 2026: outreach emails. GoodDay (goodday.work) offered a dofollow link in return for a dofollow paragraph about GoodDay on
  the Xero hub: advised to accept their link but decline the return link (draft reply given). PeerPush (a launch directory):
  a free listing is optional, paid launches and its "100 directories" service are not worth it. Then, at the owner's request,
  the four footer badges (SaaSHub, Twelve Tools, Startup Fame, Fazier) got rel="nofollow"; a directory may drop its own link.
- Nov 28, 2026: the owner asked for today's date where prices are shown as checked. Every pricing page the calculators use was read
  again (billing toggles clicked): no price had changed, so only dates moved (`pairdata27.py` has the findings, `prices27.py` writes them).
  87 pair pages say "Prices checked · Nov 28, 2026" and name the prices that keep an older date: Salesforce (Oct 17), Pipedrive (indexed
  copy), QuickBooks (Nov 4), Make (third-party reviews), Zendesk's monthly prices (Nov 3). The three pages that use only Salesforce,
  Pipedrive or QuickBooks keep their dates; requirement and setup dates didn't move. Also re-dated: 14 hubs' price notes (not Pipedrive's
  or QuickBooks'), the HubSpot Professional guide (its knowledge-base date stays Nov 5), the report, the homepage, About and the open data,
  whose `verification` field now mirrors each page's byline. No price, total or yellow cell changed. Merged as PR #40 and live (15 of 15
  files match); with the owner's yes, the 105 URLs it changed went to IndexNow (HTTP 200).
- Nov 28, 2026, later: the owner chose annual rates for Zendesk. `pairdata27.TIERS27` sets Suite Team $55, Suite Growth $89 and Suite
  Professional $115, with no separate annual price, as for ActiveCampaign and Pipedrive; `prices27.py` writes them and every pair's 10-seat
  total into the open data. The 11 Zendesk pairs are $140 a month lower at 10 seats; hidden costs are unchanged (53 of 90). Pages that
  show those totals (related cards, hubs, the three hand-written guides, the Zendesk API page) are dated Nov 28. Merged as PR #41 and live
  (15 of 15 files match); with the owner's yes, the 62 URLs it changed went to IndexNow (HTTP 200).
- Dec 2, 2026: the owner asked for a price check with that day's date. Every pricing page was read again with the Nov 28 readers; no price
  had changed (Intercom read after flipping its billing switch; Salesforce, Pipedrive, QuickBooks and Make still unreadable). The date
  now comes from one place, `pricecheck.py` (round file `pairdata28.py`), which prices27, pairfix, hubs, hspro, research, ui13 and site16
  read, and the About and homepage sentences are matched by pattern, so the next check changes one import plus its changelog entries.
  87 pair pages, 14 hubs, the HubSpot Professional guide, the report, homepage, About and the open data now say Dec 2. Merged as PR #43
  and live (14 of 14 files match); with the owner's go-ahead, the 105 URLs it changed went to IndexNow (HTTP 200).
- Dec 2, 2026, later: the owner asked for Ahrefs Web Analytics (data-key from their Ahrefs project). `analytics29.py` adds the script
  to all 134 pages and rewrites privacy sections 1 and 2 (the page promised to change before any analytics was added), from
  ahrefs.com/web-analytics and the script itself: no cookies or browser storage; it sends page address and title, referrer, language and
  screen size. A browser test (event intercepted, not sent) showed no security-policy errors. Lesson: a step that edits pages after
  `sitemap16.py` broke repeatability (pages without dateModified take lastmod from git status), so the tag step runs before it. PR open.
- Dec 19, 2026: site work handed back to the agent (no Claude subscription for now), quality bar unchanged.
  First change: `polish30.py` adds sentence links from the Integration Tax report and the Slack and Stripe
  hubs to the ten priority pair pages (highest impressions, plus the low-competition pairs closest to page 1
  in the November exports); the tables already linked them, the text did not. Pair pages already open with a
  summary answer, so no short-answer line was added. No price, requirement or checked date changed; About
  changelog entry added. Same PR, later that day: `polish31.py` + a `pairfix.py` pre-render change fix the
  calculator Incremental card, which defaulted to the full stack total ($140 on Monday + Slack, whose verdict
  is $0 extra) and, toggled on, measured over the cheapest plan of any kind instead of the cheapest API plan
  (the report's hidden-cost definition, `model.compute` UP). It now opens on UP with the toggle on; the JS
  bundle baseline matches. PR open, owner to merge.
- Dec 19, 2026, later: `calculator.py` builds `/integration-cost-calculator/` (any two of the 18 tools, team size, required plans, connector fee, hidden cost, Make alternative, `?a=&b=&seats=` deep links, `?embed=1` iframe with attribution) from the pair pages' calc-data; pairs outside the 90 show a labelled unverified Make-route estimate. The report gained a calculator lead box and a "When middleware beats native" section (17 of 58 native pairs cheaper via Make on paper, Calendly counted at Standard because its webhooks need it); footer, homepage, hubs and the hand-written guides link to the calculator; sitemap 134 URLs. No price, requirement or checked date changed. PR open, owner to merge.
