"""One pure point dual test for the I=1 part of Nr23 h=6, m'=15.
Capacity slack one means at most two deficient point fibres.
"""
from six import *
from simdual import maximal
from collections import Counter
import json
M54=(1<<54)-1
def entries(T,S):
    X=ker(T,18);rr=relation(T)
    Ls=[tuple(pt(a,e,6) for e in ker([lincomb([(t>>(6*i))&63 for i in range(3)],a) for t in T],6)) for a in range(1,8)]
    Y=basis(prod(a0,a1,x0,x1) for a,L in enumerate(Ls,1) for x in L for a0,a1 in ((a,0),(0,a)) for x0,x1 in ((x,0),(0,x)))
    Yr=basis(raw(a0,a1,x0,x1) for a,L in enumerate(Ls,1) for x in L for a0,a1 in ((a,0),(0,a)) for x0,x1 in ((x,0),(0,x)))
    P=basis(pt(a,k,18) for a,L in enumerate(Ls,1) for k in L)
    Z=basis(red(z(a,x),Y) for a in (1,2,4) for x in X)
    O=[]
    for a,b in product(range(8),repeat=2):
        if not cross(a,b):continue
        L=local(a,b,T)
        ps=[red(prod(a,b,x,y),Y) for x,y in L]
        es=[raw(a,b,x,y) for x,y in L]
        ts=[xi(a,b,x,y,rr) for x,y in L]
        for k in range(1<<len(L)):
            t=lincomb(ts,k)
            if t in S:O.append((lincomb(ps,k),lincomb(es,k),t))
    piv=[p.bit_length()-1 for p in P]
    fmask=lambda t:sum(1<<p for i,p in enumerate(piv) if t>>i&1)
    Q=[[sum(((pt(a,k,18)>>p)&1)<<i for i,p in enumerate(piv)) for k in L] for a,L in enumerate(Ls,1)]
    Fs=[tuple(fmask(t) for t in span(ker([w for i,B in enumerate(Q) if i!=a for w in B],len(P))) if t) for a in range(7)]
    return Ls,Y,Yr,Z,sorted(set(O)),Fs
def val(f,e,N):
    v=sum(dot(f,(e>>(54*i))&M54)<<i for i in range(3))
    return sum(dot(n,v)<<i for i,n in enumerate(N))
def mask_options(A,BR,V,f,C,Z):
    N=ker(C,3);B={}
    for s,e in BR:
        t=val(f,e,N)
        while s:
            j=s.bit_length()-1
            if j in B:s,t=s^B[j][0],t^B[j][1]
            else:B[j]=(s,t);break
        else:
            if t:return set()
    groups={}
    for i,(z,e,s) in enumerate(A):
        t=val(f,e,N)
        for j in sorted(B,reverse=True):
            if s>>j&1:s,t=s^B[j][0],t^B[j][1]
        assert not red(s,V)
        code=sum(((s>>(v.bit_length()-1))&1)<<i for i,v in enumerate(V))
        groups[code,t]=groups.get((code,t),0)|(1<<i)
    C=set()
    for vals in product(range(1<<len(N)),repeat=len(V)):
        m=0
        for code in range(1<<len(V)):m|=groups.get((code,lincomb(vals,code)),0)
        if test(A,m,Z):C.add(m)
    return C
def test(A,m,Z):
    b=basis(A[i][0] for i in range(len(A)) if m>>i&1)
    return all(not red(z,b) for z in Z)
def run(inp,out):
    F=open(out,'w');hist=Counter()
    for x in map(json.loads,open(inp)):
        if x['T']!=[81,1024,16544]:
            F.write(json.dumps(dict(**x,not_tested=True),sort_keys=True,separators=(',',':'))+'\n');hist['untested']+=len(x['keep']);continue
        T,S=x['T'],x['S'];p=x['p'];Ls,Y,Yr,Z,All,Fs=entries(T,S);keep=[]
        for v,tag,V in x['keep']:
            hist['tested']+=1
            raws=[raw(p if k&1 else 0,p if k&2 else 0,v&M18,v>>18) for k in ((1,2) if tag==4 else (tag,))]
            BY=basis(red(prod(p if k&1 else 0,p if k&2 else 0,v&M18,v>>18),Y) for k in ((1,2) if tag==4 else (tag,)))
            BR0=basis(red(e,Yr) for e in raws)
            BR=[(red(e,Yr),e) for e in raws]
            A=sorted(set((red(z,BY),e,red(e,Yr)|(t<<162)) for z,e,t in All if not red(red(red(e,Yr),BR0)|(t<<162),V)))
            ZZ=basis(red(z,BY) for z in Z)
            assert test(A,(1<<len(A))-1,ZZ)
            Opts=[]
            for a,L in enumerate(Ls,1):
                if a==p or len(L)<4:continue
                C=set()
                for f in Fs[a-1]:
                    for c in (2,3,6):
                        C.update(mask_options(A,BR,V,f,(c,),ZZ))
                Opts.append(maximal(C))
            Opts.sort(key=len)
            seen=set()
            def go(i,m,skip):
                if i==len(Opts):return True
                a=i,m,skip
                if a in seen:return False
                seen.add(a)
                for x in Opts[i]:
                    if test(A,m&x,ZZ) and go(i+1,m&x,skip):return True
                return skip<2 and go(i+1,m,skip+1)
            if go(0,(1<<len(A))-1,0):keep.append((v,tag,V))
        hist['surviving']+=len(keep)
        if keep:F.write(json.dumps(dict(x,keep=keep),sort_keys=True,separators=(',',':'))+'\n')
        print(T,x['p'],x['w'],'keep',len(keep),flush=True)
    print('hist',sorted(hist.items()))
if __name__=='__main__':run(*__import__('sys').argv[1:])
