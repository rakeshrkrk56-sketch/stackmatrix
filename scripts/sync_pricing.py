"""Publish the same pricing assumptions used by the rendered pair calculators."""
import json
from pathlib import Path
from model import compute
from pairfix import calc_data, COPY
from pairdata40 import ASANA, DATE, INTERCOM, NOTES, OFFER


def publish():
    path = Path('data/integration-pairs.json')
    data = json.loads(path.read_text())
    for item in data['pairs']:
        slug = item['pair']
        d = calc_data(Path('stack', slug, 'index.html').read_text())
        fee = d['middleware']
        item.update(connection_type='middleware' if fee else 'native',
                    minimum_plans={t['name']: t['required'] for t in d['tools']},
                    middleware_monthly_usd=fee,
                    ten_seat_monthly_cost_usd=round(compute(d)['N'], 2))
        if fee:
            item.update(connector=d['middlewareLabel'], middleware_annual_billing_usd_per_month=d['middlewareAnnual'])
        else:
            item.pop('connector', None)
            item.pop('middleware_annual_billing_usd_per_month', None)
        if slug in INTERCOM or slug in NOTES:
            item.update(pricing_note=NOTES.get(slug, OFFER), date_modified=DATE,
                        sources=[dict(title=t, url=u) for t, u in COPY[slug]['sources']])
        if slug == ASANA:
            item['plan_basis'] = 'paid example, not a required minimum'
    data['tools']['intercom']['plans']['Essential']['pricing_note'] = OFFER
    data['generated_from_live_site'] = DATE
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    publish()
