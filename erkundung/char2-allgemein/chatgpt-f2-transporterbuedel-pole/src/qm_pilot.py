"""One-relation k_H=15 survivors: contracted raw quotient meets actual Y support."""
from linear import *
from one_relation import *
import json,sys
def raw(a,b,r):
    return ((a if r&1 else 0))^(((a if r&2 else 0)^(b if r&1 else 0))<<3)^((b if r&2 else 0)<<6)
def sigspaces(sig,u):
    choices={()}
    for v in set(sig):
        choices|={basis((*s,v)) for s in choices if len(s)<u or not red(v,s)}
    return sorted(choices,key=lambda a:(len(a),a))
def main(inp,out):
    hist=Counter();keep=[]
    for x in map(json.loads,open(inp)):
        R,f,g,d=x['R'],x['f'],x['g'],x['d'];B,Z,V=base(R)
        X=[];sig=[];ind=[]
        for j,t in enumerate(Om):
            v=loc(V,f,g,d,*t)
            if v is not None:X.append(red(prod(t[0],t[1],*v),B));sig.append(raw(*t));ind.append(j)
        for u in (1,2):
            # j(L)=3, D=3; h=Q(y), rank of active Y outer points = 3-u.
            for Lp in subspaces(2):
              for Lq in subspaces(2):
                if bool(Lp)+bool(Lq)!=3-u:continue
                Yp=[];Yr=[];good=True
                for a,L,r in ((p,Lp,1),(q,Lq,2)):
                    if not L:continue
                    v=locY(V,f,g,d,a)
                    if v is None:good=False;break
                    for k in L:
                        Yp.append(red(Y(a,k,*v),B));Yr.append(raw(a if k&1 else 0,a if k&2 else 0,r))
                if not good:continue
                YP=basis(Yp);YR=basis(Yr);Xp=[red(v,YP) for v in X];Zp=basis(red(z,YP) for z in Z[d]);sigs=[red(w,YR) for w in sig]
                for U in sigspaces(sigs,u):
                    hist[u,"tested"]+=1
                    ii=[j for j,s in enumerate(sigs) if not red(s,U)]
                    P=basis(Xp[j] for j in ii)
                    if all(not red(t,P) for t in Zp):
                        hist[u,"keep"]+=1;keep.append(dict(**x,u=u,Lp=Lp,Lq=Lq,U=U,active=[ind[j] for j in ii]))
    print("counts",sorted(hist.items()),"keep",len(keep))
    with open(out,'w') as F:
        for x in keep:F.write(json.dumps(x,separators=(',',':'),sort_keys=True)+'\n')
if __name__=="__main__":main(*sys.argv[1:])
