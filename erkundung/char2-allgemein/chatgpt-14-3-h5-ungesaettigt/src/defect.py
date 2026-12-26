import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rest import *
def coeff(p,v,h):return v>>(h*((p&-p).bit_length()-1))&((1<<h)-1)
def defect(P,h):
 return bas(kernelimg((x, (coeff(p,x,h) if c!=1 else 0)|((coeff(p,x,h) if c!=0 else 0)<<h)) for c,G in enumerate(P)for p,x in G))
# same projected pure spaces, including zero projection; map D_c=(nu,0),(0,nu),(nu,nu).
def accept(P,h,k,delta,surplus):
 R=defect(P,h)
 if len(R)>delta+k:return False
 if surplus>=0 and delta<=1:
  # for rank-nine, the only missing relation is a color-internal relation;
  # for rank-ten, there is no missing relation at all.
  proj=(lambda x:x>>h)if surplus==0 else (lambda x:x&((1<<h)-1))if surplus==1 else (lambda x:(x>>h)^(x&((1<<h)-1)))
  if rank(proj(x)for x in R)>k:return False
 return True

def test(a,k,S,model,delta,stat,limit=120000):
 u=0;P,Q,e,B,w,ts,n,C=ckrow(a,u);t=tuple(rank(z)for z in ts);surplus=next((c for c in range(3)if B[c]>w[c]),-1)
 nm,r,D,h,W=model;D=tuple(tuple(z)for z in D);assert n==1 and h==5
 W7,K=wfdata(e,C,n,S,D,2);mandatory_f=tuple(f for f in range(1,8)if not par(f&P)and not any(par(f&q)for q in Q))
 UC=exact_UC(u,h,k,W7,K,mandatory_f)
 if not UC:return 'out'
 rb=tuple(rbar(P,Q,e,ts,c)for c in range(3));ls=tuple(labels(P,Q,e,S,c)for c in range(3))
 G=[options(ls[c],scale(C[c],D,c),h,B[c]-w[c],B[c],k,rb[c],c==2)for c in range(3)]
 if not all(G):return 'out'
 dim=3*h;mask=(1<<dim)-1;cod=3*h-14+k
 G=[tuple((g,image_structure(g,dim,rb[c]))for g in gs)for c,gs in enumerate(G)]
 mandatory=tuple(tuple(v)for v in W);lim=False
 for j,comb in enumerate(itertools.product(*G)):
  if j>=limit:stat['limit']+=1;return 'limit'
  gg,parts=zip(*comb)
  if any(x is None for x in parts):continue
  pp=tuple(P0 for P0,_,_,_ in parts)
  if not accept(pp,h,k,delta,surplus if len(S)==7 else -1):stat['color-defect']+=1;continue
  pure=[tn(p,v,dim)for P0,_,_,_ in parts for p,v in P0]
  if len(pure)-rank(pure)>3*k:stat['image-direct']+=1;continue
  rr0=bas(x&mask for _,_,R,_ in parts for x in R)
  if len(rr0)>14-k:stat['image-width']+=1;continue
  ll=kernelimg((coordpart(x,h,2,False),coordpart(x,h,2,True))for x in rr0)
  if len(ll)>6-cod:stat['image-low']+=1;continue
  ucfit=tuple(U for U in UC if all(not red(x,U)for x in ll) and fit_extensions(U,W7,rr0,h,k) is not None)
  if not ucfit:stat['common-signature']+=1;continue
  if any(rank(red(x,ll)for x in V)<cod for V in mandatory):stat['image-defect']+=1;continue
  ds=tuple(x[1]for x in parts);cuts={rr0};V=sorted({x&mask for _,_,R,_ in parts for x in R if x&mask});cuts.update((v,)for v in V)
  if len(V)<=20:cuts.update(bas(pair)for pair in itertools.combinations(V,2))
  if any(len(J)+k<14 and cut_general(ds,J,dim,e)>fbound(len(J)+k)for J in cuts):stat['image-cut']+=1;continue
  v=raw_lift(gg,h,B,w,t,e,k,rb,stat,limit=3000)
  if v=='out':continue
  KK=tuple((keys(e)[j][0][0],keys(e)[j][0][1],lift(conv(keytw(e,C,n,j),n,D,0,2),2,h),lift(conv(keytw(e,C,n,j),n,D,1,2),2,h))for j in S)
  YY=tuple((p,c,tuple(lift(x,2,h)for x in V))for p,c,V in pkgvals(a,u,D,2))
  for U in ucfit:
   L,sol=fit_extensions(U,W7,rr0,h,k)
   if len(sol[1])>4:lim=True;continue
   Ubig,biglim=enumerate_extensions(U,W7,rr0,h,k);lim|=biglim
   for UB in Ubig:
    if normal_check(UB,h,k,KK,YY,17,stat):return 'pass'
  if v=='limit':lim=True
 return 'limit' if lim else 'out'

def main(eq):
 stat=Counter();count=Counter();cache={};out=[]
 for l in open(BASE/'input'/f'final-u0-{eq}.jsonl'):
  nm,i,a,R=json.loads(l);P,Q,e,B,w,ts,n,C=ckrow(a,0);res=[]
  for row in R:
   b=row[0];k,S,model=b[:3];kap=17-len(S);deltas=(0,1)if kap==10 else (10-kap,11-kap)if kap==9 else (10-kap,)
   verdict=[]
   for d in deltas:
    key=orbitkey(P,Q,e,B,w,ts,C,k,5,tuple(S)),d
    if key not in cache:
     cache[key]=test(a,k,tuple(S),freeze(model),d,stat)
     print(eq,'orbit',i,k,kap,d,cache[key],flush=True,file=sys.stderr)
    v=cache[key];count[(k,kap,d,v)]+=1
    if v!='out':verdict.append((d,v))
   if verdict:res.append((row,verdict))
  if res:out.append((nm,i,a,res))
  else:count['row-out']+=1
 print('eq',eq,'counts',sorted(count.items(),key=str),'stats',dict(stat),'cache',len(cache),flush=True)
 with open(BASE/'ref'/f'defect-u0-{eq}.jsonl','w')as f:
  for x in out:print(json.dumps(x,separators=(',',':')),file=f)
if __name__=='__main__':main(int(sys.argv[1]))
