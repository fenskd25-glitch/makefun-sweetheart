import glob,json,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s) if w!='I' and w[0].isupper()]
for f in glob.glob('/input/*.in'):
 n,m,h,t=json.load(open(f,encoding='utf-8')).values()
 s={w.lower() for w in W(t) if len(w)>2}
 r=[];p=''
 for l in h:
  if l[:6]=='user: ':
   if s&{w.lower() for w in W(l[6:]) if len(w)>2}:r+=N(l[6:])
  else:p=l[11:]
 r=' '.join(dict.fromkeys(r))
 v=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug rest calm vent hype company game'.split()))[m]
 a=n+', '+v+'! '+r
 if W(a.lower())==W(p.lower()):a=v+'! '+n+', '+r
 b=[]
 for w in dict.fromkeys(N(t)):
  if b and len(b[-1])+len(w)<100:b[-1]+=' '+w
  else:b+=[w]
 json.dump(dict(reply=a,remember=b),open('/output/'+f.rsplit('/',1)[-1][:-3]+'.out','w',encoding='utf-8'))
