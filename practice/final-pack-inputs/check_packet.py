"""Check the two supplied synthetic aggregate CSVs; no actual report approval."""
import csv
from decimal import Decimal
import json
from pathlib import Path


def load(path, value_column):
    with Path(path).open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != ['metric', value_column, 'unit', 'period', 'source_status']:
            raise ValueError('Unexpected schema')
        result = {}
        for row in reader:
            if None in row or None in row.values() or not all(row.values()) or row['metric'] in result:
                raise ValueError('Duplicate, missing or malformed metric')
            number = Decimal(row[value_column])
            if not number.is_finite() or number < 0:
                raise ValueError('Invalid numeric input')
            result[row['metric']] = {**row, 'number': number}
        if set(result) != {'OrdersShipped', 'OnTimeDispatch'}:
            raise ValueError('Required metrics missing')
        return result


def check(directory):
    actual = load(directory / 'S1-kpis.csv', 'actual')
    targets = load(directory / 'S2-targets.csv', 'target')
    result = {}
    for name, unit in [('OrdersShipped', 'orders'), ('OnTimeDispatch', 'percent')]:
        a, t = actual[name], targets[name]
        if a['unit'] != unit or t['unit'] != unit or a['period'] != t['period'] or a['period'] != '2026-10-12/2026-10-18':
            raise ValueError('Period or unit mismatch; do not calculate variance')
        if name == 'OrdersShipped' and (a['number'] % 1 or t['number'] % 1):
            raise ValueError('Order counts must be integers')
        if name == 'OnTimeDispatch' and (a['number'] > 100 or t['number'] > 100):
            raise ValueError('Invalid percentage')
        gap = a['number'] - t['number']
        result[name] = {'difference': str(gap), 'unit': 'orders' if name == 'OrdersShipped' else 'percentage points'}
        if name == 'OrdersShipped':
            result[name]['relative_percent'] = str(gap / t['number'] * 100) if t['number'] else None
    return {'status': 'arithmetic_only', 'results': result,
            'on_time_source_validation': 'not independently verified; numerator/denominator missing',
            'release': 'not authorized by this check'}


if __name__ == '__main__':
    try:
        print(json.dumps(check(Path(__file__).parent), indent=2))
    except (OSError, ValueError, ArithmeticError) as e:
        raise SystemExit(f'Invalid practice inputs: {e}')
