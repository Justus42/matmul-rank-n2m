#!/usr/bin/env python3
"""Exact finite tests for the three canonical (0,1,1) rows.

Only Python standard library. The enumerated scalar tests are necessary
conditions for a lift, not a reconstruction of actual factor lists.
"""
from pathlib import Path
from itertools import product, combinations
from functools import lru_cache
from collections import Counter
import json, hashlib, sys

HERE = Path(__file__).resolve().parent
def read(name, sha):
    raw=(HERE/'input'/name).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==sha
    return [json.loads(l) for l in raw.splitlines() if l.strip()]
rows=read('rest.jsonl','49094950b09340351ffbd32afa4620007926ad7d')
models=read('rest-models.jsonl','76239c966d71d9cbf8083bc9f2e929d9dfa8fe37')
OUT=Path(sys.argv[1])
OUT.mkdir(parents=True,exist_ok=True)
def write(name,items):
    with (OUT/name).open('w') as f:
        for i in items:f.write(json.dumps(i,sort_keys=True,separators=(',',':'))+'\n')
def xor(xs):
    a=0
    for x in xs:a^=x
    return a
def par(x):return x.bit_count()&1
def span(xs):
    S={0}
    for x in xs:S|={y^x for y in S}
    return S
def coeff(g,p,L):
    # Unique coefficient of p in g = a*p+b*L, p != L.
    assert p!=L
    cand=[a for a,b in product((0,1),repeat=2) if ((p if a else 0)^(L if b else 0))==g]
    assert len(cand)==1,(g,p,L,cand)
    return cand[0]

def key_data(m):
    slots=m['slot_order'][:-1]; M=m['map']; chi=m['chi'];u_index=slots.index([0,4,0]);u=M[u_index]
    assert par(u&chi)==1
    assert par(M[-1]&chi)==1
    out=[]
    for p,q,key,xb,yb in m['active_keys']:
        a0=key&1;a1=(key>>1)&1;a2=a0^a1;b=key>>2;L=p^q
        assert p!=4 and q not in (5,6) and p!=q and 1<=p<=7 and 1<=q<=7
        assert a2==0 or L==1
        lam=coeff((1 if a0 else 0)^(2 if b else 0),p,4)
        mu=coeff(a1,q,5);nu=coeff(2 if b else 0,q,6)
        allowed=[i for i,(c,P,j) in enumerate(slots) if P==[p,q,L][c]]
        poss=[]
        for mask in range(1<<len(allowed)):
            S=[allowed[i] for i in range(len(allowed)) if (mask>>i)&1]
            xq=(u if lam else 0)^xor(M[i] for i in S if slots[i][0]==0)
            yq=xor(M[i] for i in S if slots[i][0]==1)
            zq=(M[-1] if a2 else 0)^xor(M[i] for i in S if slots[i][0]==2)
            if xq^yq^zq or par(xq&chi)!=xb or par(yq&chi)!=yb:continue
            poss.append(sum(1<<i for i in S)^((1<<len(slots)) if a2 else 0))
        assert poss
        out.append(dict(p=p,q=q,key=key,mu=mu,nu=nu,a2=a2,lam=lam,yb=yb,opts=sorted(set(poss))))
    return out

# Input register: three rows, 26 maps, 23 configurations; use the complete list.
assert len(rows)==3 and len(models)==26 and len({m['config'] for m in models})==23
assert {(r['kappa0'],r['j'],tuple(r['r']),r['D']) for r in rows}=={
    (6,11,(5,6,6),17),(7,12,(5,7,7),19),(8,12,(6,7,7),20)}
assert all(r['side']==[0,1,1] and r['pi']==3 for r in rows)
assert Counter(16-len(m['active_keys']) for m in models)=={6:6,7:17,8:3}
for m in models:
    k=16-len(m['active_keys'])
    exp={6:[[0,3,0],[0,4,0],[1,4,0],[1,4,1],[2,4,0],['extra','r2']],
         7:[[0,4,0],[1,4,0],[2,4,0],['extra','r2']],
         8:[[0,4,0],[1,4,0],['extra','r2']]}[k]
    assert m['slot_order']==exp
    assert m['k']==(2 if k==6 else 1)
    if k==6:
        assert m['chi']==2 and m['map'] in ([1,2,3,1,2,3],[1,2,2,1,2,3])
    else: assert m['chi']==1 and m['map']==[1]*len(exp)
    assert len({tuple(x[:3]) for x in m['active_keys']})==len(m['active_keys'])
    # Every old quotient-map record corresponds to its own unique row.
    idx={6:None,7:42,8:62}[k]
    if idx is not None:assert all(s[0]==idx for s in m['input_signatures'])

# 6/7: f_i(x_j)=f_i(y_j)=[i=j]. Extend by zero on u and, at k=2, on c0 point 3 slot.
small=[];large=[]
for m in models:
    K=key_data(m);kap=16-len(K)
    base=dict(config=m['config'],kappa0=kap,map=m['map'],key_data=K)
    if kap==8:
        large.append((m,K));continue
    slots=m['slot_order'][:-1]
    fixed={slots.index([0,4,0])}
    if kap==6:
        fixed.add(slots.index([0,3,0]))
        assert len(span(m['map'][i] for i in fixed))==4
    else:assert len(span(m['map'][i] for i in fixed))==2
    # Extra slots and r2 have arbitrary scalar f-values, except fixed extension values.
    F=[f for f in range(1<<len(m['map'])) if all(not ((f>>i)&1) for i in fixed)]
    cert=[]
    for carrier in ('mu','nu'):
        allowed=[]
        for p0 in range(1,8):
            for f in F:
                if all(any(par(f&o)==key[carrier] for o in key['opts'])
                       for key in K if key['p']!=p0):
                    allowed.append([p0,f])
        cert.append(allowed)
    # Both carriers must be nonzero, so both lists would have to be nonempty.
    assert not cert[0] or not cert[1],(base,cert)
    small.append(dict(**base,v=cert[0],w=cert[1]))
write('small.jsonl',small)
print('Small: exact local quotient coefficient sets, all scalar extensions')
for r in small:
    print('config',r['config'],'kappa',r['kappa0'],'map',','.join(map(str,r['map'])),
          'v',r['v'],'w',r['w'])
print('small rejected',len(small),'/ 23 maps')

# 8: common quotient J/Z_in = F2^kappa/(K0+K1).
# Process 8 active keys => 8bit vector of Lagrange multipliers per relation.
# A local type uses (k0_i,k1_i,v_i,w_i), encoded in the four low bits.
@lru_cache(None)
def possible(mask):
    return 12 in span(v for v in range(1,16) if (mask>>v)&1)
def masks_for(K):
    assert all(len(key['opts'])==1 and key['opts'][0]==((key['yb']<<1)|(key['a2']<<2)) for key in K)
    E=sum(key['yb']<<j for j,key in enumerate(K))
    T=sum(key['a2']<<j for j,key in enumerate(K))
    V=sum(key['mu']<<j for j,key in enumerate(K))
    W=sum(key['nu']<<j for j,key in enumerate(K))
    return E,T,V,W

def local_tables(K):
    E,T,V,W=masks_for(K)
    # allowed[p][q][literal v/w][lambda] = existence of scalar e,t
    allowed={}
    for p,q in product(range(1,8),repeat=2):
        if p==q:continue
        use=sum(1<<j for j,key in enumerate(K) if key['p']!=p and key['q']!=q)
        for vb,wb in [(0,0)]+([(1,0)] if q==5 else [(0,1)] if q==6 else []):
            good={(e*E ^ t*T ^ vb*V ^ wb*W)&use for e,t in product((0,1),repeat=2)}
            allowed[p,q,vb,wb]=tuple((lam&use) in good for lam in range(256))
    # With neither relation bit, a nonzero carrier bit is impossible.
    assert all(not vals[0] for (p,q,vb,wb),vals in allowed.items() if vb or wb)
    # This additional check is independent of the product masks.
    for p in range(1,8):
        vec=[key['yb']|(key['a2']<<1)|(key['mu']<<2)|(key['nu']<<3) for key in K if key['p']!=p]
        assert len(span(vec))==16
    return allowed

def delta_tables(allowed,d):
    pts=(3,5,6) if d==3 else range(1,8)
    A=[[0]*256 for _ in range(8)]
    B=[[0]*256 for _ in range(8)]
    C=[[[0]*256 for _ in range(8)] for _ in range(8)]
    for (p,q,vb,wb),vals in allowed.items():
        if p not in pts or q not in pts:continue
        for lam,ok in enumerate(vals):
            if not ok:continue
            A[p][lam]|=1<<(1|(vb<<2)|(wb<<3))
            B[q][lam]|=1<<(2|(vb<<2)|(wb<<3))
            C[p][q][lam]|=1<<(3|(vb<<2)|(wb<<3))
    return A,B,C
def carrier_support(allowed,p0,q0,l0,l1):
    S=[[set(),set()] for _ in range(2)]
    for q in (5,6):
        for p in range(1,8):
            if p==q:continue
            for b0,b1,car in product((0,1),repeat=3):
                if (b0 and p!=p0) or (b1 and q!=q0):continue
                vb,wb=(car,0) if q==5 else (0,car)
                if not allowed[p,q,vb,wb][(l0 if b0 else 0)^(l1 if b1 else 0)]:continue
                for sig in (0,1):
                    if car^(sig*b1):S[q-5][sig].add(p)
    # Adding K1 is a legitimate change of representation only in its own q group.
    choice=[]
    for i,q in enumerate((5,6)):
        opts=[0,1] if q==q0 else [0]
        sig=min(opts,key=lambda s:(len(S[i][s]),s))
        assert len(S[i][sig])<=1
        choice.append(sig)
    return [[sorted(s) for s in t] for t in S],choice

details=[];summary=[]
for m,K in large:
    allowed=local_tables(K)
    for d in (3,4):
        A,B,C=delta_tables(allowed,d);count=0;sup_counts=Counter()
        for p0,q0 in product(range(1,8),repeat=2):
            for l0 in range(256):
                for l1 in range(256):
                    mask=A[p0][l0]|B[q0][l1]|C[p0][q0][l0^l1]
                    if not possible(mask):continue
                    count+=1
                    # d=3 must already have failed moving parity.
                    assert d==4
                    S,choice=carrier_support(allowed,p0,q0,l0,l1)
                    sizes=tuple(len(S[i][choice[i]]) for i in range(2))
                    sup_counts[sizes]+=1
                    details.append(dict(config=m['config'],d=d,p0=p0,q0=q0,l0=l0,l1=l1,
                        delta_mask=mask,supports=S,choice=choice))
        assert count==(0 if d==3 else 1216)
        if d==4:assert sup_counts=={(1,1):1216}
        summary.append(dict(config=m['config'],d=d,enumerated=49*256*256,delta_pass=count,
                         confined_both=sum(sup_counts.values()),left=0))
        print('config',m['config'],'d',d,'lambda cases',49*256*256,
              'delta',count,'carrier support upper bounds',dict(sup_counts))
write('large-details.jsonl',details)
write('large-summary.jsonl',summary)
# Each confined pair contributes >=3 additional pure dimensions plus 3 old
# carriers plus 2 independent labels in the 4D moving block => 8 > f4=7.
geoms=[]
for p,q in product(range(1,8),repeat=2):
    if p==5 or q==6:continue
    # p is left colour 0 of the v-carrier Omega, q that of the w-carrier.
    a=len({p,q});b=len({p^5,q^6})
    assert a+b>=3
    geoms.append([p,q,a,b,3+a+b+2])
assert len(geoms)==36 and min(x[-1] for x in geoms)==8
write('four-cut.jsonl',geoms)
print('four-cut: minimum path dimension',min(x[-1] for x in geoms),'maximum allowed',64-12-45)
print('All 26 maps rejected; 23 configurations; 3 rows. No Brent list.')
write('rest.jsonl',[])
