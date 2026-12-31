import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scalar import *
def patterns(fn):
 i,j,k,n,b,g,MP,F,EC,Y,A,t,mu,B=read(fn)
 Jmask=reduce(lambda x,y:x&y,MP)
 if Jmask.bit_count()!=16 or k:return []
 eta=next(e for e in range(1,32)if all(not ((e&v).bit_count()&1)for v in range(32)if Jmask>>v&1))
 L0=tuple(P for P in PTS if MP[P-1].bit_count()==32);assert len(L0)==3
 def eva(f):return reduce(xor,(v for j,v in enumerate(f)if eta>>j&1),0)
 def evA(f):return tuple(eva(f[a:a+5])for a in range(0,len(f),5))
 assert all(x<=1 for c in F for P in c for w in P for x in [eva(w)])
 assert all(x<=1 for c in mu for w in c for x in [eva(w)])
 assert all(x<=1 for c in B for col in c for w in col for x in evA(w))
 assert all(x<=1 for w in EC for x in evA(w))
 js=[sum(not ((p,q,p^q)[c])for p,q,*_ in Y)for c in range(3)]
 sig=[2*b[c]-3*g[c]+3*t[c]+js[c]-17 for c in range(3)]
 bit={p:1<<i for i,p in enumerate(L0)}
 frames=[(p,q,p^q)for p in L0 for q in L0 if p!=q]
 D=[sum(bit[P]for P in L0 if any(eva(w)for w in c[P-1]))for c in F]
 M0=[sum(bit[P]for P in L0 if eva(c[P-1]))for c in mu]
 ACT=[[[sum(a<<i for i,a in enumerate(evA(w)))for w in col]for col in c]for c in B]
 ans=[]
 for E in product(*(tuple(e for e in range(8)if not (d|m)&~e)for d,m in zip(D,M0))):
  allS=sum(1<<l for l,x in enumerate(frames)if all(E[c]&bit[P]for c,P in enumerate(x)))
  good=[]
  for S in range(64):
   if S&~allS:continue
   feas=[x for l,x in enumerate(frames)if S>>l&1]
   ok=True
   for c in range(3):
    Ec=E[c]&~M0[c]
    R=[]
    for a,col in enumerate(ACT[c]):
     z=0
     for i,P in enumerate(L0):
      if Ec>>i&1:z^=rem(col[P-1],(P,))<<(3*i)
     if js[c]:z^=(A[a][2]&1)<<9
     R.append(z)
    for p,q,r in feas:
     P=(p,q,r)[c];W=(q,p,q)[c];i=L0.index(P)
     if Ec>>i&1:R.append(rem(W,(P,))<<(3*i))
    if rank(R)<2*Ec.bit_count()+js[c]-sig[c]:ok=False;break
   if not ok:continue
   R=[tensor(P,P,3)for P in L0 if any(e&bit[P]for e in E)]
   R.extend(tensor(q,p,3)for p,q,r in feas)
   R.extend(sum(a<<i for i,a in enumerate(evA(w)))for w in EC)
   if rank(R)==6:good.append(S)
  if good:
   # Minimal orientation sets only; any full witness must include one.
   mins=[s for s in good if not any(t!=s and t&s==t for t in good)]
   em=sum(1<<(3*(P-1)+c)for c in range(3)for P in L0 if E[c]&bit[P])
   ans.append((eta,em,tuple(mins)))
 return ans
if __name__=='__main__':
 for fn in sys.argv[1:]:
  for eta,E,S in patterns(fn):print(Path(fn).stem,eta,E,*S)
