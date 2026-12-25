from itertools import product
from functools import lru_cache
from trans import TYPES,tn,trip,sx
def pmask(p,t):return 1<<(3*(p-1)+t-1)
@lru_cache(None)
def direct_masks(P,Q,typ,w):
    a=TYPES[typ]
    G={t:sx(tn(p,a[i]) for i,p in enumerate((P,Q)) if t>>i&1) for t in (1,2,3)}
    initL=sum(pmask(R,t) for R,t in product(range(1,8),(1,2,3)) if trip(G[t],R) is not None)
    initD=sum(1<<t for t in (1,2,3) if G[t]==0)
    roles=set()
    for aj,d in product(range(4),range(1,8)):
        F={t:sx(p for i,p in enumerate((P,Q)) if t>>i&1 and aj>>i&1) for t in (1,2,3)}
        L=sum(pmask(R,t) for R,t in product(range(1,8),(1,2,3)) if F[t] in (0,R,d,R^d))
        D=sum(1<<t for t in (1,2,3) if F[t] in (0,d))
        roles.add((L,D))
    states={(initL,initD)}
    for j in range(w):
        nxt={(L&l,D&d) for L,D in states for l,d in roles}
        if nxt==states:break
        states=nxt
    return tuple(sorted({L for L,D in states if D==0}))
if __name__=='__main__':
    for Q in (1,2):
        print(Q,[len(direct_masks(1,Q,t,11)) for t in range(5)])
