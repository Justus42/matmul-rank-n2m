"""Universal target span for saturated diagonal correction plane.
All local systems by exact binary polynomial coefficient elimination.
"""
from linear import *
from diag_register import DEN,mult
import json,sys
from collections import Counter
p,q=1,2
Atypes=[(a,b) for a in range(8) for b in range(8) if a|b]
def prod(a,b,x0,x1):
    B=x1|(x0<<17);return sum(B<<(34*i) for i in range(6) if (a|(b<<3))>>i&1)
def z(p,x):return prod(p,0,0,x)^prod(0,p,x,0)
def tx(a,l):return pt(a,l,5)
def crossmat(p,x):
    labs=[cross(p,sum(((x>>(5*i+g))&1)<<i for i in range(3))) for g in range(5)]
    return sum(((c>>i)&1)<<(5*i+g) for g,c in enumerate(labs) for i in range(3))
def polshift(x,c):
    y=0
    for i in range(c.bit_length()):
        if c>>i&1:y^=x<<(15*i)
    return y
def crosspoly(a,b,x):
    # x is flattened polynomial with 15bit blocks
    z=0;d=0
    while x:
        y=x&32767
        z^=crossmat(a,y)<<(15*d);z^=crossmat(b,y)<<(15*(d+1))
        x>>=15;d+=1
    return z
def buildtrack(cols):
    B={};K=[]
    for i,x in enumerate(cols):
        y=1<<i
        while x:
            k=x.bit_length()-1
            if k in B:
                a,b=B[k];x^=a;y^=b
            else:B[k]=(x,y);break
        if not x:K.append(y)
    return B,K
def reduce_track(x,B):
    y=0;v=0
    for k in sorted(B,reverse=True):
        if x>>k&1:
            a,b=B[k];x^=a;y^=b
    return x,y
def base(R,S):
    R=sum(x<<(5*i) for i,x in enumerate(R));S=sum(x<<(5*i) for i,x in enumerate(S))
    BT=[];D=[]
    # cross polynomial <= 5, max90 bits. Q syndrome bits 96..99.
    for a,b in Atypes:
        cols=[]
        for j in range(30):
            i=j%15;s=j//15
            x=polshift(crosspoly(a,b,1<<(15*s+i)),DEN)
            x|=(dot(R,1<<i)|(dot(S,1<<i)<<1))<<(96+2*s)
            cols.append(x)
        B,K=buildtrack(cols)
        for k in K:BT.append(prod(a,b,k&32767,k>>15))
        D.append(B)
    Base=basis(BT);return R,S,Base,D
def getF(rows,c):
    out=0
    for i,r in enumerate(rows):
        out^=polshift(tx(p if c==0 else q,r[c]),mult[i])
    return out
def local(B,a,b,rows,d,e):
    rhs=[]
    for i in range(4): # scalar s0 bits0,1; s1 bits2,3
        c=i%2;j=i//2
        x=crosspoly(a,b,getF(rows,c))<<(15*j)
        x|=(((d>>c)&1)|(((e>>c)&1)<<1))<<(96+2*j)
        rhs.append(reduce_track(x,B))
    K=mapker([x for x,y in rhs])
    X=[]
    for k in K:
        v=lincomb([y for x,y in rhs],k)
        x0=(v&32767)|((k&3)<<15);x1=(v>>15)|((k>>2)<<15)
        X.append(prod(a,b,x0,x1))
    return X
def run(inp,out):
    hist=Counter();prev=None;keep=[]
    for i,line in enumerate(open(inp)):
        x=json.loads(line);key=(tuple(x['R']),tuple(x['S']))
        if key!=prev:R,S,B,D=base(*key);prev=key;Zcache={}
        d,e=x['d'],x['e'];de=d,e
        if de not in Zcache:
            T=[R|(d<<15),S|(e<<15)]
            Zcache[de]=basis(red(z(a,t),B) for a in (1,2,4) for t in ker(T,17))
        Z=Zcache[de]
        # All active products in quotient by entire y-zero universe.
        OP=[]
        for (a,b),dct in zip(Atypes,D):
            OP += [red(t,B) for t in local(dct,a,b,x['rows'],d,e)]
        O=basis(OP)
        miss=rk(red(z,O) for z in Z)
        hist[sum(map(len,x['P'])),miss]+=1
        if not miss:keep.append(x)
    print("counts",sorted(hist.items()),"keep",len(keep))
    with open(out,'w') as F:
        for x in keep:F.write(json.dumps(x,separators=(',',':'),sort_keys=True)+'\n')
if __name__=="__main__":run(*sys.argv[1:])
