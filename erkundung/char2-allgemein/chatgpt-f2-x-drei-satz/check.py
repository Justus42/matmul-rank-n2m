#!/usr/bin/env python3
"""Independent local tests for the three-collision theorem (no input registers)."""
from itertools import product, permutations
from collections import Counter


def rank(xs):
    b = {}
    for x in xs:
        while x:
            j = x.bit_length() - 1
            if j in b:
                x ^= b[j]
            else:
                b[j] = x
                break
    return len(b)


def xor(xs):
    r=0
    for x in xs:r ^= x
    return r


def tensor(a,b,n=3):
    return xor(b << (i*n) for i in range(3) if a>>i&1)


def wedge(a,b):
    return ((a&1)*((b>>1)&1)^((a>>1)&1)*(b&1)) | (((a&1)*((b>>2)&1)^((a>>2)&1)*(b&1))<<1) | ((((a>>1)&1)*((b>>2)&1)^((a>>2)&1)*((b>>1)&1))<<2)


def ceil2(a): return (a+1)//2

# (delta_c, count of active Y of null color c), u=dOmega=0,q=1.
PATTERNS={2:((1,1,1),(1,1,1)),3:((2,1,1),(1,2,2)),4:((1,2,2),(3,2,2)),5:((2,2,2),(3,3,3))}

def arithmetic():
    for m in (13,14,15):
        for pi,(ds,ys) in PATTERNS.items():
            beta=2*m-1-pi
            rhs=[3*m-beta-y for y in ys]
            lo=[ceil2(r-3*(d-1)) for r,d in zip(rhs,ds)]
            assert sum(ds)==pi+1
            assert sum(ys)==2*pi-1
            if m==13:assert sum(lo)>beta
            if m==14:
                assert sum(lo)==beta-1
                for c,d in enumerate(ds):
                    assert sum(lo)-lo[c]+max(lo[c],11-d)>beta
            if m==15:
                assert sum(lo)==beta
                for c,d in enumerate(ds):
                    assert sum(lo)-lo[c]+max(lo[c],11-d)>beta
                    assert 2*lo[c]+3*(d-1)-3<rhs[c]
            print('price',m,pi,'beta',beta,'delta',ds,'null-Y',ys,'lower',tuple(lo))


def affine():
    # Scalar component of a collision on P=1,Q=2. Check all maps A->A.
    cnt=Counter()
    for k,j0,j1,j2 in product(range(8),repeat=4):
        w=[0]+[k ^ xor(j for bit,j in enumerate((j0,j1,j2)) if r>>bit&1) for r in range(1,8)]
        assert xor(tensor(r,w[r]) for r in range(1,8))==0
        ws=[wedge(r,w[r]) for r in range(1,8)]
        if ws[0]!=ws[1] or ws[0] not in (0,1) or any(ws[2:]):continue
        g=ws[0]
        a=int(w[4]==4); assert w[4] in (0,4)
        assert all(w[r]==((r if a else 0) ^ (3 if g and r<4 else 0)) for r in range(1,8))
        cnt[g]+=1
    assert cnt=={0:2,1:2}
    print('affine scalar maps 4096; admissible',sorted(cnt.items()))

# Normal form on L: missing point of each collision is R_c, all distinct.
# We normalize them by color/point permutation. Singleton labels are at R_c.
R=(1,2,3)
FRAMES=list(permutations((1,2,3)))

def keys(singletons):
    active=[]
    for i,ps in enumerate(FRAMES):
        for empty in range(3):
            lab=tuple(0 if c==empty else (2 if ps[c]==R[c] else 1) for c in range(3))
            if any(l==2 and c not in singletons for c,l in enumerate(lab)):continue
            active.append((i,ps,lab))
    return active+[(i,ps,(0,0,0)) for i,ps in enumerate(FRAMES)]


def capacity(mask,items,t):
    width=1<<t; bm=(1<<width)-1
    a=[0]*6; z=[0]*6
    for j,(f,ps,label) in enumerate(items):
        bits=(mask>>(width*j))&bm
        if any(label):a[f]+=bool(bits)
        else:z[f]=rank(b for b in range(1,width) if bits>>b&1)
    return sum(min(2,x)+y for x,y in zip(a,z))


def local_dp(t,singletons,indep=True,group=True):
    items=keys(singletons); width=1<<t
    # state: compatible (frame,label,relation) triples; capped supports;
    # involved colors; nonzero relation outside span of the three special k's.
    zero=(0,)*(width-1)
    S={((1<<(width*len(items)))-1,zero,zero,0)}
    steps=0
    for c in range(3):
        for p in (1,2,3):
            k=int(p==R[c]); choices=set()
            for values in product(range(8),repeat=t+len(singletons)):
                ls=[xor(values[b] for b in range(t) if mask>>b&1) for mask in range(width)]
                zs=dict(zip(singletons,values[t:])); v=0
                for j,(_,ps,lab) in enumerate(items):
                    x=xor(zs[d] for d in singletons if lab[d]==2) ^ (k if lab[c]==1 else 0)
                    for b,l in enumerate(ls):
                        if ps[c]==p or x==l:v|=1<<(width*j+b)
                choices.add((v,tuple(int(l!=0) for l in ls[1:]),tuple(1<<c if l else 0 for l in ls[1:]),sum(1<<b for b,l in enumerate(ls[1:]) if l not in (0,k))))
            steps+=len(S)*len(choices)
            S={(a&b,tuple(min(3,i+j) for i,j in zip(s,u)),tuple(x|y for x,y in zip(cs,ds)),g|h) for a,s,cs,g in S for b,u,ds,h in choices}
    vals=[capacity(a,items,t) for a,s,cs,g in S if (not group or (all(x==3 for x in s) and all(x.bit_count()>=2 for x in cs))) and (not indep or g==(1<<(width-1))-1)]
    assert vals
    return max(vals),len(S),steps,len(items)-6


def exact_one_dim(relation, singletons=(), lifts=()):
    # independent verification in the formal direct sum of nine 1-dim slots:
    # explicitly enumerate selected-slot vectors and check the equality in the quotient.
    kt=[1<<(3*c+R[c]-1) for c in range(3)]
    z=dict(zip(singletons,lifts))
    total=0
    for frame in FRAMES:
        slots=[1<<(3*c+frame[c]-1) for c in range(3)]
        selected=set(xor(slots[c] for c in range(3) if b>>c&1) for b in range(8))
        # Labels in separate bits, relation in F2^9.
        valid=[0] # zero element only once
        for pair in product((0,1),repeat=3):
            if xor(pair):continue
            labels=tuple((2 if frame[c]==R[c] else 1) if pair[c] else 0 for c in range(3))
            if any(l==2 and c not in singletons for c,l in enumerate(labels)):continue
            target=xor(kt[c] for c,l in enumerate(labels) if l==1)^xor(z[c] for c,l in enumerate(labels) if l==2)
            for a in range(8):
                x=xor(slots[c] for c in range(3) if a>>c&1)^target
                if x in (0,relation):valid.append(a | (sum(v<<(3+c) for c,v in enumerate(pair))))
        total+=rank(valid)
    return total


def counterprobes():
    # direct quotient test in all 511 nonzero relation patterns on 9 slots
    ks=sum(1<<(3*c+R[c]-1) for c in range(3))
    mx=0;bad=0;ct=0
    for rel in range(1,512):
        if rel.bit_count()<3 or sum(bool(rel&(7<<(3*c))) for c in range(3))<2:continue
        r=exact_one_dim(rel)
        bad=max(bad,r)
        if rel&~ks:
            mx=max(mx,r);ct+=1
    assert mx==2 and bad==4
    assert exact_one_dim(ks)==4
    print('independent nine 1D slots',ct,'valid relation patterns, max',mx,'false dependent special k max',bad,'witness',ks)
    # Full span for an aligned width-three example: 6 pure paths and 3 Omega.
    fs=((1,2,3),(1,4,5),(7,2,5)); rooms=[set(f[c] for f in fs) for c in range(3)]
    def prod(p,q,x,y):return tensor(p,x)|(tensor(p,y)<<9)|(tensor(q,x)<<18)|(tensor(q,y)<<27)
    prods=[]
    # exact pair partners for pure path in c: all 3 left rank1 and right rank1 orientations
    for c in range(3):
        for r in rooms[c]:
            for a,b in ((1,0),(0,1),(1,1)):
                for x,y in ((1,0),(0,1),(1,1)):
                    p,q=a*r,b*r;u,v=x*r,y*r
                    zt=(bool(p*u),bool(q*v),bool((p^q)*(u^v)))
                    if zt==tuple(j==c for j in range(3)):prods.append(prod(p,q,u,v))
    assert len(prods)==12
    prods += [prod(p,q,p,q) for p,q,_ in fs]
    rk=rank(prods); assert rk==15
    tau=[(1<<i)<<9 | (1<<i)<<18 for i in range(9)]
    assert rank(prods+tau)==15
    print('positive aligned width 3:',len(prods),'independent products, full Brent target')


def main():
    arithmetic();affine()
    cases=[(2,0,( ),0),(2,1,(),2),(2,2,(),4),(3,0,(0,),4),(3,1,(0,),5),(4,0,(1,2),5)]
    steps=0
    for pi,t,ss,bound in cases:
        n,states,cost,nkeys=local_dp(t,ss)
        steps+=cost
        assert n<=bound
        i=10+t; ext=29-pi-i-15
        outside=i+2*(0,1,3)[ext]
        assert outside+n<17
        print('twist',pi,'inner relation dim',t,'active keys',nkeys,'cap all inner',n,'outer cap',outside,'total',outside+n,'states',states,'transitions',cost)
    f,*_=local_dp(1,(),indep=False)
    assert f==4
    print('false condition missing independence of special rights: cap',f)
    print('total DP transitions (main cases)',steps)
    counterprobes()
    print('all checks passed')

if __name__=='__main__':main()
