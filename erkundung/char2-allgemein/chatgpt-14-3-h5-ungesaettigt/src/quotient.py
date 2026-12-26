import sys,itertools,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from saturation import *
from functools import lru_cache
from check import keys
from plane import product
from rest import orbitkey

def prod(p,q,x,y,d):return tn(p,x,d)|(tn(p,y,d)<<(3*d))|(tn(q,x,d)<<(6*d))|(tn(q,y,d)<<(9*d))
def pairprods(p,v,c,d):
 return ((prod(p,0,v,v,d),prod(p,p,v,0,d)) if c==0 else (prod(0,p,v,v,d),prod(p,p,0,v,d)) if c==1 else (prod(p,0,0,v,d),prod(0,p,v,0,d)))
def yprods(P,Q,r,z,d):
 return (prod(0,P,r[1]^r[2],r[1],d),prod(P,0,r[0],r[0]^r[2],d),prod(P,P,r[0],r[1],d),prod(Q,Q,z[0],z[1],d))
@lru_cache(None)
def scalar(P,Q,S,c0,p0):
 e=(2,2,0);out=[]
 for m in range(32):
  rr=tuple(m>>j&1 for j in range(3));zz=(m>>3&1,m>>4&1,0);act=[]
  for l,a,lab in S:
   poss=[]
   for x,y in itertools.product(range(2),repeat=2):
    if all((l[c]*v ^ (P*rr[c] if lab[c]&1 else 0) ^ (Q*zz[c] if lab[c]&2 else 0))in ((0,p0) if c==c0 else (0,))for c,v in enumerate((x,y,x^y))):poss.append((x,y))
   # One free pure slot in one color, addition forces unique pair.
   assert len(poss)<=1
   if not poss:break
   act.append(poss[0])
  if len(act)==len(S):out.append((rr,zz,tuple(act)))
 return tuple(out)
from functools import lru_cache
@lru_cache(None)
def test(P,Q,S,B,w,bcs,ts):
 # bcs actual observed pure dimensions, independent extension has exactly 14-r slots.
 extra=tuple(c for c in range(3)for _ in range(B[c]-bcs[c]));d=len(extra)
 assert d in (1,2)
 limit=7 if d==1 else 11
 target=tuple((t<<(3*d))|(t<<(6*d))for p in (1,2,4)for i in range(d)for t in (tn(p,1<<i,d),))
 ct=Counter()
 for pts in itertools.product(range(1,8),repeat=d):
  if d==2 and extra[0]==extra[1] and pts[0]>pts[1]:continue
  rows=[scalar(P,Q,S,c,p)for c,p in zip(extra,pts)]
  if not all(rows):ct['linear']+=1;continue
  pair=tuple(x for j,(c,p)in enumerate(zip(extra,pts))for x in pairprods(p,1<<j,c,d))
  for R in itertools.product(*rows):
   rr=tuple(sum(a[0][c]<<j for j,a in enumerate(R))for c in range(3));zz=tuple(sum(a[1][c]<<j for j,a in enumerate(R))for c in range(3))
   if any(rank((sum(((rr[c]>>j)&1)<<j for j in range(d)if extra[j]!=c),sum(((zz[c]>>j)&1)<<j for j in range(d)if extra[j]!=c)))>rank(ts[c])for c in range(3)):ct['rightprice']+=1;continue
   y=yprods(P,Q,rr,zz,d)
   act=tuple(prod(l[0],l[1],sum(a[2][i][0]<<j for j,a in enumerate(R)),sum(a[2][i][1]<<j for j,a in enumerate(R)),d)for i,(l,a,lab)in enumerate(S))
   A=bas(pair+y+act)
   if len(A)>limit:ct['rankupper']+=1;continue
   if any(red(t,A)for t in target):ct['Brent']+=1;continue
   # record an actual quotient witness, not a full lift.
   return (pts,rr,zz,tuple((sum(a[2][i][0]<<j for j,a in enumerate(R)),sum(a[2][i][1]<<j for j,a in enumerate(R)))for i in range(len(S))),len(A)),dict(ct)
 return None,dict(ct)

def main():
 # bcs available per k, incl. all color permutations.
 Qs=defaultdict(set)
 for l in open(BASE/'ref'/'inactive.jsonl'):
  m,pat,d,nu,k,X,bcs,wcs,r,dc=json.loads(l)
  for p in itertools.permutations(range(3)):Qs[k].add((tuple(bcs[j]for j in p),tuple(dc[j]for j in p)))
 for u,eq in ((1,0),(0,1),(0,0)):
  ct=Counter();out=[];witness=[];cache={};bct=Counter()
  for line in open(BASE/'input'/f'pilot-u{u}-{eq}.jsonl'):
   nm,i,a,R=json.loads(line);P,Q,e,B,w,ts,n,C=ckrow(a,u);rr=[]
   for b,*old in R:
    k,S,model=b[:3];ct['input-branch']+=1
    if len(S)!=6+u:
     ct['not-saturated']+=1;rr.append((b,*old,'not-saturated'));continue
    choices=tuple(sorted(bc for bc,dc in Qs[k]if dc==tuple(x-y for x,y in zip(B,w)) and all(x<=y for x,y in zip(bc,B))))
    if not choices:ct['saturation-out']+=1;continue
    if u:
     ct['not-tested-quotient']+=1;rr.append((b,*old,'sat-pass'));continue
    ss=tuple(keys(e)[j]for j in S);surv=[]
    for bc in choices:
     v,st=test(P,Q[0],ss,B,w,bc,ts);bct.update(st)
     if v is not None:surv.append((bc,v))
    if not surv:ct['quotient-out']+=1;continue
    ct['quotient-pass']+=1;rr.append((b,*old,'quotient-pass',surv));witness.append((nm,i,k,S,surv))
   if rr:out.append((nm,i,a,rr))
   else:ct['row-out']+=1
   ct['input-row']+=1
  print('register',u,eq,dict(ct),'quotient-checks',dict(bct),flush=True)
  with open(BASE/'ref'/f'rest-u{u}-{eq}.jsonl','w')as f:
   for a in out:print(json.dumps(a,separators=(',',':')),file=f)
  with open(BASE/'ref'/f'quotient-witness-u{u}-{eq}.jsonl','w')as f:
   for a in witness:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main()
