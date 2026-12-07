"""Offline L24 fixed-packet checks; no native document or semantic validation."""
import argparse
import csv
from fractions import Fraction
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
RESOURCE = HERE.parent/'resources/01-Fictional-milestone-practice-inputs.txt'
ACTIONS_HEADER = ['Action ID','Task','Reference','Status','Owner','Due date']
SLIDES_HEADER = ['Slide','Title','Body','Source reference']
TITLES = ['Weekly picture','On-time performance','Late-order exception','Backlog','Actions and open confirmation']
ACTIONS = [
    ['A-01','Verify carrier-scan status for six affected late orders','Meeting Notes.docx, October 22, 10:02','Confirmed','Maya','October 27, 2026'],
    ['A-02','Send backlog split by age','Meeting Notes.docx, October 22, 10:06','Confirmed','Leo','October 26, 2026'],
    ['A-03','Determine owner and timing for exception-desk update','Meeting Notes.docx, October 22, 10:08','Proposed—confirmation needed','To confirm','To confirm'],
]


def source_arithmetic():
    text = RESOURCE.read_text(encoding='utf-8')
    cells = dict(re.findall(r'^A\d+ .+? \| (B\d+) (.+)$',text,re.M))
    if set(cells) != {f'B{i}' for i in range(2,11)}:
        raise ValueError('Expected exact B2:B10 source map')
    if cells['B2'] != 'October 12–18, 2026':
        raise ValueError('Unexpected reporting period')
    eligible,on_time,late,subset,backlog = [int(cells[f'B{i}']) for i in (3,4,8,9,10)]
    actual,target = [Fraction(cells[f'B{i}'].rstrip('%'))/100 for i in (5,6)]
    gap = Fraction(cells['B7'].split()[0].replace('−','-'))
    if not (eligible>0 and 0<=on_time<=eligible and 0<=subset<=late and backlog>=0):
        raise ValueError('Invalid source counts/subset')
    if Fraction(on_time,eligible)!=actual or eligible-on_time!=late or (actual-target)*100!=gap:
        raise ValueError('Source arithmetic does not reconcile')
    return {'eligible':eligible,'on_time':on_time,'rate':str(actual),'target':str(target),
            'gap_percentage_points':str(gap),'late':late,'scan_subset':subset,'backlog':backlog}


def read_csv(path, header):
    with Path(path).open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f,strict=True)
        if reader.fieldnames != header:
            raise ValueError('Unexpected CSV headers')
        rows=list(reader)
    if any(None in row or not all(row.values()) or any(not v.strip() for v in row.values()) for row in rows):
        raise ValueError('Missing or malformed CSV fields')
    return rows


def check(actions,slides,*,worked=False):
    arithmetic=source_arithmetic()
    rows=read_csv(actions,ACTIONS_HEADER)
    if [[r[k] for k in ACTIONS_HEADER] for r in rows] != ACTIONS:
        raise ValueError('Register differs from the three fixed L24 source-backed rows')
    deck=read_csv(slides,SLIDES_HEADER)
    if [(r['Slide'],r['Title']) for r in deck] != [(str(i),t) for i,t in enumerate(TITLES,1)]:
        raise ValueError('Use exactly five ordered positions and the supplied titles')
    # General mode checks structure + exact register. It cannot grade slide meaning.
    if worked:
        key=read_csv(HERE/'Slides_Worked.csv',SLIDES_HEADER)
        if deck != key:
            raise ValueError('Slide text differs from the fixed worked transcription')
    return {'arithmetic':arithmetic,'slides':5,'register_rows':3,'confirmed':2,'proposed':1,
            'scope':'Exact source/register + slide structure' + (' + literal worked slide comparison' if worked else ''),
            'unverified':'Slide semantics, actual PowerPoint/Excel files, links, permissions, acceptance and tenant behavior'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('actions',type=Path)
    parser.add_argument('slides',type=Path)
    parser.add_argument('--worked',action='store_true')
    args=parser.parse_args()
    try:
        print(json.dumps(check(args.actions,args.slides,worked=args.worked),indent=2))
    except (OSError,ValueError,csv.Error) as exc:
        parser.exit(1,f'Check failed: {exc}\n')


if __name__=='__main__':
    main()
