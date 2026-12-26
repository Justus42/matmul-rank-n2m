import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ranklo_fast import *
from extra import patterns,extras_possible
from defect import defect
from functools import lru_cache

def rawtest(a,k,S,model,stat,limit=60000):
 P,Q,e,B,w,ts,n,C=ckrow(a,0);t=tuple(rank(z)for z in ts);nm,r,D,h,W=model;D=tuple(tuple(z)for z in D);kap=17-len(S);delta=10-kap;dim=3*h;rdim=dim+k;mask=(1<<dim)-1;cod=3*h-14+k
 W7,K=wfdata(e,C,n,S,D,2);mandatory_f=tuple(f for f in range(1,8)if not par(f&P)and not any(par(f&q)for q in Q));UC=exact_UC(0,h,k,W7,K,mandatory_f)
 rb=tuple(rbar(P,Q,e,ts,c)for c in range(3));ls=tuple(labels(P,Q,e,S,c)for c in range(3));G=[options(ls[c],scale(C[c],D,c),h,B[c]-w[c],B[c],k,rb[c],c==2)for c in range(3)]
 if not all(G) or not UC:return 'out'
 SS=tuple(keys(e)[j]for j in S);E=patterns(P,Q[0],SS,B);assert E;mandatory=tuple(tuple(v)for v in W);lim=False;nodes=0
 G=[tuple((g,image_structure(g,dim,rb[c]))for g in gs)for c,gs in enumerate(G)]
 opts=[]
 for j in S:
  l,b,lab=keys(e)[j];p,q=l[:2];v=keytw(e,C,n,j);vx=lift(conv(v,n,D,0,2),2,h);vy=lift(conv(v,n,D,1,2),2,h)
  opts.append(tuple((p,q,lab,(tn(p,nu,h)^vx)|(xx<<dim),(tn(q,nu,h)^vy)|(yy<<dim))for nu in range(32)for xx,yy in itertools.product(range(1<<k),repeat=2)))
 @lru_cache(maxsize=40000)
 def valid(R):
  parts=tuple(structure(G,rdim,rb[c])for c,G in enumerate(R))
  if any(x is None for x in parts):return False
  if not raw_valid(parts,rdim,B,w,t,e,k,stat):return False
  PP=tuple(x[0]for x in parts)+((),)*(3-len(parts))
  if len(defect(PP,h))>delta or not extras_possible(PP,h,0,E):stat['raw-D-extra']+=1;return False
  return True
 def insert(R,O):
  p,q,lab,x,y=O
  return tuple(R[c]+(((v,lab[c],z),),)for c,(v,z)in enumerate(zip((p,q,p^q),(x,y,x^y))))
 def active(R,todo,Ulist):
  nonlocal nodes
  nodes+=1
  if nodes>limit:return 'limit'
  if not todo:return 'pass'
  best=None
  for i in todo:
   O=[]
   for o in opts[i]:
    p,q,lab,x,y=o;RR=insert(R,o)
    if not valid(RR):continue
    # exact necessary common-coefficient U placement for all current rights
    Rw=bas(v&mask for Gc in RR for row in Gc for _,_,v in row)
    UU=tuple(U for U in Ulist if fit_extensions(U,W7,Rw,h,k)is not None)
    if UU:O.append((RR,UU))
   if not O:stat['raw-no-active']+=1;return 'out'
   if best is None or len(O)<len(best[1]):best=(i,O)
  return 'pass'
  i,O=best;rest=tuple(j for j in todo if j!=i)
  for RR,UU in O:
   v=active(RR,rest,UU)
   if v!='out':return v
  return 'out'
 def liftgraph(gg,ucfit):
  def rec(c,j,RR,groups,basis):
   nonlocal nodes
   nodes+=1
   if nodes>limit:return 'limit'
   if c==3:return active(groups,tuple(range(len(opts))),ucfit)
   if j==len(gg[c]):
    if not valid(groups+(RR,)):return 'out'
    return rec(c+1,0,(),groups+(RR,),basis)
   for kk in (KMAP if k else ((0,)*7,)):
    bb=basis;good=True;row=[]
    for p,l,x in gg[c][j]:
     if red(x,bb):
      if kk[p-1]:good=False;break
      bb=bas(bb+(x,))
     row.append((p,l,x|(kk[p-1]<<dim)))
    if not good:continue
    R1=RR+(tuple(row),)
    if not valid(groups+(R1,)):continue
    v=rec(c,j+1,R1,groups,bb)
    if v!='out':return v
   return 'out'
  return rec(0,0,(),(),())
 for j,comb in enumerate(itertools.product(*G)):
  if j>100000:return 'limit'
  gg,parts=zip(*comb)
  if any(x is None for x in parts):continue
  rr0=bas(x&mask for _,_,R,_ in parts for x in R)
  if len(rr0)>14-k:continue
  ll=kernelimg((coordpart(x,h,2,False),coordpart(x,h,2,True))for x in rr0)
  if len(ll)>6-cod:continue
  ucfit=tuple(U for U in UC if all(not red(x,U)for x in ll) and fit_extensions(U,W7,rr0,h,k)is not None)
  if not ucfit or any(rank(red(x,ll)for x in V0)<cod for V0 in mandatory):continue
  v=liftgraph(gg,ucfit)
  if v!='out':stat['nodes']+=nodes;return v
 stat['nodes']+=nodes;return 'out'
def main(k):
 ct=Counter();stat=Counter();cache={};out=[]
 for l in open(BASE/'input/final-u0-0.jsonl'):
  nm,i,a,R=json.loads(l);P,Q,e,B,w,ts,n,C=ckrow(a,0)
  for row in R:
   b=row[0];kk,S,model=b[:3]
   if kk!=k or len(S)not in ((8,9)if k else (9,)):continue
   S=tuple(S);key=orbitkey(P,Q,e,B,w,ts,C,k,5,S)
   if key not in cache:
    cache[key]=rawtest(a,k,S,freeze(model),stat)
    print(i,S,cache[key],dict(stat),flush=True,file=sys.stderr)
   ct[cache[key]]+=1;out.append((nm,i,k,S,cache[key]))
 print('rawlofast',k,dict(ct),'checks',dict(stat),'cache',len(cache))
 with open(BASE/f'ref/rawlofast-{k}.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main(int(sys.argv[1]))
