# Kernels for <n,2,m> over GF(p): general evaluator (weights formalism with marks), numpy mod-p linear algebra
import numpy as np, itertools, random
def rref(M,p):
    M=np.array(M,dtype=np.int64)%p
    if M.size==0: return M,[]
    rows,cols=M.shape; r=0; piv=[]
    for c in range(cols):
        nz=np.nonzero(M[r:,c])[0]
        if len(nz)==0: continue
        i=r+nz[0]
        if i!=r: M[[r,i]]=M[[i,r]]
        M[r]=(M[r]*pow(int(M[r,c]),p-2,p))%p
        col=M[:,c].copy(); col[r]=0
        nzr=np.nonzero(col)[0]
        if len(nzr): M[nzr]=(M[nzr]-np.outer(col[nzr],M[r]))%p
        piv.append(c); r+=1
        if r==rows: break
    return M[:r],piv
def rank(M,p):
    M=np.array(M,dtype=np.int64)
    if M.size==0: return 0
    return len(rref(M,p)[1])
def nullspace(M,ncols,p):
    M=np.array(M,dtype=np.int64).reshape(-1,ncols)
    R,piv=rref(M,p) if M.shape[0] else (np.zeros((0,ncols),dtype=np.int64),[])
    free=[c for c in range(ncols) if c not in piv]
    N=np.zeros((len(free),ncols),dtype=np.int64)
    for i,f in enumerate(free):
        N[i,f]=1
        for j,c in enumerate(piv): N[i,c]=(-R[j,f])%p
    return N
def proj_key(v,p):
    v=[int(x)%p for x in v]
    for x in v:
        if x:
            inv=pow(x,p-2,p); return tuple((y*inv)%p for y in v)
    return tuple(v)
def build(terms,e,p,n=4):
    """terms: list of dict(g,h,w,marks=(0,0,0)); returns dict with m, z, rho, s ..."""
    ell=len(terms)
    stars={}
    for t,T in enumerate(terms):
        g=np.array(T['g'])%p; h=np.array(T['h'])%p
        mk=T.get('marks',(0,0,0))
        corners=[g,h,(g+h)%p]
        for k in range(3):
            stars.setdefault((k,proj_key(corners[k],p),mk[k]),[]).append(t)
    rows=[]; D=0
    for (k,pt,mk),ts in stars.items():
        Wt=np.array([terms[t]['w'] for t in ts],dtype=np.int64).reshape(len(ts),e)%p
        D+=rank(Wt,p) if e else 0
        for i in range(e):
            row=np.zeros(2*ell,dtype=np.int64)
            for t in ts:
                a=int(terms[t]['w'][i])%p
                if a==0: continue
                if k==0: row[2*t+1]=a          # y1 = s
                elif k==1: row[2*t]=(-a)%p      # y2 = -rho
                else: row[2*t]=a; row[2*t+1]=(-a)%p   # y3 = rho - s
            if row.any(): rows.append(row)
    Phi=nullspace(rows,2*ell,p)
    m=Phi.shape[0]
    rho=[Phi[:,2*t] for t in range(ell)]; s=[Phi[:,2*t+1] for t in range(ell)]
    def ten(a,b): return (np.outer(a,b)%p).reshape(-1)
    Q=[];W=[[],[],[]]
    for t,T in enumerate(terms):
        g=np.array(T['g'])%p; h=np.array(T['h'])%p
        Q.append(ten(g,rho[t])); W[0].append(ten(g,s[t])); W[1].append(ten(h,rho[t])); W[2].append(ten((g+h)%p,(rho[t]-s[t])%p))
    rks=[rank(np.array(w),p) if m else 0 for w in W]
    rall=rank(np.array(Q+W[0]+W[1]+W[2]),p) if m else 0
    z=ell+sum(rks)-rall
    return dict(ell=ell,e=e,m=m,z=z,D=D,dimP=rks,rall=rall,r=2*n*m-ell,rho=rho,s=s,Q=Q,W=W,stars=stars)
