import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import ckrow,selections,keys,indices
from uone import wfdata,templates,visible,partial_models
BASE=Path(__file__).resolve().parents[1]
def span(vs):
 S={0}
 for v in vs:S|={v^x for x in S}
 return S
def rk(vs):return len(span(vs)).bit_length()-1
def par(v):return v.bit_count()%2
def ten(p,v,d):return sum(v<<(d*i)for i in range(3)if p>>i&1)
def con(f,x,d):
 a=0
 for i in range(3):
  if f>>i&1:a^=x>>(d*i)&((1<<d)-1)
 return a
def affine_test():
 stats={};bad=0
 for k in (1,2,3):
  cases=set()
  for a in itertools.product(range(1<<k),repeat=4):
   vals=[]
   for p in range(1,8):
    v=a[0]
    for i in range(3):
     if p>>i&1:v^=a[i+1]
    vals.append(v)
   if not any(vals) or len(set(v for v in vals if v))!=sum(bool(v)for v in vals):continue
   cases.add(tuple(vals))
  stats[k]=(len(cases),min((rk(ten(p,v,k)for p,v in enumerate(x,1))-rk(x)for x in cases),default=None))
  bad+=sum(rk(ten(p,v,k)for p,v in enumerate(x,1))-rk(x)<2 for x in cases)
 assert bad==0 and stats[1]==(0,None) and stats[2]==(0,None) and stats[3][1]==2
 print('affine kernel relations',stats)
 for kappa in range(12,19):
  dim=kappa-10;assert sum((9+(1<<i)-1)//(1<<i)for i in range(dim))>kappa
 print('Griesmer excludes kappa0=12..18; beta=24, rank X=14')
 # An actual inherited mask fails only because minimum 6 is required.
 suffix='nonbin-1'
 for i,l in enumerate(open(BASE/'input'/f'{suffix}.jsonl')):
  a=json.loads(l)
  if a[-1]!=5:continue
  S=next(iter(selections(a,0,0,minimum_override=5)),None)
  if S is not None:
   assert not list(selections(a,0,0))
   print('actual weaker-five selection',suffix,i,S)
   break
 else:raise AssertionError
def getu1(i):
 return json.loads(next(l for j,l in enumerate(open(BASE/'input'/'uone-nonbin.jsonl'))if j==i))
def localcut(false=False):
 # A real theta=3 model; independent count in 6D, use explicit spaces, not the signature kernel.
 a=getu1(320);P,Q,e,B,w,ts,n,C=ckrow(a,1);assert n==1 and sum(v==2 for v in e)==3
 S=(0,3,14,32,43,127,199)
 assert S in set(selections(a,1,0))
 J,d,D=templates(1)[0];W,K=wfdata(e,C,n,S,D,d)
 assert W==((32,),(16,),(48,),(48,16),(32,16),(32,16),(48,16))
 WT=span(x for Z in W for x in Z)
 tot=[];good=[]
 for eta in range(1,64):
  U={x for x in range(64)if not par(eta&x)}
  if len({x^y for x in U for y in WT})!=64:continue
  tot.append(eta)
  ok=True
  for f,Z in enumerate(W,1):
   V=WT if false else span(Z)
   sup={x^y for x in U for y in V}
   if any(ten(p,con(f,x,2),2)not in sup for p in (1,2,4)for x in U):ok=False;break
  if ok:good.append(eta)
 print('theta3 row320 full union',len(tot),'per-plane',len(good),'wrong union' if false else 'actual cuts',flush=True)
 if good: print('false substitution of common union for individual cuts recognised');raise SystemExit(1)
def properC():
 # Actual theta=3 mask with three raw coefficient directions. Here C is NOT forced into N.
 a=getu1(279);P,Q,e,B,w,ts,n,C=ckrow(a,1)
 assert n==3
 S=(0,3,14,28,43,127,211);assert S in set(selections(a,1,0))
 J,d,D=templates(3)[0];assert J==()and d==6
 W,K=wfdata(e,C,n,S,D,d);V=visible(e,C,n,S,D,d)
 rV=rk(V);rW=rk(x for Z in W for x in Z)
 assert rV==5 and rW==2 
 # C0>=5 and v>=1; 14 dimensions gives U_C<=11; deficit at least4, union supplies only 2.
 assert 3*rV-(14-3)>rW
 assert not partial_models(n,J,d,W,V,0)
 print('theta3 row279 proper C0 supported',rV,'of',d,'union rank',rW,'deficit >=4')
if __name__=='__main__':
 if '--false' in sys.argv:localcut(True)
 else:affine_test();localcut();properC()
