import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import *
def coordpart(x,h,d,tw=True):
 if tw:return sum(((x>>(h*i))&((1<<d)-1))<<(d*i)for i in range(3))
 return sum(((x>>(h*i+d))&((1<<(h-d))-1))<<((h-d)*i)for i in range(3))
def kernelimg(pairs):
 bb={};K=[]
 for a,b in pairs:
  while a:
   i=a.bit_length()-1
   if i in bb:a^=bb[i][0];b^=bb[i][1]
   else:bb[i]=(a,b);break
  if not a:K.append(b)
 return bas(K)
def scale(C,D,c):
 return tuple(tuple(XOR(D[j][c]for j in range(len(D))if v>>j&1)for v in row)for row in C)
def rbar(P,Q,e,ts,c):
 a=ts[c][0];b=ts[c][1]if e[c]==2 else a if e[c]==1 else 0
 return tuple(tuple(next((v for v in range(4)if tn(p,v,2)==tn(P,a if t&1 else 0,2)^tn(Q[c],b if t&2 else 0,2)),None)for t in range(4))for p in range(1,8))
@lru_cache(None)
def graphs(ls,C,h,price,beta,k,rb,tw,normalize):
 R=rr(ls);allowed=[];VV=[]
 for r in R:
  L=[r>>(2*p)&3 for p in range(7)];V=[0]*7
  for j in range(h):
   pat=tuple(sum(((C[t][i]>>j)&1)<<i for i in range(3))for t in L)
   a=AFF.get(pat)
   if a is None:return ()
   for p in range(7):V[p]^=tn(a[p],1<<j,h)
  Z={}
  for nu in range(1<<h):
   vs=tuple(V[p-1]^tn(p,nu,h)for p in range(1,8))
   zp=[p for p in range(1,8)if not L[p-1] and vs[p-1]]
   if len(zp)-rank(p|8 for p in zp)<=price:Z[nu]=vs
  if not Z:return ()
  VV.append(Z);allowed.append(set(Z))
 n3=3*h;full=(1<<n3)-1
 res=set()
 def rec(vals,used):
  j=len(vals).bit_length()-1
  if len(vals)==len(R):
   P=[[]for _ in range(7)];D=[];RV=[]
   for i in range(1,len(vals)):
    r=R[i];V=VV[i][vals[i]]
    for p,x in enumerate(V,1):
     t=r>>(2*(p-1))&3;q=rb[p-1][t]
     assert q is not None
     if x or t:D.append(tn(p,x,n3)|(t<<(3*n3)))
     if x or q:RV.append(x|(q<<n3))
     if x and not t:P[p-1].append(x)
   res.add((tuple(bas(v)for v in P),bas(D),bas(RV)))
   return
  for x in sorted(allowed[1<<j]):
   co=x>>tw
   if normalize and co>=1<<used and (co!=1<<used or used>=h-tw):continue
   ex=[y^x for y in vals]
   if any(y not in allowed[(1<<j)+i]for i,y in enumerate(ex)):continue
   new=vals+ex;P=[[]for _ in range(7)];RV=[]
   for i in range(1,len(new)):
    r=R[i];V=VV[i][new[i]]
    for p,v in enumerate(V,1):
     t=r>>(2*(p-1))&3;q=rb[p-1][t];assert q is not None
     if v and not t:P[p-1].append(v)
     if v or q:RV.append(v|(q<<n3))
   pd=sum(rank(v)for v in P);rd=rank(x for v in P for x in v)
   if pd>beta or pd-rd>price+k:continue
   if rank(RV)-rank(x&full for x in RV)>k:continue
   rec(new,used+int(normalize and co==1<<used))
 rec([0],0)
 return tuple(sorted(res))

def fbound(j):return 0 if j==0 else 2*j-1 if j<=11 else 22 if j==12 else 24 if j==13 else 27
@lru_cache(None)
def cutdim(Ds,cut,h,e):
 B=bas(cut);n=3*h;M=(1<<n)-1;da=0;labs0=[]
 for c,D in enumerate(Ds):
  F=kernelimg((sum(red((x>>(n*j))&M,B)<<(n*j)for j in range(3)),x)for x in D)
  da+=len(F);labs0.extend((v>>(3*n))<<(2*c)for v in F)
 C=bas(sum(t<<(2*c)for c,t in enumerate(labs(1<<b,e)))for b in range(3))
 return da-rank(red(x,C)for x in labs0)
def valid(a,S,k,model,stat,limit=25000):
 P,Q,e,B,w,ts,n,C=ckrow(a,0)
 nm,r,D,h,W=model;D=tuple(tuple(x)for x in D);W=tuple(tuple(x)for x in W);tw=h-(4-r)
 G=[];ls=tuple(labels(P,Q,e,S,c)for c in range(3))
 for c in range(3):
  v=graphs(ls[c],scale(C[c],D,c),h,B[c]-w[c],B[c],k,rbar(P,Q,e,ts,c),tw,c==2)
  if not v:stat['local']+=1;return 'out'
  G.append(v)
 n3=3*h;full=(1<<n3)-1;cod=3*h-14+k
 for count,g in enumerate(itertools.product(*G)):
  if count>=limit:stat['limit']+=1;return 'limit'
  pure=[tn(p,x,n3)for P0,_,_ in g for p,V in enumerate(P0,1)for x in V]
  if len(pure)-rank(pure)>3*k:stat['pure']+=1;continue
  rr0=bas(x&full for _,_,R in g for x in R)
  if len(rr0)>14-k:stat['width']+=1;continue
  ll=kernelimg((coordpart(x,h,tw,False),coordpart(x,h,tw,True))for x in rr0)
  if len(ll)>3*tw-cod:stat['lowrank']+=1;continue
  if any(rank(red(x,ll)for x in V)<cod for V in W):stat['defectjoint']+=1;continue
  Ds=tuple(x[1]for x in g)
  cuts={rr0}
  for _,DD,R in g:
   cuts.add(bas(x&full for x in R))
   cuts.update((x&full,)for x in R if x&full)
  # f_j price on all observed subspaces, incl. pair of forced R vectors.
  V=sorted({x&full for _,_,R in g for x in R if x&full})
  if len(V)<=25:cuts.update(bas((x,y))for x,y in itertools.combinations(V,2))
  if any(len(c)+k<14 and cutdim(Ds,c,h,e)>fbound(len(c)+k)for c in cuts):stat['cut']+=1;continue
  stat['pass']+=1;return 'pass'
 return 'out'
def main():
 stat=Counter();counts=defaultdict(Counter);bc=Counter();cache={}
 with open(BASE/'work'/'common-u0.jsonl','w')as f:
  for line in open(BASE/'work'/'rest-u0.jsonl'):
   name,i,a,R=json.loads(line);ct=counts[name];ct['input']+=1;res=[]
   P,Q,e,B,w,ts,n,C=ckrow(a,0)
   for k,S,m in R:
    S=tuple(S);m=(m[0],m[1],tuple(tuple(x)for x in m[2]),m[3],tuple(tuple(x)for x in m[4]))
    key=(P,Q,e,B,w,ts,n,C,k,tuple(labels(P,Q,e,S,c)for c in range(3)),m)
    if key not in cache:cache[key]=valid(a,S,k,m,stat)
    v=cache[key]
    if v!='out':res.append((k,S,m,v));bc[(name,k,m[3],v)]+=1
   if not res:ct['out']+=1
   else:ct['rest']+=1;ct['branches']+=len(res);print(json.dumps([name,i,a,res],separators=(',',':')),file=f)
   if i%100==0:print('at',name,i,'cache',len(cache),'counts',dict(ct),flush=True,file=sys.stderr)
 print('counts',dict(counts),'cross',stat,'branches',sorted(bc.items()),'cache',len(cache),graphs.cache_info(),flush=True)
if __name__=='__main__':main()
