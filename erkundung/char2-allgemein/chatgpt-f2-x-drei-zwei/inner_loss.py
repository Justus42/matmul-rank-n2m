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
# formal label bits: 0=z, 1,2,3 = k_{1,P,Q,R}, 4=k2.
def test():
    H0=14
    items=[]
    for f,ps in enumerate(frames):
        b=[1 if ps[0]==1 else 0, (8 if ps[1]!=3 else 2), 16 if ps[2]!=3 else 0]
        for c,d in combinations(range(3),2):
            if b[c] and b[d]:items.append((f,ps,b[c]^b[d]))
        items.append((f,ps,0))
    tests=[]
    # all pairs k1_i,k2 give T of dimension 2; no c0 pure tensor or native in T
    Ts=set((v for a in (2,4,8) for v in (a,16,a^16)))
    for p,v,b in product((1,2,3),Ts,range(4)):tests.append((p,v,b))
    for v,b in product(Ts|{0},range(4)):tests.append((1,v^1,b))
    # no relation among specials other than H0. Rule out l1 and l1+l0 in formal special span.
    width=4;S={((1<<(len(items)*width))-1,(0,0),(0,0),0,0,0)};steps=0
    for c in range(3):
        for p in (1,2,3):
            special=(1<<p) if c==1 else (16 if c==2 and p==3 else 0)
            choices=set()
            # local unknowns l1,z,k special (if exists). l0 is precisely k in c1.
            for ker in subspaces(2+bool(special)):
                if special and 4 in ker:continue
                def local(lab,b):
                    return ((lab&1)<<1) ^ (4 if lab&special else 0) ^ (4 if c==1 and b&1 else 0) ^ (1 if b&2 else 0)
                def nz(x):return x not in ker
                M=0
                for j,(_,ps,lab) in enumerate(items):
                    for b in range(width):
                        if ps[c]==p or not nz(local(lab,b)):M|=1<<(j*width+b)
                nn=sum(1<<b for b in range(4) if c and nz(local(1,b)))
                sp=tuple(int(nz(local(0,b))) for b in (2,3));cs=tuple((1<<c)*v for v in sp)
                g=int(nz(1) and (not special or nz(1^4)))
                zw=sum(1<<j for j,(p0,lab,b) in enumerate(tests) if (c,p)!=(0,p0) and nz(local(lab,b)))
                choices.add((M,sp,cs,g,nn,zw))
            steps+=len(S)*len(choices)
            S={(a&b,tuple(min(3,i+j) for i,j in zip(s,u)),tuple(x|y for x,y in zip(cs,ds)),g|h,q|r,z|w) for a,s,cs,g,q,z in S for b,u,ds,h,r,w in choices}
    caps=[]
    for M,ss,cs,g,nn,zw in S:
        if not(all(x==3 for x in ss) and all(x.bit_count()>=2 for x in cs) and g and nn==15 and zw==(1<<len(tests))-1):continue
        ca=[0]*6;null=[0]*6
        for j,(f,ps,lab) in enumerate(items):
            bits=M>>(4*j)&15
            if lab:ca[f]+=bool(bits)
            else:null[f]=rank(b for b in range(1,4) if bits>>b&1)
        caps.append(sum(min(2,z)+v for z,v in zip(ca,null)))
    assert max(caps)+12<17
    print('inner defect: pi2 t2 triple locus',max(caps),'outer 12 total',max(caps)+12,'states',len(S),'steps',steps)
test()
