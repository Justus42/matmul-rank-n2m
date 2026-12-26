import sys,itertools,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rawlo import *
from u8 import reps
from inact8 import possible
from extra import patterns,extras_possible
from collections import Counter
@lru_cache(maxsize=10000)
def optionsU(ls,C,U,h,price,beta,k,rb):
 R=rr(ls); VV=[];allowed=[];n3=3*h;full=(1<<n3)-1
 for r in R:
  L=[r>>(2*p)&3 for p in range(7)];V=[0]*7
  for j in range(h):
   aa=AFF.get(tuple(sum(((C[t][i]>>j)&1)<<i for i in range(3))for t in L))
   if aa is None:return ()
   for p in range(7):V[p]^=tn(aa[p],1<<j,h)
  Z={}
  for nu in range(1<<h):
   vs=tuple(V[p-1]^tn(p,nu,h)for p in range(1,8))
   if any(red(x,U)for x in vs):continue
   zp=[p for p in range(1,8)if not L[p-1]and vs[p-1]]
   if len(zp)-rank(p|8 for p in zp)<=price:Z[nu]=vs
  if not Z:return ()
  VV.append(Z);allowed.append(set(Z))
 out=[]
 def rec(vals):
  if len(vals)==len(R):out.append(tuple(tuple((p,R[i]>>(2*(p-1))&3,x)for p,x in enumerate(VV[i][vals[i]],1))for i in (1<<j for j in range(len(R).bit_length()-1))));return
  j=len(vals).bit_length()-1
  for x in sorted(allowed[1<<j]):
   ex=[y^x for y in vals]
   if any(y not in allowed[(1<<j)+i]for i,y in enumerate(ex)):continue
   new=vals+ex;P=[[]for _ in range(7)];RV=[]
   for i in range(1,len(new)):
    r=R[i];V=VV[i][new[i]]
    for p,v in enumerate(V,1):
     t=r>>(2*(p-1))&3;q=rb[p-1][t];assert q is not None
     if v and not t:P[p-1].append(v)
     if v or q:RV.append(v|(q<<n3))
   pd=sum(rank(v)for v in P);rd=rank(x for v in P for x in v)
   if pd>beta or pd-rd>price+k or rank(RV)-rank(x&full for x in RV)>k:continue
   rec(new)
 rec([0]);return tuple(out)

def test(a,S,U,stat,limit=6000):
 k=1;h=5;delta=2;P,Q,e,B,w,ts,n,C=ckrow(a,0);t=tuple(rank(z)for z in ts);D=((1,2,3),);dim=15;rdim=16;SS=tuple(keys(e)[j]for j in S);E=patterns(P,Q[0],SS,B);assert E
 rb=tuple(rbar(P,Q,e,ts,c)for c in range(3));ls=tuple(labels(P,Q,e,S,c)for c in range(3));G=[optionsU(ls[c],scale(C[c],D,c),U,h,B[c]-w[c],B[c],k,rb[c])for c in range(3)]
 stat['graph-product']+=len(G[0])*len(G[1])*len(G[2]);
 if not all(G):stat['graph-empty']+=1;return 'out'
 opts=[]
 for j in S:
  l,b,lab=keys(e)[j];p,q=l[:2];v=keytw(e,C,n,j);vx=lift(conv(v,n,D,0,2),2,h);vy=lift(conv(v,n,D,1,2),2,h);O=[]
  for nu in range(32):
   x=tn(p,nu,h)^vx;y=tn(q,nu,h)^vy
   if red(x,U)or red(y,U):continue
   for xx,yy in itertools.product(range(2),repeat=2):O.append((p,q,lab,x|(xx<<dim),y|(yy<<dim)))
  if not O:return 'out'
  opts.append(tuple(O))
 nodes=0
 @lru_cache(maxsize=40000)
 def valid(R):
  parts=tuple(structure(G,rdim,rb[c])for c,G in enumerate(R))
  if any(x is None for x in parts)or not raw_valid(parts,rdim,B,w,t,e,k,stat):return None
  PP=tuple(x[0]for x in parts)+((),)*(3-len(parts))
  if len(defect(PP,h))>delta or not extras_possible(PP,h,0,E):return None
  return PP
 def insert(R,O):
  p,q,lab,x,y=O
  return tuple(R[c]+(((v,lab[c],z),),)for c,(v,z)in enumerate(zip((p,q,p^q),(x,y,x^y))))
 @lru_cache(maxsize=40000)
 def active(R,todo,basis):
  nonlocal nodes
  nodes+=1
  if nodes>limit:return 'limit'
  if not todo:
   PP=valid(R);vv,ss,nn=possible(PP,E,B,w,U);stat.update(ss);stat['i8-models']+=nn
   return vv
  best=None
  for i in todo:
   O=[]
   for o in opts[i]:
    p,q,lab,x,y=o;bb=basis;good=True
    for z in (x,y):
     v=z&32767
     if red(v,bb):
      if z>>15:good=False;break
      bb=bas(bb+(v,))
    if not good:continue
    RR=insert(R,o)
    if valid(RR)is not None:O.append((RR,bb))
   if not O:stat['no-active']+=1;return 'out'
   if best is None or len(O)<len(best[1]):best=(i,O)
  i,O=best;rest=tuple(j for j in todo if j!=i)
  for RR,bb in O:
   # apply coverage after a few actual active choices, to reject before deep search
   if len(rest) in (4,1):
    PP=valid(RR);vv,ss,nn=possible(PP,E,B,w,U);stat.update(ss);stat['i8-models']+=nn
    if vv=='out':continue
   v=active(RR,rest,bb)
   if v!='out':return v
  return 'out'
 def rec(gg,c,j,RR,groups,basis):
  nonlocal nodes
  nodes+=1
  if nodes>limit:return 'limit'
  if c==3:return active(groups,tuple(range(len(opts))),basis)
  if j==len(gg[c]):
   if valid(groups+(RR,))is None:return 'out'
   return rec(gg,c+1,0,(),groups+(RR,),basis)
  for kk in KMAP:
   bb=basis;good=True;row=[]
   for p,l,x in gg[c][j]:
    if red(x,bb):
     if kk[p-1]:good=False;break
     bb=bas(bb+(x,))
    row.append((p,l,x|(kk[p-1]<<dim)))
   if not good:continue
   R1=RR+(tuple(row),)
   if valid(groups+(R1,))is None:continue
   v=rec(gg,c,j+1,R1,groups,bb)
   if v!='out':return v
  return 'out'
 for j,gg in enumerate(itertools.product(*G)):
  if j>=limit:stat['nodes']+=nodes;return 'limit'
  v=rec(gg,0,0,(),(),())
  if v!='out':stat['nodes']+=nodes;return v
 stat['nodes']+=nodes;return 'out'
if __name__=='__main__':
 out=[];tested=[];ct=Counter();stat=Counter()
 for a,S,Us in map(json.loads,open(BASE/'ref/u8raw.jsonl')):
  S=tuple(S);res=[]
  for U,old in Us:
   v=test(a,S,tuple(U),stat);ct[v]+=1;tested.append((a,S,U,v))
   if v!='out':res.append((U,v))
   print(S,U,v,dict(stat),flush=True,file=sys.stderr)
  out.append((a,S,res));print(S,'remaining U',len(res),'counts',dict(ct),flush=True)
 with open(BASE/'ref/u8joint.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
 with open(BASE/'ref/u8joint-tested.jsonl','w')as f:
  for a in tested:print(json.dumps(a,separators=(',',':')),file=f)
