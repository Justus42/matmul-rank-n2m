"""Lossless compression of retained polynomial rows by independently verified binary label maps and inner C3."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lin import *
from random import Random
from collections import defaultdict,Counter

def mul4(a,b):return rem(mul(a,b),7)
def scale4(x,b):return sum(mul4((x>>(2*i))&3,b)<<(2*i) for i in range(7))
def canon4(xs):
 B={}
 for x in xs:
  while x:
   i=(x.bit_length()-1)//2;c=x>>(2*i)&3
   if i in B:x^=scale4(B[i],c)
   else:B[i]=scale4(x,1 if c==1 else 3 if c==2 else 2);break
 for i in sorted(B):
  for j in sorted(B):
   if j>i:B[j]^=scale4(B[i],B[j]>>(2*i)&3)
 return tuple(B[i] for i in sorted(B))
def red4(x,N):
 for b in reversed(N):
  i=(b.bit_length()-1)//2;x^=scale4(b,x>>(2*i)&3)
 return x
def eval4(x):return sum(rem((x>>(3*i))&7,7)<<(2*i) for i in range(7))
def lc(g,t):return xor(g[i] for i in bits(t))
def maprow(x,g,d):
 return xor(sum(((lc(g,sum(((x>>(3*i+j))&1)<<i for i in range(7)))>>i)&1)<<(3*i+j) for i in range(7)) for j in range(d+1))
def map4(x,g):
 return xor(sum(((lc(g,sum(((x>>(2*i+j))&1)<<i for i in range(7)))>>i)&1)<<(2*i+j) for i in range(7)) for j in range(2))
def tr(t,g):return sum(lc(g,(t>>(7*r))&127)<<(7*r) for r in range(3))
def transpose(g):return tuple(sum(((g[i]>>j)&1)<<i for i in range(7)) for j in range(7))
def stab(T,N):
 B=basis(T);cols=[]
 for i in range(7):
  for j in range(7):
   g=[0]*7;g[i]=1<<j;gt=transpose(g)
   x=sum(red(tr(t,gt),B)<<(21*k) for k,t in enumerate(T));x|=sum(red4(map4(n,g),N)<<(126+14*k) for k,n in enumerate(N));cols.append(x)
 K=kernel([sum(((x>>i)&1)<<j for j,x in enumerate(cols)) for i in range(154)],49)
 rng=Random(8823);G=set()
 for _ in range(256):
  z=lc(K,rng.randrange(1<<len(K)));g=tuple((z>>(7*i))&127 for i in range(7));
  if rank(g)!=7 or g in G:continue
  assert canonical(tr(t,transpose(g)) for t in T)==canonical(T)
  assert canon4(map4(n,g) for n in N)==N
  G.add(g)
  if len(G)>=8:break
 return sorted(G)
def norm(P,Q,quad):
 if quad:return red(P,basis([Q,Q<<1])),Q
 return tuple(sorted([P,Q,P^Q])[:2])
def c3(x,d):
 r=0
 for i in range(7):
  z=(x>>(3*i))&7;a=z&1;b=z>>1&1;c=z>>2&1
  w=(a^b)|(a<<1) if d==1 else (a^b^c)|(b<<1)|(a<<2)
  r|=w<<(3*i)
 return r
def main():
 Ts=[list(map(int,l.split())) for l in Path('input/tables.txt').read_text().splitlines()];out=Path('compressed.jsonl').open('w');cnt=Counter()
 for mode in ('L','Q'):
  quad=mode=='Q';groups=defaultdict(dict)
  for line in Path(mode+'blocks-rest.txt').read_text().splitlines():
   r,P,Q,u,s,*rest=map(int,line.split());N=canon4([eval4(P),eval4(Q)]);assert len(N)==2;key=norm(P,Q,quad);assert key not in groups[r,u,N];groups[r,u,N][key]=[s,*rest]
  for (r,u,N),D in sorted(groups.items()):
   G=stab(Ts[r],N);seen=set()
   for root in sorted(D):
    if root in seen:continue
    seen.add(root);stack=[root];parent={root:None}
    for key in stack:
     P,Q=key
     moves=[norm(c3(P,2 if quad else 1),c3(Q,1),quad)]+[norm(maprow(P,g,2 if quad else 1),maprow(Q,g,1),quad) for g in G]
     for j,k in enumerate(moves):
      assert canon4([eval4(k[0]),eval4(k[1])])==N
      if k not in D or k in seen:continue
      seen.add(k);stack.append(k);parent[k]=[list(key),j]
    cnt[mode,r,u,'rows']+=len(stack);cnt[mode,r,u,'orbits']+=1
    cnt[mode,r,u,'only-cap']+=all(D[x][0]!=1 for x in stack)
    out.write(json.dumps(dict(mode=mode,r=r,u=u,N=N,rep=root,G=G,members=[dict(curve=x,record=D[x],parent=parent[x]) for x in stack]),sort_keys=True,separators=(',',':'))+'\n')
   assert seen==set(D)
 for mode in ('L','Q'):
  for r in range(11):
   for u in (1,2,3):
    if cnt[mode,r,u,'rows']:print(mode,r,u,*[cnt[mode,r,u,k] for k in ('rows','orbits','only-cap')])
 print('total',sum(v for k,v in cnt.items() if k[-1]=='rows'),sum(v for k,v in cnt.items() if k[-1]=='orbits'),sum(v for k,v in cnt.items() if k[-1]=='only-cap'))
if __name__=='__main__':main()
