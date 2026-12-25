from itertools import product
from functools import lru_cache
from trans import TYPES,tn,trip,sx
from dp import direct_masks
@lru_cache(None)
def onemore(P,Q,typ,w):
    a=TYPES[typ]
    G={c:sx(tn(p,a[i]) for i,p in enumerate((P,Q)) if c>>(i+1)&1) for c in range(1,8)}
    # (R,c) for extra coefficient c&1 and label c>>1
    cm=lambda R,c:1<<(6*(R-1)+c-2)
    initL=sum(cm(R,c) for R,c in product(range(1,8),range(2,8)) if trip(G[c],R) is not None)
    initD=sum(1<<c for c in range(1,8) if G[c]==0)
    out=set()
    for P0 in range(1,8):
      roles=set()
      for aj,d in product(range(8),range(1,8)):
        F={c:sx(p for i,p in enumerate((P0,P,Q)) if c>>i&1 and aj>>i&1) for c in range(1,8)}
        L=sum(cm(R,c) for R,c in product(range(1,8),range(2,8)) if F[c] in (0,R,d,R^d))
        D=sum(1<<c for c in range(1,8) if F[c] in (0,d))
        roles.add((L,D))
      states={(initL,initD)}
      for j in range(w):
        nxt={(L&l,D&d) for L,D in states for l,d in roles}
        if nxt==states:break
        states=nxt
      for L,D in states:
        if D:continue
        M=sum(1<<(3*(R-1)+t-1) for R,t in product(range(1,8),range(1,4)) if L&(cm(R,2*t)|cm(R,2*t+1)))
        out.add(M)
    return tuple(sorted(out))
if __name__=='__main__':
    for Q in (1,2):
        print(Q,[len(onemore(1,Q,t,10)) for t in range(5)],flush=True)
