"""Execute both actual M3 workbooks offline; no workbook writes or tenant calls.
Python3.10+, Node.js, separately installed HyperFormula3.1.0. From repo root:
python3 -m practice.checks.check_m3_routes /path/to/node_modules/hyperformula
Structured references are translated ONLY for this twelve-row teaching fixture.
"""
import json
from pathlib import Path
import subprocess
import sys
import zipfile
from .check_workbooks import read
from .check_rows import ROOT, m3_rows, m3_metrics

JS = r'''
const fs=require('node:fs'),{HyperFormula}=require(process.argv[1]);
const files=JSON.parse(fs.readFileSync(0,'utf8'));let assertions=0;const cases=[];
const eq=(a,b)=>{if(a!==b&&!(typeof a==='number'&&typeof b==='number'&&Math.abs(a-b)<1e-10))throw Error(JSON.stringify({a,b}));assertions++;};
const addr=a=>{const m=a.match(/^([A-Z]+)(\d+)$/);let c=0;for(const x of m[1])c=c*26+x.charCodeAt(0)-64;return {col:c-1,row:Number(m[2])-1};};
function grid(cells){const a=[];for(const [k,v]of Object.entries(cells)){const {row,col}=addr(k);a[row]??=[];a[row][col]=v;}return a.map(r=>Array.from(r,v=>v??null));}
const mapping={OrderDate:'Orders!$B$2:$B$13',StatusAtWeekEnd:'Orders!$C$2:$C$13',OnTime:'Orders!$D$2:$D$13'};
for(const [name,sheets]of Object.entries(files)){
 const guarded=name==='WeeklyOps_M3.xlsx';
 for(const [a,v]of Object.entries(sheets.KPI))if(typeof v==='string'&&v.startsWith('='))sheets.KPI[a]=v.replace(/Orders\[([^\]]+)\]/g,(_,c)=>{if(!mapping[c])throw Error(c);return mapping[c];});
 const h=HyperFormula.buildFromSheets(Object.fromEntries(Object.entries(sheets).map(([s,c])=>[s,grid(c)])),{licenseKey:'gpl-v3'});
 const at=(s,a)=>({sheet:h.getSheetId(s),...addr(a)}),set=(s,a,v)=>h.setCellContents(at(s,a),[[v]]),get=a=>h.getCellValue(at('KPI',a));
 function baseline(){for(const [a,v]of Object.entries({B4:6,B5:5,B6:3,B7:.6,B8:.85,B9:-.25,B10:1,B11:2,C4:6,C5:5,C6:4,C7:.8,C8:.85,C9:-.05,C10:1,C11:1,B12:-.2}))eq(get(a),v);}
 baseline();
 // Direct source-target mutation, not an overwrite of the displayed KPI target.
 set('Targets','B2',null);
 if(guarded){for(const a of ['B8','C8','B9','C9'])eq(get(a),'');}
 else {eq(get('B8'),null);eq(get('B9'),.6);eq(get('C9'),.8);}
 cases.push({file:name,case:'source_target_missing',B8:get('B8'),B9:get('B9'),note:'Engine direct blank reference returns null; subtraction coerces it. Not Excel GUI.'});
 set('Targets','B2',0);eq(get('B8'),0);eq(get('B9'),.6);eq(get('C9'),.8);
 set('Targets','B2',85);if(guarded)eq(get('B9'),'');else eq(get('B9'),-84.4);
 set('Targets','B2',.85);
 // Empty current eligible denominator: clear outcome flags when setting Pending.
 for(let r=8;r<=12;r++){set('Orders','C'+r,'Pending');set('Orders','D'+r,null);}
 eq(get('B5'),0);eq(get('B7'),'');eq(get('B9'),guarded?'':-.85);eq(get('B12'),guarded?'':-.8);
 cases.push({file:name,case:'no_current_completions',B7:get('B7'),B9:get('B9'),B12:get('B12')});
 for(let r=8;r<=12;r++){set('Orders','C'+r,'Completed');set('Orders','D'+r,'No');}
 eq(get('B7'),0);eq(get('B9'),-.85);eq(get('B12'),-.8);
 for(const r of [8,10,11])set('Orders','D'+r,'Yes');baseline();
 for(let r=2;r<=6;r++){set('Orders','C'+r,'Pending');set('Orders','D'+r,null);}
 eq(get('C7'),'');eq(get('C9'),guarded?'':-.85);eq(get('B12'),guarded?'':.6);
 for(let r=2;r<=6;r++){set('Orders','C'+r,'Completed');set('Orders','D'+r,r===6?'No':'Yes');}baseline();
 // Both routes lack source-row gates; show limits, do NOT call these valid KPIs.
 set('Orders','D8',null);eq(get('B5'),5);eq(get('B6'),2);eq(get('B7'),.4);set('Orders','D8','Yes');
 set('Orders','A8',101);eq(get('B4'),6);eq(get('B7'),.6);set('Orders','A8',201);
 // Current intake boundary 12 inclusive / 19 exclusive, not completed-date filter.
 set('Orders','B8','=DATE(2026,10,19)');eq(get('B4'),5);eq(get('B5'),4);eq(get('B6'),2);eq(get('B7'),.5);
 set('Orders','B8','=DATE(2026,10,11)');eq(get('B4'),5);eq(get('C4'),7);eq(get('C5'),6);eq(get('C6'),5);
 set('Orders','B8','=DATE(2026,10,12)');baseline();h.destroy();
}
console.log(JSON.stringify({assertions,cases,scope:'Actual saved formulas with fixed-range translation, source arithmetic and boundary contrasts; not Excel/Copilot/provider/approval validation.'},null,2));
'''


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    folder = next(ROOT.glob('modules/03/lessons/18*/practice'))
    paths = [folder/'WeeklyOps_M3.xlsx',folder/'WeeklyOps_M3_narrated.xlsx']
    data = {p.name:read(p) for p in paths}
    expected = {'B8':'=Targets!$B$2','C8':'=Targets!$B$2','B9':'=B7-B8','C9':'=C7-C8','B12':'=B7-C7'}
    guarded, narrated = (data[p.name] for p in paths)
    delta = {a for a,v in narrated['KPI'].items() if v != guarded['KPI'].get(a)}
    assert delta == set(expected)
    for a,f in expected.items():
        assert narrated['KPI'][a] == f
    for sheet in guarded:
        if sheet != 'KPI':
            assert guarded[sheet] == narrated[sheet]
    with zipfile.ZipFile(paths[0]) as a, zipfile.ZipFile(paths[1]) as b:
        assert a.namelist() == b.namelist()
        assert all(a.read(n)==b.read(n) for n in a.namelist() if n!='xl/worksheets/sheet4.xml')
    rows = m3_rows()
    rows[6]['OnTime'] = None
    assert m3_metrics(rows)['status'] == 'blocked_input_quality'
    rows=m3_rows();rows[6]['OrderID']=101
    assert m3_metrics(rows)['status'] == 'blocked_input_quality'
    p=subprocess.run(['node','-e',JS,str(Path(sys.argv[1]).resolve())],input=json.dumps(data),capture_output=True,text=True)
    if p.returncode:
        raise SystemExit(p.stderr)
    print(p.stdout,end='')


if __name__ == '__main__':
    main()
