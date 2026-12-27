"""Outer-plane supported two-channel correction spaces: width-two pole tests."""
from linear import *
from collections import Counter
import json
pts=(1,2,3)
def mat(d,v):
    return lincomb([d&3,d>>2],v)
def trand(d,L,R):
    return lincomb(L,mat(d,R[0]))|(lincomb(L,mat(d,R[1]))<<2)
def reps():
    G=gl(2);seen=set()
    for B in subspaces(4):
        if len(B)!=2 or B in seen:continue
        O={basis(trand(d,L,R) for d in B) for L in G for R in G};seen|=O
        im=rk(v for d in B for v in (d&3,d>>2))
        row=rk((d&1)|((d>>1)&2) for d in B) # recompute rows explicitly
        row=rk(sum(((d>>(2*j+i))&1)<<j for j in range(2)) for d in B for i in range(2))
        if im==row==2:yield B,len(O)
def prod(a,b,x0,x1):
    B=x1|(x0<<2);return sum(B<<(4*i) for i in range(6) if (a|(b<<3))>>i&1)
def raw(a,b,x0,x1):
    def pt2(p,x):return pt(p,x,2)
    return pt2(a,x0)|((pt2(a,x1)^pt2(b,x0))<<6)|(pt2(b,x1)<<12)
Z=[prod(a,0,0,x)^prod(0,a,x,0) for a in (1,2,4) for x in (1,2)]
def allowed(B,sp,a,b,x0,x1):
    p=a or b
    Y=not cross(a,b)
    for i,c in enumerate(pts):
        r=(x0 if c&1 else 0)^(x1 if c&2 else 0)
        l=p if Y else (a if c&1 else 0)^(b if c&2 else 0)
        if any(cross(l,mat(lincomb(B,d),r)) for d in sp[i]):return False
    return True
def types(B,sp):
    O=[];Y=[]
    for a in range(8):
      for b in range(8):
        if not (a|b):continue
        for x0 in range(4):
          for x1 in range(4):
            if (x0|x1) and allowed(B,sp,a,b,x0,x1):
                (O if cross(a,b) else Y).append((a,b,x0,x1))
    return O,Y
def main(out):
    sp=subspaces(2);hist=Counter();keep=[]
    for B,n in reps():
        row=rk([mat(d,1) for d in B])
        # correction plane must attain rank2 evaluation on a generic right vector;
        # check polynomial det of D(s) basis over F2.
        if not any(cross(mat(B[0],x),mat(B[1],x)) for x in pts):
            # over F2, determinant is homogeneous degree2, evaluation on pts injective
            continue
        print("plane",B,"orbit",n,"nonzero ranks",[rk((d&3,d>>2)) for d in span(B) if d])
        for P in product(sp,repeat=3):
            cost=sum(map(len,P))
            if cost not in (2,3) or rk(d for L in P for d in L)!=2:continue
            # inner colors fully symmetric under GL2(F2); choose lex order
            if P!=tuple(sorted(P)):continue
            O,Y=types(B,P)
            U=basis(prod(*t) for t in O+Y)
            miss=rk(red(z,U) for z in Z)
            hist[B,cost,miss]+=1
            if not miss:keep.append(dict(B=B,P=P,cost=cost,O=len(O),Y=len(Y)))
    print("counts",sorted(hist.items()),"keep",len(keep))
    with open(out,'w') as F:
        for x in keep:F.write(json.dumps(x,separators=(',',':'),sort_keys=True)+'\n')
if __name__=="__main__":
    import sys
    main(sys.argv[1])
