# Exact (rational) construction: kernel -> algorithm for <n,2,m> via Satz A, plus Brent check
from fractions import Fraction as Fr
import itertools, json
def rref(M):
    M=[[Fr(x) for x in r] for r in M]; rows=len(M); cols=len(M[0]) if M else 0; r=0; piv=[]
    for c in range(cols):
        i=next((i for i in range(r,rows) if M[i][c]!=0),None)
        if i is None: continue
        M[r],M[i]=M[i],M[r]
        inv=1/M[r][c]; M[r]=[x*inv for x in M[r]]
        for j in range(rows):
            if j!=r and M[j][c]!=0:
                f=M[j][c]; M[j]=[a-f*b for a,b in zip(M[j],M[r])]
        piv.append(c); r+=1
        if r==rows: break
    return M[:r],piv
def rank(M): return len(rref(M)[1]) if M else 0
def nullspace(M,ncols):
    if not M: return [[Fr(int(i==j)) for j in range(ncols)] for i in range(ncols)]
    R,piv=rref(M); free=[c for c in range(ncols) if c not in piv]; out=[]
    for f in free:
        v=[Fr(0)]*ncols; v[f]=Fr(1)
        for i,c in enumerate(piv): v[c]=-R[i][f]
        out.append(v)
    return out
def inverse(M):
    n=len(M); A=[[Fr(x) for x in r]+[Fr(int(i==j)) for j in range(n)] for i,r in enumerate(M)]
    R,piv=rref(A); assert piv[:n]==list(range(n)),'singular'
    return [r[n:] for r in R]
def pkey(v):
    for x in v:
        if x!=0: return tuple(Fr(y)/x for y in v)
    return tuple(v)
def kernel_to_algorithm(terms,e,n=4):
    """terms: list of dict(g,h,w[,marks]). Returns (m, list of (U,V,W)) with U n x 2, V 2 x m, W n x m, or raises."""
    ell=len(terms)
    stars={}
    for t,T in enumerate(terms):
        g=[Fr(x) for x in T['g']]; h=[Fr(x) for x in T['h']]; mk=T.get('marks',(0,0,0))
        for k,v in enumerate((g,h,[a+b for a,b in zip(g,h)])): stars.setdefault((k,pkey(v),mk[k]),[]).append(t)
    rows=[]
    for (k,pt,mk),ts in stars.items():
        for i in range(e):
            row=[Fr(0)]*(2*ell)
            for t in ts:
                a=Fr(terms[t]['w'][i])
                if k==0: row[2*t+1]+=a
                elif k==1: row[2*t]-=a
                else: row[2*t]+=a; row[2*t+1]-=a
            if any(row): rows.append(row)
    Phi=nullspace(rows,2*ell); m=len(Phi)
    rho=[[Phi[j][2*t] for j in range(m)] for t in range(ell)]
    s=[[Phi[j][2*t+1] for j in range(m)] for t in range(ell)]
    def ten(a,b): return [x*y for x in a for y in b]
    G=[[Fr(x) for x in T['g']] for T in terms]; H=[[Fr(x) for x in T['h']] for T in terms]
    Q=[ten(G[t],rho[t]) for t in range(ell)]
    # rank-one generators per colour: (a,b) with W^k_t = a b^T
    gens=[[(G[t],s[t]) for t in range(ell)],[(H[t],rho[t]) for t in range(ell)],
          [([x+y for x,y in zip(G[t],H[t])],[x-y for x,y in zip(rho[t],s[t])]) for t in range(ell)]]
    basis=[q[:] for q in Q]; X=[]   # X: (colour, a, b)
    assert rank(basis)==ell,'Q dependent'
    cur=ell
    for k in range(3):
        for (a,b) in gens[k]:
            v=ten(a,b)
            if not any(v): continue
            if rank(basis+[v])>cur:
                basis.append(v); X.append((k,a,b)); cur+=1
    # check each W^k_t lies in span of colour-k X's  (A2) and (Z1),(Z2) via count
    for i in range(n):
        for j in range(m):
            a=[Fr(int(x==i)) for x in range(n)]; b=[Fr(int(x==j)) for x in range(m)]
            v=ten(a,b)
            if rank(basis+[v])>cur: basis.append(v); X.append((2,a,b)); cur+=1
    assert cur==n*m
    Binv=inverse(basis)           # rows of basis = Q_t, X_j ; dual basis vectors = columns of Binv
    dual=[[Binv[r][c] for r in range(n*m)] for c in range(n*m)]
    # coefficients: W^k_t = sum_j c_tj X_j (must only involve colour-k X_j)
    coef=[[Fr(0)]*len(X) for _ in range(ell)]
    for k in range(3):
        for t,(a,b) in enumerate(gens[k]):
            v=ten(a,b)
            if not any(v): continue
            # coordinates of v in basis: v = sum_i x_i basis_i  => x = v * Binv (row vector)
            x=[sum(v[r]*Binv[r][c] for r in range(n*m)) for c in range(n*m)]
            for c in range(n*m):
                if x[c]!=0:
                    assert c>=ell and X[c-ell][0]==k,'(A2) violated: kernel not valid (z>0)'
                    coef[t][c-ell]+=x[c]
    SIG={0:((1,0),(1,1)),1:((1,-1),(1,0)),2:((1,0),(1,0))}
    TAU={0:((-1,1),(0,1)),1:((0,1),(1,1)),2:((0,1),(0,1))}
    EPS={0:1,1:-1,2:1}
    def mat(vec): return [vec[i*m:(i+1)*m] for i in range(n)]
    alg=[]
    for t in range(ell):
        U=[[G[t][i],H[t][i]] for i in range(n)]; V=[rho[t][:],s[t][:]]
        alg.append((U,V,mat(dual[t])))
    for j,(k,a,b) in enumerate(X):
        (u,v)=SIG[k]
        alg.append(([[a[i]*u[0],a[i]*u[1]] for i in range(n)],[[v[0]*x for x in b],[v[1]*x for x in b]],mat(dual[ell+j])))
        (u,v)=TAU[k]
        out=dual[ell+j][:]
        for t in range(ell):
            if coef[t][j]!=0: out=[x+EPS[k]*coef[t][j]*y for x,y in zip(out,dual[t])]
        alg.append(([[a[i]*u[0],a[i]*u[1]] for i in range(n)],[[v[0]*x for x in b],[v[1]*x for x in b]],mat(out)))
    return m,alg
def brent_check(alg,n,m,mod=None):
    # sum_r U[i][c] V[d][j] W[i2][j2] == [c==d][i==i2][j==j2]
    bad=0
    for i in range(n):
        for c in range(2):
            Ur=[(r,a[0][i][c]) for r,a in enumerate(alg) if a[0][i][c]!=0]
            for d in range(2):
                for j in range(m):
                    acc={}
                    for r,u in Ur:
                        v=alg[r][1][d][j]
                        if v==0: continue
                        uv=u*v; Wm=alg[r][2]
                        for i2 in range(n):
                            for j2 in range(m):
                                if Wm[i2][j2]!=0: acc[(i2,j2)]=acc.get((i2,j2),0)+uv*Wm[i2][j2]
                    for i2 in range(n):
                        for j2 in range(m):
                            want=1 if (c==d and i==i2 and j==j2) else 0
                            got=acc.get((i2,j2),0)
                            if mod is not None:
                                got=(got.numerator*pow(got.denominator,-1,mod))%mod if isinstance(got,Fr) else got%mod
                                want%=mod
                            if got!=want: bad+=1
    return bad
def dump(alg,n,m,path,meta):
    def f(x): return str(Fr(x))
    json.dump(dict(meta=meta,n=n,p=2,m=m,rank=len(alg),terms=[dict(alpha=[[f(x) for x in r] for r in U],beta=[[f(x) for x in r] for r in V],gamma=[[f(x) for x in r] for r in W]) for U,V,W in alg]),open(path,'w'))
