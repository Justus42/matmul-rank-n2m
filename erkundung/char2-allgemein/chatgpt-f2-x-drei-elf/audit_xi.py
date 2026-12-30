import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from closure import *
from normgap import allmaps
from functools import lru_cache
@lru_cache(None)
def direct(vis, sig, t):
    # Enumerate actual maps to A tensor F2^t, independent of the N-bound.
    D=[1<<j for j in vis]; d=3*t
    for v in product(range(1<<d),repeat=len(D)):
        right=[]
        ok=True
        for label,pts in sig:
            a=reduce(xor,(v[j] for j,u in enumerate(D) if label&u),0)
            for P in pts:
                rr=next((x for x in range(1<<t) if tensor(P,x,t)==a),None)
                if rr is None:ok=False;break
                right.append(rr)
            if not ok:break
        if ok and rank(right)==t:return True
    return False
@lru_cache(None)
def brute_gap(r,sig,g):
    if not r:return True
    f=set(range(1,1<<r))
    for P in PTS:
        d,maps,_=allmaps(r,sig,(P,))
        f={l for l in f if not any(ev(z,l,d) for z in maps)}
    if not f:return True
    if not g:return False
    for S in REL:
        d,maps,_=allmaps(r,sig,S)
        if any(all(ev(z,l,d) for l in f) for z in maps):return True
    return False
H=Counter();mut=None
for i,z,rows in byform():
    _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7])
    for ks,ch in rows:
        for b,g in ch:
            ok,why=checkclosed(Y,ks,b,g)
            if ok:continue
            kind,c=why[:2]
            j,vis,ps,N=localclosed(Y,ks,c)
            tmin=max(0,(17-j-2*b[c]+3*g[c]+2)//3)
            sig=tuple((a,tuple(sorted(p))) for a,p in sorted(ps.items()) if p)
            if kind=='gap':
                r,s=why[2:4];assert not brute_gap(r,s,g[c])
            else:assert not any(direct(tuple(vis),sig,t) for t in range(tmin,len(vis)+1))
            H[kind]+=1
            if kind=='transporter point' and mut is None:
                # deliberate mutation: ignore that two projected tensors must coincide;
                # individual upper/lower t bounds still pass.
                tmax=len(vis)-len(N);assert 0<tmin<=tmax
                mut=(i,c,tmin,tmax,sig)
print('independent exact rejection audit',sorted(H.items()))
assert mut
print('mutant single-label transverse test accepts',mut,'joint map absent')
