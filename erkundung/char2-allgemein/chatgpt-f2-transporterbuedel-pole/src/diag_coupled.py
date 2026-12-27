"""Common raw quotient and Frobenius price in 160 diagonal correction models."""
from linear import *
from diag_lift import *
from diag_register import gamma
from bundle14 import pmul,pdiv,pgcd
import json,sys
from collections import Counter
MASK=(1<<17)-1
def raw(a,b,x0,x1):
    return pt(a,x0,17)|((pt(a,x1,17)^pt(b,x0,17))<<51)|(pt(b,x1,17)<<102)
def loczero(R,S,a,b):
    cols=[]
    for j in range(30):
        i=j%15;s=j//15
        x=polshift(crosspoly(a,b,1<<(15*s+i)),DEN)
        x|=(dot(R,1<<i)|(dot(S,1<<i)<<1))<<(96+2*s);cols.append(x)
    B,K=buildtrack(cols)
    return B,[(k&32767,k>>15) for k in K]
def pairs_local(B,K,a,b,rows,d,e):
    rhs=[]
    for i in range(4):
        c=i%2;j=i//2
        x=crosspoly(a,b,getF(rows,c))<<(15*j)
        x|=(((d>>c)&1)|(((e>>c)&1)<<1))<<(96+2*j)
        rhs.append(reduce_track(x,B))
    L=mapker([x for x,y in rhs])
    pairs=list(K)
    for k in L:
        v=lincomb([y for x,y in rhs],k)
        x0=(v&32767)|((k&3)<<15);x1=(v>>15)|((k>>2)<<15)
        pairs.append((x0,x1))
    return pairs
def rel(x):
    R,S=x['R'],x['S'];d,e=x['d'],x['e'];rows=x['rows']
    a=gamma(R,d,rows,0);b=gamma(R,d,rows,1);c=gamma(S,e,rows,0);D=gamma(S,e,rows,1)
    if not(a|c):a=b;c=D
    gg=pgcd(a,c);aa=pdiv(a,gg)[0];bb=pdiv(c,gg)[0]
    return [[(bb if R[i]>>g&1 else 0)^(aa if S[i]>>g&1 else 0) for g in range(5)] for i in range(3)]
def xi(a,b,x0,x1,rows,rel):
    # polynomial D(v)*eta_g(v) from one nonzero row of ell(v)
    A=polshift((x0&32767)|((x1&32767)<<15),DEN)
    for c in range(2):
        A ^= polshift(getF(rows,c),((x0>>(15+c))&1)|(((x1>>(15+c))&1)<<1))
    k=next(i for i in range(3) if (a|b)>>i&1);ell=(a>>k&1)|((b>>k&1)<<1)
    vals=[]
    for g in range(5):
        d=sum(((A>>(15*i+5*k+g))&1)<<i for i in range(6))
        v,r=pdiv(d,ell);assert not r;vals.append(v)
    r0=r1=0
    for g,v in enumerate(vals):
        aa=lincomb([rel[i][g] for i in range(3)],a)
        bb=lincomb([rel[i][g] for i in range(3)],b)
        r0^=pmul(aa,v);r1^=pmul(bb,v)
    assert r0==r1<<1
    return r1
def search(x,maxu,cap=150000):
    R=sum(t<<(5*i) for i,t in enumerate(x['R']));S=sum(t<<(5*i) for i,t in enumerate(x['S']))
    D=x['d'];E=x['e'];rows=x['rows'];rr=rel(x)
    Y=[];Yr=[];O=[];Or=[];Xi=[]
    for a,b in Atypes:
        B,K=loczero(R,S,a,b)
        L=pairs_local(B,K,a,b,rows,D,E)
        if cross(a,b):
            O.extend(prod(a,b,x0,x1) for x0,x1 in L)
            Or.extend(raw(a,b,x0,x1) for x0,x1 in L)
            Xi.extend(xi(a,b,x0,x1,rows,rr) for x0,x1 in L)
            # actual signatures require any linear combination of local pair basis.
            # store per-left basis, then generate below after quotient.
        else:
            Y.extend(prod(a,b,x0,x1) for x0,x1 in L)
            Yr.extend(raw(a,b,x0,x1) for x0,x1 in L)
    # recompute local records for exact factor signature universe
    Y=basis(Y);Yr=basis(Yr)
    T=[R|(D<<15),S|(E<<15)]
    Z=basis(red(z(a,t),Y) for a in (1,2,4) for t in ker(T,17))
    assert len(Z)>0
    G={}
    for a,b in Atypes:
        if not cross(a,b):continue
        B,K=loczero(R,S,a,b);L=pairs_local(B,K,a,b,rows,D,E)
        O=[red(prod(a,b,x0,x1),Y) for x0,x1 in L]
        U=[red(raw(a,b,x0,x1),Yr)|(xi(a,b,x0,x1,rows,rr)<<153) for x0,x1 in L]
        for c in range(1<<len(L)):
            s=lincomb(U,c);v=lincomb(O,c)
            G.setdefault(s,[]).append(v)
    G={s:basis(L) for s,L in G.items()}
    zero=G.pop(0,());Z=basis(red(z,zero) for z in Z)
    G={s:basis(red(v,zero) for v in L) for s,L in G.items()}
    # A full target test for each generated signature hull, 1..maxu.
    choices={()};stats=Counter();seen=[]
    for s in G:
        choices|={basis((*u,s)) for u in choices if len(u)<maxu or not red(s,u)}
        if len(choices)>cap:return dict(cap=True,signatures=len(G))
    for U in choices:
        u=len(U);stats[u,"test"]+=1
        if not any(s>>153 for s in U):continue
        O=basis(v for s in span(U) if s for v in G.get(s,()))
        if all(not red(z,O) for z in Z):stats[u,"keep"]+=1;seen.append(U)
    return dict(cap=False,signatures=len(G),stats=[[list(k),v] for k,v in sorted(stats.items())],keep=seen,Y=len(Y),Yr=len(Yr),target=len(Z))
def run(inp,out,u):
    hist=Counter();F=open(out,'w')
    for i,line in enumerate(open(inp)):
        x=json.loads(line);r=search(x,u)
        if r['cap']:hist['cap']+=1
        else:
            for k,v in r['stats']:hist[tuple(k)]+=v
            if r['keep']:hist['models-keep']+=1
        F.write(json.dumps(dict(**x,result=r),separators=(',',':'),sort_keys=True)+'\n');F.flush()
        if i%20==0:print(i,'sig',r['signatures'],'kept',len(r.get('keep',[])),flush=True)
    print("counts",sorted(hist.items(),key=str))
if __name__=="__main__":run(sys.argv[1],sys.argv[2],int(sys.argv[3]))
