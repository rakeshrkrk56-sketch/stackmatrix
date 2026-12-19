"""2026-12-19. One-time, idempotent: the calculator's Incremental figure defaults to the true hidden cost.

Found by the Dec 19 claude-seo-style audit: with "I already pay for both applications"
off (the old default), the Incremental card repeated the full stack total, so
Monday + Slack showed $140 next to a verdict that connecting adds nothing, and
Slack + Zendesk showed $550 against a $0 hidden cost. Turning the toggle on did not
match the verdict either: the calculator JS measured the extra over each tool's
cheapest plan of any kind (Monday Basic, which has no integrations), while the page
and the report define the hidden cost over the cheapest plan with API access
(model.compute's UP).

Fix, all three layers saying the same thing:
- pairfix.py pre-renders calc-incr as UP (the hidden cost), not the stack total.
- Here: the toggle defaults on, its help text and the card note name the API-plan
  baseline, and the "$0 extra" badge is visible in the static HTML when UP is 0.
- The calculator bundle's baseline tier is the cheapest plan with API access, so
  the figure the JS recomputes on load equals the pre-rendered one. Unchecking the
  toggle still shows the full stack cost, as before.
No price, plan requirement, total or checked date changes.
Run after polish30.py (build_all.sh order).
"""
import glob, json, re, sys
sys.path.insert(0, "scripts")
from model import compute

NOTE_OLD = "Full stack cost — turn on “I already pay for both applications” to see only the extra upgrade cost."
NOTE_NEW = ("Only the extra cost over the cheapest plans with API access "
            "(forced upgrades + middleware + usage + maintenance) — the hidden cost this page reports.")
HELP_OLD = "Show incremental integration cost only — base plan costs are subtracted unless an upgrade is forced by the API/webhook gate."
HELP_NEW = "Show only the extra cost over the cheapest plans with API access — forced upgrades and middleware fees."
BOX_OLD = '<input id="calc-incremental" type="checkbox" class="mt-1 h-5 w-5 accent-indigo-600">'
BOX_NEW = '<input id="calc-incremental" type="checkbox" checked class="mt-1 h-5 w-5 accent-indigo-600">'
BADGE_OLD = '<div id="calc-included-badge" class="mt-4 hidden rounded-xl'
BADGE_NEW = '<div id="calc-included-badge" class="mt-4 rounded-xl'

n = 0
for path in sorted(glob.glob("stack/*/index.html")):
    s = open(path, encoding="utf-8").read(); s0 = s
    d = json.loads(re.search(r'id="calc-data">(.*?)</script>', s).group(1))
    up = compute(d)["UP"]
    for old, new in ((BOX_OLD, BOX_NEW), (HELP_OLD, HELP_NEW), (NOTE_OLD, NOTE_NEW)):
        if old in s:
            assert s.count(old) == 1, (path, old[:50])
            s = s.replace(old, new, 1)
        else:
            assert new in s, (path, "neither old nor new:", old[:50])
    if up == 0 and BADGE_OLD in s:
        s = s.replace(BADGE_OLD, BADGE_NEW, 1)
    if s != s0:
        open(path, "w", encoding="utf-8").write(s); n += 1

# Calculator bundle: baseline = cheapest plan with API access (was: cheapest plan of any kind),
# and the note the JS writes matches the pre-rendered one.
JS_OLD = 'function J(e,t,l=""){return!e||!e.length?null:e.reduce((n,r)=>f(r,t,l)<f(n,t,l)?r:n)}'
JS_NEW = ('function J(e,t,l=""){if(!e||!e.length)return null;const a=e.filter(r=>r.has_api_access);'
          'return(a.length?a:e).reduce((n,r)=>f(r,t,l)<f(n,t,l)?r:n)}')
JS_NOTE_OLD = "Only the extra cost over the cheapest plans you already pay for (forced upgrades + middleware + usage + maintenance)."
bundles = [p for p in glob.glob("_astro/*.js") if "calc-incr" in open(p, encoding="utf-8").read()]
assert bundles, "calculator bundle not found"
for path in bundles:
    s = open(path, encoding="utf-8").read(); s0 = s
    for old, new in ((JS_OLD, JS_NEW), (JS_NOTE_OLD, NOTE_NEW)):
        if old in s:
            assert s.count(old) == 1, (path, old[:50])
            s = s.replace(old, new, 1)
        else:
            assert new in s, (path, "neither old nor new:", old[:50])
    if s != s0:
        open(path, "w", encoding="utf-8").write(s); n += 1

# --- About changelog, newest first (same day as polish30, so it goes above that entry) ---
ABOUT_UL = '<ul class="mt-4 space-y-3 text-sm leading-relaxed text-slate-600"> '
LI = '<li><strong class="text-slate-800">'
s = open("about/index.html", encoding="utf-8").read()
if "Calculator now opens on the hidden cost." not in s:
    anchor = ABOUT_UL + LI + "Dec 19, 2026 — Sentence links to ten pair pages."
    assert s.count(anchor) == 1, "about changelog anchor"
    s = s.replace(anchor, ABOUT_UL + LI + "Dec 19, 2026 — Calculator now opens on the hidden cost.</strong> "
                  "Each pair page&#39;s Incremental figure used to repeat the full stack total until a toggle "
                  "was switched on, so a pair that costs nothing extra to connect could show $140 or $550 "
                  "there. It now opens on the extra cost over the cheapest plans with API access — the hidden "
                  "cost the page reports — and the full stack total is still shown beside it. No price, plan "
                  "requirement or checked date changed.</li> "
                  + LI + "Dec 19, 2026 — Sentence links to ten pair pages.", 1)
    open("about/index.html", "w", encoding="utf-8").write(s); n += 1

print("polish31: files changed:", n)
