#!/usr/bin/env python3
"""Classes 11--13 only, 13.3 pi'=4."""
import json, hashlib
from pathlib import Path
from itertools import product, combinations
from functools import lru_cache
from collections import Counter

PTS=tuple(range(1,8)); LABS=tuple(range(4))
KEY21=tuple((p,t) for p in PTS for t in (1,2,3))
ALL=(1<<len(KEY21))-1
def parity(x): return x.bit_count()&1
def rank(xs):
    b={}
    for x in xs:
        while x:
            i=x.bit_length()-1
            if i in b:x^=b[i]
            else:b[i]=x;break
    return len(b)
def xor(xs):
    a=0
    for x in xs:a^=x
    return a
def tp(p,x,n):
    return sum(x<<(n*i) for i in range(3) if p>>i&1)
def cross(p,q):
    return (((p>>1&1)*(q>>2&1) ^ (p>>2&1)*(q>>1&1))
    | (((p>>2&1)*(q&1) ^ (p&1)*(q>>2&1))<<1)
    | (((p&1)*(q>>1&1) ^ (p>>1&1)*(q&1))<<2))
def local(P,Q):
    return frozenset((r,t) for r in PTS for t in LABS
                     if (not t&1 or r==P) and (not t&2 or r==Q))
def opts1(P,Q):
    base=local(P,Q)
    ans=[(i,0,base) for i in (1,2,3)]
    for I in (1,2,3):
        S={p for i,p in enumerate((P,Q)) if I>>i&1}
        for a,b in combinations(PTS,2):
            if not S<={a,b}:continue
            R=a^b
            ext=frozenset((R,t) for t in LABS if t and all(
                bool(t>>i&1)==bool(I>>i&1)
                for i,p in enumerate((P,Q)) if p!=R))
            if ext-base:ans.append((I,R,base|ext))
    return ans
def raw(P,Q,a,t):
    return (P if a&t&1 else 0)^(Q if a&t&2 else 0)
def decode(L):
    return frozenset([(p,0) for p in PTS]+[v for i,v in enumerate(KEY21) if L>>i&1])
def direct0(P,Q,beta,wit):
    """Check a concrete witness with independent pure rights directly."""
    slots=list(wit)+[(0,1)]*(beta-len(wit))
    rs=[sum(1<<j for j,(a,d) in enumerate(slots) if a>>i&1) for i in range(2)]
    T=[tp(d,1<<j,beta) for j,(a,d) in enumerate(slots)]+[tp(P,rs[0],beta),tp(Q,rs[1],beta)]
    assert rank(T)==beta+2
    sums=[0]
    for v in T:sums += [x^v for x in sums]
    out={(p,0) for p in PTS}
    for i,x in enumerate(sums):
        if not x:
            assert i==0
            continue
        chunks=[(x>>(beta*j))&((1<<beta)-1) for j in range(3)]
        if len(set(chunks)-{0})==1:
            p=sum(1<<j for j,c in enumerate(chunks) if c)
            out.add((p,i>>beta))
    return frozenset(out)

@lru_cache(None)
def opts0(P,Q,beta):
    # for each pure basis position: two relation coefficients a, left point d.
    # L contains allowed (point,label), dep marks potential D-basis relations.
    types=[]
    for a,d in product((1,2,3),PTS):
        L=sum(1<<i for i,(p,t) in enumerate(KEY21) if raw(P,Q,a,t) in (0,p,d,p^d))
        dep=sum(1<<(t-1) for t in (1,2,3) if raw(P,Q,a,t) in (0,d))
        types.append((a,d,L,dep))
    states={(ALL,7):()}
    for n in range(beta):
        ns=states.copy() # zero-role pure slot has no effect
        for (L,dep),w in states.items():
            for a,d,M,b in types:
                k=(L&M,dep&b)
                if k not in ns:ns[k]=w+((a,d),)
        if len(ns)==len(states):break
        states=ns
    out=[]
    for (L,dep),w in sorted(states.items()):
        if dep:continue
        poss=decode(L)
        # independent direct full tensor check for each represented state.
        assert direct0(P,Q,beta,w)==poss
        # Every actual nonzero role in a realisation of this mask lies here.
        allowed=tuple((a,d) for a,d,M,b in types if (L&M)==L)
        out.append((poss,w,allowed))
    print("two-relation DP",P,Q,beta,"rounds",n+1,"states",len(states),
          "independent states",len(out),"direct tensor checks",len(out))
    return tuple(out)

def keys(L):
    return [(p,q,a,b) for p in PTS for q in PTS if p!=q for a in LABS for b in LABS
            if a or b if (p,a) in L[0] and (q,b) in L[1] and (p^q,a^b) in L[2]]
def normal(P,Q,LL):
    return [(a,b) for a,b in product(range(8),repeat=2)
            if not parity(a&P) and not parity(b&Q)
            and all(not parity(((a if t&1 else 0)^(b if t&2 else 0))&p)
                    for L in LL for p,t in L)]
def C1(P,Q,I,t):
    return (P if t&1 and I!=1 else 0)^(Q if t&2 and I!=2 else 0)
def bar_right(P,Q,ts,Is,k):
    p,q,a,b=k;ls=(p,q,p^q);labs=(a,b,a^b);rs=[]
    for c in range(3):
        if ts[c]==0:rs.append(0)
        elif ts[c]==1:
            d=C1(P,Q,Is[c],labs[c]);assert d in (0,ls[c])
            rs.append(int(bool(d)))
        else:
            assert (ls[c],labs[c]) in local(P,Q)
            rs.append(labs[c])
    return rs
def outputs(P,Q,ts,Is,k):
    p,q,a,b=k;rs=bar_right(P,Q,ts,Is,k)
    out=[]
    for c in range(3):
        if ts[c]==0:out.append(0);continue
        r=rs[c];point=(q,p,q)[c];other=(b,a,b)[c]
        if ts[c]==1:out.append((point if r else 0)^C1(P,Q,Is[c],other))
        else:out.append(((point if r&1 else 0)^((point if r&2 else 0)<<3)
             ^(P if other&1 else 0)^((Q if other&2 else 0)<<3)))
    return out

# A distinct point pair suffices for the one remaining class/model.
# Normalize color order to (6,7,8), transport the three jointly (GL2).
def all_models():
    ss=[]
    for P,Q in [(1,2),(1,1)]:
        L2=local(P,Q)
        L1=opts1(P,Q)
        L0_8=opts0(P,Q,8)
        L0_9=opts0(P,Q,9)
        for cls,bet,w,tt0 in [
            (11,(6,6,9),(6,6,9),(2,2)),
            (12,(6,7,8),(6,6,8),(2,2)),
            (13,(6,7,8),(6,7,8),(2,1)),
            (13,(6,7,8),(6,7,8),(2,2))]:
            for t in (0,1,2):
                tt=tt0+(t,)
                # V1 renders some patterns impossible, but count them too.
                O=[[(0,0,L2,(),())] if x==2 else
                   [(i,R,L,(),()) for i,R,L in L1] if x==1 else
                   [(0,0,L,wit,allowed) for L,wit,allowed in (L0_9 if cls==11 else L0_8)]
                   for x in tt]
                H=Counter();Hq=Counter();Hn=Counter();surv=[]
                for oo in product(*O):
                    LL=[z[2] for z in oo]
                    K=keys(LL);H[len(K)]+=1
                    if len(K)<8:continue
                    Is=tuple(z[0] for z in oo)
                    rq=tuple(rank([outputs(P,Q,tt,Is,k)[c] for k in K]) for c in range(3))
                    req=tuple(max(0,39-(3*w[c]+23-bet[c])) for c in range(3))
                    if any(r<q for r,q in zip(rq,req)):continue
                    Hq[len(K)]+=1
                    N=normal(P,Q,LL)
                    nr=rank([x for row in N for x in row]);Hn[nr]+=1
                    if nr<2 and max(bet)<=8:continue
                    # If max beta >8, sigma=0 cannot be excluded this way.
                    assert cls==13 and P!=Q and tt==(2,1,0) and len(K)==9
                    assert len(N)==2
                    # All survivors force one common outer pure carrier.
                    A=oo[2][4]
                    D=[d for a,d in A if a==3]
                    assert len(D)==1
                    U=D[0];assert U not in (0,P,Q,P^Q)
                    assert set(A)=={(1,P),(2,Q),(3,U)}
                    assert N in [[(0,0),(cross(P,U),cross(Q,U))]]
                    assert oo[1][1]!=0
                    I,R=oo[1][:2]
                    if I==3:assert R==P^Q
                    else:assert R in (U,U^(P if I==1 else Q))
                    surv.append({"class":cls,"P":P,"Q":Q,"t":tt,"I":Is,"R":tuple(z[1] for z in oo),
                            "point_label_sets":[sorted(z) for z in LL],
                            "t0_witness":oo[2][3],"t0_allowed_nonzero_roles":A,
                            "carrier_point":U,"normal_maps":N,"keys":K,"all_key_quotient_ranks":rq})
                print("case",cls,"equal",int(P==Q),"t",tt,"models",sum(H.values()),
                      "maxkeys",max(H),"after count",sum(v for k,v in H.items() if k>=8),
                      "after quotient",sum(Hq.values()),"normal hist",sorted(Hn.items()),"survivors",len(surv))
                for m in surv:
                    m["id"]=len(ss);ss.append(m)
    assert len(ss)==20
    return ss

SUBS=set(map(frozenset,[{0},{*range(8)}]+[{0,x} for x in PTS]+
                           [{0,x,y,x^y} for x,y in combinations(PTS,2)]))
assert len(SUBS)==16
def joint_columns(P,Q,ts,Is,k):
    p,q,a,b=k
    Z=outputs(P,Q,ts,Is,k)
    return (Z[0] | (b<<6), Z[1] | (a<<6), Z[2])
def pairrank(P,Q,ts,Is,K,c,e):
    cols=[(64|64<<8),(128|128<<8)]
    for k in K:
        z=joint_columns(P,Q,ts,Is,k);cols.append(z[c]|z[e]<<8)
    return rank(cols)

# Contract with f=4 (annihilator of <P,Q>), normalized equal nonzero gamma.
# a_ic in the common binary plane with coordinates 1,2,3 per color.
def contract_image(key):
    p,q,a,b=key;ls=(p,q,p^q);ts=(a,b,a^b);D=2
    gs=[tp((1 if ts[c]&1 else 0)^(2 if ts[c]&2 else 0),(1,2,3)[c],D) for c in range(3)]
    ac=[None]*3
    for c,l in enumerate(ls):
        if not parity(l&4):
            k=(l&-l).bit_length()-1
            v=gs[c]>>(2*k)&3
            if tp(l,v,D)!=gs[c]:return None
            ac[c]=v
    if all(x is not None for x in ac):
        if xor(ac):return None
        z=tp(q,ac[0],2)
    else:
        c=next(i for i in range(3) if ac[i] is not None)
        z=tp(q,ac[0],2) if c==0 else xor(gs)^tp(p,ac[1],2) if c==1 else gs[1]^tp(q,ac[2],2)
    return gs,z,a|(b<<2)
def contracttest(K):
    ims=[]
    for p,k in ((1,0),(2,1)):
        for c in range(3):
            ls=[0 if i==c else p for i in range(3)]
            gs=[tp(ls[i],(1,2,3)[i],2) for i in range(3)]
            ims.append((gs,tp(ls[1],1,2),(0 if c==0 else 1<<k)|((0 if c==1 else 1<<k)<<2)))
    for k in K:
        im=contract_image(k)
        if im is None:return False
        ims.append(im)
    rks=[rank(z^xor(gs[i] for i in range(3) if mask>>i&1) for gs,z,l in ims) for mask in range(8)]
    labelcap=rank((z<<4)|l for gs,z,l in ims)-rank(l for gs,z,l in ims)
    return min(min(rks),labelcap)>=2

def countfilters(m,K,kappa,j):
    P,Q=m["P"],m["Q"];ts=m["t"];Is=m["I"]
    # Stronger maximal inactive basis constraint: label vectors independent
    # within each fixed ordered left matrix. Otherwise replace by sum.
    grp=Counter((p,q) for p,q,a,b in K)
    if any(rank([a|(b<<2) for p,q,a,b in K if (p,q)==pq])<n for pq,n in grp.items()):return 'same_left'
    if not any((p|q)&4 for p,q,a,b in K):return 'outer'
    H=Counter(cross(p,q) for p,q,a,b in K)
    if any(sum(min(4,c) for n,c in H.items() if n not in U)+kappa<4*(3-rank(U)) for U in SUBS):return 'normal_capacity'
    rr=[rank([outputs(P,Q,ts,Is,z)[c] for z in K]) for c in range(3)]
    req=[4,2,0]
    if any(rr[c]<req[c] for c in range(3)):return 'single_quotient'
    for c in range(3):
        for e in range(3):
            if e==c:continue
            vv=[]
            for z in K:
                p,q,a,b=z;ls=(p,q,p^q);v=bar_right(P,Q,ts,Is,z)[c]
                vv.append((ls[e] if v&1 else 0)^((ls[e] if v&2 else 0)<<3))
            if rank(vv)<req[c]:return 'raw_cross'
    d=[6,4,2];w=[6,7,8]
    for c,e in combinations(range(3),2):
        demand=d[c]+d[e]-max(0,26-2*max(j,w[c],w[e]))
        if pairrank(P,Q,ts,Is,K,c,e)<demand:return 'joint_quotient'
    if not contracttest(K):return 'contraction'
    return 'yes'

def subsets(models,k,j):
    h=Counter();ss=[]
    for m in models:
        for idx in combinations(range(len(m["keys"])),16-k):
            K=[m["keys"][i] for i in idx]
            r=countfilters(m,K,k,j);h[r]+=1
            if r=='yes':ss.append({"id":m["id"],"key_indices":idx})
    print("selected",k,j,"test hist",sorted(h.items()),"models",len(set(s["id"] for s in ss)))
    return ss

def classof(s):
    sig=sorted(zip(s[1],s[2]))
    if sig==[(6,6),(6,6),(9,9)]:return 11
    if sig==[(6,6),(7,6),(8,8)]:return 12
    if sig==[(6,6),(7,7),(8,8)]:return 13
    return None

def write(path,rows):
    with open(path,"w",encoding="utf-8") as f:
        for r in rows:f.write(json.dumps(r,separators=(",",":"),ensure_ascii=False)+"\n")

def register(models):
    data=Path("input.jsonl").read_bytes()
    blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    rows=[json.loads(line) for line in data.splitlines()]
    H=Counter();R=Counter();K=Counter();stats=Counter();kept=[];removed=[];empty=[];survivors=[]
    memo={}
    for n,row in enumerate(rows):
        k,j=row["kappa0"],row["j"]
        a=[];b=[];u=[]
        for i,s in enumerate(row["width_signatures"]):
            cls=classof(s)
            if not cls:a.append(s);continue
            H[cls]+=1
            v=None
            if cls==13 and k in (7,8) and s[3]&4 and any(not eq and "equal" in names for eq,names in s[4]):
                key=(k,j)
                if key not in memo:memo[key]=subsets(models,k,j)
                if memo[key]:
                    v=[s[0],s[1],s[2],4,[[False,["equal"]]]]
                    a.append(v);u.append(v);R[cls]+=1;K[k]+=1
                    # To transport normalized colors, permutation canonical->original:
                    order=[s[1].index(c) for c in (6,7,8)]
                    survivors.append({"row":n,"signature_index":i,"row_key":{z:row[z] for z in ("kappa0","j","r","e","b","D")},"signature":v,
                                      "canonical_color_to_original":order,"t_original":[(2,1,0)[order.index(c)] for c in range(3)],
                                      "selected_model_keys":memo[key]})
            if v is None:
                b.append(s);stats[cls]+=1
        if b:removed.append(dict(row,width_signatures=b))
        if a:
            mask=0
            for z in a:mask|=z[3]
            kept.append(dict(row,width_signatures=a,keilmask=mask))
        else:empty.append(dict(row,width_signatures=[]))
    count=lambda arr:sum(len(r["width_signatures"]) for r in arr)
    print("source blob",blob)
    print("input rows",len(rows),"signatures",count(rows))
    print("class counts",sorted(H.items()),"removed",sorted(stats.items()),"remaining",sorted(R.items()))
    print("class13 remaining by kappa",sorted(K.items()))
    print("remaining total rows",len(kept),"signatures",count(kept),"empty",len(empty))
    for row in empty:print("empty row",*[row[z] for z in ("kappa0","j","r","e","b","D")])
    write("rest.jsonl",kept);write("removed.jsonl",removed);write("emptyrows.jsonl",empty)
    write("models.jsonl",models);write("surviving-signatures.jsonl",survivors)
    assert count(rows)==count(kept)+count(removed)
    assert sum(H.values())==sum(stats.values())+sum(R.values())

if __name__=="__main__":
    register(all_models())
