"""Exact pure hyperplanes and upper-rank tests."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from upper import *
from collections import Counter
import json
def spanlist(xs):
    a=[0]
    for v in xs:a += [x^v for x in a]
    return a
def coordinate(P):
    K={};J={}
    for i,w in enumerate(P.values()):
        z=w;v=1<<i
        while z:
            k=z.bit_length()-1
            if k in K:z^=K[k];v^=J[k]
            else:K[k]=z;J[k]=v;break
        assert z
    def coord(w):
        a=0
        while w:
            k=w.bit_length()-1
            assert k in K
            w^=K[k];a^=J[k]
        return a
    return coord
def getupper(a,d):
    head,T,pl,L,P,P3,Q,opts,R,tar=getmodel(a['model'])
    r,sel,_,_,_,_=d
    P0=basis(list(Q.values())+restricted_kernel((opts[i][1],opts[i][2]) for i in sel))
    E0=basis(eps(x) for x in P0.values())
    W0=basis(wof(x) for x in restricted_kernel((eps(x),x) for x in P0.values()))
    S0=basis(sigsum(e) for e in E0.values())
    return head,T,pl,L,P,P0,E0,W0,S0
def calc(P,E0,W0):
    # direct raw representation (no compact quotient formula)
    P3=basis(w<<(54*v) for w in P.values() for v in range(3))
    G=restricted_kernel((red(e,P3),e) for e in E0.values())
    S=basis(sigsum(e) for e in G)
    return len(basis(list(P.values())+list(W0.values()))),len(S)
def hyper(a,d):
    h,T,pl,L,P,P0,E0,W0,S0=getupper(a,d)
    Bs=h[0]; n=Bs-25; Dmax=len(basis(list(P.values())+list(W0.values())));s0=len(S0)
    # If rank(theta|S0) < n, some nonzero linear functional on P* annihilates P+S0.
    if s0-(45-Dmax)>=n:return None
    co=coordinate(P)
    ann=restricted_kernel((sum(par((1<<i)&co(x))<<j for j,x in enumerate(S0.values())),1<<i) for i in range(Bs))
    loc=[[square(p,e) for e in L[p] if e] for p in range(1,8)]
    cr=[[co(x) for x in l] for l in loc]
    hist=Counter();rest=[];ps=set()
    for f in spanlist(ann)[1:]:
        B=basis(x for l,k in zip(loc,cr) for x,y in zip(l,k) if not par(f&y))
        hist[(len(B),)]+=1
        if len(B)<25:continue
        if len(B)>25:
            rest.append([f,len(B),-1,-1]);continue
        D,S=calc(B,E0,W0);hist[(len(B),D,S)]+=1
        if D+S>=45:rest.append([f,len(B),D,S]);ps.add(tuple(sorted(B.values())))
    return {'ann':len(ann),'hist':[[*k,v] for k,v in sorted(hist.items())],'rest':rest,'exact':len(ps)}
def main():
    root=Path(__file__).resolve().parent.parent
    data=[json.loads(l) for l in (root/'work/upper.jsonl').read_text().splitlines()]
    stats=Counter();out=[]
    for a in data:
        if not a['remaining']:continue
        h,T,pl=readmodel(a['model'])
        for d in a['data']:
            b=hyper(a,d)
            if b is None:stats[(tuple(T),pl,'noteligible')]+=1
            else:
                stats[(tuple(T),pl,'cases')]+=1
                stats[(tuple(T),pl,'rest')]+=bool(b['rest'])
                stats[(tuple(T),pl,'restforms')]+=len(b['rest'])
            out.append({'model':a['model'],'case':d,'hyper':b})
    with open(root/'work/hyper.jsonl','w') as f:
        for a in out:f.write(json.dumps(a,separators=(',',':'))+'\n')
    print('summary',sorted(stats.items()))
if __name__=='__main__':main()
