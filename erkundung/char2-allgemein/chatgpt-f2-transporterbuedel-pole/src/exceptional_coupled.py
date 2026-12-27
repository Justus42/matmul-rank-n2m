"""Common raw target and Y block costs on the exceptional linear curve table."""
from linear import *
from exceptional_lift import local,T
from bundle14 import pmul,pdiv,pgcd,det
import json,sys
from collections import Counter
MASK=(1<<21)-1;RAW=189;DEL=6
def prod(a,b,x0,x1):
    B=x1|(x0<<21);return sum(B<<(42*i) for i in range(6) if (a|(b<<3))>>i&1)
def raw(a,b,x0,x1):
    return pt(a,x0,21)|((pt(a,x1,21)^pt(b,x0,21))<<63)|(pt(b,x1,21)<<126)
def z(p,x):return prod(p,0,0,x)^prod(0,p,x,0)
def relation(n1,n2):
    # 6x6 coefficient contraction: 2 annihilator rows, 3 outer coordinates
    M=[]
    for n in (n1,n2):
        for i in range(3):
            M.append([dot(t>>(7*i)&127,n&127)|(dot(t>>(7*i)&127,n>>7)<<1) for t in T])
    for omit in range(6):
        B=[r for i,r in enumerate(M) if i!=omit]
        co=[det([r[:j]+r[j+1:] for r in B]) for j in range(6)]
        if any(co):break
    else:raise AssertionError
    g=0
    for v in co:g=pgcd(g,v)
    co=[pdiv(v,g)[0] for v in co]
    assert all(not lincomb([pmul(a,b) for a,b in zip(r,co)],63) for r in M)
    R=[[lincomb(co,sum(((t>>(7*i+g))&1)<<j for j,t in enumerate(T))) for g in range(7)] for i in range(3)]
    return R
def xi(a,b,x0,x1,R):
    k=next(i for i in range(3) if (a|b)>>i&1);ell=(a>>k&1)|((b>>k&1)<<1)
    r0=r1=0
    for j in range(7):
        s=(x0>>(7*k+j)&1)|((x1>>(7*k+j)&1)<<1)
        r0^=pmul(lincomb([R[i][j] for i in range(3)],a),s)
        r1^=pmul(lincomb([R[i][j] for i in range(3)],b),s)
    q,r=pdiv(pmul(r1,DEL),ell);assert not r
    qq,rr=pdiv(pmul(r0,DEL),ell);assert not rr and qq==q<<1
    return q
def setup(M):
    n1=M['a']|(M['b']<<7);n2=M['c']|(M['d']<<7)
    N=basis((n1,n2,n1<<7,n2<<7));R=relation(n1,n2)
    Ls=[ [pt(p,l,7) for l in ker([lincomb([(t>>(7*i))&127 for i in range(3)],p) for t in T],7)] for p in range(1,8)]
    Y0=[];Yr0=[];Ws=[];O=[]
    for a,L in enumerate(Ls,1):
        for x in L:
            for a0,a1 in ((a,0),(0,a)):
                for x0,x1 in ((x,0),(0,x)):
                    Y0.append(prod(a0,a1,x0,x1));Yr0.append(raw(a0,a1,x0,x1))
        K=local(a,0,N)
        Ws.append(basis(red(w&MASK,L)|(red(w>>21,L)<<21) for w in K))
    Y0=basis(Y0);Yr0=basis(Yr0)
    for a in range(1,8):
        for b in range(1,8):
            if a==b:continue
            K=local(a,b,N);P=[];E=[];F=[]
            for w in K:
                x0=w&MASK;x1=w>>21
                P.append(red(prod(a,b,x0,x1),Y0));E.append(red(raw(a,b,x0,x1),Yr0));F.append(xi(a,b,x0,x1,R))
            for c in range(1<<len(K)):O.append((lincomb(P,c),lincomb(E,c),lincomb(F,c)))
    Z=basis(red(z(a,t),Y0) for a in (1,2,4) for t in ker(T,21))
    return Ws,Y0,Yr0,list(set(O)),Z
def configs(Ws,eps):
    opts=[[tuple(lincomb(W,v) for v in S) for S in subspaces(len(W))] for W in Ws]
    def rec(j,n,L):
        if j==7:
            if n==0:yield tuple(L)
            return
        for W in opts[j]:
            if len(W)<=n:yield from rec(j+1,n-len(W),L+[W])
    yield from rec(0,eps,[])
def pair_error(a,w):
    x=w&MASK;y=w>>21;e=[]
    for g in range(7):
        v0=sum(((x>>(7*i+g))&1)<<i for i in range(3))
        v1=sum(((y>>(7*i+g))&1)<<i for i in range(3))
        c0=cross(a,v0);c1=cross(a,v1)
        e.extend(((c0>>i)&1)|(((c1>>i)&1)<<1) for i in range(3))
    return tuple(e)
def search(x,u,cap=120000):
    eps=4-u;Ws,Y0,Yr0,O,Z=setup(x)
    hist=Counter();keep=[]
    # Restrict first by no Y W, to eliminate impossible huge signatures only after full Y tests.
    for W in configs(Ws,eps):
        hist['W']+=1
        e=[pair_error(a,w) for a,B in enumerate(W,1) for w in B]
        if len(gf_rref(e,21))!=eps:hist['indep']+=1;continue
        row=[tuple(r[3*g+i] for g in range(7)) for r in e for i in range(3)]
        if len(gf_rref(row,7))<(2 if u<=2 else 1):hist['Yrank']+=1;continue
        Y=[];Yr=[]
        for a,B in enumerate(W,1):
            for w in B:
                x0=w&MASK;x1=w>>21
                for a0,a1 in ((a,0),(0,a)):
                    Y.append(red(prod(a0,a1,x0,x1),Y0));Yr.append(red(raw(a0,a1,x0,x1),Yr0))
        Y=basis(Y);Yr=basis(Yr)
        ZY=basis(red(t,Y) for t in Z)
        G={}
        for x,e,t in O:
            s=red(e,Yr)|(t<<RAW)
            G.setdefault(s,[]).append(red(x,Y))
        G={s:basis(L) for s,L in G.items()}
        zero=G.pop(0,());ZY=basis(red(z,zero) for z in ZY)
        G={s:basis(red(v,zero) for v in L) for s,L in G.items()}
        allO=basis(v for L in G.values() for v in L)
        if any(red(z,allO) for z in ZY):hist['univ']+=1;continue
        choices={()}
        for s in G:
            choices|={basis((*U,s)) for U in choices if len(U)<u or not red(s,U)}
            if len(choices)>cap:return dict(cap=True,stats=dict(hist))
        for U in choices:
            hist['sig']+=1
            if not any(s>>RAW for s in U):continue
            P=basis(v for s in span(U) if s for v in G.get(s,()))
            if all(not red(z,P) for z in ZY):
                hist['keep']+=1;keep.append((W,U))
    return dict(cap=False,stats=dict(hist),keep=keep)
def run(inp,out,u):
    hist=Counter();F=open(out,'w')
    for i,x in enumerate(map(json.loads,open(inp))):
        if u==1 and x['deg']>1:continue
        r=search(x,u)
        if r['cap']:hist['cap']+=1
        else:
            hist.update(r['stats'])
            if r['keep']:hist['models-keep']+=1
        F.write(json.dumps(dict(**x,result=r),separators=(',',':'),sort_keys=True)+'\n');F.flush()
        if i%20==0:print(i,r['stats'],flush=True)
    print("counts",sorted(hist.items()))
if __name__=="__main__":run(sys.argv[1],sys.argv[2],int(sys.argv[3]))
