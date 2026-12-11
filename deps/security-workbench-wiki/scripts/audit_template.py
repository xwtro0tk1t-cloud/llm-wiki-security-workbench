#!/usr/bin/env python3
"""Check that the reusable bundle has no live entity data or supplied private identifiers."""
import argparse,json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser();p.add_argument('--forbid-file',help='local newline-separated private identifiers; never copied into the skill');a=p.parse_args();bad=[]
 forbidden=[x.strip().lower() for x in Path(a.forbid_file).read_text().splitlines() if len(x.strip())>=3] if a.forbid_file else []
 patterns=[('private_key',r'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----'),('cloud_key',r'\bLTAI[A-Za-z0-9]{12,}\b'),('webhook',r'https://[^\s"<>]+/bot/v2/hook/[a-fA-F0-9-]{20,}'),('home_path',r'/Users/[^\s/]+|/home/[^\s/]+')]
 for f in ROOT.rglob('*'):
  if not f.is_file() or '__pycache__' in f.parts or f.suffix not in ['.md','.json','.html','.js','.css','.yaml','.py']:continue
  t=f.read_text()
  for word in forbidden:
   if word in t.lower():bad.append(dict(file=str(f.relative_to(ROOT)),kind='supplied_identifier'))
  # Check reusable assets for literal sensitive artifacts; audit code itself contains test regexes.
  if 'assets' in f.parts:
   for label,pattern in patterns:
    if re.search(pattern,t):bad.append(dict(file=str(f.relative_to(ROOT)),kind=label))
 m=json.loads((ROOT/'assets/starter.json').read_text());assert not m['facts'] and not m['rules'] and not m['sources'] and not m['achievements']
 assert all(c['stage']=='planned' and not c['fact_ids'] for c in m['capabilities']);assert all(r['coverage']['status']=='unknown' for r in m['risks'])
 print(json.dumps(dict(passed=not bad,issues=bad,template_facts=0,template_rules=0),ensure_ascii=False));return int(bool(bad))
if __name__=='__main__':sys.exit(main())
