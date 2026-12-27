"""Simultaneous dual colour projection masks at every unaffected full point."""
from dualcolor import *
def masks(A,BR,V,f,color,rankneed):
    N=ker(color,3)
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
            if t:return set()
    groups={}
    for i,(z,e,s) in enumerate(A):
        t=val(e)
        for j in sorted(B,reverse=True):
            if s>>j&1:s,t=s^B[j][0],t^B[j][1]
        assert not red(s,V)
        code=sum(((s>>(v.bit_length()-1))&1)<<i for i,v in enumerate(V))
        groups[code,t]=groups.get((code,t),0)|(1<<i)
    C=set()
    for vals in product(range(1<<len(N)),repeat=len(V)):
        m=0
        for code in range(1<<len(V)):m|=groups.get((code,lincomb(vals,code)),0)
        if rankmask(A,m)>=rankneed:C.add(m)
    return C

def rankmask(A,m):
    b={}
    while m:
        i=(m&-m).bit_length()-1;m^=1<<i
        z=A[i][0]
        while z:
            p=z.bit_length()-1
            if p in b:z^=b[p]
            else:b[p]=z;break
    return len(b)
def maximal(M):
    out=[]
    for m in sorted(M,key=lambda m:(-m.bit_count(),m)):
        if not any((m&x)==m for x in out):out.append(m)
    return out

def joint(A,Opts,need):
    # one bad point can be the single deficient fibre.
    Opts=sorted(Opts,key=lambda t:len(t[1]))
    seen=set();N=len(Opts)
    def go(i,m,skip):
        if i==N:return True
        key=i,m,skip
        if key in seen:return False
        seen.add(key)
        a,C=Opts[i]
        for x in C:
            mm=m&x
            if rankmask(A,mm)>=need and go(i+1,mm,skip):return True
        if not skip and go(i+1,m,True):return True
        return False
    return go(0,(1<<len(A))-1,False),len(seen)

def patterns(d):
    S=subspaces(d);P=set()
    for U,V,W in product(S,repeat=3):
        if not(d<=len(U)+len(V)+len(W)<=d+1) or rk((*U,*V,*W))!=d:continue
        P.add(tuple(sum(1<<i for i,L in enumerate((U,V,W)) if any(dot(f,v) for v in L)) for f in range(1,1<<d)))
    return sorted(p for p in P if not any(all((x&y)==x for x,y in zip(p,q)) and p!=q for q in P))
PAT={d:patterns(d) for d in (2,3)}
def fullpoint(A,BR,V,fs0,need):
    FB=basis(fs0);d=len(FB);assert d in (2,3)
    F=[lincomb(FB,j) for j in range(1,1<<d)]
    C={(j,s):maximal(masks(A,BR,V,f,tuple(c for k,c in enumerate((2,3,6)) if s>>k&1),need)) for j,f in enumerate(F) for s in range(1,7)}
    result=set()
    ALL=(1<<len(A))-1
    for P in PAT[d]:
        spec=[C[j,s] for j,s in enumerate(P) if s!=7]
        if any(not B for B in spec):continue
        spec.sort(key=len)
        def rec(i,m):
            if any((m&x)==m for x in result):return
            if i==len(spec):result.add(m);return
            for x in spec[i]:
                z=m&x
                if rankmask(A,z)>=need:rec(i+1,z)
        rec(0,ALL)
    return maximal(result)
def run(inp,out,u,limit=None):
    hist=Counter();F=open(out,'w')
    for i,x in enumerate(map(json.loads,open(inp))):
        if limit is not None and i>=limit:break
        Ls,Y0,Yr0,All,Z=entries(x);fs=covectors(Ls);keep=[];t0=time.monotonic()
        for obj in x.get('simresult',x['blockresult']):
            W,U,ch,refine=(obj[k] for k in ('W','U','ch','refine'))
            Y,Yr=pointcols(W,Y0,Yr0);BY,BR0=blockcols(ch,Y0,Yr0)
            raws=tagraw(ch)
            BR=[(red(e,Yr0),e) for e in raws]
            assert rk(s for s,e in BR)==len(BR)
            for V in refine:
              hist['marks']+=1
              A=[]
              for v,e,t in All:
                ee=red(e,Yr0)
                if red(red(ee,Yr)|(t<<153),U):continue
                if red(red(ee,BR0)|(t<<153),V):continue
                A.append((red(v,BY),e,ee|(t<<153)))
              A=sorted(set(A));assert rk(z for z,e,s in A)==20+u
              assert len(V)==u and len(basis(red(z,BY) for z in Z))==20
              assert rk(z|(red(s,BR0)<<204) for z,e,s in A)==20+u
              Opts=[]
              for a,L in enumerate(Ls,1):
                if W[a-1]:continue
                C=fullpoint(A,BR,V,fs[a-1],20+u)
                Opts.append((a,C))
              ok,n=joint(A,Opts,20+u)
              hist['nodes']+=n;hist['pointcounts',len(Opts)]+=1
              if ok:
                keep.append(dict(obj,refine=[V],dualcounts=[(p,len(C)) for p,C in Opts]))
        hist['surviving']+=len(keep)
        if keep:
            hist['models']+=1
            F.write(json.dumps(dict(x,simresult=keep),sort_keys=True,separators=(',',':'))+'\n');F.flush()
        if i%5==0:print('model',i,'kept',len(keep),'time',round(time.monotonic()-t0,2),flush=True)
    print('counts',sorted(hist.items(),key=str),flush=True)
if __name__=='__main__':run(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else None)
