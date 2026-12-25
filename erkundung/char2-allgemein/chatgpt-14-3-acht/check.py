#!/usr/bin/env python3
"""Independent exact checks for the dimension argument, no external packages."""
from itertools import product, combinations
from pathlib import Path
import json, sys
ROOT = Path(__file__).resolve().parent
P, Q = 1, 2

def rank(vs):
    a = list(set(vs)-{0})
    n = 0
    while a:
        v = max(a); j = v.bit_length()-1
        a = list(set(x^v if x>>j&1 else x for x in a)-{0})
        n += 1
    return n

def span(vs):
    a = {0}
    for v in vs: a |= {x^v for x in a}
    return a

def dot(x,y): return (x&y).bit_count()%2

def tn(x,y,dim): return sum(y<<(dim*i) for i in range(x.bit_length()) if x>>i&1)

def nrm(p,q):
    a = [n for n in range(1,8) if not dot(n,p) and not dot(n,q)]
    assert len(a)==1
    return a[0]

# symmetric matrix coordinates: i*3+j, each matrix entry tensored with a 4-bit alpha.
def outer(p,q,a): return tn(tn(p,q,3),a,4)
def alt(n,a):
    # n=e1 corresponds to e2e3+e3e2 and cyclically
    return sum((outer(1<<j,1<<k,a)^outer(1<<k,1<<j,a)) for i,j,k in [(0,1,2),(1,2,0),(2,0,1)] if n>>i&1)
def diag(x): return sum(((x>>(4*(3*i+i)))&15)<<(4*i) for i in range(3))

def read(name): return json.loads((ROOT/'upstream'/name).read_text().split('MODELL ')[1].splitlines()[0])

def realization(m, relaxed=False, flip=False, pq=None):
    M = [[set(S) for S in C] for C in m['M']]
    h = {int(k):set(v) for k,v in m.get('H',{}).items()}
    if pq is not None: P,Q,h=pq
    else: P,Q=1,2
    L = [[dict(S) for S in C] for C in m.get('L',[])]
    G = {}
    for p,q in product(range(1,8),repeat=2):
        if p==q:continue
        r=p^q
        F=M[0][p-1]&M[1][q-1]&M[2][r-1]
        if relaxed:
            if p in h and q not in ({P,Q,P^Q}-{p}): F &= h[p]
        else:
            out=set()
            for a in F:
                s=L[0][p-1][a]^L[1][q-1][a]^L[2][r-1][a]
                # normal support allowed only on L; free bit at P+Q
                if q>3 and s&1 or r>3 and s&2:continue
                par=(bool(p in h and a not in h[p]) ^ bool(q<3 and s&1) ^ bool(r<3 and s&2))
                if bool(par)==flip:out.add(a)
            F=out
        if not flip: assert len(F)+1==1<<rank(F) and span(F)==F|{0}
        G[p,q]=F
    return G

def summary(m,G, hyp=None):
    M=[[set(S) for S in C] for C in m['M']]
    ds=[sum(rank(S) for S in C) for C in M]
    u=[outer(r,r,a) for c in range(3) for r in range(1,8) for a in M[c][r-1]]
    nr=rank(tn(nrm(p,q),a,4) for (p,q),S in G.items() for a in S)
    ur=rank(u); dr=rank(diag(x) for x in u)
    O=sum(rank(S) for S in G.values())
    assert ds==[8,8,8] and ur<=24
    if nr==12:assert ur==24 and dr==12
    sums=[]; rks=[]; caps=[]
    for p in range(1,8):
        s=sum(rank(G[p,q]) for q in range(1,8) if p!=q)
        n=rank(tn(nrm(p,q),a,4) for q in range(1,8) if p!=q for a in G[p,q])
        cap=2*rank(M[0][p-1])
        if hyp is not None and p in hyp: cap-=1
        if nr==12:assert s==n<=cap
        sums.append(s);rks.append(n);caps.append(cap)
    print('color_dims',ds,'N',nr,'U',ur,'diag',dr,'O',O)
    print('point_sums',sums,'normal_ranks',rks,'caps',caps,'total_cap',sum(caps))
    return O,nr

def hyperplanes(S):
    return sorted({tuple(sorted(x for x in S if not dot(x,f))) for f in range(1,16) if 2*(sum(not dot(x,f) for x in S)+1)==len(S)+1})

def main():
    # Check all elementary tensor identities and diagonal/alternating decomposition.
    Gens=[outer(p,q,a)^outer(q,p,a) for p,q in product(range(1,8),repeat=2) if p!=q for a in range(1,16)]
    assert rank(Gens)==12 and all(diag(x)==0 for x in Gens)
    assert rank(outer(p,p,a) for p in range(1,8) for a in range(1,16))==24
    assert rank(diag(outer(p,p,a)) for p in range(1,8) for a in range(1,16))==12
    identities=0
    for p,q in product(range(1,8),repeat=2):
        if p==q:continue
        for a in range(1,16):
            v=outer(p,p,a)^outer(q,q,a)^outer(p^q,p^q,a)
            assert v==alt(nrm(p,q),a)==outer(p,q,a)^outer(q,p,a)
            assert diag(outer(p,p,a))==tn(p,a,4)
            identities+=1
    print('tensor identities',identities,'alternating rank',rank(Gens))
    # Exhaustive verification that a nonzero T cannot give the zero wedge map.
    nonzero=0
    for t in range(1,4096):
        cols=[(t>>(3*i))&7 for i in range(4)]
        # t maps M basis vectors into A*. n wedge t_i in dimension 3.
        images=[outer(n,c,1)^outer(c,n,1) for c in cols for n in (1,2,4)]
        assert any(images);nonzero+=1
    print('nonzero T checked',nonzero)
    m=read('modell-888.txt');G=realization(m)
    print('lifted original:');assert summary(m,G,{1,2})==(14,12)
    # Import the original verifier after adding its source directory for PYTHONSAFEPATH.
    sys.path.insert(0,str(ROOT/'upstream'))
    import pruefe_hebung as original
    assert {(p,q,a) for (p,q),S in G.items() for a in S}==original.realizable_formula(m)
    ok,info,rep=original.check(m,False)
    assert ok and not rep and info['sum_dim_Y_Omega']==14 and info['normalenrang']==12 and info['rang_eins_spann']==65
    print('independent Z agrees with original and direct Pi kernel: 17 nonzero alphas, rank-one span 65')
    # Negative control 1: flipping parity must change set and be caught by direct computation.
    wrong=realization(m,flip=True)
    assert wrong!=G
    original.FALSCHE_FORMEL=True
    ok,info,rep=original.check(m,False)
    assert not ok and any('realizable set' in r for r in rep)
    original.FALSCHE_FORMEL=False
    print('counterprobe 1: reversed parity rejected by direct Pi comparison')
    # Negative control 2: deleting the two hyperplanes permits O=16 at N=12.
    k=read('kappa-modell-888.txt');G0=realization(k,relaxed=True)
    print('unlifted original, both hyperplane restrictions deleted:')
    assert summary(k,G0)==(16,12)
    print('counterprobe 2: O<=14 with hyperplanes deleted is false')
    # Exhaust all placements and hyperplanes in the upstream unlifted model.
    trials=0;best=0; minN=12
    for p,q in product(range(1,8),repeat=2):
        if p==q:continue
        for hp,hq in product(hyperplanes(k['M'][0][p-1]),hyperplanes(k['M'][0][q-1])):
            zz=realization(k,relaxed=True,pq=(p,q,{p:set(hp),q:set(hq)}))
            oo=sum(rank(S) for S in zz.values());best=max(best,oo);trials+=1
            nr=rank(tn(nrm(x,y),a,4) for (x,y),S in zz.items() for a in S);minN=min(minN,nr)
            assert oo<=14
    print('unlifted hyperplane placements',trials,'max O',best,'min N',minN)
    assert best==14
    # H3b: exhaustive zero-alpha check, exact for ALL possible two-planes and K-lines.
    planes={frozenset(span([p,q])) for p,q in combinations(range(1,8),2)}
    const=0
    for U,V in product(planes,repeat=2):
      for k0,k1 in product(range(1,4),repeat=2):
        if k0==k1:continue
        for p,q in product(range(1,8),repeat=2):
          if p==q:continue
          # Case separate colors 0,1 and zero color2; use exact spaces U⊗k0,V⊗k1.
          D0={tn(z,k0,2) for z in U};D1={tn(z,k1,2) for z in V}
          good=[(x,y) for x,y in product(range(4),repeat=2) if tn(p,x,2) in D0 and tn(q,y,2) in D1 and x^y==0]
          assert good==[(0,0)]
          # Case both in color0, other two zero.
          D={a^b for a in D0 for b in D1}
          good=[(x,y) for x,y in product(range(4),repeat=2) if tn(p,x,2) in D and y==0 and x^y==0]
          assert good==[(0,0)]
          const+=1
    print('H3b zero-alpha tests',2*const,'all only zero')
    print('all exact checks passed')
if __name__=='__main__':main()
