"""Finite mask filter for H5 theta=1. All spaces are over F_2."""
import argparse
import collections
import itertools
import json
from pathlib import Path

def tensor(p, v):
    return sum(v << (2*i) for i in range(3) if (p >> i) & 1)

def rank(xs):
    span = {0}
    for x in xs:
        if x not in span:
            span |= {a ^ x for a in span}
    return len(span).bit_length()-1

def decode(row):
    P,Q,e,beta,w,ts,t,m,cap,col = row
    assert P==Q[0]==1 and Q==[1,2,3]
    assert e in ([1,0,2],[1,2,0])
    assert sum(beta)==24 and sum(x+1+(j==2) for x,j in zip(beta,e))==28
    assert max(x+1+(j==2) for x,j in zip(beta,e))<=12
    assert all(0<=x-y<=1 for x,y in zip(beta,w))
    assert all(rank(s)==j for s,j in zip(ts,t))
    # Register's actual order: (p,q) lexicographic, then nonzero bits a.
    allkeys=[]
    for p,q in itertools.permutations(range(1,8),2):
        for a in range(1,8):
            a0,a1,b=a&1,(a>>1)&1,a>>2
            ls=tuple(x^(b if h==1 else 2*b if h==2 else 0)
                     for x,h in zip((a0,a1,a0^a1),e))
            if sum(bool(x) for x in ls)==1:
                assert ls[e.index(2)]==3
                continue
            assert any(ls)
            allkeys.append(((p,q,p^q),a,ls))
    mask=int(m,16)
    assert mask>>len(allkeys)==0
    selected=[key for i,key in enumerate(allkeys) if mask>>i&1]
    assert capacity(selected)==cap
    assert any(l==tuple(Q) and a==4 for l,a,ls in selected)
    return [k for k in selected if k[2][e.index(2)] !=3]

def capacity(keys):
    by=collections.defaultdict(list)
    for l,a,ls in keys: by[l].append(a)
    return sum(rank(b) for b in by.values())

def columns(row,k):
    P,Q,e,beta,w,ts,t,m,cap,col=row
    l,a,ls=k
    a0,a1,b=a&1,(a>>1)&1,a>>2
    cross=[]
    for c in range(3):
        ac=(a0,a1,a0^a1)[c]
        r=ts[c][0]
        z=ts[c][1] if e[c]==2 else r if e[c]==1 else 0
        T=tensor(P,ac*r)^tensor(Q[c],b*z)
        vv=[v for v in range(4) if tensor(l[c],v)==T]
        assert len(vv)==1
        nc=tensor((l[1],l[0],l[1])[c],vv[0])^tensor(P,(a0 if c==1 else a1)*r)^tensor((Q[1],Q[0],Q[1])[c],b*z)
        cross.append((nc<<1)|b)
    return cross

def metrics(row,keys):
    cap=capacity(keys)
    cols=[columns(row,k) for k in keys]
    rr=tuple(rank([v[c] for v in cols]) for c in range(3))
    return cap,rr

def variants(row,keys,relaxed=False):
    P,Q,e,*_=row
    forks=[]
    if not relaxed:
        for c in range(3):
            for lab in range(1,3 if e[c]==2 else 2):
                native=P if lab==1 else Q[c]
                others=sorted({l[c] for l,a,ls in keys if ls[c]==lab and l[c]!=native})
                if len(others)>1: forks.append((c,lab,native,others))
    for ch in itertools.product(*(f[-1] for f in forks)):
        yield [k for k in keys
               if all(k[2][c]!=j or k[0][c] in (p,s)
                      for (c,j,p,_),s in zip(forks,ch))]

def test(path,relaxed=False,drop_cross=False):
    rows=[json.loads(line) for line in Path(path).read_text().splitlines()]
    stats=collections.Counter();maxcaps=collections.Counter()
    survivors=[];bytype=collections.defaultdict(collections.Counter)
    for i,row in enumerate(rows):
        P,Q,e,beta,w,ts,t,m,cap,col=row
        keys=decode(row)
        need=tuple(max(0,18+x-3*y) for x,y in zip(beta,w))
        best=0;good=False
        typ=(tuple(beta),tuple(w),tuple(t))
        bytype[typ]["rows"]+=1
        for v in variants(row,keys,relaxed):
            stats["branches"]+=1
            cp,rr=metrics(row,v);best=max(best,cp)
            if cp<7: stats["capacity_fail"]+=1;continue
            if not drop_cross and any(a<b for a,b in zip(rr,need)):
                stats["cross_fail"]+=1;continue
            if not any(l==tuple(Q) and a==4 for l,a,ls in v):
                stats["reference_fail"]+=1;continue
            stats["pass"]+=1;good=True
        maxcaps[best]+=1
        if good:
            survivors.append(i);bytype[typ]["rows_pass"]+=1
    print(Path(path).name, "rows", len(rows), "branches",stats["branches"],
          "capacity fail",stats["capacity_fail"],"cross fail",stats["cross_fail"],
          "reference fail",stats["reference_fail"],"branches pass",stats["pass"],
          "rows pass",len(survivors))
    print("max capacity histogram",sorted(maxcaps.items()))
    if survivors: print("first survivor",survivors[0])
    else:
        for (beta,w,t),ct in sorted(bytype.items()):
            print("type",beta,w,t,ct["rows"],ct["rows_pass"])
    return survivors

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--relaxed",action="store_true")
    p.add_argument("--drop-cross",action="store_true")
    p.add_argument("--out",type=Path)
    opt=p.parse_args()
    files=["input/rest-foreign.jsonl","input/uone-theta1.jsonl"]
    if opt.relaxed or opt.drop_cross:
        # Demand the same conclusion after deleting one of its hypotheses.
        # This demand MUST fail with exit 7.
        survive=test(files[0], opt.relaxed,opt.drop_cross)
        if survive: raise SystemExit(7)
        raise SystemExit(8)
    for f in files:
        survive=test(f)
        if opt.out:
            (opt.out/(Path(f).stem+".surviving.txt")).write_text(
                "".join(str(i)+"\n" for i in survive))
        assert not survive
