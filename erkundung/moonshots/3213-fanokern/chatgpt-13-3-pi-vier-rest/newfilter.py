from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import json,itertools,functools,collections
from contract_filter import *
from filter import tables as oldbinary

def coeff(P,Q,ks,ts,L,c,e,tr):
    a,b=((0,0),(1,0),(0,1),(1,1),(1,2))[ks[c]]
    d=tr[c][1]
    # A tensor two independent right-coordinate axes
    return tp(L[e],d,2) ^ (tp(P,a,2) if ts[e]&1 else 0) ^ (tp(Q,b,2) if ts[e]&2 else 0)

@lru_cache(None)
def keyset(eq,ks,name,d0,d1):
    P,Q=1,1 if eq else 2
    if name=='binary':
        n1=n2=(0,0,0)
        imparams=None
    else:
        _,rankD,D,a=next(x for x in models() if x[0]==name)
        g1,g2=gammas(name)
        n1=(0,g1,d0)
        n2=(0,g2,d1) if eq else (g2,0,d1)
        if tables(eq,name,d0,d1,ks) is None:return ()
        imparams=(D,a)
    out=[]
    for t,u in product(range(4),repeat=2):
        if not(t or u):continue
        ts=(t,u,t^u)
        tr=[trans(ks[c],P,Q,ts[c]) for c in range(3)]
        if any(d<0 for p,d in tr):continue
        for p,q in product(range(1,8),repeat=2):
            if p==q:continue
            L=(p,q,p^q)
            if any(d and pt!=L[c] for c,(pt,d) in enumerate(tr)):continue
            if any(xors((n1[i] if ts[c]&1 else 0)^(n2[i] if ts[c]&2 else 0) for i in range(3) if L[c]>>i&1) for c in range(3)):continue
            if imparams is not None and key_image(P,Q,4,*imparams,ts,L) is None:continue
            cv=tuple(coeff(P,Q,ks,ts,L,c,(c+1)%3,tr) for c in range(3))
            # the other cross differs by diagonal terms in actual output, but the
            # correcting section changes by a packet sum; same lower bound.
            cv2=tuple(coeff(P,Q,ks,ts,L,c,(c+2)%3,tr) for c in range(3))
            out.append((ts,L,tr,normal(p,q),cv,cv2))
    return tuple(out)

def test(k,bs,ws,eq,ks,K,j=0):
    N=16-k
    if len(K)<N:return False
    mu=tuple(max(0,16+b-3*w) for b,w in zip(bs,ws))
    # ordinary and corrected transverse ranks are necessary separately
    if any(rk(z[i][c] for z in K)<mu[c] for i in (4,5) for c in range(3)):return False
    for c in range(3):
        for e in range(3):
            if e!=c and rk(tp(z[1][e],z[2][c][1],2) for z in K)<mu[c]:return False
    # every f through P,Q requires at least one exterior key
    P,Q=1,1 if eq else 2
    if any(not any(dot(f,z[1][0]) or dot(f,z[1][1]) for z in K) for f in range(1,8) if not dot(f,P) and not dot(f,Q)):return False
    cnt=Counter(z[3] for z in K)
    if any(min(N,sum(min(4,cnt[p]) for p in range(1,8) if p not in s))+k<4*(3-(len(s).bit_length()-1)) for s in U):return False
    # actual one-key count, rank condition for coefficient space on all colors combined
    # (each separate rank sufficient as necessary; do not sum them)
    for mask in range(1,8):
        if sum(sorted((sum(bool(z[2][c][1]) for c in range(3) if mask>>c&1) for z in K),reverse=True)[:N])<sum(mu[c] for c in range(3) if mask>>c&1):return False
    # Same corrected output must work in two right quotients simultaneously.
    # c=0 uses cross q*x and t1*m, c=1 uses p*y and t0*m,
    # c=2 uses q*(x+y) and no package sum.
    d=[max(0,18+b-3*w) for b,w in zip(bs,ws)]
    for c,e in itertools.combinations(range(3),2):
        demand=d[c]+d[e]-max(0,26-2*max(j,ws[c],ws[e]))
        if demand<=0:continue
        vs=[(1<<6)|(1<<14),(1<<7)|(1<<15)]
        for ts,L,tr,n,C,C2 in K:
            a=(C[0]|(ts[1]<<6),C2[1]|(ts[0]<<6),C2[2])[c]
            b=(C[0]|(ts[1]<<6),C2[1]|(ts[0]<<6),C2[2])[e]
            vs.append(a|(b<<8))
        if rk(vs)<demand:return False
    return True

@lru_cache(None)
def cases(k,j,bs,ws,eq,name):
    mu=tuple(max(0,16+b-3*w) for b,w in zip(bs,ws))
    opts=[tuple(ks) for ks in product(range(5),repeat=3) if all(mu[c]<=(0,3,3,3,6)[ks[c]] and not(ks[c] and ws[c]==13) for c in range(3))]
    ds0=[(0,0)] if name=='binary' else ds(*gammas(name))
    for ks in opts:
        for d0,d1 in ds0:
            K=keyset(eq,ks,name,d0,d1)
            if test(k,bs,ws,eq,ks,K,j):
                return True
    return False

def main():
    rows=list(map(json.loads,open('input.jsonl')))
    rows=[r for r in rows if (r['kappa0'],r['j'],r['r']) not in [(8,12,[4,8,8]),(8,13,[5,8,8])]]
    assert len(rows)==71
    rows.sort(key=lambda r:(-r['kappa0'],-r['j'],r['r']))
    rest=[];stats=Counter()
    for r in rows:
        k,j=r['kappa0'],r['j']
        fits=[]
        for w,b,W,K,nm in r['width_signatures']:
            mask=0;new=[]
            for eq,bit in ((False,1),(True,2)):
                if K&bit and cases(k,j,tuple(b),tuple(W),eq,'binary'):mask|=bit
                if K&(bit<<2):
                    names=[n for q,ns in nm if q==eq for n in ns if cases(k,j,tuple(b),tuple(W),eq,n)]
                    if names:mask|=bit<<2;new.append([eq,names])
            if mask:fits.append([w,b,W,mask,new])
        print(k,j,r['r'],'signatures',len(r['width_signatures']),'->',len(fits),flush=True)
        stats['input']+=len(r['width_signatures']);stats['remain']+=len(fits)
        if fits:
            r['width_signatures']=fits;r['keilmask']=0
            for z in fits:r['keilmask']|=z[3]
            rest.append(r)
    print('Rows:',len(rest),'signatures:',dict(stats))
    with open('rest-new.jsonl','w') as f:
        for r in rest:print(json.dumps(r,separators=(',',':')),file=f)
if __name__=='__main__':main()
