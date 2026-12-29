from core import *
from pilot import GL
import ast
def rr(B):
    B=list(basis(B))
    for i,x in enumerate(B):
        p=x.bit_length()-1
        for j in range(i):
            if dot(B[j],1<<p):B[j]^=x
    return tuple(B)
def gmap(cols):return tuple(reduce(xor,(x for i,x in enumerate(cols)if p>>i&1),0)for p in range(1<<len(cols)))
# fix two keil normals individually, and two distinguished coefficients pointwise.
GA=[g for g in GL if all((g[p]&3)==(p&3)for p in range(8))]
G4=[gmap((1,2,x,y))for x in range(1,16)for y in range(1,16)if rank((1,2,x,y))==4]
assert len(GA)==4 and len(G4)==96
def canon(z):
    src,k,d,c,p,r,L,*_=z;assert d==4 and c==0
    out=[]
    for g in GA:
        gi=[g.index(x)for x in (1,2,4)]
        for t in G4:
            ti=[t.index(x)for x in (1,2,4,8)]
            cols=[tensor(a,b,4)for a in gi for b in ti]
            LL=rr(sum(dot(v,z)<<i for i,v in enumerate(cols))for z in L)
            out.append((g[p],g[r],LL))
    return min(out)
H={}
for line in open('slot.txt'):
    if not line.startswith("PASS ('new', 1"):continue
    z=ast.literal_eval(line.split(' cap ')[0][5:]);H.setdefault(canon(z),[]).append(z)
print('orbits under explicit subgroup',len(H))
for key,Z in sorted(H.items()):print(key,len(Z),Z[0])
