"""Local exact-fixture comparison for the separate L23 North Hub packet."""
import argparse
import csv
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'resources/01-Owner-Deadline-and-Commitment-Validation-Worksheet.txt'
HEADER = ['Action', 'Work status', 'Owner', 'Due date', 'Commitment evidence',
          'Evidence reference', 'Confirmation needed', 'Clarifier']


def source_key(*, with_calendar=True):
    """Extract the original worked rows; only one documented alternate evidence state."""
    text = SOURCE.read_text(encoding='utf-8')
    body = text.split('COMPLETED PRACTICE ENTRIES\n', 1)[1].split('\nVALIDATION CHECKLIST', 1)[0]
    key = []
    for line in body.splitlines():
        if not line.strip():
            continue
        cells = re.sub(r'^\d+\. ', '', line).split(' | ')
        if len(cells) != len(HEADER):
            raise ValueError('Unexpected saved worked row')
        key.append(dict(zip(HEADER, ('' if c == '[blank]' else c for c in cells))))
    if len(key) != 4 or len({row['Action'] for row in key}) != 4:
        raise ValueError('Expected four distinct L23 actions')
    calendar = re.search(r'^Next scheduled review: (.+)$', text, re.M)
    plan = key[1]
    if (not calendar or plan['Action'] != 'Prepare weekend staffing plan'
            or plan['Due date'] != f'Before the {calendar[1]} review'
            or plan['Evidence reference'] != 'Transcript, 10:21 AM; meeting calendar'):
        raise ValueError('Calendar basis differs from the saved source')
    if not with_calendar:
        # Exercise variant, not a rewrite of the narrated worked answer.
        plan.update({'Due date': 'To confirm', 'Evidence reference': 'Transcript, 10:21 AM',
                     'Confirmation needed': 'Confirm the individual owner and identify the next review in the permitted calendar'})
    return key


def check(path, *, with_calendar=True):
    expected = {r['Action']: r for r in source_key(with_calendar=with_calendar)}
    seen = set()
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f, strict=True)
        if reader.fieldnames != HEADER:
            raise ValueError('Use the eight exact L23 columns')
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f'Unexpected column count at CSV line {reader.line_num}')
            action = row['Action']
            if action in seen or action not in expected:
                raise ValueError(f'Unknown or duplicate L23 action at CSV line {reader.line_num}')
            seen.add(action)
            for field in HEADER[1:]:
                if row[field] != expected[action][field]:
                    raise ValueError(f'{action}: {field} differs from the exact exercise key')
    if seen != set(expected):
        raise ValueError('Incomplete register; four distinct rows are required')
    return {'rows': len(seen), 'agreed_actions': 3, 'proposed_tasks': 1,
            'owners_to_confirm': 2, 'deadlines_to_confirm': 2 if with_calendar else 3,
            'event_deadlines': 1 if with_calendar else 0,
            'calendar_basis': 'permitted saved calendar context' if with_calendar else 'deliberately withheld in this exercise',
            'scope': 'exact fixed-packet comparison, not semantic grading, permission or enactment'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path)
    parser.add_argument('--transcript-only', action='store_true', help='use the optional calendar-withheld exercise key')
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.csv, with_calendar=not args.transcript_only), indent=2))
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(1, f'Check failed: {exc}\n')


if __name__ == '__main__':
    main()
