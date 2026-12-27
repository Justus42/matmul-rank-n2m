"""Full common-right-rank 15, two-pole bundle, exact finite joint target test."""
from linear import *
from collections import defaultdict, Counter
import json
p,q=1,2
Om=[(a,q,2) for a in range(1,8) if a!=q]+[(p,b,1) for b in range(1,8) if b!=p]+[(p,q,3)]
S=subspaces(2)
def prod(a,b,x0,x1):
    B=x1|(x0<<16);return sum(B<<(32*i) for i in range(6) if (a|(b<<3))>>i&1)
def Yprod(p,k,x0,x1):return prod(p if k&1 else 0,p if k&2 else 0,x0,x1)
def raw(a,b,r):
    return ((a if r&1 else 0))^(((a if r&2 else 0)^(b if r&1 else 0))<<3)^((b if r&2 else 0)<<6)
def tx(p,x):return pt(p,x,5)
def tr(x):return dot(x,1|1<<6|1<<12)
def z(p,x):return prod(p,0,0,x)^prod(0,p,x,0)
def base():
    Y=[]
    for a in range(1,8):
        for L in ker([a],5):
            for k in (1,2):
                for x0,x1 in ((tx(a,L),0),(0,tx(a,L))):Y.append(Yprod(a,k,x0,x1))
    O=[prod(a,b,tx(a,L),tx(b,L)) for a in range(1,8) for b in range(1,8) if a!=b for L in ker([a,b],5)]
    B=basis(Y+O)
    Z=basis(red(z(a,x),B) for a in (1,2,4) for x in ker([1|1<<6|1<<12],16))
    print("base Y",rk(Y),"O",rk(O),"sum",len(B),"target remainder",len(Z))
    return B,Z

def omega(f,g,a,b,r):
    if r==2:
        L=next(x for x in range(32) if dot(a,x)==0 and dot(q,x)==dot(a,g))
        x0=tx(a,L)^tx(p,f);x1=tx(q,L)^tx(a,g)^(1<<15)
        xi=dot(a,g)<<1
    elif r==1:
        L=next(x for x in range(32) if dot(p,x)==dot(b,f) and dot(b,x)==0)
        x0=tx(b,f)^tx(p,L)^(1<<15);x1=tx(b,L)^tx(q,g)
        xi=dot(b,f)
    else:
        L=next(x for x in range(32) if dot(p,x)==dot(q,f) and dot(q,x)==dot(p,g))
        x0=tx(p,f)^tx(p,L)^tx(q,f)^(1<<15)
        x1=tx(q,g)^tx(p,g)^tx(q,L)^(1<<15)
        xi=dot(q,f)|(dot(p,g)<<1)
    assert not tr(x0) and not tr(x1)
    return (x0,x1,xi)

def yrep(f,g,p_,k):
    if p_==p:return Yprod(p,k,1<<15,tx(q,g))
    else:return Yprod(q,k,tx(p,f),1<<15)

def sigspaces(sig,u):
    choices={()}
    for v in set(sig):
        choices|={basis((*s,v)) for s in choices if len(s)<u or not red(v,s)}
    return sorted(choices,key=lambda a:(len(a),a))

def checkpoly(f,g,A,x0,x1):
    # Independent generic polynomial cross test; y and f/g terms expanded explicitly.
    a,b,r=A
    s0=x0>>15;s1=x1>>15
    for lab in range(5):
        e0=sum(((x0>>(5*i+lab))&1)<<i for i in range(3))
        e1=sum(((x1>>(5*i+lab))&1)<<i for i in range(3))
        P=p if f>>lab&1 else 0;Q=q if g>>lab&1 else 0
        coef=[P*s0,e0^P*s1,e1^Q*s0,Q*s1] # z*(X+c*r)
        c=[0]*5
        for j,x in enumerate(coef):
            c[j]^=cross(a,x);c[j+1]^=cross(b,x)
        assert not any(c)
def run(out):
    B,Z=base()
    hist=Counter();models=[];fghist=Counter()
    for f in range(1,32):
      if f&1:continue
      for g in range(1,32):
        if g&2:continue
        X=[];xi=[]
        for t in Om:
            x0,x1,s=omega(f,g,*t);checkpoly(f,g,t,x0,x1)
            X.append(red(prod(t[0],t[1],x0,x1),B));xi.append(s)
        for nr,u,eps,sy in ((14,1,3,2),(20,2,2,2),(23,3,1,1)):
          for Lp in S:
           for Lq in S:
            sp=bool(Lp)+bool(Lq)
            if sp>eps or sp<sy:continue
            Y=basis([red(yrep(f,g,p,k),B) for k in Lp]+[red(yrep(f,g,q,k),B) for k in Lq])
            ZY=basis(red(z,Y) for z in Z)
            XY=[red(x,Y) for x in X]
            Yraw=basis([raw(p if k&1 else 0,p if k&2 else 0,1) for k in Lp]+[raw(q if k&1 else 0,q if k&2 else 0,2) for k in Lq])
            sig=[red(raw(*t),Yraw)|(s<<9) for t,s in zip(Om,xi)]
            for U in sigspaces(sig,u):
                hist[nr,"tests"]+=1
                inds=[i for i,v in enumerate(sig) if not red(v,U)]
                if not any(xi[i] for i in inds):hist[nr,"zero-xi"]+=1;continue
                O=basis(XY[i] for i in inds)
                if any(red(z,O) for z in ZY):hist[nr,"target"]+=1;continue
                hist[nr,"keep"]+=1;fghist[nr,f,g]+=1
                models.append(dict(nr=nr,f=f,g=g,Lp=Lp,Lq=Lq,U=U,inds=inds))
    print("hist",sorted(hist.items()))
    print("pairs",[(nr,len([x for x in fghist if x[0]==nr])) for nr in (14,20,23)])
    print("total",len(models))
    with open(out,'w') as F:
        for x in models:F.write(json.dumps(x,separators=(',',':'),sort_keys=True)+'\n')
if __name__=="__main__":
    import sys
    run(sys.argv[1])
