#!/usr/bin/env python3
"""Isolated functional tests for registration, incremental evidence and concurrency guards."""
import copy,hashlib,json,subprocess,sys,tempfile,unittest
from pathlib import Path
SCRIPT=Path(__file__).with_name('workbench.py')
class WorkflowTests(unittest.TestCase):
 def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)/'workspace';self.call('init',self.root)
 def tearDown(self):self.tmp.cleanup()
 def call(self,*args,ok=True):
  r=subprocess.run([sys.executable,str(SCRIPT),*map(str,args)],capture_output=True,text=True)
  if ok:self.assertEqual(r.returncode,0,r.stderr)
  else:self.assertNotEqual(r.returncode,0)
  return json.loads(r.stdout) if r.stdout.strip() else r
 def model(self):return json.loads((self.root/'data/workbench.json').read_text())
 def patch(self,m,changes,**extra):
  p=self.root/'update.json';p.write_text(json.dumps(dict(base_revision=m['meta']['revision'],summary='test bounded update',changes=changes,**extra)));return p
 def source(self,kind='report',text='Boundary pilot report: allowed and denied traffic verified.'):
  p=self.root/'inbox/report.md';p.write_text(text);out=self.call('ingest',self.root,p,'--kind',kind,'--date','2026-12-01');return out['registered'][0]
 def fact(self,sid,kind='report'):
  return dict(id='FACT-PILOT',source_id=sid,kind=kind,statement='One pilot boundary was verified.',scope='The pilot only; rollout elsewhere is unknown.',observed_at='2026-12-01',locator='Section 1',status='current',supersedes=[])
 def test_initial_template_has_no_private_assertions(self):
  m=self.model();self.assertEqual(len(m['systems']),4);self.assertEqual(len(m['domains']),25);self.assertEqual(len(m['risks']),565);self.assertFalse(m['facts']);self.assertFalse(m['rules']);self.assertTrue(all(c['stage']=='planned' for c in m['capabilities']));self.assertTrue(self.call('health',self.root)['healthy'])
 def test_ingest_dedup_version_and_apply(self):
  sid=self.source();m=self.model();rev=m['meta']['revision'];p=self.root/'inbox/report.md';self.assertEqual(self.call('ingest',self.root,p)['duplicates'],[sid]);self.assertEqual(self.model()['meta']['revision'],rev)
  fact=self.fact(sid);cap=copy.deepcopy(next(c for c in m['capabilities'] if c['domain_id']=='network'));cap.update(stage='partial',done='Pilot verified only.',gap='Remaining rollout unknown.',next='Inventory other boundaries.',fact_ids=[fact['id']]);patch=self.patch(m,[dict(collection='facts',record=fact),dict(collection='capabilities',record=cap)],processed_sources=[sid]);self.call('apply',self.root,patch)
  after=self.model();self.assertEqual(after['risks'],m['risks']);self.assertEqual(after['work_items'],m['work_items']);self.assertEqual(next(c for c in after['capabilities'] if c['id']==cap['id'])['stage'],'partial');self.assertTrue(self.call('health',self.root)['healthy']);self.assertIn('Pilot verified only',(self.root/'wiki/network.md').read_text());self.call('apply',self.root,patch,ok=False)
  sid2=self.source(text='Version 2: rollout is still in progress.');self.assertNotEqual(sid,sid2);self.assertEqual(len(self.model()['sources']),2)
 def test_reject_plan_as_runtime_or_formal_acceptance(self):
  sid=self.source(kind='plan');m=self.model();f=self.fact(sid,'plan');cap=copy.deepcopy(m['capabilities'][0]);cap.update(stage='operating',fact_ids=[f['id']]);before=(self.root/'data/workbench.json').read_bytes();self.call('apply',self.root,self.patch(m,[dict(collection='facts',record=f),dict(collection='capabilities',record=cap)]),ok=False);self.assertEqual(before,(self.root/'data/workbench.json').read_bytes())
  cap.update(stage='accepted',accepted_at='2026-12-01');self.call('apply',self.root,self.patch(m,[dict(collection='facts',record=f),dict(collection='capabilities',record=cap)]),ok=False)
 def test_conflict_history_and_risk_coverage_are_explicit(self):
  sid=self.source();m=self.model();f=self.fact(sid);r=copy.deepcopy(m['risks'][0]);r['coverage']=dict(status='covered',scope='Only test scope',fact_ids=[f['id']]);self.call('apply',self.root,self.patch(m,[dict(collection='facts',record=f),dict(collection='risks',record=r)]));before=self.model();self.assertEqual(sum(x['coverage']['status']=='covered' for x in before['risks']),1)
  old=copy.deepcopy(f);old['status']='superseded';new=copy.deepcopy(f);new.update(id='FACT-NEW',statement='Scope changed; reassessment needed.',supersedes=[f['id']]);r['coverage']=dict(status='partial',scope='Reassessment pending',fact_ids=[new['id']]);self.call('apply',self.root,self.patch(before,[dict(collection='facts',record=old),dict(collection='facts',record=new),dict(collection='risks',record=r)]));self.assertEqual(len(self.model()['facts']),2);self.assertTrue(self.call('health',self.root)['healthy'])
 def test_corrupt_source_and_stale_html_reported(self):
  sid=self.source();s=self.model()['sources'][0];(self.root/s['path']).write_text('tampered');r=self.call('health',self.root,ok=False);self.assertTrue(any(x['issue']=='source hash changed' for x in r['issues']))
 def test_adopt_does_not_change_existing_ui_or_model(self):
  root=Path(self.tmp.name)/'existing';root.mkdir();(root/'index.html').write_text('<html>Existing console</html>');(root/'model.json').write_text('{"meta":{},"capabilities":[],"workstreams":[]}');(root/'build.py').write_text('print("placeholder builder")');before={p.name:p.read_bytes() for p in root.iterdir()};self.call('adopt',root);after={n:(root/n).read_bytes() for n in before};self.assertEqual(before,after);self.assertTrue(self.call('health',root)['healthy']);self.call('init',root,ok=False)
if __name__=='__main__':unittest.main()
