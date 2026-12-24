"""Exact local exterior-algebra and raw syzygy tests."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import ff_frames as f
from itertools import product
from collections import Counter
def cross(a,b):
    return [f.mul(a[(i+1)%3],b[(i+2)%3])^f.mul(a[(i+2)%3],b[(i+1)%3]) for i in range(3)]
def ten(a,b):return [f.mul(x,y) for x in a for y in b]
E=[[int(i==j) for i in range(3)] for j in range(3)]
def wedge_map(a,b,c,d):
    return f.dot(cross(a,b),cross(c,d))
def local_check():
    for field in ((0,1),(0,1,188,189)):
        V=list(product(field,repeat=3))
        # contraction on basis vectors verifies multilinear square identity.
        for a,b,c,d in product(E,repeat=4):
            assert wedge_map(a,b,c,d)==f.mul(f.dot(a,c),f.dot(b,d))^f.mul(f.dot(a,d),f.dot(b,c))
        # verify cup-cap bigon coefficient 2 in characteristic two
        for a in E:
            out=[0]*3
            for b,c in product(E,repeat=2):
                out=f.xor(out,f.scale(f.dot(a,cross(b,c)),cross(b,c)))
            assert out==[0]*3
        # exact local cross syzygy in degree 1. Scalar normalization via rank,
        # no division by the factor 2.
        hist=Counter()
        for a,b in product(V,repeat=2):
            rk=f.rank([a,b],3)
            if not rk:continue
            columns=[cross(a,e)+cross(b,e) for e in E]
            # equations on T=t0*z0+t1*z1: a.t0=0, b.t1=0, a.t1+b.t0=0.
            eq=[list(a)+[0]*3,[0]*3+list(b),list(b)+list(a)]
            if rk==1:
                if any(a):p=a;idx=next(i for i,x in enumerate(a) if x); k=[1,f.div(b[idx],a[idx])]
                else:p=b;k=[0,1]
                extra=[[0]*6 for _ in range(3)]
                for i in range(3):extra[i][i]=k[1];extra[i][i+3]=k[0]
                eq+=extra
            dim=6-f.rank(eq,6);r=f.rank(columns,6)
            assert all(f.dot(row,c)==0 for row in eq for c in columns)
            assert r==dim==(2 if rk==1 else 3)
            # homogeneous quadratics ell(z)×P(z) kernel, compare explicit
            # 3-vector coeffs s^2,st,t^2; rank2 null exactly scalar ell.
            C=[cross(a,e)+cross(b,e)+[0]*3 for e in E]+[[0]*3+cross(a,e)+cross(b,e) for e in E]
            qrank=f.rank(C,9)
            assert qrank==(4 if rk==1 else 5)
            hist[(rk,r,qrank)]+=1
        print('local field',len(field),dict(sorted(hist.items())))
def alg_stats():
    t=188
    for p in sorted(f.D.glob('3x*.json')):
        m,ts=f.load(p,t);f.brent(m,ts)
        n=len(ts)
        Omega=[];K1cols=[];K0cols=[];Acols=[]
        for i,(a,b,c) in enumerate(ts):
            v=list(a[::2]);w=list(a[1::2])
            rk=f.rank([v,w],3)
            assert rk
            # local linear syzygies parameterized by exterior product with a fixed 3-vector
            local=f.basis([cross(v,e)+cross(w,e) for e in E],6)
            assert len(local)==(3 if rk==2 else 2)
            K1cols.extend(ten(col,c) for col in local)
            if rk==2:
                Omega.append(i);K0cols.append(ten(cross(v,w),c))
            Acols.append(ten(a,c))
        k1=len(K1cols)-f.rank(K1cols,18*m)
        k0=len(K0cols)-f.rank(K0cols,9*m)
        ka=n-f.rank(Acols,18*m)
        # actual right slice J plus K_A: multiplication decoding prohibits intersection.
        aK=f.ker(f.transpose(Acols),n)
        for z in (2,3,5,11):
            J=[[f.mul(z,b[j])^b[m+j] for _,b,_ in ts] for j in range(m)]
            assert f.rank(J+aK,n)==m+ka
        # common polynomial kernel H0
        W=[]
        for i,j in product(range(3),range(m)):
            co=[]
            for a,b,c in ts:
                av=list(a[::2]);aw=list(a[1::2])
                U=f.scale(b[m+j],E[i]);V=f.scale(b[j],E[i])
                co+=cross(av,U)+f.xor(cross(av,V),cross(aw,U))+cross(aw,V)
            W.append(co)
        c0=3*m-f.rank(W,9*n)
        print(p.name,'Brent OK','Omega',len(Omega),'K0',k0,'K1',k1,'H0',c0,'K_A',ka,'K_A meet J=0 (4 frames)')
def nonvacuous():
    # Add two identical rank-one products to the binary HK3 algorithm.
    # This preserves Brent in characteristic two; it is deliberately not minimal.
    m,ts=f.load(next(f.D.glob('*hk3.json')),188)
    t=next(t for t in ts if f.rank([t[0][::2],t[0][1::2]],3)==1)
    ts=ts+[t,t];f.brent(m,ts)
    n=len(ts);K1=[];K0=[];AC=[]
    for a,b,c in ts:
        a0=list(a[::2]);a1=list(a[1::2])
        local=f.basis([cross(a0,e)+cross(a1,e) for e in E],6)
        K1.extend(ten(col,c) for col in local)
        if f.rank([a0,a1],3)==2:K0.append(ten(cross(a0,a1),c))
        AC.append(ten(a,c))
    k1=len(K1)-f.rank(K1,18*m);k0=len(K0)-f.rank(K0,9*m)
    AK=f.ker(f.transpose(AC),n)
    assert k1>0 and len(AK)>0
    for z in (2,3,5,11):
        J=[[f.mul(z,b[j])^b[m+j] for _,b,_ in ts] for j in range(m)]
        assert f.rank(J+AK,n)==m+len(AK)
    print('nonminimal duplicate control','Brent OK','K0',k0,'K1',k1,'K_A',len(AK),'K_A meet J=0')
if __name__=='__main__':
    local_check();alg_stats();nonvacuous()
