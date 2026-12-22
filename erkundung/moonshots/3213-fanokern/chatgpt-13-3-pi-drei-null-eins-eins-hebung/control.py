#!/usr/bin/env python3
"""Second, literal control of the 3648 surviving multiplier records.

No import from check.py. Independently evaluates the scalar equations per key
instead of the packed active-word masks. Tests parity and confinement using
the full list of local index types.
"""
from pathlib import Path
from itertools import product
from collections import defaultdict, Counter
import json,sys
P=Path(__file__).resolve().parent
O=Path(sys.argv[1])
m={x['config']:x for x in map(json.loads,(P/'input/rest-models.jsonl').read_text().splitlines()) if len(x['active_keys'])==8}
def coeff(g,p,L):
    assert p!=L
    xs=[a for a,b in product((0,1),repeat=2) if ((a*p)^(b*L))==g]
    assert len(xs)==1
    return xs[0]
# Build all possible lambda masks by explicit equation rows, independently
# of the packed E,T,V,W construction.
tables={}
for conf,M in m.items():
    T={}
    for p,q in product(range(1,8),repeat=2):
        if p==q:continue
        for cv,cw in [(0,0)]+([(1,0)] if q==5 else [(0,1)] if q==6 else []):
            allowed=set()
            for e,t in product((0,1),repeat=2):
                req=0;free=[]
                for j,(P0,Q0,k,xbit,ybit) in enumerate(M['active_keys']):
                    if p==P0 or q==Q0:
                        free.append(1<<j);continue
                    a2=(k&1)^((k>>1)&1)
                    mu=coeff((k>>1)&1,Q0,5)
                    nu=coeff(2 if k>>2 else 0,Q0,6)
                    req|=(ybit*e ^ a2*t ^ mu*cv ^ nu*cw)<<j
                vals={req}
                for f in free:vals|={v^f for v in vals}
                allowed|=vals
            T[p,q,cv,cw]=allowed
    tables[conf]=T
checks=Counter()
for ln in (O/'large-details.jsonl').read_text().splitlines():
    R=json.loads(ln);T=tables[R['config']]
    p0,q0,L0,L1=R['p0'],R['q0'],R['l0'],R['l1']
    types=set();S=[[set(),set()] for _ in range(2)]
    for (p,q,cv,cw),allowed in T.items():
        for k0,k1 in product((0,1),repeat=2):
            if k0 and p!=p0 or k1 and q!=q0:continue
            if ((L0*k0)^(L1*k1)) not in allowed:continue
            types.add(k0+2*k1+4*cv+8*cw)
            if q in (5,6):
                for s in (0,1):
                    if (cv if q==5 else cw)^(s*k1):S[q-5][s].add(p)
    types.discard(0)
    assert sum(1<<v for v in types)==R['delta_mask']
    # direct XOR subset test (no Gaussian basis)
    assert any(__import__('functools').reduce(int.__xor__,ss,0)==12
               for ss in (tuple(v for i,v in enumerate(types) if (b>>i)&1)
                          for b in range(1<<len(types))))
    assert [[sorted(s) for s in t] for t in S]==R['supports']
    for i,q in enumerate((5,6)):
        s=R['choice'][i]
        assert s==0 or q==q0
        assert len(S[i][s])==1
    checks[R['config']]+=1
assert checks=={0:1216,1:1216,2:1216}
print('Literal scalar equation control:',dict(sorted(checks.items())))
