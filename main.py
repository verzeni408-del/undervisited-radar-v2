import json,glob
from math import*
f=glob.glob('/input/*.in')[0]
d=json.load(open(f))
o=[]
for g in d['games']:
 v=g['visits']
 if v>=25000:continue
 a=g['daily_visits'][-g['days_since_release']:]
 n=len(a);y=[log(t or 1) for t in a]
 m=sum(y)/n;c=(n-1)/2
 u=n*(n*n-1)/12
 s=sum((j-c)*(t-m)for j,t in enumerate(y))/(u or 1)
 q=(max(0,sum((t-m)**2for t in y)-s*s*u)/n)**.5
 b=m+s*c
 s=min(s*u/(u+35)*exp(3*min(0,.15-q)),.25)
 p=v+sum(exp(b+s*t)for t in range(1,31))
 if p>=15e4:o.append((p,g['id']))
o.sort(reverse=1)
open('/output/'+f[7:-3]+'.out','w').write(json.dumps([i[1]for i in o[:10]]))
