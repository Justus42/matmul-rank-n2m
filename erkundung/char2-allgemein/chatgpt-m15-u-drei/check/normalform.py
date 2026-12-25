"""Different checks: raw bijection for inner GL2, counts of P2 representatives
from inclusion-exclusion and quotient-relation support (no row embeddings)."""
from itertools import product,combinations
import sys
def par(x):return x.bit_count()&1
def xor(xs):
    a=0
    for x in xs:a^=x
    return a
def pe(p,e):return xor(e<<(6*i) for i in range(3) if p>>i&1)
def cross(a,b):return sum((((a>>((i+1)%3)&1)*(b>>((i+2)%3)&1))^((b>>((i+1)%3)&1)*(a>>((i+2)%3)&1)))<<i for i in range(3))
def read(l):
    a,b,c=map(str.strip,l.strip().split('|'))
    head=list(map(int,a.split()));return head,list(map(int,b.split())),int(c.split()[1])
def value(p,x):
    a=x&1;b=x>>1
    return (p&1)*a^((p>>1)&1)*a*b^((p>>2)&1)*b
def trans(p,a,b):
    v=value(p,a);w=value(p,b);u=value(p,a^b)^v^w
    return v|(u<<1)|(w<<2)
def linear(a,b,x):return (a if x&1 else 0)^(b if x&2 else 0)
def raw(l):
    head,T,plane=read(l);Bs,c,fi,*pvec=head;pfull=[0]*c+pvec
    pp=[sum(((v>>i)&1)<<g for g,v in enumerate(pfull)) for i in range(3)]
    def ok(b):return all(not par(b&t) for t in T)
    out=set()
    for a,b in product(range(1,8),repeat=2):
        if a==b:continue
        N=cross(a,b)
        for e in range(64):
            x,y=pe(b,e),pe(a,e)
            if e and ok(x) and ok(y):out.add((a,b,x,y,0))
            if par(N&(plane.bit_length()-1)):continue
            x=pe(a,pp[2])^pe(b,e);y=pe(a,e^pp[1])^pe(b,pp[0])
            if ok(x) and ok(y):out.add((a,b,x,y,1))
    return out
lines=[l.strip() for l in open(sys.argv[1]) if l.startswith('28 ')]
reps=[l.strip() for l in open(sys.argv[2])]
for l in lines:
    h,T,pl=read(l);c=h[1];p=h[3:];hit=None
    for r in reps:
        h2,T2,pl2=read(r)
        if c!=h2[1] or T!=T2 or pl!=pl2:continue
        for a,b in product(range(1,4),repeat=2):
            if a!=b and [trans(z,a,b) for z in p]==h2[3:]:
                hit=(h2[2],a,b,r);break
        if hit:break
    assert hit
    fi,a,b,r=hit
    images={(linear(x,y,a),linear(x,y,b),linear(v,u,b),linear(v,u,a),chi) for x,y,u,v,chi in raw(l)}
    assert images==raw(r)
    print('sym',c,h[2],fi,a,b,'raw',len(images))
# independent count of normalised local image data via supports of the two relations
# For B*=28, all seven Lp have common four-space and four points have one extra.
def count(l):
    h,T,pl=read(l);c=h[1]
    L=[[]]+[[e for e in range(64) if all(not par(pe(p,e)&t) for t in T)] for p in range(1,8)]
    I=set.intersection(*(set(x) for x in L[1:]));assert len(I)==16
    ext=[len(L[p])==32 for p in range(1,8)];assert sum(ext)==4
    tot=0;bad=0;patterns=0
    for ranks in product(range(3),repeat=7):
        m=sum(ranks)
        if not 2<=m<=6:continue
        slots=[(0,) if r==0 else (1,2,3) if r==1 else (4,) for r in ranks]
        for choice in product(*slots):
            gg=[];mask=[]
            for r,v in zip(ranks,choice):
                mask.append(((1<<r)-1)<<len(gg));gg.extend([] if r==0 else [v] if r==1 else [1,2])
            a=sum(1<<j for j,v in enumerate(gg) if v&1)
            b=sum(1<<j for j,v in enumerate(gg) if v&2)
            if not a or not b or a==b:continue
            d=m-2;np=1 if c==4 else (1<<d)-(d==4)
            ways=1;allways=1
            for r,M,ex in zip(ranks,mask,ext):
                # rank of local restrictions = r-dim(kernel relation supported on that block)
                n=sum(not(z&~M) for z in (a,b,a^b))
                drop={0:0,1:1,3:2}[n];rk=r-drop
                if ex:
                    allways*=1<<r
                    ways*= (1<<r) if rk==r else (1<<(r-1)) if rk==r-1 else 0
                elif rk!=r:ways=0
            tot+=np*ways;bad+=np*(allways-ways);patterns+=np
    print('count',c,h[2],tot,bad,'patterns',patterns)
    return tot,bad
for l in (reps[0],reps[1]):
    h,T,pl=read(l);assert count(l)==((283721,16678) if h[1]==4 else (3543099,135109))
# GL3 first-independent-vector normalisation, direct orbit check on length 3.
G=[]
for a,b,d in product(range(1,8),repeat=3):
    if a==b or d in (a,b,a^b):continue
    G.append((a,b,d))
assert len(G)==168
def canon(seq):
    k=0
    for x in seq:
        if x>=1<<k:
            if x!=1<<k:return False
            k+=1
    return True
def act(seq,M):return tuple(xor(M[i] for i in range(3) if x>>i&1) for x in seq)
for seq in product(range(8),repeat=3):
    cc={act(seq,M) for M in G if canon(act(seq,M))}
    assert len(cc)==1
print('GL3 normalisation control: 512 sequences, 168 maps, unique representative')
