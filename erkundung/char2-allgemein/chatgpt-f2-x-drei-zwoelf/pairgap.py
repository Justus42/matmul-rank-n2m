import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from budget_unfiltered import *
from functools import lru_cache

# Small exact simultaneous label-location test for gap 0/1.
# Generic block G: W generators w_p, point tensors p*w_p. All maps from
# binary label plane to (A⊗W)/B must meet every prescribed point line.
def block(s):
 w=1 if len(s)==1 else len(s)-1
 rights=[1] if len(s)==1 else [1<<i for i in range(w)]+[(1<<w)-1]
 B=basis(tensor(p,x,w)for p,x in zip(s,rights));Q=basis(rem(1<<j,B)for j in range(3*w));C={reduce(xor,(v for j,v in enumerate(Q)if m>>j&1),0):m for m in range(1<<len(Q))}
 d=len(Q);ann={p:null([C[rem(tensor(p,1<<j,w),B)]for j in range(w)],d)for p in PTS}
 return d,ann
TRIV={p:block((p,))for p in PTS}
REL={S:block(S)for n in range(3,8)for S in combinations(PTS,n)}

def coords_label(L):return {reduce(xor,(u for j,u in enumerate(L)if m>>j&1),0):m for m in range(1<<len(L))}

def places(Y,KS):
 yc=[0 if not p else 1 if not q else 2 for p,q,*_ in Y];YP=[p or q for p,q,*_ in Y];out=[]
 for c in range(3):
  vis=[j for j in range(2)if yc[j]!=c];ps=defaultdict(set)
  for j in vis:ps[1<<j].add(YP[j])
  for p,q,l in KS:
   t=sum((1<<j)for j in vis if l>>j&1)
   if t:ps[t].add((p,q,p^q)[c])
  nt=basis(t for t,P in ps.items()if len(P)>1);r=len(nt);C=coords_label(nt)
  sig=tuple(sum(1<<p for p in ps.get(next(l for l,v in C.items()if v==i),set()))for i in range(1,1<<r))
  out.append((r,sig))
 return tuple(out)

def mapspace(r,sig,BL):
 d,ann=BL;rows=[]
 for l,mask in enumerate(sig,1):
  for P in PTS:
   if mask>>P&1:rows.extend(tensor(l,v,d)for v in ann[P])
 return d,null(rows,r*d)
def ev(z,l,d):return reduce(xor,((z>>(a*d))&((1<<d)-1)for a in range(l.bit_length())if l>>a&1),0)

@lru_cache(None)
def gap(r,sig):
 if not r:return 0
 forced=set(range(1,1<<r))
 for R in PTS:
  d,space=mapspace(r,sig,TRIV[R]);forced={l for l in forced if not any(ev(z,l,d)for z in space)}
  if not forced:return 0
 # Try single right relation; extra independent coordinates unrestricted.
 # If forced kernel rank2, a map injective on it is detected by one basis
 # element or sum of two, since every minor has degree at most two.
 for S,bl in REL.items():
  d,space=mapspace(r,sig,bl)
  if len(forced)==1:
   l=next(iter(forced))
   if any(ev(z,l,d)for z in space):return 1
  else:
   assert r==2 and len(forced)==3
   if any(all(ev(z,l,d)for l in forced)for z in (*space,*(a^b for a,b in combinations(space,2)))):return 1
 return 2

def newinfo(Y,KS):
 bi=label_info(Y,KS);P=places(Y,KS);return tuple((j,t,max(g,gap(*s)))for (j,t,g),s in zip(bi,P))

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
   H['test',rc>=0]+=1;b=minbeta(info,rc)
   if sum(b)>25:H['new budget',rc>=0]+=1;continue
   H['pass',rc>=0]+=1;H['n',rc>=0,sz]+=1;wits.setdefault(rc>=0,(KS,info,b))
 return H,wits
if __name__=='__main__':
 for i,(z,r) in enumerate(readforms()):
  if z[0]=='new':continue
  H,w=go(i,z);print(i,z[0],z[1],sorted(H.items()),w,flush=True)
 print('CACHE',gap.cache_info())
