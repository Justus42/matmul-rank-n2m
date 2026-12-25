import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from eq import *
n=0;C=collections.Counter();tests=collections.Counter()
for l in open('input/bin.jsonl'):
 Q,e,b,w,ts,t,m,cap,col=json.loads(l)
 if e.count(2)!=1:continue
 assert (Q,e,b,ts,t,cap,col)==(2,[1,2,0],[10,6,8],[[0],[1,2],[0]],[0,2,0],8,0)
 assert w in ([9,6,8],[10,6,8])
 kk=keys(e);mm=int(m,16)
 sel=[x for i,x in enumerate(kk) if mm>>i&1]
 assert len(sel)==8 and len({x[0] for x in sel})==8
 # no foreign label in color2 => fewer than 5 active keys
 nonforeign=[x for x in sel if not x[2][2] or x[0][2]==1]
 tests[len(nonforeign)]+=1
 assert len(nonforeign)<5
 foreign={x[0][2] for x in sel if x[2][2] and x[0][2]!=1}
 assert len(foreign)==1
 C[tuple(w)]+=1;n+=1
assert n==8
print('part1',dict(sorted(C.items())),'nonforeign cap',dict(tests))
# Affine lift: every list of seven binary two-bit differences satisfying the tensor equation is affine.
aff=set()
for k0,a,b,c in itertools.product(range(4),repeat=4):
 aff.add(tuple(k0^(a if R&1 else 0)^(b if R&2 else 0)^(c if R&4 else 0) for R in range(1,8)))
sol=set()
for s in itertools.product(range(4),repeat=7):
 z=0
 for R,k in enumerate(s,1):z^=tn(R,k)
 if z==0:sol.add(s)
assert aff==sol and len(sol)==256
# Carrier rank and five-pure rank, all 256 affine lift assignments.
# 5 bits represent A⊗alpha plus K.
hist=collections.Counter()
for s in sol:
 rights=[R|(k<<3) for R,k in enumerate(s,1)]
 vv=[tn(R,r,5) for R,r in enumerate(rights,1)]
 assert rank(vv)==6 # unique full Fano relation
 assert rank(rights)<=4
 assert rank(vv[2:])==5
 hist[rank(rights),rank(rights[2:])]+=1
print('affine carrier',len(sol),'ranks',dict(sorted(hist.items())))
