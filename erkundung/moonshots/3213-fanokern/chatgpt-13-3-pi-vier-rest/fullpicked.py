from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lift7 import *
from tightone import pp
from slot7 import pterm
def rows(K,Rstar,T,ks):
    P,Q=1,2
    need=[t for t in (1,2,3) if trans(ks[1],P,Q,t)[1]==0]
    for R,S in product(range(1,8),repeat=2):
        if R==S:continue
        n=normal(R,S)
        for supp in (0,1):
            if supp and R!=Rstar:continue
            if not dot(n,P) and not dot(n,Q) and not(supp and dot(n,T)):continue
            w=supp*dot(n,T)
            st=supp*T
            for a,b,c,d,e,f in product((0,1),repeat=6):
                m1=dot(n,P)*(a^c^e);m2=dot(n,Q)*(b^d^f)
                masks=[];zvals=[]
                for p,q,t,u in K:
                    D0=pterm(P,Q,t,a,b);D1=pterm(P,Q,u,c,d);D2=pterm(P,Q,t^u,e,f)
                    if D0 not in (0,p):break
                    x=int(D0==p);poss=0
                    for y in (0,1):
                        if (q*y)^D1 not in (0,R):continue
                        for eps in (0,1):
                            if ((p^q)*(x^y))^D2^(st*eps) in (0,S):poss|=1<<eps
                    if not poss:break
                    masks.append(poss)
                    zvals.append(dot(n,q)*x ^ (dot(n,P)*(c^e) if u&1 else 0) ^ (dot(n,Q)*(d^f) if u&2 else 0))
                else:
                    v=(m1|(m2<<1)|(w<<2)|sum(z<<(3+i) for i,z in enumerate(zvals)))
                    if v:yield (R,S,supp,a,b,c,d,e,f),v,tuple(masks),tuple(pterm(P,Q,t,c,d) not in (0,R) for t in need)

def main():
    w=ast.literal_eval(open('slot7-new.out').read().splitlines()[-1])
    K=[k for k,e in w['keys']];Rstar,T=w['Rstar'],w['T']
    ks=tuple(w['model'][0]);rr=list(rows(K,Rstar,T,ks));print('physical slot types',len(rr),flush=True)
    _,name,d0,d1=w['model']
    allK=keyset(False,ks,name,d0,d1)
    idx={ (z[1][0],z[1][1],z[0][0],z[0][1]):z for z in allK }
    from tightone import pass_subset
    assert pass_subset([idx[k] for k in K],w['model'],False,(6,7,8),(6,7,8),8,13)
    C1=[64,128,0]
    for key in K:
        ts,L,tr,n,C,C2=idx[key]
        C1.append(C2[1]|(ts[0]<<6))
    # Row form of the same stacked rank-11 test.
    extra=[sum(((C1[i]>>b)&1)<<i for i in range(11)) for b in range(8)]
    def joint(ids):return rk(extra+[rr[i][1] for i in ids])==11
    hh=Counter();seen=set();masks=set();maxn=0
    for eps in product((0,1),repeat=8):
        mask=tuple(i for i,row in enumerate(rr) if all(m&(1<<e) for m,e in zip(row[2],eps)))
        if mask in masks:continue
        masks.add(mask)
        if rk(rr[i][1] for i in mask)<7 or not joint(mask) or not all(any(rr[i][3][j] for i in mask) for j in range(len(rr[0][3]))):continue
        maxn=max(maxn,len(mask))
        hh['masks rank7']+=1
        for ids in itertools.combinations(mask,7):
            if ids in seen:continue
            if rk(rr[i][1] for i in ids)<7 or not joint(ids) or not all(any(rr[i][3][j] for i in ids) for j in range(len(rr[0][3]))):continue
            slots=[rr[i][0] for i in ids]
            if not any(s[2] for s in slots):continue
            seen.add(ids);hh['slotsets']+=1
            R=[s[0] for s in slots]+[Rstar];S=[s[1] for s in slots]+[T]
            for rel in relation2([a^b for a,b in zip(R,S)]):
                kind,data=solve(slots,[(key,0) for key in K],Rstar,T,ks,rel)
                hh[kind]+=1
                if kind in ('large','lift_candidate'):
                    print('REST',kind,slots,rel,data,flush=True)
                    print('PARTIAL',dict(hh),flush=True);return
    print('EPS masks',len(masks),'max types',maxn,'complete',sorted(hh.items()),flush=True)
if __name__=='__main__':main()
