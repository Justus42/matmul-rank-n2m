#!/usr/bin/env python3
"""Forced color moments from ordinary AB relations, with linear algebra only."""
import os,sys,re
from ast import literal_eval
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from exterior_price import *
from spectrum import spectrum

def moments(R):
 W,G,H=profile(R,6,2);m=len(W);n=12*m;mask=(1<<n)-1
 labels=[];products=[]
 for a in range(1,64):
    for r in allowed(a,H,m):
       labels.append(a);products.append(slot(a,r,m)&mask)
 # express all products + targets in actual maximal product basis
 piv={};relations=[]
 for j,x0 in enumerate(products):
    x=x0;f=1<<j
    while x:
        k=x.bit_length()-1
        if k not in piv:piv[k]=(x,f);break
        y,g=piv[k];x^=y;f^=g
    else:relations.append(f)
 T=[target(1<<j,m)for j in range(3*m)]
 reps=[]
 for x in T:
    f=0
    while x:
        k=x.bit_length()-1;assert k in piv
        y,g=piv[k];x^=y;f^=g
    reps.append(f)
 coeff=[0]*3
 forced=[];sizes=[]
 # xi is a functional on ordinary AB; on the entire maximal product span it is
 # well-defined. Identify with values on pivot basis via relations.
 for c in (1,2,3):
    masks=[sum(1<<j for j,a in enumerate(labels)if av(a,c)>>i&1)for i in range(3)]
    # weighted products corresponding to every ordinary relation must be killed
    Z=basis(T+[x for a,x in zip(labels,products)if av(a,c)==0]+[lin(products,f&mm)for f in relations for mm in masks]);zp=pivot(Z)
    Q=basis([reduce(x,zp)for x in products]);
    # all functionals on Q, encoded by a basis of evaluations; using pivot coordinates
    qp={};
    for j,x in enumerate(Q):
        y=x;f=1<<j
        while y:
            k=y.bit_length()-1
            if k not in qp:qp[k]=(y,f);break
            z,g=qp[k];y^=z;f^=g
        assert y
    def ev(x):
        x=reduce(x,zp);f=0
        while x:
            k=x.bit_length()-1;y,g=qp[k];x^=y;f^=g
        return f
    P=[sum(ev(lin(products,f&mm))<<(i*len(Q))for i,mm in enumerate(masks))for f in reps]
    # transpose then pack rows into A ⊗ E
    M=trans(P,3*len(Q));V=basis([sum(M[i*len(Q)+j]<<(i*3*m)for i in range(3))for j in range(len(Q))]);forced.append(V);sizes.append(len(Q))
 return m,forced,sizes

def main():
 H=Counter();examples={};surv=[]
 for line in open('merged-survivors.txt'):
    q=re.match(r'(\w+) (\d+) (\d+) (\[.*?\]) (\[.*?\])',line)
    typ,price,a,us,maps=q.groups();a=int(a);us=literal_eval(us);maps=literal_eval(maps)
    R=maps_rel(maps);m,F,P,FY,PY,L,Z,dy,da=liftdata(R,6,2)
    _,_,_,Hom,Part,_=exterior_data(R);vs=vectors(m,Part)
    _,V,sz=moments(R)
    eta=[]
    for c,v,B in zip((1,2,3),vs,V):
        assert reduce(v,pivot(B))==0
        J=basis([peval(f,m,c)for f in F]);p=pivot(J)
        R0=basis(trans([reduce(peval(x,m,c),p)for x in P],3*m));rp=pivot(R0)
        # maximum of eta lower bounds by total new row directions for subspaces of B
        E=[basis([reduce((b>>(3*m*i))&((1<<(3*m))-1),rp)for b in S for i in range(3)]) for S in [B]]
        # each kernel of projection into J must fit within dim J extra output directions.
        # enumerate subspaces of B only if tiny, test codimension by total row span
        if len(B)<=4:
            S=spaces(len(B),len(B));
            maxdim=max(d for d,Ss in S.items()if any(rank([reduce((lin(B,s)>>(3*m*i))&((1<<(3*m))-1),rp)for s in W for i in range(3)])<=len(J)for W in Ss))
        else:maxdim=len(B)
        eta.append(len(B)-maxdim)
    flat=[b for B in V for b in B]
    j=rank(img_fixed(m,F,P)+flat)
    def emb(x):
        return sum(1<<(3*i)for i in range(x.bit_length())if x>>i&1)
    mask=(1<<(3*m))-1
    CV=[scale(emb(b&mask),1)^scale(emb((b>>(3*m))&mask),2)^scale(emb(b>>(6*m)),4)for b in flat]
    from contract import contract
    def jct(f):return sum(contract(peval(f,m,c),m)<<(9*m*(c-1))for c in (1,2,3))
    p=pivot8([jct(f)for f in F]);jp=len(pivot8([red8(jct(x)^sum(((b>>(3*z))&7)<<(27*m+3*i)for i,b in enumerate(CV)),p)for z,x in enumerate(P)]))
    # Individual moments may miss a further independent quotient even if they fit.
    sp=[spectrum(m,F,P,c)for c in (1,2,3)];rem=[]
    for u in us:
        cap=(9+2*(a+u))//3
        if (u+2)//3+jp>cap:continue
        for T in itertools.product(*sp):
            hs=sum(h for h,e in T);es=sum(e for h,e in T)
            mins=[max(x,len(B)-h)for x,B,(h,e)in zip(eta,V,T)]
            if es+sum(mins)>cap:continue
            if u+max(j,max(h+x for (h,e),x in zip(T,mins)))<=hs+cap-es:
                rem.append(u);break
    k=(tuple(sz),tuple(map(len,V)),tuple(eta),j,jp,tuple(us),tuple(rem));H[k]+=1;examples.setdefault(k,maps)
    if rem:surv.append((typ,price,a,rem,maps))
 print('color moment dimensions and sigma lower bounds', sorted(H.items()))
 print('examples',sorted(examples.items()))
 print('remaining',len(surv),'patterns',sorted(Counter(tuple(x[3])for x in surv).items()))
 with open('color-survivors.txt','w')as f:
    for x in surv:print(*x,file=f)
if __name__=='__main__':main()
