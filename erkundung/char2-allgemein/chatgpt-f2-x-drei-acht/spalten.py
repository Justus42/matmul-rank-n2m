"""Common scalar column/SP test at the three Opus support budgets, no right factors."""
from core import *
from pilot import load_support
from itertools import combinations_with_replacement
from collections import Counter
FR=[(p,q) for p in range(1,8) for q in range(1,8) if p!=q]
def groups(ts):
    return [(c,P,sum(1<<i for i,(p,q) in enumerate(ts) if (p,q,p^q)[c]==P))for c in range(3)for P in range(1,8)]
def opts(G,M,T):
    # one group word per support group, at most one extra local dimension.
    B=[tuple(g&M for c,P,g in G if c==cc and g&M)for cc in range(3)]
    cost=sum(map(len,B))
    if T==cost:yield tuple(B);return
    if T!=cost+1:return
    for c,P,g in G:
        old=g&M
        # Representatives modulo old word, all possible nonunit subspaces.
        x=g
        while x:
            y=x^old
            if (not old or x<y) and x.bit_count()>=2 and (not old or y.bit_count()>=2):
                out=B.copy();out[c]=(*out[c],x);yield tuple(out)
            x=(x-1)&g
def k4(ts,B):
    # same as Opus, independent small formal tensor rank.
    k=len(ts);w=2*k
    K=basis((*B[0],*(v<<k for v in B[1]),*(v|(v<<k)for v in B[2])))
    # after quotient by right relations, directly test corrected cross classes.
    Kt=basis(tensor(p,v,w)for p in (1,2,4)for v in K)
    pure=[]
    for i,(p,q) in enumerate(ts):
        a,b=1<<i,1<<(i+k)
        pure.extend((tensor(p,a,w),tensor(q,b,w),tensor(p^q,a^b,w)))
        if not rem(a,K) or not rem(b,K) or not rem(a^b,K):return False
    r=rank((*Kt,*pure))
    return rank((*Kt,*pure,*(tensor(q,1<<i,w)for i,(p,q) in enumerate(ts))))==r+k
def feasible(ts,B,M,k4on=True,SPon=True,stats=None,explicit=False):
    k=len(ts)
    V=inter(B[1],B[2],k)
    if span(inter(V,B[0],k))!={0,M}:return None
    if len(V)<2:return None
    if stats is not None:stats["intersection"]+=1
    # only one v needed; v' restrictions inside W suffice; lambda accounts for group sums.
    lamrows=basis((*B[0],*B[1],*B[2]))
    for n in range(1,8):
        inside=sum(1<<i for i,(p,q) in enumerate(ts) if not dot(n,p))
        I=basis(v&inside for v in B[0])
        outside=[p for p in range(1,8) if dot(n,p)]
        masks=[sum(1<<i for i,(p,q) in enumerate(ts) if p==P)for P in outside]
        for v in sorted(span(V)):
            if v in (0,M) or rem(v&inside,I):continue
            if stats is not None:stats["column"]+=1
            if SPon:
                # system lambda annihilator and four outside groups.
                rows=[*lamrows,*(v&m|(1<<k)for m in masks)]
                ok=rank(rows)==rank(x&((1<<k)-1)for x in rows)
                if explicit:
                    brute=any(all(dot(lam,v&m) for m in masks)for lam in span(null(lamrows,k)))
                    assert ok==brute
                if not ok:continue
                if stats is not None:stats["SP"]+=1
            if k4on and not k4(ts,B):return None
            return n,v
    return None

def main():
    supports=load_support()
    for kap,j in ((10,11),(11,12),(11,13)):
        T=2*kap-j+1;H=Counter();wit=None
        for src,co,de,cc in supports:
            if len(src)>kap or co>T:continue
            M=(1<<len(src))-1
            H['supports']+=1
            for xx in combinations_with_replacement(FR,kap-len(src)):
                ts=tuple((*src,*xx));G=groups(ts)
                for B in opts(G,M,T):
                    H['codes']+=1
                    # budget and group code test, exact raw K4 and SP.
                    r=feasible(ts,B,M,stats=H,explicit=True)
                    if r:
                        H['pass']+=1
                        if wit is None:wit=(ts,B,M,r)
                    # no-SP counterprobe kept on a single structurally legal code.
                    if wit is None and H['noSP']<3:
                        rr=feasible(ts,B,M,SPon=False)
                        if rr:
                            H['noSP']+=1
                            if H['noSP']==1: print('FALSIFIED noSP',kap,j,ts,B,M,rr,flush=True)
        print('ROW',kap,j,'Tot',T,sorted(H.items()),'witness',wit,flush=True)
if __name__=='__main__':main()
