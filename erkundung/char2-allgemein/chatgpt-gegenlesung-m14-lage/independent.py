#!/usr/bin/env python3
"""Independent DIM elimination and dual-map counting of Adm, no imports from Opus."""
from collections import Counter
from itertools import product, combinations

def rows(m):
    # Eliminate h and s instead of seven-variable brute force.
    x=m-5
    R=[]
    for g,d,e in product(range(x+1),repeat=3):
        for v in range(x+1):
            h=x-v-g-2*d-2*e
            s=3-v+g+d+e
            if min(h,s)>=0:
                R.append((v,g,d,e,h,v+s,s))
    return sorted(R)

def stages(m):
    R=rows(m)
    result=[R]
    # Explicit existence of w in the growth budget; no piecewise cubic formula.
    R=[p for p in R if any(3*p[6]-w<=p[1]+2*p[2]
           for w in range(p[6]+1)
           if w==0 or (w==1 and p[6]>=3) or (w>=2 and p[6]>=w+3))]
    result.append(R)
    for f in [lambda p:p[2]!=0 or 3*p[5]<=m,
              lambda p:p[6]==0,
              lambda p:p[2]!=0 or 6*p[5]<=2*m-1-p[1],
              lambda p:2*p[1]<=p[2]+p[3]]:
        R=[p for p in R if f(p)]
        result.append(R)
    return result

expected={12:[112,6,5,4,2,2],13:[162,10,7,5,5,3],14:[225,15,10,7,7,5],15:[305,21,17,11,8,5]}
for m in expected:
    t=stages(m)
    count=list(map(len,t))
    assert count==expected[m]
    print("m =",m,"counts =",count)
    for p in t[-1]: print("  ",p)
    # Independent filtering of s=0 profiles via h=m-8-2g-3(d+e), n=3+g+d+e.
    alt=[]
    for g,d,e in product(range(m-5+1),repeat=3):
        h=m-8-2*g-3*(d+e); n=3+g+d+e
        if h<0 or 2*g>d+e: continue
        if d==0 and (3*n>m or 6*n>2*m-1-g): continue
        alt.append((n,g,d,e,h,n,0))
    assert sorted(alt)==t[-1]
    if m in (12,13): assert max(p[5] for p in t[-1])==4

# Work on phi: U -> A, not on all S.  Use the annihilator's unique RREF.
# For F4: z^2=z+1.  Field product done via explicit two-bit formula.
def mul(a,b,q):
    if q==2: return a*b
    a0,a1=a&1,a>>1; b0,b1=b&1,b>>1
    return (a0*b0 ^ a1*b1) | ((a0*b1 ^ a1*b0 ^ a1*b1)<<1)

def canon(mat,q,n):
    X=[list(v) for v in mat]; k=0
    for j in range(n):
        i=next((i for i in range(k,len(X)) if X[i][j]),None)
        if i is None: continue
        X[k],X[i]=X[i],X[k]
        inv=next(y for y in range(1,q) if mul(y,X[k][j],q)==1)
        X[k]=[mul(inv,x,q) for x in X[k]]
        for i in range(len(X)):
            if i==k: continue
            c=X[i][j]
            X[i]=[x^mul(c,y,q) for x,y in zip(X[i],X[k])]
        k+=1
    return tuple(tuple(r) for r in X[:k])

def dual(phi,q,j):
    # coordinate ordering here: U first, A second (different from adm.py).
    R=[]
    for i,k in combinations(range(3),2):
        r=[0]*(3*j)
        for a in range(j):
            r[3*a+i]=phi[3*a+k]
            r[3*a+k]=phi[3*a+i]
        R.append(r)
    return canon(R,q,3*j)

def gaussian(n,k,q):
    u=v=1
    for i in range(k):
        u*=q**(n-i)-1
        v*=q**(k-i)-1
    assert u%v==0
    return u//v

for q in (2,4):
    ctr=Counter(); kernels=Counter()
    for phi in product(range(q),repeat=6):
        r=len(canon([phi[:3],phi[3:]],q,3))
        D=dual(phi,q,2)
        assert len(D)==(0,2,3)[r]
        ctr[r]+=1
        if r==1: kernels[D]+=1
    assert set(kernels.values())=={q-1}
    hit=len(kernels)
    assert hit==gaussian(3,1,q)*gaussian(2,1,q)
    total=gaussian(6,4,q)
    print("GF",q,"phi rank counts",sorted(ctr.items()),
          "S dim4 Adm histogram",{0:total-hit,1:hit},
          "S dim5",{0:gaussian(6,5,q)})
    assert (total,hit)==({2:(651,21),4:(93093,105)}[q])

# Pair counting using actual stronger u <= dOmega + q; enumerate bounds.
for n,d in ((4,1),(5,1),(5,2)):
    hmax=min(14,3*n)
    fs=[]
    for dO,q in product(range(d+1),repeat=2):
        for u in range(max(0,3*n-hmax),dO+q+1):
            kh=max(n+3,3*n-u)
            if kh>hmax: continue
            y=54-u-dO-q; CY=27+d-u-dO
            beta=2*y-3*CY; pi=27-beta
            assert pi==3*d-u-dO+2*q
            fs.append((u,dO,q,pi,kh))
    print("pairs n,d =",n,d,"max pi",max(x[3] for x in fs),
          "min kH",min(x[4] for x in fs),"max u",max(x[0] for x in fs),
          "extremal tuples",[x for x in fs if x[3]==max(y[3] for y in fs)])
    assert max(x[3] for x in fs)=={(4,1):5,(5,1):4,(5,2):9}[n,d]

for m in (13,14):
    beta=2*m-4
    Q=3*m-beta-1
    ceil=lambda x:(x+1)//2
    b0,b1=ceil(Q-6),ceil(Q-1)
    splits=[(a,b,beta-a-b) for a in range(beta+1) for b in range(beta+1)
            if a>=b0 and b>=b1 and beta-a-b>=b1 and max(b,beta-a-b)>=10]
    print("conditional balance",m,"beta",beta,"Q",Q,"b0,b12",b0,b1,
          "price",b0+b1+10,"splits",splits,"pi5 hull",2*m,"price",28)
    assert splits==([] if m==13 else [(6,8,10),(6,10,8)])
print("All independent checks passed.")

