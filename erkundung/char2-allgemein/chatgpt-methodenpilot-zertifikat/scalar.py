import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from card import *
def read(fn):
 z=iter(map(int,Path(fn).read_text().split()))
 def take(n):return [next(z)for _ in range(n)]
 i,j,ix,k,n,nh,du,ng,ni,ne,nmu=take(11);b=take(3);g=take(3);take(nh);MP=take(7)
 F=[[[]for P in PTS]for c in range(3)]
 for _ in range(ng):
  c,P,d=take(3);F[c][P-1].append(take(5))
 take(5*nmu);take(3*ni);EC=[take(45)for _ in range(ne)];ns=next(z);take(ns)
 Y=[take(32)for _ in range(2)];A=[take(33)for _ in range(ne)]
 t=take(3);mu=[];B=[]
 for c in range(3):
  mu.append([take(5)for _ in PTS])
  B.append([[take(15)for _ in PTS]for _ in range(ne)])
 return i,j,k,n,b,g,MP,F,EC,Y,A,t,mu,B
def scalar(fn,mut=False):
 i,j,k,n,b,g,MP,F,EC,Y,A,t,mu,B=read(fn)
 # only one-dimensional coefficient quotient with a two-dimensional left image
 Jmask=reduce(lambda x,y:x&y,MP)
 if Jmask.bit_count()!=16 or k:return 'skip',0,0
 eta=next(e for e in range(1,32)if all(not ((e&v).bit_count()&1)for v in range(32)if Jmask>>v&1))
 L0=tuple(P for P in PTS if MP[P-1].bit_count()==32);assert len(L0)==3
 def eva(f):return reduce(xor,(v for j,v in enumerate(f)if eta>>j&1),0)
 def evA(f):return tuple(eva(f[a:a+5])for a in range(0,len(f),5))
 Z=[];idx={}
 def add(f):
  if f not in idx:idx[f]=len(Z);Z.append(f)
  return idx[f]
 ff=[[[add(eva(w))for w in f]for f in c]for c in F]
 mm=[[add(eva(w))for w in c]for c in mu]
 bb=[[[tuple(add(a)for a in evA(w))for w in col]for col in c]for c in B]
 ee=[tuple(add(a)for a in evA(w))for w in EC]
 # exact image of common affine parameter into the scalar function values.
 C=sum((x&1)<<i for i,x in enumerate(Z));V=basis(sum((x>>j&1)<<i for i,x in enumerate(Z))for j in range(1,n+1))
 if len(V)>16:return 'cap',len(V),0
 # compute comparisons on local quotient using original three A bits, mod P.
 js=[sum(not ((p,q,p^q)[c])for p,q,*_ in Y)for c in range(3)]
 sig=[2*b[c]-3*g[c]+3*t[c]+js[c]-17 for c in range(3)]
 options=[tuple(mask for mask in range(8))for _ in range(3)]
 frames=[(p,q,p^q)for p in L0 for q in L0 if p!=q]
 pointbit={p:1<<i for i,p in enumerate(L0)}
 def v3(idx,st):return sum((st>>x&1)<<j for j,x in enumerate(idx))
 dcheck=0
 for v in span(V):
  s=v^C
  E0=[];M0=[];ACT=[]
  for c in range(3):
   D=sum(pointbit[P] for P in L0 if any(s>>x&1 for x in ff[c][P-1]))
   m=sum(pointbit[P] for P in L0 if s>>mm[c][P-1]&1)
   E0.append(D|m);M0.append(m)
   ACT.append([[v3(col[P-1],s)for P in L0]for col in bb[c]])
  for E in product(*(tuple(e for e in range(8)if not D&~e)for D in E0)):
   feas=[x for x in frames if all(E[c]&pointbit[P]for c,P in enumerate(x))]
   ok=True
   for c in range(3):
    Ec=E[c]&~M0[c]
    R=[]
    for a,col in enumerate(ACT[c]):
     z=0
     for i,P in enumerate(L0):
      if Ec>>i&1:z^=rem(col[i],(P,))<<(3*i)
     if js[c]:z^=(A[a][2]&1)<<9
     R.append(z)
    for p,q,r in feas:
     P=(p,q,r)[c];W=(q,p,q)[c];i=L0.index(P)
     if Ec>>i&1:R.append(rem(W,(P,))<<(3*i))
    if rank(R)<2*Ec.bit_count()+js[c]-sig[c]:ok=False;break
   if not ok:continue
   R=[tensor(P,P,3)for P in L0 if any(e&pointbit[P]for e in E)]
   R.extend(tensor(q,p,3)for p,q,r in feas)
   R.extend(v3(x,s)for x in ee)
   if rank(R)<6 and not mut:continue
   return 'pass',len(V),dcheck
  dcheck+=1
 return 'fail',len(V),dcheck
if __name__=='__main__':
 for fn in sys.argv[1:]:
  print(Path(fn).stem,*scalar(fn),flush=True)
