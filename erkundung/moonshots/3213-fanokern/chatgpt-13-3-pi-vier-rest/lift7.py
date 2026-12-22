from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from newfilter import *
import ast

def tensor(p,x,n=13):
    return sum(x<<(n*i) for i in range(3) if p>>i&1)
def pack3(a,b,c):return a|(b<<39)|(c<<78)
def linbasis(vs):
    piv={};rels=[]
    for i,a in enumerate(vs):
        v=a;t=1<<i
        while v:
            j=v.bit_length()
            if j in piv:
                w,b=piv[j];v^=w;t^=b
            else:
                piv[j]=(v,t);break
        if not v:rels.append(t)
    return piv,rels
def reduce(v,piv):
    t=0
    for j in sorted(piv,reverse=True):
        if v>>(j-1)&1:
            w,b=piv[j];v^=w;t^=b
    return v,t
def sumsel(vs,t):
    return xors(v for i,v in enumerate(vs) if t>>i&1)
def groups(p):
    return {a:sum(1<<i for i,z in enumerate(p) if z==a) for a in set(p)}
def relation2(p):
    # relation basis must split by the left point. no unit vector can occur.
    masks=groups(p)
    opts=[x for m in masks.values() for x in range(1,256) if x&m==x and x.bit_count()>=2]
    seen=set()
    for a,b in itertools.combinations(opts,2):
        c=a^b
        if c.bit_count()<2:continue
        s=tuple(sorted((a,b,c)))
        if s not in seen:
            seen.add(s);yield s[:2]
def qcoords(rs):
    piv,_=linbasis(rs)
    free=[i for i in range(8) if i+1 not in piv]
    assert len(free)==6
    return [sum(((reduce(1<<i,piv)[0]>>j)&1)<<k for k,j in enumerate(free)) for i in range(8)]

def purecheck(B):
    # f_1=1 for all right directions, even across colors.
    count=Counter()
    for G in B:
        vv=[0]
        for x in G:vv += [v^x for v in vv]
        for v in vv[1:]:
            chunks=[v>>(13*i)&8191 for i in range(3)]
            nonzero=set(chunks)-{0}
            if len(nonzero)==1:count[next(iter(nonzero))]+=1
    return max(count.values(),default=0)<=1

def geom(slots,Rstar,T,rel):
    R=[s[0] for s in slots]+[Rstar]
    S=[s[1] for s in slots]+[T]
    p=[a^b for a,b in zip(R,S)]
    x=qcoords(rel)
    y=[1<<(i+6) for i in range(7)]+[sum(s[2]<<(i+6) for i,s in enumerate(slots))]
    if not y[-1]:return None
    B0=[tensor(p[i],x[i]) for i in range(8)]
    B1=[tensor(R[i],y[i]) for i in range(8)]
    B2=[tensor(S[i],x[i]^y[i]) for i in range(8)]
    B=[B0,B1,B2]
    if [rk(G) for G in B]!=[6,7,8]:return None
    # select independent generators from each pure space
    B=[list(v for v,t in linbasis(G)[0].values()) for G in B]
    if not purecheck(B):return None
    Bcross=[v for G in B for v in G]
    inc=[tensor(R[i],x[i]) for i in range(8)]
    pv,_=linbasis(Bcross+inc)
    if len(pv)!=29:return None
    bp=[(v<<(39*c)) for c,G in enumerate(B) for v in G]
    return B,bp,pv

@lru_cache(1024)
def prepare(shapes,K,Rstar,T,ks,rel):
    gg=geom(shapes,Rstar,T,rel)
    if gg is None:return None
    B,bp,pv=gg
    q=lambda x:reduce(x,pv)[0]
    dirs=[1<<i for i in range(13)]
    M={}
    for p,r in sorted({tuple(key[:2]) for key in K}):
        cols=[pack3(tensor(p,x),0,tensor(p^r,x)) for x in dirs]+[pack3(0,tensor(r,y),tensor(p^r,y)) for y in dirs]
        M[p,r]=linbasis(bp+cols)
    Ws=[[1<<i for i in range(6)],[1<<i for i in range(6,13)],[]]
    xx=qcoords(rel)
    yy=[1<<(i+6) for i in range(7)]+[sum(s[2]<<(i+6) for i,s in enumerate(shapes))]
    Ws[2]=[x^y for x,y in zip(xx,yy)]
    Wp=[linbasis(v)[0] for v in Ws]
    def response(vv):
        cut=[];cs=[]
        for k,P in enumerate((1,2)):
            cs.append(q(tensor(P,vv[k]^vv[k+2]^vv[k+4])))
        for p,r,t,u in K:
            piv,rels=M[p,r]
            ts=(t,u,t^u)
            G=[(tensor(1,vv[2*c]) if ts[c]&1 else 0)^(tensor(2,vv[2*c+1]) if ts[c]&2 else 0) for c in range(3)]
            res,coeff=reduce(pack3(*G),piv)
            cut.append(res)
            x=(coeff>>21)&8191
            cross=tensor(r,x)
            if u&1:cross^=tensor(1,vv[2]^vv[4])
            if u&2:cross^=tensor(2,vv[3]^vv[5])
            cs.append(q(cross))
        for c,pp in enumerate(Wp):
            if ks[c] in (0,2):cut.append(reduce(vv[2*c],pp)[0])
            if ks[c] in (0,1):cut.append(reduce(vv[2*c+1],pp)[0])
            if ks[c]==3:cut.append(reduce(vv[2*c]^vv[2*c+1],pp)[0])
        return sum(z<<(117*i) for i,z in enumerate(cut)),cs
    vals=[[1<<(j%6) if j//6==i else 0 for i in range(6)] for j in range(36)]
    results=[response(v) for v in vals]
    flat,Ycols=zip(*results)
    piv,ker=linbasis(flat)
    def output(t):
        return [sumsel([cc[i] for cc in Ycols],t) for i in range(10)]
    free=[output(t) for t in ker]
    closure=True
    for (p,r),(pi,rels) in M.items():
        for t in rels:
            xx=(t>>21)&8191
            if q(tensor(r,xx)):closure=False
    return response,piv,output,free,closure

def solve(slots,keys,Rstar,T,ks,rel):
    data=prepare(tuple(s[:3] for s in slots),tuple(key for key,eps in keys),Rstar,T,tuple(ks),tuple(rel))
    if data is None:return 'geometry',None
    response,piv,output,free,closure=data
    const=[sum(slots[i][3+s]<<(i+6) for i in range(7)) for s in range(6)]
    flat,cs=response(const)
    res,x=reduce(flat,piv)
    if res:return 'linear',None
    if not closure:return 'maxk',None
    bb=[a^b for a,b in zip(cs,output(x))]
    if rk(bb+[z for v in free for z in v])<10:return 'outputspan',None
    if len(free)>20:return 'large',len(free)
    comb=[bb]
    for v in free:comb += [[a^b for a,b in zip(w,v)] for w in comb]
    for cc in comb:
        if rk(cc)==10:return 'lift_candidate',{'free':len(free)}
    return 'rank',None

def main():
    w=ast.literal_eval(open('slot7.out').read().splitlines()[-1])
    keys=w['keys'];sl=w['slots']
    # use selected model (4,2,0), equal gamma and delta0=delta1=0
    hist=Counter();first={}
    for slots in itertools.combinations(sl,7):
        if not any(s[2] for s in slots):continue
        R=[s[0] for s in slots]+[w['Rstar']]
        S=[s[1] for s in slots]+[w['T']]
        for rel in relation2([a^b for a,b in zip(R,S)]):
            kind,data=solve(slots,keys,w['Rstar'],w['T'],(4,2,0),rel)
            hist[kind]+=1
            if kind not in first:first[kind]=(slots,rel,data)
    print('pilot of this exact slot-list and the selected eight keys',sorted(hist.items()))
    print('remaining', {k:v for k,v in first.items() if k in ('large','lift_candidate')})
if __name__=='__main__':main()
