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
def get(line):return cutspaces(T,L,line)
D=[get(l) for l in Path('input-cuts.txt').read_text().splitlines()]
maps={}
for l in Path(sys.argv[1]).read_text().splitlines():
 v=l.split()
 if not v:continue
 if v[0]=='representative':
  i,s=int(v[1]),int(v[3]);maps[i]=(i,s)
 if v[0]=='orbit':
  i,j,s=int(v[1]),int(v[3]),int(v[5]);maps[i]=(j,s)
assert len(maps)==552
def valid_map(i,j,s,t):
 spec1,L1=D[i-1];spec2,L2=D[j-1]
 return spec1==spec2 and all(canon([shear(x,s^t,6) for x in A])==canon(C) and canon([shear(x,s^t,36) for x in B])==canon(E) for (A,B),(C,E) in zip(L1,L2))
n=0
for i,(j,s) in maps.items():
 r,t=maps[j]
 assert r==j
 assert valid_map(i,j,s,t)
 n+=i!=j
print('orbit coverage',len(maps),'representatives',sum(i==j for i,(j,s) in maps.items()),'explicit nontrivial certificates',n)
# Intentionally swap a representative from a different exceptional-point mask.
# These two models have different marked supports; a shear cannot change them.
i=1;j=next(j for j in maps if maps[j][0]==j and D[j-1][0]!=D[i-1][0]);
assert not valid_map(i,j,maps[i][1],maps[j][1]);print('wrong orbit certificate rejected',i,j)
