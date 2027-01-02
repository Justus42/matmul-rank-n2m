from dualpair import *
def triple(T,m,res):
 d,loc,U,cols,K,tau=res;mask=(1<<d)-1
 V={a+1:R for a,R in enumerate(loc)if R}
 n=0
 for a,b,c in combinations(V,3):
  A=V[a];B=V[b];C=V[c];G=A+B+C;ds=(len(A),len(B),len(C));F=fk(G)
  if not F:continue
  # all 3 rho components nonzero; on a joint relation space, two determine the third
  cuts=[0,ds[0],ds[0]+ds[1],sum(ds)]
  def value(z):
   return tuple(xor((G[j]&mask)for j in range(cuts[i],cuts[i+1])if z>>j&1)for i in range(3))
  H=[value(z)for z in F]
  # if there is feasible vector, sum of at most 3 basis vectors works (nonzero restrictions via degree-3 Boolean polynomial)
  if any(not any(h[i]for h in H)for i in range(3)):continue
  n+=1
  for s in range(1,4):
   for ix in combinations(range(len(F)),s):
    v=[xor(H[j][i]for j in ix)for i in range(3)]
    if not all(v):continue
    z=xor(F[j]for j in ix)
    assert xor(G[j]for j in range(len(G))if z>>j&1)==0
    return [(g,(z>>cuts[i])&((1<<ds[i])-1))for i,g in enumerate((a,b,c))],n
 return None,n
if __name__=='__main__':
 for tag in ('normal-circuit.json','dual-shrink.json','weight-counter.json'):
  m,T=load(tag);res=code(T,m);S,n=triple(T,m,res)
  if S:print(tag,'triple',[(a,z)for a,z in S],'examined',n,'shortened',reduction(T,m,res,S),flush=True)
  else:print(tag,'triple none; projected candidates',n,flush=True)
