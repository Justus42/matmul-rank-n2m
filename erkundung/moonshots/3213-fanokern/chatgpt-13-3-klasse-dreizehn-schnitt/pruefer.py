#!/usr/bin/env python3
"""Complete finite checks for the 74 class-13 signatures only."""
from itertools import product
from collections import Counter
import json, hashlib
from pathlib import Path

def rk(xs):
    b={}
    for x in xs:
        while x:
            k=x.bit_length()-1
            if k in b:x^=b[k]
            else:b[k]=x;break
    return len(b)
def span(xs):
    s={0}
    for x in xs:s|={x^y for y in s}
    return s
def tp(p,x,m):
    return sum(x<<(m*i) for i in range(3) if p>>i&1)
def pfad(p,q,x,y,m):
    return tp(p,x,m)|(tp(q,y,m)<<(3*m))|(tp(p^q,x^y,m)<<(6*m))
def tensor(p,q,x,y,m):
    return tp(p,x,m)|(tp(p,y,m)<<(3*m))|(tp(q,x,m)<<(6*m))|(tp(q,y,m)<<(9*m))
def cross(a,b):
    return (((a>>1&1)*(b>>2&1) ^ (a>>2&1)*(b>>1&1))
        | (((a>>2&1)*(b&1) ^ (a&1)*(b>>2&1))<<1)
        | (((a&1)*(b>>1&1) ^ (a>>1&1)*(b&1))<<2))
def xors(xs):
    v=0
    for x in xs:v^=x
    return v

EPS=((1,0,1),(0,1,1),(1,1,0))

# Exact scalar obstruction, using all nine keys as a generous superset.
# Unlike a naked projection rank, this uses classes modulo E_Y.
def scalar_check(m,eps):
    P,Q,U=m["P"],m["Q"],m["carrier_point"]
    columns=[[],[],[]]
    assert all(t==0 for L in m["point_label_sets"] for p,t in L if p==U)
    for p,q,a,b in m["keys"]:
        A=(P if a&1 else 0)^(Q if a&2 else 0)
        B=(P if b&1 else 0)^(Q if b&2 else 0)
        for x,y in product(range(2),repeat=2):
            # raw wedge constraints for scalar phi(X) subset <U>.
            got=(cross(p,U*x),cross(q,U*y),cross(p^q,U*(x^y)))
            need=tuple(cross(t,U) if ep else 0 for t,ep in zip((A,B,A^B),eps))
            if got!=need:continue
            # Fable Satz 1, each corrected class after chi.
            z=((q if x else 0)^(B if eps[0] else 0),
               (p if y else 0)^(A if eps[1] else 0),
               (q if x^y else 0)^(B if eps[2] else 0))
            for c in range(3):columns[c].append(z[c])
    r=tuple(rk([U]+col)-1 for col in columns)
    return r

# Pencil on the 55er quotient:
# X'=(A tensor M) + B, dim M=3, dim B=2, with U=4, B=A/<U>.
# A second aligning map psi_2 = F(P tensor alpha)+T b.
# F_i: A -> B, T: B->B; normalize low bit 0 by projected H and psi_1.
def ev(a,p,n):
    return ((a&p).bit_count()&1)|(((a>>n & p).bit_count()&1)<<1)
def perp(p):return ((p&1)<<1)|(p>>1&1)
def R(P,h):
    return tp(P,h&7,3)|(((P&3) if h&8 else 0)<<9)

def pure_formula(F,T):
    h=0;rows=[]
    for P in (1,2,3,5,6,7):
        b=P&3;f=perp(b)
        row=sum(((ev(F[i],P,3)&f).bit_count()&1)<<i for i in range(3))|(((ev(T,b,2)&f).bit_count()&1)<<3)
        rows.append(row);h+=bool(row)
    urows=[sum(((ev(F[i],4,3)>>j)&1)<<i for i in range(3)) for j in range(2)]
    r=rk(urows);g=rk(rows+urows)
    return 23-h-r+g

def allowed(F,T):
    A={}
    for P in range(1,8):
        A[P]=set()
        for h in range(16):
            v=xors(ev(F[i],P,3) for i in range(3) if h>>i&1)
            if h&8:v^=ev(T,P&3,2)
            if v in (0,P&3):A[P].add(h)
    return A

def direct_tensor_check(F,T):
    A=allowed(F,T)
    pure=[tp(P,R(P,h),11) for P in A for h in A[P]]
    # Every projected Omega uses a single common h in A_P,A_Q,A_(P+Q).
    O=[tp(q,R(p,h),11) for p in range(1,8) for q in range(1,8) if q!=p for h in A[p]&A[q]&A[p^q]]
    return rk(pure),rk(pure+O)

def pencil_table():
    # 27 point-coordinate generators; four explicit relations from common M
    # coordinates and common B coordinate. Their rank and the dimension
    # of the unrestrained span are checked independently.
    base=[]
    for p in range(1,8):
        for i in range(3):base.append(tp(p,R(p,1<<i),11))
        if p!=4:base.append(tp(p,R(p,8),11))
    assert len(base)==27 and rk(base)==23
    assert direct_tensor_check((0,0,0),0)==(23,33)
    hist=Counter();full=Counter()
    for F in product(range(0,64,2),repeat=3):
        for T in range(0,16,2):
            if not(any(F) or T):continue
            n=pure_formula(F,T);hist[n]+=1
            if n<21:continue
            a,b=direct_tensor_check(F,T)
            assert a==n,(F,T,a,n)
            full[(n,b)]+=1
    assert sum(hist.values())==2**18-1
    assert sum(full.values())==sum(v for k,v in hist.items() if k>=21)
    assert all(b<33 for (a,b) in full)
    print("nonzero normalized pencils",sum(hist.values()),"pure histogram",sorted(hist.items()))
    print("direct full-span checks",sum(full.values()),"pure/joint rank histogram",sorted(full.items()))
    print("pencils spanning 33",0)

def j12(m,K,defc,stat):
    P,Q,U=m["P"],m["Q"],m["carrier_point"]
    I,R=m["I"][1],m["R"][1];i=0 if I==1 else 1;D=(P,Q)[i]^R
    assert I in (1,2) and R==U
    out=[]
    for p0 in (4,5,6,7):
        B=[{0,p0} if c==defc else {0} for c in range(3)]
        pure=[]
        for p,q,x,y in product(range(8),range(8),range(2),range(2)):
            if (p or q) and (x or y) and pfad(p,q,x,y,1)==p0<<(3*defc):
                pure.append((p,q,x,y))
        # Nonzero projected inactive Omega is impossible with one pure color.
        assert not any((x or y) and all(l*r in B[c] for c,(l,r) in enumerate(zip((p,q,p^q),(x,y,x^y))))
             for p,q in product(range(1,8),repeat=2) if p!=q for x,y in product(range(2),repeat=2))
        for values in product(range(2),repeat=6):
            stat["packet_bit_cases"]+=1
            a=[values[2*c:2*c+2] for c in range(3)]
            if a[2][0]!=a[2][1]:continue
            if a[2][0] and not(defc==2 and p0==U):continue
            if a[1][i] and not(defc==1 and p0==D):continue
            stat["carrier_bits"]+=1
            Y=pure.copy()
            for j,T in enumerate((P,Q)):
                for null in range(3):
                    r=[a[c][j] if c!=null else 0 for c in range(3)]
                    r[null]=r[(null+1)%3]^r[(null+2)%3]
                    l=[T if c!=null else 0 for c in range(3)]
                    Y.append((l[0],l[1],r[0],r[1]))
            V=rk(pfad(*t,1) for t in Y)
            need=3+V
            if need<6:continue
            stat["nontrivial_rank"]+=1
            O=[]
            for p,q,t0,t1 in K:
                ls=(p,q,p^q);ts=(t0,t1,t0^t1);opts=[]
                for x,y in product(range(2),repeat=2):
                    rs=(x,y,x^y)
                    if all(((ls[c]*rs[c]) ^ (P if ts[c]&1 and a[c][0] else 0)
                            ^ (Q if ts[c]&2 and a[c][1] else 0)) in B[c] for c in range(3)):
                        opts.append((p,q,x,y))
                if not opts:break
                O.append(opts)
            if len(O)!=len(K):continue
            stat["all_keys"]+=1
            vv=[tensor(*t,1) for t in Y]+[tensor(*t,1) for opts in O for t in opts]
            if rk(vv)<need:continue
            stat["span_union"]+=1
            for choice in product(*O):
                stat["exact_choices"]+=1
                if rk([tensor(*t,1) for t in Y+list(choice)])==need:
                    out.append((p0,values,V,choice))
    return out

def write(path,rows):
    with open(path,"w",encoding="utf-8") as f:
        for x in rows:f.write(json.dumps(x,separators=(",",":"),ensure_ascii=False)+"\n")
def read(path,sha):
    data=Path(path).read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    assert blob==sha,(path,blob,sha)
    print("input",path,"blob",blob)
    return [json.loads(line) for line in data.splitlines()]
def rowid(row):
    return tuple(tuple(row[z]) if isinstance(row[z],list) else row[z] for z in ("kappa0","j","r","e","b","D"))

def main():
    ms0=read("models.jsonl","c184eccfc031851bff8e83934edaab9a4ee8381f")
    sigs=read("surviving-signatures.jsonl","7fd89efcc448885ce2aa87d87b3d85dcdf215601")
    rows=read("rest.jsonl","db0a90a43a9d5bcbb56ceea211830ad536124dcf")
    ms={m["id"]:m for m in ms0};assert len(ms)==20 and len(sigs)==74
    good={}
    for m in ms0:
        P,Q,U=m["P"],m["Q"],m["carrier_point"];I,R=m["I"][1],m["R"][1]
        assert P==1 and Q==2 and U in (4,5,6,7) and len(m["keys"])==9
        assert m["t"]==[2,1,0]
        assert set(map(tuple,m["t0_allowed_nonzero_roles"]))=={(1,P),(2,Q),(3,U)}
        assert m["normal_maps"]==[[0,0],[cross(P,U),cross(Q,U)]]
        assert (I in (1,2) and R in (U,U^(P if I==1 else Q))) or (I==3 and R==P^Q)
        good[m["id"]]=R!=U
    assert sum(good.values())==12
    h=Counter()
    for n,m in ms.items():
        if good[n]:
            for eps in EPS:
                h[scalar_check(m,eps)]+=1
    print("common carrier models",sum(good.values()),"scalar checks",sorted(h.items()))
    assert set(h)=={(0,0,0)}
    pencil_table()
    stat=Counter();H=Counter();remaining=[];removed=[]
    for s in sigs:
        new=[]
        for tag in s["selected_model_keys"]:
            m=ms[tag["id"]];K=[m["keys"][i] for i in tag["key_indices"]]
            assert len(K)==16-s["row_key"]["kappa0"]
            if good[tag["id"]]:
                H["common_carrier_removed"]+=1
            else:
                H["j12_models"]+=1
                row=s["row_key"]
                assert row["kappa0"]==8 and row["j"]==12 and row["D"]==20
                rr=[s["signature"][0][c] for c in s["canonical_color_to_original"]]
                b=(6,7,8)
                assert sum(rr)==20 and sum(z<q for z,q in zip(rr,b))==1 and all(z<=q for z,q in zip(rr,b))
                defc=next(c for c in range(3) if rr[c]<b[c])
                sol=j12(m,K,defc,stat)
                if sol:
                    new.append(dict(tag,one_column_models=sol))
                else:H["j12_removed"]+=1
        if new:remaining.append(dict(s,selected_model_keys=new))
        else:removed.append(s)
    print("selection counts",sorted(H.items()))
    print("one column counts",sorted(stat.items()))
    print("signature survivors",len(remaining))
    assert not remaining
    # Remove exactly the covered class-13 signature keys, not other classes.
    lookup={rowid(s["row_key"]):[] for s in sigs}
    for s in sigs:lookup[rowid(s["row_key"])].append(s["signature"])
    rest=[];drops=[];empty=[]
    for r in rows:
        wanted=lookup.pop(rowid(r),[])
        a=[];b=[]
        for s in r["width_signatures"]:
            if s in wanted:
                b.append(s);wanted.remove(s)
            else:a.append(s)
        assert not wanted
        if b:drops.append(dict(r,width_signatures=b))
        if a:
            mask=0
            for s in a:mask|=s[3]
            rest.append(dict(r,width_signatures=a,keilmask=mask))
        else:empty.append(dict(r,width_signatures=[]))
    assert not lookup
    count=lambda arr:sum(len(r["width_signatures"]) for r in arr)
    assert count(drops)==74 and count(rest)+count(drops)==count(rows)
    print("initial register",len(rows),count(rows),"removed",len(drops),count(drops),
          "rest",len(rest),count(rest),"full rows empty",len(empty))
    for r in empty:print("empty row",*[r[z] for z in ("kappa0","j","r","e","b","D")])
    write("removed-signatures.jsonl",removed);write("model-rest.jsonl",remaining)
    write("removed-rows.jsonl",drops);write("rest-new.jsonl",rest);write("emptyrows.jsonl",empty)

if __name__=="__main__":
    main()
