import itertools, random, sys
P=1000003
def monos(nv,d): return [e for e in itertools.product(range(d+1),repeat=nv) if sum(e)==d] if nv<=4 else list(gen(nv,d))
def gen(nv,d):
    if nv==1: yield (d,); return
    for k in range(d+1):
        for r in gen(nv-1,d-k): yield (k,)+r
def ev(mono,pt):
    v=1
    for e,x in zip(mono,pt): v=v*pow(x,e,P)%P
    return v
def inv_mat(M):
    n=len(M); A=[row[:]+[int(i==j) for j in range(n)] for i,row in enumerate(M)]
    for c in range(n):
        piv=next(r for r in range(c,n) if A[r][c]%P)
        A[c],A[piv]=A[piv],A[c]; iv=pow(A[c][c],P-2,P); A[c]=[x*iv%P for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]:
                f=A[r][c]; A[r]=[(x-f*y)%P for x,y in zip(A[r],A[c])]
    return [row[n:] for row in A]
def lagrange(mons,pts):
    V=[[ev(mo,pt) for mo in mons] for pt in pts]  # V[pt][mono]
    Vi=inv_mat(V)  # coefficient of poly with values e_pt: column pt of Vi
    return [[Vi[mi][pi] for mi in range(len(mons))] for pi in range(len(pts))]  # per point: coeff vector over mons
def check(n,p,d,seed=1):
    random.seed(seed); nv=n*p
    var=lambda i,k: i*p+k
    Md=list(gen(nv,d)); Md1=list(gen(nv,d+1)); Mdm1=list(gen(nv,d-1)) if d>=1 else []
    idx_d={mo:t for t,mo in enumerate(Md)}
    m=len(Md)
    Ppts=[[random.randrange(P) for _ in range(nv)] for _ in Md1]
    Qpts=[[random.randrange(P) for _ in range(nv)] for _ in Md]
    Lp=lagrange(Md1,Ppts); Lq=lagrange(Md,Qpts)
    T={}  # tensor (Aidx,Bidx,Cidx)->coef ; A idx (i,k), B idx (k,col), C idx (i,col)
    def add(alpha,beta,gamma):
        for a,va in alpha.items():
            if not va: continue
            for b,vb in beta.items():
                if not vb: continue
                for c,vc in gamma.items():
                    if not vc: continue
                    T[(a,b,c)]=(T.get((a,b,c),0)+va*vb*vc)%P
    terms=0
    for pi,pt in enumerate(Ppts):
        alpha={(i,k):pt[var(i,k)] for i in range(n) for k in range(p)}
        for j in range(p):
            beta={(j,idx_d[mo]):ev(mo,pt) for mo in Md}
            # gamma: output row i = d/dX_{ij} of lagrange poly ell_pt (in P_{d+1})
            gamma={}
            for mi,mo in enumerate(Md1):
                c=Lp[pi][mi]
                if not c: continue
                for i in range(n):
                    v=var(i,j); e=mo[v]
                    if e==0: continue
                    nm=list(mo); nm[v]-=1
                    key=(i,idx_d[tuple(nm)]); gamma[key]=(gamma.get(key,0)+c*e)%P
            add(alpha,beta,gamma); terms+=1
    for qi,qt in enumerate(Qpts):
        alpha={(i,k):qt[var(i,k)] for i in range(n) for k in range(p)}
        for b in range(n):
            # beta: -sum_k d/dX_{bk} f_k evaluated at qt ; f_k = sum_col B[k,col] mono_col
            beta={}
            for k in range(p):
                v=var(b,k)
                for mo in Md:
                    e=mo[v]
                    if e==0: continue
                    nm=list(mo); nm[v]-=1
                    beta[(k,idx_d[mo])]=(beta.get((k,idx_d[mo]),0)-e*ev(tuple(nm),qt))%P
            gamma={(b,col):Lq[qi][col] for col in range(m)}
            add(alpha,beta,gamma); terms+=1
    # compare with matmul tensor: A(i,k) B(k,col) -> C(i,col)
    bad=0
    target={((i,k),(k,c),(i,c)):1 for i in range(n) for k in range(p) for c in range(m)}
    keys=set(T)|set(target)
    for key in keys:
        if (T.get(key,0)-target.get(key,0))%P: bad+=1
    print(f"n={n} p={p} d={d} m={m} terms={terms} formula={n*len(Md)+p*len(Md1)} naive={n*p*m} mismatches={bad}")
for args in [(2,2,1),(3,2,1),(4,2,1),(2,2,2),(3,3,1),(4,2,2)]:
    check(*args)
