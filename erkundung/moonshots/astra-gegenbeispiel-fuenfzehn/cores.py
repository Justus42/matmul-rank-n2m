"""Frame functionals, exact pair test and final support test."""
from collections import Counter
from itertools import product
from sys import argv
from active import A,F,normal,insert,red,tensor,xor,sums,label
from support import core_orbits
from check import slot,frame_bounds
from local import equations,possible
from register import MASKS,read
from slots import cliques
from extras import POS,LAB


def linked_rank(K,pos,labs):
    # Rank across all frames after killing one color.
    D = []
    for k,pts in zip(K,zip(*pos)):
        d = [set() for _ in range(8)]
        for v in range(1<<len(pos)):
            _,ls = equations(k,pts,labs,v)
            err = set(ls)-{0}
            if len(err)<=1:
                d[next(iter(err),0)].add(v)
        for r in A:
            d[r]|=d[0]
        D.append(d)
    linked = {}
    for t in F:
        n = normal(*t[:2])
        for x,y in product(D[0][t[0]],D[1][t[1]]):
            z = x^y
            if z not in D[2][t[2]] or not any(v in d[0] for v,d in zip((x,y,z),D)):
                continue
            vs = [((n&P[1]).bit_count()%2)*(z>>i&1) for i,P in enumerate(pos)]
            h = sums(*vs[:2])
            insert(linked, sum((v^h[l])<<i for i,(l,v) in enumerate(zip(labs[2:],vs[2:]))))
    return len(linked)


def rank(S):
    # One generator for every basis row modulo transverse rows.
    U,G = [],[]
    for c,pts in enumerate(zip(*POS)):
        rows = [[] for _ in range(8)]
        for v in range(256):
            _,ds = equations((4,0,0)[c],pts,LAB,v)
            err = set(ds)-{0}
            if len(err)<=1:
                rows[next(iter(err),0)].append(v)
        common,X = {},[0]*8
        for r in [0]+sorted(S[c]):
            B = common.copy() if r else common
            for v in rows[r]:
                if insert(B,v):
                    for i in range(8):
                        X[i]^=((v>>i)&1)<<len(G)
                    G.append((c,r))
        U.append(X)
    B = {}
    for t in zip(*U):
        insert(B,xor(t))
    local,pure = [{},{},{}],{}
    for j,(c,r) in enumerate(G):
        v = tensor(r,red(B,1<<j))
        insert(local[c],v)
        insert(pure,v)
    for c in range(3):
        h = sums(*(tensor(POS[i][c],red(B,U[c][i])) for i in range(2)))
        if any(not red(local[c],h[l]) and label((4,0,0)[c],l) for l in (1,2,3)):
            return -1
    V = [tensor(P[1],red(B,z)) for P,z in zip(POS,U[2])]
    h = sums(*V[:2])
    return sum(insert(pure,x^h[l]) for x,l in zip(V[2:],LAB[2:]))


def run(path):
    orbits = core_orbits()
    print('single',max([0]+[v for K,R,S,pool in MASKS for c,p in product(range(3),A)
                           for v in slot(K,R,S,pool,c,p)]))
    C = Counter()
    for m,u,n,K,pos,labs,gain,bad in read(path):
        if m!=15:
            continue
        if n==5 and u==2:
            assert frame_bounds(K,pos,labs)[:2]==(0,0)
            C['five']+=1
        if n!=6:
            continue
        # s=1 is only possible with the nine-frame support.
        if max((19-x+3*g)//2 for x,g in zip(gain,bad))<=10:
            assert linked_rank(K,pos,labs)<3
        for T in cliques(K,pos,labs):
            C['pair'+str(len(T))]+=1
            assert len(T)<4
            if any(bad):
                c = bad.index(1)
                if sum(bad)>1 or any(i!=c for i,p in T):
                    continue
                if not possible(K[c],tuple(P[c] for P in pos),labs,tuple(p for i,p in T)):
                    continue
            assert T==((1,4),(2,4)) and K==(4,0,0) and labs==LAB
            assert pos in (POS,tuple((a,c,b) for a,b,c in POS))
            assert linked_rank(K,pos,labs)==0
            C['pair-final']+=1
    for t in orbits[12]:
        S = [set(v) for v in zip(*t)]
        for i in (1,2):
            S[i].add(4)
        r = rank(S)
        assert r<6
        C['twelve:'+str(r)]+=1
    print('supports',sorted(C.items()))


if __name__=='__main__':
    run(argv[1])
