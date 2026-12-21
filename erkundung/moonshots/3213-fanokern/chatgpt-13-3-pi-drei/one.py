from itertools import combinations
from collections import Counter

def span(vv):
    s={0}
    for v in vv: s|={x^v for x in s}
    return frozenset(s)
def parity(x): return x.bit_count()&1
def path(a,b):
    p,q=a&7,a>>3
    x,y=b&1,b>>1
    return (p*x)^((q*y)<<3)^(((p^q)*(x^y))<<6)
def typ(a):
    p,q=a&7,a>>3
    return int(bool(p and q and p!=q))
pure={p<<(3*c) for c in range(3) for p in range(1,8)}
rankone=[(a,b,path(a,b)) for a in range(1,64) for b in range(1,4)]
yz=[(p*(b&1)) | ((p*(b>>1))<<3) for p in range(1,8) for b in range(1,4)]
spaces=set()
for basis in combinations(yz,6):
    if len(span(basis))!=64: continue
    aa=[next(a for a in range(1,64) if sum(parity(a&v)<<i for i,v in enumerate(basis))==1<<k) for k in range(6)]
    V=span(path(a,2 if not(v>>3) else 1 if not(v&7) else 3) for a,v in zip(aa,basis))
    assert len(V)==8
    spaces.add(V)
print('ideal width-1 spaces',len(spaces))
hist=Counter()
for V in spaces:
    bspace=span(V&pure)
    hist[(len(bspace).bit_length()-1,sum(1 for a,b,v in rankone if v in V and v not in bspace),sum(1 for a,b,v in rankone if typ(a) and v in V and v not in bspace))]+=1
print('pure rank, active capacity, active omega capacity, frequency')
for k,n in sorted(hist.items()): print(*k,n)
def subspaces(v):
    return {span(x) for k in range(4) for x in combinations(sorted(v&pure),k)}
print('Detailed cuts: dim Bbar, cap (all, omega, Y), Vbar/Bbar models')
hh=Counter(); fits=Counter()
for V in spaces:
    for B in subspaces(V):
        all_=om=0
        for a,b,v in rankone:
            if v in V and v not in B:
                all_+=1; om+=typ(a)
        # A fixed A and nonzero class may have duplicate right b.
        af={(a,frozenset(v^q for q in B)) for a,b,v in rankone if v in V and v not in B}
        ac=len(af); oc=sum(typ(a) for a,b in af); yc=ac-oc
        hh[(len(B).bit_length()-1,ac,oc,yc)]+=1
        if ac>=9 and oc>=3: fits[len(B).bit_length()-1]+=1
for k,n in sorted(hh.items()): print(*k,n)
print('at least 9 active, 3 omega',sorted(fits.items()))
edges=Counter()
for V in spaces:
    if sum(typ(a) for a,b,v in rankone if v in V)!=3: continue
    ds=[len([p for p in range(1,8) if p<<(3*c) in V]).bit_length() for c in range(3)]
    H=[(a,b,v) for a,b,v in rankone if v in V and typ(a)]
    edges[(tuple(ds),len(span(v for a,b,v in H)), len(span(a for a,b,v in H)),tuple(sorted(b for a,b,v in H)))]+=1
print('omega support'); [print(*k,n) for k,n in sorted(edges.items())]
from itertools import product
for V in spaces:
    for p in range(1,8):
        for x,y,z in product(range(2),repeat=3):
            a=p*x; b=(p*y)<<3; c=(p*z)<<6
            assert not ({a^b,a^c,b^c}<=V and 0 not in {a^b,a^c,b^c})
print('no optimal width-1 space contains a nonzero Y triple')
