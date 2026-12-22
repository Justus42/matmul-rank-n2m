import pickle, sys, time
import numpy as np
PTS=list(range(1,8))
def dot(f,p): return bin(f&p).count("1")&1
def annih(P):
    fs=[f for f in PTS if not dot(f,P)]
    return fs[0],fs[1]
class Placement:
    def __init__(s,M0,M1,P):
        s.P=P
        s.h=[[(x,-1) for x in M0]+[(P[0],0),(P[1],1)], [(x,-1) for x in M1]+[(P[0],0),(P[1],1)]]
        s.at=[{p:[j for j,(x,k) in enumerate(s.h[c]) if x==p] for p in PTS} for c in (0,1)]
        s.off=[[],[]]; 
        for c in (0,1):
            o=0
            for (x,k) in s.h[c]:
                s.off[c].append(o); o+= 2 if k<0 else 3
            assert o==16
        s.pk=[[next(j for j,(x,k) in enumerate(s.h[c]) if k==i) for i in (0,1)] for c in (0,1)]
    def emb(s,c,j,a):
        x,k=s.h[c][j]
        if k<0:
            f1,f2=annih(x); v=dot(f1,a)|dot(f2,a)<<1
        else: v=a
        return v<<s.off[c][j]
    def cands(s):
        out=[]
        for p in PTS:
            for q in PTS:
                if p==q: continue
                xs=[0]+[m for m in range(1,1<<7) if all(s.h[0][j][0]==p for j in range(7) if m>>j&1)]
                ys=[0]+[m for m in range(1,1<<7) if all(s.h[1][j][0]==q for j in range(7) if m>>j&1)]
                for xm in xs:
                    for ym in ys:
                        if not xm and not ym: continue
                        t0=[xm>>s.pk[0][i]&1 for i in (0,1)]
                        t1=[ym>>s.pk[1][i]&1 for i in (0,1)]
                        n0=0
                        for j in range(7):
                            if xm>>j&1: n0^=s.emb(0,j,q)
                        for i in (0,1):
                            if t1[i]: n0^=s.emb(0,s.pk[0][i],s.P[i])
                        n1=0
                        for j in range(7):
                            if ym>>j&1: n1^=s.emb(1,j,p)
                        for i in (0,1):
                            if t0[i]: n1^=s.emb(1,s.pk[1][i],s.P[i])
                        if not n0 or not n1: continue
                        l2=p^q; J=0
                        for r in range(3):
                            if l2>>r&1: J|=(xm|ym<<7)<<(14*r)
                        out.append(dict(p=p,q=q,x=xm,y=ym,t0=t0,t1=t1,n0=n0,n1=n1,J=J))
        return out

M14=(1<<14)-1
def graphtype(k): return (k&127)!=0 and (k>>7)!=0
def jtest(Js):
    arr=np.zeros(1,dtype=np.uint64)
    for v in Js:
        arr=np.concatenate([arr,arr^np.uint64(v)])
    r0=arr&np.uint64(M14); r1=(arr>>np.uint64(14))&np.uint64(M14); r2=(arr>>np.uint64(28))&np.uint64(M14)
    low=(r0==0)|(r1==0)|(r2==0)|(r0==r1)|(r0==r2)|(r1==r2)|((r0^r1)==r2)
    low[0]=False
    idx=np.nonzero(low)[0]
    r1c={}; r2c={}
    for i in idx:
        rows=[int(r0[i]),int(r1[i]),int(r2[i])]
        nz=sorted(set(x for x in rows if x))
        if len(nz)==1:
            k=nz[0]
            if graphtype(k): r1c[k]=r1c.get(k,0)+1
        else:
            a,b=nz[0],nz[1]
            K=frozenset((a,b,a^b))
            if all(graphtype(k) for k in K): r2c[K]=r2c.get(K,0)+1
    hits=[]
    for k,c in r1c.items():
        if c>=7: hits.append(('d1',k))
    cand=set(r2c)
    ks=list(r1c)
    for i in range(len(ks)):
        for j in range(i+1,len(ks)):
            K=frozenset((ks[i],ks[j],ks[i]^ks[j]))
            if all(graphtype(k) for k in K): cand.add(K)
    for K in cand:
        tot=r2c.get(K,0)+sum(r1c.get(k,0) for k in K)
        if tot>=7: hits.append(('d2',tuple(sorted(K)),tot))
    return hits

def addvec(basis,v):
    # basis: dict pivot->vec (reduced); returns new dict or None if dependent
    for h,b in basis.items():
        if v>>h&1: v^=b
    if not v: return None
    h=v.bit_length()-1
    nb={}
    for k,b in basis.items():
        nb[k]= b^v if b>>h&1 else b
    nb[h]=v
    return nb

def local(pl,c):
    # local R4 vector of candidate c in block of its color-0 point
    p,q=c['p'],c['q']; f1,f2=annih(p); at=pl.at[0][p]
    v=0
    for li,j in enumerate(at):
        if c['x']>>j&1: v^=(dot(f1,q)|dot(f2,q)<<1)<<(2*li)
    return v
def lrank(vs):
    b={}
    for v in vs:
        nb=addvec(b,v)
        if nb is not None: b=nb
    return len(b)

def run(pl, onconfig):
    C=pl.cands()
    a=[0]*8; b=[0]*8
    for (x,k) in pl.h[0]: a[x]+=1
    for (x,k) in pl.h[1]: b[x]+=1
    groups=[]
    for p in PTS:
        if a[p]:
            g=[c for c in C if c['p']==p and c['x']]
            for c in g: c['loc']=local(pl,c)
            groups.append((p,g))
    g0=[c for c in C if not c['x']]
    groups.append((0,g0))
    stats=[0]
    def extras1(cnt,ny0):
        return sum(max(0,cnt[q]-2*b[q]) for q in PTS)+ny0
    def rec(gi,B0,B1,chosen,extras0,cnt,ny0):
        if gi==len(groups):
            if len(chosen)==16:
                stats[0]+=1; onconfig(pl,chosen)
            return
        p,g=groups[gi]
        need=2*a[p] if p else 0
        maxs=need+(2-extras0)
        def sel(start,B0,B1,cur,cnt,ny0):
            if len(cur)>=need:
                if p==0 or lrank([c['loc'] for c in cur])==need:
                    rec(gi+1,B0,B1,chosen+cur,extras0+len(cur)-need,cnt,ny0)
            if len(cur)==maxs: return
            for i in range(start,len(g)):
                c=g[i]
                if len(g)-i < need-len(cur): break
                nb0=addvec(B0,c['n0'])
                if nb0 is None: continue
                nb1=addvec(B1,c['n1'])
                if nb1 is None: continue
                if c['y']:
                    cnt2=cnt[:]; cnt2[c['q']]+=1; ny2=ny0
                else:
                    cnt2=cnt; ny2=ny0+1
                if extras1(cnt2,ny2)>2: continue
                sel(i+1,nb0,nb1,cur+[c],cnt2,ny2)
        sel(0,B0,B1,[],cnt,ny0)
    rec(0,{},{},[],0,[0]*8,0)
    return stats[0]
