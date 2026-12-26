import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from length10 import *
import length as old
# Actual equal-point direct orbit formerly passing the image model.
for l in open(BASE/'input/final-u0-1.jsonl'):
 nm,i,a,R=json.loads(l);P,Q,e,B,w,ts,n,C=ckrow(a,0)
 if sum(B)!=sum(w):continue
 for row in R:
  k,S,model=row[0][:3]
  if k or len(S)!=7:continue
  S=tuple(S);D=((1,2,3),);h=5;t=tuple(rank(z)for z in ts);rb=tuple(rbar(P,Q,e,ts,c)for c in range(3));ls=tuple(labels(P,Q,e,S,c)for c in range(3));G=[options(ls[c],scale(C[c],D,c),h,B[c]-w[c],B[c],k,rb[c],c==2)for c in range(3)]
  for gg in itertools.product(*G):
   state=seed(gg,h);V0=lambda Z:old.info(Z,h,k,B,w,t,rb);V1=lambda Z:info(Z,h,k,B,w,t,rb)
   if V1(state)is None:continue
   counts0=[];counts1=[]
   for j in S:
    l,b,lab=keys(e)[j];p,q=l[:2];v=keytw(e,C,n,j);vx=lift(conv(v,n,D,0,2),2,h);vy=lift(conv(v,n,D,1,2),2,h)
    opts=tuple(insert(state,p,q,lab,tn(p,nu,h)^vx,tn(q,nu,h)^vy,h)for nu in range(32));counts0.append(sum(V0(Z)is not None for Z in opts));counts1.append(sum(V1(Z)is not None for Z in opts))
   if all(counts0) and not all(counts1):
    print('actual local graph',i,list(S),'old active capacities',counts0,'with color map',counts1)
    with open(BASE/'ref/map-control.json','w')as f:json.dump((nm,i,a,S,gg,counts0,counts1),f,separators=(',',':'))
    sys.exit(0)
raise AssertionError('no diagnostic')
