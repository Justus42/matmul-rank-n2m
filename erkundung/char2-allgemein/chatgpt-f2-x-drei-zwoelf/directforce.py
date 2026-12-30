import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pairgap import *
def budget_choices(info,rc):
 for b0 in range(26):
  for b1 in range(26-b0):
   bs=(b0,b1,25-b0-b1)
   if not 0<=bs[-1]<=25:continue
   gs=[]
   for c,(j,t,g) in enumerate(info):
    lo=max(g,2*(c==rc))
    hi=(2*bs[c]+3*t+j-17)//3
    if hi<lo:break
    gs.append(range(lo,hi+1))
   else:
    for G in product(*gs):yield bs,G
def forces(Y,KS,info,rc,M,k):
 YC=[0 if not p else 1 if not q else 2 for p,q,*_ in Y];YP=[p or q for p,q,*_ in Y]
 pts=[]
 for c in range(3):
  vis=[j for j in range(2)if YC[j]!=c];places=defaultdict(set)
  for j in vis:places[1<<j].add(YP[j])
  for p,q,l in KS:
   t=sum(1<<j for j in vis if l>>j&1)
   if t:places[t].add((p,q,p^q)[c])
  pts.append(set(p^q for t,ps in places.items()if len(ps)==2 for p,q in [tuple(ps)]))
 for b,g in budget_choices(info,rc):
  F=[pts[c] if g[c]==0 else set() for c in range(3)]
  if any(EPS[c] not in M[P] for c in range(3)for P in F[c]):continue
  if len(set.intersection(*F))>k:continue
  yield b,g,F
def go(i,z):
 _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7]);H=Counter();wits={};n=len(V);target=3*len(U)-len(SI);E=[rem(a[4],SI)for a in V]
 for mask in range(1<<n):
  sz=mask.bit_count()
  if sz<5 or sz>12:continue
  if rank(E[j]for j in range(n)if mask>>j&1)<target:continue
  KS=[V[j][:3]for j in range(n)if mask>>j&1]
  if allowed_count(KS)<sz:continue
  bi=label_info(Y,KS);rcs=([-1] if z[1]==0 else [-1,0,1,2]);rcs=[rc for rc in rcs if sz>=6 or rc>=0]
  rcok=[rc for rc in rcs if sum(minbeta(bi,rc))<=25]
  if not rcok:continue
  info=newinfo(Y,KS)
  for rc in rcok:
   if sum(minbeta(info,rc))>25:continue
   H['test',rc>=0]+=1
   # To ensure complete beta set, use unconstrained enumeration below.
   w=next(forces(Y,KS,info,rc,M,z[1]),None)
   if w is None:H['fail',rc>=0]+=1;continue
   H['pass',rc>=0]+=1;H['n',rc>=0,sz]+=1
   wits.setdefault(rc>=0,(KS,w[:2],tuple(tuple(sorted(s))for s in w[2])))
 return H,wits
if __name__=='__main__':
 for i,(z,r) in enumerate(readforms()):
  if z[0]=='new':continue
  H,w=go(i,z);print(i,z[0],z[1],sorted(H.items()),w,flush=True)
