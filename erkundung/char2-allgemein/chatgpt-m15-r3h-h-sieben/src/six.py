"""One-exception exact block tag test for R3h Nr23 h=6.
Independent Python local linear equations; polynomial xi.
"""
from linear import *
from bundle14 import pmul,pdiv,pgcd,det
from collections import Counter
import json
M18=(1<<18)-1
def prod(a,b,x,y):
    v=y|(x<<18)
    return sum(v<<(36*i) for i in range(6) if (a|(b<<3))>>i&1)
def raw(a,b,x,y):return pt(a,x,18)|((pt(a,y,18)^pt(b,x,18))<<54)|(pt(b,y,18)<<108)
def z(a,x):return prod(a,0,0,x)^prod(0,a,x,0)
def eval_(x,g):return sum(((x>>(6*i+g))&1)<<i for i in range(3))
def local(a,b,T):
    cols=[]
    for j in range(36):
        x=(1<<j)&M18;y=(1<<j)>>18
        s=sum(dot(x,t)<<k for k,t in enumerate(T))|(sum(dot(y,t)<<k for k,t in enumerate(T))<<len(T))
        l=2*len(T)
        for g in range(4):
            vx,vy=eval_(x,g),eval_(y,g)
            for w in (cross(a,vx),cross(a,vy)^cross(b,vx),cross(b,vy)):
                s|=w<<l;l+=3
        v0=eval_(x,4);v1=eval_(y,4)^eval_(x,5);v2=eval_(y,5)
        for w in (cross(a,v0),cross(a,v1)^cross(b,v0),cross(a,v2)^cross(b,v1),cross(b,v2)):
            s|=w<<l;l+=3
        cols.append(s)
    return [(v&M18,v>>18) for v in mapker(cols)]
def relation(T):
    d=len(T)
    A=[[((t>>(6*i+5))&1)|(((t>>(6*i+4))&1)<<1) for t in T] for i in range(3)]
    for I in combinations(range(3),d-1):
        cs=[det([[A[i][j] for j in range(d) if j!=k] for i in I]) for k in range(d)]
        if any(cs):break
    g=0
    for v in cs:g=pgcd(g,v)
    cs=[pdiv(v,g)[0] for v in cs]
    assert all(not lincomb([pmul(a,c) for a,c in zip(B,cs)],(1<<d)-1) for B in A)
    return [lincomb(cs,sum(((t>>j)&1)<<i for i,t in enumerate(T))) for j in range(18)]
def xi(a,b,x,y,R):
    k=next(i for i in range(3) if (a|b)>>i&1)
    ell=((a>>k)&1)|(((b>>k)&1)<<1)
    s=0
    for g in range(6):
        r=lincomb([R[6*i+g] for i in range(3)],b)
        bb=((x>>(6*k+g))&1)|(((y>>(6*k+g))&1)<<1)
        s^=pmul(r,bb)
    u,v=pdiv(pmul(s,6),ell);assert not v
    return u
def case(line):
    ls=line.split()
    assert ls[0]=='PASS'
    B,l,W,gap,ns=map(int,ls[1:6]);S=list(map(int,ls[6:6+ns]))
    T=tuple(map(int,ls[7+ns:ls.index('sig')]))
    wp=list(map(int,ls[ls.index('wp')+1:ls.index('YR')]))
    p=next(i+1 for i,w in enumerate(wp) if w!=1)
    w=(wp[p-1]^1).bit_length()-1
    assert wp[p-1]==1|(1<<w)
    return B,S,T,p,w
def run(inp,out,u=3):
    F=open(out,'w');hist=Counter()
    for line in open(inp):
        B,S,T,p,w=case(line)
        X=ker(T,18);rr=relation(T)
        Ls=[ker([lincomb([(t>>(6*i))&63 for i in range(3)],a) for t in T],6) for a in range(1,8)]
        Ls=[tuple(pt(a,e,6) for e in L) for a,L in enumerate(Ls,1)]
        Y=basis(prod(a0,a1,x0,x1) for a,L in enumerate(Ls,1) for x in L for a0,a1 in ((a,0),(0,a)) for x0,x1 in ((x,0),(0,x)))
        Yr=basis(raw(a0,a1,x0,x1) for a,L in enumerate(Ls,1) for x in L for a0,a1 in ((a,0),(0,a)) for x0,x1 in ((x,0),(0,x)))
        P=basis(pt(a,k,18) for a,L in enumerate(Ls,1) for k in L);assert len(P)==B
        Z=basis(red(z(a,x),Y) for a in (1,2,4) for x in X)
        # use every representative modulo pure pairs; exact nonpure local rights
        L=local(p,0,T)
        K=basis(red(x,Ls[p-1])|(red(y,Ls[p-1])<<18) for x,y in L)
        W=[v for v in span(K) if cross(p,eval_(v>>18,4))==w]
        O=[]
        for a,b in product(range(8),repeat=2):
            if not cross(a,b):continue
            R=local(a,b,T)
            ps=[red(prod(a,b,x,y),Y) for x,y in R]
            es=[red(raw(a,b,x,y),Yr) for x,y in R]
            ts=[xi(a,b,x,y,rr) for x,y in R]
            for k in range(1<<len(R)):
                t=lincomb(ts,k)
                if t in S:O.append((lincomb(ps,k),lincomb(es,k),t))
        O=set(O);keep=[]
        for v in W:
            for tag in (1,2,3,4):
                BY=basis(red(prod(p if k&1 else 0,p if k&2 else 0,v&M18,v>>18),Y) for k in ((1,2) if tag==4 else (tag,)))
                BR=basis(red(raw(p if k&1 else 0,p if k&2 else 0,v&M18,v>>18),Yr) for k in ((1,2) if tag==4 else (tag,)))
                G={}
                for x,e,t in O:
                    sig=red(e,BR)|(t<<162)
                    G.setdefault(sig,[]).append(red(x,BY))
                G={s:basis(L) for s,L in G.items()}
                ZZ=basis(red(z,BY) for z in Z)
                zero=G.pop(0,());ZZ=basis(red(t,zero) for t in ZZ)
                G={s:basis(red(t,zero) for t in L) for s,L in G.items()}
                Q={()}
                for s in sorted(G):Q|={basis((*U,s)) for U in Q if len(U)<u or not red(s,U)}
                hist['choices']+=len(Q)
                for U in sorted(Q):
                    if basis(x>>162 for x in U)!=basis(S):continue
                    V=basis(t for s in span(U) if s for t in G.get(s,()))
                    if all(not red(t,V) for t in ZZ):keep.append((v,tag,U))
        hist['cases',B]+=1;hist['mark',B]+=len(keep)
        if keep:
            hist['surviving',B]+=1
            F.write(json.dumps(dict(B=B,S=S,T=T,p=p,w=w,keep=keep),sort_keys=True,separators=(',',':'))+'\n')
        print('B',B,'T',T,'point',p,w,'W',len(W),'keep',len(keep),flush=True)
    print('counts',sorted(hist.items(),key=str))
if __name__=='__main__':run(*__import__('sys').argv[1:])
