"""Independent row arithmetic from the saved lesson resources; Python 3.10+ only.
Not an Excel formula engine, Copilot run, source-owner correction or import tool.
"""
import csv
from collections import Counter
from datetime import date, timedelta
from fractions import Fraction
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]


def resource(lesson, prefix='01'):
    return next(ROOT.glob(f'modules/03/lessons/{lesson}-*/resources/{prefix}*')).read_text()


def block(text, header, separator):
    lines = text.splitlines()
    start = lines.index(header)
    rows = []
    for line in lines[start + 1:]:
        if not line or separator not in line:
            break
        rows.append(line)
    return list(csv.DictReader([header] + rows, delimiter=separator))


def lesson13():
    rows = block(resource(13), 'OrderID\tRegion\tReceivedDate\tPromisedDate\tCompletedDate\tStatus\tReportingCutoff', '\t')
    counts = Counter(r['OrderID'] for r in rows)
    bad_dates, missing, after = [], [], []
    for r in rows:
        for field in ['ReceivedDate', 'PromisedDate', 'CompletedDate', 'ReportingCutoff']:
            if r[field]:
                try:
                    date.fromisoformat(r[field])
                except ValueError:
                    bad_dates.append([r['OrderID'], field, r[field]])
        if not r['Region'] or not r['PromisedDate']:
            missing.append(r['OrderID'])
        if r['CompletedDate'] and r['CompletedDate'] > r['ReportingCutoff']:
            after.append(r['OrderID'])
    return {'rows': len(rows), 'duplicate_ids': sorted(k for k, n in counts.items() if n > 1),
            'invalid_dates': bad_dates, 'missing_region_or_promise': missing,
            'completion_after_cutoff': after, 'status': 'audit_only_no_KPI_or_auto_correction'}



L14_TARGET_KEYS = {
    'CompletedOrders': ('2026-10-12 through 2026-10-18', 'Completed orders with CompletedDate in period', 'orders', 'at least'),
    'OnTimeRate': ('2026-10-12 through 2026-10-18', 'Weekly completed orders with valid CompletedDate and PromisedDate', 'percent', 'at least'),
    'OpenBacklog': ('2026-10-19 00:00', 'Orders with StatusAtCutoff Open', 'orders', 'at most'),
}


def lesson14_targets(rows):
    result = {}
    for row in rows:
        key = row['Metric']
        basis = tuple(row[name] for name in ('Period', 'Population', 'Unit', 'Direction'))
        if key in result or basis != L14_TARGET_KEYS.get(key):
            raise ValueError(f'{key}: duplicate or mismatched target; do not compute a variance')
        value = Fraction(row['TargetValue'])
        if value < 0 or (value > 1 if key == 'OnTimeRate' else value.denominator != 1):
            raise ValueError(f'{key}: invalid numeric target')
        result[key] = value
    if set(result) != set(L14_TARGET_KEYS):
        raise ValueError('Missing matching target')
    return result

def lesson14():
    text = resource(14)
    rows = block(text, 'OrderID,StatusAtCutoff,CompletedDate,PromisedDate', ',')
    targets = block(text, 'Metric,Period,Population,TargetValue,Unit,Direction', ',')
    ids = [r['OrderID'] for r in rows]
    if len(ids) != len(set(ids)):
        raise ValueError('Duplicate IDs need reconciliation, not arbitrary keep-first')
    start, end, cutoff = date(2026, 10, 12), date(2026, 10, 18), date(2026, 10, 19)
    for r in rows:
        for key in ['CompletedDate', 'PromisedDate']:
            if r[key]:
                date.fromisoformat(r[key])
    completed = [r for r in rows if r['StatusAtCutoff'] == 'Completed']
    weekly = [r for r in completed if r['CompletedDate'] and start <= date.fromisoformat(r['CompletedDate']) <= end]
    eligible = [r for r in weekly if r['PromisedDate']]
    ontime = [r for r in eligible if r['CompletedDate'] <= r['PromisedDate']]
    opened = [r for r in rows if r['StatusAtCutoff'] == 'Open']
    overdue = [r for r in opened if r['PromisedDate'] and date.fromisoformat(r['PromisedDate']) < cutoff]
    rate = Fraction(len(ontime), len(eligible)) if eligible else None
    t = lesson14_targets(targets)
    return {'completed_ids': [r['OrderID'] for r in weekly], 'eligible_ids': [r['OrderID'] for r in eligible],
            'on_time_ids': [r['OrderID'] for r in ontime], 'rate': str(rate),
            'completed_undated': [r['OrderID'] for r in completed if not r['CompletedDate']],
            'weekly_missing_promise': [r['OrderID'] for r in weekly if not r['PromisedDate']],
            'open_ids': [r['OrderID'] for r in opened], 'overdue_ids': [r['OrderID'] for r in overdue],
            'open_missing_promise': [r['OrderID'] for r in opened if not r['PromisedDate']],
            'gaps': {'completed_orders': str(len(weekly)-t['CompletedOrders']),
                     'on_time_percentage_points': str((rate-t['OnTimeRate'])*100) if rate is not None else None,
                     'backlog_above_limit_orders': str(len(opened)-t['OpenBacklog'])}}


def lesson15():
    text = resource(15)
    rows = [list(map(str.strip, line.split('|'))) for line in text.splitlines() if re.match(r'^10\d\d \|', line)]
    parsed = []
    for oid, received, due, done, status, _ in rows:
        def parse(value):
            if value == '[empty]':
                return None
            m, d, y = map(int, value.split('/'))
            return date(y, m, d)
        parsed.append((oid, parse(received), parse(due), parse(done), status))
    completed = [r for r in parsed if r[4] == 'Completed' and date(2026,10,12) <= r[1] <= date(2026,10,18)]
    flags = [int(r[3] <= r[2]) if r in completed and r[2] and r[3] else None for r in parsed]
    eligible = sum(f is not None for f in flags)
    numerator = sum(f for f in flags if f is not None)
    opened = [r for r in parsed if r[4] == 'Open']
    return {'row_flags': flags, 'completed_intake_cohort': len(completed), 'eligible': eligible,
            'on_time': numerator, 'rate': str(Fraction(numerator, eligible)),
            'excluded_completed_ids': [r[0] for r in completed if not r[2] or not r[3]],
            'open_count': len(opened), 'overdue_ids': [r[0] for r in opened if r[2] and r[2] < date(2026,10,18)],
            'open_without_due': sum(r[2] is None for r in opened), 'wrong_scratch_rate': str(Fraction(numerator,len(completed)))}


def checked_rate(eligible, on_time):
    if type(eligible) is not int or type(on_time) is not int or eligible < 0 or not 0 <= on_time <= eligible:
        raise ValueError('Counts must be nonnegative integers with numerator <= denominator')
    return Fraction(on_time, eligible) if eligible else None


def relative_change(prior, current):
    return (current-prior)/prior if prior not in (None, 0) and current is not None else None


def lesson16():
    rows = [line.split('\t') for line in resource(16).splitlines() if re.match(r'^9/\d+/2026\t', line)]
    values = [checked_rate(int(r[3]),int(r[4])) for r in rows]
    prior, current, express = values
    combined = checked_rate(sum(int(r[3]) for r in rows[1:]), sum(int(r[4]) for r in rows[1:]))
    return {'rates': list(map(str,values)), 'points': str((current-prior)*100),
            'relative_change': str(relative_change(prior,current)), 'mixed_service_rate': str(combined),
            'relative_from_zero': relative_change(Fraction(0),Fraction(1,20))}


def lesson17():
    rows = re.findall(r'A[23] (.+?) \| B[23] (\w+) \| C[23] (\d+) \| D[23] (\d+) \| E[23] (\d+)%', resource(17))
    if len(rows) != 2:
        raise ValueError('Expected two exact regional rows')
    result = {}
    for period, region, eligible, on_time, display in rows:
        rate = checked_rate(int(eligible),int(on_time))
        assert rate*100 == int(display)
        result[region] = {'period': period, 'eligible': int(eligible), 'on_time': int(on_time), 'rate': str(rate)}
    result['south_minus_north_points'] = str((Fraction(result['South']['rate'])-Fraction(result['North']['rate']))*100)
    result['cause'] = 'not established; staffing records absent'
    return result


def m3_rows():
    # Read actual XLSX cells, not an independently retyped fixture or cached KPI tally.
    from .check_workbooks import read
    path = next(ROOT.glob('modules/03/lessons/18*/practice/WeeklyOps_M3.xlsx'))
    orders = read(path)['Orders']
    headers = [orders.get(f'{col}1') for col in 'ABCD']
    if headers != ['OrderID', 'OrderDate', 'StatusAtWeekEnd', 'OnTime']:
        raise ValueError('Unexpected M3 Orders headers')
    result = []
    for row in range(2,14):
        raw = orders.get(f'B{row}')
        match = re.fullmatch(r'=DATE\((\d+),(\d+),(\d+)\)', str(raw))
        # Unlike Excel DATE normalization, reject impossible source dates here.
        try:
            when = date(*map(int,match.groups())).isoformat() if match else None
        except ValueError:
            when = None
        result.append({'OrderID': orders.get(f'A{row}'), 'OrderDate': when,
                       'StatusAtWeekEnd': orders.get(f'C{row}'), 'OnTime': orders.get(f'D{row}')})
    return result


def validate_m3(rows):
    """Strict teaching contract for this two-week snapshot, not a general importer.
    Refuse all cohort metrics until all issues are reconciled; never silently dedupe.
    """
    issues, seen = [], set()
    for n, r in enumerate(rows, 2):
        oid = r.get('OrderID')
        if type(oid) not in (int,float) or isinstance(oid,bool) or not 0 < oid < float('inf') or oid % 1:
            issues.append([n,'invalid_id'])
        elif oid in seen:
            issues.append([n,'duplicate_id'])
        else:
            seen.add(oid)
        try:
            raw = r.get('OrderDate')
            when = date.fromisoformat(raw)
            if when.isoformat() != raw or not date(2026,10,5) <= when <= date(2026,10,18):
                raise ValueError('outside declared fixture weeks')
        except (ValueError, TypeError):
            issues.append([n,'invalid_or_out_of_scope_date'])
        status, flag = r.get('StatusAtWeekEnd'), r.get('OnTime')
        if status not in ('Completed','Pending'):
            issues.append([n,'invalid_status'])
        elif status == 'Completed' and flag not in ('Yes','No'):
            issues.append([n,'completed_flag_unknown'])
        elif status == 'Pending' and flag not in (None,''):
            issues.append([n,'pending_flag_must_be_blank'])
    if not rows:
        issues.append([None,'empty_snapshot'])
    return issues


def m3_metrics(rows):
    issues = validate_m3(rows)
    if issues:
        return {'status': 'blocked_input_quality', 'issues': issues, 'cohorts': None}
    cohorts = {}
    for name, start in [('prior',date(2026,10,5)),('current',date(2026,10,12))]:
        cohort = [r for r in rows if start <= date.fromisoformat(r['OrderDate']) < start+timedelta(days=7)]
        completed = [r for r in cohort if r['StatusAtWeekEnd'] == 'Completed']
        yes = sum(r['OnTime'] == 'Yes' for r in completed)
        cohorts[name] = {'received':len(cohort),'completed':len(completed),'on_time':yes,
                         'late':sum(r['OnTime']=='No' for r in completed),
                         'pending':len(cohort)-len(completed),
                         'rate':str(checked_rate(len(completed),yes)) if completed else None}
    return {'status':'local_rows_only','issues':[],'cohorts':cohorts}


def main():
    print(json.dumps({'scope':'Independent local row checks, not Excel/Copilot/source approval',
                      'lesson13':lesson13(),'lesson14':lesson14(),'lesson15':lesson15(),
                      'lesson16':lesson16(),'lesson17':lesson17(),'M3':m3_metrics(m3_rows())},indent=2))


if __name__ == '__main__':
    main()
