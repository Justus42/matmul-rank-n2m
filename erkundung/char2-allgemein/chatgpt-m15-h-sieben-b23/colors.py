from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from coreblocks import *
from itertools import combinations
def pure_colors(F,p,cap):
 L={()}
 for _ in range(len(F)):L|={canonical((*x,w)) for x in L for w in span(F)}
 out=set()
 for A,B,C in product(sorted(L),repeat=3):
  if len(A)+len(B)+len(C)>cap:continue
  if len(A)+len(B)+len(C)<min(cap,3*len(F)):continue
  S=[]
  for (k,h),R in zip(((1,2),(1,3),(2,3)),(A,B,C)):
   for y in R:
    by=lambda a: (y if a&1 else 0)|(y<<8 if a&2 else 0)
    S += [prod8(pa(p,k),by(h)),prod8(pa(p,h),by(k))]
  out.add(canonical(S))
 # only maximal spans matter
 ans=[]
 for S in sorted(out,key=lambda a:(-len(a),a)):
  if any(all(not red(x,basis(T)) for x in S) for T in ans):continue
  ans.append(S)
 return ans
def allmarks(points,u,mode,pure):
 eps=4-u
 def rec(i,left,common,prod,marks):
  if i==7:
   if channelrank(common)>=(2 if u<=2 else 1):yield marks,prod
   return
  for C,V in points[i]:
   if len(C)>left:continue
   B=canonical((*common,*C))
   if len(B)>eps:continue
   yield from rec(i+1,left-len(C),B,prod+V,marks+(C,))
 yield from rec(0,eps,(),(),())
def test(m,mode,P,Q,u,models,limit=300):
 J,H,C,V,W,A= models[m];K=primM(P,Q,C);M=mat_poly(J,K)
 X,F,L=make_core(m);base,points=ymodel(W,P,Q,mode)
 Fp=[canonical(f) for f in F]
 full=[pure_colors(f,p,3*len(f))[0] for p,f in enumerate(Fp,1)]
 options4=[pure_colors(f,p,min(3*len(f),2+len(f))) for p,f in enumerate(Fp,1)]
 options5=[pure_colors(f,p,min(3*len(f),3+len(f))) for p,f in enumerate(Fp,1)]
 assert canonical(v for S in full for v in S)==base
 O=rawO(W,P,Q,mode,M,H,u)
 # First necessary test: omit the u-bound entirely but retain actual xi in output.
 universal=basis(v for B in O for v,s in B)
 Tred=canonical(red(t,universal) for t in T8)
 cache={};cut=0
 def check(Y):
  nonlocal cut
  if Y in cache:return cache[Y]
  if len(cache)>=limit:raise OverflowError
  Q0=basis(red(x,universal) for x in Y)
  if any(red(x,Q0) for x in Tred):s=None
  else:
   tg,Cs=quotient(Y,O);s,n=solve(tg,Cs,u)
  cache[Y]=s
  if s is None:cut+=1
  return s
 try:
  for marks,V0 in allmarks(points,u,mode,base):
   if check(canonical((*base,*V0))) is None:continue
   ep={i for i,C in enumerate(marks) if C}
   extra=4-u-sum(map(len,marks))
   # extra pure exceptional blocks may be anywhere
   free=set(range(7))-ep
   for E0 in combinations(sorted(free),min(extra,len(free))):
    E=ep|set(E0)
    ordinary=sorted(i for i in free-set(E0) if len(Fp[i])==2)
    # at most two points with local loss +1; let any two gain that capacity
    for plus0 in combinations(ordinary,min(2,len(ordinary))):
     plus=set(plus0)
     I=sorted(ordinary,key=lambda i:len(options5[i] if i in plus else options4[i]),reverse=True)
     B=canonical((*V0,*(v for i,S in enumerate(full) if i not in I for v in S)))
     def walk(j,Z,sel):
      YY=canonical((*Z,*(v for i in I[j:] for v in full[i])))
      s=check(YY)
      if s is None:return None
      if j==len(I):return (marks,tuple(E0),plus0,tuple(sel),s)
      i=I[j]
      for S in options5[i] if i in plus else options4[i]:
       ans=walk(j+1,canonical((*Z,*S)),sel+[(i,S)])
       if ans:return ans
     ans=walk(0,B,[])
     if ans:return 'positive',len(cache),cut,ans
 except OverflowError:return 'CAP',len(cache),cut,None
 return 'empty',len(cache),cut,None
if __name__=='__main__':
 models,_=loadgroups()
 R=[json.loads(line) for line in Path('core-block-rest.jsonl').read_text().splitlines()]
 out=[];ctr=Counter()
 for i,a in enumerate(R):
  m=tuple(a['m']);mode,P,Q,u=(a[x] for x in ('mode','P','Q','u'))
  status,n,cut,wit=test(m,mode,P,Q,u,models)
  ctr[m,mode,u,status]+=1
  if status!='empty':out.append(dict(m=m,mode=mode,P=P,Q=Q,u=u,status=status,tests=n,cut=cut,witness=wit))
  print('color',i,m,mode,P,Q,u,status,n,cut,flush=True)
 print('counts',sorted((str(k),v) for k,v in ctr.items()),flush=True)
 Path('core-color-rest.jsonl').write_text(''.join(json.dumps(a,separators=(',',':'))+'\n' for a in out))
