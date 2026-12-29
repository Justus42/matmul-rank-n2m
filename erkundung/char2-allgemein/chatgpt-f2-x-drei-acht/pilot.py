from slot import *
import ast,sys
# Opus's 132 representative supports only; no physical profile tables.
def load_support():
    out=[]
    for line in open('opussupport.txt'):
        if not line.startswith('C '):continue
        ts=tuple(tuple(map(int,z)) for z in line.split('types=')[1].strip().split(','))
        w=len(ts); gs=[sum(1<<i for i,(p,q) in enumerate(ts) if (p,q,p^q)[c]==P) for c in range(3) for P in PTS]
        gs=[g for g in gs if g]
        RM=0
        for n in PTS:
            mask=sum(1<<i for i,(p,q) in enumerate(ts) if cross(p,q)==n)
            rows=[]
            for c in range(3):
                for P in PTS:
                    g=sum(1<<i for i,(p,q) in enumerate(ts) if (p,q,p^q)[c]==P)&mask
                    if g:rows.append(g if c==0 else g<<w if c==1 else g|(g<<w))
            RM+=rank(rows)
        delta=3*len(gs)-RM
        # exact cover/SP as necessary; lambda in annihilator of group incidence
        L0=span(null(gs,w)); choices={}
        for kap in (10,11):
            missing=kap-w
            if missing<0:continue
            for n in PTS:
                line0=[p for p in PTS if not dot(n,p)]
                for m0 in combinations(line0,2):
                    for mm in (m0,tuple(line0)):
                        outside=set(PTS)-set(mm)
                        for lam in L0:
                            covered={p for i,(p,q) in enumerate(ts) if lam>>i&1}
                            if len(outside-covered)<=missing:
                                choices[kap]=True;break
                        if kap in choices:break
                    if kap in choices:break
                if kap in choices:break
        out.append((ts,len(gs),delta,choices))
    assert len(out)==132
    return out
GL=tuple(tuple(reduce(xor,(a for i,a in enumerate(bb) if p>>i&1),0) for p in range(8)) for bb in product(PTS,repeat=3) if rank(bb)==3)
def shape(z):
    src,k,d,c,p,r,L,*_=z
    _,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p,r,L)
    # line coefficient spaces
    ML={n:basis(set.intersection(*(set(M[P]) for P in PTS if not dot(n,P)))) for n in PTS}
    return k,U,M,S,ML
def price(ts,ML,S,j,k,loss,extra,kap):
    w=len(ts)
    lines=tuple(cross(p,q) for p,q in ts)
    # quick per-line upper bound for the wedge component (plus delta in S quotient).
    # All old forms delta=0. For new delta=1 allow the extra one.
    if sum(min(v,len(ML[n])) for n,v in Counter(lines).items())+extra+1 <kap-loss:return False
    # Linear M constraints, with each nu_i in one common line space.
    coords=[(i,x) for i,n in enumerate(lines) for x in ML[n]]
    if not coords:return False
    rows=[]
    for c in range(3):
        for P in PTS:
            for a in range(5):
                rows.append(sum(1<<b for b,(i,x) in enumerate(coords) if (ts[i][0],ts[i][1],ts[i][0]^ts[i][1])[c]==P and (x>>a&1)))
    sol=null(rows,len(coords))
    vv=[]
    for v in sol:
        r=[0]*w
        for b,(i,x) in enumerate(coords):
            if v>>b&1:r[i]^=x
        vv.append(r)
    # potential and common-constant-relation bounds on all 2w right columns and w cross columns.
    def bounds(cols,dim):
        if not cols:return 0
        pot=rank(x for col in cols for x in col)
        sym=rank(sum(x<<(dim*i) for i,x in enumerate(col))for col in cols)
        return min(pot,sym)
    right=[[tensor(p,V[i],5) for V in vv] for i,(p,q) in enumerate(ts)]+[[tensor(q,V[i],5)for V in vv]for i,(p,q) in enumerate(ts)]
    rb=bounds(right,15)
    if rb+2*extra<j-k:return False
    # cross value after killing S
    cc=[[rem(tensor(q,tensor(p,V[i],5),15),S)for V in vv]for i,(p,q) in enumerate(ts)]
    cb=bounds(cc,45)
    if cb+extra<kap-loss:return False
    return True
if __name__=='__main__':
    supports=load_support();H=Counter()
    for kap,j in ((10,11),(11,12),(11,13)):
        T=2*kap-j+1
        print('row',kap,j,'supports',sum(len(ts)<=kap and n<=T and kap in cc for ts,n,delta,cc in supports),flush=True)
    for fn in ('normnew.txt','normold.txt'):
        for line in open(fn):
            if ' results ' not in line:continue
            zz,aa=line.split(' results ');z=ast.literal_eval(zz);a=ast.literal_eval(aa);k,U,M,S,ML=shape(z)
            for kap,j in ((10,11),(11,12),(11,13)):
                need=17-kap;T=2*kap-j+1
                mx=max((D for ac,N,D,_ in a if N==need),default=-1)
                # If need isn't in a, then need>K or below (all requested 6,7 always included).
                eligible=[ts for ts,n,de,cc in supports if len(ts)<=kap and n<=T and kap in cc and de-7<=mx]
                count=0;wit=None
                loss=len(S)-25+3*k
                for ts in eligible:
                    seen=set()
                    for G in GL:
                        tt=tuple(sorted((G[p],G[q]) for p,q in ts))
                        if tt in seen:continue
                        seen.add(tt)
                        if price(tt,ML,S,j,k,loss,kap-len(tt),kap):
                            count+=1;wit=tt;break
                print(z,kap,j,'Dmax',mx,'eligible',len(eligible),'pass',count,'wit',wit,flush=True)
                H[z[0],k,kap,j,'total']+=1
                H[z[0],k,kap,j,'pass']+=bool(count)
                H[z[0],k,kap,j,'normalpass']+=bool(eligible)
    print('summary',sorted(H.items()))
