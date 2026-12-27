"""Direct local-polynomial checker, independently of affine pole formula.
For fullwidth rank-one/two-pole and representative two-relation models.
Includes false formula and theta-field controls."""
from linear import *
import json
from bundle14 import loc,locY,relation,tx
from one_relation import loc as loc1,locY as locY1
from random import Random
# independent: evaluate polynomial cross condition at 5 distinct GF256 elements;
# degree <=4 for z*(X+c*r), so 5 values suffice, including z=0.
V=(0,1,2,3,4)
def direct(Rs,ds,f,g,a,b):
    # 16-bit each coefficient includes s bit, 32 binary variables.
    constraints=[]
    for z in V:
        eq=[0]*45
        for bit in range(32):
            j=bit%16;i=bit//16
            # e0/e1 in coefficient field
            af=1 if i==0 else z
            rhs=[0]*15
            if j<15:rhs[j]=M[z][af] # z*(X)
            else:
                for lab in range(5):
                    rhs[lab]^=af if f>>lab&1 else 0
                    rhs[5+lab]^=M[M[z][z]][af] if g>>lab&1 else 0
            l=[((a>>k)&1)^(((b>>k)&1)*z) for k in range(3)]
            for lab in range(5):
                x=[rhs[5*i+lab] for i in range(3)]
                c=[M[l[(i+1)%3]][x[(i+2)%3]]^M[l[(i+2)%3]][x[(i+1)%3]] for i in range(3)]
                for k,v in enumerate(c):
                    # expand all 8 field bits, not only a fixed scalar
                    for t in range(8):
                        if v>>t&1:eq.append((1<<bit,8*(3*lab+k)+t))
        # aggregate column constraints (ignore initial zeros)
        E={}
        for rec in eq:
            if rec:
                x,k=rec;E[k]=E.get(k,0)^x
        constraints.extend(E.values())
    for R,d in zip(Rs,ds):
        k=sum(x<<(5*i) for i,x in enumerate(R))|(d<<15)
        constraints += [k,k<<16]
    return ker(constraints,32)
def formula(Rs,ds,f,g,a,b,wrong=False):
    V=[()]+[tuple(lincomb(R,p) for R in Rs) for p in range(1,8)]
    L=[]
    if cross(a,b):
        for l in ker((*V[a],*V[b]),5):L.append(tx(a,l)|(tx(b,l)<<16))
        Om=[(u,2,2) for u in range(1,8) if u!=2]+[(1,u,1) for u in range(1,8) if u!=1]+[(1,2,3)]
        for t in Om:
            if t[:2]!=(a,b):continue
            if len(Rs)==2:v=loc(V,f,g,ds[0]|(ds[1]<<1),*t)
            else:v=loc1([0]+[v[0] for v in V[1:]],f,g,ds[0],*t)
            if v is not None:L.append(v[0]|(v[1]<<16))
    else:
        p=a or b
        for l in ker(V[p],5):
            for i in (0,1):L.append(tx(p,l)<<(16*i))
        if p in (1,2):
            if len(Rs)==2:v=locY(V,f,g,ds[0]|(ds[1]<<1),p)
            else:v=locY1([0]+[v[0] for v in V[1:]],f,g,ds[0],p)
            if v is not None:L.append(v[0]|(v[1]<<16))
    if wrong and len(L)>0:L.pop()
    return basis(L)
def main(inp,one):
    # all rank1- and rank3-one-relation representatives whose universal span survives,
    # and one generic rank3 sample from each two-relation pure-capacity representative.
    models=[]
    for x in map(json.loads,open(one)):models.append(([x['R']],[x['d']],x['f'],x['g']))
    seen=set()
    for line in open(inp):
        i,B,*v=map(int,line.split());R=v[:3];S=v[3:6];f,g=v[6:]
        if i in seen:continue
        for d in range(4):
            ok,spec,deg=relation(R,S,f,g,d)
            if ok:
                seen.add(i);models.append(([R,S],[d&1,d>>1],f,g));break
    models += [([[1,2,4]],[0],2,1),([[1,2,4]],[0],4,4)]
    n=0;bad=False
    for R,d,f,g in models:
        for a,b in product(range(8),repeat=2):
            if not (a|b):continue
            A=basis(direct(R,d,f,g,a,b));B=formula(R,d,f,g,a,b)
            assert A==B,(R,d,f,g,a,b,A,B)
            if not bad and A:
                assert formula(R,d,f,g,a,b,True)!=A;bad=True
            n+=1
    print("independent evaluated local kernels",len(models),n,"wrong missing basis detected",bad)
if __name__=="__main__":
    import sys
    main(*sys.argv[1:])
