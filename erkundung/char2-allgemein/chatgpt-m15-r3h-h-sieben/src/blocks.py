"""Refine previous W,U signatures by simultaneous exact exceptional block colours.
Pure pair colours still relaxed. All computation over F2.
"""
from diag_price import *
from itertools import product,combinations
import time,os
def records(x):
    Ls,Ws,Y0,Yr0,_,Z=setup(x)
    R=sum(t<<(5*i) for i,t in enumerate(x['R']));S=sum(t<<(5*i) for i,t in enumerate(x['S']))
    D=x['d'];E=x['e'];rows=x['rows'];rr=rel(x)
    All=[]
    for a,b in Atypes:
        if not cross(a,b):continue
        B,K=loczero(R,S,a,b);L=pairs_local(B,K,a,b,rows,D,E)
        OP=[red(prod(a,b,x0,x1),Y0) for x0,x1 in L]
        OR=[red(raw(a,b,x0,x1),Yr0) for x0,x1 in L]
        Xi=[xi(a,b,x0,x1,rows,rr) for x0,x1 in L]
        for c in range(1<<len(L)):
            All.append((lincomb(OP,c),lincomb(OR,c),lincomb(Xi,c)))
    return Ls,Y0,Yr0,set(All),Z

def choose(W):
    opts=[]
    for a,L in enumerate(W,1):
        aopts=set()
        for B in combinations([w for w in span(L) if w],len(L)):
            if rk(B)!=len(L):continue
            for tags in product((1,2,3,4),repeat=len(B)):
                aopts.add(tuple(zip(B,tags)))
        opts.append(sorted(aopts))
    for ch in product(*opts):yield ch

def pointcols(W,Y0,Yr0):
    Y=[];Yr=[]
    for a,L in enumerate(W,1):
        for w in L:
            for k in (1,2):
                ar=a if k&1 else 0;br=a if k&2 else 0
                Y.append(red(prod(ar,br,w&MASK,w>>17),Y0))
                Yr.append(red(raw(ar,br,w&MASK,w>>17),Yr0))
    return basis(Y),basis(Yr)

def blockcols(ch,Y0,Yr0):
    Y=[];Yr=[]
    for a,L in enumerate(ch,1):
        for w,tag in L:
            # the third product in a triple differs from sum of first two by a pure tau
            for k in ((1,2) if tag==4 else (tag,)):
                ar=a if k&1 else 0;br=a if k&2 else 0
                Y.append(red(prod(ar,br,w&MASK,w>>17),Y0))
                Yr.append(red(raw(ar,br,w&MASK,w>>17),Yr0))
    return basis(Y),basis(Yr)

def rawgroups(A,B,C):
    G={}
    for v,e,t in A:
        s=red(e,C)|(t<<153)
        G.setdefault(s,[]).append(red(v,B))
    return {s:basis(L) for s,L in G.items()}

def solve(G,Z,u,cap=200000):
    zero=G.pop(0,());Z=basis(red(z,zero) for z in Z)
    G={s:basis(red(v,zero) for v in L) for s,L in G.items()}
    if any(red(z,basis(v for L in G.values() for v in L)) for z in Z):
        return [],0,False
    Q={()}
    for s in sorted(G):
        Q|={basis((*U,s)) for U in Q if len(U)<u or not red(s,U)}
        if len(Q)>cap:return [],len(Q),True
    good=[]
    for U in sorted(Q):
        if not any(s>>153 for s in U):continue
        V=basis(v for s in span(U) if s for v in G.get(s,()))
        if all(not red(z,V) for z in Z):good.append(U)
    return good,len(Q),False
def run(inp,out,u,limit=None):
    hist=Counter();F=open(out,'w')
    for i,x in enumerate(map(json.loads,open(inp))):
        if limit is not None and i>=limit:break
        if not x['Yresult']['keep']:continue
        Ls,Y0,Yr0,All,Z=records(x);t=time.monotonic();keep=[]
        for W,U in x['Yresult']['keep']:
            hist['old']+=1
            W=tuple(tuple(w) for w in W);U=tuple(U)
            Y,Yr=pointcols(W,Y0,Yr0)
            A=[(v,e,t) for v,e,t in All if not red(red(e,Yr)|(t<<153),U)]
            for ch in choose(W):
                hist['blocks']+=1
                BY,BR=blockcols(ch,Y0,Yr0)
                G=rawgroups(A,BY,BR)
                ZZ=basis(red(z,BY) for z in Z)
                good,num,cap=solve(G,ZZ,u)
                hist['signatures']+=num
                if cap:hist['CAP']+=1
                if good or cap:keep.append(dict(W=W,U=U,ch=ch,refine=good,cap=cap))
        hist['surviving']+=len(keep)
        if keep:
            hist['models']+=1
            F.write(json.dumps(dict(**x,blockresult=keep),sort_keys=True,separators=(',',':'))+'\n');F.flush()
        print('model',i,'kept',len(keep),'time',round(time.monotonic()-t,2),flush=True)
    print('counts',sorted(hist.items()),flush=True)
if __name__=='__main__':run(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else None)
