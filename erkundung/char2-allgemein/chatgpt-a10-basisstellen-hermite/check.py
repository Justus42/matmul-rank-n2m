#!/usr/bin/env python3
"""Exact finite-field checks for the rank-one mixed-column lemma.
No test of existence of a Brent decomposition.
"""
from itertools import product
from random import Random

def dot(a,b,p): return sum(x*y for x,y in zip(a,b))%p
def cross(a,b,p):
    return tuple((a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3])%p for i in range(3))
def proj(p):
    for i in range(3):
        for t in product(range(p),repeat=2-i):
            yield (0,)*i+(1,)+t
def rankker(rows,n,p):
    R=[[x%p for x in row] for row in rows]
    piv=[]
    for j in range(n):
        k=len(piv)
        h=next((i for i in range(k,len(R)) if R[i][j]),None)
        if h is None: continue
        R[k],R[h]=R[h],R[k]
        inv=pow(R[k][j],-1,p)
        R[k]=[x*inv%p for x in R[k]]
        for i in range(len(R)):
            if i!=k and R[i][j]:
                c=R[i][j]; R[i]=[(x-c*y)%p for x,y in zip(R[i],R[k])]
        piv.append(j)
    basis=[]
    for j in range(n):
        if j in piv: continue
        z=[0]*n;z[j]=1
        for i,k in enumerate(piv): z[k]=-R[i][j]%p
        basis.append(z)
    return len(piv),basis
def rank(rows,p,n=None):
    if not rows:return 0
    return rankker(rows,len(rows[0]) if n is None else n,p)[0]
def rawbases(p):
    for n in proj(p):
        a,b=rankker([n],3,p)[1]
        yield tuple(a),tuple(b),cross(a,b,p)
def theta_rows(A,p,lines):
    # F = X0*A(X), ell = X1, h has three coordinates.
    # G(a)=x,G(b)=-y. Conditions on all binary coefficients.
    rows=[]; residual=0; cnt=0
    for a,b,n in lines:
        aa=[dot(a,col,p) for col in zip(*A)]
        bb=[dot(b,col,p) for col in zip(*A)]
        equations=[[a[0]*t for t in aa]+[-a[1],0],
                   [a[0]*v+b[0]*u for u,v in zip(aa,bb)]+[-b[1],a[1]],
                   [b[0]*t for t in bb]+[0,b[1]]]
        for sol in rankker(equations,5,p)[1]:
            h=sol[:3];x,y=sol[3:]
            # Independent point expansion, also catches the middle term in char2.
            assert all(dot(row,sol,p)==0 for row in equations)
            for s,t in ((1,0),(0,1),(1,1)):
                v=[(s*u+t*w)%p for u,w in zip(a,b)]
                assert (v[0]*sum(v[i]*dot(A[i],h,p) for i in range(3))-
                        v[1]*(s*x-t*y))%p==0
            c=(b[1]*x-b[0]*dot(aa,h,p))%p
            lin=(n[2]*dot(A[1],h,p)-n[1]*dot(A[2],h,p))%p
            rem=(c-lin)%p
            assert rem == (n[1]*dot(A[2],h,p)%p if n[2]==0 else 0)
            if rem:
                assert n[1] and n[2]==0 and n[0] and dot(A[2],h,p)
            cnt+=1;residual+=bool(rem)
            rows.append((tuple(u*v%p for u in n for v in h),c,n))
    return rows,cnt,residual

def family(p,exhaustive,count=0):
    lines=list(rawbases(p)); rng=Random(1701+p)
    mats=product(range(p),repeat=9) if exhaustive else (tuple(rng.randrange(p) for _ in range(9)) for _ in range(count))
    totals=[0,0,0,0,0]; maxgain=0;pos=None;double=0
    for flat in mats:
        A=[flat[i:i+3] for i in (0,3,6)]
        rows,cnt,res=theta_rows(A,p,lines)
        N=[list(z) for z,_,_ in rows];T=[list(z)+[c] for z,c,_ in rows]
        gain=rank(T,p)-rank(N,p); assert gain in (0,1)
        if not any(A[2]):
            double+=1;assert gain==0 and res==0
        totals[0]+=1;totals[1]+=cnt;totals[2]+=res;totals[3]+=gain
        if gain and pos is None: pos=flat
        if gain:
            # Remove all but one of the eligible pencil lines (including
            # arbitrary h and completion coordinates on every remaining line).
            # Radial ell=X1 stays. Direction counts use normalized normals.
            keys={norm(n,p) for _,_,n in rows if n[2]==0 and n[0]!=0}
            assert len(keys)>=2
            # Test every one-line restriction; all other lines are left intact.
            for keep in sorted(keys):
                rr=[(z,c) for z,c,n in rows if n[2] or not n[0] or norm(n,p)==keep]
                assert rank([list(z)+[c] for z,c in rr],p)==rank([list(z) for z,c in rr],p)
                totals[4]+=1
    print(f'F{p}: matrices={totals[0]}, local basis rows={totals[1]}, nonzero residuals={totals[2]}, rank increments={totals[3]}, double-root cases={double}, one-line ablations={totals[4]}')
    if pos:print(' first positive rank-increment A=',pos)
    return pos

def norm(n,p):
    z=next(x for x in n if x)
    return tuple(x*pow(z,-1,p)%p for x in n)

MON=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
# Exact data from AF appendix A (commit 3478d...; coordinates reordered only as lists).
F7=[[[0,0,1,0,0,5],[0,0,1,0,0,1],[0,0,1,0,0,2]],[[0,4,0,5,6,4],[0,2,0,2,2,6],[0,0,5,0,4,5]]]
DATA7=[
((1,0,0),(0,1,0),(0,0,1,0,0)),
((1,0,0),(0,1,6),(5,3,3,3,1)),
((1,0,0),(0,1,5),(5,0,5,1,0)),
((1,0,0),(0,1,5),(4,0,3,0,1)),
((1,0,0),(0,1,4),(0,3,0,5,1)),
((1,0,0),(0,1,3),(5,4,3,1,0)),
((1,0,6),(0,1,6),(0,6,0,6,1)),
((1,0,4),(0,1,5),(1,0,0,2,1)),
((1,0,4),(0,1,1),(5,3,3,3,1)),
((1,0,3),(0,1,1),(0,0,3,4,1)),
((1,0,2),(0,1,6),(3,0,6,2,1))]
def fsval(F,P,p):return tuple(dot(row,[P[i]*P[j] for i,j in MON],p) for row in F)
def f7():
    p=7;N=[];T=[];normals=[]
    for a,b,sol in DATA7:
        h=sol[:3];x,y=sol[3:];n=cross(a,b,p)
        normals.append(norm(n,p))
        th=[]
        for i,F in enumerate(F7,1):
            # binary coefficients, independently computed with bilinear lift
            B=lambda u,v:dot(h,[dot(row,[u[k]*v[l] for k,l in MON],p) for row in F],p)
            assert B(a,a)==a[i]*x%p
            assert (B(a,b)+B(b,a))%p==(b[i]*x-a[i]*y)%p
            assert B(b,b)==-b[i]*y%p
            th.append((b[i]*x-B(b,a))%p)
        row=[u*v%p for u in n for v in h]; N.append(row);T.append(row+th)
    assert rank(N,p)==9 and rank(T,p)==11
    # In the quotient by normal columns, a group supports a mixed class iff
    # the corresponding mixed column lies in the span of N and the unit vectors.
    NC=list(map(list,zip(*N)));TC=list(map(list,zip(*T)))[9:]
    def support(ell,inds):
        vec=[(ell[0]*a+ell[1]*b)%p for a,b in zip(*TC)]
        units=[[int(k==j) for k in range(11)] for j in inds]
        return rank(NC+units+[vec],p)==rank(NC+units,p)
    pts=[]
    for P in proj(p):
        f1,f2=[fsval(F,P,p) for F in F7]
        kap=[(P[2]*a-P[1]*b)%p for a,b in zip(f1,f2)]
        if any(kap):continue
        radial=norm((0,P[2],-P[1]%p),p) if P[1:]!=(0,0) else None
        through=sorted({n for n in normals if dot(n,P,p)==0})
        if radial:
            nonrad=[n for n in through if n!=radial]
            assert len(nonrad)>=2
            for forbidden in nonrad:
                ids=[i for i,n in enumerate(normals) if n in nonrad and n!=forbidden]
                assert support(radial[1:],ids)
            # Formal derivative of kappa, valid also in characteristic 2.
            dF=[]
            for F in F7:
                dF.append([[dot(row,[(int(k==j)*P[l]+int(l==j)*P[k])%p for k,l in MON],p) for row in F] for j in range(3)])
            Jac=[[((int(j==2)*f1[i]+P[2]*dF[0][j][i])-(int(j==1)*f2[i]+P[1]*dF[1][j][i]))%p for i in range(3)] for j in range(3)]
            jr=rank(Jac,p);assert jr==2
            pts.append((P,len(through),len(nonrad),jr))
        else:
            assert f1==f2==(0,0,0)
            # P*: every possible ell and every possible f in its pencil.
            for ell in proj(p):
                if ell[0] or ell not in through:continue
                for f in through:
                    if f==ell:continue
                    ids=[i for i,n in enumerate(normals) if n in through and n not in (ell,f)]
                    assert support(ell[1:],ids)
            print('AF GF7 P*: distinct special lines=',len(through),'terms=',sum(n in through for n in normals))
    print('AF GF7: normal/Theta ranks 9/11; nonbase common F7 zeros (point, lines, nonradial, Jacobian rank):',pts)
    print('All actual quotient-support tests on AF GF7 passed; no Y completion asserted.')

def local_full(F,p):
    rows=[]
    for a,b,n in rawbases(p):
        basis_a=[a[i]*a[j] for i,j in MON];basis_b=[b[i]*b[j] for i,j in MON]
        basis_ab=[a[i]*b[j]+b[i]*a[j] for i,j in MON]
        eq=[]
        for i,Q in enumerate(F,1):
            for basis,x,y in ((basis_a,-a[i],0),(basis_ab,-b[i],a[i]),(basis_b,0,b[i])):
                eq.append([dot(r,basis,p) for r in Q]+[x,y])
        for hxy in rankker(eq,5,p)[1]:
            h=hxy[:3];x,y=hxy[3:]
            th=[(b[i]*x-dot(h,[dot(r,[b[k]*a[l] for k,l in MON],p) for r in Q],p))%p for i,Q in enumerate(F,1)]
            rows.append([u*v%p for u in n for v in h]+th)
    return rank([r[:9] for r in rows],p),rank(rows,p)

def times_x(i,vecs):
    return [[sum(v[j] for j in range(3) if tuple(sorted((i,j)))==mon) for mon in MON] for v in vecs]
def factor_mutants():
    for p in (2,3,5,7):
        rng=Random(702+p);mx=[0,0]
        for _ in range(100):
            A=[[rng.randrange(p) for _ in range(3)] for _ in range(3)]
            B=[[rng.randrange(p) for _ in range(3)] for _ in range(3)]
            r=local_full([times_x(0,A),times_x(0,B)],p)
            assert r[1]==r[0] # both mixed columns vanish modulo normals
            mx=[max(a,b) for a,b in zip(mx,r)]
        # kappa = (X0 X1 + X2^2)*X, 2-dimensional or higher gcd.
        eye=[[int(i==j) for i in range(3)] for j in range(3)]
        conic=local_full([times_x(2,eye),times_x(0,[[-v for v in row] for row in eye])],p)
        assert conic[0]<=6
        # common factor through basepoint X1, one mixed relation identically zero.
        radial=local_full([[[0]*6 for _ in range(3)],times_x(0,eye)],p)
        assert radial[1]<11
        print(f'F{p}: 100 common-line mutants max ranks={tuple(mx)}, conic={conic}, radial={radial}')

if __name__=='__main__':
    family(2,True)
    family(3,True)
    family(5,False,300)
    family(7,False,300)
    factor_mutants()
    f7()
