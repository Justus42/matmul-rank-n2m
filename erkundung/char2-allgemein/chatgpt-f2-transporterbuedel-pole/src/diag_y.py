"""Simultaneous point budgets for the diagonal two-channel remainder."""
from diag_coupled import *
from collections import Counter
import itertools,time

def setup(x):
    R=sum(t<<(5*i) for i,t in enumerate(x['R']));S=sum(t<<(5*i) for i,t in enumerate(x['S']))
    D=x['d'];E=x['e'];rows=x['rows'];rr=rel(x)
    pureloc=[];defloc=[];Y0=[];Yr0=[];O=[]
    for a in range(1,8):
        K=[]
        for t in range(128):
            s=t>>5
            if (s&1 and a!=p) or (s&2 and a!=q):continue
            X=tx(a,t&31)
            if dot(R,X)!=dot(D,s) or dot(S,X)!=dot(E,s):continue
            K.append(X|(s<<15))
        K=basis(K);pureloc.append(K)
        for k in K:
            for a0,a1 in ((a,0),(0,a)):
                for x0,x1 in ((k,0),(0,k)):
                    Y0.append(prod(a0,a1,x0,x1));Yr0.append(raw(a0,a1,x0,x1))
        B,L=loczero(R,S,a,0);L=pairs_local(B,L,a,0,rows,D,E)
        W=basis(red(x0,K)|(red(x1,K)<<17) for x0,x1 in L)
        defloc.append(W)
    Y0=basis(Y0);Yr0=basis(Yr0)
    # all possible local Omega products, represented modulo the pure upper space.
    for a,b in Atypes:
        if not cross(a,b):continue
        B,K=loczero(R,S,a,b);L=pairs_local(B,K,a,b,rows,D,E)
        OP=[red(prod(a,b,x0,x1),Y0) for x0,x1 in L]
        OR=[red(raw(a,b,x0,x1),Yr0) for x0,x1 in L]
        Xi=[xi(a,b,x0,x1,rows,rr) for x0,x1 in L]
        for c in range(1<<len(L)):
            O.append((lincomb(OP,c),lincomb(OR,c),lincomb(Xi,c)))
    T=[R|(D<<15),S|(E<<15)]
    Z=basis(red(z(a,t),Y0) for a in (1,2,4) for t in ker(T,17))
    return pureloc,defloc,Y0,Yr0,list(set(O)),Z
def configs(Ws,eps):
    opts=[]
    for W in Ws:
        opts.append([tuple(lincomb(W,v) for v in S) for S in subspaces(len(W))])
    def rec(j,n,L):
        if j==7:
            if n==0:yield tuple(L)
            return
        for W in opts[j]:
            if len(W)<=n:yield from rec(j+1,n-len(W),L+[W])
    yield from rec(0,eps,[])
def pair_error(a,w):
    x=w&MASK;y=w>>17
    # two columns D_i evaluation: p*q, y1/y2 scalar factors
    v=0
    for i,c in enumerate((p,q)):
        z=((x>>(15+i))&1)|(((y>>(15+i))&1)<<1)
        n=cross(a,c)
        v|=sum(z<<(8*j) for j in range(3) if n>>j&1)<<(24*i)
    return tuple((v>>(8*i))&255 for i in range(6))
def fieldrank(rows,n):
    return len(gf_rref(rows,n))
def search(x,u,cap=100000):
    eps=4-u
    Ls,Ws,Y0,Yr0,O,Z=setup(x)
    hist=Counter();keep=[]
    for W in configs(Ws,eps):
        hist['W']+=1
        e=[pair_error(a,w) for a,B in enumerate(W,1) for w in B]
        # independent block evaluations in A⊕A, and row rank across two channels
        if fieldrank(e,6)!=eps:hist['indep']+=1;continue
        if fieldrank([r[:1]+r[3:4] for r in e]+[r[1:2]+r[4:5] for r in e]+[r[2:3]+r[5:6] for r in e],2)<(2 if u<=2 else 1):
            hist['Yrank']+=1;continue
        Y=[];Yr=[]
        for a,B in enumerate(W,1):
            for w in B:
                x0=w&MASK;x1=w>>17
                for a0,a1 in ((a,0),(0,a)):
                    Y.append(red(prod(a0,a1,x0,x1),Y0));Yr.append(red(raw(a0,a1,x0,x1),Yr0))
        Y=basis(Y);Yr=basis(Yr)
        ZY=basis(red(t,Y) for t in Z)
        G={}
        for x,e,t in O:
            s=red(e,Yr)|(t<<153)
            G.setdefault(s,[]).append(red(x,Y))
        G={s:basis(L) for s,L in G.items()}
        zero=G.pop(0,());ZY=basis(red(z,zero) for z in ZY)
        G={s:basis(red(v,zero) for v in L) for s,L in G.items()}
        if any(red(z,basis(v for L in G.values() for v in L)) for z in ZY):
            hist['univ']+=1;continue
        choices={()}
        for s in G:
            choices|={basis((*U,s)) for U in choices if len(U)<u or not red(s,U)}
            if len(choices)>cap:return dict(cap=True,stats=dict(hist))
        for U in choices:
            hist['sig']+=1
            if not any(s>>153 for s in U):continue
            P=basis(v for s in span(U) if s for v in G.get(s,()))
            if all(not red(z,P) for z in ZY):
                hist['keep']+=1
                keep.append((W,U))
    return dict(cap=False,stats=dict(hist),keep=keep)
def run(inp,out,u):
    hist=Counter();F=open(out,'w')
    for i,x in enumerate(map(json.loads,open(inp))):
        if sum(map(len,x['P']))>2+(u==3):continue
        if 'result' in x:
            res=x['result']
            if not res['cap'] and not any(len(s)<=u for s in res['keep']):continue
        t=time.monotonic();r=search(x,u)
        if r['cap']:hist['cap']+=1
        else:
            hist.update(r['stats'])
            if r['keep']:hist['models-keep']+=1
        F.write(json.dumps(dict(**x,Yresult=r),separators=(',',':'),sort_keys=True)+'\n');F.flush()
        if i%10==0 or r['cap']:print(i,r['stats'],'sec',round(time.monotonic()-t,2),flush=True)
    print("counts",sorted(hist.items()))
if __name__=="__main__":run(sys.argv[1],sys.argv[2],int(sys.argv[3]))
