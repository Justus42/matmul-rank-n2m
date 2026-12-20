from itertools import product
from collections import Counter

F = range(1,8)
dot = lambda a,b: (a & b).bit_count() & 1
line = {n: {p for p in F if dot(n,p)==0} for n in F}
assert all(len(L)==3 for L in line.values())
assert all(sum(p in L and q in L for L in line.values())==1
           for p in F for q in F if p<q)

def rank(rows):
    B = {}
    for u in rows:
        while u:
            i = u.bit_length()-1
            if i not in B:
                B[i] = u
                break
            u ^= B[i]
    return len(B)

# Evaluation of degree d at the seven nonzero binary vectors.
def mons(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]

def ev(p, mon):
    return int(all(not e or (p>>i)&1 for i,e in enumerate(mon)))

def evalrank(d):
    return rank([sum(ev(p,mon)<<i for i,mon in enumerate(mons(d))) for p in F])

assert evalrank(2)==6 and evalrank(3)==7
multiplicities = [m for m in product(range(4), repeat=7) if sum(m)==11]
for m in multiplicities:
    xor = 0
    for n in F:
        if m[n-1] % 2:
            xor ^= n
    assert sum(sum(m[n-1] for n in F if p in line[n])%2 for p in F)==(3 if xor else 7)

# Weak necessary tests only; count distinct labelled m-vectors, not realizations.
# Pstar=0 denotes non-Fano, Pstar=1 a representative Fano point.
for Pstar,rho in [(0,0),(1,0),(1,1),(1,2)]:
    universal, incident = set(),set()
    for m in multiplicities:
        three = [n for n in F if m[n-1]==3]
        used = [n for n in F if m[n-1]]
        covered = set().union(*(line[n] for n in three))
        if len(used)==4:
            assert len(three)==3
            if rank(three)<3:
                continue
            vertices = set().union(*(line[a]&line[b] for a in three for b in three if a<b))
            if Pstar not in vertices or rho!=0:
                continue
        t = {p:sum(m[n-1] for n in F if p in line[n]) for p in F}
        for mask in range(1,128):
            regular = {p for p in F if (mask>>(p-1))&1}
            if (Pstar in regular) or (regular & covered):
                continue
            cap = {p:(4-rho if p==Pstar else 2 if p in regular else 3) for p in F}
            if sum(cap.values())<19 or any(t[p]>2*cap[p] for p in F):
                continue
            universal.add(m)
            # If every support is on its raw line, AF (26) yields d[p]<=t[p].
            if sum((t[p]+1)//2 for p in F)<=19<=sum(min(cap[p],t[p]) for p in F):
                incident.add(m)
    histogram = lambda data: dict(sorted(Counter(sum(x>0 for x in m) for m in data).items()))
    print(Pstar,rho,len(universal),histogram(universal),len(incident),histogram(incident))

for s in range(1,8):
    H=Counter()
    for K in range(1,128):
        if K.bit_count()!=s:
            continue
        S={p for p in F if (K>>(p-1))&1}
        H[sum(not(S & L) for L in line.values())]+=1
    print(s,dict(sorted(H.items())))
