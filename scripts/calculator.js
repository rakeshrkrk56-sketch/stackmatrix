(() => {
  const $ = id => document.getElementById(id);
  const {tools, pairs, makeMonthly, makeAnnual} = JSON.parse($('calc-dataset').textContent);
  const usd = new Intl.NumberFormat('en-US', {style:'currency', currency:'USD'});
  const money = cents => usd.format(cents / 100);
  const first = $('tool-a'), second = $('tool-b'), size = $('seats');
  const query = new URLSearchParams(location.search);
  const embed = query.get('embed') === '1';
  document.body.classList.toggle('scm-embed', embed);
  const validTool = slug => Object.hasOwn(tools, slug);
  first.value = validTool(query.get('a')) ? query.get('a') : 'pipedrive';
  second.value = validTool(query.get('b')) ? query.get('b') : 'xero';
  size.value = query.get('seats') ?? '10';
  let annual = query.get('billing') === 'annual';
  let csv = '';

  const colors = {asana:'#e5446d', pipedrive:'#17674e', xero:'#0087aa', slack:'#542154', hubspot:'#d54a13',
    salesforce:'#096ca9', stripe:'#6556df', intercom:'#155fba', mailchimp:'#866704', notion:'#222', quickbooks:'#277514'};
  function mark(id, slug) {
    const tag = $(id);
    tag.textContent = slug === 'pipedrive' ? 'p' : slug === 'xero' ? 'xero' : tools[slug].name[0];
    tag.dataset.brand = slug;
    tag.style.background = colors[slug] || '#304774';
  }

  // Work in cents so flat subscription fees and per-seat prices add up exactly.
  function quote(a, b, route, seats, yearly) {
    const make = Math.round(100 * (yearly ? makeAnnual : makeMonthly));
    const connector = route ? Math.round(100 * (yearly ? route.mwAnnual : route.mw)) : make;
    const lines = [a,b].map(slug => {
      const tool = tools[slug];
      function cost(tier) {
        const count = Math.max(seats, tier.minSeats || 1);
        const flat = yearly ? tier.annualBase ?? tier.base : tier.base;
        const rate = yearly ? tier.annualPerSeat ?? tier.perSeat : tier.perSeat;
        const api = slug === 'salesforce' && tier.tier_name === 'Professional' ? 25 : 0;
        return Math.round(100 * ((flat || 0) + ((rate || 0) + api) * count));
      }
      const baseline = tool.tiers.filter(t => t.api).sort((x,y) => cost(x)-cost(y))[0];
      const tier = name => tool.tiers.find(t => t.tier_name === name);
      const fallback = slug === 'calendly' ? tier('Standard') : baseline;
      const plan = route ? tier(slug === route.a ? route.reqA : route.reqB) : fallback;
      return {name: tool.name, plan: plan.tier_name, amount: cost(plan), floor: cost(baseline), fallback: cost(fallback)};
    });
    const total = lines[0].amount + lines[1].amount + connector;
    const extra = total - lines[0].floor - lines[1].floor;
    const compare = lines[0].fallback + lines[1].fallback + make;
    const name = route ? route.connector || 'Native integration' : 'Make Core';
    lines.push({name, plan: connector ? 'Connector' : 'Included', amount:connector});
    return {total, extra, compare, lines};
  }

  function render() {
    const a = first.value, b = second.value, seats = size.valueAsNumber;
    const invalid = !Number.isInteger(seats) || seats < 1 || seats > 10000;
    mark('mark-a',a); mark('mark-b',b);
    $('monthly').setAttribute('aria-pressed', !annual);
    $('annual').setAttribute('aria-pressed', annual);
    $('seat-error').hidden = !invalid;
    $('seat-error').textContent = invalid ? 'Enter a whole number from 1 to 10,000.' : '';
    size.setAttribute('aria-invalid', invalid);
    $('minus').disabled = !invalid && seats <= 1;
    $('plus').disabled = !invalid && seats >= 10000;
    $('scale').value = invalid ? 1 : Math.min(seats,100);
    $('scale').style.setProperty('--progress', ($('scale').value-1)/99*100 + '%');
    $('copy-status').textContent = '';
    const unavailable = invalid || a === b;
    for (const id of ['export','copy-link','copy-embed']) $(id).disabled = unavailable;
    if (unavailable) {
      $('result').innerHTML = `<div class="scm-empty">${invalid ? 'Choose a valid team size to see your estimate.' : 'Choose two different tools to compare costs.'}</div>`;
      $('route-notes').replaceChildren();
      $('billing-copy').replaceChildren();
      $('embed-code').value = '';
      for (const id of ['share-x','share-li']) $(id).removeAttribute('href');
      csv = '';
      return;
    }
    const slug = [`${a}-and-${b}`,`${b}-and-${a}`].find(key => pairs[key]);
    const route = pairs[slug];
    const monthly = quote(a,b,route,seats,false), prepaid = quote(a,b,route,seats,true);
    const {total, extra, lines, compare} = annual ? prepaid : monthly;
    const savings = (monthly.total - prepaid.total)*12;
    const basis = annual ? 'Annual billing' : 'Monthly billing';
    const kind = !route ? 'Unverified estimate' : route.connector ? 'Connector' : 'Native';
    const notes = [];
    if (!route) notes.push('Outside the index. This Make estimate is not a verified connection. Confirm app support and limits before budgeting.');
    if (route?.note) notes.push(route.note);
    if ([a,b].includes('salesforce') && !route?.note?.includes('Salesforce API')) notes.push('The Professional rate assumes a $25 per-seat API add-on. Check your contract.');
    if (route && !route.connector) notes.push(`A separate workflow via Make is estimated at ${money(compare)}/month, using ${annual ? "annual" : "monthly"} connector rates. Check that it supports the required triggers and actions.`);
    const fixedAnnual = [a,b].filter(x => ['pipedrive','activecampaign','zendesk'].includes(x)).map(x => tools[x].name);
    $('billing-copy').textContent = [savings > 0 ? `${annual ? 'You save' : 'Annual billing saves'} ${money(savings)} per year.` : 'No separate annual discount in this estimate.',
      fixedAnnual.length ? `${fixedAnnual.join(' and ')} priced annually in both views.` : 'Rates without a second price stay the same.'].join(' ');
    const number = seats.toLocaleString('en-US');
    $('result').innerHTML = `
      <div class="scm-total-panel">
        <div class="scm-eyebrow">Estimated monthly cost</div>
        <div class="scm-amount"><strong id="total">${money(total)}</strong> / month</div>
        <div class="scm-annual-line">${money(total*12)} per year <span>·</span> ${money(total/seats)} per seat / mo</div>
      </div>
      <div class="scm-ledger">
        <div class="scm-inline"><h2>Cost breakdown</h2><span class="scm-label">${kind}</span></div>
        <div class="scm-bar" aria-hidden="true">${lines.map(l=>`<i style="width:${total ? l.amount/total*100 : 0}%"></i>`).join('')}</div>
        ${lines.map(l=>`<div class="scm-line"><i></i><span>${l.name} <small>${l.plan}</small></span><strong>${money(l.amount)}</strong></div>`).join('')}
        <div class="scm-extra"><span>Extra cost to connect</span><strong>${money(extra)}<small> / mo</small></strong></div>
        <p>Already included in the total, above the ${money(total-extra)} API plan baseline for ${number} ${seats===1?'seat':'seats'}.</p>
      </div>`;
    const link = route ? `<a href="/stack/" data-slug="${slug}" ${embed?'target="_blank" rel="noopener"':''}>${tools[a].name} + ${tools[b].name} setup guide ↗</a>` : '';
    $('route-notes').innerHTML = `<div><strong>Plan notes</strong> ${notes.join(' ') || 'Excludes implementation, usage overages and taxes. Check plan requirements in the setup guide.'}</div>${link}`;
    if (link) $('route-notes').querySelector('a').setAttribute('href', '/stack/' + slug + '/');
    const url = new URL(location.href);
    url.search = new URLSearchParams({a,b,seats,billing:annual?'annual':'monthly'});
    if (embed) url.searchParams.set('embed','1');
    if (url.href !== location.href) history.replaceState(null,'',url);
    const share = encodeURIComponent(url.href);
    $('share-x').href = 'https://twitter.com/intent/tweet?url='+share;
    $('share-li').href = 'https://www.linkedin.com/sharing/share-offsite/?url='+share;
    url.searchParams.set('embed','1');
    $('embed-code').value = `<iframe title="Integration cost calculator" src="https://stackcostmatrix.com/integration-cost-calculator/${url.search.replaceAll('&','&amp;')}" width="100%" height="780" style="border:0" loading="lazy"></iframe>\n<p>Calculator by StackCostMatrix (https://stackcostmatrix.com/) · CC BY 4.0</p>`;
    const rows = [['Estimate',basis,'Seats',seats],['Route',kind],['Item','Plan','USD / month','USD / year'],
      ...lines.map(l=>[l.name,l.plan,l.amount]),['Total','',total],['Extra (included)','',extra],['Notes',notes.join(' '),$('billing-copy').textContent,'']];
    csv = rows.map(row=>{
      if(row.length===3) row.splice(2,1,(row[2]/100).toFixed(2),(row[2]*12/100).toFixed(2));
      return row.map(x=>'"'+String(x).replaceAll('"','""')+'"').join(',');
    }).join('\r\n');
  }

  for (const el of [first,second]) el.addEventListener('change', render);
  size.addEventListener('input',render);
  $('scale').oninput = () => { size.value = $('scale').value; render(); };
  for (const [id,delta] of [['minus',-1],['plus',1]]) $(id).onclick = () => {
    size.value = Math.max(1,Math.min(10000,Math.trunc(size.valueAsNumber || 0)+delta)); render();
  };
  $('swap').onclick = () => { [first.value,second.value] = [second.value,first.value]; render(); };
  $('monthly').onclick = () => { annual=false; render(); };
  $('annual').onclick = () => { annual=true; render(); };
  $('reset').onclick = () => { first.value='pipedrive'; second.value='xero'; size.value=10; annual=false; render(); };
  $('export').onclick = () => {
    const link = document.createElement('a');
    link.href = URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));
    link.download = `${first.value}-${second.value}-${size.value}-seats.csv`;
    link.click(); setTimeout(()=>URL.revokeObjectURL(link.href),1000);
  };
  for (const id of ['copy-link','copy-embed']) $(id).onclick = async () => {
    const value = id === 'copy-link' ? location.href : $('embed-code').value;
    const button = $(id), original = button.innerHTML;
    try {
      await navigator.clipboard.writeText(value);
      button.textContent = 'Copied ✓'; button.disabled = true;
      setTimeout(()=>{button.innerHTML=original;render();},1500);
    } catch {
      if (id === 'copy-embed') $('embed-code').select();
      else $('copy-status').textContent = 'Copy the current address from your browser.';
    }
  };
  render();
})();
