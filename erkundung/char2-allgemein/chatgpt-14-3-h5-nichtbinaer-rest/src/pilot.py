import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from length import *
def lengthtest(a,u,k,S,model,stat,limit=3000):
 P,Q,e,B,w,ts,n,C=ckrow(a,u);t=tuple(rank(z)for z in ts)
 if u:
  J,d,h,kind,U,W=model
  if kind!='UC' or d!=2:return 'not-enumerated'
  D=((1,2,3),)
  UC=tuple(tuple(z[0])for z in U)
 else:
  nm,r,D,h,W=model;D=tuple(tuple(z)for z in D)
  UC=()
 assert n==1 and h in (5,6)
 # Rebuild the seven actual error spaces and all weighted correction vectors from actual keys.
 W7,K=wfdata(e,C,n,S,D,2)
 mandatory_f=tuple(f for f in range(1,8)if not par(f&P)and not any(par(f&q)for q in Q))if not u else ()
 UC2=exact_UC(u,h,k,W7,K,mandatory_f)
 if not UC2:stat['exact-seven']+=1;return 'out'
 UC=tuple(V for V in UC2 if not u or V in UC)
 if not UC:stat['exact-seven']+=1;return 'out'
 rb=tuple(rbar(P,Q,e,ts,c)for c in range(3))
 ls=tuple(labels(P,Q,e,S,c)for c in range(3))
 G=[options(ls[c],scale(C[c],D,c),h,B[c]-w[c],B[c],k,rb[c],c==2)for c in range(3)]
 if not all(G):stat['local']+=1;return 'out'
 dim=3*h;mask=(1<<dim)-1;cod=3*h-14+k
 G=[tuple((g,image_structure(g,dim,rb[c]))for g in gs)for c,gs in enumerate(G)]
 mandatory=tuple(tuple(v)for v in W)
 lengthcalls=0
 for j,comb in enumerate(itertools.product(*G)):
  if j>=limit:stat['graph-limit']+=1;return 'limit'
  gg,parts=zip(*comb)
  if any(x is None for x in parts):continue
  pure=[tn(p,v,dim)for P0,_,_,_ in parts for p,v in P0]
  if len(pure)-rank(pure)>3*k:stat['image-direct']+=1;continue
  rr0=bas(x&mask for _,_,R,_ in parts for x in R)
  if len(rr0)>14-k:stat['image-width']+=1;continue
  ll=kernelimg((coordpart(x,h,2,False),coordpart(x,h,2,True))for x in rr0)
  if len(ll)>6-cod:stat['image-low']+=1;continue
  ucfit=tuple(U for U in UC if all(not red(x,U)for x in ll) and fit_extensions(U,W7,rr0,h,k) is not None)
  if not ucfit:stat['common-signature']+=1;continue
  if not u and any(rank(red(x,ll)for x in V)<cod for V in mandatory):stat['image-defect']+=1;continue
  ds=tuple(x[1]for x in parts)
  # Cuts use same raw preimage, plus independent pure-group lower bound not just flattened rank.
  cuts={rr0};V=sorted({x&mask for _,_,R,_ in parts for x in R if x&mask})
  cuts.update((v,)for v in V)
  if len(V)<=20:cuts.update(bas(pair)for pair in itertools.combinations(V,2))
  if any(len(J)+k<14 and cut_general(ds,J,dim,e)>fbound(len(J)+k)for J in cuts):
   stat['image-cut']+=1;continue
  v=raw_lift(gg,h,B,w,t,e,k,rb,stat,limit=3000)
  if v=='out':continue
  # Fit actual U, all seven contractions and actual normal+Brent image conditions.
  # Only test small extension families; larger ones remain LIMIT, never discarded.
  KK=tuple((keys(e)[j][0][0],keys(e)[j][0][1],lift(conv(keytw(e,C,n,j),n,D,0,2),2,h),lift(conv(keytw(e,C,n,j),n,D,1,2),2,h))for j in S)
  YY=tuple((p,c,tuple(lift(x,2,h)for x in V))for p,c,V in pkgvals(a,u,D,2))
  found=False;lim=False
  for U in ucfit:
   L,sol=fit_extensions(U,W7,rr0,h,k)
   if len(sol[1])>4:lim=True;continue
   Ubig,biglim=enumerate_extensions(U,W7,rr0,h,k)
   lim|=biglim
   for UB in Ubig:
    if normal_check(UB,h,k,KK,YY,17+u,stat):
     lengthcalls+=1
     if lengthcalls>4:stat['length-call-limit']+=1;return 'limit'
     v0,num,st0=length_trial(UB,gg,a,u,k,S,h,D,cap=350)
     stat['length-nodes']+=num;stat.update({'length-'+x:y for x,y in st0.items()})
     if v0=='out':stat['length-out']+=1;continue
     if v0=='limit':lim=True;stat['length-limit']+=1;continue
     found=True;break
   if found:break
  if not found and not lim:stat['joint-image']+=1;continue
  if not found:v='limit'
  if v!='out':stat['lift-'+v]+=1;return v
 return 'out'
def freeze(x):return tuple(freeze(v)for v in x)if isinstance(x,(tuple,list))else x

def main(u,eq):
 stat=Counter();count=Counter();cache={};out=[]
 for line in open(BASE/'ref'/f'joint-u{u}-{eq}.jsonl'):
  nm,i,a,R=json.loads(line);P,Q,e,B,w,ts,n,C=ckrow(a,u)
  count['rows']+=1;res=[]
  for b,old,v in R:
   k,S,model=b[:3];S=tuple(S);model=freeze(model)
   key=(P,Q,e,B,w,ts,n,C,k,tuple(labels(P,Q,e,S,c)for c in range(3)),model) if u else orbitkey(P,Q,e,B,w,ts,C,k,model[3],S)
   # pilot only k=0/1 and u=1, or 16 narrow rows in u=0 P!=Q, and fixed equal-point orbit cap
   if k>1 or (not u and not eq and (min(B)>6 or (key not in cache and (v!='pass' or len(cache)>=4)))) or (not u and eq and key not in cache and (v!='pass' or len(cache)>=4)):
    new='not-enumerated'
   elif key in cache:new=cache[key]
   else:
    new=lengthtest(a,u,k,S,model,stat)
    cache[key]=new
   count[new]+=1
   if new!='out':res.append((b,old,v,new))
  if res:out.append((nm,i,a,res))
  else:count['row-out']+=1
 print('pilot',u,eq,'counts',dict(count),'checks',dict(stat),'cache',len(cache),flush=True)
 with open(BASE/'ref'/f'pilot-u{u}-{eq}.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main(int(sys.argv[1]),int(sys.argv[2]))
