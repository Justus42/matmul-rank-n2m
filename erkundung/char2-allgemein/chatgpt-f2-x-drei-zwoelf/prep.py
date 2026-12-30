import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from glue import *
from localblock import blockdata
def symbolic_basis(vs,n):
 B={}
 for v in vs:
  x=sum(bits(a>>j&1 for a in v)<<(5*j)for j in range(n+1))
  while x:
   i=x.bit_length()-1
   if i in B:x^=B[i]
   else:B[i]=x;break
 return [(x.bit_length()-1)//5 for x in B.values()], [tuple(sum(((x>>(5*j+a))&1)<<j for j in range(n+1))for a in range(5))for x in B.values()]
def prepare():
 for i,z,rows in byform():
  _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7])
  W=[basis(M[P])for P in PTS]
  for ix,(ks,ch) in enumerate(rows):
   for jx,(b,g) in enumerate(ch):
    ok,info=checkclosed(Y,ks,b,g)
    if not ok:continue
    for ts in product(*(range(tm,tt+1)for tm,tt,r,sig in info)):
     L=Linear();YY,VV=actual_occ(L,Y,V,M,ks);n0=L.n;OO=[occurrences(YY,VV,c,ts[c])for c in range(3)]
     opts=[relation_maps(r,sig,g[c])for c,(r,sig,occ)in enumerate(OO)]
     for rels in product(*opts):
      L=Linear();YY,VV=actual_occ(L,Y,V,M,ks);OO=[occurrences(YY,VV,c,ts[c])for c in range(3)];blocks=[blockdata(L,M,YY,VV,c,ts[c],rel,OO[c])for c,rel in enumerate(rels)];mus=[list(r.values())for B,r in blocks];assert L.solve();assert all((x.bit_length()-1)>n0 for x in L.B) and len(L.B)==L.n-n0
      # full model's remaining free coordinates are exactly the shared Y and nu variables.
      chunks=[]
      for p,q,*_ in Y:chunks.extend([rank(M[p or q])]*2)
      for p,q,l in ks:chunks.append(rank(set(M[p])&set(M[q])))
      assert sum(chunks)==n0
      gg=[]
      for c in range(3):
       for P in PTS:
        depths,vecs=symbolic_basis([L.reduced(x)for x in L.F[c][P-1]],n0)
        for k,v in zip(depths,vecs):gg.append((c,P,k,v))
      # actual active right and cross expressions, with all Y common.
      yy=[(p,q,tuple(L.reduced(w)for w in X))for p,q,X in YY];vv=[(p,q,l,tuple(L.reduced(w)for w in X))for p,q,l,X in VV]
      psi=[ten(q,X[2])for p,q,X in yy]
      ec=[xorv(ten(q,X[2]),*(psi[j]for j in range(2)if l>>j&1))for p,q,l,X in vv]
      # active image nonzero in injective case; also actual relation generators.
      relmu=tuple(L.reduced(v)for mu in mus for v in mu)
      jst=basis(set.intersection(*(set(M[P])for P in PTS)))
      # all possible pure and cross additions
      inact=[(p,q,v)for p,q in FR2 for v in set(M[p])&set(M[q])if v]
      fn=f'data/{i}_{ix}_{jx}.txt'
      with open(fn,'w')as f:
       print(i,ix,jx,z[1],n0,len(chunks),len(U),len(gg),len(inact),len(ec),len(relmu),file=f);print(*b,*g,file=f);print(*chunks,file=f)
       print(*[sum(1<<v for v in M[P])for P in PTS],file=f)
       for c,P,d,v in gg:print(c,P,d,*v,file=f)
       for v in relmu:print(*v,file=f)
       for p,q,v in inact:print(p,q,v,file=f)
       for e in ec:print(*e,file=f)
       print(len(S),*S,file=f)
       # Y and active right values as symbolic coefficient images for optional checks.
       for p,q,X in yy:print(p,q,*X[0],*X[1],file=f)
       for p,q,l,X in vv:print(p,q,l,*X[0],*X[1],file=f)
       print(*ts,file=f)
       for c,(B,r) in enumerate(blocks):
        for P in PTS:print(*L.reduced(r.get(P,(0,)*5)),file=f)
        for H in B:
         for v in H:print(*L.reduced(v),file=f)
       # A J-complement adapted to the fixed epsilon plane.
       Eis=inter(jst,(1,2),5);Jb=basis(Eis)
       for v in jst:
        if rem(v,basis(Jb)):Jb=(*Jb,v) # vector list, canonical basis used below
       Jb=tuple(Jb);Cb=[];B0=basis(Jb)
       for v in (1,2,4,8,16):
        if rem(v,B0):Cb.append(v);B0=basis((*B0,v))
       assert len(Jb)+len(Cb)==5
       D=coords((*Jb,*Cb));projJ=lambda x:reduce(xor,(v for j,v in enumerate(Jb)if D[x]>>j&1),0)
       par=[]
       for j,(p,q,x,y) in enumerate(Y):
        c=0 if not p else 1 if not q else 2;P=p or q;Q=next(Q for Q in PTS if cross(P,Q)==j+1)
        for cc in range(3):
         if cc==c:continue
         v=(x,y,x^y)[cc]^tensor(Q,EPS[cc],5)
         a0=(v>>(5*(P.bit_length()-1)))&31
         assert v==tensor(P,a0,5)
         par.append((a0,basis(M[P])))
       Vdict={v[:3]:v for v in V};NK={(p,q,l):N for p,q,l,N in keys(0,z[3])}
       for p,q,l in ks:
        x=Vdict[p,q,l][-2]^tensor(NK[p,q,l],1,5);a0=(x>>(5*(p.bit_length()-1)))&31;assert x==tensor(p,a0,5)
        par.append((a0,basis(set(M[p])&set(M[q]))))
       assert tuple(len(B)for a,B in par)==tuple(chunks)
       print(sum(1<<v for v in span(jst)),sum(1<<v for v in span(Eis)),file=f)
       for a0,B in par:print(*(projJ(a0^reduce(xor,(v for j,v in enumerate(B)if s>>j&1),0))for s in range(1<<len(B))),file=f)
      print(i,ix,jx,z[1],n0,len(gg),file=sys.stdout)
if __name__=='__main__':os.makedirs('data',exist_ok=True);prepare()
