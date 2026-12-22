import sys
sys.path.insert(0,'.')
from search import Placement, dot, annih, addvec
M14=(1<<14)-1
def span(vs):
    b={}
    for v in vs:
        nb=addvec(b,v)
        if nb is not None: b=nb
    return b
def red(b,v):
    for h,x in b.items():
        if v>>h&1: v^=x
    return v
def kernel_masks(vecs):
    # basis of {T subset: sum vecs = 0}
    ech={};out=[]
    for i,v in enumerate(vecs):
        c=1<<i
        while v:
            h=v.bit_length()-1
            if h not in ech: ech[h]=(v,c);break
            v^=ech[h][0];c^=ech[h][1]
        if not v: out.append(c)
    return out
def preimage(vecs, sub_basis_vecs):
    # T with sum vecs[T] in span(sub)
    sb=span(sub_basis_vecs)
    return kernel_masks([red(sb,v) for v in vecs])
def subspace(masks):
    return frozenset(span(masks).items())
def canon(masks):
    b=span(masks); # canonical: fully reduced echelon
    # make fully reduced
    keys=sorted(b,reverse=True)
    vs=[b[k] for k in keys]
    for i in range(len(vs)):
        for j in range(len(vs)):
            if i!=j and vs[j]>>(vs[i].bit_length()-1)&1: vs[j]^=vs[i]
    return tuple(sorted(vs))
def analyse(pl, oms, K):
    # oms: list of (p,q,x,y); K: 3 vectors (14-bit) of K'
    P=pl.P
    n=len(oms)
    al=[];be=[];J=[];lam=[];n0=[];n1=[]
    for (p,q,x,y) in oms:
        l2=p^q
        a=0;b=0;j=0
        for r in range(3):
            if l2>>r&1: a|=x<<(7*r); b|=y<<(7*r); j|=(x|y<<7)<<(14*r)
        al.append(a);be.append(b);J.append(j)
        t0=(x>>5&1)|(x>>6&1)<<1; t1=(y>>5&1)|(y>>6&1)<<1
        lam.append(t0^t1)
        v0=0
        for jj in range(7):
            if x>>jj&1: v0^=pl.emb(0,jj,q)
        for i in (0,1):
            if t1>>i&1: v0^=pl.emb(0,pl.pk[0][i],P[i])
        v1=0
        for jj in range(7):
            if y>>jj&1: v1^=pl.emb(1,jj,p)
        for i in (0,1):
            if t0>>i&1: v1^=pl.emb(1,pl.pk[1][i],P[i])
        n0.append(v0);n1.append(v1)
    UH=[k&127 for k in K]; UG=[k>>7 for k in K]
    AK=[ (k<<(14*r)) for k in K for r in range(3)]
    AUH=[(u<<(7*r)) for u in UH for r in range(3)]
    AUG=[(u<<(7*r)) for u in UG for r in range(3)]
    D=canon(preimage(J,AK))
    res={}
    res['dimD']=len(D)
    res['alpha_eq']= canon(preimage(al,AUH))==D
    res['beta_eq']= canon(preimage(be,AUG))==D
    res['lam0']= all( (lambda T: (sum(lam[i] for i in range(n) if T>>i&1) ) )(T)==0 or True for T in D)
    def lsum(T):
        s=0
        for i in range(n):
            if T>>i&1: s^=lam[i]
        return s
    res['lam0']=all(lsum(T)==0 for T in D)
    # Lambda0
    L0=kernel_masks(lam)  # basis of T with lambda-sum 0 ... kernel of lam map
    dimL0=len(L0)
    # C0(A(x)UH) cap Lambda0: T with sum n0[T] in class(A(x)UH)
    def cls(c,m_rows):
        # m as element of A(x)F2^7 given by rows: rows[r] = 7-bit; class in 16-bit quotient coords
        v=0
        for jj in range(7):
            a=0
            for r in range(3):
                if m_rows[r]>>jj&1: a|=1<<r
            if a: v^=pl.emb(c,jj,a)
        return v
    clsH=[cls(0,[(u if r==rr else 0) for r in range(3)]) for u in UH for rr in range(3)]
    clsG=[cls(1,[(u if r==rr else 0) for r in range(3)]) for u in UG for rr in range(3)]
    C0=preimage(n0,clsH); C1=preimage(n1,clsG)
    # intersect with Lambda0
    def inter(A,B):
        # subsets in span A and span B
        sa=span(A); 
        # vectors in B reduced mod... compute intersection via kernel
        vecs=list(A)+list(B)
        km=kernel_masks(vecs)
        out=[]
        for c in km:
            t=0
            for i in range(len(A)):
                if c>>i&1: t^=A[i]
            if t: out.append(t)
        return canon(out)
    res['C0L0_eq']= inter(C0,L0)==D
    res['C1L0_eq']= inter(C1,L0)==D
    sig=2 if P[0]!=P[1] else 1
    res['dimD_bound']= len(D) >= dimL0-8-sig and len(D)>=6-sig
    res['dimL0']=dimL0
    return res
if __name__=="__main__":
    import pickle,collections
    pls=[l.split() for l in open('placements.txt')]
    stats=collections.Counter(); lim=int(sys.argv[2])
    lastH=[]
    cnt=0; surv=[]
    for line in open(sys.argv[1]):
        t=line.split()
        if t[0]=='H': lastH.append(int(t[3]))
        elif t[0]=='C':
            pid=int(t[1]); a=list(map(int,pls[pid]))
            pl=Placement(tuple(a[:5]),tuple(a[5:10]),(a[10],a[11]))
            oms=[tuple(map(int,s.split(','))) for s in t[2:]]
            for Kp in lastH:
                K=[(Kp>>(14*i))&M14 for i in range(3)]
                r=analyse(pl,oms,K)
                key=tuple(k for k in ('alpha_eq','beta_eq','lam0','C0L0_eq','C1L0_eq','dimD_bound') if r[k])
                stats[(r['dimD'],key)]+=1
                if all(r[k] for k in ('alpha_eq','beta_eq','lam0','C0L0_eq','C1L0_eq','dimD_bound')): surv.append((pid,oms,K))
            lastH=[]; cnt+=1
            if cnt>=lim: break
    for k,v in sorted(stats.items()): print(v,k)
    print("survivors",len(surv))
    pickle.dump(surv,open('surv_sample.pkl','wb'))
