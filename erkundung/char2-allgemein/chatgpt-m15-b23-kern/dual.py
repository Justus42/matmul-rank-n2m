"""Simultaneous point-dual colour test on the full B23 projection."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import extend as ex
from blocks import *
from lin import *
from functools import lru_cache

def dual_basis(B):
    D={}
    for i,x in enumerate(B):
        v=x;w=1<<i
        while v:
            k=v.bit_length()-1
            if k in D:v^=D[k][0];w^=D[k][1]
            else:D[k]=(v,w);break
        assert v
    def enc(x):
        w=0
        while x:
            k=x.bit_length()-1
            a,b=D[k];x^=a;w^=b
        return w
    return enc
def pure_raw(F,n):
    # core point blocks independent; add independent free-label directions.
    B=[];offset=[]
    for p,f in enumerate(F,1):
        offset.append((len(B),len([x for x in f if x<256])))
        B.extend(tp(p,x,n) for x in f if x<256)
    assert len(B)==rank(B)==11
    for p,f in enumerate(F,1):
        for x in f:
            if x<256:continue
            w=tp(p,x,n)
            if red(w,basis(B)):B.append(w)
    assert len(B)==23
    return B,offset
def coeff_patterns(dim,cap):
    # all maximal color-space choices; complete enumeration for F2^dim, dim <=2
    L={()}
    for _ in range(dim):L|={canonical((*B,w)) for B in L for w in range(1,1<<dim)}
    ans=set()
    for ch in product(sorted(L),repeat=3):
        if sum(map(len,ch))!=min(cap,3*dim):continue
        if rank(x for B in ch for x in B)!=dim:continue
        # coefficient colour masks relative to pair colour basis g=(2,3,6)
        S=tuple(sum(1<<j for j,B in enumerate(ch) if any((f&v).bit_count()%2 for v in B)) for f in range(1,1<<dim))
        ans.add(S)
    return sorted(ans)
def allsign(tg,C,u,n):
    def ok(keys):
        if sum(len(C.get(s,())) for s in keys)<len(tg):return False
        D=basis(v for s in keys for v in C.get(s,()))
        return all(not red(x,D) for x in tg)
    xi=[s for s in C if s>>(9*n)]
    seen=set()
    for s in xi:
        if ok((s,)):yield (s,)
        if u==1:continue
        for t in C:
            if t==s:continue
            B=canonical((s,t))
            if B in seen:continue
            seen.add(B)
            if ok((s,t,s^t)):yield B
def products(info):
    n,F,V,W,BBs,Y,O,T,P,Q,M,H=info
    out=[]
    for a,B,vs in O:
        pairs=[(0,0)]
        for b,v in zip(B,vs):pairs += [(x^b,y^v) for x,y in pairs]
        for b,v in pairs:
            if b:out.append((a,b,prod(a,b,n)|(v<<(12*n)),sym(a,b,n)|(v<<(9*n))))
    return out
def context(info,mark,allprod,S):
    n,F,V,W,BBs,Y,O,T,P,Q,M,H=info
    pure,lifts,reach=local_y(info)
    X=mark['X']
    Ymax=canonical([x for L in pure for x in L]+list(X))
    EY=basis(esym(x,n) for x in Ymax);YB=basis(Ymax)
    E0,offset=pure_raw(F,n)
    # P0^3 plus independent actual exceptions (raw images of their representatives).
    Praw=[x<<(3*n*j) for j in range(3) for x in E0]
    eraw=[esym(x,n) for x in X]
    assert rank(Praw+eraw)==len(Praw)+len(eraw)
    assert canonical(Praw+eraw)==canonical(EY.values())
    enc=dual_basis(Praw+eraw)
    SB=basis(S);sc=dual_basis(S)
    A=[]
    for a,b,v,e in allprod:
        sig=red(e&((1<<(9*n))-1),EY)|(e>>(9*n)<<(9*n))
        if not red(sig,SB):A.append((a,b,red(v,YB),e,sc(sig)))
    # choose any representative for each signature basis direction; a basis direction
    # need not itself be attained, so expand by attainable signatures.
    B={}
    for a,b,v,e,s in A:
        raw=e&((1<<(9*n))-1);w=s
        while w:
            j=w.bit_length()-1
            if j in B:w^=B[j][0];raw^=B[j][1]
            else:B[j]=(w,raw);break
    assert len(B)==len(S)
    def lift(s):
        raw=0
        while s:
            j=s.bit_length()-1;w,v=B[j];s^=w;raw^=v
        return raw
    # each corrected raw vector is in E(Ymax), with unique pure/exception coordinates.
    corrected=[enc((e&((1<<(9*n))-1))^lift(s)) for a,b,v,e,s in A]
    tg=canonical(red(t,YB) for t in T)
    vs=[v for a,b,v,e,s in A]
    okay_cache={}
    def okay(mask):
        if mask not in okay_cache:
            if mask.bit_count()<len(tg):okay_cache[mask]=False
            else:
                D=basis(vs[j] for j in bits(mask))
                okay_cache[mask]=all(not red(x,D) for x in tg)
        return okay_cache[mask]
    # Group masks indexed by point, f, allowed colours, and signature value.
    # G=(2,3,6) is the independent graphpair-colour polynomial basis.
    coeff=dual_basis([2,3,6])
    values={}
    for p,(start,dim) in enumerate(offset):
        for f in range(1,1<<dim):
            vals=[]
            for e in corrected:
                v=sum(((f&(e>>(23*j+start))).bit_count()%2)<<j for j in range(3)) if False else 0
                # mask local dimension (do not mix with other point coordinates)
                v=sum(((f&((e>>(23*j+start))&((1<<dim)-1))).bit_count()%2)<<j for j in range(3))
                vals.append(coeff(v))
            values[p,f]=vals
    signatures=[s for a,b,v,e,s in A]
    masks={}
    full=(1<<len(A))-1
    def options(p,f,C):
        k=(p,f,C)
        if k in masks:return masks[k]
        other=7^C
        if not other:return [full]
        vals=values[p,f]
        # maps from S to quotient colour space, all values on a basis
        maps=[]
        poss=[x for x in range(8) if not x&C]
        for ls in product(poss,repeat=len(S)):
            arr=[xor(ls[j] for j in bits(s)) for s in range(1<<len(S))]
            w=sum(1<<i for i,(v,s) in enumerate(zip(vals,signatures)) if (v&other)==arr[s])
            if okay(w):maps.append(w)
        masks[k]=sorted(set(maps),key=lambda x:(-x.bit_count(),x))
        return masks[k]
    # actual colour at exceptional points unrestricted; ordinary projected core spans all.
    special={p for p,w in mark['ch']}
    ordinary=[p for p,(_,dim) in enumerate(offset) if dim==2 and p not in special]
    def local(p,cap):
        result=set()
        for pattern in coeff_patterns(2,cap):
            poss={full}
            for f,C in enumerate(pattern,1):
                if C==7:continue
                poss={m&w for m in poss for w in options(p,f,C) if okay(m&w)}
                if not poss:break
            result|=poss
        # retain maximal masks
        out=[]
        for w in sorted(result,key=lambda x:(-x.bit_count(),x)):
            if not any(w&v==w for v in out):out.append(w)
        return out
    loc={p:(local(p,4),local(p,5)) for p in ordinary}
    # exact monotone simultaneous choice of masks; <=2 local losses
    order=sorted(ordinary,key=lambda p:len(loc[p][0])+len(loc[p][1]))
    count=0;seen=set()
    def dfs(i,left,mask):
        nonlocal count
        key=i,left,mask
        if key in seen:return None
        seen.add(key);count+=1
        if i==len(order):return (mask,)
        p=order[i]
        for cap,M in ((0,loc[p][0]),(1,loc[p][1])):
            if cap>left:continue
            for w in M:
                v=mask&w
                if okay(v):
                    r=dfs(i+1,left-cap,v)
                    if r:return ((p,cap),)+r
        return None
    res=dfs(0,2,full)
    return res,len(A),len(tg),count,tuple((p,len(loc[p][0]),len(loc[p][1])) for p in order),len(okay_cache)

def main():
    rows,models=ex.load();ext={}
    marks_by={}
    for l in Path('full-blocks-safe.jsonl').read_text().splitlines():
        a=json.loads(l);marks_by.setdefault((a['index'],tuple(a['c'])),[]).append(a)
    for m,(F,V,*_) in models.items():
        n,ff,vv=ex.extended_model(m,F,V,2)
        ext[m]=(n,ff,vv,{a:ex.Wcols(a,n,vv) for a in range(1,64)})
    out=[];counts=Counter()
    for (i,cs),marks0 in sorted(marks_by.items()):
        r=rows[i];m=tuple(r['m'])
        gap,info=ex.prepare(r,models[m],cs,ext[m]);n,F,V,W,BBs,Y,O,T,P,Q,M,H=info
        pure,lifts,reach=local_y(info);B=canonical(v for L in pure for v in L)
        allprod=products(info)
        nr=0
        for j,mark in enumerate(marks0):
            Y0=canonical((*B,*mark['X']));tg,C=quotient(Y0,O,T,n)
            for S in allsign(tg,C,r['u'],n):
                counts['signature']+=1
                if len(S)!=r['u']:
                    counts['small']+=1;out.append(dict(index=i,c=cs,mark=j,S=S,status='SMALL'))
                    nr+=1;continue
                res,ns,nt,nc,L,cache=context(info,mark,allprod,S)
                counts['tested']+=1
                if res:
                    counts['positive']+=1;out.append(dict(index=i,c=cs,mark=j,S=S,status='positive',survivors=res));nr+=1
                else:counts['excluded']+=1
                print('dual',i,cs,j,S,'pos' if res else 'empty',ns,nt,nc,L,cache,flush=True)
        print('row',i,cs,'remain',nr,flush=True)
    print('counts',sorted(counts.items()),'rows',len(set(a['index'] for a in out)),flush=True)
    Path('dual-rest.jsonl').write_text(''.join(json.dumps(a,separators=(',',':'))+'\n' for a in out))
if __name__=='__main__':main()
