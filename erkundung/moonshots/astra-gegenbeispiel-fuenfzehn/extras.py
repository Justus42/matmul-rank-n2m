"""Project past the nine-frame support; keep six binary right coordinates."""
from collections import Counter
from itertools import combinations
from functools import lru_cache
from active import A, F, insert, red

POS = ((0,1,1),(0,2,2),(1,4,5),(5,4,1),(2,4,6),(6,4,2),(3,4,7),(7,4,3))
LAB = (1,2,1,1,2,2,3,3)


@lru_cache(None)
def tens(p, x):
    return sum(x << (6*j) for j in range(3) if p >> j & 1)


def projected(terms):
    pure = [{}, {}, {}]
    span = {}
    for P, X in terms:
        for c in range(3):
            v = tens(P[c], X[c])
            insert(pure[c], v)
            insert(span, v)
    for P, X in terms[:3]:
        insert(span, tens(P[1], X[0]))
    if len(span)<12:
        return len(span)
    # Rows of a homogeneous system with the six cross images attached.
    B = {}
    for j, P in enumerate(POS):
        flags = sum(1 << (i-2) for i in range(2,8)
                    if i==j or (j<2 and LAB[i]>>j&1))
        for b in (0,1):
            for d in range(6):
                x = 1 << d
                col = 0
                for c in (b,2):
                    v = red(pure[c], tens(P[c],x))
                    for i in range(6):
                        if flags>>i&1:
                            col ^= v << (18*(6*c+i))
                out = [tens(P[1],x) if flags>>i&1 else 0 for i in range(6)]
                while col:
                    k = col.bit_length()
                    if k not in B:
                        B[k] = col,out
                        break
                    a,t = B[k]
                    col ^= a
                    out = [v^w for v,w in zip(out,t)]
                else:
                    for v in out:
                        insert(span,v)
    return len(span)


def test():
    C = Counter()
    for c in range(3):
        for p in A:
            for frames in combinations([P for P in F if P[c]==p],3):
                terms = []
                for i, P in enumerate(frames):
                    a,b = (1,2,3)[i],4<<i
                    X = [0]*3
                    X[c], X[(c+1)%3], X[(c+2)%3] = a,b,a^b
                    terms.append((P,X))
                for w in range(32):
                    C[c,projected(terms+[((0,4,0),(0,32,0)),((0,0,4),(0,0,32^w))])]+=1
    assert max(r for c,r in C) < 18
    print("extras", sorted(C.items()),flush=True)
if __name__=='__main__':
    test()
