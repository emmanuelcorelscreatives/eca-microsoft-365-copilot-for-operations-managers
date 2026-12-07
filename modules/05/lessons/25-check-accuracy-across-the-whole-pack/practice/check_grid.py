"""Exact synthetic L25 location/version exercise; never inspects native files."""
import argparse
import csv
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
HEADER=['Field','Location','Source reference','Source version','Claim','Review state','Resolution']
FIELDS=['Reporting period','Information cutoff','Completed orders and unit','Target and unit',
        'Variance and unit','Decision and its status','Action and its status','Action owner',
        'Action due date','Other repeated commitments']
LOCATIONS=['Summary','Slide body','Chart label','Speaker notes','Action list','Email draft']
REFS=dict(zip(FIELDS,['B2','B3','B5','B6','B7','D-04','AR-07','AR-07','AR-07','No supporting record']))


def fixture():
    return json.loads((HERE/'location_cards.json').read_text(encoding='utf-8'))


def expected(version,field,location,*,data=None):
    if data is None:
        data=fixture()
    if field not in data['presence'][location]:
        return 'Not stated'
    return data['versions'][version][field]


def reference(version,field):
    ref=REFS[field]
    return f'Checked KPI {version}!{ref}' if ref.startswith('B') else f'Action Register, {ref}' if ref in ('AR-07','D-04') else ref


def check(path,version):
    data=fixture()
    if version not in data['versions']:
        raise ValueError('Choose v1 or v2')
    seen=set();pending=0;mismatches=[]
    with Path(path).open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f,strict=True)
        if reader.fieldnames!=HEADER:
            raise ValueError('Unexpected seven-column location ledger header')
        for row in reader:
            if None in row or None in row.values():
                raise ValueError('Malformed column count')
            field,loc=row['Field'],row['Location'];key=(field,loc)
            if field not in FIELDS or loc not in LOCATIONS or key in seen:
                raise ValueError('Unknown/duplicate field-location pair')
            seen.add(key)
            if row['Source version']!=version or row['Source reference']!=reference(version,field):
                raise ValueError(f'{key}: stale/mismatched source version/reference')
            claim,state=row['Claim'],row['Review state']
            if state=='Uninspected':
                if claim or row['Resolution']:
                    raise ValueError('Uninspected rows must retain empty claim/resolution')
                pending+=1;continue
            if state=='Unknown':
                if claim!='Unknown' or not row['Resolution'].strip():
                    raise ValueError('Unknown needs explicit Unknown claim and investigation note')
                pending+=1;continue
            if not claim.strip() or claim=="Unknown":
                raise ValueError("Use Uninspected for no review or Unknown for unresolved findings")
            exp=expected(version,field,loc,data=data)
            actual='Not stated' if claim==exp=='Not stated' else 'Match' if claim==exp else 'Mismatch'
            if state!=actual or not row['Resolution'].strip():
                raise ValueError(f'{key}: review label lacks exact fixture support or resolution note')
            if state=='Mismatch':mismatches.append({'field':field,'location':loc})
    if seen!={(f,l) for f in FIELDS for l in LOCATIONS}:
        raise ValueError('Missing field/location: all 60 rows required, including omissions')
    return {'source_version':version,'rows':60,'pending':pending,'mismatches':mismatches,
            'reconciled_in_fixture':pending==0 and not mismatches,
            'scope':'Exact synthetic claims and version coverage, not semantic/native-file/inspection/operational approval evidence'}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv',type=Path);p.add_argument('--version',choices=['v1','v2'],required=True)
    args=p.parse_args()
    try:
        report=check(args.csv,args.version);print(json.dumps(report,indent=2))
        return 0 if report['reconciled_in_fixture'] else 1
    except (OSError,ValueError,KeyError,csv.Error) as exc:
        p.exit(2,f'Invalid grid: {exc}\n')


if __name__=='__main__':
    raise SystemExit(main())
