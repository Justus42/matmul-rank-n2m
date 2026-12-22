from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import json
from collections import Counter
from functools import lru_cache
from itertools import product
from contract_filter import tables,models,gammas,rk,U,top

@lru_cache(None)
def rankone_options(k,j,bs,ws,eq):
    n=16-k;mu=tuple(max(0,16+b-3*w) for b,w in zip(bs,ws));I=[sum(mu[c] for c in range(3) if q>>c&1) for q in range(8)]
    K=[ks for ks in product(range(5),repeat=3) if not any((ks[c]>0 and ws[c]==13) or mu[c]>(0,3,3,3,6)[ks[c]] for c in range(3))]
    h=Counter()
    for name in ('only1','only2','equal'):
        for ks in K:
            for d0,d1 in product((0,1),repeat=2):
                T=tables(eq,name,d0,d1,ks)
                if T is None:continue
                length,cr,C,E,cap,_=T
                if length<n or any(a>b for a,b in zip(mu,cr)):continue
                if any(min(n,z)+k<4*(3-(len(s).bit_length()-1)) for z,s in zip(cap,U)):continue
                if any(top(C[q],n)<I[q] for q in range(1,8)):continue
                ok=True
                for ext in E.values():
                    for q in range(1,8):
                        z=max(ext[q]);tab=C[q].copy();tab[z]-=1
                        if z+top(tab,n-1)<I[q]:ok=False;break
                    if not ok:break
                if ok:h[name]+=1
    return h

def main():
    R=[json.loads(s) for s in open(sys.argv[1])];assert len(R)==71 and sum(len(r['width_signatures']) for r in R)==3791
    out=[];before=Counter();after=Counter();changed=Counter();unmatched=Counter();masks=Counter()
    for r in R:
        for s in r['width_signatures']:
            before[s[3]]+=1
            # Bound on the binary span G from the independent local relation sum in
            # the two explicitly proved j=13 edge cases.  In each the unique signature
            # has beta=w=r. No extrapolation to other rows.
        t1=(r['kappa0']==8 and r['j']==13 and tuple(r['r']) in ((6,7,8),(7,7,7)))
        if t1:
            assert r['D']==21 and r['b']==0 and len(r['width_signatures'])==1
        fits=[]
        for s in r['width_signatures']:
            w,b,W,m,L=s;M=m;new=L
            if t1:
                assert w==b==W==r['r'];new=[]
                for eq,names in L:
                    bit=8 if eq else 4
                    h=rankone_options(8,13,tuple(b),tuple(W),eq)
                    allow=[name for name in names if name in h]
                    print('edge',r['r'],'same points',eq,'old:',names,'rank-one models:',dict(h),'keep:',allow)
                    changed['model occurrences removed']+=len(names)-len(allow)
                    if allow:new.append([eq,allow])
                    else:M &= ~bit;masks[bit]+=1
                if new!=L:changed['signatures with stricter model lists']+=1
            if M!=m:changed['signatures losing a mask']+=1
            if M:fits.append([w,b,W,M,new]);after[M]+=1
            else:changed['signatures eliminated']+=1
        if fits:
            r['width_signatures']=fits;r['keilmask']=0
            for s in fits:r['keilmask']|=s[3]
            out.append(r)
        else:changed['rows eliminated']+=1
    print('input masks:',sorted(before.items()),'rows',len(R))
    print('output masks:',sorted(after.items()),'rows',len(out))
    print('changes:',sorted(changed.items()),'bit losses:',sorted(masks.items()))
    with open(sys.argv[2],'w') as f:
        for r in out:print(json.dumps(r,separators=(',',':')),file=f)
if __name__=='__main__':main()
