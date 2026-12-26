from masks import *
def rank(vs):
    piv={}
    for v in vs:
        while v:
            b=v.bit_length()-1
            if b in piv:v^=piv[b]
            else:piv[b]=v;break
    return len(piv)
def reduce_basis(vs):
    piv=[]
    for v in vs:
        for p in piv:v=min(v,v^p)
        if v:piv.append(v);piv.sort(reverse=True)
    return piv
def jtypes(n):
    """all J<=F2^{2n} (a low n bits, b high n bits) with a,b,a+b projections injective, dim<=n-1"""
    N=1<<(2*n);mask=(1<<n)-1
    good=[v for v in range(1,N) if (v&mask) and (v>>n) and ((v&mask)^(v>>n))]
    out={frozenset([0])}
    fr=[frozenset([0])]
    while fr:
        nf=[]
        for S in fr:
            if len(S).bit_length()-1>=n-1:continue
            for v in good:
                if v in S:continue
                T=frozenset(S|{x^v for x in S})
                if all((x==0) or (x in good) for x in T) and T not in out:
                    out.add(T);nf.append(T)
        fr=nf
    return [basis_of(J) for J in out]
def tens(a,v,n):
    r=0
    for j in range(3):
        if a>>j&1:r|=v<<(2*n*j)
    return r
def Nb(Sb,p,q,d):
    ns=[]
    for w in Sb:
        key=(p,q,wval(w,0,d),wval(w,1,d))
        ns.append(NSOL[key])
    return ns
def epsN(ns,c,n):
    r=0
    for k,nk in enumerate(ns):
        v=(1<<k) if c==0 else (1<<(n+k)) if c==1 else ((1<<k)|(1<<(n+k)))
        r^=tens(nk,v,n)
    return r
def fval(f,ns,c,n):
    """f contracted with eps_c N : vector in F2^{2n}"""
    r=0
    for k,nk in enumerate(ns):
        if dot(f,nk):r^=(1<<k) if c==0 else (1<<(n+k)) if c==1 else ((1<<k)|(1<<(n+k)))
    return r
def vvis_refs(Sb,refs,n):
    out=[]
    for lab,l in refs:
        if 0 in l or l[0]==l[1]:  # Y
            for c in range(3):
                if l[c]==0:continue
                for j in range(3):
                    x=0
                    for k,w in enumerate(Sb):
                        if (wval(w,c,lab)>>j)&1:x|=1<<k
                    out.append(x if c==0 else x<<n if c==1 else x|(x<<n))
        else:
            p,q=l[0],l[1];ns=Nb(Sb,p,q,lab)
            for f in range(8):
                for g in range(8):
                    if dot(f,p)!=dot(g,q):continue
                    out.append(fval(f,ns,0,n)^fval(g,ns,1,n))
    return out
def delta_vectors(Sb,keys,n):
    D=[];Df={f:[] for f in range(1,8)}
    for p,q,d in keys:
        ns=Nb(Sb,p,q,d);l=(p,q,p^q)
        for c in range(3):D.append(epsN(ns,c,n))
        for f in range(1,8):
            inn=[c for c in range(3) if dot(f,l[c])==0]
            if len(inn)==3:continue
            assert len(inn)==1
            Df[f].append(epsN(ns,inn[0],n))
    return D,Df
def quot_dim(vs,Jb,n,tensor=False):
    gens=[]
    if tensor:
        for x in Jb:
            for j in range(3):gens.append(tens(1<<j,x,n))
    else:gens=list(Jb)
    return rank(gens+list(vs))-rank(gens)
