# Independent verifier: enumerate all 4096 coefficient tuples.
# Local image by three equations, span over GF(16), no cross products.
from itertools import product
from collections import Counter

def dot(a,b):
    return (a&b).bit_count() & 1

def pm(a,b):
    r=0
    while b:
        if b&1:r^=a
        a<<=1
        if a&16:a^=19
        b>>=1
    return r
assert all(any(pm(i,j)==1 for j in range(1,16)) for i in range(1,16))
Z=2
def ev(a,b):
    return [((a>>j)&1)^pm((b>>j)&1,Z) for j in range(3)]
def rank(rows):
    B={}
    for v in rows:
        v=v[:]
        for j in range(3):
            if not v[j]:continue
            if j not in B:
                s=next(k for k in range(1,16) if pm(k,v[j])==1)
                B[j]=[pm(s,x) for x in v]
                break
            v=[x^pm(v[j],y) for x,y in zip(v,B[j])]
    return len(B)

F=[(a,b,ev(a,b)) for a in range(1,8) for b in range(1,8) if a!=b]
def geometry(r,s,a,b):
    return not (dot(a,r) or dot(b,s) or dot(a,s)^dot(b,r))
def check(tr):
    colors=[(0,0),(1,0),(0,1),(1,1)] if tr else [(0,0),(1,0)]
    ms=list(range(1,8)) if tr else [1,4,5]
    def positions(k,h):
        for a,b,A in F:
            for c,d in colors:
                if all(geometry(k[j]^(c*g),k[j+2]^(d*g),a,b)
                       for j,g in enumerate((1,2))):
                    yield c+2*d+4*h,A
    back=list(positions((0,0,0,0),0))
    # Compare independently computed mask sets, not just totals.
    from local import gen, spans
    tab=gen(colors)
    assert len(tab)==len(set(tab))
    hist=Counter()
    for k in product(range(8),repeat=4):
        front=list(positions(k,1))
        assert bool(front)==(k in tab)
        if not front:continue
        ok=tuple(m for m in ms if rank(
            ([[0,0,1]] if m&3 else [])+
            [A for x,A in back+front if dot(x,m)]
        )==3)
        from_cross=[]
        for m in ms:
            flags=(1<<42) if m&3 else 0
            for h,positions_from_cross in enumerate((tab[(0,)*4],tab[k])):
                for frame,c,d in positions_from_cross:
                    if dot(m,c+2*d+4*h):
                        flags|=1<<frame
            if spans(flags):
                from_cross.append(m)
        assert tuple(from_cross)==ok,(k,from_cross,ok)
        hist[ok]+=1
    expected_raw=3556 if tr else 2774
    expected_by_n={0:900,1:1584,2:108,4:964} if tr else {0:2418,1:162,2:194}
    assert sum(hist.values())==expected_raw and not hist[tuple(ms)]
    assert {k:sum(v for m,v in hist.items() if len(m)==k) for k in sorted({len(m) for m in hist})}==expected_by_n
    print(("Dreier" if tr else "Einzel"),"nichtleere Rohpaare:",sum(hist.values()))
    print("Histogramm der bestandenen Traegerbedingungen:",expected_by_n)
    print("nach U-Test:",sum(v for k,v in hist.items() if 4 in k))
    print("nach allen Traegerbedingungen:",hist[tuple(ms)])
    print("Maskenmuster:",sorted(hist.items()))
    print("Kreuztest und Gleichungstest stimmen fuer alle 4096 Tupel ueberein.")
if __name__=="__main__":
    check(False)
    check(True)

