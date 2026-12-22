#!/usr/bin/env python3
import json, hashlib
from pathlib import Path
from itertools import product, combinations
from functools import lru_cache
from collections import Counter
PNS=tuple(range(1,8))
LAB=range(4)
CLASSES=[
((5,5),(5,5),(11,10)),((5,5),(5,5),(11,11)),((5,5),(6,6),(10,9)),((5,5),(6,6),(10,10)),((5,5),(7,6),(9,9)),
((5,5),(7,7),(9,8)),((5,5),(7,7),(9,9)),((5,5),(8,6),(8,8)),((5,5),(8,7),(8,8)),((5,5),(8,8),(8,8))]
TYPES=[[(2,2,0)],[(2,2,0)],[(2,2,0)],[(2,2,0)],[(2,2,t) for t in (0,1,2)],
[(2,u,v) for u,v in product((1,2),repeat=2)],[(2,u,v) for u,v in product((1,2),(0,1,2))],
[(2,2,t) for t in (0,1,2)],[(2,u,v) for u,v in product((1,2),(0,1,2))],[(2,u,v) for u,v in product((0,1,2),repeat=2)]]
def rank(xs):
    b={}
    for x in xs:
        while x:
            k=x.bit_length()-1
            if k in b:x^=b[k]
            else:b[k]=x;break
    return len(b)
def tp(p,x,n=3):return sum(x<<(n*i) for i in range(3) if p>>i&1)
def dot(p,q):return (p&q).bit_count()%2
def cross(p,q):return ((p>>1&1)*(q>>2&1)^(p>>2&1)*(q>>1&1))|(((p>>2&1)*(q&1)^(p&1)*(q>>2&1))<<1)|(((p&1)*(q>>1&1)^(p>>1&1)*(q&1))<<2)
def local(P,Q):return frozenset((p,t) for p,t in product(PNS,LAB) if (not t&1 or p==P) and (not t&2 or p==Q))
def val(points,bits):
    x=0
    for j,p in enumerate(points):
        if bits>>j&1:x^=p
    return x
def decode(P,Q,beta,w,t,extra,n,slots):
    # Independent check of actual simple tensor label set, for witness.
    slots=list(slots)+[(0,1)]*(w-len(slots))
    points=(*extra,P,Q); h=w+t
    right=[sum(1<<j for j,(a,d) in enumerate(slots) if a>>i&1) for i in range(len(points))]
    if t==1:
        for i in range(2):
            if n>>i&1:right[len(extra)+i]|=1<<w
    vals=[tp(d,1<<j,h) for j,(a,d) in enumerate(slots)]+[tp(p,r,h) for p,r in zip(points,right)]
    assert len(vals)==beta+2 and rank(vals)==beta+2
    sums=[0]
    for v in vals:sums += [x^v for x in sums]
    out={(p,0) for p in PNS};M=(1<<h)-1
    for i,x in enumerate(sums):
        if not x:continue
        c=[x>>(h*j)&M for j in range(3)]
        if len(set(c)-{0})==1:
            p=sum(1<<j for j,u in enumerate(c) if u)
            out.add((p,i>>beta))
    return frozenset(out)

@lru_cache(None)
def options(P,Q,beta,w,t):
    # Exact on t<2 for beta-w <=1; t=2 uses label-directness only.
    if t==2:return [(local(P,Q),0,(),())]
    d=beta-w
    assert d in (0,1)
    # coefficients in (extra pure, package 1, package 2)
    B=1<<d; C=B*4
    result={}
    for extra in product(PNS,repeat=d):
      pts=(*extra,P,Q)
      for n in ((0,) if t==0 else (1,2,3)):
        def v0(c):return val((P,Q),(c>>d)&n)
        # Reps: all nonzero label and all choices of extra coefficients.
        keys=[(p,c) for p in PNS for c in range(B,C)]
        L=sum(1<<i for i,(p,c) in enumerate(keys) if v0(c) in (0,p))
        D=sum(1<<(c-1) for c in range(1,C) if v0(c)==0)
        typ=[]
        for a,p0 in product(range(1,C),PNS):
            M=sum(1<<i for i,(p,c) in enumerate(keys) if val(pts,a&c) in (0,p,p0,p^p0))
            E=sum(1<<(c-1) for c in range(1,C) if val(pts,a&c) in (0,p0))
            typ.append((a,p0,M,E))
        states={(L,D):()}
        for z in range(w):
            ns=states.copy()
            for (l,e),wit in states.items():
                for a,p0,m,f in typ:
                    k=l&m,e&f
                    if k not in ns:ns[k]=wit+((a,p0),)
            if len(ns)==len(states):break
            states=ns
        for (l,e),wit in states.items():
            if e:continue
            allowed=frozenset([(p,0) for p in PNS]+[(p,c>>d) for i,(p,c) in enumerate(keys) if l>>i&1])
            k=(allowed,n)
            if k not in result:result[k]=(allowed,n,extra,wit)
        print("DP",P,Q,beta,w,t,extra,n,"rounds",z+1,"states",len(states),"labelsets",len(result),flush=True)
    # Validation of all local label witnesses; explicit tensor sum not DP.
    for a,n,e,wi in result.values():
        assert decode(P,Q,beta,w,t,e,n,wi)==a
    return list(result.values())
def keys(LL):
    return [(p,q,a,b) for p,q in product(PNS,repeat=2) if p!=q for a,b in product(LAB,repeat=2) if a or b
          if (p,a) in LL[0] and (q,b) in LL[1] and (p^q,a^b) in LL[2]]
def normals(LL):
    return [(a,b) for a,b in product(range(8),repeat=2) if all(not dot(p,(a if t&1 else 0)^(b if t&2 else 0)) for L in LL for p,t in L)]
def qdata(P,Q,ts,ns,k):
    p,q,a,b=k;ls=(p,q,p^q);labs=(a,b,a^b)
    raw=[];out=[]
    for c in range(3):
        t=ts[c];n=ns[c]
        if t==0:r=0;z=0
        elif t==1:
            v=val((P,Q),labs[c]&n);assert v in (0,ls[c]);r=int(bool(v))
            z=(q,p,q)[c]*r^val((P,Q),(b,a,b)[c]&n)
        else:
            r=labs[c]
            z=tp((q,p,q)[c],r,2)^tp(P,(b,a,b)[c]&1,2)^tp(Q,(b,a,b)[c]&2,2)
        raw.append(r);out.append(z)
    return raw,out
# At t=1 store z as a 3-bit left vector; t=2 tensor uses 2 bits per row.
def rc(c,p,r,ts):return tp(p,r,ts[c]) if ts[c] else 0
def cap(K):
    by={}
    for p,q,a,b in K:by.setdefault((p,q),[]).append(a|(b<<2))
    return sum(map(rank,by.values()))
def catalogue():
    models=[];stats={}
    for c,cl in enumerate(CLASSES,1):
      bt,w=zip(*cl)
      for ts in TYPES[c-1]:
       for P,Q in [(1,2),(1,1)]:
        opt=[options(P,Q,b,v,t) for (b,v),t in zip(cl,ts)]
        H=Counter();Hq=Counter();Hn=Counter();total=0
        for oo in product(*opt):
            LL=[z[0] for z in oo];ns=[z[1] for z in oo]
            K=keys(LL);cp=cap(K);H[cp]+=1
            if cp<8:continue
            # require raw and corrected cross channel ranks, outer if distinct
            if P!=Q and not any((p|q)&4 for p,q,a,b in K):continue
            req=[max(0,16+bt[i]-3*w[i]) for i in range(3)]
            vals=[qdata(P,Q,ts,ns,key) for key in K]
            if any(rank(v[1][i] for v in vals)<req[i] for i in range(3)):continue
            if any(rank(rc(i,(p,q,p^q)[e],v[0][i],ts) for (p,q,a,b),v in zip(K,vals))<req[i] for i in range(3) for e in range(3) if e!=i):continue
            Hq[cp]+=1
            N=normals(LL);rn=rank(x for r in N for x in r);Hn[rn]+=1
            if rn<=1 and max(bt)<=8:continue
            models.append(dict(id=len(models),cls=c,P=P,Q=Q,t=ts,n=ns,keys=K,capacity=cp,normals=N,normalrank=rn,
                               local=[dict(labels=sorted(a),n=n,extra=e,slots=wi) for a,n,e,wi in oo]))
            total+=1
        print("SUMMARY",c,ts,P,Q,"models",sum(H.values()),"cap",max(H),"after count",sum(v for k,v in H.items() if k>=8),"after Q",sum(Hq.values()),"normal",sorted(Hn.items()),"kept",total,flush=True)
    return models

def write(path,rows):
    with open(path,"w") as f:
        for r in rows:print(json.dumps(r,separators=(",",":")),file=f)

def register():
    data=Path("input.jsonl").read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    assert blob=="1159c94c640f63c8c923ddd21bff6b3820847f95"
    rows=[json.loads(line) for line in data.splitlines()]
    H=Counter();gone=[];rest=[];empty=[];siglog=[]
    for z,row in enumerate(rows):
        a=[];b=[]
        for i,s in enumerate(row["width_signatures"]):
            cl=tuple(sorted(zip(s[1],s[2])))
            if cl not in CLASSES:a.append(s);continue
            c=CLASSES.index(cl)+1;H[c]+=1;b.append(s)
            order=sorted(range(3),key=lambda q:(s[1][q],s[2][q]))
            siglog.append(dict(row=z,signature_index=i,cls=c,canonical_color_to_original=order,
                 row_key={x:row[x] for x in ("kappa0","j","r","e","b","D")},signature=s))
        if b:gone.append(dict(row,width_signatures=b))
        if a:rest.append(dict(row,width_signatures=a))
        else:empty.append(dict(row,width_signatures=[]))
    print("SOURCE",blob,"rows",len(rows),"sig",sum(H.values()))
    print("CLASS COUNTS",sorted(H.items()))
    print("TOTAL remaining rows",len(rest),"sig",sum(len(r["width_signatures"]) for r in rest),"empty",len(empty))
    assert len(rows)==60 and sum(H.values())==2731 and not rest
    write("rest-new.jsonl",rest);write("removed.jsonl",gone);write("emptyrows.jsonl",empty)
    write("removed-signatures.jsonl",siglog)
if __name__=="__main__":
    models=catalogue()
    write("models-stage1.jsonl",models)
    print("ALL MODELS",len(models))
    assert len(models)==148
