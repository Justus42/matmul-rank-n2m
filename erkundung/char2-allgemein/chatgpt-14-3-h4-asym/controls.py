from itertools import product,combinations
def span(v):
    S={0}
    for x in v: S|={x^y for y in S}
    return S
def rank(v):
    B={}
    for x in v:
        while x:
            j=x.bit_length()-1
            if j in B:x^=B[j]
            else:B[j]=x;break
    return len(B)
def tensor(p,x,d): return sum(x<<(d*i) for i in range(3) if p>>i&1)
def quotient(x,d):
    return x^d if (x >> (d.bit_length()-1))&1 else x
def test_groups(ori,raw,d,dim):
    W={}
    for i,(p,q) in enumerate(ori):
        x,y=raw[i];x=quotient(x,d) if d else x;y=quotient(y,d) if d else y
        for c,pp,z in [(0,p,x),(1,q,y),(2,p^q,x^y)]:W.setdefault((c,pp),[]).append(z)
    P=[tensor(p,x,dim) for (c,p),v in W.items() for x in span(v)]
    K=P+[tensor(q,quotient(raw[i][0],d) if d else raw[i][0],dim) for i,(p,q) in enumerate(ori)]
    G=[span(v) for v in W.values()]
    return all(not (a&b)-{0} for a,b in combinations(G,2)) and rank(P)==sum(rank(v) for v in W.values()) and rank(K)==rank(P)+len(ori),P,K,G
# Counterprobe 1: generic raw pair quotient, independent direct quotient
# computation versus the proposed saturation obstruction. This is a linear
# algebra unit test, not a purported matrix multiplication profile.
O=[(1,2),(1,4),(2,4),(3,5),(6,7),(4,7)]
raw=[(1,8),(2,16),(4,32)]
count=0;witness=None
for ori in product(O,repeat=3):
    ok0,P,K,G=test_groups(ori,raw,0,6);kr=rank(K)
    for d in range(1,64):
        ok,Q,T,H=test_groups(ori,raw,d,6)
        if not ok or list(map(len,G))!=list(map(len,H)):continue
        count+=1
        assert ok0
        assert not any(rank(K+[tensor(p,d,6)])==kr for p in range(1,8))
        assert not any(x^d in b for a,b in combinations(G,2) for x in a-{0})
        if witness is None:witness=(ori,d,P,K,G)
assert count>0 and witness
ori,d,P,K,G=witness
print('quotient checks',count,'witness',ori,d)
# Independent explicit E with ker(E) of dimension two, factoring through
# a permissible extra line. Wrongly imposing dim ker <= 1 on the formal
# space rejects this example; no claim that E has the special tensor form.
d2=next(x for x in range(1,64) if x!=d)
assert rank([d,d2])==2
ev=[quotient(1<<j,d) for j in range(6)]
# Reduce by both directions in a common vector space.
d2r=quotient(d2,d)
ev=[quotient(x,d2r) for x in ev]
assert rank(ev)==4 and 5-rank(ev)==1
import sys
if '--false' in sys.argv:
    assert 6-rank(ev)<=1,'false formal kernel restriction detected'
# Counterprobe 2: independent ranks under all GL(3,2) frames
r=(rank(P),rank(K));m=0
for a,b,c in product(range(1,8),repeat=3):
    if rank([a,b,c])!=3:continue
    M=lambda x:((a if x&1 else 0)^(b if x&2 else 0)^(c if x&4 else 0))
    oo=[(M(p),M(q)) for p,q in ori]
    v,P1,K1,G1=test_groups(oo,raw,0,6)
    assert v and (rank(P1),rank(K1))==r
    m+=1
assert m==168
print('GL3 independent checks',m)
