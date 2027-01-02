from hyperplane import *
import random

def reduce_mod(x,B):
 for b in sorted(B,reverse=True):
  if x>>(b.bit_length()-1)&1:x^=b
 return x

def precompute(P,m):
 # frame triples expressed in original point bases; each record endpoint masks and class column
 F=[]
 for n,fr in FR:
  W=[P[p,c]for c,p in enumerate(fr)];L=sum(W,[]);d=list(map(len,W));rs=[]
  for v in Bker(L):
   masks=[(v>>sum(d[:i]))&((1<<d[i])-1)for i in range(3)];x,y,z=[Blin(b,h)for b,h in zip(W,masks)];assert x^y^z==0
   rs.append((masks,ten(fr[0],y,m)))
  if rs:F.append((fr,rs))
 return F

def restrict(P,F,deletions,m):
 # deletions list (p,c,f) linear constraints on basis coefficients
 D={}
 for p,c,f in deletions:D.setdefault((p,c),[]).append(f)
 P0={k:[Blin(B,h)for h in null(D.get(k,[]),len(B))]for k,B in P.items()}
 # original point spaces guaranteed generated; only original candidates, no saturation newly available
 cols=[ten(p,x,m)for (p,c),B in P0.items()for x in B]
 for fr,rs in F:
  constraints=[sum(((f&masks[c]).bit_count()%2)<<j for j,(masks,_) in enumerate(rs))for c,p in enumerate(fr)for f in D.get((p,c),[])]
  cols.extend(Blin([r[1]for r in rs],h)for h in null(constraints,len(rs)))
 return P0,basis(cols)

def add_candidates(P,B,m,max_width=14):
 # compute def space as exact quotient by old span, choose label and compatible cosets.
 missing=3*m-len(B)
 if missing>7:return None
 for label,old in P.items():
  p,c=label;E=[]
  N=rank(old)
  # for frames with this label, quotient admissible ray space by old W.
  for n,fr in FR:
   if fr[c]!=p:continue
   cs=[i for i in range(3)if i!=c];V=P[fr[cs[0]],cs[0]];W=P[fr[cs[1]],cs[1]]
   # admissible x modulo old is projection of V+W into X/old (representatives via red)
   Z=basis(reduce_mod(v,old)for v in V+W)
   E.append((fr,cs,V,W,Z))
  need=missing-1 # one diagonal add, at most one each of six frame add
  if need>len(E):continue
  cand=set()
  for inds in itertools.combinations(range(len(E)),max(1,need)):
   Z=E[inds[0]][4]
   for i in inds[1:]:Z=spanint(Z,E[i][4],m)
   if len(Z)>max_width: # targeted, not exhaustive in this case
    opts=[1<<i for i in range(len(Z))]+[3<<i for i in range(len(Z)-1)]
   else:opts=range(1,1<<len(Z))
   for v in opts:cand.add(Blin(Z,v))
  for x in sorted(cand):
   cols=[ten(p,x,m)]
   for fr,cs,V,W,Z in E:
    if reduce_mod(x,Z):continue
    q=Bcoords(old+V+W,x);assert q is not None
    a=Blin(old,q&((1<<len(old))-1));b=Blin(V,(q>>len(old))&((1<<len(V))-1));y=Blin(W,q>>(len(old)+len(V)))
    z=[0,0,0];z[c]=x^a;z[cs[0]]=b;z[cs[1]]=y;assert XOR(z)==0
    cols.append(ten(fr[0],z[1],m))
   if rank(B+cols)==3*m:
    P1=dict(P);P1[label]=basis(old+[x]);print('ADD SUCCESS',label,x,'missing',missing,flush=True);return P1
 return None

def run(T,m,tag,tries=20000):
 D=Dspaces(T,m);P=points(D,m);F=precompute(P,m);orig=sum(map(len,D));rng=random.Random(44)
 ks=[k for k,B in P.items()if B];all_del=[(p,c,f)for p,c in ks for f in range(1,1<<len(P[p,c]))];best=999;hist=Counter();seen=set();tests=0
 # rank-one deletion alone exact deficits, choose promising first deletions.
 cheap=[]
 for f in all_del:
  _,B=restrict(P,F,[f],m);v=3*m-len(B);cheap.append((v,f))
 cheap.sort();print(tag,'first min',cheap[:5],'total',len(cheap),flush=True)
 for step in range(tries):
  u=rng.choice(cheap[:max(1,len(cheap)//3)])[1];v=rng.choice(all_del)
  if u==v:continue
  de=tuple(sorted((u,v)))
  if de in seen:continue
  seen.add(de)
  P0,B=restrict(P,F,de,m);loss=3*m-len(B);hist[loss]+=1
  if loss<best:best=loss;print('best loss',step,best,de,flush=True)
  if loss>7:continue
  tests+=1
  rez=add_candidates(P0,B,m)
  if rez:
   r,k,Ds,Ts=satpoints(rez,m);print('full check',r,k,'sumD',sum(map(len,Ds)),flush=True)
   if r==k and sum(map(len,Ds))<orig:
    json.dump({'m':m,'terms':Ts,'D':Ds,'del':de},open('exchange-found.json','w'));print('FOUND',tag, 'r',3*m+sum(map(len,Ds)),flush=True);return True
  if step%1000==0:print('step',step,'repair attempts',tests,'hist',dict(hist),flush=True)
 print('none',tag,'tests',len(seen),'repair',tests,'hist',dict(hist),flush=True)
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];J=json.load(open('k4-actual.json'))
 run(J['terms'],J['m'],'109',4000);run(direct(T,16,T,16),32,'79+79',12000)
