"""Contract all actual exceptional block colours to a common right span
of a binary correction plane. Width at most three in the lift atlas."""
from polefilter import *
from blocks import solve
from collections import Counter
import json,time
def pp(a,b,x,y,w):return sum((y|(x<<w))<<(2*w*j) for j in range(6) if (a|(b<<3))>>j&1)
def rawp(a,b,x,y,w):return pt(a,x,w)|((pt(a,y,w)^pt(b,x,w))<<(3*w))|(pt(b,y,w)<<(6*w))
def dec(P,w):
    return sum(((P>>(2*w*i+w))&((1<<w)-1))<<(w*i) for i in range(3))|(sum((((P>>(2*w*i))^ (P>>(2*w*(i+3)+w)))&((1<<w)-1))<<(w*i) for i in range(3))<<(3*w))|(sum(((P>>(2*w*(i+3)))&((1<<w)-1))<<(w*i) for i in range(3))<<(6*w))
def evalD(D,d,x):return sum(dot(lincomb([D[0][j],D[1][j]],d),x)<<j for j in range(3))
def model(D,w,P):
    pts=(1,2,3);q=1<<w
    def allowed(a,b,x,y):
        L=[a,b,a^b] if cross(a,b) else [a|b]*3
        return all(not cross(l,evalD(D,d,r)) for i,(l,r) in enumerate(zip(L,(x,y,x^y))) for d in P[i])
    Y0=basis(pp(a,b,x,y,w) for p in range(1,8) for a,b in ((p,0),(0,p)) for x,y in product(range(q),repeat=2) if all(not cross(p,evalD(D,d,r)) for r in (x,y) for d in (1,2)))
    O=[]
    for a,b in product(range(8),repeat=2):
        if not cross(a,b):continue
        for x,y in product(range(q),repeat=2):
            if (x|y) and allowed(a,b,x,y):O.append(pp(a,b,x,y,w))
    Z=basis(red(pp(a,0,0,x,w)^pp(0,a,x,0,w),Y0) for a in (1,2,4) for x in (1<<j for j in range(w)))
    if any(red(z,basis(red(t,Y0) for t in O)) for z in Z):
        # need possible Y nonpure too; do not use this as a rejection
        pass
    blocks=set()
    for p in range(1,8):
        for a,b in ((p,0),(0,p),(p,p)):
          for x,y in product(range(q),repeat=2):
            if allowed(a,b,x,y):
                z=red(pp(a,b,x,y,w),Y0)
                if z:blocks.add((z,))
        for a,b,d in product(range(q),repeat=3):
            if not all(not cross(p,evalD(D,i,b^d)) for i in (1,2)):continue
            if all(allowed(*t) for t in ((p,0,a,b),(0,p,a^b^d,d),(p,p,a,d))):
                L=basis(red(pp(*t,w),Y0) for t in ((p,0,a,b),(0,p,a^b^d,d),(p,p,a,d)))
                if L:blocks.add(L)
    return Y0,basis(dec(x,w) for x in Y0),O,Z,sorted(blocks)
def yrank(D,w,Y):
    rows=[]
    for P in Y:
        vv=[]
        for d in (1,2):
            v=0
            for i in range(6):
                a=1<<(i%3);af=1 if i<3 else 2
                for k in range(2*w):
                    if P>>(2*w*i+k)&1:
                        rv=1<<(k%w);rf=1 if k>=w else 2
                        coeff=M[af][rf];c=cross(a,evalD(D,d,rv))
                        v^=sum(coeff<<(8*j) for j in range(3) if c>>j&1)
            vv.append(v)
        rows.extend(tuple((v>>(8*i))&255 for v in vv) for i in range(3))
    return len(gf_rref(rows,2))

def check(D,w,P,u,cap=100000):
    Y0,Yr0,O,Z,blocks=model(D,w,P);eps=4-u
    # enumerate block spans modulo pure, not distinct block placements
    states={()}
    for _ in range(eps):
        Q=set(states)
        for U in states:
            for B in blocks:
                Q.add(basis((*U,*B)))
                if len(Q)>cap:return dict(cap=True,reason='block states',size=len(Q))
        states=Q
    hist=Counter();hist['states']=len(states);hist['blocks']=len(blocks)
    # exact universal universe for each possible block span
    for U in sorted(states):
        if yrank(D,w,U)<(2 if u<=2 else 1):continue
        BR=basis(red(dec(t,w),Yr0) for t in U);ZZ=basis(red(t,U) for t in Z)
        G={}
        for t in O:
            s=red(red(dec(t,w),Yr0),BR)
            G.setdefault(s,[]).append(red(red(t,Y0),U))
        G={s:basis(L) for s,L in G.items()}
        zero=G.pop(0,());ZZ=basis(red(t,zero) for t in ZZ)
        G={s:basis(red(t,zero) for t in L) for s,L in G.items()}
        if any(red(t,basis(v for L in G.values() for v in L)) for t in ZZ):continue
        Q={()}
        for s in sorted(G):
            Q|={basis((*S,s)) for S in Q if len(S)<u or not red(s,S)}
            if len(Q)>cap:return dict(cap=True,reason='signatures',size=len(Q),hist=dict(hist))
        hist['signatures']+=len(Q)
        for S in sorted(Q):
            V=basis(t for s in span(S) if s for t in G.get(s,()))
            if all(not red(t,V) for t in ZZ):
                return dict(cap=False,keep=True,hist=dict(hist),Y=U,U=S)
    return dict(cap=False,keep=False,hist=dict(hist))
def run(inp,out):
    F=open(out,'w');hist=Counter()
    for i,x in enumerate(map(json.loads,open(inp))):
        keep=[1,2,3];logs=[];t0=time.monotonic()
        for n,D,w in correction_planes(x['T']):
            ok=set();Pstats=[]
            for P in product(subspaces(2),repeat=3):
                cost=sum(map(len,P))
                if cost not in (2,3) or rk(d for L in P for d in L)!=2 or P!=tuple(sorted(P)):continue
                if local(D,w,P):continue
                for u in keep:
                    if cost>2+(u==3) or u in ok:continue
                    r=check(D,w,P,u)
                    Pstats.append(dict(P=P,u=u,result=r))
                    if r['cap'] or r['keep']:ok.add(u)
                if set(keep)<=ok:break
            keep=[k for k in keep if k in ok]
            logs.append(dict(n=n,D=D,w=w,patterns=Pstats,keep=keep))
            if not keep:break
        hist[tuple(keep)]+=1
        F.write(json.dumps(dict(**x,poleblocks=logs,keep=keep),sort_keys=True,separators=(',',':'))+'\n');F.flush()
        print(i,keep,round(time.monotonic()-t0,2),flush=True)
    print('hist',sorted(hist.items()))
if __name__=='__main__':run(*__import__('sys').argv[1:])
