from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'src'))
from gf2 import *
from collections import Counter
import json
def rawcount(line):
    head,T,pl=readmodel(line);Bs,c,fi,*pvec=head;pfull=[0]*c+pvec;pp=[sum(((v>>i)&1)<<g for g,v in enumerate(pfull))for i in range(3)]
    def ok(x):return all(not par(x&t)for t in T)
    h=1469598103934665603;n0=n1=0
    for a,b in product(range(1,8),repeat=2):
        if a==b:continue
        N=cross(a,b);z=set()
        for e in range(64):
            x,y=pe(b,e),pe(a,e)
            if e and ok(x) and ok(y):z.add((x,y,0))
            if pl and par(N&(pl.bit_length()-1)):continue
            x=pe(a,pp[2])^pe(b,e);y=pe(a,e^pp[1])^pe(b,pp[0])
            if ok(x) and ok(y):z.add((x,y,1))
        for x,y,c in sorted(z):
            n1+=c;n0+=1-c
            for v in (a,b,x,y,c):h=((h^v)*1099511628211)&((1<<64)-1)
    return n0,n1,h
def direct_signature(path,idx):
    # independent subspace enumeration by full element sets, quotient raw ranks in Python
    it=iter(path.read_text().splitlines())
    while True:
        try:id,rep,f,mul,g,r,t=map(int,next(it).split())
        except StopIteration:raise AssertionError
        P=list(map(int,next(it).split()));tar=list(map(int,next(it).split()));groups={}
        for _ in range(g):
            s,n=map(int,next(it).split());groups[s]=[int(next(it).split()[0])for j in range(n)]
        if id==idx:break
    S={frozenset({0})}
    for v in groups:
        if v:S|={W|{x^v for x in W}for W in S if len(W)<16 and v not in W}
    good=0
    for W in S:
        B=basis(x for s in W for x in groups.get(s,()))
        good+=all(not red(x,B)for x in tar)
    print(path.name,idx,'spaces',len(S),'target',good)
    assert good==0
def count27():
    # independently count normalised ordered form pairs by supports of the two relations.
    E=[2,2,1,2,1,1,0];count=0
    for ranks in product(range(3),repeat=7):
        m=sum(ranks)
        if not 2<=m<=5:continue
        choices=[(0,) if r==0 else (1,2,3) if r==1 else (4,) for r in ranks]
        for choice in product(*choices):
            gg=[];mask=[]
            for r,v in zip(ranks,choice):
                mask.append(((1<<r)-1)<<len(gg));gg.extend([]if r==0 else [v]if r==1 else [1,2])
            a=sum(1<<j for j,v in enumerate(gg)if v&1);b=sum(1<<j for j,v in enumerate(gg)if v&2)
            if not a or not b or a==b:continue
            ways=1
            for r,M,ex in zip(ranks,mask,E):
                n=sum(not(z&~M)for z in (a,b,a^b));loss={0:0,1:1,3:2}[n]
                good=1
                for j in range(loss):good*=max(0,(1<<ex)-(1<<j))
                good*=1<<((r-loss)*ex);ways*=good
            count+=ways
    print('independent P27 pairs',count);assert count==1205670
def check_target_samples():
    from pure import getupper
    a=next(x for x in map(json.loads,(ROOT/'work/cases.jsonl').read_text().splitlines())if x['rep']==3)
    h,T,pl,L,P,P0,E0,W0,S0=getupper(a,a['case'])
    tar=__import__('upper').getmodel(a['model'])[-1]
    for line in (ROOT/'work/p27target.out').read_text().splitlines():
        if not line.startswith('sample '):continue
        d,s,sc,tr,*m=map(int,line.split()[1:]);N=[[]]+[[e for e in range(64)if v>>e&1]for v in m]
        B=basis(square(p,e)for p in range(1,8)for e in N[p]);assert len(B)==25
        Y=[]
        for p in range(1,8):
            for e in N[p]:
                for v in range(3):Y.append(representative(p,v,e));Y.append(tau(square(p,e)))
        YB=basis(Y);assert len(YB)==100
        span=basis(Y+list(P0.values()))
        r=20-len(basis(red(x,span)for x in tar))
        assert tr==r
        print('raw P27 target rank',d,s,sc,tr,r)
def main():
    lines=(ROOT/'input/models.txt').read_text().splitlines();raw=(ROOT/'work/rawkernel.out').read_text().splitlines();assert len(lines)==len(raw)==228
    hist=Counter()
    for a,b in zip(lines,raw):
        assert a.split('| planes')[0].strip()==b.rsplit('|',1)[0].strip()
        n0,n1,h=rawcount(a)
        assert [n0,n1,h]==list(map(int,b.rsplit('|',1)[1].split()))
        hist[n0,n1]+=1
    print('independent raw factors 228',sorted(hist.items()))
    direct_signature(ROOT/'work/fixed.txt',0);direct_signature(ROOT/'work/tight.txt',0);count27();check_target_samples()
if __name__=='__main__':main()
