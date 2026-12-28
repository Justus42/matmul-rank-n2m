from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linear import *
from collections import Counter,defaultdict
import argparse
ROOT=Path(__file__).resolve().parent

# label convention: s_i is 6-bit value of H_i^0 rho, one block per label. h is the diagonal label.
CROSS={a:defaultdict(list) for a in range(1,64)}
for a,D in CROSS.items():
    for s in range(64):D[wcross(a,s)].append(s)

def dcoeff(row):
    P,Q=row['P'],row['Q'];L=row['mode']=='linear'
    i,j=next((i,j) for i,j in combinations(range(3),2) if mul(P[i],Q[j])^mul(P[j],Q[i]))
    det=mul(P[i],Q[j])^mul(P[j],Q[i]);res={}
    for a in range(1,64):
        for r in range(64):
            # individual D_i outputs in e_i direction
            V=[wcross(a,pa(1<<l,col(r,l))) for l in range(3)]
            ts=[]
            for b in range(3):
                w=[v[b] for v in V]
                t=div(mul(w[i],Q[j])^mul(w[j],Q[i]),det)
                u=div(mul(w[j],P[i])^mul(w[i],P[j]),det)
                if t is None or u is None or t> (3 if L else 1) or u>3 or any(mul(t,P[k])^mul(u,Q[k])!=w[k] for k in range(3)):break
                ts.append((t,u))
            else:
                if not rank2(a):
                    kap=next(col(a,i) for i in range(3) if col(a,i))
                    if any(t not in ((0,kap) if L else (0,)) or u not in (0,kap) for t,u in ts):continue
                res.setdefault(a,[]).append((r,tuple(ts)))
    return res

def wvalue(ts,p,q):return tuple(mul(t,p)^mul(u,q) for t,u in ts)
def pairxor(xs):
    xs=list(xs);return xor(a for a,b in xs),xor(b for a,b in xs)
def coext(row,h,full):
    # h=8 outside trace; h=3,7 inside. Remove free labels unless full=True.
    # Reduce choices per independent label using shear transformations preserving the trace and D.
    L=row['mode']=='linear';P,Q=row['P'],row['Q'];d=list(zip(P,Q))
    possible=list(product(range(4 if L else 8),range(4)))
    enc=lambda x:x[0]|(x[1]<<3)
    redecode=lambda x:(x&7,x>>3)
    def reps(ind):
        d0=basis(enc(d[j]) for j in ind)
        return sorted(set(redecode(red(enc(x),d0)) for x in possible))
    nlab=5 if full else (4 if h==8 else 3)
    if h==8:
        # shift trace H_i by D_j for j != i
        choices=[reps([j for j in range(3) if j!=i]) for i in range(3)]
        extra=[reps(range(3)) for _ in range(nlab-4)]
        for a in product(*choices,*extra):
            yield a[:3]+(pairxor(d),)+a[3:]
    else:
        dep=next(bits(h));inds=[i for i in range(3) if i!=dep]
        extra=[reps(range(3)) for _ in range(nlab-3)]
        for a in product(possible,possible,*extra):
            out=[None]*3;out[inds[0]],out[inds[1]]=a[:2]
            out[dep]=pairxor([*d,*(out[i] for i in inds if h>>i&1)])
            yield tuple(out)+a[2:]

def hcondition(s,h,r):
    return xor(s[j] for j in bits(h))==r and not trace(s)

def pure_model(h,nlab):
    n=nlab*3;Y=[]
    rr=kernel([sum(1<<(3*i+i) for i in range(3))],n)
    T=[prod(1<<i,y<<n,n)^prod(1<<(i+3),y,n) for i in range(3) for y in rr]
    fibers=[]
    for p in range(1,8):
        D=kernel([p]+([h] if p not in (1,2,4) else []),nlab)
        F=tuple(sum(p<<(3*i) for i in bits(d)) for d in D)
        fibers.append(F)
        for y in F:
            for k,t in product((1,2),(1,2)):
                Y.append(prod(pa(p,k),y<<(n if t==2 else 0),n))
    return canonical(Y),T,fibers

def materials(dc,C,h,full):
    # generate all compatible products, for pure nonexceptional Y handled separately.
    nlab=len(C);n=3*nlab
    Y=defaultdict(list);O=[]
    for a,B in dc.items():
        isO=rank2(a)
        for r,ts in B:
            if not isO and not any(t or u for t,u in ts):continue
            opts=[]
            for j,(p,q) in enumerate(C):
                if h==8 and j==3:
                    opts.append((r,));continue
                opts.append(CROSS[a].get(wvalue(ts,p,q),()))
                if not opts[-1]:break
            else:
                # For each a,r, solutions across labels are affine. All are cheap here (max 2^6 or 4^6).
                if isO:
                    for s in product(*opts):
                        if not hcondition(s,h,r):continue
                        b=join(s)
                        if not b:continue
                        O.append(prod(a,b,n))
                else:
                    # For given W, all right choices differ by pure Fp. One is enough for each (p,k,w).
                    kap=next(col(a,i) for i in range(3) if col(a,i))
                    p=(a&7) or a>>3
                    w=tuple((int(t==kap),int(u==kap)) for t,u in ts)
                    mark=(p,w,kap)
                    if mark in Y:continue
                    for s in product(*opts):
                        if hcondition(s,h,r):
                            Y[mark]=[prod(a,join(s),n)];break
    grouped=defaultdict(list)
    for (p,w,k),vv in Y.items():grouped[p,w].extend(vv)
    return grouped,O


def run():
    cert={}
    for l in Path('certificates.txt').read_text().splitlines():
        if not l.startswith('cert '):continue
        a=list(map(int,l.split()[1:]));i,h=a[:2];v=tuple(zip(a[2:-3:2],a[3:-3:2]))
        w=sum(t<<(64*j) for j,t in enumerate(a[-3:]))
        assert (i,h,v) not in cert
        cert[i,h,v]=w
    seen=0
    rows=[json.loads(s) for s in Path('allpairs.jsonl').read_text().splitlines()]
    for idx,row in enumerate(rows,200):
        row['mode']='linear' if row['mode']=='L' else 'quadratic'
        dc=dcoeff(row)
        for h in (8,3,5,6,7):
            nlab=4 if h==8 else 3;Y,T,F=pure_model(h,nlab)
            hist=Counter()
            for C in coext(row,h,False):
                Ym,O=materials(dc,C,h,False)
                vects=(*Y,*(v for vv in Ym.values() for v in vv),*O)
                w=cert.pop((idx,h,C));seen+=1
                assert all(not ((w&v).bit_count()%2) for v in vects)
                assert any((w&t).bit_count()%2 for t in T)
                V=basis(vects)
                gap=rank(red(t,V) for t in T);hist[gap]+=1
            print('id',idx,'h',h,'cases',sum(hist.values()),'gap',*(f'{k}:{v}' for k,v in sorted(hist.items())),flush=True)
            assert not hist[0]
    assert not cert;print('independent certificates verified',seen, file=sys.stderr)
if __name__=='__main__':run()
