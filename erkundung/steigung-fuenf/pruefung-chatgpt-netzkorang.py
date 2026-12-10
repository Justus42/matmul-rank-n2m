import itertools
# F_p arithmetic for p=3 and F_4 as pairs (a + b w), w^2 = w + 1
def run(F, lam):
    add, mul, zero, one, neg, inv, elems = F
    def mm(A,B): return [[sum_(mul(A[i][k],B[k][j]) for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
    def sum_(it):
        s=zero
        for v in it: s=add(s,v)
        return s
    def E(n,i): return [one if k==i else zero for k in range(n)]
    def col(*cs): return [list(r) for r in zip(*cs)]
    e=[E(3,i) for i in range(3)]; f=[E(3,i) for i in range(3)]
    A={1:col(e[1],e[2]),2:col(e[0],e[2]),3:col(e[0],e[1])}
    def Cmat(images):  # images[i] = image of e_i
        return col(*images)
    z=[zero]*3
    sc=lambda c,v:[mul(c,x) for x in v]
    C={1:Cmat([z,f[2],f[1]]),2:Cmat([f[2],z,f[0]]),3:Cmat([sc(lam,f[1]),f[0],z])}
    # B_u: kills f_u, maps C_u A_u columns to standard basis -> solve B_u * [img1 img2 f_u] = [[1,0,0],[0,1,0]]
    def solve3(M):  # inverse of 3x3 via Gauss
        n=3; Mx=[r[:]+E(3,i) for i,r in enumerate(M)]
        for c in range(n):
            p=next(r for r in range(c,n) if Mx[r][c]!=zero); Mx[c],Mx[p]=Mx[p],Mx[c]
            iv=inv(Mx[c][c]); Mx[c]=[mul(iv,x) for x in Mx[c]]
            for r in range(n):
                if r!=c and Mx[r][c]!=zero:
                    fct=Mx[r][c]; Mx[r]=[add(a,neg(mul(fct,b))) for a,b in zip(Mx[r],Mx[c])]
        return [r[n:] for r in Mx]
    B={}
    for u in (1,2,3):
        CA=mm(C[u],A[u]); M=col(*([ [CA[i][0] for i in range(3)], [CA[i][1] for i in range(3)], f[u-1]]))
        Mi=solve3(M); T=[[one,zero,zero],[zero,one,zero]]; B[u]=mm(T,Mi)
    ok=all(mm(mm(B[u],C[t]),A[u])==([[one,zero],[zero,one]] if t==u else [[zero,zero],[zero,zero]]) for u in (1,2,3) for t in (1,2,3))
    def rank(M):
        M=[r[:] for r in M]; rk=0; rows=len(M); cols=len(M[0])
        for c in range(cols):
            p=next((r for r in range(rk,rows) if M[r][c]!=zero),None)
            if p is None: continue
            M[rk],M[p]=M[p],M[rk]; iv=inv(M[rk][c]); M[rk]=[mul(iv,x) for x in M[rk]]
            for r in range(rows):
                if r!=rk and M[r][c]!=zero:
                    fct=M[r][c]; M[r]=[add(a,neg(mul(fct,b))) for a,b in zip(M[r],M[rk])]
            rk+=1
        return rk
    x0=[one,one,one]
    D=col(*[[sum_(mul(C[t][i][k],x0[k]) for k in range(3)) for i in range(3)] for t in (1,2,3)])
    return ok, rank(D)
p=3
F3=(lambda a,b:(a+b)%p, lambda a,b:(a*b)%p, 0,1, lambda a:(-a)%p, lambda a:pow(a,p-2,p), range(3))
print("F3 lam=1: blocks ok, rank D(x0) =", run(F3,1))
# F4 elements 0,1,2=w,3=w+1 ; add = xor
MT=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
F4=(lambda a,b:a^b, lambda a,b:MT[a][b], 0,1, lambda a:a, lambda a:[None,1,3,2][a], range(4))
print("F4 lam=w: blocks ok, rank D(x0) =", run(F4,2))
print("F4 lam=1 (should break, lam=-1): ", run(F4,1))
