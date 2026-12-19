"""Build /integration-cost-calculator/ from the live pair pages. Run from repo root.

The dataset (tools, tiers, required plans, connector fees) is read from each pair
page's calc-data block, so a price change that reaches the pair pages reaches this
calculator on the next build. Nothing here is hand-priced. The page shell (header,
footer, theme) comes from a hub page via hubs.render, like research.py.
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hubs import render, read, esc, SITE
from model import MAKE_MONTHLY
from pricecheck import TXT as PRICES_TXT

SLUG = "integration-cost-calculator"
URL = f"{SITE}/{SLUG}/"
MAKE_ANNUAL = 9          # Make Core billed annually (model.py notes the monthly price)
PUBLISHED = "2026-12-19"

STYLE = """.scm-calc-grid{display:grid;gap:1rem}@media(min-width:640px){.scm-calc-grid{grid-template-columns:1fr 1fr 10rem}}
.scm-calc-label{display:block;font-size:.875rem;font-weight:600;color:#334155;margin-bottom:.375rem}
.scm-calc-input{width:100%;border:1px solid #cbd5e1;border-radius:.5rem;padding:.625rem .75rem;background:#fff;font-size:1rem;color:#0f172a}
.scm-calc-result{margin-top:1.5rem;border:1px solid #e2e8f0;border-radius:.75rem;background:#f8fafc;padding:1.25rem}
.scm-calc-big{font-size:2rem;font-weight:800;letter-spacing:-.02em;color:#0f172a}
.scm-calc-rows{margin-top:1rem;display:grid;gap:.5rem;font-size:.95rem;color:#334155}
.scm-calc-row{display:flex;justify-content:space-between;gap:1rem;border-top:1px solid #e2e8f0;padding-top:.5rem}
.scm-calc-btn{display:inline-block;border:1px solid #c7d2fe;background:#eef2ff;color:#3730a3;border-radius:.5rem;padding:.5rem .875rem;font-size:.875rem;font-weight:600;cursor:pointer;text-decoration:none}
.scm-calc-embed{width:100%;min-height:7rem;border:1px solid #cbd5e1;border-radius:.5rem;padding:.75rem;font-family:ui-monospace,monospace;font-size:.8rem;color:#334155;background:#fff}
.scm-faq{border-top:1px solid #e2e8f0;padding:.875rem 0}
body.scm-embed header,body.scm-embed footer,body.scm-embed .scm-hide-embed{display:none}"""

SCRIPT = r"""(function(){
var D=JSON.parse(document.getElementById('calc-dataset').textContent);
var A=document.getElementById('tool-a'),B=document.getElementById('tool-b'),S=document.getElementById('seats'),R=document.getElementById('result');
if(new URLSearchParams(location.search).get('embed')==='1')document.body.classList.add('scm-embed');
function money(x){return '$'+x.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})}
function tierCost(slug,tier,seats){var s=Math.max(seats,tier.minSeats||1);var add=(slug==='salesforce'&&tier.tier_name==='Professional')?25*s:0;return (tier.base||0)+(tier.perSeat||0)*s+add}
function cheapestApi(slug,seats){var best=null;D.tools[slug].tiers.forEach(function(t){if(!t.api)return;var c=tierCost(slug,t,seats);if(!best||c<best.cost)best={tier:t,cost:c}});return best}
function cheapestMw(slug,seats){var ca=cheapestApi(slug,seats);if(slug==='calendly'){var std=D.tools[slug].tiers.filter(function(t){return t.tier_name==='Standard'})[0];var c=tierCost(slug,std,seats);if(c>ca.cost)return{tier:std,cost:c}}return ca}
function findPair(a,b){for(var slug in D.pairs){var p=D.pairs[slug];if((p.a===a&&p.b===b)||(p.a===b&&p.b===a))return{slug:slug,p:p,flipped:p.a!==a}}return null}
function row(label,value){return '<div class="scm-calc-row"><span>'+label+'</span><strong>'+value+'</strong></div>'}
function render(){
 var a=A.value,b=B.value,seats=Math.max(1,parseInt(S.value,10)||10);
 var nameA=D.tools[a].name,nameB=D.tools[b].name;
 var url=location.origin+location.pathname+'?a='+a+'&b='+b+'&seats='+seats;
 history.replaceState(null,'',url);
 var text=encodeURIComponent('What does connecting '+nameA+' and '+nameB+' really cost?');
 document.getElementById('share-x').href='https://twitter.com/intent/tweet?text='+text+'&url='+encodeURIComponent(url);
 document.getElementById('share-li').href='https://www.linkedin.com/sharing/share-offsite/?url='+encodeURIComponent(url);
 if(a===b){R.innerHTML='<p class="leading-relaxed text-slate-700">Pick two different tools.</p>';return}
 var baseA=cheapestApi(a,seats),baseB=cheapestApi(b,seats),baseline=baseA.cost+baseB.cost;
 var makeRoute=cheapestMw(a,seats).cost+cheapestMw(b,seats).cost+D.makeMonthly;
 var found=findPair(a,b),html='';
 if(found){
  var p=found.p,reqAName=found.flipped?p.reqB:p.reqA,reqBName=found.flipped?p.reqA:p.reqB;
  var reqA=D.tools[a].tiers.filter(function(t){return t.tier_name===reqAName})[0];
  var reqB=D.tools[b].tiers.filter(function(t){return t.tier_name===reqBName})[0];
  var total=tierCost(a,reqA,seats)+tierCost(b,reqB,seats)+p.mw;
  var hidden=total-baseline;
  html+='<p class="text-sm font-semibold uppercase tracking-wide text-slate-500">'+(p.mw>0?'Connector route':'Native integration')+' · '+seats+' seats</p>';
  html+='<p class="scm-calc-big">'+money(total)+'<span class="text-sm font-semibold text-slate-500">/mo · '+money(total*12)+'/yr</span></p>';
  html+='<div class="scm-calc-rows">';
  html+=row(nameA+' '+reqAName+' (required plan)',money(tierCost(a,reqA,seats))+'/mo');
  html+=row(nameB+' '+reqBName+' (required plan)',money(tierCost(b,reqB,seats))+'/mo');
  html+=row(p.mw>0?'Connector fee (Make/Zapier)':'Connector fee',p.mw>0?money(p.mw)+'/mo':'None — native');
  html+=row('Cheapest API-capable plans ('+baseA.tier.tier_name+' + '+baseB.tier.tier_name+')',money(baseline)+'/mo');
  html+=row('Hidden cost of connecting them',hidden>0?money(hidden)+'/mo':'$0 — no hidden cost');
  if(p.mw===0)html+=row('Alternative via Make (cheapest API plans + Make Core)',money(makeRoute)+'/mo');
  html+='</div>';
  html+='<p class="mt-4 text-sm leading-relaxed text-slate-600">Setup steps, sync direction and sources: <a class="font-medium text-indigo-600 hover:underline" href ="/stack/'+found.slug+'/">'+nameA+' + '+nameB+' integration cost</a>. Tool hubs: <a class="font-medium text-indigo-600 hover:underline" href ="/'+a+'-integrations-cost/">'+nameA+' integration costs</a> · <a class="font-medium text-indigo-600 hover:underline" href ="/'+b+'-integrations-cost/">'+nameB+' integration costs</a>.</p>';
 }else{
  html+='<p class="text-sm font-semibold uppercase tracking-wide text-slate-500">Not in the verified index yet · '+seats+' seats</p>';
  html+='<p class="scm-calc-big">'+money(makeRoute)+'<span class="text-sm font-semibold text-slate-500">/mo estimated via Make</span></p>';
  html+='<div class="scm-calc-rows">';
  html+=row(nameA+' '+cheapestMw(a,seats).tier.tier_name+' (cheapest plan a connector can use)',money(cheapestMw(a,seats).cost)+'/mo');
  html+=row(nameB+' '+cheapestMw(b,seats).tier.tier_name+' (cheapest plan a connector can use)',money(cheapestMw(b,seats).cost)+'/mo');
  html+=row('Make Core connector',money(D.makeMonthly)+'/mo');
  html+='</div>';
  html+='<p class="mt-4 text-sm leading-relaxed text-slate-600">We have not verified a native '+nameA+' + '+nameB+' route against vendor docs, so this is a connector-route estimate only, not a verified figure. Browse the <a class="font-medium text-indigo-600 hover:underline" href="/#pairs">PAIRCOUNT verified pairs</a> or the <a class="font-medium text-indigo-600 hover:underline" href="/integration-tax-2026/">Integration Tax 2026 report</a>.</p>';
 }
 R.innerHTML=html;
}
var q=new URLSearchParams(location.search);
A.value=D.tools[q.get('a')]&&q.get('a')!==q.get('b')?q.get('a'):'hubspot';
B.value=D.tools[q.get('b')]&&q.get('b')!==A.value?q.get('b'):'slack';
if(q.get('seats'))S.value=Math.max(1,parseInt(q.get('seats'),10)||10);
[A,B,S].forEach(function(el){el.addEventListener('input',render);el.addEventListener('change',render)});
document.getElementById('embed-code').value='<iframe src="https://stackcostmatrix.com/integration-cost-calculator/?embed=1" width="100%" height="640" style="border:0" loading="lazy" title="True Cost of Integration Calculator"></iframe>\n<p>Calculator by <a href="https://stackcostmatrix.com/integration-cost-calculator/">StackCostMatrix</a> — data from PAIRCOUNT SaaS integrations checked against vendor docs.</p>';
function copyBtn(id,getText,label){var btn=document.getElementById(id);btn.addEventListener('click',function(){navigator.clipboard.writeText(getText()).then(function(){btn.textContent='Copied';setTimeout(function(){btn.textContent=label},1600)})})}
copyBtn('copy-link',function(){return location.href},'Copy link to this result');
copyBtn('copy-embed',function(){return document.getElementById('embed-code').value},'Copy embed code');
render();
})();"""

def dataset():
    tools, pairs = {}, {}
    for f in sorted(glob.glob("stack/*/index.html")):
        slug = f.split("/")[1]
        d = json.loads(re.search(r'id="calc-data">(.*?)</script>', read(f), re.S).group(1))
        a, b = d["tools"]
        for t in (a, b):
            entry = dict(name=t["name"], tiers=t["tiers"])
            if t["slug"] in tools:
                assert tools[t["slug"]] == entry, f"tier data for {t['slug']} differs between pair pages"
            tools[t["slug"]] = entry
        pairs[slug] = dict(a=a["slug"], b=b["slug"], reqA=a["required"], reqB=b["required"],
                           mw=d["middleware"], mwAnnual=d.get("middlewareAnnual", d["middleware"]))
    note = (f"Plan prices checked {PRICES_TXT} (Salesforce Oct 17, 2026; QuickBooks Nov 4, 2026; "
            f"Zendesk Suite Growth Nov 3, 2026; Make monthly price from third-party pricing reviews).")
    return dict(tools=dict(sorted(tools.items())), pairs=pairs,
                makeMonthly=MAKE_MONTHLY, makeAnnual=MAKE_ANNUAL, dataNote=note), note

def options(tools):
    return "".join(f'<option value="{s}">{esc(t["name"])}</option>'
                   for s, t in sorted(tools.items(), key=lambda kv: kv[1]["name"].lower()))

def build():
    D, note = dataset()
    n_pairs, n_tools = len(D["pairs"]), len(D["tools"])
    n_possible = n_tools * (n_tools - 1) // 2
    title = "Integration Cost Calculator: True Cost of Connecting SaaS Tools"
    desc = (f"Free calculator: pick two of {n_tools} B2B tools and a team size to see the plans their integration "
            f"really needs, any Make or Zapier fee, and the hidden monthly cost across {n_pairs} verified pairs.")
    faqs = [
        ("What does this calculator measure?",
         "It adds the cheapest plans that actually run each integration in the StackCostMatrix index, plus any Make or Zapier connector fee, "
         "and compares that with the cheapest plans that include API access. The difference is the hidden cost of connecting the two tools."),
        ("Why do some pairs show no verified native route?",
         f"The index covers {n_pairs} of the {n_possible} possible pairs among {n_tools} tools. For a pair outside the index we have not verified "
         "the native plan requirements against vendor docs, so the calculator shows only a middleware-route estimate from the cheapest "
         "API-capable plans and labels it as unverified."),
        ("Are the prices current?",
         f"Plan prices were checked on {PRICES_TXT}, with older dates for Salesforce (Oct 17, 2026), QuickBooks (Nov 4, 2026) and "
         "Zendesk Suite Growth (Nov 3, 2026). Vendors change prices without notice, so confirm on the vendor pricing page before buying."),
        ("Can I embed this calculator on my site?",
         "Yes. Copy the embed snippet below. It loads this page in an iframe and includes an attribution link to StackCostMatrix, "
         "which is how the free calculator is licensed for reuse."),
    ]
    faq_html = ('<section class="mt-10 rounded-xl border border-slate-200 bg-white p-6 shadow-sm sm:p-8 scm-hide-embed" aria-label="FAQ"> '
                '<h2 class="text-xl font-bold">FAQ</h2><div class="mt-2">' +
                "".join(f'<details class="scm-faq"><summary class="cursor-pointer font-semibold text-slate-900">{esc(q)}</summary> '
                        f'<p class="mt-2 text-sm leading-relaxed text-slate-600">{esc(a)}</p></details>' for q, a in faqs) +
                '</div> </section>')
    opts = options(D["tools"])
    body = f"""<section class="mx-auto max-w-4xl">
<nav class="mb-6 text-sm text-slate-500 scm-hide-embed" aria-label="Breadcrumb"><a href="/" class="hover:text-indigo-600">Home</a> <span class="mx-2">/</span> <span class="text-slate-700">Integration cost calculator</span></nav>
<h1 class="text-3xl font-bold tracking-tight sm:text-4xl">True Cost of Integration Calculator</h1>
<p class="mt-4 max-w-3xl text-lg leading-relaxed text-slate-700">Connecting two SaaS tools often costs more than the sticker price: the integration may only work on a higher plan, or need a Make or Zapier connector. Pick two tools and a team size to see the plans the connection really needs and the hidden monthly cost, from <a href="/integration-tax-2026/" class="font-medium text-indigo-600 hover:underline">{n_pairs} integrations checked against vendor docs</a>.</p>
<section class="mt-10 rounded-xl border border-slate-200 bg-white p-6 shadow-sm sm:p-8" aria-label="Integration cost calculator">
<div class="scm-calc-grid">
<div><label class="scm-calc-label" for="tool-a">First tool</label><select class="scm-calc-input" id="tool-a">{opts}</select></div>
<div><label class="scm-calc-label" for="tool-b">Second tool</label><select class="scm-calc-input" id="tool-b">{opts}</select></div>
<div><label class="scm-calc-label" for="seats">Team size (seats)</label><input class="scm-calc-input" id="seats" type="number" min="1" max="10000" step="1" value="10"></div>
</div>
<div class="scm-calc-result" id="result" aria-live="polite"></div>
<p class="mt-4 flex flex-wrap gap-2 scm-hide-embed"><button class="scm-calc-btn" id="copy-link" type="button">Copy link to this result</button> <a class="scm-calc-btn" id="share-x" href="#" target="_blank" rel="noopener">Share on X</a> <a class="scm-calc-btn" id="share-li" href="#" target="_blank" rel="noopener">Share on LinkedIn</a></p>
</section>
<section class="mt-10 rounded-xl border border-slate-200 bg-white p-6 shadow-sm sm:p-8 scm-hide-embed" aria-label="Embed this calculator">
<h2 class="text-xl font-bold">Embed this calculator on your site</h2>
<p class="mt-3 leading-relaxed text-slate-700">Free to embed with attribution. Paste this snippet into any page; it loads the calculator above and links back to StackCostMatrix, the source of the underlying <a href="/data/integration-pairs.json" class="font-medium text-indigo-600 hover:underline">open dataset (CC BY 4.0)</a>.</p>
<textarea class="scm-calc-embed mt-4" id="embed-code" readonly></textarea>
<p class="mt-3"><button class="scm-calc-btn" id="copy-embed" type="button">Copy embed code</button></p>
</section>
<section class="mt-10 rounded-xl border border-slate-200 bg-white p-6 shadow-sm sm:p-8 scm-hide-embed" aria-label="Methodology">
<h2 class="text-xl font-bold">How the numbers work</h2>
<p class="mt-3 leading-relaxed text-slate-700">For each of the {n_pairs} pairs in the index, the required plans are the cheapest plans on which the integration actually runs, checked against the vendors&#39; own docs. The hidden cost is that total, plus any connector fee, minus what the same team would pay on each tool&#39;s cheapest plan with API access. Salesforce Professional includes its $25 per seat API add-on. The Make alternative prices each tool at the cheapest plan a Make or Zapier route can use, plus Make Core at ${MAKE_MONTHLY}/mo billed monthly; connector bills grow with task volume, which this calculator does not model.</p>
<p class="mt-3 leading-relaxed text-slate-700">{esc(note)} Full method and findings: <a href="/integration-tax-2026/" class="font-medium text-indigo-600 hover:underline">The Integration Tax 2026</a>. Every pair page, such as <a href="/stack/hubspot-and-slack/" class="font-medium text-indigo-600 hover:underline">HubSpot + Slack</a>, shows the same calculation with setup steps.</p>
</section>
{faq_html}
</section>
<style>{STYLE}</style>
<script type="application/json" id="calc-dataset">{json.dumps(D, ensure_ascii=False, separators=(",", ":"))}</script>
<script>{SCRIPT.replace("PAIRCOUNT", str(n_pairs))}</script>"""
    ld = [
        {"@context": "https://schema.org", "@type": "WebApplication", "name": "True Cost of Integration Calculator", "url": URL,
         "applicationCategory": "BusinessApplication", "operatingSystem": "Web",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "publisher": {"@type": "Organization", "name": "StackCostMatrix", "url": f"{SITE}/"},
         "datePublished": PUBLISHED, "dateModified": PUBLISHED},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Integration cost calculator", "item": URL}]},
    ]
    from site16 import fix_ld
    page = dict(title=title, desc=desc, url=URL, body=body, ld=fix_ld(ld))
    os.makedirs(SLUG, exist_ok=True)
    open(f"{SLUG}/index.html", "w", encoding="utf-8").write(render(read("hubspot-integrations-cost/index.html"), page))
    print(f"calculator: {n_tools} tools, {n_pairs} pairs -> {SLUG}/index.html")

if __name__ == "__main__":
    build()
