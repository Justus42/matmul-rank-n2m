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
    # Compress equal quotient products. Free lifts often give the same
    # quotient vector; memoizing availability (not only the exact masks)
    # is exact and much faster.
    by={}
    for i,v in enumerate(vs):
        if v:by[v]=by.get(v,0)|(1<<i)
    vv=list(by);vm=list(by.values())
    encv=dual_basis(canonical(vv))
    vv=[encv(v) for v in vv]
    tgt=[encv(t) for t in tg]
    okay_cache={};avail_cache={};attempts=0
    def okay(mask):
        nonlocal attempts
        if mask not in okay_cache:
            attempts+=1
            if attempts>350000:raise OverflowError('rank-mask cap')
            if mask.bit_count()<len(tg):okay_cache[mask]=False
            else:
                av=sum(1<<j for j,w in enumerate(vm) if w&mask)
                if av not in avail_cache:
                    D=basis(vv[j] for j in bits(av))
                    avail_cache[av]=all(not red(x,D) for x in tgt)
                okay_cache[mask]=avail_cache[av]
        return okay_cache[mask]
    coeff=dual_basis([2,3,6])
    signatures=[s for a,b,v,e,s in A]
    full=(1<<len(A))-1
    # Free label 0: for each corrected raw pure element, recover its
    # per-point coefficient in the first of the two common free directions.
    freeidx={}
    for p,f in enumerate(F,1):
        x=tp(p,p<<8,n)
        if x in E0:freeidx[p-1]=E0.index(x)
    assert len(freeidx)==6  # missing seventh point: Fano sum relation
    def liftlocal(p,cap):
        f=offset[p][1];start=offset[p][0]
        if f==0 and cap>=3:return [(full,(-1,-1,-1))] # all 3 colors can occupy free line
        L={()}
        for _ in range(f):L|={canonical((*Z,w)) for Z in L for w in range(1,1<<f)}
        maskf=(1<<f)-1
        co=[[] for _ in range(3)];fr=[0,0,0];cb=[[0]*f for _ in range(3)]
        for i,e in enumerate(corrected):
            q=[0,0,0]
            for j in range(f):
                v=sum(((e>>(23*k+start+j))&1)<<k for k in range(3));w=coeff(v)
                for k in bits(w):q[k]|=1<<j;cb[k][j]|=1<<i
            for k in range(3):co[k].append(q[k])
            j=freeidx.get(p)
            if j is not None:
                v=sum(((e>>(23*k+j))&1)<<k for k in range(3))
                for k in bits(coeff(v)):fr[k]|=1<<i
        sb=[sum(1<<i for i,s in enumerate(signatures) if s>>j&1) for j in range(len(S))]
        twist=span(sb)
        opts=[]
        for c in range(3):
            ops=set()
            for Z in sorted(L):
                D=basis(Z);reps=sorted(set(red(x,D) for x in range(1<<f)))
                groups={}
                for i,(v,s) in enumerate(zip(co[c],signatures)):
                    r=red(v,D);groups[s,r]=groups.get((s,r),0)|(1<<i)
                for ls in product(reps,repeat=len(S)):
                    arr=[xor(ls[j] for j in bits(s)) for s in range(1<<len(S))]
                    w=xor(groups.get((s,r),0) for s,r in enumerate(arr))
                    if not okay(w):continue
                    # free line included: arbitrary t_c; otherwise a graph of a
                    # linear functional on Z, extended arbitrarily to the core.
                    ops.add((len(Z)+1,Z,w,-1,tuple(Z)+(1<<f,)))
                    fnseen=set()
                    for phi in range(1<<f):
                        restriction=tuple((phi&x).bit_count()%2 for x in Z)
                        if restriction in fnseen:continue
                        fnseen.add(restriction)
                        fn=xor(cb[c][j] for j in bits(phi))
                        ops.add((len(Z),Z,w,(fr[c]^fn)&w,tuple(z|(((phi&z).bit_count()%2)<<f) for z in Z)))
            opts.append(sorted(ops))
        result=set();calls=0
        # exact local cap; restricting to maximal total dimension is safe.
        bucket=[[[] for _ in range(f+2)] for c in range(3)]
        for c in range(3):
            for v in opts[c]:bucket[c][v[0]].append(v)
        for A0 in opts[0]:
            for B0 in opts[1]:
                req=cap-A0[0]-B0[0]
                if not 0<=req<=f+1:continue
                w=A0[2]&B0[2]
                if not okay(w):continue
                for C0 in bucket[2][req]:
                    v=w&C0[2]
                    if not okay(v):continue
                    if rank((*A0[4],*B0[4],*C0[4]))!=f+1:continue
                    forced=tuple(-1 if z[3]<0 else z[3]&v for z in (A0,B0,C0))
                    result.add((v,forced))
                    calls+=1
                    if calls>200000:raise OverflowError('local enumeration cap')
        return sorted(result,key=lambda r:(-r[0].bit_count(),r))
    exindices={};triples={};jj=0
    for (p,w),col in zip(mark['ch'],mark['cols']):
        k=2 if col==3 else 1
        exindices.setdefault(p,[]).extend(range(jj,jj+k));jj+=k
        triples[p]=triples.get(p,0)+int(col==3)
    assert jj==len(eraw)
    def extra_local(p,cap):
        f=offset[p][1];start=offset[p][0]
        if f==0 or cap>=3*f:return [(full,(-1,-1,-1))]
        cap=max(0,cap)
        L={()}
        for _ in range(f):L|={canonical((*Z,w)) for Z in L for w in range(1,1<<f)}
        cvals=[[],[],[]]
        ss=[]
        for i,e in enumerate(corrected):
            q=[0,0,0]
            for j in range(f):
                v=sum(((e>>(23*k+start+j))&1)<<k for k in range(3));w=coeff(v)
                for k in bits(w):q[k]|=1<<j
            for k in range(3):cvals[k].append(q[k])
            ss.append(signatures[i]|sum(((e>>(69+j))&1)<<(len(S)+a) for a,j in enumerate(exindices[p])))
        sd=len(S)+len(exindices[p])
        opts=[]
        for c in range(3):
            ops={}
            for Z in sorted(L):
                D=basis(Z);reps=sorted(set(red(x,D) for x in range(1<<f)))
                if len(reps)**sd>65536:raise OverflowError('exception-map cap')
                groups={}
                for i,(v,s) in enumerate(zip(cvals[c],ss)):
                    r=red(v,D);groups[s,r]=groups.get((s,r),0)|(1<<i)
                masks=set()
                for ls in product(reps,repeat=sd):
                    w=xor(groups.get((s,xor(ls[j] for j in bits(s))),0) for s in set(ss))
                    if okay(w):masks.add(w)
                if masks:ops[Z]=sorted(masks)
            opts.append(ops)
        ans=set();nn=0
        for A,B,C0 in product(*[list(x) for x in opts]):
            if len(A)+len(B)+len(C0)!=cap:continue
            if rank((*A,*B,*C0))<max(0,f-triples[p]):continue
            for a,b,c in product(opts[0][A],opts[1][B],opts[2][C0]):
                v=a&b&c;nn+=1
                if nn>150000:raise OverflowError('extra local cap')
                if okay(v):ans.add(v)
        ans0=[]
        for w in sorted(ans,key=lambda w:(-w.bit_count(),w)):
            if not any(w&v==w for v in ans0):ans0.append(w)
        return [(w,(-1,-1,-1)) for w in ans0]
    special={p for p,w in mark['ch']}
    ordinary=[p for p in range(7) if offset[p][1]>0]
    # At most 2 actual local tau losses. All projected color spaces may be
    # enlarged, never shrinking the actual span. f=1 has cap3/4, f=2 cap4/5.
    try:
        loc={p:((extra_local(p,2+offset[p][1]-triples[p]),extra_local(p,3+offset[p][1]-triples[p])) if p in special else (liftlocal(p,min(3*(offset[p][1]+1),2+offset[p][1])),liftlocal(p,min(3*(offset[p][1]+1),3+offset[p][1])))) for p in ordinary}
    except OverflowError:return 'CAP',len(A),len(tg),0,(),len(okay_cache)
    order=sorted(ordinary,key=lambda p:len(loc[p][0])+len(loc[p][1]))
    count=0;seen=set()
    twist=span([sum(1<<i for i,s in enumerate(signatures) if s>>j&1) for j in range(len(S))])
    def dfs(i,left,mask,forced):
        nonlocal count
        key=i,left,mask,forced
        if key in seen:return None
        seen.add(key);count+=1
        if count>100000:raise OverflowError
        if i==len(order):return (mask,)
        p=order[i]
        for cap,M in ((0,loc[p][0]),(1,loc[p][1])):
            if cap>left:continue
            for w,h in M:
                v=mask&w
                if not okay(v):continue
                # Changing a local free offset by a linear function of the
                # coarse signature is allowed. At first constraint per colour
                # fix it to zero by the global Fano-sum freedom.
                def align(c,v,g):
                    if c==3:
                        r=dfs(i+1,left-cap,v,tuple(-1 if z<0 else z&v for z in g))
                        if r:return ((p,cap),)+r
                        return None
                    a,b=forced[c],h[c]
                    if a<0 or b<0:return align(c+1,v,g+[b if a<0 else a])
                    seenm=set()
                    for twist0 in twist:
                        vv=v&~(a^b^twist0)
                        if vv in seenm:continue
                        seenm.add(vv)
                        if okay(vv):
                            r=align(c+1,vv,g+[a])
                            if r:return r
                    return None
                r=align(0,v,[])
                if r:return r
        return None
    try:res=dfs(0,2,full,(-1,-1,-1))
    except OverflowError:res='CAP'
    return res,len(A),len(tg),count,tuple((p,len(loc[p][0]),len(loc[p][1])) for p in order),len(okay_cache)

def main():
    rows,models=ex.load();ext={}
    prior={(a['index'],tuple(a['c']),a['mark'],tuple(a['S'])) for part in (0,1) for a in map(json.loads,Path('saturation-rest-'+str(part)+'.jsonl').read_text().splitlines())}
    marks_by={}
    for l in Path('full-blocks-safe.jsonl').read_text().splitlines():
        a=json.loads(l);marks_by.setdefault((a['index'],tuple(a['c'])),[]).append(a)
    for m,(F,V,*_) in models.items():
        n,ff,vv=ex.extended_model(m,F,V,2)
        ext[m]=(n,ff,vv,{a:ex.Wcols(a,n,vv) for a in range(1,64)})
    out=[];counts=Counter()
    for (i,cs),marks0 in sorted(marks_by.items()):
        if len(sys.argv)>2 and i%int(sys.argv[2])!=int(sys.argv[1]):continue
        if len(sys.argv)==2 and i!=int(sys.argv[1]):continue
        r=rows[i];m=tuple(r['m'])
        gap,info=ex.prepare(r,models[m],cs,ext[m]);n,F,V,W,BBs,Y,O,T,P,Q,M,H=info
        pure,lifts,reach=local_y(info);B=canonical(v for L in pure for v in L)
        allprod=products(info)
        nr=0
        for j,mark in enumerate(marks0):
            Y0=canonical((*B,*mark['X']));tg,C=quotient(Y0,O,T,n)
            for S in allsign(tg,C,r['u'],n):
                if (i,cs,j,tuple(S)) not in prior:continue
                counts['signature']+=1
                if len(S)!=r['u']:
                    counts['small']+=1;out.append(dict(index=i,c=cs,mark=j,S=S,status='SMALL'))
                    nr+=1;continue
                res,ns,nt,nc,L,cache=context(info,mark,allprod,S)
                counts['tested']+=1
                if res:
                    status='CAP' if res=='CAP' else 'positive'
                    counts[status]+=1;out.append(dict(index=i,c=cs,mark=j,S=S,status=status,survivors=res));nr+=1
                else:counts['excluded']+=1
                print('dual',i,cs,j,S,('CAP' if res=='CAP' else 'pos') if res else 'empty',ns,nt,nc,L,cache,flush=True)
        print('row',i,cs,'remain',nr,flush=True)
    print('counts',sorted(counts.items()),'rows',len(set(a['index'] for a in out)),flush=True)
    Path('extra-rest'+('-'+sys.argv[1] if len(sys.argv)>2 else '')+'.jsonl').write_text(''.join(json.dumps(a,separators=(',',':'))+'\n' for a in out))
if __name__=='__main__':main()
