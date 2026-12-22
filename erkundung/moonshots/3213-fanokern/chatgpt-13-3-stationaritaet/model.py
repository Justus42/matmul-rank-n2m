from itertools import product
from collections import Counter

def basis(cols):
    p={}
    for x in cols:
        while x:
            j=x.bit_length()-1
            if j in p:x^=p[j]
            else:p[j]=x;break
    return list(p.values())
def rk(cols):return len(basis(cols))
def span(cols):
    a=[0]
    for x in basis(cols):a += [y^x for y in a]
    return a

def ten(p,x): return (x if p&1 else 0)^((x<<13) if p&2 else 0)^((x<<26) if p&4 else 0)
def wedge(p,x):return (((p&1)!=0)*((x&2)!=0)^((p&2)!=0)*((x&1)!=0)) | ( (((p&1)!=0)*((x&4)!=0)^((p&4)!=0)*((x&1)!=0))<<1) | ( (((p&2)!=0)*((x&4)!=0)^((p&4)!=0)*((x&2)!=0))<<2)
def homrow(p,x,k):return sum(((wedge(p,1<<i)>>k)&1)*x<<(13*i) for i in range(3))
def phi(f,x):return sum(((f>>(13*i)&8191)&x).bit_count()%2<<i for i in range(3))
def mat(f):return [phi(f,1<<i) for i in range(13)]
def fun(cols):return sum(((x>>j)&1)<<(13*j+i) for i,x in enumerate(cols) for j in range(3))
def mul4(a,b):
    v=0
    for k in range(2):
        if b>>k&1:v^=a<<k
    if v&4:v^=7
    return v

def rk4(cols):
    p={}
    for col in cols:
        v=list(col)
        for j in range(len(v)):
            if not v[j]:continue
            if j in p:
                c=v[j];v=[x^mul4(y,c) for x,y in zip(v,p[j])]
            else:
                c=1 if v[j]==1 else v[j]^1;p[j]=[mul4(x,c) for x in v];break
    return len(p)

def cols4(x0,x1):return [(x0>>i&1)^((x1>>i&1)<<1) for i in range(39)]

# Three scalar blocks, a four-dimensional block with a moving kernel.
S=[(1,3,4,5,7),(1,2,5,6,7),(1,2,3,4,5,6)]
paths=[(p,p<<(3*i)) for i,ss in enumerate(S) for p in ss]
k0,k1,k2,k3=(1<<i for i in range(9,13))
paths.extend([(1,k0),(1,k1),(2,k2),(4,k3),(7,k0^k1^k2^k3)])
assert len(paths)==21 and rk(ten(*a) for a in paths)==21
assert rk(x for _,x in paths)==13
psi=[fun([1<<(j%3) if j//3==i else 0 for j in range(13)]) for i in range(3)]
f0=fun([0]*9+[1,0,2,4]);f1=fun([0]*9+[0,1,2,4])
assert rk(psi+[f0,f1])==5
C=[homrow(p,x,k) for p,x in paths for k in range(3)]
assert rk(C)==34
assert all(wedge(p,phi(f,x))==0 for p,x in paths for f in psi+[f0,f1])
P=[2,4]
rr=[[k0^k2,k1^k2,k0^k1^2],[k0^k3,k1^k3,k0^k1^(4<<3)]]
EY=[ten(*a) for a in paths]+[ten(p,r[0]^r[1]^r[2]) for p,r in zip(P,rr)]
assert rk(EY)==23
for p,r in zip(P,rr):
    n=wedge(p,1);assert n
    assert [wedge(p,phi(f0,x)) for x in r]==[n,0,n]
    assert [wedge(p,phi(f1,x)) for x in r]==[0,n,n]
    assert all(wedge(p,phi(h,x))==0 for h in psi for x in r)
# V's generic evaluation over GF(4) (lambda0,lambda1,lambda2)=(1,3,2) for z=2,
# hence rank 25 proves generic injectivity; pair evaluation scaled as needed.
lam=[1,3,2]
# Four package directions have labels (e_i,e_i,0) and (e_i,0,e_i) respectively.
evalcols=[cols4(ten(*a),0) for a in paths]
for p,r in zip(P,rr):
    for c in [1,2]:
        a,b=ten(p,r[0]),ten(p,r[c]);v=lam[c]
        evalcols.append(cols4(a^ (b if v&1 else 0), b if v&2 else 0))
assert rk4(evalcols)==25
# E_z on K has [e1,z e1,(1+z)e2,(1+z)e3]. At z=0 and z=1 kernels differ.
assert rk4([[ (phi(f0,1<<i)>>j&1)^((phi(f1,1<<i)>>j&1)<<1) for j in range(3)] for i in range(9,13)])==3
assert rk(mat(f0)[9:])==3 and rk([a^b for a,b in zip(mat(f0)[9:],mat(f1)[9:])])==1
# The fixed pure system has dimension five. The package equations on it force
# b=z*a exactly. Thus H_z dimension four and coefficient evaluation rank12.
print('B^E',rk(ten(*a) for a in paths),'right span',rk(x for _,x in paths),'E_Y',rk(EY))
print('pure Hom dimension',39-rk(C),'generic ev(V)',rk4(evalcols),'generic H=4','binary H=3','generic K rank=3')
print('phi0/phi1 on K',mat(f0)[9:],mat(f1)[9:])
print('common ker on K: dim',4-rk([phi(f0,1<<i)|(phi(f1,1<<i)<<3) for i in range(9,13)]))
# Give the pure paths a fixed coloring with 7 independent rights in each color.
best=[[3,10,5,14,9,1,20],[16,0,7,6,13,11,2],[8,15,17,4,18,12,19]]
assert sorted(sum(best,[]))==list(range(21))
assert [rk(paths[j][1] for j in g) for g in best]==[7,7,7]
assert [rk([ten(*paths[j]) for j in g]+[ten(P[i],rr[i][c]) for i in range(2)]) for c,g in enumerate(best)]==[9,9,9]
WH=[[paths[j][1] for j in g]+[rr[i][c] for i in range(2)] for c,g in enumerate(best)]
assert [rk(w) for w in WH]==[9,9,9]
assert all(rk(EY+[ten(p,x) for x in wh for p in (1,2,4)])==39 for wh in WH)
print('color groups (indices 0-based):',best)
print('beta,w:',[7]*3,[7]*3)
print('hat w:',[rk([paths[j][1] for j in g]+[rr[i][c] for i in range(2)]) for c,g in enumerate(best)])
# Independently enumerate the simple color representatives; label is coefficient
# of last two generators. The full span of possible Omega classes is *not* full.
colors=[]
for c,g in enumerate(best):
    reps={p:{} for p in range(1,8)}
    d=[ten(*paths[j]) for j in g]+[ten(P[i],rr[i][c]) for i in range(2)]
    a=[0]
    for v in d:a += [x^v for x in a]
    for mask,v in enumerate(a):
        if not v:continue
        blocks=[(v>>(13*i))&8191 for i in range(3)];x=next(x for x in blocks if x)
        if all(y==0 or y==x for y in blocks):
            p=sum((y!=0)<<j for j,y in enumerate(blocks));reps[p][x]=mask>>7
    for p in reps:reps[p][0]=0
    colors.append(reps)
# Ω modulo Y uses corrected cross value q*x + sum t1_i P_i*r_i0.
sp=[];sp_in=[];keys=set();n=0
for p,q in product(range(1,8),repeat=2):
    if p==q:continue
    for x,l0 in colors[0][p].items():
        for y,l1 in colors[1][q].items():
            if not x and not y:continue
            l2=colors[2][p^q].get(x^y,-1)
            if l2<0 or l0^l1^l2:continue
            n+=1;Z=ten(q,x)
            for i in range(2):
                if l1>>i&1:Z^=ten(P[i],rr[i][0])
            sp.append(Z)
            if not l0 and not l1:sp_in.append(Z)
            else:keys.add((p,q,l0,l1))
print('Omega representatives',n,'distinct active keys',len(keys),'Omega classes rank',rk(EY+sp)-23,'inactive class rank',rk(EY+sp_in)-23)
assert rk(EY+sp)-23<16
# f_1: for every nonzero right x, compute V intersect all three color spaces
# over x; each simple component has a label, and labels must sum to zero.
fmax=0;bad=[];lookup=[]
for c in range(3):
    z={}
    for p,reps in colors[c].items():
        for x,t in reps.items():
            if x:z.setdefault(x,[]).append((p,t))
    lookup.append(z)
for x in set().union(*(set(z) for z in lookup)):
    dims=0;ls=[]
    for c in range(3):
        a=lookup[c].get(x,[]);dims+=rk(p for p,t in a);ls += [t for p,t in a]
    dim=dims-rk(ls)
    fmax=max(fmax,dim)
    if dim>1:bad.append(x)
print('f1 maximum',fmax,'violating rights',len(bad))
print('Fable full-color spans', [rk(EY+[ten(p,x) for x in [paths[j][1] for j in g]+[rr[i][c] for i in range(2)] for p in (1,2,4)]) for c,g in enumerate(best)])
# Restriction at the binary end points exposes the pencil movement, not a 64er.
print('Not a Brent realization: output class rank <16')
