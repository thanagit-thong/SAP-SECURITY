"""Extract the supplied, unchanged XLSX's stored values and links into the app."""
import json, re, sys, posixpath
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
N='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
R='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
source=Path(sys.argv[1]); z=ZipFile(source)
def xml(p): return ET.fromstring(z.read(p))
def rels(p): return {e.get('Id'):e.get('Target') for e in xml(p)} if p in z.namelist() else {}
ss=[''.join(t.text or '' for t in e.iter(N+'t')) for e in xml('xl/sharedStrings.xml')]
wl=rels('xl/_rels/workbook.xml.rels'); sheets={s.get('name'):posixpath.normpath(posixpath.join('xl',wl[s.get(R+'id')])).lstrip('/') for s in xml('xl/workbook.xml').iter(N+'sheet')}
def read(name):
 p=sheets[name]; root=xml(p); d={}; lp=rels(posixpath.join(posixpath.dirname(p),'_rels',posixpath.basename(p)+'.rels'))
 links={h.get('ref'):lp.get(h.get(R+'id'),'') for h in root.iter(N+'hyperlink')}
 for c in root.iter(N+'c'):
  v=c.findtext(N+'v') or ''; t=c.get('t'); addr=c.get('r')
  if t=='s' and v: v=ss[int(v)]
  elif t=='inlineStr': v=''.join(x.text or '' for x in c.iter(N+'t'))
  elif t=='e': v=''
  d[addr]=v.strip()
 return d,links
reg='Regulations v2.6'; d,l=read(reg); records=[]; context=[]
for n in range(2,266):
 g=lambda k:d.get(k+str(n),''); cid=g('E'); req=g('J');
 if not req: continue
 row=dict(row=n,legacyId=cid,index=g('F'),platform=g('G') or ('BTP' if cid.startswith('IDPROV-P-') else 'RFC Gateway' if cid=='RFCGW-O' else ''),tier=g('I'),title=g('H') or g('T') or g('D') or g('C') or g('B'),domain=g('D') or g('C') or g('B'),path=[g(k) for k in 'BCD' if g(k)],requirement=req,updated=g('K'),target=g('R'),store=g('S'),item=g('T'),default=g('U'),allowed=g('V'),recommended=g('W'),links=[dict(label=g(k),url=l.get(k+str(n),'')) for k in 'LMNOP' if g(k)])
 if cid and re.fullmatch(r'.+-[AJHOP]-[a-z]\d*',cid) and cid not in ['CRITAU-A-c','CRITAU-A-d']:
  records.append(row)
 else: context.append(row)
assert len({x['legacyId'] for x in records})==len(records)
by_id={x['legacyId']:x for x in records}; by_index={x['index']:x for x in records if x['index']}
refs=[]
for name,platform,ranges in [('Note 3250501 ABAP','ABAP',[(7,87,'Parameter'),(94,111,'Configuration'),(118,118,'Additional recommendation')]),('Note 3480723 HANA','HANA',[(7,17,'Parameter'),(19,19,'Guidance'),(24,134,'Configuration')]),('Note 3381209 Java','Java',[(7,43,'Parameter'),(48,59,'User management')]),('S4HANA 2025','ABAP',[(4,28,'Release recommendation')])]:
 d,l=read(name)
 for start,end,section in ranges:
  heading=''
  for n in range(start,end+1):
   g=lambda k:d.get(k+str(n),''); title=g('A'); row=dict(sheet=name,row=n,platform=platform,section=section,title=title,links=[])
   if name=='Note 3250501 ABAP':
    row.update(expected=g('D'),allowed=g('E'),description=g('F'),legacyId=g('G'),index=g('H'),previous=g('B'),previousAllowed=g('C'))
   elif name=='Note 3480723 HANA':
    if start>=24:
     if title:heading=title
     if not any(g(k) for k in 'AB'): continue
     row.update(title=title or heading,description=g('B'),legacyId=g('E'),index=g('F'))
    elif n==19: row.update(description=title)
    else: row.update(expected=g('B'),allowed=g('C'),description=g('D'),legacyId=g('E'),index=g('F'))
   elif name=='Note 3381209 Java': row.update(expected=g('B'),description=g('C'),legacyId=g('D'),index=g('E'))
   else:
    row.update(expected=g('B'),default=g('C'),description=g('H'),legacyId=g('F'),index=g('G'))
    if g('D').isdigit():row['links'].append(dict(label='SAP Note '+g('D'),url='https://me.sap.com/notes/'+g('D')))
   if not row['title']:continue
   for k in 'ABCDEFGH':
    url=l.get(k+str(n),'')
    if url:row['links'].append(dict(label=g(k)[:90],url=url))
   matched=by_id.get(row.get('legacyId')) or by_index.get(row.get('index'))
   if matched:row['mapped']=matched['legacyId']
   refs.append(row)
assert all(x['requirement'] and x['platform'] for x in records)
assert {'IDPROV-P-a','NETENC-A-d','CRITAU-A-c15','CRITAU-A-d02'}<=set(by_id)
print('controls',len(records),dict(Counter(x['platform'] for x in records)),dict(Counter(x['tier'] for x in records)));print('reference',len(refs),dict(Counter(x['sheet'] for x in refs)),'context',len(context));print('blank index', [x['legacyId'] for x in records if not x['index']])
# Escape less-than signs for safe inclusion in the offline HTML script.
data=dict(source=source.name,regulations=reg,records=records,context=context,refs=refs)
Path('baseline-data.js').write_text('const baselineData='+json.dumps(data,ensure_ascii=True,separators=(',',':')).replace('<',r'\u003c')+';\n')
