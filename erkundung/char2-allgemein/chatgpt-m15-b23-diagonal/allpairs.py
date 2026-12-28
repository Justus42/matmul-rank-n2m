"""Generate every common D-annihilator with nonzero diagonal-kernel coordinates.
No assumed exponent register. Normalization is just binary row changes,
binary inner-variable substitutions, and permutation of outer axes.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linear import *
from itertools import permutations
from collections import Counter
ROOT=Path(__file__).resolve().parent
def unpack(x,d):return tuple((x>>(d*i))&((1<<d)-1) for i in range(3))
def pack(x,d):return sum(v<<(d*i) for i,v in enumerate(x))
def norm(mode,P,Q):
    if mode=='L':
        a,b=canonical((pack(P,2),pack(Q,2)))
        return unpack(a,2),unpack(b,2)
    B=basis((pack(Q,3),pack(tuple(q<<1 for q in Q),3)))
    return unpack(red(pack(P,3),B),3),tuple(Q)
def minors(P,Q):return [mul(P[i],Q[j])^mul(P[j],Q[i]) for i,j in combinations(range(3),2)]
def powpoly(v,k):
    p=1
    for _ in range(k):p=mul(p,v)
    return p
def sub(v,d,l,m):return xor(mul(powpoly(l,d-i),powpoly(m,i)) for i in bits(v))
def orbit(mode,P,Q):
    for pi in permutations(range(3)):
        for l,m in permutations((1,2,3),2):
            A=tuple(sub(P[i],1 if mode=='L' else 2,l,m) for i in pi)
            B=tuple(sub(Q[i],1,l,m) for i in pi)
            yield norm(mode,A,B)
def mkpairs(mode):
    S=set()
    if mode=='L':
        for a,b in combinations(range(1,64),2):
            P,Q=unpack(a,2),unpack(b,2)
            if all(minors(P,Q)):S.add(norm(mode,P,Q))
    else:
        for q in range(1,64):
            Q=unpack(q,2)
            for p in range(1,512):
                P=unpack(p,3)
                if all(minors(P,Q)):S.add(norm(mode,P,Q))
    reps=[]
    while S:
        A=min(S);o=set(orbit(mode,*A));assert o<=S
        reps.append((A,len(o)));S-=o
    return reps
# independent D filter, direct table membership, no polynomial division.
def wrow(a,r):
    # W_{D_i} cross; list outer rows j, evaluated on D_0,D_1,D_2.
    V=[wcross(a,pa(1<<l,col(r,l))) for l in range(3)]
    return tuple(enc(tuple(v[b] for v in V)) for b in range(3))
DATA={a:[(r,wrow(a,r),prod(a,r,3)) for r in range(1,64)] for a in range(1,64)}
T=tuple(prod(1<<i,1<<(j+3),3)^prod(1<<(i+3),1<<j,3) for i in range(3) for j in range(3))
def test(mode,P,Q):
    R={a:set(enc(tuple(mul(t,p)^mul(u,q) for p,q in zip(P,Q))) for t in (range(4) if mode=='L' else range(2)) for u in range(4)) if rank2(a) else set(enc(tuple(mul(t,p)^mul(u,q) for p,q in zip(P,Q))) for k in [next(col(a,i) for i in range(3) if col(a,i))] for t in ((0,k) if mode=='L' else (0,)) for u in (0,k)) for a in range(1,64)}
    S=basis(v for a,BB in DATA.items() for r,W,v in BB if all(w in R[a] for w in W))
    return rank(red(t,S) for t in T)
def cpkey(mode,P,Q):return min(orbit(mode,P,Q))
def main():
    out=[];raw=[]
    for mode in ('L','Q'):
        reps=mkpairs(mode);hist=Counter()
        for (P,Q),size in reps:
            gap=test(mode,P,Q);hist[gap]+=1
            raw.extend((mode,A,B,gap) for A,B in sorted(set(orbit(mode,P,Q))))
            if gap==0:out.append(dict(mode=mode,P=P,Q=Q,size=size))
        print(mode,'raw normalized pairs',sum(x[1] for x in reps),'orbits',len(reps),'D gap histogram',sorted(hist.items()),flush=True)
    print('D universal orbits',len(out), 'rows',sum(x['size'] for x in out))
    with open('D-all.txt','w') as f,open('D-expected.log','w') as g:
        for i,(mode,P,Q,gap) in enumerate(sorted(raw)):
            print(i,3,int(mode=='Q'),*P,*Q,file=f);print('id',i,'D gap',gap,file=g)
    Path('allpairs.jsonl').write_text(''.join(json.dumps(r,separators=(',',':'))+'\n' for r in out))
    with open('allpairs.txt','w') as f:
        for i,r in enumerate(out,200):print(i,3,int(r['mode']=='Q'),*r['P'],*r['Q'],file=f)
    rows=[json.loads(s) for s in (ROOT/'data/diag-rest.jsonl').read_text().splitlines()]
    targets={(r['mode'],tuple(r['P']),tuple(r['Q'])) for r in out}
    for r in rows:
        mode='L' if r['mode']=='linear' else 'Q';assert (mode,*cpkey(mode,r['P'],r['Q'])) in targets
    print('all 29 inherited rows covered')
if __name__=='__main__':main()
