"""Check L22 CSV structure and exact evidence excerpts; not a semantic grader."""
import argparse
import csv
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
NOTES = HERE.parent / 'resources/01-Weekly-Operations-Meeting-Notes.txt'
HEADER = ['ID', 'Classification', 'Register entry', 'Evidence reference', 'Evidence excerpt']
LABELS = {'Decision', 'Agreed action', 'Proposed task', 'Open question'}
# Exact lesson fixture answer relationships; not inferred from arbitrary prose.
WORKED = {
    'R01': ('Decision', 'M01-M02'), 'R02': ('Agreed action', 'M03'),
    'R03': ('Proposed task', 'M04-M05'), 'R04': ('Decision', 'M05'),
    'R05': ('Open question', 'M06-M07'), 'R06': ('Decision', 'M08-M10'),
    'R07': ('Agreed action', 'M11-M13'),
}


def load_notes(path=NOTES):
    result = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        m = re.fullmatch(r'(M\d{2}) \| \d{2}:\d{2} \| (.+)', line)
        if m:
            key, words = m.groups()
            if key in result:
                raise ValueError(f'Duplicate source statement {key}')
            result[key] = words
    if list(result) != [f'M{i:02}' for i in range(1, 14)]:
        raise ValueError('Expected the complete L22 M01–M13 packet in order')
    return result


def evidence(ref, notes):
    m = re.fullmatch(r'M(\d{2})(?:-M(\d{2}))?', ref)
    if not m:
        raise ValueError('Use a statement ID or contiguous range, e.g. M04-M05')
    first, last = int(m[1]), int(m[2] or m[1])
    ids = [f'M{i:02}' for i in range(first, last + 1)]
    if not ids or any(i not in notes for i in ids):
        raise ValueError(f'Unknown or reversed evidence range: {ref}')
    return ' '.join(f'{i} {notes[i]}' for i in ids)


def check(path, *, worked=False):
    notes = load_notes()
    seen, counts = {}, {label: 0 for label in sorted(LABELS)}
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f, strict=True)
        if reader.fieldnames != HEADER:
            raise ValueError('Unexpected header; use the five exact columns')
        for row in reader:
            if None in row or not all(row.values()) or any(not v.strip() for v in row.values()):
                raise ValueError(f'Blank or malformed row at CSV line {reader.line_num}')
            rid, label, entry, ref, excerpt = (row[k] for k in HEADER)
            if not re.fullmatch(r'R\d{2}', rid) or rid in seen or label not in LABELS:
                raise ValueError(f'{rid}: invalid/duplicate ID or unsupported classification')
            if excerpt != evidence(ref, notes):
                raise ValueError(f'{rid}: full excerpt differs from cited source statements')
            seen[rid] = label, ref
            counts[label] += 1
    if not seen:
        raise ValueError('No entries; fill your copy of the template first')
    if worked and seen != WORKED:
        raise ValueError('IDs/classifications/references differ from the seven-row answer key')
    return {'scope': 'structure_and_exact_excerpt_only' + ('_plus_fixed_key_mapping' if worked else ''),
            'rows': len(seen), 'classifications': counts,
            'manual_review_required': 'Does the source support each paraphrase and classification? No permission, owner/date, or outcomes inferred by this check.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv', type=Path)
    p.add_argument('--worked', action='store_true', help='check the fixed seven-row ID/label/reference mapping')
    args = p.parse_args()
    try:
        print(json.dumps(check(args.csv, worked=args.worked), indent=2))
    except (OSError, ValueError, csv.Error) as e:
        p.exit(1, f'Check failed: {e}\n')


if __name__ == '__main__':
    main()
