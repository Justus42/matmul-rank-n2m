import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scalar import read
from itertools import product
from pathlib import Path
from functools import reduce
from operator import xor
def literal(v):
 R={0}
 for x in v:R|={z^x for z in R}
 return R
def fsum(v):return reduce(xor,v,0)
def dot(a,b):return (a&b).bit_count()&1
def audit(fn):
 i,j,k,n,b,g,MP,F,EC,Y,A,t,mu,B=read(fn)
 J=reduce(lambda x,y:x&y,MP)
 if k or J.bit_count()!=16:return 'skip'
 eta=next(e for e in range(1,32)if not any(dot(e,v)for v in range(32)if J>>v&1))
 L0=tuple(P for P in range(1,8)if any(dot(eta,v)for v in range(32)if MP[P-1]>>v&1))
 assert len(L0)==3
 def ev(w):return fsum(w[i]for i in range(5)if eta>>i&1)
 def evs(w):return tuple(ev(w[a:a+5])for a in range(0,len(w),5))
 F0=[[[ev(w)for w in f]for f in c]for c in F];M0=[[ev(w)for w in c]for c in mu]
 B0=[[[evs(w)for w in col]for col in c]for c in B];E0=[evs(w)for w in EC]
 funcs=list(dict.fromkeys([x for c in F0 for p in c for x in p]+[x for c in M0 for x in c]+[x for c in B0 for col in c for p in col for x in p]+[x for v in E0 for x in v]))
 C=sum((x&1)<<j for j,x in enumerate(funcs));D=literal(sum((x>>a&1)<<j for j,x in enumerate(funcs))for a in range(1,n+1));assert len(D)<=2
 js=[sum(not ((p,q,p^q)[c])for p,q,*_ in Y)for c in range(3)]
 sig=[2*b[c]-3*g[c]+3*t[c]+js[c]-17 for c in range(3)]
 for d in D:
  values={x:(C^d)>>j&1 for j,x in enumerate(funcs)}
  S=[{P for P in L0 if any(values[x]for x in F0[c][P-1]) or values[M0[c][P-1]]}for c in range(3)]
  masks=[[set(P for i,P in enumerate(L0)if z>>i&1)for z in range(8)]for _ in range(3)]
  for X in product(*masks):
   if any(not S[c]<=X[c]for c in range(3)):continue
   I=[(p,q,p^q)for p in L0 for q in L0 if p!=q and all(P in X[c]for c,P in enumerate((p,q,p^q)))]
   ok=True
   for c in range(3):
    slots=sorted(P for P in X[c]if not values[M0[c][P-1]])
    normals={P:tuple(x for x in range(1,8)if not dot(x,P))[:2]for P in slots}
    def coords(P,v):return sum(dot(f,v)<<j for j,f in enumerate(normals[P]))
    cols=[]
    for a,col in enumerate(B0[c]):
     v=sum(coords(P,sum(values[w]<<i for i,w in enumerate(col[P-1])))<<(2*j)for j,P in enumerate(slots))
     if js[c]:v|=(A[a][2]&1)<<(2*len(slots))
     cols.append(v)
    for p,q,r in I:
     P=(p,q,r)[c]
     if P in normals:cols.append(coords(P,(q,p,q)[c])<<(2*slots.index(P)))
    if len(literal(cols)) < 2**max(0,2*len(slots)+js[c]-sig[c]):ok=False;break
   if not ok:continue
   sq=lambda p,q:sum(q<<(3*j)for j in range(3)if p>>j&1)
   cols=[sq(P,P)for P in L0 if any(P in x for x in X)]
   cols.extend(sq(q,p)for p,q,r in I)
   cols.extend(sum(values[x]<<i for i,x in enumerate(w))for w in E0)
   if len(literal(cols))==64:return 'pass'
 return 'fail'
if __name__=='__main__':
 from collections import Counter
 C=Counter()
 for l in open(sys.argv[1]):
  f,goal,*_=l.split();res=audit(Path(sys.argv[2])/(f+'.txt'));assert res==goal,(f,res,goal);C[res]+=1
 print('independent literal scalar spans',sorted(C.items()))
