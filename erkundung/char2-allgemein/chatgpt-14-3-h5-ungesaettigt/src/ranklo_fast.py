import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lengthlo import *
from rest import orbitkey
from extra import patterns,extras_possible

def test(a,k,S,model,stat,limit=250000):
 P,Q,e,B,w,ts,n,C=ckrow(a,0);t=tuple(rank(z)for z in ts);nm,r,D,h,W=model;D=tuple(tuple(z)for z in D);assert n==1 and h==5 and len(S) in (8,9)
 kap=17-len(S);delta=10-kap
 # all group relation cases handled separately; q=14-j, d_prime<=delta.
 # scalar single forbidden, maximal pair clique <=3; if graph empty, at most one slot per column type.
 from scalar import upper
 SS=tuple(keys(e)[j]for j in S);opt=tuple((c,p)for c in range(3)for p in range(1,8));edge=any(upper(P,Q[0],SS,xy)for xy in itertools.combinations_with_replacement(opt,2))
 smax=3 if kap==8 or edge else 1;jmin=14-max(0,smax-delta)
 W7,K=wfdata(e,C,n,S,D,2);mandatory_f=tuple(f for f in range(1,8)if not par(f&P)and not any(par(f&q)for q in Q));UC=exact_UC(0,h,k,W7,K,mandatory_f)
 rb=tuple(rbar(P,Q,e,ts,c)for c in range(3));ls=tuple(labels(P,Q,e,S,c)for c in range(3));G=[options(ls[c],scale(C[c],D,c),h,B[c]-w[c],B[c],k,rb[c],c==2)for c in range(3)]
 if not all(G) or not UC:return 'out'
 E=patterns(P,Q[0],SS,B);assert E
 dim=3*h;mask=(1<<dim)-1;cod=3*h-14+k;G=[tuple((g,image_structure(g,dim,rb[c]))for g in gs)for c,gs in enumerate(G)]
 mandatory=tuple(tuple(v)for v in W);lim=False
 opts=[]
 for j in S:
  l,b,lab=keys(e)[j];p,q=l[:2];v=keytw(e,C,n,j);vx=lift(conv(v,n,D,0,2),2,h);vy=lift(conv(v,n,D,1,2),2,h)
  opts.append(tuple((p,q,lab,tn(p,nu,h)^vx,tn(q,nu,h)^vy)for nu in range(32)))
 for j,comb in enumerate(itertools.product(*G)):
  if j>=limit:stat['graph-limit']+=1;return 'limit'
  gg,parts=zip(*comb)
  if any(x is None for x in parts):continue
  rr0=bas(x&mask for _,_,R,_ in parts for x in R)
  if len(rr0)>14-k:stat['width']+=1;continue
  state=seed(gg,h)
  def V(Z):
   v=info(Z,h,k,B,w,t,rb,delta)
   if v is not None and extras_possible(tuple(tuple((p,x)for p,L in enumerate(v[2][c],1)for x in L)for c in range(3)),h,k,E):return v
   return None
  if V(state)is None:stat['seed']+=1;continue
  # All active keys at once, even before choosing U. Force same D map and label-zero group values.
  AO=tuple(tuple((p,q,lab,x,y)for p,q,lab,x,y in O if V(insert(state,p,q,lab,x,y,h))is not None)for O in opts)
  if not all(AO):stat['no-active']+=1;continue
  ll=kernelimg((coordpart(x,h,2,False),coordpart(x,h,2,True))for x in rr0)
  if len(ll)>6-cod:stat['low']+=1;continue
  ucfit=tuple(U for U in UC if all(not red(x,U)for x in ll) and fit_extensions(U,W7,rr0,h,k) is not None)
  if not ucfit:stat['fit']+=1;continue
  if any(rank(red(x,ll)for x in V0)<cod for V0 in mandatory):stat['defect']+=1;continue
  # fit each possible active pair to the SAME local U (linear, no separate choice per key at this step).
  relevant=[]
  for U in ucfit:
   for O in AO:
    if not any(fit_extensions(U,W7,bas(rr0+(x,y)),h,k)is not None for p,q,lab,x,y in O):break
   else:relevant.append(U)
  if not relevant:stat['no-pair-fit']+=1;continue
  # fast necessary filter only; any survivor remains
  return 'pass'
  for U in relevant:
   sol=fit_extensions(U,W7,rr0,h,k)
   if len(sol[1])>9:lim=True;stat['U-limit']+=1;continue
   Ubig,biglim=enumerate_extensions(U,W7,rr0,h,k,cap=512);lim|=biglim
   for UB in Ubig:
    if any(not any(not red(x,UB)and not red(y,UB)for p,q,lab,x,y in O)for O in AO):stat['U-no-active']+=1;continue
    v,num,st=length_trial(UB,gg,a,0,k,S,h,D,delta,smax,jmin,cap=500);stat['length-nodes']+=num;stat.update({'length-'+x:y for x,y in st.items()})
    if v=='pass':return 'pass'
    if v=='limit':lim=True
 return 'limit' if lim else 'out'

def main(eq,k):
 ct=Counter();stat=Counter();cache={};out=[]
 for l in open(BASE/'input'/f'final-u0-{eq}.jsonl'):
  nm,i,a,R=json.loads(l);P,Q,e,B,w,ts,n,C=ckrow(a,0)
  for row in R:
   b=row[0];kk,S,model=b[:3]
   if kk!=k or len(S) not in (8,9):continue
   if False:continue
   S=tuple(S);key=orbitkey(P,Q,e,B,w,ts,C,k,5,S)
   if key not in cache:
    cache[key]=test(a,k,S,freeze(model),stat)
    print(eq,k,i,S,cache[key],dict(stat),flush=True,file=sys.stderr)
   ct[cache[key]]+=1;out.append((nm,i,k,S,cache[key]))
 print('ranklo-fast',eq,k,dict(ct),'checks',dict(stat),'cache',len(cache))
 with open(BASE/'ref'/f'ranklo-fast-{eq}-{k}.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main(int(sys.argv[1]),int(sys.argv[2]))
