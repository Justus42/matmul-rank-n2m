from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import extend as ex
from lin import *
from collections import Counter
import json
def local_y(info):
    n,F,V,W,BBs,Y,O,T,P,Q,M,H=info
    pures=[];lifts=[];reach=[]
    for p in range(1,8):
        ps=[];ls=[]
        for k in (1,2,3):
            a=pa(p,k)
            q=cwq=Q if k==1 else Q<<1 if k==2 else Q^(Q<<1)
            p0=P if k==1 else P<<1 if k==2 else P^(P<<1)
            d={0:0,p0:1,q:8,p0^q:9}
            B={}
            for b in BBs[a]:
                v=xor(d[xor(W[a][j][h] for j in bits(b))]<<h for h in range(3))
                w=v;x=b
                while w:
                    i=w.bit_length()-1
                    if i in B:w^=B[i][0];x^=B[i][1]
                    else:B[i]=(w,x);break
                if not w:ps.append(prod(a,x,n))
            R={0:0}
            for w,x in B.values():
                for v,b in list(R.items()):R[w^v]=b^x
            ls.append({w:prod(a,b,n) for w,b in R.items()})
        assert set(ls[0])==set(ls[1])==set(ls[2])
        r=tuple(sorted(set(ls[0])-{0}))
        reach.append(r);lifts.append(ls);pures.append(canonical(ps))
    return pures,lifts,reach
def channelrank(W):
    return rank(((w>>i)&1)|(((w>>(i+3))&1)<<1) for w in W for i in range(3))
def marks(reach,u):
    eps=4-u
    xs=[(p,w) for p,R in enumerate(reach) for w in R]
    for ch in combinations(xs,eps):
        W=[w for p,w in ch]
        if rank(W)!=eps or channelrank(W)!=2:continue
        yield ch
def quotient(Y,O,T,n):
    EY=basis(esym(x,n) for x in Y);base=list(Y);A={}
    for a,B,vs in O:
        D={}
        for b,v in zip(B,vs):
            prod1=prod(a,b,n)|(v<<(12*n))
            s=red(sym(a,b,n),EY)|(v<<(9*n))
            while s:
                k=s.bit_length()-1
                if k in D:s^=D[k][0];prod1^=D[k][1]
                else:D[k]=(s,prod1);break
            if not s:base.append(prod1)
        R={0:0}
        for s,v in D.values():
            for t,y in list(R.items()):R[t^s]=v^y
        for s,v in R.items():
            if s:A.setdefault(s,[]).append(v)
    B=basis(base)
    tg=canonical(red(x,B) for x in T)
    return tg,{s:canonical(red(v,B) for v in VV) for s,VV in A.items()}
def solve(tg,C,u,n):
    if not tg:return next(((s,) for s in C if s>>(9*n)),None)
    if sum(sorted(map(len,C.values()),reverse=True)[:(1<<u)-1])<len(tg):return None
    xi=[s for s in C if s>>(9*n)]
    seen=set()
    for s in xi:
        D=basis(C[s])
        if all(not red(x,D) for x in tg):return (s,)
        if u==1:continue
        for t in C:
            if t==s:continue
            key=canonical((s,t))
            if key in seen:continue
            seen.add(key)
            D=basis(v for h in (s,t,s^t) for v in C.get(h,()))
            if all(not red(x,D) for x in tg):return key
    return None
def exact_blocks(info,r,allp=None):
    n,F,V,W,BBs,Y,O,T,P,Q,M,H=info
    pure,lifts,reach=local_y(info)
    B=canonical(v for L in pure for v in L); B0=basis(B)
    U=basis(prod(a,b,n)|(v<<(12*n)) for a,BB,vs in O for b,v in zip(BB,vs))
    Tred=canonical(red(t,U) for t in T)
    seen={};positive=[];duplicates=[];tests=0;cut=0;marked=0
    for ch in marks(reach,r['u']):
        options=[]
        for p,w in ch:
            l=[L[w] for L in lifts[p]]
            # single colors and genuine triple modulo full pure Y
            assert not red(xor(l),B0)
            options.append([(x,) for x in l]+[(l[0],l[1])])
        for cols in product(range(4),repeat=len(ch)):
            marked+=1
            X=tuple(v for j,c in enumerate(cols) for v in options[j][c])
            Y0=canonical((*B,*X))
            if Y0 in seen:
                sol=seen[Y0]
                if sol is not None:duplicates.append(dict(ch=ch,cols=cols,X=X,sig=sol,duplicate=True))
                continue
            seen[Y0]=None;tests+=1
            Q0=basis(red(x,U) for x in Y0)
            if any(red(x,Q0) for x in Tred):cut+=1;continue
            tg,C=quotient(Y0,O,T,n);sol=solve(tg,C,r['u'],n)
            if sol is not None:
                seen[Y0]=sol
                positive.append(dict(ch=ch,cols=cols,X=X,sig=sol))
    return pure,positive+duplicates,marked,tests,cut
def main():
    rows,models=ex.load()
    # start on eight-coordinate core, exact exception marks, no projection CAP
    out=[]
    for i,r in enumerate(rows):
        m=tuple(r['m']);gap,info=ex.prepare(r,models[m],())
        pure,pos,marked,tests,cut=exact_blocks(info,r)
        print(i,tuple(r['m']),r['u'],r['P'],r['Q'],'marks',marked,'spaces',tests,'cut',cut,'pos',len(pos),flush=True)
        for v in pos:out.append(dict(index=i,**v))
    print('positive marks',len(out),'rows',len(set(r['index'] for r in out)),flush=True)
    Path('exact-blocks-rest.jsonl').write_text(''.join(json.dumps(r,separators=(',',':'))+'\n' for r in out))
if __name__=='__main__':main()
