"""Small exact polar audit in the rank-three Qm endpoint."""
from linear import *
import json,sys
def mon(p):
 a,b,c=(p>>i&1 for i in range(3));return a|(b<<1)|(c<<2)|((a*b)<<3)|((a*c)<<4)|((b*c)<<5)
P=basis(sum(eta<<(5*i) for i in range(6) if mon(p)>>i&1) for p in range(1,8) for eta in ker([p],5))
N=ker(P,30)
assert len(P)==26 and len(N)==4
hist={}
for Q in span(N):
 r=rk((Q>>(5*i))&31 for i in range(3,6))
 hist[r]=hist.get(r,0)+1
assert hist=={0:2,2:14}
rows=[json.loads(s) for s in open(sys.argv[1])]
assert len(rows)==34
rest=[x for x in rows if rk(x["R"])<3]
assert len(rest)==2 and all(rk(x["R"])==1 for x in rest)
print("polar ranks",sorted(hist.items()),"rank-one endpoints",[(x["R"],x["d"],x["f"],x["g"]) for x in rest])
