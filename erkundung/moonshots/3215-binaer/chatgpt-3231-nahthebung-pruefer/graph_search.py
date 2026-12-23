from graph import *
def liftvals(P,Q,R):
 # linear map from all-good graph lifts to seam relation values in C^2
 G=orthbasis(block_eq(R),270);assert len(G)==15
 ar=list(R);K=sum([x[0] for x in R.values()],[]);rel=kernel(K);assert len(rel)==2
 vals=[]
 for g in G:
  # per local generator tau(p) modulo C
  lifted=[]
  for a,(kk,pts) in R.items():
   for x in pts:
    e=sum(dot((g>>(i*30))&((1<<30)-1),x)<<i for i in range(9))
    b=next(b for b in range(4) if qv(prod(a,b,2))==e)
    lifted.append(prod(a,b,2))
  c=[comb(lifted,r) for r in rel]
  bits=coordinates(CS,c)
  vals.append(bits[0]|bits[1]<<3)
 return G,vals
def construct(i,j,k,l,g1,g2):
 # form actual pure products in E=shared first + 15+15 private coords
 terms=[]
 for ix,seed,col,g in [(0,i,j,g1),(1,k,l,g2)]:
  P,Q,R=priv(load(seed),col)
  for a,(ks,pts) in R.items():
   pidx=(a&-a).bit_length()-1
   for x,y in zip(ks,pts):
    e=sum(dot((g>>(n*30))&((1<<30)-1),y)<<n for n in range(9))
    b=next(b for b in range(4) if qv(prod(a,b,2))==e)
    p=comb(P,x);bpriv=(p>>(pidx*30))&((1<<30)-1)
    assert p==prod(a,bpriv,30)
    B=(b&1)|((b>>1)<<31)
    for t in bititer(bpriv):B|=1<<(1+ix*15+(t%15)+(t//15)*31)
    terms.append((a,B))
 # all target slices must lie in span of products. Select basis and determine every output.
 B={};chosen=[]
 for a,b in terms:
  if insert(B,prod(a,b,62),1<<len(chosen)) is None:chosen.append([a,b,0])
 print("constructed rank",len(chosen),flush=True)
 for i,p in enumerate(targets(31)):
  c=0
  while p:
   l=p.bit_length()-1;assert l in B
   v,x=B[l];p^=v;c^=x
  for j in bititer(c):chosen[j][2]^=1<<i
 test(chosen,31);assert len(chosen)<=153
 json.dump(chosen,open('hit153.json','w'));print("HIT 153 Brent passes",flush=True)
if __name__=='__main__':
 allmaps={}
 grands=collections.Counter()
 for i in [0,2,3,4,5]:
  for j in range(16):
   P,Q,R=priv(load(i),j)
   G,vals=liftvals(P,Q,R)
   B={}
   for t,v in enumerate(vals):insert(B,v,1<<t)
   vals2=[v for v,c in B.values()];co=[c for v,c in B.values()]
   images={}
   for m in range(1<<len(vals2)):
    v=comb(vals2,m);g=comb(G,comb(co,m))
    img=tuple(sorted(set([0,v&7,v>>3,(v&7)^(v>>3)])))
    images.setdefault(img,g)
   print(i,j,"rank effect",len(B),"images",list(images),flush=True)
   allmaps[i,j]=images;grands[(len(B),tuple(sorted(map(len,images))))]+=1
   for (k,l),other in allmaps.items():
    for A,g1 in images.items():
     for C,g2 in other.items():
      if len(basis(list(A)+list(C)))==3:
       print("candidate",i,j,k,l,A,C,flush=True)
       construct(i,j,k,l,g1,g2);raise SystemExit
 print("TOTAL",grands,flush=True)
