"""Full right transporter X_C + A^s; exact binary polynomial constraints."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import diag as d
import endom as e
import corefinal as c
from lin import *
from collections import Counter
import json
def load():
    base=Path(__file__).parent
    rows=[json.loads(l) for l in (base/'data/core-final-rest.jsonl').read_text().splitlines()]
    models={}
    for l in (base/'data/core-models.txt').read_text().splitlines():
        l=list(map(int,l.split()));m=tuple(l[:7]);V=l[7:]
        X,F,L=e.make_core(m);J=e.endom(F,8);H=e.canonical_H(X,3)
        assert tuple(V)==tuple(e.transport(F,8)) # actual order, not an arbitrary basis
        C=[tuple(e.encode(e.mult(h,k,8,3),V) for h in H) for k in J]
        models[m]=(F,V,J,H,C,c.setup_W(V))
    assert len(rows)==81 and all(r['mode']=='L' and r['u'] in (1,2) for r in rows)
    return rows,models
def lift_G(G,n):
    return sum(((G>>(8*i))&255)<<(n*i) for i in range(3))
def free_G(n,j):
    return sum(1<<(i*n+8+3*j+i) for i in range(3))
def extended_model(m,F,V,s):
    n=8+3*s
    ff=[list(F[p-1])+[p<<(8+3*j) for j in range(s)] for p in range(1,8)]
    vv=[lift_G(v,n) for v in V]+[free_G(n,j) for j in range(s)]
    assert rank(vv)==5+s
    assert canonical(e.transport(ff,n))==canonical(vv)
    B=[tp(p,v,n) for p,f in enumerate(ff,1) for v in f]
    assert rank(B)==11+6*s
    return n,ff,vv
def extend_pair(P,Q,cs):
    for j,x in enumerate(cs,5):
        P|=(x&3)<<(3*j);Q|=(x>>2)<<(3*j)
    return P,Q
def Wcols(a,n,V):
    out=[]
    for k in range(2*n):
        rows=[0]*3
        for j,G in enumerate(V):
            g=sum(((G>>(n*i+k%n))&1)<<i for i in range(3))
            for l in (0,1):
                w=d.cross((a>>(3*l))&7,g)
                for i in bits(w):rows[i]^=1<<(3*j+l+(k//n))
        out.append(rows)
    return out
def allowed(a,W,P,Q,n,num):
    if rank2(a):H=basis([P,Q,P<<1,Q<<1])
    else:
        kap=1 if a>>3==0 else 2 if a&7==0 else 3
        H=basis([c.pmulrow(P,kap),c.pmulrow(Q,kap)])
    eq=[0]*(9*num)
    for i,ww in enumerate(W):
        for j,w in enumerate(ww):
            for k in bits(red(w,H)):eq[3*num*j+k]^=1<<i
    return kernel(eq,2*n)
def targets(n):
    return [prod(1<<i,1<<(j+n),n)^prod(1<<(i+3),1<<j,n) for i in range(3) for j in range(n)]
def gpolys(M,H,a,b,n):
    # core projection only; xi does not see free labels.
    return c.gpolys(M,H,a,(b&255)|(((b>>n)&255)<<8))
def prepare(r,model,cs,extended=None,omit_xi=False):
    m=tuple(r['m']);P,Q,u=(r[k] for k in ('P','Q','u'))
    F,V,J,H,C,W0=model
    K=c.primM(P,Q,C);assert K is not None
    M=c.mat_poly(J,K)
    if extended is None:
        n,ff,vv=extended_model(m,F,V,len(cs));W={a:Wcols(a,n,vv) for a in range(1,64)}
    else:n,ff,vv,W=extended
    P,Q=extend_pair(P,Q,cs)
    Y=[];O=[];BBs={}
    for a in range(1,64):
        BB=allowed(a,W[a],P,Q,n,len(vv));BBs[a]=BB
        if not rank2(a):
            Y.extend(prod(a,b,n) for b in BB)
        else:
            # only u=1 implies xi constant in the primitive normalization
            vals=[gpolys(M,H,a,b,n) for b in BB] if not omit_xi else [0]*len(BB)
            if u==1:
                eq=[sum(((x>>i)&1)<<j for j,x in enumerate(vals)) for i in range(1,max([x.bit_length() for x in vals]+[0]))]
                BB=[xor(BB[j] for j in bits(z)) for z in kernel(eq,len(BB))]
                vals=[gpolys(M,H,a,b,n) for b in BB] if not omit_xi else [0]*len(BB)
            O.append((a,BB,vals))
    Z=basis(Y+[prod(a,b,n)|(v<<(12*n)) for a,B,vs in O for b,v in zip(B,vs)])
    T=targets(n)
    gap=len(basis(red(x,Z) for x in T))
    return gap,(n,ff,vv,W,BBs,Y,O,T,P,Q,M,H)
def norms(r):
    P,Q=r['P'],r['Q']
    I=canonical(((P>>(3*i))&3)|(((Q>>(3*i))&3)<<2) for i in range(5))
    reps=sorted(set(red(i,basis(I)) for i in range(16)))
    assert len(reps) in (1,2)
    return I,[(0,x) for x in reps]
def main():
    rows,models=load();ext={}
    for m,(F,V,*_) in models.items():
        n,ff,vv=extended_model(m,F,V,2)
        ext[m]=(n,ff,vv,{a:Wcols(a,n,vv) for a in range(1,64)})
    out=[];C=Counter()
    for i,r in enumerate(rows):
        m=tuple(r['m']);I,reps=norms(r)
        for cs in reps:
            gap,info=prepare(r,models[m],cs,ext[m])
            C[m,r['u'],len(I),gap]+=1
            if gap==0:out.append(dict(index=i,m=r['m'],P=r['P'],Q=r['Q'],u=r['u'],c=list(cs)))
            print(i,tuple(r['m']),r['u'],r['P'],r['Q'],'rank',len(I),'c',cs,'gap',gap)
    print('counts',sorted((str(k),v) for k,v in C.items()))
    print('extensions',sum(C.values()),'positive',len(out),'rows',len(set(r['index'] for r in out)))
    Path('universal-rest.jsonl').write_text(''.join(json.dumps(r,separators=(',',':'))+'\n' for r in out))
if __name__=='__main__':main()
