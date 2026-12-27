from itertools import product
from collections import defaultdict
t=[0,0,1,2,3]
A=[3,5,7,15]
B=[2,5,14,7,14]
C=[7,1,7,13,13]
n=len(t); r=len(A)
def factors(A,B,C):
    return [([int(a>>k&1) for k in range(4)],
             [int(b>>s&1) for b in B],
             [int(c>>s&1) for c in C]) for s,a in enumerate(A)]
def restore(R,mod=2):
    # coordinates y_(j,k) and z_(i,k), order index 2*k+j or 2*k+i.
    n=len(t)
    def place(vec,axis):
        ans=[0]*(2*n)
        for k,v in enumerate(vec):
            i,j=divmod(t[k],2)
            ans[2*k+(j if axis==0 else i)]=v
        return ans
    out=[(a,place(b,0),place(c,1)) for a,b,c in R]
    # residual D, compute the unwanted entries and assign them
    # to one of the two allowed wildcard legs; then subtract them
    # through the restored private terms.
    M=[[[sum(a[p]*b[k]*c[l] for a,b,c in R) for l in range(n)] for k in range(n)] for p in range(4)]
    W=[[0]*n for _ in range(n)]  # private z from layer k, free C_l
    U=[[0]*n for _ in range(n)]  # private y from layer l, free B_k
    for p,k,l in product(range(4),range(n),range(n)):
        err=M[p][k][l]-(k==l and p==t[k])
        if mod:err%=mod
        if p==t[k]^2: W[k][l]=err
        elif p==t[l]^1: U[k][l]=err
        else: assert err==0,(p,k,l,err)
    for k in range(n):
        i,j=divmod(t[k],2)
        a=[int(p==t[k]^2) for p in range(4)]
        b=[0]*(2*n);b[2*k+j]=1
        c=place([-x for x in W[k]],1);c[2*k+(i^1)]=1
        out.append((a,b,c))
    for l in range(n):
        i,j=divmod(t[l],2)
        a=[int(p==t[l]^1) for p in range(4)]
        b=place([-U[k][l] for k in range(n)],0);b[2*l+(j^1)]=1
        c=[0]*(2*n);c[2*l+i]=1
        out.append((a,b,c))
    if mod:out=[tuple([v%mod for v in x] for x in term) for term in out]
    return out
def check(out,mod=2):
    for p,y,z in product(range(4),range(2*n),range(2*n)):
        i,j=divmod(p,2); k,jj=divmod(y,2); l,ii=divmod(z,2)
        target=int(k==l and j==jj and i==ii and p!=(t[k]^3))
        v=sum(a[p]*b[y]*c[z] for a,b,c in out)
        assert ((v-target)%mod==0 if mod else v==target),(p,y,z,v,target)
    print("verified",len(out),"terms; coefficients",4*(2*n)**2,"mod",mod)
def main():
    out=restore(factors(A,B,C))
    check(out)
    for idx,term in enumerate(out,1):print(idx,*(''.join(map(str,v)) for v in term))
if __name__=="__main__":main()
