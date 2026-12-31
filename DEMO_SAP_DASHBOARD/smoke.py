from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
html=Path(sys.argv[1] if len(sys.argv)>1 else 'sap-secops-central-operations-v33.html').resolve().as_uri()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_PATH'),args=['--no-sandbox'])
 p=b.new_page(viewport={'width':1440,'height':1000}); p.set_default_timeout(3000)
 errors=[]; net=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
 p.goto(html)
 print('errors init', errors)
 print('nav',p.locator('nav button').count(),p.locator('main h1').all_text_contents())
 for n in p.locator('nav button').all():
  n.click(); print(p.locator('main h1').all_text_contents(),errors)
 p.locator('nav button[data-id=home]').click(); print('metrics',p.locator('.metric').count())
 def act(k,id=None):
  q=f'button[data-act="{k}"]'+(f'[data-id="{id}"]' if id else '')
  (dlg if dlg.evaluate("d=>d.open") else p).locator(q).filter(visible=True).first.click()
 def go(id): p.locator(f'nav button[data-id={id}]').click()
 dlg=p.locator('dialog')
 def fill(n,v): dlg.locator(f'[name={n}]').fill(v)
 def submit(t): dlg.locator(f'form[data-form={t}] button').first.click()
 def role(r): p.locator('#actor').select_option(r)
 p.locator('#scope').select_option('PRD'); act('domain','1'); assert '1/5' in p.locator('main').inner_text()
 p.locator('#scenario').select_option('rechecked'); assert '5/5' in p.locator('main').inner_text()
 p.locator('#scenario').select_option('missing'); assert 'Not rated' in p.locator('main').inner_text()
 p.locator('#scenario').select_option('current'); go('exceptions'); act('exception','EX-DEMO'); assert not dlg.get_by_text('Approve grace period').count(); act('close'); role('risk'); act('exception','EX-DEMO'); fill('reason','Test decision with confirmed compensating control'); dlg.get_by_text('Approve grace period',exact=True).click(); assert 'Technical status is unchanged' in dlg.inner_text(); act('close')
 go('policy'); role('analyst'); act('tab','Risk category'); act('newpolicy'); fill('key','CAT-OPS'); fill('title','Technical access'); fill('owner','Platform'); fill('detail','Escalate to SAP platform duty engineer'); submit('policy'); act('testpolicy'); act('submitpolicy'); act('close')
 role('reviewer'); act('policy','CAT-OPS-v1'); fill('comment','Scope checked'); submit('policyreview'); act('close'); role('risk'); act('policy','CAT-OPS-v1'); fill('comment','Taxonomy approved'); submit('policyapprove'); assert 'Active' in dlg.inner_text(); act('close')
 for typ,key in [('Rule','RULE-OPS'),('Baseline','BL-OPS')]:
  role('analyst'); act('tab',typ); act('newpolicy'); fill('key',key); fill('title','Operations test'); fill('owner','Platform'); fill('detail','Test target and document verification');
  if typ=='Rule':
   dlg.locator('[name=category]').select_option('CAT-OPS-v1'); fill('threshold','3')
  else: fill('expected','3')
  submit('policy'); act('testpolicy'); act('submitpolicy'); act('close'); role('reviewer'); act('policy',key+'-v1'); fill('comment','Technical replay checked'); submit('policyreview'); act('close')
  for approver in (['platform','iam'] if typ=='Baseline' else ['risk']):
   role(approver); act('policy',key+'-v1'); fill('comment','Approved for demonstration'); submit('policyapprove'); act('close')
  assert p.evaluate(f"db.policies.find(x=>x.key==='{key}').status")=='Active'
 go('sources');role('analyst');p.locator('#refresh').select_option('0');p.locator('[data-source=events]').select_option('45'); start=p.evaluate("db.sources[0].next");act('advance','45'); assert p.evaluate('db.sources[0].next')-start==45*60000
 act('advance','180');go('exceptions');act('exception','EX-DEMO');assert 'Escalation due' in dlg.inner_text();act('close')
 go('events');act('event');fill('note','Browser smoke test');submit('note');assert 'Browser smoke test' in dlg.inner_text();act('casestatus','Resolved');assert 'Status: Resolved' in dlg.inner_text();act('close')
 with p.expect_download() as dl:act('csv')
 assert dl.value.suggested_filename.endswith('.csv')
 go('home'); p.locator('#theme').click(); assert p.locator('html').get_attribute('data-theme')=='light'; p.emulate_media(reduced_motion='reduce');assert p.locator('.orb').count()==0; p.set_viewport_size({'width':820,'height':1000});assert p.evaluate('document.documentElement.scrollWidth===innerWidth')
 p.get_by_role('button',name='Appearance',exact=True).click()
 bg=set()
 for palette in ['aurora','violet','jade','copper','mono']:
  p.get_by_label('Color palette').select_option(palette)
  assert p.locator('html').get_attribute('data-palette')==palette
  bg.add(p.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--bg')"))
 assert len(bg)==5
 families=set()
 for font in ['modern','humanist','editorial','terminal']:
  p.get_by_label('Interface font').select_option(font)
  families.add(p.locator('html').evaluate('(n)=>getComputedStyle(n).fontFamily'))
 assert len(families)==4
 p.get_by_label('Display mode').select_option('dark')
 p.get_by_label('Motion',exact=True).select_option('off')
 p.get_by_role('button',name='Close',exact=True).click()
 p.emulate_media(reduced_motion='no-preference')
 assert p.locator('.orb').count()==0
 p.reload(); assert p.locator('html').get_attribute('data-palette')=='mono'; assert p.locator('html').get_attribute('data-font')=='terminal'; assert p.locator('html').get_attribute('data-motion')=='off'
 p.get_by_role('button',name='Appearance',exact=True).click();p.get_by_role('button',name='Restore defaults').click();assert p.get_by_label('Color palette').input_value()=='aurora';assert p.get_by_label('Interface font').input_value()=='modern';p.get_by_role('button',name='Close',exact=True).click()
 assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1')

 assert not errors and not net
 go('home');assert not p.locator('#critical-feed').is_visible();p.get_by_role('button',name='Simulate QAS to PRD RFC').click()
 banner=p.locator('#critical-feed');assert banner.is_visible() and 'QAS' in banner.inner_text();assert p.locator('.rfc-fresh').count()==1
 assert banner.evaluate('(e)=>getComputedStyle(e).animationName')=='attention-pulse'
 p.emulate_media(reduced_motion='reduce');assert banner.evaluate('(e)=>getComputedStyle(e).animationName')=='none';assert banner.is_visible()
 banner.get_by_role('button',name='Inspect',exact=True).click();assert 'Correlated RFC route' in dlg.inner_text() and 'QAS/400' in dlg.inner_text() and 'PRD/400' in dlg.inner_text();act('close')
 banner.get_by_role('button',name='Acknowledge').click();assert not banner.is_visible()
 go('alerts');assert 'Cross-landscape RFC call with no matching approval' in p.locator('main').inner_text()
 assert p.evaluate("""(()=>{const e=db.rfcDrills[0], r=builtin.find(x=>x.id==='RFC-XENV-001');return [{...e,approved:true},{...e,confirmed:false},{...e,sourceSid:'PRD'},{...e,sid:'QAS'}].every(x=>evaluateRule(r,[x],now()).length===0)})()""")
 go('policy');role('risk');assert p.get_by_role('button',name='Switch to demo analyst').is_visible();p.get_by_role('button',name='Switch to demo analyst').click()
 for typ,key in [('Rule','CRUD-RULE'),('Baseline','CRUD-BASE'),('Risk category','CRUD-RISK')]:
  act('tab',typ);act('newpolicy');fill('key',key);fill('title','Original draft');fill('owner','Demo owner');fill('detail','Policy lifecycle smoke test')
  if typ=='Baseline':fill('expected','3')
  submit('policy');act('testpolicy');act('editpolicy',key+'-v1');fill('title','Updated draft');submit('policy');assert 'Updated draft' in dlg.inner_text();assert p.evaluate(f"db.policies.find(x=>x.key==='{key}').status")=='Draft';act('close')
  act('deletepolicy',key+'-v1');act('policy',key+'-v1');assert 'Updated draft' in dlg.inner_text();act('deletepolicy',key+'-v1');act('confirmdelete',key+'-v1');assert 'Updated draft' not in p.locator('main').inner_text();assert p.evaluate(f"db.audit.some(x=>x.id==='{key}-v1'&&x.action==='Policy draft deleted')")
 act('tab','Rule');act('policy','RULE-OPS-v1');assert not dlg.get_by_role('button',name='Delete draft',exact=True).count();assert not dlg.get_by_role('button',name='Edit draft',exact=True).count();act('revise','RULE-OPS-v1');fill('title','New reviewable version');submit('policy');assert p.evaluate("db.policies.find(x=>x.id==='RULE-OPS-v1').status==='Active' && db.policies.find(x=>x.id==='RULE-OPS-v2').status==='Draft'");act('close')
 p.get_by_role('button',name='Appearance',exact=True).click()
 for size,px in [('small','13px'),('medium','14px'),('big','17px')]:
  p.get_by_label('Font size',exact=True).select_option(size);assert p.locator('html').evaluate('(e)=>getComputedStyle(e).fontSize')==px
 act('close');p.reload();assert p.locator('html').get_attribute('data-font-size')=='big';assert p.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
 assert not errors and not net
 print('PASS RFC route and pulse, reduced motion, acknowledgement, detection evidence, policy CRUD for all three types and persisted font sizes')
 print('PASS all 5 palettes and 4 font stacks, live mode switch, persisted still mode, default reset and tablet width')

 # Verify alert-specific guidance and scoped timeline drill-down.
 p.locator('#scope').select_option('ALL');go('alerts')
 row=p.locator('main tr').filter(has_text='Cross-landscape RFC call with no matching approval').first
 row.get_by_role('button',name='Advisor',exact=True).click()
 assert all(x in dlg.inner_text() for x in ['Investigation Advisor','Collect first','SM59','QAS to PRD','Risk if confirmed','Mitigation and trade-offs'])
 act('advisor-event');act('advisor');assert 'Investigation checklist' in dlg.inner_text();act('close')
 auth=p.locator('main tr').filter(has_text='Repeated failures').first
 auth.get_by_role('button',name='Advisor',exact=True).click()
 assert 'Same account, system and client' in dlg.inner_text();act('close')
 go('users');act('user');assert dlg.locator('.activity-plot button').count()==12
 populated=dlg.locator('.activity-plot button:has(.activity-stack i)').first
 populated.click();assert 'in selected interval' in dlg.inner_text()
 act('timeline-event');act('timeline-return');assert 'in selected interval' in dlg.inner_text();act('close')
 go('policy');role('analyst');act('tab','Baseline');act('newpolicy')
 dlg.get_by_role('button',name='Save',exact=True).click();assert dlg.locator('.policy-error').is_visible()
 fill('key','BTP-SCOPE-CHECK');fill('title','BTP review baseline');fill('owner','Demo platform owner');fill('detail','Require synthetic cloud control evidence')
 dlg.locator('[name=scope]').select_option('BTP')
 assert p.evaluate("controls.find(x=>x[0]===document.querySelector('select[name=control]').value)[1]===7")
 dlg.locator('button[data-act=save-policy] svg').click();assert 'BTP review baseline' in dlg.inner_text();act('close')
 p.reload();assert p.evaluate("db.policies.some(x=>x.key==='BTP-SCOPE-CHECK'&&x.status==='Draft')")
 print('PASS RFC and authentication advice, candidate links, timeline drill-down and return, inline validation, scoped baseline save and reload')
 # Imported baseline completeness, filters, evidence pivots and export.
 import csv as csvlib
 go('posture');cat=p.locator('#baseline-catalog');assert cat.get_by_text('217 controls',exact=False).is_visible()
 assert p.evaluate("baselineData.records.length===217 && baselineData.refs.length===253 && baselineData.context.length===38")
 cat.get_by_role('button',name='Next',exact=True).click();assert cat.get_by_text('Page 2 of 15').is_visible()
 cat.get_by_role('button',name='Clear filters').click()
 with p.expect_download() as downloaded: cat.get_by_role('button',name='Export filtered CSV').click()
 with open(downloaded.value.path(),encoding='utf-8-sig',newline='') as f: exported=list(csvlib.DictReader(f))
 assert len(exported)==217 and len({x['legacyId'] for x in exported})==217
 assert sum(x['platform']=='BTP' and not x['index'] for x in exported)==6
 def find_base(txt):
  cat.get_by_label('Search catalog').fill(txt);cat.get_by_role('button',name='Apply filters').click()
 find_base('ABAP-RFCGW-0001');cat.locator('[data-act=base-detail][data-id="169"]').click()
 assert 'loaded secinfo and reginfo' in dlg.inner_text() and 'row 169' in dlg.inner_text()
 act('base-evidence');assert 'Current configuration result' in dlg.inner_text();act('base-detail');act('close')
 cat.get_by_role('button',name='Reference sheets (253)').click();cat.locator('select[name=sheet]').select_option('Note 3250501 ABAP')
 find_base('login/min_password_lng');cat.locator('[data-act=base-ref]').first.click();assert 'Reference only; not an active policy' in dlg.inner_text() and '15' in dlg.inner_text();act('close')
 cat.get_by_role('button',name='Baseline controls (217)').click();cat.locator('select[name=platform]').select_option('BTP');find_base('IDPROV-P-a');cat.locator('[data-act=base-detail]').first.click();assert 'Not assigned' in dlg.inner_text() and 'row 201' in dlg.inner_text();act('close')
 print('PASS baseline completeness, CSV, search and pagination, source references and synthetic evidence drill-down')
 assert not errors and not net,(errors,net)
 print('PASS posture scenarios, risk review and expiry, 3 policy types, dual approval, 45-minute cadence, note, status, CSV, theme, reduced motion and tablet; no external requests.')
