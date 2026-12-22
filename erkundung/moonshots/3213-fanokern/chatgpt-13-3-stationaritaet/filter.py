from itertools import product
from collections import Counter
from functools import lru_cache
import json,sys

def dot(a,b):return (a&b).bit_count()%2
def normal(a,b):return next(f for f in range(1,8) if not dot(f,a) and not dot(f,b))
def rk(xs):
    p={}
    for x in xs:
        while x:
            j=x.bit_length()
            if j in p:x^=p[j]
            else:p[j]=x;break
    return len(p)
def trans(k,P,Q,t):
    l,r=((0,0),(1,0),(0,1),(1,1),(1,2))[k]
    if not t&1:l=0
    if not t&2:r=0
    if not l:return Q if r else 0,r
    if not r:return P,l
    if P==Q:return P,l^r
    if l==r:return P^Q,l
    return -1,-1

# Normal capacity for every binary subspace of A*. 
U={frozenset([0])}
for x in range(1,8):
    U|={s|frozenset(y^x for y in s) for s in list(U)}
U=sorted(U,key=lambda s:(len(s),sorted(s)))
assert len(U)==16
def tables(P,Q,ks,n1,n2,cheap):
    fs=[f for f in range(1,8) if not dot(f,P) and not dot(f,Q)]
    # cheap = None (unrestricted); else colour and unique kernel point
    out=[]
    for a,b in product(range(4),repeat=2):
        if not (a or b):continue
        ts=(a,b,a^b)
        tr=[trans(ks[c],P,Q,ts[c]) for c in range(3)]
        if any(d<0 for p,d in tr):continue
        m=sum(1<<c for c,(p,d) in enumerate(tr) if d)
        for x,y in product(range(1,8),repeat=2):
            if x==y:continue
            L=(x,y,x^y)
            if any(d and p!=L[c] for c,(p,d) in enumerate(tr)):continue
            if any(dot(L[c],(n1 if ts[c]&1 else 0)^(n2 if ts[c]&2 else 0)) for c in range(3)):continue
            if cheap is not None:
                cc,S=cheap
                # all outside components with nonzero label need cheap collision at that unique color
                if any(ts[c] and
                    L[c]!=((P if ts[c]&1 else 0)^(Q if ts[c]&2 else 0)) and
                    (c!=cc or L[c]!=((P if ts[c]&1 else 0)^(Q if ts[c]&2 else 0)^S)) for c in range(3)):
                    continue
            out.append((ts,L,tr,m,normal(x,y)))
    if any(not any(any(dot(f,l) for l in L) for _,L,_,_,_ in out) for f in fs):return None
    cross=[[[] for _ in range(3)] for _ in range(3)]
    for ts,L,tr,m,n in out:
        for c,(p,d) in enumerate(tr):
            if d:
                for e in range(3):
                    if e!=c:cross[c][e].append((L[e] if d&1 else 0)^((L[e] if d&2 else 0)<<3))
    cr=tuple(min(rk(cross[c][e]) for e in range(3) if e!=c) for c in range(3))
    C=[Counter((m&i).bit_count() for _,_,_,m,_ in out) for i in range(8)]
    E={f:[Counter((m&i).bit_count() for _,L,_,m,_ in out if dot(f,L[0]) or dot(f,L[1])) for i in range(8)] for f in fs}
    N=Counter(n for *_,n in out)
    # upper capacity for generic normal ranks outside subspaces: allow all candidate keys
    cap=[sum(min(4,N[p]) for p in range(1,8) if p not in s) for s in U]
    return len(out),cr,C,E,cap

def top(C,k):
    total=0
    for j in (3,2,1,0):
        v=min(k,C[j]);k-=v;total+=j*v
    return total

@lru_cache(None)
def possible(k,bs,ws,eq,nonzero,tight):
    P,Q=1,1 if eq else 2
    if eq and tight:return False
    if not nonzero and max(bs)<=8:return False
    mu=tuple(max(0,16+b-3*w) for b,w in zip(bs,ws))
    N=16-k
    I=[sum(mu[c] for c in range(3) if u>>c&1) for u in range(8)]
    sk=[(a,b) for a,b in product(range(8),repeat=2) if (a or b) and not dot(a,P) and not dot(b,Q)] if nonzero else [(0,0)]
    # for binary H and b<=8 use collision-price argument, distinct packets.
    ch=[None]
    for ks in product(range(5),repeat=3):
        if any((ks[c]>0 and ws[c]==13) or mu[c]>(0,3,3,3,6)[ks[c]] for c in range(3)):continue
        for n1,n2 in sk:
            for cheap in ch:
                key=(P,Q,ks,n1,n2,cheap)
                T=get(key)
                if T is None:continue
                length,cr,C,E,cap=T
                if length<N or any(a>b for a,b in zip(mu,cr)):continue
                if any(min(N,z)+k<4*(3-(len(s).bit_length()-1)) for z,s in zip(cap,U)):continue
                if any(top(C[j],N)<I[j] for j in range(1,8)):continue
                ok=True
                for ext in E.values():
                    for j in range(1,8):
                        z=max(ext[j])
                        tab=C[j].copy();tab[z]-=1
                        if z+top(tab,N-1)<I[j]:ok=False;break
                    if not ok:break
                if ok:return True
    return False

@lru_cache(None)
def get(key):return tables(*key)
def main():
    rows=[json.loads(s) for s in open(sys.argv[1])]
    assert len(rows)==73 and all(r['pi']==4 and r['theta']==[2] for r in rows)
    out=[];counts=Counter();H=Counter()
    for r in rows:
        k,j,D=r['kappa0'],r['j'],r['D']
        tight=j in (10,11,12) and D==j+8
        fits=[]
        for w,b,W,K in r['width_signatures']:
            mask=0
            for eq,bit in ((False,1),(True,2)):
                if not K&bit:continue
                for nz in (False,True):
                    if possible(k,tuple(b),tuple(W),eq,nz,tight):
                        mask|=bit<<(2*nz)
            counts['input']+=1
            if mask:
                fits.append([w,b,W,mask])
                counts['surviving']+=1
            if mask&3:counts['binary']+=1
            if mask&12:counts['nonzero']+=1
        if fits:
            r['width_signatures']=fits
            del r['packet_points']
            r['keilmask']=0
            for *_,v in fits:r['keilmask']|=v
            out.append(r)
            H[k]+=1
    print('Signatures:',sorted(counts.items()))
    print('Rows:',len(out), 'by kappa',sorted(H.items()))
    print('Masks:',sorted(Counter(r['keilmask'] for r in out).items()))
    for r in out:
        if r['kappa0']==max(H):print({k:v for k,v in r.items() if k!='width_signatures'},'signatures',len(r['width_signatures']))
    with open(sys.argv[2],'w') as f:
        for r in out:print(json.dumps(r,separators=(',',':')),file=f)
if __name__=='__main__':main()

