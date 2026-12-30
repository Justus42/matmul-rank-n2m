"""Independent scalar-pencil verification by literal span sets.
No quotient basis or rank routine from eta.py is used for the test."""
import os,sys,hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from audit12 import read
from pathlib import Path
from itertools import product
from collections import Counter

def parity(x):return x.bit_count()%2
def xor_sum(xs):
    a=0
    for x in xs:a^=x
    return a
def span_set(xs):
    S={0}
    for x in xs:S|={v^x for v in S}
    return S
def dim(xs):return len(span_set(xs)).bit_length()-1
def check(z):
    i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,B=z
    J={v for v in range(32)if all(m>>v&1 for m in MP)}
    et,=[a for a in range(1,32)if all(not parity(a&v)for v in J)]
    L=[P for P in range(1,8)if MP[P-1].bit_count()==32]
    assert len(L)==3 and len(J)==16
    def eva(x):return xor_sum(x[j]for j in range(5)if et>>j&1)
    def proj(P,x):
        # two independent linear forms on A, descending to A/<P>;
        # evaluate the three coordinates, explicitly then eta.
        a,b0,_=[a for a in range(1,8)if not parity(a&P)]
        return sum(parity(t&x)<<i for i,t in enumerate((a,b0)))
    def eta(P,x):
        v=[eva(x[j*5:j*5+5])for j in range(3)]
        assert all(w in (0,1)for w in v)
        return proj(P,sum(w<<j for j,w in enumerate(v)))
    assert all(not eva(x)for group in mu for x in group)
    ff=[sum(1<<j for j,P in enumerate(L)if any(eva(x) for x in F[c][P-1]))for c in range(3)]
    AA=[[[eta(P,a[P-1])for P in L]for a in B[c]]for c in range(3)]
    inv=[sum(1<<j for j,((p,q),_,_)in enumerate(YY)if not(p,q,p^q)[c])for c in range(3)]
    sl=[2*b[c]-3*g[c]+3*td[c]+inv[c].bit_count()-17 for c in range(3)]
    D=[(p,q,p^q)for p in L for q in L if p!=q]
    # Precompute permitted e patterns in each colour individually.
    V=[]
    for c in range(3):
        T=set()
        for fl in range(8):
            if fl&ff[c]!=ff[c]:continue
            av=[sum(x<<(2*j)for j,x in enumerate(a)if fl>>j&1)|((pql[2]&inv[c])<<6)for a,(pql,_,_)in zip(AA[c],VV)]
            for mask in range(64):
                yy=[d for j,d in enumerate(D)if mask>>j&1]
                if any(not(fl>>L.index(d[c])&1)for d in yy):continue
                iv=[proj(d[c],d[(1,0,1)[c]])<<(2*L.index(d[c]))for d in yy]
                if dim(av+iv)>=2*fl.bit_count()+inv[c].bit_count()-sl[c]:T.add((fl,mask))
        V.append(T)
    return sorted(((a[0],b[0],c[0]),a[1]) for a,b,c in product(*V)if a[1]==b[1]==c[1])

def hashes():
    H={p:h for h,p in (s.split()for s in open('pinned-SHA256SUMS'))}
    for f,old in [('pinned-cards.sha256','./cards.sha256'),('pinned-summary13.txt','./ref/summary13.txt'),('core.py','./core.py'),('gauge13.py','./gauge13.py'),('pappus79.json','./pappus79.json'),('pointlift.py','./pointlift.py'),('audit12.py','./audit12.py'),('base13.cpp','./xiii.cpp')]:
        assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==H[old]
    C={p:h for h,p in (s.split()for s in open('pinned-cards.sha256'))}
    wanted=set()
    for s in open('pinned-summary13.txt'):
        if s.startswith('FORM')and int(s.split()[-2]):wanted.update(s.split()[-1].split(','))
    rows=open('rows.txt').read().split()
    assert len(rows)==len(set(rows))==len(wanted)==74 and set(rows)==wanted
    for f in rows:assert hashlib.sha256(Path('data/'+f).read_bytes()).hexdigest()==C['data/'+f]
    print('pinned XIII: all 74 residual card digests, exact list and source baselines verified')
if __name__=='__main__':
    hashes()
    N=Counter()
    for f in open('rows.txt').read().split():
        w=check(read('data/'+f));N[(f.startswith('231'),len(w))]+=1
        if w:print('independent span-set survivor',f,w)
        assert w==({'231_2_0.txt':[((6,3,7),52)],'231_3_0.txt':[((5,6,7),35)]}.get(f,[]))
    print('independent direct scalar test',sorted(N.items()))
