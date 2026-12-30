import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from jquot import *
def run(z,mode=0):
 J,Uq,E,marks,Yp,keys=jdata(z);d=len(Uq);threshold={1:1,2:3,3:4}[d];k=z[1];m=15;H=Counter();witness=None;passed=[]
 _,_,_,_,masks=scanq(z,return_masks=True);Ynull=[0 if not p else 1 if not q else 2 for p,q,*_ in Yp];YP=[p or q for p,q,*_ in Yp];Yrights=[(x,y,x^y)for p,q,x,y in Yp]
 for mask in masks:
  B=[[]for _ in range(3)];W=[[]for _ in range(3)]
  for i,(P,v,c)in enumerate(marks):
   if mask>>i&1:W[c].append(tensor(P,v,5));B[c].append(tensor(P,tensor(P,v,5),15))
  W=list(map(basis,W));B=list(map(basis,B));BB=basis(x for b in B for x in b)
  ok=True
  for c in range(3):
   WW=basis((*W[c],*(Yrights[j][c]for j in range(2)if Ynull[j]!=c)))
   invisible=[tensor((Yp[j][1] if c!=1 else Yp[j][0]),Yrights[j][c],15)for j in range(2)if Ynull[j]==c]
   if rank((*BB,*invisible,*(tensor(a,u,15)for a in (1,2,4)for u in WW)))!=3*d:ok=False;break
  if not ok:H['colour span']+=1;continue
  # all possible active keys, fixed after J projection
  K=[]
  for p,q,l,opts in keys:
   if any(all(rem(t,B[c])==0 for c,t in enumerate(g))for x,y,g in opts):K.append((p,q,l))
  good=[]
  for n in range(6 if k==0 else 5,min(len(K),12)+1):
   for KS in combinations(K,n):
    if allowed_count(KS)<n:continue
    ok=True;bt=[]
    for c in range(3):
     # actual visible local label is restriction to visible Y-reference bits
     ve=[j for j in range(2)if Ynull[j]!=c];places=defaultdict(set)
     for j in ve:places[1<<j].add(YP[j])
     for p,q,l in KS:
      t=sum((1<<j)for j in ve if l>>j&1)
      if t:places[t].add((p,q,p^q)[c])
     nt=[t for t,P in places.items()if len(P)>1];gap=max([0]+[max(0,len(P)-2) if len(P)<=4 else 2 for P in places.values()])
     for l in nt:
      v=reduce(xor,(Yrights[j][c]for j in ve if l>>j&1),0)
      if rem(v,W[c]):ok=False;break
     if not ok:break
     tmax=len(ve)-rank(nt)
     bt.append((tmax,gap))
    if ok:good.append((KS,tuple(bt)));H['key subsets']+=1
    else:H['nontrans']+=1
  if not good:H['no subset']+=1;continue
  H['pass masks']+=1;passed.append((mask,good))
 return H,passed
if __name__=='__main__':
 for i,(z,r) in enumerate(readforms()):
  if z[0]=='new' or jdata(z) is None:continue
  h,passed=run(z);print(i,z[0],z[1],dict(h),'PASS',len(passed), 'first',[(a,len(b))for a,b in passed[:3]],flush=True)
