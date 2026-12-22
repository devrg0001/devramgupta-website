"""Public aggregate audit, deliberately not an elasticity regression."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {'YR_MTH', 'MODE', 'TTD_PTO_CODE', 'RAIL_LINE',
            'AVG_DAILY_PAX', 'AVG_DAILY_PAX_INDI'}


def audit():
    with (ROOT/'data/raw/commute/hk_table21s.csv').open(encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        if set(reader.fieldnames) != EXPECTED:
            raise ValueError('Unexpected source schema')
        raw = list(reader)
    keys = [(r['YR_MTH'], r['MODE'], r['TTD_PTO_CODE'], r['RAIL_LINE']) for r in raw]
    if len(keys) != len(set(keys)):
        raise ValueError('Duplicate month/operator/line keys')
    groups = {'all_franchised_bus': lambda r: r['MODE']=='Fran_Bus',
              'kmb': lambda r: r['TTD_PTO_CODE']=='KMB',
              'citybus_plus_nwfb': lambda r: r['TTD_PTO_CODE'] in ['CTB','NWFB'],
              'green_minibus': lambda r: r['TTD_PTO_CODE']=='GMB',
              'red_minibus': lambda r: r['TTD_PTO_CODE']=='RMB',
              'taxi': lambda r: r['MODE']=='TAX'}
    rows = []
    for month in range(202301, 202313):
        selected = [r for r in raw if r['YR_MTH']==str(month)]
        if not selected:
            raise ValueError(f'Missing month {month}')
        for name, predicate in groups.items():
            values = [float(r['AVG_DAILY_PAX']) for r in selected if predicate(r)]
            if not values:
                raise ValueError(f'Missing group {name} in {month}')
            rows.append(dict(month=month, series=name,
                             average_daily_passenger_journeys_source_units=sum(values),
                             evidence_status='aggregate_descriptive_not_causal'))
    lookup = {(r['month'],r['series']): r['average_daily_passenger_journeys_source_units'] for r in rows}
    comparisons = {name: dict(may_to_june_pct=100*(lookup[202306,name]/lookup[202305,name]-1),
                              may_to_july_pct=100*(lookup[202307,name]/lookup[202305,name]-1)) for name in groups}
    return rows, dict(status='segment_giffen_not_identifiable_from_this_dataset',
        source_rows=len(raw), source_columns=sorted(EXPECTED),
        date_range=[min(r['YR_MTH'] for r in raw),max(r['YR_MTH'] for r in raw)],
        fare_event='2023-06-18; June mixes untreated and treated days',
        comparisons=comparisons,
        missing_for_test=['person_id','baseline_alternative_mode_mixing','commute_purpose',
                          'income_and_discretionary_resources','route_level_effective_fare',
                          'attendance','matched_premium_prices_and_quality','valid_counterfactual'],
        aggregation_note='Sum CTB and NWFB before the July 2023 merger; never compare CTB alone across the merger.',
        interpretation='No causal estimate, confidence interval, or subgroup verdict can be obtained from these comparisons.')


def main():
    rows, result = audit()
    table = ROOT/'output/tables/hk_commute_data_audit.csv'
    with table.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (ROOT/'output/results_commute_data_audit.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
