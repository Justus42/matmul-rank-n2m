from private_neighbors import private_data
from graph import *
P=json.load(open('private-68.json'));P,Q,R=private_data(P)
eq={a:[prod(f,x,30) for f in orthbasis(Ls[a],9) for x in pts] for a,(K,pts) in R.items()}
G0=orthbasis(sum(eq.values(),[]),270)
B0={}
for g in G0:insert(B0,g)
def rs(a,e):
 # fixed linear quotient section: reduce e by L_a basis, derive lift with pure a
 B={}
 for i,v in enumerate(Ls[a]):insert(B,v,1<<i)
 b=0
 for i,(v,c) in sorted(B.items(),reverse=True):
  if e>>i&1:e^=v;b^=c
 return e,prod(a,b,2)
allK=sum([K for K,pts in R.values()],[]);rel=kernel(allK);assert len(rel)==3
def sig(g):
 mm=[];ss=[];types={}
 for a,(K,pts) in R.items():
  local=[]
  for x in pts:
   e=sum(dot((g>>(i*30))&((1<<30)-1),x)<<i for i in range(9))
   m,s=rs(a,e);mm.append(m<<(9*a));ss.append(s);local.append(m)
  bb=tuple(basis(local))
  if bb:types[a]=bb
 l=sum(map(len,types.values()))
 if l>3:return None
 mr=tuple(comb(mm,z) for z in rel);sr=tuple(comb(ss,z) for z in rel)
 # if all-good relation=0, canonical signature after graph shifts
 return tuple(sorted(types.items())),mr,sr
def reconstruction(g,h):
 terms=[];data=[g,h]
 for a,(K,pts) in R.items():
  right=[];err=[]
  idx=(a&-a).bit_length()-1
  for ix,g in enumerate(data):
   for k,x in zip(K,pts):
    e=sum(dot((g>>(i*30))&((1<<30)-1),x)<<i for i in range(9))
    m,s=rs(a,e);b=(s>>(2*idx))&3
    pv=(comb(P,k)>>(idx*30))&((1<<30)-1)
    w=(b&1)|((b>>1)<<31)
    for t in bititer(pv):w|=1<<(1+ix*15+(t%15)+(t//15)*31)
    right.append(w);err.append(m)
  for v in kernel(err):
   w=comb(right,v);assert w;terms.append((a,w))
 B={};chosen=[]
 for a,b in terms:
  if insert(B,prod(a,b,62),1<<len(chosen)) is None:chosen.append([a,b,0])
 print("lift rank",len(chosen),flush=True)
 for i,p in enumerate(targets(31)):
  c=0
  while p:
   l=p.bit_length()-1;assert l in B
   v,x=B[l];p^=v;c^=x
  for j in bititer(c):chosen[j][2]^=1<<i
 test(chosen,31);assert len(chosen)==153
 json.dump(chosen,open('hit153.json','w'));print("HIT 153 Brent passes",flush=True)
seen=set();groups=collections.defaultdict(dict)
for A,dd in [x for k in (2,3) for x in json.load(open(f'new78-{k}.json'))]:
 rows=basis(sum([v for a,v in eq.items() if a not in A],[]))
 G=orthbasis(rows,270)
 B=dict(B0);D=[]
 for g in G:
  if insert(B,g) is None:D.append(g)
 assert len(D)==dd
 for mask in range(1,1<<len(D)):
  g=comb(D,mask)
  # canonical graph mod all-good (not necessary but removes duplicates)
  for i,(v,c) in sorted(B0.items(),reverse=True):
   if g>>i&1:g^=v
  if g in seen:continue
  seen.add(g);S=sig(g)
  if S is None:continue
  ty,mr,sr=S;groups[tuple(a for a,bb in ty)][S]=g
print("candidates",len(seen),"valid",sum(map(len,groups.values())),"groups",len(groups),flush=True)
hs=collections.Counter();best=0
for A,d in groups.items():
 for C,e in groups.items():
  if len(set(A)|set(C))>3:continue
  for (ty,mr,sr),g in d.items():
   for (tz,ms,ss),h in e.items():
    u=dict(ty);v=dict(tz);l=sum(len(basis(list(u.get(a,()))+list(v.get(a,())))) for a in set(u)|set(v))
    if l>3:continue
    r=len(basis(list(mr)+list(ms)))
    if r!=l:continue # projection not full
    m=list(mr)+list(ms);s=list(sr)+list(ss)
    t=len(basis([x|(y<<(9*64)) for x,y in zip(m,s)]))-r
    hs[(l,t)]+=1
    if t>best:best=t;print("best",l,t,A,C,flush=True)
    if t==3:
     print("candidate",g,h,flush=True);reconstruction(g,h);raise SystemExit
print("TOTAL",hs,flush=True)
