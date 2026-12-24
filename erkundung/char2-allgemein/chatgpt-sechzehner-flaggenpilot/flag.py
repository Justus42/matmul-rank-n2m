"""Flag end-point span audit: F2 bit linear algebra, no numerical rank."""
from pathlib import Path
from itertools import product
from collections import Counter
import csv,sys
D=Path(__file__).parent/'data'
def add(B,x):
    while x:
        k=x.bit_length()-1
        if k not in B:B[k]=x;return True
        x^=B[k]
    return False
def bas(xs):
    b={}
    for x in xs:add(b,x)
    return b
def rank(xs):return len(bas(xs))
def rem(B,x):
    # need reduce all pivot coordinates, not only top
    z=x
    for i in sorted(B,reverse=True):
        if z>>i&1:z^=B[i]
    return z
def ker_eq(rows,n):
    B=bas(rows);out=[]
    for i in range(n):
        if i in B:continue
        x=1<<i
        for p in sorted(B):
            if (B[p]&x).bit_count()%2:x|=1<<p
        out.append(x)
    return out
def ker_cols(cols):
    B={};V={};out=[]
    for i,x in enumerate(cols):
        y=1<<i
        while x:
            k=x.bit_length()-1
            if k not in B:B[k]=x;V[k]=y;break
            x^=B[k];y^=V[k]
        if not x:out.append(y)
    return out
def conv(bits,basis):
    q=0
    while bits:
        i=(bits&-bits).bit_length()-1
        bits^=1<<i;q^=basis[i]
    return q
def cross(a,b):
    return sum(((((a>>((i+1)%3))&1)*((b>>((i+2)%3))&1))^(((a>>((i+2)%3))&1)*((b>>((i+1)%3))&1)))<<i for i in range(3))
def dot(a,b):return (a&b).bit_count()%2
def ev(x,g,h=6):return sum(((x>>(h*i+g))&1)<<i for i in range(3))
def tensor(a,b,n):
    return sum(b<<(2*n*i) for i in range(6) if a>>i&1)
def tau(p,x,n):
    return tensor(p,x,n)^tensor(p<<3,x<<n,n)
def lead(a,N,M):
    l,r=a&7,a>>3
    c=dot(l,N)|(dot(r,N)<<1)
    if c:return c
    c=dot(l,M)|(dot(r,M)<<1)
    if c:return c
    # In remaining case rank-one: the nonzero inner color is independent of N2.
    assert not cross(l,r)
    return int(bool(l))|(int(bool(r))<<1)
FLAGS=[(N,M) for N in range(1,8) for M in range(1,8) if M!=N and M< (M^N)]
assert len(FLAGS)==21
PART={(N,M):[[a for a in range(1,64) if lead(a,N,M)==c] for c in range(1,4)] for N,M in FLAGS}
def all_flags():
    for N,M in FLAGS:
        for M1 in (M,M^N):
            for N2 in range(1,8):
                if N2 in (N,M1,M1^N):continue
                for a in range(1,64):
                    l,r=a&7,a>>3
                    c=next(c for x in (N,M1,N2) if (c:=dot(l,x)|(dot(r,x)<<1)))
                    assert c==lead(a,N,M)
def prep():
    out={}
    for a in range(1,64):
        a0,a1=a&7,a>>3
        eq=[0]*48
        for j in range(36):
            x0=(1<<j)&((1<<18)-1);x1=(1<<j)>>18
            vv=[]
            for g in range(4):
                y0,y1=ev(x0,g),ev(x1,g)
                vv += [cross(a0,y0),cross(a0,y1)^cross(a1,y0),cross(a1,y1)]
            y00,y01,y10,y11=ev(x0,4),ev(x1,4),ev(x0,5),ev(x1,5)
            vv += [cross(a0,y00),cross(a0,y01^y10)^cross(a1,y00),cross(a0,y11)^cross(a1,y01^y10),cross(a1,y11)]
            for k,v in enumerate(vv):
                for i in range(3):
                    if v>>i&1:eq[3*k+i]|=1<<j
        out[a]=list(bas(eq).values())
    return out
PRE=prep()
def model(T):
    X=ker_eq(T,18);assert len(X)==14
    S={}
    for a in range(1,64):
        b=ker_eq(PRE[a]+list(T)+[t<<18 for t in T],36)
        S[a]=[tensor(a,((x&((1<<18)-1))<<18)|(x>>18),18) for x in b]
    return X,S
def class_flag(S,X,N,M,n):
    # use fixed target basis of ker(N^T) x X, retain coefficient rows
    P=ker_eq([N],3);assert len(P)==2
    T=[tau(p,x,n) for p in P for x in X]
    ints=[]
    for aa in PART[N,M]:
        b=bas(x for a in aa for x in S[a])
        ints.append(ker_cols([rem(b,t) for t in T]))
    return tuple(map(len,ints)),rank(x for l in ints for x in l)
def check_one(T,S,X,n):
    hist=Counter();lo=3*n;su=3*n;worst=None
    for N,M in FLAGS:
        sizes,r=class_flag(S,X,N,M,n)
        hist[(sum(sizes),r)]+=1
        if r<lo:lo=r;worst=(N,M,sizes,r)
        su=min(su,sum(sizes))
    return lo,su,worst,hist
def controls():
    sys.path.insert(0,str(Path(__file__).parent))
    import ff_frames as f
    for p in sorted(D.glob('3x*.json')):
        m,ts=f.load(p,188);f.brent(m,ts)
        if any(x not in (0,1) for a,b,c in ts for x in a+b+c):continue
        S={a:[] for a in range(1,64)}
        for a,b,c in ts:
            aa=sum(x<<(i//2+3*(i%2)) for i,x in enumerate(a));bb=sum(x<<i for i,x in enumerate(b))
            S[aa].append(tensor(aa,bb,m))
        X=[1<<i for i in range(m)]
        combined=bas(x for rows in S.values() for x in rows)
        assert len(combined)==len(ts)
        assert all(not rem(combined,tau(1<<p,x,m)) for p in range(3) for x in X)
        lo,su,w,h=check_one(None,S,X,m)
        k=5*m-len(ts)
        assert lo>=2*k and all(a==b for a,b in h)
        print('control',p.name,'k',k,'min',lo,'max',max(b for a,b in h),'hist',sorted(h.items()))
def main():
    all_flags();print('168 flags ->',len(FLAGS),'partitions (exact for all 63 left factors)')
    controls()
    rows=list(csv.DictReader((D/'h6-filter.tsv').open(),delimiter='\t'))
    after1={tuple(map(int,[r[f't{i}'] for i in range(4)])) for r in csv.DictReader((D/'h6-u1-punktpreis.tsv').open(),delimiter='\t') if r['u1']=='1'}
    print('register',len(rows),'u1 previous orbit rest',len(after1))
    hist=Counter();h1=Counter();h2=Counter();h1orb=Counter()
    for i,r in enumerate(rows):
        T=tuple(map(int,[r[f't{i}'] for i in range(4)]));X,S=model(T)
        full=bas(x for s in S.values() for x in s)
        assert all(not rem(full,tau(1<<p,x,18)) for p in range(3) for x in X)
        lo,su,w,h=check_one(T,S,X,18)
        hist[lo,su]+=1
        if r['u1']=='1':h1[lo,su]+=1
        if r['u2']=='1':h2[lo,su]+=1
        if T in after1:h1orb[lo,su]+=1
        if lo<2:print('EXCLUDED',T,lo,su,w)
        if (i+1)%100==0:print('processed',i+1, file=sys.stderr)
    print('min sumspace, min sum; all',sorted(hist.items()))
    print('u1 previous relaxation',sorted(h1.items()))
    print('u2 previous relaxation',sorted(h2.items()))
    print('u1 previous orbit rest',sorted(h1orb.items()))
    assert sum(hist.values())==564 and sum(h1orb.values())==27
if __name__=='__main__':main()
