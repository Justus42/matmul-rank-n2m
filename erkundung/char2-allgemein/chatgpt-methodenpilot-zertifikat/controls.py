import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from generate import pack
from pathlib import Path
from functools import reduce
from operator import xor
from itertools import product
from collections import Counter
import hashlib

def rank(rows):
    # independent row rank via integer XOR Gaussian elimination
    R={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i not in R:R[i]=x;break
            x^=R[i]
    return len(R)

def possible(c,s,masks,ignore_color=False):
    raw=[reduce(xor,(v for j,v in enumerate(w) if c['eta']>>j&1),0) for w in c['rows']]
    vals=[(w&1)^int(s and w&~1!=0) for w in raw]
    pts=c['pts']
    def vec(ids):return sum(vals[i]<<j for j,i in enumerate(ids))
    M=[{p for p in range(3) if v>>p&1} for v in masks]
    for k in range(3):
        for i in range(3):
            if (any(vals[q] for q in c['f'][k][i]) or vals[c['mu'][k][i]]) and i not in M[k]:return False
    frames=[(i,j,3-i-j) for i in M[0] for j in M[1] if i!=j and 3-i-j in M[2]]
    if not ignore_color:
        for k in range(3):
            X=sorted(i for i in M[k] if not vals[c['mu'][k][i]])
            def coords(i,v):
                p=pts[i];normals=[x for x in range(1,8) if not ((x&p).bit_count()&1)][:2]
                return sum(((x&v).bit_count()%2)<<j for j,x in enumerate(normals))
            R=[]
            for j,col in enumerate(c['bs'][k]):
                z=sum(coords(i,vec(col[i]))<<(2*a) for a,i in enumerate(X))
                if c['js'][k]:z|=c['extra'][j]<<(2*len(X))
                R.append(z)
            for a in frames:
                if a[k] in X:R.append(coords(a[k],pts[a[0] if k==1 else a[1]])<<(2*X.index(a[k])))
            if rank(R)<2*len(X)+c['js'][k]-c['sig'][k]:return False
    def t(p,q):return sum(q<<(3*j)for j in range(3)if p>>j&1)
    R=[t(pts[i],pts[i]) for i in range(3) if any(i in m for m in M)]
    R.extend(t(pts[a[1]],pts[a[0]]) for a in frames)
    R.extend(vec(w) for w in c['ec'])
    return rank(R)>=6

def witness(c,weak):
    for s in (False,True):
        for masks in product(range(8),repeat=3):
            if possible(c,s,masks,weak):return s,sum(x<<(3*i) for i,x in enumerate(masks))
    return None

if __name__=='__main__':
    expected={f:h for h,f in (l.split() for l in open('cards-upstream.sha256'))}
    C=Counter();out=['import All','open H6Scalar H6Scalar.Generated','set_option maxHeartbeats 0','set_option maxRecDepth 100000']
    ct=0
    for l in open('scalars.txt'):
        name,res,*_=l.split();p=Path('cards')/(name+'.txt')
        assert hashlib.sha256(p.read_bytes()).hexdigest()==expected[p.name]
        c=pack(p)
        if c is None:assert res=='skip';C['skip']+=1;continue
        w=witness(c,False)
        assert bool(w)==(res=='pass'),(name,res,w)
        C[res]+=1
        if w:
            s,e=w
            out.append(f'theorem positive_{name} : feasible c{name} (table c{name} {str(s).lower()}) {e} = true := by decide')
        else:
            w=witness(c,True)
            if w:
                C['without_color']+=1
                if ct<2:
                    s,e=w;ct+=1
                    out.append(f'theorem mutant_{name} : forced c{name} (table c{name} {str(s).lower()}) {e} = true ∧ spanCard (fullcols c{name} (table c{name} {str(s).lower()}) {e}) ≥ 64 ∧ feasible c{name} (table c{name} {str(s).lower()}) {e} = false := by decide')
    assert C['without_color']==362
    print('independent source hashes and scalar coordinates',sorted(C.items()),'explicit mutant proofs',ct)
    Path('Controls.lean').write_text('\n'.join(out)+'\n')
