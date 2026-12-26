"""Independent scalar replay: column system, not C++ Eq row elimination."""
import sys
from pathlib import Path
from collections import Counter
import random

def span(xs):
    S={0}
    for x in xs:S |= {x^y for y in S}
    return S
def basis(xs):
    B={}
    for x in xs:
        while x:
            j=x.bit_length()-1
            if j in B:x^=B[j]
            else:B[j]=x;break
    return B
def red(x,B):
    for j in sorted(B, reverse=True):
        if x>>j&1:x^=B[j]
    return x
def outer(p,x,d):
    return sum(x<<(d*i) for i in range(3) if p>>i&1)
def prod(p,q,x,y):
    return outer(p,x,6)|(outer(p,y,6)<<18)|(outer(q,x,6)<<36)|(outer(q,y,6)<<54)
def pure(c,p,x):
    if c==0:return [prod(p,0,x,x),prod(p,p,x,0)]
    if c==1:return [prod(0,p,x,x),prod(p,p,0,x)]
    return [prod(p,0,0,x),prod(0,p,x,0)]
def xors(xs):
    r=0
    for x in xs:r^=x
    return r
def project(y,h):
    # Raw symbols 0,1,2,3 =0,eta,eta+gamma,gamma.
    e=xors(((((y>>(5*j))&3).bit_count()%2)<<j) for j in range(3))
    assert e in (0,4)
    d=xors(((((y>>(5*j))&2)>>1)<<j) for j in range(3))
    return (h*d)|(32 if e else 0)
def graphread():
    g=[]
    for line in Path('smallkeys.txt').read_text().splitlines():
        a=list(map(int,line.split())); assert a.pop(0)==1; id=a.pop(0)
        nat=a[:6];a=a[6:]; n=a.pop(0);br=[]
        for _ in range(n):
            c=a.pop(0)
            for p in range(1,8):
                pp,x,t=a[:3];a=a[3:];assert pp==p
                if x or t:br.append((c,p,x,t))
        n=a.pop(0);keys=[]
        for _ in range(n):
            _,p,q,t,s,x,y,z=a[:8];a=a[8:]
            P=[p,q,p^q]; T=[t,s,t^s]; V=[x,y,z]
            allowed=[]
            for e in range(2):
                v=[v^outer(p,e,5) for p,v in zip(P,V)]
                ep=[xors((((v>>(5*j))&3).bit_count()%2)<<j for j in range(3)) for v in v]
                if all(e in (0,4)for e in ep):allowed.append(v)
            assert len(allowed)==1; V=allowed[0];assert V[2]==V[0]^V[1]
            keys.append((p,q,t,s,V[0],V[1]))
        assert not a
        g.append((id,nat,br,keys))
    return g
G=graphread()
OR=[(p,q)for p in range(1,8)for q in range(1,8)if p!=q]
def colsolve(columns,rhs):
    B={};K=[]
    for i,v in enumerate(columns):
        pre=1<<i
        while v:
            j=v.bit_length()-1
            if j not in B:B[j]=(v,pre);break
            w,r=B[j];v^=w;pre^=r
        if not v:K.append(pre)
    x=0
    while rhs:
        j=rhs.bit_length()-1
        if j not in B:return None
        w,r=B[j];rhs^=w;x^=r
    return x,K
def direct(mask,gg,sp,eta,h):
    _,nat,br,keys=G[gg];pairs=[OR[i]for i in range(42)if mask>>i&1]
    if len(basis(p for v in pairs for p in v))<3:return False
    groups={(0,p)for p,q in pairs}|{(1,q)for p,q in pairs}|{(2,p^q)for p,q in pairs}
    verts=[p|8 for p,q in pairs]+[q|16 for p,q in pairs]
    old=span(p|24 for c,p in groups if c==2)
    for a in range(2):
      for d in sorted(old & {0,sp,24,24^sp}):
        x=32|4*a;y=d^(x if eta else 0)
        W=basis(verts+[x]);assert red(y,W)==0
        C=[[]for _ in range(3)]
        P=[prod(p,q,p|8,q|16)for p,q in pairs]
        for c,p in groups:
            v=p|((c+1)<<3);C[c].append(outer(p,v,6));P.extend(pure(c,p,v))
        for p,v in [(4,x),(sp,y)]:C[2].append(outer(p,v,6));P.extend(pure(2,p,v))
        CB=[basis(c)for c in C];EM=outer(7,39,6)
        CE=[basis(v&EM for v in c)for c in C]
        def values(w):
            ns=[project(v,h)^((w>>(3*i)&1)*(1 if i<3 else 2))^((w>>(3*i+1)&3)<<3)for i,v in enumerate(nat)]
            A=[]
            for i,(p,q,t,s,v,z) in enumerate(keys):
                j=18+5*i; b=w>>j&31
                x=project(v,h)^((b&1)*p)^((b>>1&3)<<3)
                y=project(z,h)^((b&1)*q)^((b>>3&3)<<3)
                A.append((x,y))
            return ns,A
        def residual(w):
            ns,A=values(w);vec=0
            for z in ns+[u for t in A for u in t]:vec=(vec<<6)|red(z,W)
            for c,p,v,t in br:
                v=outer(p,project(v,h),6)^(outer(1,ns[c],6)if t&1 else 0)^(outer(2,ns[3+c],6)if t&2 else 0)
                vec=(vec<<18)|red(v&EM,CE[c])
            for i,(p,q,t,s,_,_) in enumerate(keys):
                x,y=A[i]
                for c,(p,v,t0) in enumerate(zip([p,q,p^q],[x,y,x^y],[t,s,t^s])):
                    v=outer(p,v,6)^(outer(1,ns[c],6)if t0&1 else 0)^(outer(2,ns[3+c],6)if t0&2 else 0)
                    vec=(vec<<18)|red(v,CB[c])
            return vec
        rhs=residual(0);N=18+5*len(keys)
        sol=colsolve([residual(1<<j)^rhs for j in range(N)],rhs)
        if sol is None:continue
        root,K=sol;assert residual(root)==0
        def make(w):
            ns,A=values(w);out=[]
            for j in range(2):
                p=1<<j;u,v,z=ns[3*j:3*j+3]
                out.extend([prod(0,p,v^z,v),prod(p,0,u,u^z),prod(p,p,u,v)])
            out.extend(prod(p,q,x,y)for (p,q,*_), (x,y) in zip(keys,A))
            return out
        base=make(root);U=P+base[:]
        for k in K:U.extend(a^b for a,b in zip(base,make(root^k)))
        T=[outer(p,v,6)for p in (1,2,4)for v in W.values()]
        T=[(t<<18)|(t<<36)for t in T]
        B=basis(U)
        if any(red(t,B)for t in T):continue
        if len(K)>8:return True
        for z in span(K):
            B=basis(P+make(root^z))
            if len(B)>=5*len(W) and all(not red(t,B)for t in T):return True
    return False

# Counterprobe 1. Actual linear right space X=F2^5 with formal pairs
# (e0,e1),(e2,e3), outer e4. For phi(nu0)=1, phi(nu1)=0,
# E_phi sends x0->1,y0->2, T sends x0->1,y0->2 in two T bits.
# u=e4 is the first eta slot, v=e0+e1 is an eta-free other slot.
images=[1|8,2|16,0,0,32]
u,v=1<<4,3
def evaluate(x):return xors(im for j,im in enumerate(images)if x>>j&1)
Z=span([evaluate(3),evaluate(12)])
def permitted(d,broken=False):
    return d in Z and ((d>>3&3)==0 if broken else (d>>3&3) in (0,3))
assert evaluate(u)==32 and evaluate(v)==27
assert permitted(evaluate(v), '--false' in sys.argv),'false zero-transport condition detected'
print('nonzero diagonal transporter control: OK')

# Counterprobe 2. Run a direct column solve on actual C++ positive AND negative
# cuts, balanced across graphs, h and eta. Fixed seed and deterministic selection.
data=[tuple(map(int,l.split()))for l in Path('scalar-cache.txt').read_text().splitlines()]
bins={}
for a in data:
    mask,gg,p,eta,h,ok=a
    bins.setdefault((gg,eta,h,ok),[]).append(a)
rng=random.Random(741)
N=Counter()
for k,L in sorted(bins.items()):
    for a in rng.sample(L,min(8,len(L))):
        assert direct(*a[:-1])==bool(a[-1]),a
        N[a[-1]]+=1
print('column replay',dict(sorted(N.items())),'strata',len(bins))
