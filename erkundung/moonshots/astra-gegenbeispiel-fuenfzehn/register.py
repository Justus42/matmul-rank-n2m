"""Refine the scan and retain full GL representatives with color budgets."""
from collections import Counter
from functools import lru_cache
from itertools import product, permutations
from sys import argv
from active import A, GL, insert, red, tensor, sums, representatives
from two import cases
from local import missing, possible


MASKS = list(representatives(0)) + list(representatives(1)) + list(cases())


def read(path):
    with open(path) as src:
        for line in src:
            m,u,n,i,y,*r = map(int,line.split())
            K,R,S,pool = MASKS[i]
            pos,labs = zip((R,1),(S,2),*(k for j,k in enumerate(pool) if y>>j&1))
            assert len(pos)==n+2
            yield m,u,n,K,pos,labs,r[:3],r[3:]


@lru_cache(None)
def affine(pts,labs,shift):
    # Relaxed affine block test. Dropping kernel equations only enlarges the set.
    B = {}
    for p in A:
        insert(B,tensor(p,p^shift))
    if shift==0:
        assert len(B)==6
    groups = [{red(B,tensor(p,x)) for x in range(16 if shift==8 else 8)}
              for p in pts]
    values = set()
    for a,b in product(*groups[:2]):
        h = sums(a,b)
        if all(h[l] in g for g,l in zip(groups,labs)):
            values.update(l for l in (1,2,3) if h[l])
    return values


def relations(rows):
    counts = Counter()
    for m,u,n,K,pos,labs,gain,bad in rows:
        if m!=15:
            continue
        for c in range(3):
            lo = [(19-x+3*max(d,2*(j==c)))//2 for j,(x,d) in enumerate(zip(gain,bad))]
            if sum(lo)>27:
                continue
            assert u==0 and bad[c] and lo[c]==12 and sum(lo)>=26
            assert sum(lo)-lo[c]+(19-gain[c]+9)//2>27
            pts = tuple(P[c] for P in pos)
            miss = missing(K[c],pts,labs)
            assert miss
            types = [t for t in range(9) if miss <= affine(pts,labs,t)]
            assert types==[0], (pts,labs,types)
            counts[n]+=1
    print('affine: only zero shift',sorted(counts.items()),flush=True)


@lru_cache(None)
def single(k,pts,labs):
    return any(possible(k,pts,labs,(r,)) for r in A)


def budgets(m,n,K,pos,labs,gain,bad):
    for d in product(*(range(x,5) for x in bad)):
        lo = [(m+4-x+3*g)//2 for x,g in zip(gain,d)]
        t = 2*m-3-sum(lo)
        if t<0:
            continue
        if any(g==1 and bad[c] and not single(K[c],tuple(P[c] for P in pos),labs)
               for c,g in enumerate(d)):
            continue
        for a in range(t+1):
            for b in range(t+1-a):
                beta = tuple(x+y for x,y in zip(lo,(a,b,t-a-b)))
                if n==6:
                    # No slots. L_j intersect L_k in dimension d_i.
                    ell = [m-3-x for x in beta]
                    if any(d[(c+1)%3]+d[(c+2)%3]>ell[c] for c in range(3)):
                        continue
                yield beta,d


PERM = list(permutations(range(3)))
LABEL = [(0,*p,4) for p in permutations((1,2,3))]


def canonical(K,pos,labs,beta,d):
    # Color descriptor first, then sorted (label, frame). All references forgotten.
    choices = [(tuple((beta[c],d[c],h[K[c]]) for c in p),p,h) for p in PERM for h in LABEL]
    best = min(t[0] for t in choices)
    pool = []
    for key,p,h in choices:
        if key!=best:
            continue
        seq = [(h[l]*512,P[p[0]],P[p[1]],P[p[2]]) for l,P in zip(labs,pos)]
        pool.append(min(tuple(sorted(l+64*g[a]+8*g[b]+g[c] for l,a,b,c in seq)) for g in GL))
    return best,min(pool)


def write_register(rows,path):
    raw = Counter()
    reps = set()
    for m,u,n,K,pos,labs,gain,bad in rows:
        if n<6:
            continue
        for beta,d in budgets(m,n,K,pos,labs,gain,bad):
            raw[m,u,n]+=1
            reps.add((m,u,n,*canonical(K,pos,labs,beta,d)))
    counts = Counter()
    with open(path,'w') as dst:
        print('m u n beta gap K active',file=dst)
        for m,u,n,colors,keys in sorted(reps):
            counts[m,u,n]+=1
            cols = [','.join(map(str,v)) for v in zip(*colors)]
            active = ','.join(f'{v//512}:{v//64%8}{v//8%8}{v%8}' for v in keys)
            print(m,u,n,*cols,active,file=dst)
    print('budgets / orbits',[(k,v,counts[k]) for k,v in sorted(raw.items())],flush=True)


if __name__=='__main__':
    data = list(read(argv[1]))
    print('scan',sorted(Counter(row[:3] for row in data).items()))
    relations(data)
    write_register(data,argv[2])
