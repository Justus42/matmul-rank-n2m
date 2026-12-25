import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from globaltest import *
# h=5,k=0; raw image is isomorphic to X.
# state pure groups, representatives, right hull, normal span. Work on one exact candidate.

def vals(B):
 s=[0]
 for b in B:s += [v^b for v in s]
 return s

def try_model(a,s,G,W,nodecap=200000,inactive=True):
 h=5;tw=2;k=0;ga=(1,2,3);gb=(0,0,0);nodes=0;reject=collections.Counter();best=0
 # actual pure spaces and label graphs at each (c,p), using right vectors (15 bits)
 P0=[list(g[0]) for g in G]
 L0=[[{} for _ in range(7)]for c in range(3)]
 for c,g in enumerate(G):
  for p,v,t in g[3]:
   if t and t not in L0[c][p-1]:L0[c][p-1][t]=v
 # lower graph data already spans relation classes; canonical per point may be inconsistent up to pure,
 # differences included in pure via all linear relations.
 # complete label maps on point using chosen reps; test all differences as pure at start
 def insert(P,L,c,p,t,v):
  B=P[c][p-1];D=L[c][p-1]
  if t==0:
   B=basis((*B,v));P[c][p-1]=B;return
  if t in D:
   P[c][p-1]=basis((*B,v^D[t]));return
  if len(D)==2:
   # not possible, because after third key we store all label combos
   raise AssertionError('missing completion')
  if len(D)==1:
   t0,v0=next(iter(D.items()));D[t^t0]=v^v0
  D[t]=v
 # normalize initial L by consistent span and add discrepancies
 P=[list(g)for g in P0];L=[[{}for _ in range(7)]for c in range(3)]
 for c,Gc in enumerate(G):
  for p,v,t in Gc[3]:insert(P,L,c,p,t,v)
 # graph right values include all forced initial rights. W fixed.
 R0=basis(v for g in G for _,v,_ in g[3]);N0=()
 # global invariants: pure point groups must have dims independent across all colors; each color right surplus small;
 # native right quotient consistency on all observed reps; actual right hull dim<=14 and defect must extend.
 rb=[rbar_table(a[0],a[1],a[5][c])for c in range(3)]
 def valid(P,L,R):
  pureT=[]
  for c in range(3):
   pd=sum(map(len,P[c]));rd=rank(v for B in P[c]for v in B)
   if pd>a[3][c] or pd-rd>a[3][c]-a[4][c] or rd>a[4][c]:return 'local'
   # rbar of any actual observed right must define a linear map zero on pure right spaces.
   rv=[v for B in P[c]for v in B]
   augmented=rv+[v|(rb[c][p][t]<<15)for p in range(7)for t,v in L[c][p].items()]
   if rank(augmented)>rank(v&32767 for v in augmented):return 'quotient'
   pureT.extend(tn(p+1,v,15)for p in range(7)for v in P[c][p])
  if rank(pureT)<len(pureT):return 'pure'
  if len(R)>14:return 'right'
  lowtw=kernelimg((part(x,5,2,False),part(x,5,2,True))for x in R)
  if len(lowtw)>5 or any(rank(reducev(x,lowtw)for x in b)<1 for b in W):return 'defect'
  return None
 why=valid(P,L,R0)
 if why:return 'OUT',nodes,0,{why:1}
 # Each chosen active key contributes unique Ω; candidates ν and raw right values.
 kinfo=[]
 for j in s:
  l,ts=KEYS[j];twist=three_twists(a[0],a[1],a[7],a[8],a[9],j,ga,gb,5)
  kinfo.append((j,l,ts,twist,pointnorm(l[0],l[1])))
 # choose most constrained key dynamically: an existing label representative forces pure correction.
 # normalize constants by choosing an ordered independent basis only when no prior lower graph has const support outside it.
 # for near-all equal P, all observed initial constants zero; otherwise no normalization.
 def constspan(R):return basis((v>>(5*j+2))&7 for v in R for j in range(3))
 # check cut dimensions on forced graph, at most 5 at every step (for performance only at leaves).
 def cutcheck(P,L,R):
  Ds=[]
  for c in range(3):
   Ds.append(basis([tn(p+1,v,15)for p in range(7)for v in P[c][p]]+[tn(p+1,v,15)|(t<<45)for p in range(7)for t,v in L[c][p].items()]))
  cuts={basis(v for c in range(3)for p in range(7)for v in P[c][p]),basis(R)}
  for c in range(3):
   cuts.add(basis(v for B in P[c]for v in B));cuts.add(basis(v for p in range(7)for v in L[c][p].values()))
  rights={v for c in range(3)for p in range(7)for v in list(P[c][p])+list(L[c][p].values()) if v}
  if len(rights)<=25:cuts.update(basis((x,y))for x,y in itertools.combinations(sorted(rights),2))
  cuts.update((x,)for x in rights)
  for cut in cuts:
   if len(cut)<14 and cutdim(Ds,cut,5)>fbound(len(cut)):return False
  return True
 # Choose the missing inactive products in one common pure model, rather than counting masks.
 def inactive_lift(P,L,R,N,chosen):
  nonlocal nodes
  need=17-len(s)
  raw=[]
  pd=[sum(map(len,B))for B in P];rd=[rank(x for B in C for x in B)for C in P]
  for p,q in itertools.permutations(range(1,8),2):
   for nu in range(1,32):
    xx=(tn(p,nu,5),tn(q,nu,5),tn(p^q,nu,5))
    if any(pd[c]==a[3][c] and reducev(x,P[c][pp-1])for c,pp,x in zip(range(3),(p,q,p^q),xx)):continue
    raw.append((p,q,nu,xx,tn(pointnorm(p,q),nu,5),tn(p,xx[1],15)))
  def upd(P,L,R,cand):
   p,q,nu,xx,nv,cross=cand;PP=[list(B)for B in P]
   for c,p0,x in zip(range(3),(p,q,p^q),xx):PP[c][p0-1]=basis((*PP[c][p0-1],x))
   RR=basis((*R,*xx));why=valid(PP,L,RR)
   return None if why else (PP,RR)
  # candidate closure depends on current pure space; discarded once, never allowed later (all tests monotone).
  avail=[]
  for cand in raw:
   if upd(P,L,R,cand) is not None:avail.append(cand)
  def go(P,R,N,cr,avail,path):
   nonlocal nodes
   nodes+=1
   if nodes>nodecap:return 'LIMIT'
   rem=need-len(path)
   PT=basis(tn(p+1,x,15)for c in range(3)for p in range(7)for x in P[c][p]);C=basis((*PT,*cr))
   if len(C)!=len(PT)+len(cr):reject['K4']+=1;return 'OUT'
   if not rem:
    if len(N)<15:reject['normalfinal']+=1;return 'OUT'
    if not cutcheck(P,L,R):reject['cutfinal']+=1;return 'OUT'
    return ('PASS',chosen,tuple(tuple(tuple(B)for B in CC)for CC in P),R,N,path)
   if len(avail)<rem or rank((*N,*(v[4]for v in avail)))<15 or rank((*C,*(v[5]for v in avail)))<len(C)+rem:
    reject['inactiveupper']+=1;return 'OUT'
   for j,cand in enumerate(avail):
    if not reducev(cand[5],C):continue
    up=upd(P,L,R,cand)
    if up is None:continue
    PP,RR=up;nN=basis((*N,cand[4]));ncr=(*cr,cand[5]);CC=basis((*ncr,*(tn(p+1,v,15)for c in range(3)for p in range(7)for v in PP[c][p])))
    if len(CC)!=sum(len(B)for C0 in PP for B in C0)+len(ncr):reject['K4']+=1;continue
    if len(nN)+rem-1<15:continue
    # re-filter exact common pure endpoint budget for remaining choices
    aa=[v for v in avail[j+1:] if reducev(v[5],CC) and upd(PP,L,RR,v)is not None]
    result=go(PP,RR,nN,ncr,aa,path+[(cand[0],cand[1],cand[2])])
    if result!='OUT':return result
   return 'OUT'
  return go(P,R,N,(),avail,[])
 # all observed left labels must obey native transversals, and tensors in D have unique label.
 # label uniqueness automatic from wedge via injectivity sigma.
 def dfs(P,L,R,N,rem,chosen):
  nonlocal nodes,best
  nodes+=1;best=max(best,len(chosen))
  if nodes>nodecap:return 'LIMIT'
  if len(N)+len(rem)<len(s)-2:reject['normal']+=1;return 'OUT'
  if not rem:
   if not cutcheck(P,L,R):reject['cut']+=1;return 'OUT'
   return inactive_lift(P,L,R,N,chosen) if inactive else ('PASS',chosen,tuple(tuple(tuple(B)for B in C)for C in P),R,N)
  # select key maximizing existing label slots and pure constraints.
  idx=max(range(len(rem)),key=lambda i:(sum((t in L[c][p-1] or t==0)for c,(p,t)in enumerate(zip(rem[i][1],rem[i][2]))),sum(len(P[c][p-1])for c,p in enumerate(rem[i][1])),-rem[i][0]))
  j,l,ts,twist,norm=rem[idx];rr=rem[:idx]+rem[idx+1:]
  Cspan=constspan(R);Cvals=vals(Cspan)
  # All ν with constant in current span plus one new basis direction (twist part can be zero by shear).
  choices=[(v<<2)|t for v in sorted(Cvals)for t in range(4)]
  if len(Cspan)<3:choices.append(next(v for v in range(1,8)if v not in Cvals)<<2)
  for nu in choices:
   xs=tuple(tn(p,nu,5)^v for p,v in zip(l,twist));assert xs[0]^xs[1]==xs[2]
   if not xs[0]or not xs[1]or not xs[2]:
    # Ω may have a zero component in general; here k=0 and (K4) only inactive. Do NOT exclude zero component for active.
    pass
   nN=basis((*N,tn(norm,nu,5)))
   if len(nN)+len(rr)<len(s)-2:reject['normal']+=1;continue
   pp=[list(B)for B in P];ll=[[dict(D)for D in C]for C in L]
   for c,p,t,v in zip(range(3),l,ts,xs):insert(pp,ll,c,p,t,v)
   rR=basis((*R,*xs));why=valid(pp,ll,rR)
   if why:reject[why]+=1;continue
   v=dfs(pp,ll,rR,nN,rr,chosen+[(j,nu)])
   if v!='OUT':return v
  return 'OUT'
 result=dfs(P,L,R0,N0,tuple(kinfo),[])
 return result,nodes,best,dict(sorted(reject.items()))

def main():
 ms=dict(masks());C=collections.Counter();rows=[]
 # equal P first (only k=0); one representative sample on first call unless --all
 for l in open(BASE/'work'/'global-selections.jsonl'):
  i,rs=json.loads(l);a=ms[i]
  if a[0]!=a[1]:continue
  rem=[]
  for h,name,k,s0,W0 in rs:
   s=tuple(s0);W=tuple(tuple(v)for v in W0);assert h==5 and k==0
   ls=tuple(relation_patterns(a,s,c)for c in range(3));ga=(1,2,3);gb=(0,0,0)
   Gs=[localgraphs(ls[c],coeff(a,ga,gb,c),h,a[3][c]-a[4][c],a[3][c],k,rbar_table(a[0],a[1],a[5][c]),2,c==2)for c in range(3)]
   res=[]
   for G in itertools.product(*Gs):
    v,n,b,rej=try_model(a,s,G,W,nodecap=200000);C[v if isinstance(v,str)else 'PASS']+=1;res.append((v,n,b,rej))
    if v!='OUT':break
   rem.append((s,res));print('row',i,'sel',len(s),'result',res[-1][0]if isinstance(res[-1][0],str)else 'PASS','nodes',res[-1][1:3], 'reject',res[-1][3],flush=True)
  rows.append((i,rem))
  if '--all' not in sys.argv:break
 print(C,flush=True)
 with open(BASE/'work'/'lift-equal.jsonl','w')as f:
  for v in rows:print(json.dumps(v,separators=(',',':')),file=f)
if __name__=='__main__':main()
