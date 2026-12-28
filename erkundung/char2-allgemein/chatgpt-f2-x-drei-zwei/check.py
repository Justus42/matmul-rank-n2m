from itertools import product,combinations
from collections import Counter
def rank(vs):
    b={}
    for v in vs:
        while v:
            p=v.bit_length()-1
            if p in b:v^=b[p]
            else:b[p]=v;break
    return len(b)
def ten(p,w,k):return sum(w<<(i*k) for i in range(3) if p>>i&1)
def cheap(k,repeat=False):
    stats=Counter();examples={}
    for a,b,c,d in product(range(1<<k),repeat=4):
        w=[0]+[d^(a if R&1 else 0)^(b if R&2 else 0)^(c if R&4 else 0) for R in range(1,8)]
        assert not __import__('functools').reduce(int.__xor__,(ten(R,w[R],k) for R in range(1,8)),0)
        for P,Q in combinations(range(1,8),2):
            if not(w[P] and w[Q]):continue
            pure=[w[R] for R in range(1,8) if R not in (P,Q) and w[R]]
            if not repeat and len(pure)!=len(set(pure)):continue
            allT=[ten(R,w[R],k) for R in range(1,8)]
            d0=rank(allT);sp=rank(w)
            # P,Q nonpure: neither in span of all pure tensors
            pu=[ten(R,w[R],k) for R in range(1,8) if R not in (P,Q)]
            if rank(pu+[allT[P-1]])==rank(pu) or rank(pu+[allT[Q-1]])==rank(pu):continue
            stats[(d0,sp)]+=1; examples.setdefault((d0,sp),(P,Q,tuple(w[1:])))
    print('cheap',k,'repeat_allowed',repeat,'stats',sorted(stats.items()))
    print('examples',sorted(examples.items()))
    return stats
for k in (1,2,3):cheap(k)
cheap(1,True)
def span(vs):
    s={0}
    for v in vs:
        s|={x^v for x in s}
    return s
def locus_stats(k):
    stats=Counter();examples={}
    for a,b,c,d in product(range(1<<k),repeat=4):
        w=[0]+[d^(a if R&1 else 0)^(b if R&2 else 0)^(c if R&4 else 0) for R in range(1,8)]
        for P,Q in combinations(range(1,8),2):
            if not(w[P] and w[Q]):continue
            pure=[w[R] for R in range(1,8) if R not in (P,Q) and w[R]]
            if len(pure)!=len(set(pure)):continue
            pu=span(ten(R,w[R],k) for R in range(1,8) if R not in (P,Q))
            t=ten(P,w[P],k)
            if t in pu or ten(Q,w[Q],k) in pu:continue
            loc=tuple(R for R in range(1,8) if any((ten(R,r,k)^t) in pu for r in range(1,1<<k)))
            key=(rank(w),rank(pu|{t}),loc==tuple(sorted((P,Q))))
            stats[key]+=1;examples.setdefault(key,(P,Q,loc,tuple(w[1:])))
    print('minimal local locus',k,sorted(stats.items()))
    if any(not x[2] for x in stats):print('additional loci',[(x,v) for x,v in examples.items() if not x[2]])
locus_stats(2)
from functools import lru_cache
@lru_cache(None)
def subspaces(n):
    return {frozenset(s) for s in _subspaces(n)}
def _subspaces(n):
    S={frozenset({0})}
    for v in range(1,1<<n):
        S|={s|frozenset(x^v for x in s) for s in list(S)}
    return S
from itertools import permutations
frames=list(permutations((1,2,3)))
def twist(pi,t,mode="full",indep=True,kt=True,onecolor=False,n_override=None):
    # full: all natives transverse; weak: fixed loci, rank constraint per native.
    # extra: nontransverse native has enlarged locus; special k0 at missing point.
    extra=mode=="extra"
    n=(pi-1)-int(extra) if n_override is None else n_override # count of independent formal native lifts, not necessarily transverse
    special_at=(2,3,3) if extra else (0,3,3)
    # c0 extra label at P=1 and R=3 (pi=3) or at P=1 and Q=2 (pi=2).
    # In pi=3 other singleton at Q=2. In pi=2 there is no singleton.
    # Native bits 0..n-1, special bits n+c.
    items=[]
    for f,ps in enumerate(frames):
        b=[]
        for c,p in enumerate(ps):
            if special_at[c] and p!=special_at[c]:b.append(1<<(n+c))
            elif c==0 and n and ((extra and p==2) or (not extra and p<=n)):b.append(1<<(0 if extra else p-1))
            else:b.append(0)
        for c,d in combinations(range(3),2):
            if b[c] and b[d]:items.append((f,ps,b[c]^b[d]))
        items.append((f,ps,0))
    width=1<<t; bm=width-1
    mr=(1<<(width*len(items)))-1
    trans_len=((1<<n)-1)*width
    
    tests=[]
    # z=0 with nonzero combinations of k1,k2; cannot lie in c0 pure slot.
    if kt:
        for ps in (1,2,3):
            for v in (1,2,3):
                for b in range(width):tests.append((ps,0,v,b))
    # native+T cannot be in its own pure slot, even v=0 (nonpure).
    for j in range(n):
        for v in (range(4) if kt else (0,)):
            for b in range(width):tests.append((2 if extra else j+1,1<<j,v,b))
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
                    val=((lab&((1<<n)-1))<<t) ^ (kbit if special and lab>>(n+c)&1 else 0)
                    for b in range(width):
                        if ps[c]==p or not nz(val^b):M|=1<<(width*j+b)
                nn=sum(1<<((z-1)*width+b) for z in range(1,1<<n) for b in range(width) if c and nz((z<<t)^b))
                l=[int(nz(b)) for b in range(1,width)]
                sp=tuple(l)
                cs=tuple((1<<c)*v for v in l)
                g=sum(1<<(b-1) for b in range(1,width) if nz(b) and (not special or nz(b^kbit)))
                # native l must not have a representative in its own pure slot.
                # If z_l + H is supported entirely in the pure slot (0,p_l), the label is pure.
                zw=0
                for index,(ps,z,v,b) in enumerate(tests):
                    if (c,p)==(0,ps):continue
                    local=b^(z<<t)
                    if special and c in (1,2) and v>>(c-1)&1:local^=kbit
                    if nz(local):zw|=1<<index
                choices.add((M,sp,cs,g,nn,zw))
            steps+=len(S)*len(choices)
            S={(a&b,tuple(min(3,i+j) for i,j in zip(s,u)),tuple(x|y for x,y in zip(cs,ds)),g|h,q|r,z|w) for a,s,cs,g,q,z in S for b,u,ds,h,r,w in choices}
    caps=[]
    for M,ss,cs,g,nn,zw in S:
        if zw!=(1<<len(tests))-1:continue
        if not all(x==3 for x in ss):continue
        one=sum(x.bit_count()==1 for x in cs)
        if one!=int(onecolor):continue
        if indep and g!=(1<<bm)-1:continue
        if mode in ("full","extra") and nn!=(1<<trans_len)-1:continue
        if mode=="weak" and pi==3 and n==2:
            # At least one independent native direction mod the entire c0 space.
            # rank≥1 means ≥2 of 3 nonzero combinations avoid W0.
            nz=sum(((nn>>((z-1)*width))&((1<<width)-1))==((1<<width)-1) for z in range(1,1<<n))
            if nz<2:continue
        ca=[0]*6;null=[0]*6
        for j,(f,ps,lab) in enumerate(items):
            bits=(M>>(width*j))&((1<<width)-1)
            if lab:ca[f]+=bool(bits)
            else:null[f]=rank(b for b in range(1,width) if bits>>b&1)
        caps.append(sum(min(2,z)+v for z,v in zip(ca,null)))
    i=10+t; e=29-pi-i-15
    outer=i+2*[0,1,3][e]
    # strengthened pairwise outer lemma when inner entire sum direct, e=2.
    if t==0 and e==2:outer=min(outer,i+4)
    if onecolor and e==1:outer+=1
    print("twist",pi,t,mode,"indep",indep,"Kt",kt,"innerdefect",onecolor,"n",n,"inner",max(caps),"outer",outer,"total",max(caps)+outer,"states",len(S),"steps",steps)
    if kt:assert max(caps)+outer<17
    return max(caps)+outer
for pi in (2,3):
    for t in range(5-pi):
        # weak includes full so use weak for singleton-only cases, and extra separately.
        for mode in ("weak","extra"):twist(pi,t,mode)
# Intentionally omit Kt in the hard pi=2 case.
twist(2,1,"weak",True,False)

for pi in (2,3):
    for t in range(1,5-pi):twist(pi,t,"weak",True,True,True)

for n in (0,1):
    for t in range(3 if n==0 else 2):
        for oc in (False,True) if t else (False,):
            twist(2 if t==2 else 3,t,"weak",True,True,oc,n)
def budget():
    # Bound for same two cheap collision labels, simple native loci: inner DP maxima.
    I={0:{0:1,1:2,2:3},1:{1:1,2:3}} # pi2 (one native), incl. fewer accessible native values
    J={0:{0:2,1:3},1:{1:2}}          # pi3 (two native)
    for m in (14,15):
        for pi in (2,3):
            beta=2*m-1-pi
            out=[]
            for j in range(10,m-12+9): # j through 8+dim K
                for t in range(beta-m-j+1):
                    i=j+t;e=beta-m-i
                    for typ in ("direct_or_mixed","inner","outer"):
                        if typ=="inner" and not t:continue
                        if typ=="outer" and not e:continue
                        inn=(I if pi==2 else J)[int(typ=="inner")][t]
                        if typ=="outer":o=i+3*(e-1)
                        elif typ=="inner":o=i+3*e
                        elif t==0 and e==2:o=i+4
                        else:o=i+2*[0,1,3][e]
                        assert o+inn<m+2,(m,pi,j,t,e,typ,o,inn)
                        out.append(o+inn)
            print("aligned two cheap budget",m,pi,"max",max(out),"variants",len(out))
budget()

# Independent direct quotient counterprobe for the failed weakened Kt filter.
def one_dim_counter():
    def xor(xs):
        a=0
        for x in xs:a^=x
        return a
    l=292; z=4;k1=1<<5;k2=1<<8
    assert (z^k1^k2)==l
    H={0,l}; caps=[]
    for frame in frames:
        slots=[1<<(3*c+frame[c]-1) for c in range(3)]
        pure={xor(slots[c] for c in range(3) if j>>c&1) for j in range(8)}
        labs=[z if frame[0]==1 else None,k1 if frame[1]!=3 else None,k2 if frame[2]!=3 else None]
        labels=[]
        for mask in (0,3,5,6):
            if any(labs[c] is None for c in range(3) if mask>>c&1):continue
            base=xor(labs[c] for c in range(3) if mask>>c&1)
            for x in pure:
                if x^base in H:labels.append(x|(mask<<9))
        caps.append(rank(labels))
    assert sum(caps)==4
    print("false-Kt direct quotient witness",l,z,"inner capacity",sum(caps),caps)
one_dim_counter()

# No pure tensor relation under <=1 right loss (aligned kernel, all pure rights distinct).
for k in (1,2,3):
    ct=Counter()
    for a,b,c,d in product(range(1<<k),repeat=4):
        w=[d^(a if R&1 else 0)^(b if R&2 else 0)^(c if R&4 else 0) for R in range(1,8)]
        nz=list(filter(bool,w))
        if not nz or len(nz)!=len(set(nz)):continue
        dr,wr=rank(ten(R,x,k) for R,x in enumerate(w,1)),rank(w)
        assert dr-wr>=2
        ct[(dr,wr)]+=1
    print("pure raw relations",k,sorted(ct.items()))
# Recompute the left-class integer budgets for shared collision pairs.
for m,pi in product((13,14,15),(2,3)):
    beta=2*m-1-pi
    ds=(pi-1,1,1); ys=(1,pi-1,pi-1)
    s=tuple(3*m-beta-v for v in ys)
    base=((s[0]-3*ds[0]+1)//2, (s[1]+1)//2,(s[2]+1)//2)
    L=((s[0]-2*ds[0]+1)//2,base[1],base[2])
    ff=[(b0,b1,beta-b0-b1) for b0 in range(base[0],beta+1) for b1 in range(max(base[1],10),beta+1) if beta-b0-b1>=max(base[2],10)]
    mix=[(b0,b1,beta-b0-b1) for b0 in range(base[0],beta+1) for b1 in range(max(base[1],10),beta+1) if beta-b0-b1>=base[2]]
    # full colors lose at least one right dimension
    ff=[v for v in ff if 2*v[1]-3>=s[1] and 2*v[2]-3>=s[2]]
    mix=[v for v in mix if 2*v[1]-3>=s[1]]
    assert not any(v[0]>=L[0] for v in ff)
    lmix=[v for v in mix if v[0]>=L[0]]
    print("class budget",m,pi,"s",s,"base",base,"L",L,"full/full",ff,"mixed raw",mix,"mixed confined",lmix)
