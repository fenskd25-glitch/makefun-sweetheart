import json
import re
import sys
from pathlib import Path

def w(s):return re.findall(r'[^\W_]+',s)
def n(s):return dict.fromkeys(x for x in w(s)if x[0].isupper()and x!='I')
i,o=map(Path,sys.argv[1:]or['/input','/output'])
for f in i.glob('*.in'):
 d=json.loads(f.read_text(encoding='utf-8'));a=[];p=''
 m={x.lower()for x in w(d['message'])if len(x)>2}
 for h in d['history']:
  if h[:6]=='user: ':
   if m&set(x.lower()for x in w(h[6:])):a+=n(h[6:])
  else:p=h[11:]
 r=d['name']+', '+dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug rest breathe vent woohoo company game'.split()))[d['mood']]+'! '+' '.join(dict.fromkeys(a))
 r+=' again'*(w(r.lower())==w(p.lower()))
 (o/(f.stem+'.out')).write_text(json.dumps(dict(reply=r,remember=list(n(d['message'])))),encoding='utf-8')
