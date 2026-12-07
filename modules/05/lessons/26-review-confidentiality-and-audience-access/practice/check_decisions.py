"""Compare decisions for the fixed fictional L26 snapshots; not an ACL evaluator."""
import argparse
import csv
from copy import deepcopy
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEADER = ['Scenario', 'Audience', 'Draft link', 'Active grants', 'Required review', 'Disposition']
SCENARIOS = ['before', 'after', 'residual_grant', 'absent_reviewer']


def load_fixture():
    return json.loads((HERE / 'access-fixtures.json').read_text(encoding='utf-8'))


def snapshot(data, name):
    if name in ('before', 'after'):
        return deepcopy(data[name])
    change = data['extensions'][name]
    result = deepcopy(data[change['base']])
    if 'add_grant' in change:
        result['active_grants'].append(change['add_grant'])
    if 'review_state' in change:
        result['review_state'] = change['review_state']
    return result


def expected(data, name):
    item = snapshot(data, name)
    recipients = item['to'] + item['cc'] + item['bcc']
    audience = 'PASS' if sorted(recipients) == sorted(data['audience']) and not item['bcc'] else 'REMOVE'
    link = 'PASS' if item['draft_link'] == 'Recipients can View' else 'RESTRICT'
    # Only the fixture's separately declared underlying group grant is recognized.
    # The draft's recipient link is evaluated above, not as a duplicate grant here.
    grants = item['active_grants']
    approved = [{'path': 'Group', 'principal': data['approved_group'], 'permission': 'View'}]
    access = 'PASS' if item['inventory_state'] == 'Inspected in fictional record' and grants == approved else 'CONFIRM'
    review = item['review_state']
    if item['draft_state'] != 'Unsent' or review not in ('Not recorded', 'Required reviewer unavailable'):
        raise ValueError('This teaching fixture cannot represent a sent or approved draft')
    if (audience, link, access) != ('PASS', 'PASS', 'PASS') or review == 'Required reviewer unavailable':
        disposition = 'HOLD — unsent'
    else:
        disposition = 'Ready for required review — unsent'
    return [name, audience, link, access, 'CONFIRM', disposition]


def check(path):
    data = load_fixture()
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.reader(f, strict=True)
        if next(reader, None) != HEADER:
            raise ValueError('Use the exact six decision columns')
        rows = list(reader)
    if len(rows) != len(SCENARIOS) or any(len(row) != len(HEADER) for row in rows):
        raise ValueError('Four complete decision rows are required')
    by_name = {row[0]: row for row in rows}
    if set(by_name) != set(SCENARIOS):
        raise ValueError('Missing, unknown or duplicate scenario')
    for name in SCENARIOS:
        key = expected(data, name)
        for field, observed, answer in zip(HEADER, by_name[name], key):
            if observed != answer:
                raise ValueError(f'{name}: {field} differs from the fixed fictional decision')
    return {'rows': len(rows), 'hold': 3, 'ready_for_required_review_unsent': 1,
            'approved_to_send': 0, 'scope': 'Exact fictional snapshot decisions only; no live permission, native document, reviewer or release verification'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv', type=Path)
    args = p.parse_args()
    try:
        print(json.dumps(check(args.csv), indent=2))
    except (OSError, ValueError, KeyError, csv.Error) as exc:
        p.exit(1, f'Check failed: {exc}\n')


if __name__ == '__main__':
    main()
