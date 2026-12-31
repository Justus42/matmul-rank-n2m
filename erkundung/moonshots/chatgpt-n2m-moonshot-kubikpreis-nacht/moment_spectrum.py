#!/usr/bin/env python3
"""Local exact section spectra with color-moment support quotient."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from all_moments import *
from contract import contract

def moments_eta(B,E0,m,d):
 mask=(1<<(3*m))-1;p=pivot(E0)
 A=[[reduce((b>>(3*m*i))&mask,p)for i in range(3)] for b in B]
 W=basis([x for row in A for x in row]);r=len(W)
 if r<=d:return 0
 if r>7:return 0
 C=[[coords(W,x)for x in row]for row in A];assert all(x is not None for row in C for x in row)
 H=spaces(d,r)[d]
 best=0
 for ss in H:
    pp=pivot(list(ss));L=[sum(reduce(x,pp)<<(r*i)for i,x in enumerate(row))for row in C]
    best=max(best,len(B)-rank(L))
 return len(B)-best

def spec(m,F,P,c,B):
 J=basis([peval(f,m,c)for f in F]);p=pivot(J);R0=basis([reduce(peval(x,m,c),p)for x in P]);assert len(J)<=2
 E0=basis(trans([reduce(peval(x,m,c),p)for x in P],3*m))
 Hlist=[[]]+[[x]for x in span(J)if x]+([J]if len(J)>1 else [])
 E=[moments_eta(B,E0,m,d)for d in range(len(J)+1)]
 mask=(1<<(3*m))-1
 def emb(x):return sum(1<<(3*i)for i in range(x.bit_length())if x>>i&1)
 CV=[scale(emb(b&mask),1)^scale(emb((b>>(3*m))&mask),2)^scale(emb(b>>(6*m)),4)for b in B]
 vct=len(pivot8(CV));out=set()
 for H in Hlist:
    q=pivot(H);Hquo=basis([reduce(j,q)for j in J]);options=[[r^h for h in span(Hquo)]for r in R0]
    for lifts in itertools.product(*options):
        S=H+list(lifts);h=rank([r for v in S for r in arows(v,m)]);e=max((h+1)//2,len(pivot8([contract(v,m)for v in S])))
        eta=max(E[len(H)],len(B)-h)
        out.add((h,e,eta,vct))
 return out,E

def main():
 H=Counter();examples={};surv=[]
 for line in open('color-survivors.txt'):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();a=int(a);us=literal_eval(us);maps=literal_eval(maps)
    R=maps_rel(maps);m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,2);_,V,sz=moments(R)
    flat=[b for B in V for b in B];j=rank(img_fixed(m,F,P)+flat)
    S=[spec(m,F,P,c,B)for c,B in zip((1,2,3),V)];sp=[x[0]for x in S];Es=[x[1]for x in S];rem=[]
    for u in us:
        cap=(9+2*(a+u))//3
        for T in itertools.product(*sp):
            hs=sum(h for h,e,eta,vct in T);ms=sum(max(e+eta,vct)for h,e,eta,vct in T);es=sum(e for h,e,eta,vct in T)
            if ms>cap:continue
            if u+max(j,max(h+eta for h,e,eta,vct in T))<=hs+cap-es:
                rem.append(u);break
    k=(tuple(tuple(x)for x in Es),tuple(us),tuple(rem));H[k]+=1;examples.setdefault(k,maps)
    if rem:surv.append((typ,price,a,rem,maps))
 print('color exact support spectra results',sorted(H.items()))
 print('examples',sorted(examples.items()))
 print('remaining',len(surv),'patterns',sorted(Counter(tuple(x[3])for x in surv).items()))
 with open('moment-survivors.txt','w')as f:
    for x in surv:print(*x,file=f)
if __name__=='__main__':main()
