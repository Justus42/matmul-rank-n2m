# Reuse primitive functions from exact source without running checks.
from pathlib import Path
src=Path(__file__).with_name('check.py').read_text()
exec(src[:src.index('for k in (1,2,3):cheap(k)')])
from functools import lru_cache
from itertools import permutations
frames=list(permutations((1,2,3)))
@lru_cache(None)
def subspaces(n):
    S={frozenset({0})}
    for v in range(1,1<<n):S|={s|frozenset(x^v for x in s) for s in list(S)}
    return S
def pilot(t,cheapR=0):
    # native z0 at color0 P. If cheapR=0, c1 P,Q arbitrary. Else c1 has special at cheapR, arbitrary native at cheapR.
    if cheapR==0:
        ns=[(0,1),(1,1),(1,2)];special_at=(0,0,3)
    else:
        ns=[(0,1),(1,cheapR)];special_at=(0,cheapR,3)
    n=len(ns)
    items=[]
    for f,ps in enumerate(frames):
        b=[]
        for c,p in enumerate(ps):
            if special_at[c] and p!=special_at[c]:b.append(1<<(n+c))
            elif (c,p) in ns:b.append(1<<ns.index((c,p)))
            else:b.append(0)
        for c,d in combinations(range(3),2):
            if b[c] and b[d]:items.append((f,ps,b[c]^b[d]))
        items.append((f,ps,0))
    width=1<<t; bm=width-1
    mr=(1<<(width*len(items)))-1
    tests=[]
    # all arbitrary reps nonpure at own slot; z0 transverse means it cannot be in c0 pure sum; for cheapR also Kt.
    for j,(c,p) in enumerate(ns):
        for v in (range(4) if j==0 and cheapR else (0,)):
            for b in range(width):tests.append((c,p,1<<j,v,b))
    if cheapR:
        for p,v,b in product((1,2,3),(1,2,3),range(width)):tests.append((0,p,0,v,b))
    S={(mr,(0,)*bm,(0,)*bm,0,0,0)};steps=0
    for c in range(3):
        for p in (1,2,3):
            special=p==special_at[c]
            kbit=1<<(t+n) if special else 0
            choices=set()
            for ker in subspaces(t+n+int(special)):
                if special and kbit in ker:continue
                def nz(x):return x not in ker
                M=0
                for j,(_,ps,lab) in enumerate(items):
                    val=((lab&((1<<n)-1))<<t)^(kbit if special and lab>>(n+c)&1 else 0)
                    for b in range(width):
                        if ps[c]==p or not nz(val^b):M|=1<<(width*j+b)
                nn=sum(1<<b for b in range(width) if c and nz((1<<t)^b))
                l=[int(nz(b)) for b in range(1,width)]
                sp=tuple(l);cs=tuple((1<<c)*v for v in l)
                g=sum(1<<(b-1) for b in range(1,width) if nz(b) and (not special or nz(b^kbit)))
                zw=0
                for index,(c0,p0,z,v,b) in enumerate(tests):
                    if (c,p)==(c0,p0):continue
                    local=b^(z<<t)
                    if special and c in (1,2) and v>>(c-1)&1:local^=kbit
                    if nz(local):zw|=1<<index
                choices.add((M,sp,cs,g,nn,zw))
            steps+=len(S)*len(choices)
            S={(a&b,tuple(min(3,i+j) for i,j in zip(s,u)),tuple(x|y for x,y in zip(cs,ds)),g|h,q|r,z|w) for a,s,cs,g,q,z in S for b,u,ds,h,r,w in choices}
    caps=[]
    for M,ss,cs,g,nn,zw in S:
        if zw!=(1<<len(tests))-1:continue
        if not (all(x==3 for x in ss) and all(x.bit_count()>=2 for x in cs)):continue
        if g!=(1<<bm)-1 or nn!=(1<<width)-1:continue
        ca=[0]*6;null=[0]*6
        for j,(f,ps,lab) in enumerate(items):
            bits=(M>>(width*j))&((1<<width)-1)
            if lab:ca[f]+=bool(bits)
            else:null[f]=rank(b for b in range(1,width) if bits>>b&1)
        caps.append(sum(min(2,z)+v for z,v in zip(ca,null)))
    assert max(caps)+(12 if t==0 else 11)<17
    print('ND relaxation t',t,'cheapR',cheapR,'inner',max(caps),'outer bound',12 if t==0 else 11,'total',max(caps)+(12 if t==0 else 11),'states',len(S),'steps',steps)
for t in (0,1):
    for r in (0,1,2,3):pilot(t,r)
