import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pairgap import *
from directforce import budget_choices
@lru_cache(None)
def details(S):
 w=1 if len(S)==1 else len(S)-1
 rights=[1] if len(S)==1 else [1<<i for i in range(w)]+[(1<<w)-1]
 B=basis(tensor(p,x,w)for p,x in zip(S,rights));Q=basis(rem(1<<j,B)for j in range(3*w));C=coords(Q)
 allowed={p:{C[rem(tensor(p,x,w),B)]for x in range(1<<w)}for p in PTS}
 # scalar normal maps of relation block, with the coefficient e_c projected to 1
 ns=[]
 for b in range(1<<len(S)):
  if len(S)>1 and reduce(xor,(p for i,p in enumerate(S)if b>>i&1),0):continue
  def normal(v):
   return reduce(xor,(cross(1<<a,S[i])for i in range(w)for a in range(3)if b>>i&1 and v>>(a*w+i)&1),0)
  ns.append(tuple(normal(v) for v in Q))
 return len(Q),allowed,tuple(ns)
def allmaps(r,sig,S):
 d,al,ns=details(S)
 if not r:return d,[0],ns
 allowed=[set(range(1<<d))for l in sig]
 for j,b in enumerate(sig):
  for P in PTS:
   if b>>P&1:allowed[j]&=al[P]
 if r==1:return d,sorted(allowed[0]),ns
 # choose two constrained labels with smallest candidate sets
 a,b=sorted(range(1,4),key=lambda l:len(allowed[l-1]))[:2];c=a^b
 vals=[]
 for x,y in product(sorted(allowed[a-1]),sorted(allowed[b-1])):
  if x^y not in allowed[c-1]:continue
  v={a:x,b:y,c:x^y};vals.append(v[1]|(v[2]<<d))
 return d,sorted(vals),ns
def out(r,z,d,N):
 return sum(reduce(xor,(v for j,v in enumerate(N)if ev(z,1<<a,d)>>j&1),0)<<(3*a)for a in range(r))
@lru_cache(None)
def normal_gap(r,sig,target,g):
 if not r:return True
 W=[];forced=set(range(1,1<<r))
 for R in PTS:
  d,space,ns=allmaps(r,sig,(R,));forced={l for l in forced if not any(ev(z,l,d)for z in space)}
  W.extend(out(r,z,d,N)for z in space for N in ns)
 W=basis(W)
 if g==0:return not forced and not rem(target,W)
 if g!=1:return True
 for S in REL:
  d,space,ns=allmaps(r,sig,S)
  for z in space:
   if any(not ev(z,l,d)for l in forced):continue
   if any(not rem(target^out(r,z,d,N),W)for N in ns):return True
 # gap1 may have no useful relation block; allow if direct condition works.
 return not forced and not rem(target,W)
def targets(Y,KS):
 yc=[0 if not p else 1 if not q else 2 for p,q,*_ in Y];YP=[p or q for p,q,*_ in Y];out=[]
 for c in range(3):
  vis=[j for j in range(2)if yc[j]!=c];ps=defaultdict(set)
  for j in vis:ps[1<<j].add(YP[j])
  for p,q,l in KS:
   t=sum((1<<j)for j in vis if l>>j&1)
   if t:ps[t].add((p,q,p^q)[c])
  nt=basis(t for t,P in ps.items()if len(P)>1);r=len(nt)
  # Normal labels n1=1,n2=2, with local null references omitted; coefficient epsilon_c=1 after scalar contraction.
  out.append(sum(v<<(3*a)for a,v in enumerate(nt)))
 return tuple(out)
def go(i,z):
 _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7]);H=Counter();wits={};n=len(V);target=3*len(U)-len(SI);E=[rem(a[4],SI)for a in V]
 for mask in range(1<<n):
  sz=mask.bit_count()
  if not 5<=sz<=12:continue
  if rank(E[j]for j in range(n)if mask>>j&1)<target:continue
  KS=[V[j][:3]for j in range(n)if mask>>j&1]
  if allowed_count(KS)<sz:continue
  bi=label_info(Y,KS);rcs=([-1] if z[1]==0 else [-1,0,1,2]);rcs=[rc for rc in rcs if sz>=6 or rc>=0]
  rcok=[rc for rc in rcs if sum(minbeta(bi,rc))<=25]
  if not rcok:continue
  info=newinfo(Y,KS);P=places(Y,KS);ts=targets(Y,KS)
  for rc in rcok:
   if sum(minbeta(info,rc))>25:continue
   H['test',rc>=0]+=1
   w=next(((b,g)for b,g in budget_choices(info,rc) if all(normal_gap(r,s,t,gg)for (r,s),t,gg in zip(P,ts,g))),None)
   if w is None:H['fail',rc>=0]+=1;continue
   H['pass',rc>=0]+=1;H['n',rc>=0,sz]+=1
   wits.setdefault(rc>=0,(KS,w))
 return H,wits
if __name__=='__main__':
 for i,(z,r) in enumerate(readforms()):
  if z[0]=='new':continue
  H,w=go(i,z);print(i,z[0],z[1],sorted(H.items()),w,flush=True)
 print(normal_gap.cache_info())
