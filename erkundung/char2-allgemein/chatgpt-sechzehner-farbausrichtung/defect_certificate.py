"""Fixed rank certificates beyond MRD: normal-missing-space price and affine density."""
from mrd_certificate import *
def H4():
    d,E,Z,obs=scalar()
    H=[17,34,28,1];assert rank(H)==4
    rows=[xor(Z[j]for j in range(6)if a>>j&1)for a in null(H,6)]
    Q=[inter(W,null(rows,d),d)for W in E]
    Q=prune(Q,d);Q,d,obs=compress(Q,d,obs)
    assert d==13 and set(map(len,Q))=={7}
    Q,d,z=lift(Q,d);assert z==1
    Q=prune(Q,d);Q,d,obs=compress(Q,d,obs)
    assert d==15 and set(map(len,Q))=={6}
    N=[basis(x for e in ids for x in Q[e])for ids in NF]
    K=[null(A,d)for A in N]
    assert list(map(len,K))==[1]*7 and rank(sum(K,[]))==7
    U=null(sum(K,[]),d)
    assert len(U)==8 and all(not inter(A,U,d)for A in Q)
    print('H4: seven missing normal functionals; common slice dim 8 meets every frame trivially')
    # The seven missing functionals also detect the 1-dimensional quotient H4/H3.
    d0,E0,Z0,a0=scalar()
    p=next(x for x in null(H[:3],6)if (x&H[3]).bit_count()%2)
    l=xor(Z0[j]for j in range(6)if p>>j&1)
    Q0=[inter(W,null(rows,d0),d0)for W in E0]
    Q0=prune(Q0,d0,False);Q0,d0,O=compress(Q0,d0,[l]+a0)
    Q0,d0,z0=lift(Q0,d0);Q0=prune(Q0,d0,False);Q0,d0,O=compress(Q0,d0,O)
    K0=[null(basis(x for e in ids for x in Q0[e]),d0)[0]for ids in NF]
    assert xor(K0)==O[0]
    print('H4: quotient observable equals sum of seven normal functionals')

def affine_density():
    # 3 copies of scalar S; 9 rows in (const,coordinate1,coordinate2,coordinate3)
    RR=[]
    for t in range(3):
        R=[[0]*4 for _ in range(3)]
        k=6*t
        for i in range(3):
            for j in range(i,3):
                if i==j:R[i][0]|=1<<k;R[i][i+1]|=1<<k
                else:R[i][j+1]|=1<<k;R[j][i+1]|=1<<k
                k+=1
        RR+=R
    def rs(c,j):return xor(RR[i][j]for i in range(9)if c>>i&1)
    C=[44,370,176,271]
    W=null([rs(c,j)for c in C for j in range(4)],18)
    B=[129,450,388,456,208,96]
    assert len(W)==2 and len(B)==6
    assert all(not((rs(c,j)&w).bit_count()%2)for j in range(1,4)for w in W for c in B)
    V=[sum(((rs(c,0)&w).bit_count()%2)<<i for i,w in enumerate(W))for c in B]
    assert rank(V)==2
    print('affine density: 3 copies -> 4 row sums; scalar kernel dim 2 detected by pure constants')
    # Negative control: omit the constant restriction, 3×3 symmetric space ratio 2.
    # Actual scalar template P⊗(a+Xp), a separate basis coordinate or zero.
    for a0,m in [(8,4),(1,3),(0,3)]:
        D=basis(ten(p,a0^p,m)for p in range(1,8))
        print('affine template a,m,rank',a0,m,len(D))
    assert rank(ten(p,p,3)for p in range(1,8))==6

def main():
    H4()
    affine_density()
    price_controls()
if __name__=='__main__':main()
