"""One pure point at a time: raw K must satisfy a coloured dual covector.
All three coefficients are tested on actual Omega vectors, keeping the
same block signature and the full rank of the Omega quotient.
"""
from blocks import *
from collections import Counter
import time
M51=(1<<51)-1
def entries(x):
    Ls,Ws,Y0,Yr0,_,Z=setup(x)
    R=sum(t<<(5*i) for i,t in enumerate(x['R']));S=sum(t<<(5*i) for i,t in enumerate(x['S']))
    D=x['d'];E=x['e'];rows=x['rows'];rr=rel(x)
    All=[]
    for a,b in Atypes:
        if not cross(a,b):continue
        B,K=loczero(R,S,a,b);L=pairs_local(B,K,a,b,rows,D,E)
        OP=[red(prod(a,b,x0,x1),Y0) for x0,x1 in L]
        OR=[raw(a,b,x0,x1) for x0,x1 in L]
        Xi=[xi(a,b,x0,x1,rows,rr) for x0,x1 in L]
        for c in range(1<<len(L)):
            All.append((lincomb(OP,c),lincomb(OR,c),lincomb(Xi,c)))
    return Ls,Y0,Yr0,set(All),Z

def covectors(Ls):
    P=basis(pt(a,k,17) for a,L in enumerate(Ls,1) for k in L)
    assert len(P)==25
    piv=[p.bit_length()-1 for p in P]
    def fmask(t):return sum(1<<p for i,p in enumerate(piv) if t>>i&1)
    Q=[[sum(((pt(a,k,17)>>p)&1)<<i for i,p in enumerate(piv)) for k in L] for a,L in enumerate(Ls,1)]
    return [tuple(fmask(t) for t in span(ker([w for i,B in enumerate(Q) if i!=a for w in B],25)) if t) for a in range(7)]
def evalraw(f,e):
    return sum(dot(f,(e>>(51*i))&M51)<<i for i in range(3))
def tagraw(ch):
    out=[]
    for a,L in enumerate(ch,1):
        for w,tag in L:
            for k in ((1,2) if tag==4 else (tag,)):
                ar=a if k&1 else 0;br=a if k&2 else 0
                out.append(raw(ar,br,w&MASK,w>>17))
    return out
def testf(A,BR,V,raws,f,color,rankneed,mutate=False):
    # map the fixed exception subspace to F2^2 modulo the candidate colour:
    # independent row/target coordinates track the raw equations
    N=ker([color],3)
    def val(e):
        v=evalraw(f,e)
        return sum(dot(n,v)<<i for i,n in enumerate(N))
    B={}
    for s,e in BR:
        t=val(e)
        while s:
            j=s.bit_length()-1
            if j in B:s,t=s^B[j][0],t^B[j][1]
            else:B[j]=(s,t);break
        else:
            if t:return False
    # reduce arbitrary omega by known exceptional raw columns, then by V,
    # leaving coordinates relative to the u free signature directions.
    groups={}
    for z,e,s0 in A:
        s=s0;t=val(e)
        for j in sorted(B,reverse=True):
            if s>>j&1:s,t=s^B[j][0],t^B[j][1]
        assert not red(s,V)
        code=sum(((s>>(v.bit_length()-1))&1)<<i for i,v in enumerate(V))
        if mutate:t=0
        groups.setdefault((code,t),[]).append(z)
    groups={k:basis(v) for k,v in groups.items()}
    for vals in product(range(4),repeat=len(V)):
        C=basis(z for code in range(1<<len(V)) for z in groups.get((code,lincomb(vals,code)),()))
        if len(C)>=rankneed:return True
    return False

def run(inp,out,u,limit=None):
    hist=Counter();F=open(out,'w')
    for i,x in enumerate(map(json.loads,open(inp))):
        if limit is not None and i>=limit:break
        Ls,Y0,Yr0,All,Z=entries(x);fs=covectors(Ls);keep=[];t0=time.monotonic()
        for obj in x['blockresult']:
            W,U,ch,refine=(obj[k] for k in ('W','U','ch','refine'))
            Y,Yr=pointcols(W,Y0,Yr0);BY,BR0=blockcols(ch,Y0,Yr0)
            raws=tagraw(ch)
            BR=[(red(e,Yr0),e) for e in raws]
            for V in refine:
              hist['marks']+=1
              A=[]
              for v,e,t in All:
                ee=red(e,Yr0)
                if red(red(ee,Yr)|(t<<153),U):continue
                if red(red(ee,BR0)|(t<<153),V):continue
                A.append((red(v,BY),e,ee|(t<<153)))
              assert rk(z for z,e,s in A)==20+u
              bad=[];goods=[]
              for a,L in enumerate(Ls,1):
                if W[a-1] or len(L)<4:continue
                found=[]
                for f in fs[a-1]:
                  for color in (2,3,6):
                    if testf(A,BR,V,raws,f,color,20+u):
                      found.append((f,color))
                if not found:bad.append(a)
                goods.append((a,found))
                if len(bad)>=2:break
              hist['badpoints',len(bad)]+=1
              if len(bad)<2:
                keep.append(dict(obj,refine=[V],dual=goods,bad=bad))
        hist['surviving']+=len(keep)
        if keep:
            hist['models']+=1
            F.write(json.dumps(dict(**x,dualresult=keep),sort_keys=True,separators=(',',':'))+'\n');F.flush()
        if i%5==0:print('model',i,'kept',len(keep),'time',round(time.monotonic()-t0,2),flush=True)
    print('counts',sorted(hist.items(),key=str),flush=True)
if __name__=='__main__':run(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else None)
