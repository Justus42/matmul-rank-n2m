"""Marked relation T and quotient budget, m=15, b=1. All arithmetic binary/integer."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from itertools import permutations,product
from collections import Counter
import json
from fano import FRAMES,members,groups,rank,reduced,COEFF,group_equation,popcount
from typen import enumerate_types,type_names,group_rank,single_universal
PROFILES=[((11,10,8),(9,10,8),'A'),((11,10,8),(9,9,8),'B'),((11,9,9),(9,9,9),'C')]
def make_values(fr,extra=()):
    n=len(fr);g={}
    for i,f in enumerate(fr):
        for c,p in enumerate(f):g.setdefault((p,c),[]).append(i)
    eq=[group_equation(s,c) for (p,c),s in g.items()]
    piv=reduced(eq+list(extra)); free=[i for i in range(2*n) if i not in piv]
    idx={i:j for j,i in enumerate(free)}
    img=[0]*(2*n)
    for h in free:img[h]=1<<idx[h]
    for h, row in piv.items():
        w=row^(1<<h);img[h]=sum(1<<idx[i] for i in free if w>>i&1)
    vals=[(img[2*i],img[2*i+1],img[2*i]^img[2*i+1]) for i in range(n)]
    return len(free),vals
def ten(p,v,j):return sum(v<<(a*j) for a in range(3) if p>>a&1)
def types():
    reps,orbit=enumerate_types();print('types',len(reps),'framesets',len(orbit),flush=True)
    names=type_names(reps);out=[]
    for r in reps:
        U=single_universal(r)
        if not U['injective'] or U['classes']!=popcount(r):continue
        fr0=[FRAMES[i] for i in members(r)]
        for perm in permutations(range(3)):
            fr=sorted(tuple(f[c] for c in perm) for f in fr0)
            pp=tuple(len({f[c] for f in fr}) for c in range(3))
            if pp[0] not in (3,4) or len(fr)>10+pp[0]:continue
            j,vs=make_values(fr)
            rt=tuple(rank([ten(f[c],v[c],j) for f,v in zip(fr,vs)]) for c in range(3))
            wt=tuple(rank([v[c] for v in vs]) for c in range(3))
            end0=rank([ten(f[c],v[c],j) for f,v in zip(fr,vs) for c in range(3)])
            out.append(dict(name=names[r],p=pp,N=len(fr),j0=j,rT0=rt,wT0=wt,end0=end0,fr=fr))
    return out
def bounds(ts,mut=None):
    rows=[];stat=Counter()
    for t in ts:
        N=t['N'];j0=t['j0'];rt=t['rT0'];wt=t['wT0'];p0=t['p'][0]
        for R,W,label in PROFILES:
            stat[label,'type']+=1
            for j in range(N,min(j0,15)+1):
                k=15-j
                kap=-1 if k in (1,2) else 0
                D=j0-j
                cap=tuple(N-g for g in t['p'])
                for a in product(*(range(min(d,D)+1) for d in cap)):
                    if sum(a)>D:continue
                    rT=tuple(cap[c]-a[c] for c in range(3))
                    if any(rT[c]>rt[c] for c in range(3)) or sum(rT)>t['end0']:continue
                    if not N+j-1<=sum(rT)<=2*j-1+kap:continue
                    if any(rT[c]>R[c] for c in range(3)):continue
                    if max(rT[c]-wt[c] for c in range(3))>max(R[c]-W[c] for c in range(3)):continue
                    for wT in product(*(range(max(0,wt[c]-D,rT[c]-(R[c]-W[c])),min(wt[c],rT[c],W[c])+1) for c in range(3))):
                        if any(wT[a]+wT[b]<j for a,b in [(0,1),(0,2),(1,2)]):continue
                        if not all(3*j-rT[c]>=0 and 3*wT[c]-rT[c]>=N for c in range(3)):continue # marked classes independent
                        for defn in (6,7):
                            if N+max(0,defn-p0)>16:continue
                            if R[0]-rT[0]<max(0,defn-p0-1):continue
                            stat[label,'before-relative']+=1
                            if mut!='no-relative' and any(3*k>3*(W[c]-wT[c])+sum(R[d]-rT[d] for d in range(3) if d!=c) for c in range(3)):continue
                            if any(W[a]-wT[a]+W[b]-wT[b]<k for a,b in [(0,1),(0,2),(1,2)]):continue
                            # max rank in each colour of universal W0 quotient; actual rank after intersection with U_T can be smaller
                            rows.append(dict(**t,profile=label,R=R,W=W,j=j,rT=rT,wT=wT,delta=D,defn=defn))
                            stat[label,'after']+=1
    return rows,stat
if __name__=='__main__':
    ts=types();print('oriented candidates',len(ts),flush=True)
    rows,stat=bounds(ts,sys.argv[1] if len(sys.argv)>1 else None)
    for label in ('A','B','C'):
        print(label,dict((k,stat[label,k]) for k in ('type','before-relative','after')))
        print(' BY N,j',sorted(Counter((a['N'],a['j']) for a in rows if a['profile']==label).items()))
        print(' BY name',sorted(Counter(a['name'] for a in rows if a['profile']==label).items())[:30])
    json.dump(rows,open('marked-register.json','w'))
