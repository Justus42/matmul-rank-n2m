from itertools import product
from collections import defaultdict

def profiles(m):
    r=5*m-1; x=5*r-24*m
    assert r == (24*m+6)//5  # ceil((24*m+2)/5) for m=9,10,11
    for v,g,d,e in product(range(x+1),repeat=4):
        h=x-v-g-2*d-2*e
        if h<0: continue
        z=3*m-8*x+10*g+15*d+15*e+5*h
        if z<0 or z%5: continue
        s=z//5; n=s+v
        if (s>0 and v<2) or (s>=2 and v<3): continue
        if d==0 and s>0 or s>3*g+6*d: continue
        yield v,g,d,e,h,n,s

def growth(m,pr):
    v,g,d,e,h,n,s=pr; S=2*m-1-g; rho=3*m-S
    # d=0 => u_i=psi=0, HP1 is direct (new linear-kernel test).
    # Every listed positive profile has s<=2, hence I=0.
    if n+3>3*v or (s and s>=3): return
    for k in range(n+3,min(m,3*v)+1):
        if d==0 and k!=3*n: continue
        if s==1 and k<8: continue  # hP2 cap h'P1 <= 1
        if s==2 and k!=9: continue # exact two-generator presentation
        for L in range(max(3*k-rho,10 if s else 6),
                       min(S,3*k-rho+h,n+5*v)+1):
            if s==2 and L!=14: continue
            yield k,L

def witnesses(m,pr,char,new,binary=False):
    v,g,d,e,h,n,s=pr; cap=g+2*d
    for k,L in growth(m,pr):
        # char=0 means every characteristic different from two.
        if new and d==0 and n==3 and char==2 and L<17: continue
        for q,p,eps,sig in product(range(g+d+1),range(g+d+1),
                                   range(cap+1),range(cap+1)):
            if d==0 and any((q,p,eps,sig)): continue
            if p>min(q,sig) or sig>d+p or s>2*(eps+sig): continue
            for nu,B,R,t in product(range(eps+1),range(n+1),
                                     range(min(eps,d)+1),range(s+1)):
                if B+R>min(n,eps+sig) or nu+sig>cap: continue
                if s>t+B or t>n-B: continue
                if 2*t>B+min(d,2*R,2*nu): continue
                if R==nu==0 and B==2*t and s>t: continue
                if char!=2 and sig>eps-nu: continue
                N=n-B
                # Generic directional closure: quotient of linear
                # relation space by V0^2 has dimension Lrel.
                Lrel=3*n-k-2*s
                if Lrel<0: continue
                extra=0 if Lrel<=2 else Lrel//2
                if new and eps+sig>B+R+h+extra: continue
                for u,us,aU,ab,eo,eta,dO in product(
                    range(g+d+q+1),range(d+q+1),range(d+1),
                    range(g+d+1),range(d+1),range(d+1),range(d+1)):
                    # us=dim(S cap U), ab=dim{x in U:b0*x in U}
                    if not max(0,u-g)<=us<=u: continue
                    if aU>min(d,us) or ab>u or ab>aU+g: continue
                    ell=g+d+q-u
                    ell0=g+dO+q-u if new else ell
                    if ell0<0 or d-aU>ell or nu>ell0: continue
                    if sig>us or eps-nu>us: continue
                    if p>us-aU: continue
                    if not max(0,sig+aU-us)<=sig-p<=aU: continue
                    if eo>min(d,2*R) or eta>eo: continue
                    if R==1 and aU==1 and eo!=1: continue
                    if aU==d and eta!=0: continue
                    if R==1 and d-aU>ell0: continue
                    if nu==0 and (B>2*u-ab or R>ab): continue
                    if 2*t>B+min(0 if aU==d else eo,2*nu): continue
                    if 6*N>L+h+3*B+3*eta-s: continue
                    qY=min(ell0,4*nu+h)
                    if nu>qY: continue
                    if eps+sig>2*u+ell0: continue
                    if new:
                        # linear E-syzygies inject into (EE|Omega) cap Z_H
                        if 3*N-eta>k: continue
                        j=max(0,3-B) if s==1 else 0
                        if j*(j-1)//2>eta: continue
                        # full U^2 pair saturation, W nonzero, minimality, FE
                        if s>0 and nu==0 and us==u and u in (1,2) and B+R==2*u:
                            continue
                        # D=c_lambda psi(H) is a line if u=1 and ab=1
                        if s>0 and nu==0 and u==1 and B==1 and ab==1:
                            continue
                        # s=0, g=0, k>=10: K' has no affine annihilator.
                        # Full line saturation or B=4 saturation is impossible.
                        if s==0 and n==4 and g==0 and k>=10 and nu==0 and us==u:
                            if (u==1 and B+R==2) or (u==2 and B==4 and R==0):
                                continue
                        # gradient on the two-generator polynomial module
                        if s==2 and (R==0 or aU==1):
                            Gmax=R+qY
                            if N>=3 and Gmax < (2 if char==2 else 3): continue
                            if char!=2 and N>=2 and Gmax<1: continue
                    delta=min(2*v+B,2*N,h+v+B) if char==2 else 0
                    if d==0: delta=min(delta,h)
                    if char==2 and new:
                        if s==1: delta=min(delta,3,16-L)
                        if s==2: delta=min(delta,3*n-L)
                        if s==0 and n==4 and k==11 and h==0:
                            delta=0 # one primitive linear relation
                    if binary: delta=0
                    if 6*N>L+qY+3*eo+delta: continue
                    yield (k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO)


from collections import Counter
pr=(4,0,1,0,0,4,0)
rows=list(witnesses(11,pr,2,True,True))
assert len(rows)==306
hist0=Counter((a[10]+a[2]+a[16],a[10],a[16],a[2]) for a in rows)
def excluded(a):
    k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO=a
    D=u+dO+q
    return D<=1 or (D==2 and B==2 and R==0 and (L<10 or (u==0 and k>=10)))
left=[a for a in rows if not excluded(a)]
print("Delta, u, dOmega, qOmega: Opus -> after older Gram exclusions")
def new_excluded(a):
    k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO=a
    if k<10 or nu: return False
    return (u==1 and ab==1 and (B,R)==(1,0)) or (u==2 and (B,R)==(3,1))
after=[a for a in left if not new_excluded(a)]
assert len(after)==284
print("New generic normalizer deletions",sorted(Counter((a[10]+a[2]+a[16],a[10],a[16],a[2]) for a in left if new_excluded(a)).items()))
hist=Counter((a[10]+a[2]+a[16],a[10],a[16],a[2]) for a in left)
for key in sorted(hist0):
    print(key,hist0[key],hist[key], sorted(Counter(a[0] for a in left if (a[10]+a[2]+a[16],a[10],a[16],a[2])==key).items()))
print("total",len(rows),len(left))
for u in (1,2):
    ds=[d for d in product(range(22),repeat=3)
        if tuple(sorted(d))==d and sum(d)==21-u and min(d)>=6-u]
    print("u",u,"pure colors",ds,"Y colors",[tuple(sorted(21-u-x for x in d)) for d in ds])

from itertools import combinations
# GF(2^10), t^10+t^3+1. All checked minors have degree <= 9.
# The powers of t visit the 1023 nonzero elements (checked below).
ex=[]; log={}
v0=1
for i in range(1023):
    assert v0 not in log
    ex.append(v0); log[v0]=i
    v0<<=1
    if v0&1024: v0^=1033
assert v0==1 and len(log)==1023
ex+=ex
def mul(x,y):
    return ex[log[x]+log[y]] if x and y else 0
inv={x:ex[1023-log[x]] for x in log}
def rk(vecs):
    base={}
    for vv in vecs:
        v=list(vv)
        for i in range(len(v)):
            x=v[i]
            if x:
                if i not in base:
                    base[i]=[mul(inv[x],y) for y in v]; break
                v=[y^mul(x,z) for y,z in zip(v,base[i])]
    return len(base)
def dot(a,b):
    return (a&b).bit_count()%2
AA=[(p,q) for p in range(1,8) for q in range(1,8) if p!=q]
P=[(1,)+tuple(((p>>i)&1)^(((q>>i)&1)<<1) for i in range(3)) for p,q in AA]
N=[next(n for n in range(1,8) if not dot(n,p) and not dot(n,q)) for p,q in AA]
C=[tuple(x if (n>>i)&1 else 0 for i in range(3) for x in v) for n,v in zip(N,P)]
def flats(depth):
    out=set()
    for I in combinations(range(42),depth):
        vs=[P[i] for i in I]
        if rk(vs)==depth:
            out.add(tuple(j for j in range(42) if rk(vs+[P[j]])==depth))
    return out
lines=flats(2)
print("lines sizes", sorted(Counter(map(len,lines)).items()))
for I in lines:
    if len(I)>2:
        assert len(I)==4 and len(set(N[i] for i in I))==4
        assert rk([C[i] for i in I])==4
print("large lines: full column rank")
planes=flats(3)
print("plane sizes", sorted(Counter(map(len,planes)).items()))
print("plane signatures (size,M-rank)", sorted(Counter((len(I),rk([C[i] for i in I])) for I in planes).items()))

# All smaller regular flats have independent M columns, making every group a coloop.
# Only deficient maximal planes can give a surviving support of more than 3 factors.
def e_coloop(I,j):
    return tuple(int(k==j) for k in range(len(I)))
def combined(I):
    rr=rk([C[i] for i in I])
    cols=[j for j in range(len(I)) if rk([C[i] for k,i in enumerate(I) if k!=j])<rr]
    p_rows=list(zip(*(P[i] for i in I)))
    return rk(p_rows+[e_coloop(I,j) for j in cols])
sup=set()
for I in planes:
    if rk([C[i] for i in I])==len(I): continue
    for d in range(4,len(I)+1):
        for J in combinations(I,d):
            if combined(J)<=3: sup.add(J)
print("Delta=3: allowed support sizes >3 under moment/coloop tests",sorted(Counter(map(len,sup)).items()))
print("Delta=3 by support size and distinct raw lines", sorted(Counter((len(I),len({N[i] for i in I})) for I in sup).items()))
for I in planes:
    if len(I)==12:
        first=Counter(N[i] for i in I)
        assert sorted(first.values())==[2]*6

# Polynomial cross ratios, x=T, y=T^7; bidegrees <=6.
def pmul(a,b):
    ans=0
    while b:
        if b&1: ans^=a
        a<<=1;b>>=1
    return ans
def ev_lin(a):
    return ((a&1) + ((a&2)<<0) + ((a&4)<<5))
def det(v,w):
    return pmul(v[0],w[1])^pmul(v[1],w[0])
def pp(*terms):
    out=1
    for a in terms: out=pmul(out,a)
    return out
S=[(ev_lin(a),ev_lin(b)) for a,b in AA]
T=[(((n>>1)&1)^((n&1)<<1),((n>>2)&1)^((n&1)<<7)) for n in N]
A=[i for i in range(42)]
DS={(i,j):det(S[i],S[j]) for i,j in combinations(A,2)}
DT={(i,j):det(T[i],T[j]) for i,j in combinations(A,2)}
def good4(J):
    i,j,k,l=J; a=(i,j); b=(k,l); c=(i,k); d=(j,l)
    return pp(DS[a],DS[b],DT[c],DT[d])==pp(DT[a],DT[b],DS[c],DS[d])
G={J for J in combinations(A,4) if len({N[i] for i in J})==4 and good4(J)}
print("cross-ratio 4-sets",len(G))
for d in range(5,8):
    G={J+(i,) for J in G for i in range(J[-1]+1,42)
       if len({N[j] for j in (*J,i)})==d and
       all(good4((*K,i)) for K in combinations(J,3))}
    print("cross-ratio",d,"sets",len(G))

good_sets={J for J in combinations(A,4) if len({N[i] for i in J})==4 and good4(J)}
print("cross-ratio 4-sets, projective span rank",sorted(Counter(rk([P[i][1:] for i in J]) for J in good_sets).items()))
