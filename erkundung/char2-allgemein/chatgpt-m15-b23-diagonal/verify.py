from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linear import *
from collections import Counter
ROOT=Path(__file__).resolve().parent
def check_normal(h):
    # All maps from the fixed trace-null model to A preserving seven Fano fibers.
    # Work in bit basis of X itself, not ambient coordinates.
    X=kernel([1|(1<<6)|(1<<12)],15); assert len(X)==14
    def coords(y):
        B={}
        for i,x in enumerate(X):
            v=1<<i
            while x:
                k=x.bit_length()-1
                if k in B:x^=B[k][0];v^=B[k][1]
                else:B[k]=(x,v);break
        v=0
        while y:
            k=y.bit_length()-1
            x,b=B[k];y^=x;v^=b
        return v
    F=[]
    for p in range(1,8):
        L=kernel([p]+([h] if p not in (1,2,4) else []),5)
        F.append([coords(sum(y<<(5*i) for i in bits(p))) for y in L])
    H=[sum(sum(((x>>(5*i+j))&1)<<k for k,x in enumerate(X))<<(14*i) for i in range(3)) for j in range(5)]
    D=[sum((((x>>(5*i))&h).bit_count()%2)<<k for k,x in enumerate(X))<<(14*i) for i in range(3)]
    A=[tp(q,y,14) for p,L in enumerate(F,1) for y in L for q in kernel([p],3)]
    assert len(kernel(A,42))==7 and rank(H)==5 and rank(D)==3 and rank(H+D)==7
    assert all(not ((a&g).bit_count()%2) for g in H+D for a in A)
    assert xor(D)==xor(H[i] for i in bits(h))
    # projection onto first 3 labels, plus h outside trace. 11 or 8-dimensional image.
    keep=[5*i+j for i in range(3) for j in range(4 if h==8 else 3)]
    R=[sum(((x>>j)&1)<<i for i,j in enumerate(keep)) for x in X]
    print('normal h',h,'dimV',len(kernel(A,42)),'fibers',','.join(str(len(v)) for v in F),'projection',rank(R))
    assert rank(R)==(11 if h==8 else 8)

def raw_input():
    # independently enumerate reduced L spaces (two smallest nonzero members)
    # and Q cosets (minimum of the four possible representatives)
    def unpack(x,d):return tuple((x>>(i*d))&((1<<d)-1) for i in range(3))
    def ind(P,Q):return all(mul(P[i],Q[j])^mul(P[j],Q[i]) for i,j in combinations(range(3),2))
    ans=set()
    for a,b in combinations(range(1,64),2):
        c,d=sorted((a,b,a^b))[:2];P,Q=unpack(c,2),unpack(d,2)
        if ind(P,Q):ans.add((0,*P,*Q))
    for q in range(1,64):
        Q=unpack(q,2);z0=sum(v<<(3*i) for i,v in enumerate(Q));z1=z0<<1
        for p in range(512):
            if p!=min(p,p^z0,p^z1,p^z0^z1):continue
            P=unpack(p,3)
            if ind(P,Q):ans.add((1,*P,*Q))
    got=[tuple(map(int,l.split()[2:])) for l in Path('D-all.txt').read_text().splitlines()]
    assert len(got)==len(set(got)) and set(got)==ans
    print('raw D input independently enumerated',len(ans),Counter(a[0] for a in sorted(ans)))
    lines=Path('D-all.txt').read_text().splitlines();gaps=Path('D-direct.log').read_text().splitlines()
    assert len(lines)==len(gaps)
    pos=[l for l,g in zip(lines,gaps) if g.split()[-1]=='0']
    Path('raw-positives.txt').write_text('\n'.join(pos)+'\n')
    print('raw D positive',Counter(int(l.split()[2]) for l in pos))
    # Ensure full list of all 29 inherited rows tested: each is present in the raw positive list.
    T={tuple(map(int,l.split()[2:])) for l in pos}
    for l in (ROOT/'data/diag-rest.jsonl').read_text().splitlines():
        r=json.loads(l);assert (int(r['mode']=='quadratic'),*r['P'],*r['Q']) in T
    print('all 29 inherited rows in raw universe')
def summarise():
    pos={int(l.split()[0]):int(l.split()[2]) for l in Path('raw-positives.txt').read_text().splitlines()}
    hist=Counter();seen=set()
    for l in Path('raw-full.log').read_text().splitlines():
        a=l.split();i,h,c=int(a[1]),int(a[3]),int(a[5])
        assert (i,h) not in seen;seen.add((i,h))
        H={int(k):int(v) for x in a[7:] for k,v in [x.split(':')]}
        assert sum(H.values())==c and 0 not in H
        assert c==(32768 if h==8 and pos[i] else 4096 if h==8 else 1024 if pos[i] else 256)
        hist[pos[i],h]+=c
    assert seen==set(product(pos,(8,3,5,6,7)))
    print('full raw counts',sorted(hist.items()),'total',sum(hist.values()))
    Path('rest.jsonl').write_text('')
    print('final rest 0 (all exact, no CAP)')
if __name__=='__main__':
    if len(sys.argv)>1:
        summarise()
    else:
        for h in (8,3,5,6,7):check_normal(h)
        raw_input()
