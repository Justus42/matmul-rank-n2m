from itertools import product, permutations, combinations
from explore import rank,tn,sx,run,cases,trip
from keil import delta_models, gamma_models
import sys
PTS=range(1,8)
LINES=sorted({tuple(sorted((p,q,p^q))) for p,q in combinations(PTS,2)})
def span(vs):
    s={0}
    for v in vs:s|={x^v for x in s}
    return s
SUB=[{0},{0,1},{0,2},{0,3},{0,1,2,3}]
def key_cap(P,Q,special,reg=None):
    if reg is None:
        reg={p:{0}|({1} if p==P else set())|({2} if p==Q else set())|({3} if (P==Q and p==P) or (P!=Q and p==P^Q) else set()) for p in (1,2,3)}
    cap=0
    for p,q,r in permutations((1,2,3)):
        labels=[a|(b<<2) for a,b in product(special[p],reg[q]) if a^b in reg[r]]
        cap+=rank(labels)
    return cap
def labels(drop=False):
    for P,Q in [(1,1),(1,2)]:
        cnt=0;m=0;wit=None
        for Ls in product(SUB,repeat=3):
            if 1 not in Ls[P-1] or 2 not in Ls[Q-1]:continue
            if not drop and any(len(a&b)>2 for a,b in combinations(Ls,2)):continue
            cnt+=1;cap=key_cap(P,Q,dict(zip((1,2,3),Ls)))
            if cap>m:m=cap;wit=Ls
        if not drop:assert m<=(4 if P==Q else 8)
        print('inner label capacities',P,Q,cnt,m)
        if drop and P!=Q:
            assert m>8
            return m
def gluing():
    # For each missing pencil, compare all scalar compatible assignments
    # to the eight scalar linear maps on A. Works coordinatewise for X.
    n=0
    for p in PTS:
        ls=[L for L in LINES if p not in L];assert len(ls)==4
        found=[]
        for vals in product(range(4),repeat=4):
            arr={}
            works=True
            for L,v in zip(ls,vals):
                x,y=v&1,(v>>1)&1
                for q,w in zip(L,(x,y,x^y)):
                    if q in arr and arr[q]!=w:works=False
                    arr[q]=w
            if works:found.append(tuple(arr[q] for q in PTS if q!=p))
        expected=[tuple((f&q).bit_count()%2 for q in PTS if q!=p) for f in range(8)]
        assert set(found)==set(expected);n+=len(found)
    rmax=0
    for cols in product(range(3),repeat=7):
        rmax=max(rmax,sum(len({cols[p-1] for p in L})==3 for L in LINES))
    assert rmax==4
    print('four-line glue:',n,'scalar maps; 3^7 Fano colourings, max rainbow',rmax)
    for k in (12,13,14):
        b=k-9
        g=sum((7+(1<<j)-1)//(1<<j) for j in range(b))
        assert g>k
        print('relation price: length',k,'dimension >=',b,'Griesmer',g)
def full_projected():
    for n,a,b,d in cases:
        for P,Q in [(1,1),(1,2)]:
            k,oms=run(P,Q,a,b,d)
            assert k==0
            for p,q,t0,t1,av in oms:
                z=tn(q,av[0],d)
                zz=sx(tn(r,abc[0],d) for i,(r,abc) in enumerate(((P,a),(Q,b))) if t1>>i&1)
                assert z==zz
    print('all-inner contraction: 22 gamma/point models, all corrected crosses zero')
def delta():
    # Independently normalize every pair in F2^4 relative to the gamma span.
    for gdim in (1,2):
        got=set(delta_models(gdim));expected=set()
        gm=list(1<<i for i in range(gdim))
        for d1,d2 in product(range(16),repeat=2):
            B=gm.copy()
            norm=[]
            for d in (d1,d2):
                v=span(B)
                if d not in v:B.append(d);norm.append(1<<(len(B)-1))
                else:
                    a=next(a for a in range(1<<len(B)) if sx(x for i,x in enumerate(B) if a>>i&1)==d)
                    norm.append(a)
            expected.add(tuple(norm))
        assert got==expected
        print('delta canonical pair orbits',gdim,len(got))
def controls():
    m=labels(True)
    print('NEG1 no common-label collision injection: max',m,'> 8')
    # Non-direct inner right spaces: a common v can then belong to all pair sums.
    a=b=c={0,1}
    v=1
    assert all(v in {x^y for x in U for y in V} for U,V in combinations((a,b,c),2))
    print('NEG2 drop inner right directness: 3 defective groups no longer contradict pair sums')
    k,oms=run(1,2,(1,2,3),(1,2,3),2)
    raw=rank(tn(q,av[0],2) for p,q,t0,t1,av in oms)
    assert raw>0 and k==0
    print('NEG3 uncorrected all-inner cross rank',raw,'labelzero rank',k)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='--falsified':
        m=labels(True);assert m<=8,'deliberately false inner-label price detected'
    elif len(sys.argv)>1: controls()
    else:labels();gluing();full_projected();delta();print('structural checks passed')
