#!/usr/bin/env python3
"""Class 14 only: point/label geometry, quotient span, normal annihilator."""
import json
from itertools import product
from collections import Counter
from pathlib import Path
import hashlib

PTS = tuple(range(1,8))
LABS = (0,1,2,3)

def rank(vectors):
    basis = {}
    for x in vectors:
        while x:
            k = x.bit_length()-1
            if k in basis:
                x ^= basis[k]
            else:
                basis[k] = x
                break
    return len(basis)

def local(P,Q):
    return frozenset((r,t) for r in PTS for t in LABS
                     if (not t&1 or r==P) and (not t&2 or r==Q))

def options(P,Q,t):
    """I = unique relation label; R = unique foreign point, or 0.
    For t=2 the independent 9 right vectors give I=R=0."""
    base = local(P,Q)
    if t==2:
        return [(0,0,base)]
    ans = [(i,0,base) for i in (1,2,3)]
    for I in (1,2,3):
        support_package = {p for i,p in enumerate((P,Q)) if I>>i&1}
        for a in PTS:
            for b in PTS:
                if a>=b or not support_package <= {a,b}:
                    continue
                R = a^b
                ext = frozenset((R,t) for t in LABS if t and all(
                    bool(t>>i&1)==bool(I>>i&1)
                    for i,p in enumerate((P,Q)) if p!=R))
                if ext-base:
                    ans.append((I,R,base|ext))
    return ans

def tensor(P,v,n):
    return sum(v<<(i*n) for i in range(3) if P>>i&1)

def direct_label_set(P,Q,I,S):
    """Independent check using explicit 9-generator tensor model.
    S is the set of points of the single right-relation support.
    For I=0: independent rights. Otherwise take one flagged pure generator
    per point of S not yet supplied by a flagged package generator.
    Additional flagged copies at the same point do not affect label sets."""
    pack = {p for i,p in enumerate((P,Q)) if I>>i&1}
    flags = sorted(S-pack)
    assert len(flags)<=7
    points = flags+[1]*(7-len(flags))+[P,Q]
    rel = ((1<<len(flags))-1)|(I<<7)
    if I:
        assert rel and len(S)>=2
        pivot = rel.bit_length()-1
        rights = [0]*9
        n=8
        j=0
        for k in range(9):
            if k!=pivot:
                rights[k]=1<<j
                j+=1
        rights[pivot]=0
        for k in range(9):
            if k!=pivot and rel>>k&1:
                rights[pivot]^=rights[k]
        # All seven original pure rights independent.
        assert rank(rights[:7])==7
        assert rank(rights)==8
    else:
        n=9
        rights=[1<<i for i in range(9)]
    T=[tensor(p,v,n) for p,v in zip(points,rights)]
    assert rank(T)==9
    sums=[0]
    for v in T:
        sums += [u^v for u in sums]
    found=set((p,0) for p in PTS)  # zero tensor has label zero
    for selector,u in enumerate(sums):
        if not u:
            assert selector==0
            continue
        chunks=[(u>>(i*n))&((1<<n)-1) for i in range(3)]
        nonzero={a for a in chunks if a}
        if len(nonzero)==1:
            p=sum(1<<i for i,a in enumerate(chunks) if a)
            found.add((p,selector>>7))
    return frozenset(found)

def verify_options(P,Q):
    assert set(options(P,Q,2)) == {(0,0,direct_label_set(P,Q,0,set()))}
    base=local(P,Q)
    exact=set();tested=0
    for I in (1,2,3):
        pack={p for i,p in enumerate((P,Q)) if I>>i&1}
        for bits in range(1,128):
            S={p for p in PTS if bits>>(p-1)&1}
            if len(S)<2 or not pack<=S:
                continue
            L=direct_label_set(P,Q,I,S)
            foreign={p for p,t in L-base}
            assert len(foreign)<=1
            R=next(iter(foreign),0)
            exact.add((I,R,L));tested+=1
    assert exact==set(options(P,Q,1)),(P,Q,exact^set(options(P,Q,1)))
    print("direct tensor control",P,Q,"support-point sets",tested,
          "distinct options",len(exact))

def keys(L):
    """All allowed active keys. Distinct in the maximal-inactive basis."""
    return [(p,q,a,b) for p in PTS for q in PTS if p!=q
            for a in LABS for b in LABS if a or b
            if (p,a) in L[0] and (q,b) in L[1] and (p^q,a^b) in L[2]]

def bit(I,t):
    # Unique nonzero linear map T -> F2 with kernel <I>.
    return int(t not in (0,I))

def proj(P,Q,I,t):
    return (P if t&1 and bit(I,1) else 0) ^ (Q if t&2 and bit(I,2) else 0)

def outputs(P,Q,Is,key):
    p,q,a,b=key
    pts=(p,q,p^q);labs=(a,b,a^b)
    rho=[]
    for c in range(3):
        v=proj(P,Q,Is[c],labs[c])
        assert v in (0,pts[c]),(P,Q,Is,key,c,v)
        rho.append(bool(v))
    # Fable Satz 1, each corrected class, in A ⊗ (W_hat_c/W_c).
    return ((q if rho[0] else 0)^proj(P,Q,Is[0],b),
            (p if rho[1] else 0)^proj(P,Q,Is[1],a),
            (q if rho[2] else 0)^proj(P,Q,Is[2],b))

def parity(x):
    return x.bit_count()&1

def normal_space(P,Q,L):
    # Scalar coefficient maps T -> A*; all linear constraints are binary.
    return [(a,b) for a,b in product(range(8),repeat=2)
            if not parity(a&P) and not parity(b&Q)
            and all(not parity(((a if t&1 else 0)^(b if t&2 else 0))&p)
                    for l in L for p,t in l)]

def enumerate_models():
    results=[]
    for equal in (False,True):
        P=1; Q=1 if equal else 2
        verify_options(P,Q)
        for ts in product((1,2),repeat=3):
            hist=Counter();post_count=Counter();post_quot=Counter()
            nrhist=Counter(); survivors=[]
            for oo in product(*(options(P,Q,t) for t in ts)):
                L=[v[2] for v in oo]
                ks=keys(L)
                hist[len(ks)]+=1
                if len(ks)<8:
                    continue
                post_count[len(ks)]+=1
                assert ts==(1,1,1),ts
                I=tuple(v[0] for v in oo)
                cc=[outputs(P,Q,I,v) for v in ks]
                r=tuple(rank([x[c] for x in cc]) for c in range(3))
                if min(r)<2:
                    continue
                post_quot[len(ks)]+=1
                N=normal_space(P,Q,L)
                nr=rank([x for row in N for x in row])
                nrhist[nr]+=1
                if nr>=2:
                    survivors.append({"equal":equal,"ts":ts,
                      "options":[[i,R,sorted(l)] for i,R,l in oo],
                      "keys":ks, "quotient_ranks":r,"normal_maps":N})
            print("equal",int(equal),"t",ts,"models",sum(hist.values()),
                  "maxkeys",max(hist),"after count",sum(post_count.values()),
                  "after quotient",sum(post_quot.values()),
                  "normal rank histogram",sorted(nrhist.items()),
                  "after",len(survivors))
            results.append((equal,ts,survivors))
    return results

def isclass14(s):
    return tuple(s[1])==tuple(s[2])==(7,7,7)

def write_jsonl(path,rows):
    with open(path,"w",encoding="utf-8") as f:
        for x in rows:
            f.write(json.dumps(x,separators=(",",":"),ensure_ascii=False)+"\n")

def register(results):
    data=Path("input.jsonl").read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    rows=[json.loads(line) for line in data.splitlines()]
    # Non-zero normal rank >=2 is required; sigma=0 excluded by TZ §3.
    empty = all(not s for _,_,s in results)
    assert empty, "There are unresolved models; no register deletion justified."
    kept=[];removed=[];emptyrows=[];counts=Counter()
    for r in rows:
        a=[s for s in r["width_signatures"] if isclass14(s)]
        b=[s for s in r["width_signatures"] if not isclass14(s)]
        if a:
            removed.append(dict(r,width_signatures=a))
            counts[r["kappa0"]]+=len(a)
        if b:
            # recompute the OR of the retained masks; preserve unknown metadata.
            # All signatures outside class 14 are unchanged.
            mask=0
            for s in b:mask |= s[3]
            kept.append(dict(r,width_signatures=b,keilmask=mask))
        else:
            emptyrows.append(dict(r,width_signatures=[]))
    count=lambda arr:sum(len(r["width_signatures"]) for r in arr)
    print("source blob",blob)
    print("input rows",len(rows),"signatures",count(rows))
    print("class14 removed",len(removed),"rows",count(removed),"signatures")
    print("removed by kappa0",sorted(counts.items()))
    print("class14 survivors",0)
    print("all classes residual rows",len(kept),"signatures",count(kept))
    print("empty full rows",len(emptyrows))
    for r in emptyrows:
        print("empty row",r["kappa0"],r["j"],r["r"],r["e"],r["b"],r["D"])
    write_jsonl("removed.jsonl",removed)
    write_jsonl("rest.jsonl",kept)
    write_jsonl("emptyrows.jsonl",emptyrows)
    write_jsonl("models-rest.jsonl",[s for _,_,ls in results for s in ls])
    assert count(rows)==count(kept)+count(removed)
    assert count(removed)==68 and len(removed)==68

if __name__=="__main__":
    register(enumerate_models())
