"""Independent raw-factor check of six form classes. No import from generator.
Enumerate right factors by the explicit equations in Fable §1.5, not by
the C++ kernel/typeSig routines. All integers encode F_2 vectors.
"""
from functools import lru_cache
import sys
from itertools import product

def xor(xs):
    a=0
    for x in xs:a^=x
    return a
def par(x):return x.bit_count()&1
def red(x,B):
    for k in sorted(B,reverse=True):
        if x>>k&1:x^=B[k]
    return x
def add(B,x):
    x=red(x,B)
    if not x:return False
    B[x.bit_length()-1]=x
    return True
def basis(xs):
    B={}
    for x in xs:add(B,x)
    return B
def joint(xs):
    return xor(xs)
def pe(p,e):return xor(e<<(6*i) for i in range(3) if p>>i&1)
def ax(p,b):return xor(b<<(18*i) for i in range(3) if p>>i&1)
def square(p,e):return ax(p,pe(p,e))
def cross(a,b):
    return sum((((a>>((i+1)%3)&1)*(b>>((i+2)%3)&1))^((b>>((i+1)%3)&1)*(a>>((i+2)%3)&1)))<<i for i in range(3))
def tensor(a,b,x,y):
    # blocks by inner-left, left point, inner-right, right coordinate.
    return xor((z<<(36*(3*j+i)+18*k)) for j,p in enumerate((a,b)) for i in range(3) if p>>i&1 for k,z in enumerate((x,y)))
def eps(raw):
    out=[0,0,0]
    while raw:
        i=(raw&-raw).bit_length()-1;raw^=1<<i
        j,p=divmod(i//36,3); k,z=divmod(i%36,18)
        for v,(v0,v1) in enumerate(((1,0),(0,1),(1,1))):
            if (v0,v1)[j] and (v1,v0)[k]:out[v]^=1<<(18*p+z)
    return xor(w<<(54*v) for v,w in enumerate(out))
def sigsum(e):return xor((e>>(54*v))&((1<<54)-1) for v in range(3))
def tau(w):
    return xor(tensor(1<<p,0,(w>>(18*p))&((1<<18)-1),0)^tensor(0,1<<p,0,(w>>(18*p))&((1<<18)-1)) for p in range(3))
def wof(x):return xor(((x>>(36*p))&((1<<18)-1))<<(18*p) for p in range(3))
def restricted_kernel(pairs):
    B={};out=[]
    for x,y in pairs:
        while x:
            k=x.bit_length()-1
            if k not in B:B[k]=(x,y);break
            v,w=B[k];x^=v;y^=w
        if not x:out.append(y)
    return out
def representative(p,v,e):
    V=((1,0),(0,1),(1,1));K=((0,1),(1,0),(1,1))
    a,b=[i for i in range(3) if i!=v];z=pe(p,e)
    return tensor(p*K[a][0],p*K[a][1],z*K[b][1],z*K[b][0])

def model(line):
 a,b,c=map(str.strip,line.strip().split('|'))
 h=list(map(int,a.split()));return h,list(map(int,b.split())),int(c.split()[1])
def check(line):
 a,b,ds,ms=map(str.strip,line.strip().split('|'));h=list(map(int,a.split()[1:]));T=list(map(int,b.split()));_,c,fi,*pvec=h
 vals=ds.split();D,S,S0cap=map(int,(vals[1],vals[3],vals[5]));masks=list(map(int,ms.split()[1:]));assert len(masks)==7
 pp=[sum(((v>>i)&1)<<g for g,v in enumerate([0]*c+pvec)) for i in range(3)]
 def ok(b):return all(not par(b&t) for t in T)
 L=[[]]+[[e for e in range(64) if ok(pe(p,e))] for p in range(1,8)]
 Pmax=basis(square(p,e) for p in range(1,8) for e in L[p]);assert len(Pmax)==28
 P=basis(square(p,e) for p in range(1,8) for e in L[p] if masks[p-1]>>e&1);assert len(P)==26
 for p in range(1,8):
    assert all(bool(masks[p-1]>>e&1)==(e in L[p] and not red(square(p,e),P)) for e in range(64))
 Q=[];reps=[]
 for a in range(1,8):
    for b in range(1,8):
        if a==b:continue
        N=cross(a,b);os=[]
        for e in range(64):
            x,y=pe(b,e),pe(a,e)
            if e and ok(x) and ok(y):Q.append(tensor(a,b,x,y))
            if N&1:continue
            x=pe(a,pp[2])^pe(b,e);y=pe(a,e^pp[1])^pe(b,pp[0])
            if ok(x) and ok(y):os.append(tensor(a,b,x,y))
        if os:reps.append((N,os[0]))
 P0=basis(Q+restricted_kernel(reps));E=basis(eps(x) for x in P0.values())
 W=restricted_kernel((eps(z),z) for z in P0.values())
 for z in W:assert tau(wof(z))==z
 D2=len(basis(list(P.values())+[wof(z) for z in W]));assert D2==D
 P3=basis(w<<(54*v) for w in P.values() for v in range(3));G=restricted_kernel((red(e,P3),e) for e in E.values());S2=len(basis(map(sigsum,G)));assert S2==S
 S0=basis(map(sigsum,E.values()));S02=len(S0)+26-len(basis(list(P.values())+list(S0.values())));assert S02==S0cap
 print('P2 raw',c,fi,D2,S2,S02,'rem',D2+S2-45,flush=True)
 return D2+S2
cases=[l for l in open(sys.argv[1]) if l.startswith('C ')]
if len(sys.argv)>2 and sys.argv[2]=='--false':
    x=next(l for l in cases if 'D 30 S 14 S0cap 14' in l)
    v=check(x)
    print('wrong threshold 44 allows',v,flush=True)
    if v>=44:sys.exit(7)
    sys.exit(0)
for l in cases:check(l)
