from itertools import product,combinations
def rank(rows):
    B={}
    for v in rows:
        while v:
            i=v.bit_length()-1
            if i not in B:B[i]=v;break
            v^=B[i]
    return len(B)
def mon(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]
def ev(p,mons):
    return sum(1<<j for j,e in enumerate(mons)
               if all(x==0 or ((p>>i)&1) for i,x in enumerate(e)))
for d,r in [(1,3),(2,6),(3,7)]:
    rows=[ev(p,mon(d)) for p in range(1,8)]
    assert rank(rows)==r
    print("Fano evaluation",d,r)
# Fano-cubic kernel; three polynomials X_i^2 X_j + X_j^2 X_i.
mons=mon(3)
vec=[]
for i,j in combinations(range(3),2):
    a=[0]*3;b=[0]*3
    a[i],a[j]=2,1;b[i],b[j]=1,2
    v=(1<<mons.index(tuple(a)))^(1<<mons.index(tuple(b)))
    vec.append(v)
    assert all((ev(p,mons)&v).bit_count()%2==0 for p in range(1,8))
assert rank(vec)==3

def mul(a,b,q):
    if q==2:return a*b
    a0,a1=a&1,a>>1;b0,b1=b&1,b>>1
    return (a0*b0^a1*b1)|((a0*b1^a1*b0^a1*b1)<<1)
def wedge(D,R,q):
    return tuple(mul(D[i],R[j],q)^mul(D[j],R[i],q)
                 for i,j in combinations(range(3),2))
def xor_vec(a,b):return tuple(x^y for x,y in zip(a,b))
def cubic(D,R,q):
    # Coefficients of D R^(2) + D^(2) R, explicitly in 10 monomials.
    out=[0]*10
    for i,j in product(range(3),repeat=2):
        a=[0]*3;b=[0]*3
        a[i]+=1;a[j]+=2;b[i]+=2;b[j]+=1
        z=mul(D[i],R[j],q)
        out[mons.index(tuple(a))]^=z
        out[mons.index(tuple(b))]^=z
    return tuple(out)
for q in (2,4):
    V=list(product(range(q),repeat=3))
    D1=(1,0,0); D2=(0,1,0)
    count1=count2=0
    for R in V:
        z=not any(wedge(D1,R,q))
        assert z==(not any(cubic(D1,R,q)))
        if z:
            assert R[1:]==(0,0);count1+=1
    for R1,R2 in product(V,repeat=2):
        z=not any(xor_vec(wedge(D1,R1,q),wedge(D2,R2,q)))
        assert z==(not any(xor_vec(cubic(D1,R1,q),cubic(D2,R2,q))))
        if z:
            assert R1[2]==R2[2]==0 and R1[1]==R2[0]
            count2+=1
    assert (count1,count2)==(q,q**3)
    print("canonical wedge",q,count1,count2)
V=list(product(range(2),repeat=3))
tests=0
for D1,D2 in product(V[1:],repeat=2):
    if D1==D2:continue
    for R1,R2 in product(V,repeat=2):
        w=xor_vec(wedge(D1,R1,2),wedge(D2,R2,2))
        c=xor_vec(cubic(D1,R1,2),cubic(D2,R2,2))
        assert (not any(w))==(not any(c))
        if not any(w):
            assert any(R1==xor_vec(tuple(a*x for x in D1),tuple(b*x for x in D2))
                       and R2==xor_vec(tuple(b*x for x in D1),tuple(c*x for x in D2))
                       for a,b,c in product(range(2),repeat=3))
        tests+=1
print("all independent binary D pairs",tests)

rows=[];rest=[]
for kh,u,dO,q in product((13,14),(1,2),(0,1),(0,1)):
    rho=15-kh;l0=dO+q-u
    if u<rho or l0<0:continue
    om=15+u+dO+q; y=69-om
    eps=2*(28-u-dO)-y
    # S_Y dimension 27-u, C_Y dimension 28-u-dO
    assert eps==2-u-dO+q
    gone=(u==rho and l0==0)
    rows.append((kh,u,dO,q))
    print("tuple",(kh,u,dO,q),"Omega",om,"ell0",l0,"excluded" if gone else "rest")
    if gone:continue
    rest.append((kh,u,dO,q))
    for c in range(eps+1):
        p=y-(28-u-dO)-c
        s=y-2*p-3*c
        assert s==eps-c
        betas=list(range(p,26))
        print("  pairs",p,"triple",c,"singleton",s,"pi",sorted(27-x for x in betas),
              "Ziel B",om-3)
assert len(rows)==5 and rest==[(14,1,1,1),(14,2,1,1)]
# Check invariant beta<=25 even if a different basis has d=2.
possible=[]
for d,u,dO,q in product((1,2),range(1,5),range(3),range(3)):
    if dO>d or q>d or u>dO+q:continue
    om=15+u+dO+q
    if om<=17:possible.append((d,u,dO,q))
assert possible==[(1,1,0,1),(1,1,1,0),(2,1,0,1),(2,1,1,0)]
print("Omega<=17 across basis types",possible,"all saturated u=rho=1,ell0=0")
print("Checks passed.")

