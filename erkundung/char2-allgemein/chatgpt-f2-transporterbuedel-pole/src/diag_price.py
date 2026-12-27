"""Simultaneous raw rank price after the Y/xi signature test."""
from diag_y import *
def prod_raw(P):
    a0=a1=a2=0
    for i in range(3):
        a0|=((P>>(34*i+17))&MASK)<<(17*i)
        a1|=(((P>>(34*i))&MASK)^((P>>(34*(i+3)+17))&MASK))<<(17*i)
        a2|=((P>>(34*(i+3)))&MASK)<<(17*i)
    return a0|(a1<<51)|(a2<<102)
def tau(x):
    return sum(z(1<<i,(x>>(17*i))&MASK) for i in range(3))
def liftprice(x,u):
    eps=4-u
    Ls,Ws,Y0,Yr0,_,Z=setup(x)
    R=sum(t<<(5*i) for i,t in enumerate(x['R']));S=sum(t<<(5*i) for i,t in enumerate(x['S']))
    D=x['d'];E=x['e'];rows=x['rows'];rr=rel(x)
    # absolute allowed Omega factors: needed for exact E(O0), not quotient reps
    All=[]
    for a,b in Atypes:
        if not cross(a,b):continue
        B,K=loczero(R,S,a,b);L=pairs_local(B,K,a,b,rows,D,E)
        OP=[prod(a,b,x0,x1) for x0,x1 in L]
        OR=[raw(a,b,x0,x1) for x0,x1 in L]
        Xi=[xi(a,b,x0,x1,rows,rr) for x0,x1 in L]
        for c in range(1<<len(L)):All.append((lincomb(OP,c),lincomb(OR,c),lincomb(Xi,c)))
    All=list(set(All));P=basis(pt(a,k,17) for a,L in enumerate(Ls,1) for k in L);assert len(P)==25
    P3=basis(x<<(51*i) for x in P for i in range(3));ZP=basis(tau(x) for x in P)
    cache={};stats=Counter();keep=[];newstats=Counter()
    for W,U in x['Yresult']['keep']:
        W=tuple(tuple(w) for w in W);U=tuple(U)
        if W not in cache:
            Yr=list(Yr0)
            for a,L in enumerate(W,1):
                for w in L:
                    for a0,a1 in ((a,0),(0,a)):
                        Yr.append(raw(a0,a1,w&MASK,w>>17))
            Yr=basis(Yr)
            G=[(v,e,red(e,Yr)|(t<<153)) for v,e,t in All]
            cache[W]=G
        G=cache[W]
        sigbase={};O=[]
        for v,e,s in G:
            if red(s,U):continue
            # track same raw signature through product columns
            while s:
                k=s.bit_length()-1
                if k in sigbase:
                    t,w=sigbase[k];s^=t;v^=w
                else:sigbase[k]=(s,v);break
            if not s:O.append(v)
        O=basis(O)
        E0=[prod_raw(v) for v in O]
        K=mapker(E0);Z0=basis(lincomb(O,k) for k in K)
        Dmax=rk((*Z0,*ZP))
        E0=basis(E0)
        K2=mapker([red(e,P3) for e in E0])
        S0=rk((lincomb(E0,k)>>51)&((1<<51)-1) for k in K2)
        stats[Dmax,S0]+=1
        if Dmax+S0+2*eps>=45:
            Ebar=basis(red(e,P3) for e in E0)
            choices=[]
            for a,L in enumerate(W,1):
                # bases of the actual local nonpure space; unordered independent vectors
                Bs=[B for B in combinations([w for w in span(L) if w],len(L)) if rk(B)==len(L)]
                opts=[]
                for B in Bs:
                    for tags in product((1,2,3,4),repeat=len(B)):
                        V=[]
                        for w,k in zip(B,tags):
                            x0=w&MASK;x1=w>>17
                            for t in ((1,2) if k==4 else (k,)):
                                V.append(red(raw(a if t&1 else 0,a if t&2 else 0,x0,x1),P3))
                        opts.append((B,tags,basis(V),len(B)+tags.count(4)))
                choices.append(opts)
            best=0;good=[];n=0
            for z in product(*choices):
                Eout=basis(v for B,t,L,k in z for v in L)
                kextra=sum(k for B,t,L,k in z)
                inter=len(Eout)+len(Ebar)-rk((*Eout,*Ebar))
                cap0=Dmax+S0+kextra-len(Eout)+inter
                best=max(best,cap0);n+=1
                if cap0>=45:good.append(tuple((B,t) for B,t,L,k in z))
            newstats[best]+=1
            if good:keep.append((W,U,Dmax,S0,best,good))
    return stats,newstats,keep
def run(inp,out,u):
    F=open(out,'w');hist=Counter();new=Counter()
    for i,x in enumerate(map(json.loads,open(inp))):
        if not x['Yresult'].get('keep'):continue
        r,n,k=liftprice(x,u);hist.update(r);new.update(n)
        if k:F.write(json.dumps(dict(**x,price=k),separators=(',',':'),sort_keys=True)+'\n')
        if i%10==0:print(i,sorted(r.items()),"keep",len(k),flush=True)
    print("counts",sorted(hist.items()),"keep",sum(n for (a,b),n in hist.items() if a+b+2*(4-u)>=45));print("defect overlap",sorted(new.items()),"remaining",sum(n for a,n in new.items() if a>=45))
if __name__=="__main__":run(sys.argv[1],sys.argv[2],int(sys.argv[3]))
