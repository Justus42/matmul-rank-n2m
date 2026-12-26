import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from saturation import *
from check import keys,labels,rr,AFF,wedge
from uone import wfdata,con
from plane import gauss
from check import keytw,conv
from functools import lru_cache
ALL=(1<<32)-1
@lru_cache(None)
def pattern(ls,C):
 out=[]
 for r in rr(ls)[1:]:
  L=tuple((r>>(2*p))&3 for p in range(7));a=AFF.get(tuple(sum(x<<i for i,x in enumerate(C[t]))for t in L))
  if a is None:return None
  zero=[0,0]
  for p,t in enumerate(L,1):
   if not t:
    assert a[p-1] in (0,p);zero[int(a[p-1]!=0)]|=1<<(p-1)
  out.append((zero[0],zero[1],a))
 return tuple(out)
def mask(v):return sum(1<<x for x in v)
@lru_cache(None)
def summask(a,b):
 # a,b contain zero and are vector subspaces
 if a==ALL or b==ALL:return ALL
 return mask({x^y for x in range(32)if a>>x&1 for y in range(32)if b>>y&1})
@lru_cache(None)
def purefilter(T,P):
 M=ALL
 for a,b,*_ in P:
  x=y=ALL
  for j in range(7):
   if a>>j&1:x&=T[j]
   if b>>j&1:y&=T[j]
  M&=summask(x,y)
  if M==1:return 1
 return M
@lru_cache(None)
def imagefilter(T,P,U):
 M=purefilter(T,P)
 if M==1:return 1
 for a,b,ap in P:
  allowed=1
  for gamma in range(1,32):
   if not M>>gamma&1:continue
   for alpha in range(32):
    if any((a>>j&1 and not(T[j]>>alpha&1))or(b>>j&1 and not(T[j]>>(alpha^gamma)&1))for j in range(7)):continue
    if all(not red(tn(x,gamma,5)^tn(p,alpha,5),U)for p,x in enumerate(ap,1)):
     allowed|=1<<gamma;break
  M&=allowed
  if M==1:return 1
 return M

def load_models():
 # d=5, r=13, k=1 => image rank=13; no kernel on inactive span. Use projected group coefficients.
 M=set()
 for l in open(BASE/'ref'/'inactive.jsonl'):
  a=json.loads(l);m,pat,d,nu,k,X,b,w,r,dc=a
  if not(k==1 and d==5 and r==13):continue
  assert rank(x&32767 for x in X)==13 and all(x<32768 for x in X)
  G=[set()for _ in range(21)]
  for ps,v in zip(pat,nu):
   for c,p in enumerate(ps):G[7*c+p-1].add(v)
  T=tuple(tuple(mask(vals(bas(G[7*c+p])))for p in range(7))for c in range(3));U=bas(X)
  # only projected inactives needed here; record actual pattern and normal span for follow-up.
  M.add((tuple(b),T,U))
 return tuple(sorted(M))

def canbas(B):return tuple(red(x,tuple(B[i+1:]))for i,x in enumerate(B))
def orient(M,B,bc,extra,p0):
 # no relative coefficient basis needed: all ordered C generators are considered in fixed N coordinates.
 for b,T,U in M:
  for s in PERM:
   if tuple(b[c]for c in s)!=bc:continue
   for g in GL:
    TT=tuple(tuple(T[s[c]][g.index(p)-1] for p in range(1,8))for c in range(3))
    UU=canbas(bas(tn(g[1],x&31,5)^tn(g[2],x>>5&31,5)^tn(g[4],x>>10&31,5)for x in U))
    yield TT,UU

def nonzero_pair(M):
 for a in range(1,32):
  if M[0]>>a&1:
   for b in range(1,32):
    if a!=b and M[1]>>b&1 and M[2]>>(a^b)&1:return a,b
 return None

@lru_cache(maxsize=20000)
def admissible(U,e,C,S):
 # compute common allowed C-generator pair after all seven KM conditions and active-pair conditions
 Q=quotient(U,15);W,K=wfdata(e,C,1,S,((1,2,3),),2)
 def image(x,a,b):return sum(((a if (x>>(2*j))&1 else 0)^(b if (x>>(2*j+1))&1 else 0))<<(5*j)for j in range(3))
 def fmask(x):return mask(vals(bas(x)))
 need=[fmask(Q(tn(p,con(f,x,5),5))for p in (1,2,4)for x in U)for f in range(1,8)]
 pa=[(p,q,vx,vy,fmask(Q(tn(p,nu,5))|(Q(tn(q,nu,5))<<2)for nu in (1,2,4,8,16)))for p,q,vx,vy in K]
 # for each C-generator pair, project each fixed error coefficient using Q of A tensor gamma
 rep=[[(Q(tn(p,a,5)))for p in range(8)]for a in range(32)]
 dec=lambda x:(sum(((x>>(2*j))&1)<<j for j in range(3)),sum(((x>>(2*j+1))&1)<<j for j in range(3)))
 ww=tuple(tuple(dec(x)for x in V)for V in W);pp=tuple((dec(x),dec(y),M)for p,q,x,y,M in pa)
 out=[];act=[]
 for a in range(1,32):
  for b in range(1,32):
   if a==b:continue
   y=lambda v:rep[a][v[0]]^rep[b][v[1]]
   if any(not (M>>(y(x)|(y(z)<<2))&1)for x,z,M in pp):continue
   act.append((a,b))
   if any(need[f]&~fmask(y(v)for v in ww[f])for f in range(7)):continue
   out.append((a,b))
 return tuple(act),tuple(out)

def main():
 wits={}
 for l in open(BASE/'ref'/'outer-witnesses.jsonl'):
  nm,i,k,S,bc,wit=json.loads(l);key=(nm,i,k,tuple(S));assert key not in wits;wits[key]=(bc,wit)
 assert len(wits)==24
 M=load_models();print('inactive projected models',len(M),flush=True);ct=Counter();out=[];cache={};orients={}
 for l in open(BASE/'ref'/'rest-u0-0.jsonl'):
  nm,i,a,R=json.loads(l);P,Q,e,B,w,ts,n,C=ckrow(a,0)
  for b,*old in R:
   if len(b[1])!=6:continue
   k,S,model=b[:3];key=(nm,i,k,tuple(S));ct['branch']+=1
   if key in cache:r=cache[key]
   else:
    bc,wit=wits[key];bc=tuple(bc);p0=wit[0][0];extra=next(c for c in range(3)if B[c]>bc[c]);Pats=tuple(pattern(labels(P,Q,e,tuple(S),c),C[c])for c in range(3));assert all(p is not None for p in Pats)
    Z=(B,bc,extra,p0)
    if Z not in orients:orients[Z]=tuple(sorted(set(orient(M,B,bc,extra,p0))))
    ct['oriented']+=len(orients[Z]);surv=[]
    for TT0,U in orients[Z]:
     TT=tuple(tuple(ALL if c==extra and p==p0 else TT0[c][p-1] for p in range(1,8))for c in range(3))
     aa=tuple(purefilter(TT[c],Pats[c])for c in range(3));ab=nonzero_pair(aa)
     if ab is None:ct['pure-out']+=1;continue
     bb=tuple(imagefilter(TT[c],Pats[c],U)for c in range(3));ab=nonzero_pair(bb)
     if ab is None:ct['image-out']+=1;continue
     ct['image-pass']+=1;abact,abkm=admissible(U,e,C,tuple(S))
     match=lambda A:tuple((a,b)for a,b in A if bb[0]>>a&1 and bb[1]>>b&1 and bb[2]>>(a^b)&1)
     aact=match(abact);abgood=match(abkm)
     if not aact:ct['active-out']+=1
     elif not abgood:ct['KM-out']+=1
     if not abgood:
      if 'control' not in ct:
       ct['control']=1
       with open(BASE/'ref'/'five-control.json','w')as f:json.dump((P,Q,e,C,S,TT0,U,bb,ab,aact,abgood),f,separators=(',',':'))
      continue
     ct['KM-pass']+=1;surv.append((TT0,U,bb,abgood))
    cache[key]=r=surv
    print('branch',i,S,'models',len(orients[Z]),'surviving',len(surv),'counts',dict(ct),flush=True)
   out.append((nm,i,k,S,len(r)))
 print('final',dict(ct),'cache',len(cache),flush=True)
 with open(BASE/'ref'/'five.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
 with open(BASE/'ref'/'five-models.jsonl','w')as f:
  for key,rs in cache.items():
   print(json.dumps((key,rs),separators=(',',':')),file=f)
if __name__=='__main__':main()
