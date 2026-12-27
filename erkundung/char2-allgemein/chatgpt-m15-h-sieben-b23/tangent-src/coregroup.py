from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from corefinal import *
from itertools import product
def units(J,n):
 return [M for M in span(J) if rk([(M>>(n*i))&((1<<n)-1) for i in range(n)])==n]
def label_actions(J,V):
 A=[]
 for M in units(J,8):
  rows=[encode(mult(g,M,8,3),V) for g in V]
  A.append(tuple(sum(((r>>j)&1)<<i for i,r in enumerate(rows)) for j in range(5)))
 return A
def act(a,A):
 out=0
 for j,col in enumerate(A):
  for i in bits(col):out^=((a>>(3*j))&7)<<(3*i)
 return out
def inner(a,deg,s,t):
 z=0
 for j in range(5):
  x=(a>>(3*j))&7
  if deg==1:y=(s if x&1 else 0)^(t if x&2 else 0)
  else:y=(pmul(s,s) if x&1 else 0)^(pmul(s,t) if x&2 else 0)^(pmul(t,t) if x&4 else 0)
  z|=y<<(3*j)
 return z
def normcur(P,Q,mode):
 if mode=='L':return canonical((P,Q))
 else:return (red(P,basis((Q,Q<<1))),Q)
def allorbit(P,Q,mode,A):
 ret=set()
 for labels in A:
  p,q=act(P,labels),act(Q,labels)
  for s,t in product((1,2,3),repeat=2):
   if s!=t:ret.add(normcur(inner(p,1 if mode=='L' else 2,s,t),inner(q,1,s,t),mode))
 return ret
def loadgroups():
 path=Path(__file__).parent
 Models={}
 for line in (path/'data'/'core-models.txt').read_text().splitlines():
  a=list(map(int,line.split()));m=tuple(a[:7]);V=a[7:]
  X,F,L=make_core(m);J=tangentJ(F,X);H=canonical_H(X,3)
  C=[tuple(encode(mult(h,k,8,3),V) for h in H) for k in J];A=label_actions(endom(F,8),V)
  Models[m]=(J,H,C,V,setup_W(V),A)
 data={}
 for line in (path/'core-polynomial-rest.txt').read_text().splitlines():
  mode,*a=line.split();m=tuple(map(int,a[:7]));P,Q,um=map(int,a[7:]);p,q=normcur(P,Q,mode);key=(m,mode,p,q)
  assert key not in data or data[key]==um
  data[key]=um
 out=[];ctr=Counter()
 while data:
  k=min(data);m,mode,P,Q=k;J,H,C,V,W,A=Models[m]
  O={(m,mode,p,q) for p,q in allorbit(P,Q,mode,A)}
  # invariance of exact algebraic conditions; sample filters may differ, take union masks.
  present=O&data.keys()
  mask=0
  for x in present:mask|=data.pop(x)
  # universal spans invariant; if some orbit variants absent owing to necessary filters, cannot omit a real member:
  # exact generic price applied to representative subsequently.
  out.append((m,mode,P,Q,mask,len(present),len(O)))
  ctr[m,mode]+=1
 print('groups',sorted((str(k),v) for k,v in ctr.items()))
 print('count orbits',len(out),'total rows',sum(x[-2] for x in out),'group sizes',Counter(x[-1] for x in out))
 return Models,out
if __name__=='__main__':
 M,R=loadgroups()
 (Path(__file__).parent/'core-groups.jsonl').write_text(''.join(json.dumps(x,separators=(',',':'))+'\n' for x in R))
