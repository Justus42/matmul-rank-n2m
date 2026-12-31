import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from card import *
import os
def emit_full(L,M,c,occ,rel):
 r,sig,occ=occ;triv=[];Rmus={}
 for R in PTS:
  d,space,lf=mapforms(r,sig,(R,))
  for z in basis(space):triv.append((R,d,z,lf,L.group(c,R,M)))
 RR=None
 if rel is not None:
  S,z=rel;wd,d,lf=geom(S);mu=[L.group(c,R,M)for R in S]
  L.equate(*(ten(R,v)for R,v in zip(S,mu)));RR=(S,z,wd,d,lf,mu);Rmus=dict(zip(S,mu))
 D={}
 for l,P,right in occ:
  alpha=L.group(c,P,M);pieces=[right,ten(P,alpha)];F=[const(0)for _ in PTS];F[P-1]=alpha
  if l:
   for R,d,z,lf,v in triv:
    if P!=R and lf[P][ev(z,l,d)]:pieces.append(ten(R,v));F[R-1]=xorv(F[R-1],v)
   if RR is not None:
    S,z,wd,d,lf,mu=RR;a=lf[P][ev(z,l,d)];pieces.extend(ten(S[j],v)for j,v in enumerate(mu[:wd])if a>>j&1)
  L.equate(*pieces);D[l,P,right]=tuple(F)
 return D,Rmus
def blockdata(L,z,YY,VV,c,N,rel,occ):
 k,U,K,yc,yp,yr,keys,M=z
 D,Rmus=emit_full(L,M,c,occ,rel)
 allO=[]
 if c!=yc:allO.append((coset(K[c],1),yp,YY[c]))
 allO.extend((coset(K[c],l),(p,q,p^q)[c],x[c])for p,q,l,x in VV)
 C=coords(N)
 trans=next((x for x in allO if x[0] not in C),None)
 def dec(o):
  l,P,x=o
  if l in C:return D[C[l],P,x]
  a,Q,y=trans
  if P!=Q or coset(K[c],l^a) not in C:raise ValueError('transversal')
  if o==trans:return tuple(const(0)for _ in PTS)
  return D[C[coset(K[c],l^a)],P,xorv(x,y)]
 yy=tuple(const(0)for _ in PTS) if c==yc else dec((coset(K[c],1),yp,YY[c]))
 vv=[dec((coset(K[c],l),(p,q,p^q)[c],X[c]))for p,q,l,X in VV]
 ri=next(i for i,(_,_,l,_,_,_) in enumerate(keys) if False) if False else next(i for i,a in enumerate(VV) if a[2]==2 and a[:2]==REF)
 ref=vv[ri]
 yp0=0 if yc==0 else yp;yq0=0 if yc==1 else yp
 qy=yp0 if c==1 else yq0
 qr=VV[ri][0 if c==1 else 1]
 B=[]
 for i,((p,q,l,X),G)in enumerate(zip(VV,vv)):
  if i==ri:continue
  p0=p if c==1 else q
  B.append(tuple(xorv(ten(p0,v),*( [ten(qy,yy[P])]if l&1 else []),*([ten(qr,ref[P])]if l&2 else [])) for P,v in enumerate(G)))
 return B,Rmus
def flatten_basis(vs,n):
 B=basis(sum(sum((a>>j&1)<<i for i,a in enumerate(v))<<(5*j)for j in range(n+1))for v in vs)
 return [tuple(sum(((x>>(5*j+a))&1)<<j for j in range(n+1))for a in range(5))for x in B]
def make(i,z,fname):
 global REF
 k,U,K,yc,yp,yr,keys,M=z
 H=Counter();idx=0
 for n in range(7,len(keys)+1):
  for ks in combinations(keys,n):
   if sum(v[3] for v in ks)!=1:continue
   if any(sum(v[:2]==a[:2]for v in ks)>2 for a in ks):continue
   REF=next(v[:2]for v in ks if v[3])
   H['subset']+=1
   O=[opts(z,ks,c)for c in range(3)]
   for oo in product(*O):
    b,g,t,N,R=zip(*oo)
    if sum(b)!=25:continue
    for rels in product(*R):
     H['map']+=1
     L=Linear();YY,VV=actual_occ(L,z,ks);OO=[occurrences(z,YY,VV,c,N[c])for c in range(3)]
     try:bl=[blockdata(L,z,YY,VV,c,N[c],rels[c],OO[c])for c in range(3)]
     except (ValueError,KeyError) as e:
      H['unsupported']+=1;continue
     if any(g[c] and rels[c] is None for c in range(3)):H['unsupported']+=1;continue
     if not L.solve():H['inconsistent']+=1;continue
     mus=[list(r.values())for B,r in bl]
     if any(sum(not any(L.reduced(v))for v in mu)>k for mu in mus):H['zero']+=1;continue
     ok,reason=checkforced(L,k,g,b)
     if not ok:H[reason]+=1;continue
     if k:H['k1']+=1
     # compress free bits, including any genuinely free relation coefficients.
     # exclude only if forced rank checks have already failed; >63 bits is open.
     free=sorted(set(range(1,L.n+1))-{x.bit_length()-1 for x in L.B})
     # free variables not used by any relevant expression omitted below (optional)
     n0=len(free)
     if n0>63:H['too many bits']+=1;continue
     def conv(v):
      return tuple((a&1)|sum((a>>j&1)<<(s+1)for s,j in enumerate(free))for a in L.reduced(v))
     gg=[]
     for c in range(3):
      for P in PTS:
       for v in flatten_basis([conv(x)for x in L.F[c][P-1]],n0):
        gg.append((c,P,max(v).bit_length()-1,v))
     # reference Y: reconstruct invisible component as sum of visible components.
     Y=list(YY);Y[yc]=xorv(*(v for v in Y if v is not None))
     ri=next(j for j,v in enumerate(ks)if v[3])
     ref=VV[ri];vv=[x for j,x in enumerate(VV)if j!=ri]
     yy=((0 if yc==0 else yp,0 if yc==1 else yp,Y),(ref[0],ref[1],ref[3]))
     psi=[ten(q,X[2])for p,q,X in yy]
     ec=[conv(xorv(ten(q,X[2]),*(psi[j]for j in range(2)if l>>j&1)))for p,q,l,X in vv]
     relmu=[conv(v)for mu in mus for v in mu]
     inact=[(p,q,v)for p in PTS for q in PTS if p!=q for v in sorted(set(M[p])&set(M[q]))if v]
     S=basis(tensor(P,tensor(P,v,5),15)for P in PTS for v in M[P])
     with open(f'{fname}/{i}_{idx}.txt','w')as f:
      print(i,idx,0,k,n0,n0,len(U),len(gg),len(inact),len(ec),len(relmu),file=f);print(*b,*g,file=f);print(*([1]*n0),file=f)
      print(*[sum(1<<v for v in M[P])for P in PTS],file=f)
      for c,P,d,v in gg:print(c,P,d,*v,file=f)
      for v in relmu:print(*v,file=f)
      for p,q,v in inact:print(p,q,v,file=f)
      for e in ec:print(*e,file=f)
      print(len(S),*S,file=f)
      for p,q,X in yy:print(p,q,*conv(X[0]),*conv(X[1]),file=f)
      for p,q,l,X in vv:print(p,q,l,*conv(X[0]),*conv(X[1]),file=f)
      print(*t,file=f)
      for c,(B,r) in enumerate(bl):
       for P in PTS:print(*conv(r.get(P,(0,)*5)),file=f)
       for row in B:
        for v in row:print(*conv(v),file=f)
      print(1,1,file=f)
      for _ in free:print(0,0,file=f)
     H['card']+=1;idx+=1
 return H
if __name__=='__main__':
 H=Counter();fname=sys.argv[1];os.makedirs(fname,exist_ok=True)
 for i,s in enumerate(sorted(set(s.strip()for f in sys.argv[2:]for s in Path(f).read_text().splitlines()if s.startswith('W ')))):
  d,id,z=parse(s);h=make(i,z,fname);H.update(h)
  print(i,d,id,z[0],sorted(h.items()),flush=True)
 print('TOTAL',sorted(H.items()))
