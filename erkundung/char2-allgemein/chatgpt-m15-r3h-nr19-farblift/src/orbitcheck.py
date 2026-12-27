import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from indbase import *
T=(81,1024,16544)
L={p:local(p,T) for p in range(1,8)}
def canon(bs):
 B=span(bs);return tuple(red(B[k],{j:B[j] for j in B if j<k}) for k in sorted(B))
def shear(x,s,n):
 return x^reduce(xor,(8<<k for k in range(0,n,6) if ((x>>k)&s).bit_count()%2),0)
def get(line):
 v=line.split()
 wpos=v.index('wp')+1;wps=list(map(int,v[wpos:wpos+7]));spec=next(p+1 for p,m in enumerate(wps) if m>1)
 pc,F,pol=map(int,v[-3:]);out=[]
 for p in range(1,8):
  rows=[reduce(xor,((t>>(6*j))&63 for j in range(3) if p>>j&1),0) for t in T]
  labs=ker(rows+([F] if p==pc else []),6)
  permitted=[k for k in range(8) if wps[p-1]>>k&1]
  ys,_=linlift(L[p],lambda b:min(w(p,b)^j for j in permitted))
  if p==pc:
   rep=next((x for x in ys if w(p,x)),0)
   def val(b):
    h=w(p,b);x=b^(rep if h else 0);j=(p&-p).bit_length()-1
    s=((F&(x>>(6*j))).bit_count()%2)|(((F&(x>>(18+6*j))).bit_count()%2)<<1)
    return s^(pol if h else 0)
   ys,_=linlift(ys,val)
  out.append((labs,ys))
 return spec,out
D=[get(l) for l in Path('input-cuts.txt').read_text().splitlines()]
maps={}
for l in Path(sys.argv[1]).read_text().splitlines():
 v=l.split()
 if not v:continue
 if v[0]=='representative':
  i,s=int(v[1]),int(v[3]);maps[i]=(i,s)
 if v[0]=='orbit':
  i,j,s=int(v[1]),int(v[3]),int(v[5]);maps[i]=(j,s)
assert len(maps)==272
n=0
for i,(j,s) in maps.items():
 r,t=maps[j]
 assert r==j
 spec1,L1=D[i-1];spec2,L2=D[j-1];assert spec1==spec2
 for (A,B),(C,E) in zip(L1,L2):
  assert canon([shear(x,s^t,6) for x in A])==canon(C)
  assert canon([shear(x,s^t,36) for x in B])==canon(E)
 n+=i!=j
print('orbit coverage',len(maps),'representatives',sum(i==j for i,(j,s) in maps.items()),'explicit nontrivial certificates',n)
