"""Read actual XLSX formulas; run offline mutations with a supplied HyperFormula install.
Usage: python3 check_workbooks.py /path/to/node_modules/hyperformula
Requires Python 3.10+, Node.js and separately installed HyperFormula 3.1.0.
No network, tenant, credential, document upload or workbook writes.
"""
import json
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
ROOT = Path(__file__).resolve().parents[2]


def read(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        shared = []
        if 'xl/sharedStrings.xml' in z.namelist():
            shared = [''.join(si.itertext()) for si in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        sheets = ET.fromstring(z.read('xl/workbook.xml')).find('m:sheets', NS)
        result = {}
        for index, sheet in enumerate(sheets, 1):
            cells = {}
            xml = ET.fromstring(z.read(f'xl/worksheets/sheet{index}.xml'))
            for c in xml.findall('m:sheetData/m:row/m:c', NS):
                formula = c.findtext('m:f', namespaces=NS)
                value = c.findtext('m:v', namespaces=NS)
                if formula is not None:
                    value = '=' + formula
                elif c.get('t') == 's':
                    value = shared[int(value)]
                elif c.get('t') == 'inlineStr':
                    value = ''.join(c.find('m:is', NS).itertext())
                elif value is not None:
                    value = float(value)
                cells[c.get('r')] = value
            result[sheet.get('name')] = cells
        return result


JS = r'''
const fs=require('node:fs');
const {HyperFormula}=require(process.argv[1]);
const files=JSON.parse(fs.readFileSync(0,'utf8'));
let assertions=0;
const eq=(a,b)=>{if(typeof a==='number'&&typeof b==='number'&&Math.abs(a-b)<1e-10){assertions++;return;}
 if(a!==b)throw Error(JSON.stringify({actual:a,expected:b}));assertions++;};
function address(a){const m=a.match(/^([A-Z]+)(\d+)$/);let col=0;for(const c of m[1])col=col*26+c.charCodeAt(0)-64;return {col:col-1,row:Number(m[2])-1};}
function grid(cells){const out=[];for(const [a,v] of Object.entries(cells)){const {row,col}=address(a);out[row]??=[];out[row][col]=v;}return out.map(r=>Array.from(r,v=>v??null));}
function engine(sheets){return HyperFormula.buildFromSheets(Object.fromEntries(Object.entries(sheets).map(([s,c])=>[s,grid(c)])),{licenseKey:'gpl-v3'});}
for(const [file,sheets] of Object.entries(files)){
 if(file==='WeeklyOps_M3.xlsx'){
  // Translation is limited to this 12-row fixture. Not an Excel structured-reference parser.
  const mapping={OrderDate:'Orders!$B$2:$B$13',StatusAtWeekEnd:'Orders!$C$2:$C$13',OnTime:'Orders!$D$2:$D$13'};
  for(const [a,v] of Object.entries(sheets.KPI))if(typeof v==='string'&&v.startsWith('='))
   sheets.KPI[a]=v.replace(/Orders\[([^\]]+)\]/g,(_,name)=>{if(!mapping[name])throw Error(name);return mapping[name];});
  const h=engine(sheets);const at=(s,a)=>({sheet:h.getSheetId(s),...address(a)});
  const get=a=>h.getCellValue(at('KPI',a));
  const set=(s,a,v)=>h.setCellContents(at(s,a),[[v]]);
  eq(get('B7'),0.6);eq(get('C7'),0.8);eq(get('B9'),-0.25);eq(get('C9'),-0.05);eq(get('B12'),-0.2);
  // HyperFormula exposes a blank direct reference as null (unlike Excel display).
  // An arithmetic reference coerces that same source blank to zero.
  set('KPI','B8','=Targets!$B$2');set('Targets','B2',null);eq(get('B8'),null);set('KPI','B8','=Targets!$B$2+0');eq(get('B8'),0);eq(get('B9'),0.6);
  set('KPI','B8',sheets.KPI.B8);
  for(const v of [null,'not supplied',"'85%",-0.1,1.1,85]){
   set('Targets','B2',v);for(const a of ['B8','C8','B9','C9'])eq(get(a),'');eq(get('B12'),-0.2);
  }
  set('Targets','B2',0);eq(get('B8'),0);eq(get('B9'),0.6);eq(get('C9'),0.8);
  set('Targets','B2',1);eq(get('B9'),-0.4);
  set('Targets','B2',0.85);
  for(let r=8;r<=12;r++)set('Orders','C'+r,'Pending');
  for(const a of ['B7','B9','B12'])eq(get(a),'');eq(get('B5'),0);
  for(let r=8;r<=12;r++){set('Orders','C'+r,'Completed');set('Orders','D'+r,'No');}
  eq(get('B7'),0);eq(get('B9'),-0.85);eq(get('B12'),-0.8);h.destroy();
 }else{
  const h=engine({Scorecard:sheets.Scorecard});const at=a=>({sheet:0,...address(a)});
  const get=a=>h.getCellValue(at(a));const set=(a,v)=>h.setCellContents(at(a),[[v]]);
  eq(get('E6'),'');eq(get('B11'),'NOT ACCEPTED');
  for(let r=8;r<=10;r++)set('B'+r,'Yes');eq(get('B11'),'NOT SCORED');
  for(let r=2;r<=5;r++)set('D'+r,70);eq(get('E6'),70);eq(get('B11'),'ELIGIBLE FOR HUMAN ASSESSMENT');
  set('D2',100);eq(get('E6'),80.5);
  for(const v of [null,"'100",-1,101,true]){set('D2',v);eq(get('E6'),'');eq(get('B11'),'NOT SCORED');}
  set('D2',70);
  for(let r=8;r<=10;r++){for(const v of [null,'No','Not checked','Yes ']){set('B'+r,v);eq(get('B11'),'NOT ACCEPTED');}set('B'+r,'Yes');}
  for(let r=2;r<=5;r++)set('D'+r,69);eq(get('B11'),'REVISE');
  eq(get('B12'),'NOT AUTHORIZED BY THIS WORKBOOK');h.destroy();
 }
}
console.log(JSON.stringify({assertions,files:Object.keys(files),scope:'Offline saved-formula execution with fixed-range M3 translation, not Excel/Copilot/tenant or learner-output acceptance.'},null,2));
'''


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    paths = list(ROOT.glob('modules/03/lessons/18*/practice/WeeklyOps_M3.xlsx')) + list(ROOT.glob('modules/05/lessons/29*/practice/*.xlsx'))
    assert len(paths) == 3
    data = {p.name: read(p) for p in paths}
    p = subprocess.run(['node', '-e', JS, str(Path(sys.argv[1]).resolve())], input=json.dumps(data), capture_output=True, text=True)
    if p.returncode:
        raise SystemExit(p.stderr)
    print(p.stdout, end='')


if __name__ == '__main__':
    main()
