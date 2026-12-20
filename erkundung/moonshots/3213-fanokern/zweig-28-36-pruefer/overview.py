from models import *
from normal import glue
from pathlib import Path
import csv
L={}
for fn in ['models.out','accelerated.out']:
 for row in Path(fn).read_text().splitlines():
  f=row.split()
  if f and f[0].isdigit():L.setdefault(int(f[0]),[]).append(f[-1])
S={}
for fn in ['spare-check.out','exhaustive.out']:
 for row in Path(fn).read_text().splitlines():
  f=row.split()
  if len(f)>=3 and f[0].isdigit():S[fn,int(f[0])]=(int(f[1]),int(f[2]))
with open('profile.csv','w') as f:
 w=csv.writer(f);w.writerow(['ID','(r_i,k_i)','K','d*_i','Normalbits','Spare getestet/alle','freie Helfer getestet/alle','SMT','Entscheidung'])
 for i,p in enumerate(profiles()):
  d,b=glue(p); w.writerow([i,p,sum(k for a,k in p),d,b,S.get(('spare-check.out',i),'—'),S.get(('exhaustive.out',i),'—'),'/'.join(L.get(i,[])) or '—','offen'])
print("Spare vollständig:",sum(fn=='spare-check.out' for fn,i in S),"Modelle:",sum(n for (fn,i),(n,N) in S.items() if fn=='spare-check.out'))
print("freie Helfer vollständig:",[(i,n) for (fn,i),(n,N) in S.items() if fn=='exhaustive.out' and n==N])
print("SMT-Profile:",len(L))
