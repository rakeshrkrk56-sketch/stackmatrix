"""Compare the published index and calculator with each detail page, including billing terms."""
import json
import re
from pathlib import Path
from model import compute


def embedded(path, element):
    return json.loads(re.search(fr'id="{element}">(.*?)</script>', Path(path).read_text(), re.S)[1])


def check():
    data = json.loads(Path('data/integration-pairs.json').read_text())
    index = embedded('integration-cost-calculator/index.html', 'calc-dataset')
    pairs = {p['pair']: p for p in data['pairs']}
    assert set(pairs) == set(index['pairs']) == {f.parent.name for f in Path('stack').glob('*/index.html')}
    for slug, row in pairs.items():
        d = embedded(f'stack/{slug}/index.html', 'calc-data')
        shared = index['pairs'][slug]
        assert row['middleware_monthly_usd'] == d['middleware'] == shared['mw'], slug
        assert (row['connection_type'] == 'native') == (not d['middleware']), slug
        assert row.get('middleware_annual_billing_usd_per_month', 0) == shared['mwAnnual'] == d.get('middlewareAnnual', 0), slug
        assert d['middleware'] or not shared['mwAnnual'], slug
        assert row['ten_seat_monthly_cost_usd'] == round(compute(d)['N'], 2), slug
        for key, tool in zip(('A', 'B'), d['tools']):
            assert row['minimum_plans'][tool['name']] == tool['required'] == shared['req' + key], slug
        if d['middleware']:
            assert row['connector'] == shared['connector'] == d['middlewareLabel'] != 'Middleware', slug
    assert pairs['salesforce-and-mailchimp']['minimum_plans']['Mailchimp'] == 'Free'
    assert pairs['pipedrive-and-xero']['middleware_monthly_usd'] == 30
    assert pairs['pipedrive-and-xero']['middleware_annual_billing_usd_per_month'] == 26
    assert data['tools']['intercom']['plans']['Essential']['annual_billing_per_seat_usd_per_month'] == 19
    print(f"Pricing, plans and connector checks passed for {len(pairs)} pairs")


if __name__ == '__main__':
    check()
