from core import *
from collections import Counter
import random
from functools import reduce
from operator import xor
def decompose(W,c,p,m):
    D=null(W[c],3*m)
    return null([reduce(xor,((z>>(m*i))&((1<<m)-1)for i in range(3) if p>>i&1),0)for z in D],m)

def price(B,m,K,evalfun,h):
    E=3*m;BE=basis(v for bc in B for v in bc)
    assert len(BE)==sum(map(len,B))
    allgroups=[];images=[];losses=[];sk=0;dims0=0;isum=0
    for p in range(1,8):
        W=[decompose(B,c,p,m) for c in range(3)]
        V=basis(x for w in W for x in w)
        assert len(V)==sum(map(len,W))
        VV=[basis(evalfun(x) for x in w)for w in W]
        G=basis(x for v in VV for x in v)
        assert all(not rem(x,basis(tensor(p,1<<i,h)for i in range(h)))for x in G)
        bit=(p&-p).bit_length()-1
        images.append(tuple((x>>(bit*h))&((1<<h)-1) for x in G))
        t=len(V)-len(G);ku=sum(len(w)-len(v)for w,v in zip(W,VV));o=sum(map(len,VV))-len(G)
        assert t==ku+o
        losses.append((p,tuple(map(len,W)),tuple(map(len,VV)),t,ku,o))
        dims0+=len(V);sk+=ku;isum+=o
        allgroups.extend(tensor(p,x,m)for x in V)
    assert rank(allgroups)==len(BE)
    rho=dims0-len(BE)
    J=tuple(range(h));common=set(range(1<<h))
    for Q in images:common &= span(Q)
    j=rank(common);AK=[tensor(p,x,m)for p in (1,2,4)for x in K]
    a=len(inter(BE,AK,E));f=sum(len(inter(b,AK,E))for b in B)
    assert a==sum(row[3]for row in losses)+j-rho
    assert a==sk+isum+j-rho
    return (a,f,rho,j,sk,isum,losses,tuple(basis(common)))
def real79():
    m,terms=load('pappus79.json')
    R=full_check(m,terms);assert len(R)==79
    E=3*m;V=basis(path(*t,m)for t in terms)
    B=[tuple(x>>(E*c)for x in inter(V,tuple(1<<(E*c+i)for i in range(E)),3*E))for c in range(3)]
    H=aligned(m,terms);h=len(H)
    K=null([sum(dot(e>>(a*m),1<<j)<<j for j in range(m))for a in range(3)for e in H],m)
    v=price(B,m,K,lambda x:projright(x,H,m),h)
    assert v[:2]==(1,0)
    print('79er',m,len(R),[len(b)for b in B],K,v)
    # independently check all 192 Brent columns using input output factors
    j=json.load(open('pappus79.json')); raw=j.get('summanden',j.get('products',[]))
    # identify layout by schema; full_check independently verifies target inclusion.
    # This file's w is a 3 by m output.
    ww=[sum(int(t['w'][a][b])<<(a*m+b)for a in range(3)for b in range(m))for t in raw]
    checks=0
    for i in range(3):
      for j0 in range(2):
       for j1 in range(2):
        for b in range(m):
         val=reduce(xor,(ww[z]for z,t in enumerate(raw)if int(t['u'][i][j0])*int(t['v'][j1][b])),0)
         assert val==((1<<(i*m+b))if j0==j1 else 0);checks+=1
    print('Brent coefficients',checks,'all equal')
    return v
def toy():
    # m=7, h=2, kernel one-dimensional. Same-point colour collisions pay a.
    G=[(1,1,0,1),(7,3,1,0),(5,2,1,1),(6,2,0,2),(5,3,0,2),(3,2,0,2),(3,3,1,1),(7,3,0,2),(4,1,1,0),(2,3,1,2),(4,2,0,1),(2,1,1,2),(1,1,1,2)]
    B=[basis(tensor(p,tensor(p,n,2)|(e<<6),7)for p,n,e,c in G if c==cc)for cc in range(3)]
    v=price(B,7,(64,),lambda x:x&63,2);print('toy direct colours',v)
    assert v[:2]==(2,0)
    # falsely count only separate per-colour kernel parts: fails.
    assert v[0]!=v[1]
    # independent random pure groups; all accepted direct shapes checked.
    rng=random.Random(243819)
    H=Counter()
    for _ in range(2500):
        m=7;h=2
        groups=[]
        for c in range(3):
            terms=[(rng.randrange(1,8),rng.randrange(1,4),rng.randrange(2))for _ in range(rng.randrange(1,6))]
            groups.append(basis(tensor(p,tensor(p,n,h)|(e<<6),m)for p,n,e in terms))
        if rank(x for b in groups for x in b)!=sum(map(len,groups)):continue
        v=price(groups,m,(64,),lambda x:x&63,2); H[v[0],v[2]]+=1
    print('seeded pure models',sum(H.values()),sorted(H.items()))
if __name__=='__main__':real79();toy()
