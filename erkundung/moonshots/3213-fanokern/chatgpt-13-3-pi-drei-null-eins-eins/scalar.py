from itertools import product
from pathlib import Path
import json
from collections import Counter
P=Path(__file__).resolve().parent
models=[json.loads(l) for l in (P/'models.jsonl').read_text().splitlines()]
def span(xs):
 a=[0]
 for x in xs:
  if x not in a:a += [y^x for y in a]
 return set(a)
def basis(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return b
def red(x,b):
 for k,v in sorted(b.items(),reverse=True):
  if x>>k&1:x^=v
 return x
def w(a,b):
 return (((a>>1&1)*(b>>2&1))^((a>>2&1)*(b>>1&1)))|((((a>>2&1)*(b&1))^((a&1)*(b>>2&1)))<<1)|((((a&1)*(b>>1&1))^((a>>1&1)*(b&1)))<<2)
def keb(p,v):return w(p,v&7)|(w(p,v>>3)<<3)
def eps(c,s):return (s,s<<3,s^(s<<3))[c]
def tensor(p,q,x,y):return (p if x else 0)|((q if x else 0)<<3)|((p if y else 0)<<6)|((q if y else 0)<<9)
def pi(p,q,x,y):return (p if x else 0)|((q if y else 0)<<3)|((p^q if x^y else 0)<<6)
C=Counter();survs={}; scalar_only={}; missingbud={}; budgets={}; configs=set(); import itertools
import sys
sys.path.insert(0,str(P))
from visible_config import visible
for ln,l in enumerate(open(P/'first.txt')):
 if not l.startswith('witness '):continue
 a=l.split();i=int(a[1]);d=int(a[2]);ZB=list(map(int,a[4:4+d]));Z=span(ZB)
 v=models[i];B,W,m,M,cap,*_=v;s=v[8][1]&7;t=v[8][1]>>3
 P0=1;Q=2
 # delta1 -> (p,0), delta2 -> (0,p), delta3 -> (p,p)
 A=[set(range(1,8))]+[{p for p in range(1,8) if (p if delta&1 else 0)^(p<<3 if delta&2 else 0) in Z} for delta in (1,2,3)]
 J=span((p if delta&1 else 0)^(p<<3 if delta&2 else 0) for delta in range(1,4) if len(A[delta])>=3 for p in A[delta])
 assert len(J)*2==len(Z)
 chi=lambda z:int(z not in J)
 purepts={p for p in range(1,8) if any(keb(p,z)==0 and chi(z) for z in Z)}
 assert len(purepts)==1
 U=next(iter(purepts))
 keys=[]
 for p,q,k in product(range(1,8),range(1,8),range(1,8)):
  if p==q:continue
  ac=[k&1,k>>1&1,(k&1)^(k>>1&1)];bc=k>>2
  if not all(M[c][ac[c]^(2*bc if c<2 else 0)]>>R&1 for c,R in enumerate((p,q,p^q))):continue
  poss={(chi(x),chi(y)) for x in Z for y in Z if keb(p,x)==eps(0,(s if ac[0] else 0)^(t if bc else 0)) and keb(q,y)==eps(1,(s if ac[1] else 0)^(t if bc else 0)) and keb(p^q,x^y)==eps(2,s if ac[2] else 0)}
  if poss:assert len(poss)==1;keys.append((p,q,k,*next(iter(poss))))
 # all possible projections of r_c and z_c from slots giving scalar role right values.
 opts=[]
 for c in range(3):
  roles,t0,reps=v[15][c]
  # if role L has chi projection zero for all possible pure rights, force zero.
  # one role may be point carrier, and other sum identities impose linear equations
  poss=set()
  for bits in product(range(2),repeat=sum(L==U for L,r in roles)+t0):
   vv=[];j=0
   for L,r in roles:
    vv.append(bits[j] if L==U else 0);j+=L==U
   vv+=list(bits[j:])
   if any((sum(vv[i] for i in range(len(vv)) if rep>>i&1)%2)!=chi(eps(c,u)) for u,rep in reps):continue
   n1,n2,n=m[3][c]
   r=sum(vv[i] for i,(_,a0) in enumerate(roles) if a0&1)%2
   z=sum(vv[i] for i,(_,a0) in enumerate(roles) if a0&2)%2
   if t0:
    for j in range(t0):
     if n1>>j&1:r^=vv[len(roles)+j]
     if n2>>j&1:z^=vv[len(roles)+j]
   if r not in {chi(vv) for vv in Z if keb(P0,vv)==eps(c,s)}:continue
   if c<2 and z not in {chi(vv) for vv in Z if keb(Q,vv)==eps(c,t)}:continue
   for flag in (0,1):
    if any(vv[:len(roles)]) and not flag:continue
    poss.add((r,z,flag))
  opts.append(poss)
 survive=[]
 for o in product(*map(sorted,opts)):
  R=[x[0] for x in o];zz=[x[1] for x in o];fl=[x[2] for x in o]
  # all projected pure path tensors by color, plus packages and extra Y
  prods=[]
  for c in range(3):
   if not fl[c]:continue
   pqxy=([(U,0,1,1),(U,U,1,0)],[(0,U,1,1),(U,U,0,1)],[(U,0,0,1),(0,U,1,0)])[c]
   prods+=pqxy
  prods += [(P0,P0,R[0],R[1]),(P0,0,R[0],R[0]^R[2]),(0,P0,R[1]^R[2],R[1]),(Q,Q,zz[0],zz[1])]
  good=[];missing=[]; values={}
  for p,q,k,x,y in keys:
   ac=[k&1,k>>1&1,(k&1)^(k>>1&1)];b=k>>2
   if all((L if v0 else 0)^ (P0 if ac[c] and R[c] else 0)^ (Q if c<2 and b and zz[c] else 0) in ([0,U] if fl[c] else [0]) for c,(L,v0) in enumerate([(p,x),(q,y),(p^q,x^y)])):
    good.append((p,q,k));prods.append((p,q,x,y))
    # Missing-color class space is the direct sum of b, A tensor r2,
    # and (A/<L>) tensor W_(L,2) for the pure points. Project the U slot
    # by chi (if nonzero). No inactive contributes to these 4+2 bits.
    a2=ac[2];z=x^y
    rr=(q if a2 else 0)^(P0 if ac[1] else 0)
    pu=q if (p^q)==U and (z^(a2*R[2])) else 0
    if pu & (1<<(U.bit_length()-1)):pu^=U
    missing.append(b | (rr<<1) | (pu<<4)); values[(p,q,k)]=(rr,z^(a2*R[2]))
  cap=sum(len(basis(k for p1,q1,k in good if p1==p and q1==q)) for p,q in set((p,q) for p,q,k in good))
  if cap<7:continue
  S=basis(tensor(*x) for x in prods)
  if any(red((p<<3)|(p<<6),S) for p in (1,2,4)):continue
  scalar_only.setdefault(i,set()).add((tuple(fl),cap))
  if len(basis(missing))<4+2*fl[2]:continue
  survive.append((o,cap,len(S)))
  assert fl[0]==fl[1]==1 and R[2]==1
  # Enumerate selected independent active keys, and missing-colour defect per point.
  # Each point r needs 2 dimensions per new right slot, and only actives at r
  # contribute there; if d_r>0, at least two distinct q mod r directions.
  for kap in (6,7,8,9):
   nn=16-kap
   if nn>cap:continue
   for KK in itertools.combinations(good,nn):
    if any(len(basis(k for p1,q1,k in KK if (p1,q1)==(p,q)))!=sum((p1,q1)==(p,q) for p1,q1,k in KK) for p,q in set((p,q) for p,q,k in KK)):continue
    pt={p:[] for p in range(1,8)}
    for p,q,k in KK:pt[p^q].append((p,q,k))
    ranges=[]
    for p,ls in pt.items():
     qs=[q^(p if (q>>(p.bit_length()-1))&1 else 0) for _,q,_ in ls]
     maxd=min(len(ls)//2, len(ls)-max(Counter(qs).values(),default=0))
     ranges.append(range((1 if p==U and fl[2] else 0),maxd+1))
    for ds0 in itertools.product(*ranges):
     ds=[0]+list(ds0);new=sum(ds);r2=6-new
     if r2<0 or 4+2*new>nn:continue
     # q mod r represented by two basis bits
     off=[0]*8;cur=4
     for p in range(1,8):off[p]=cur;cur+=2*ds[p]
     cand=[]
     for p,q,k in KK:
      r=p^q;rr,z=values[p,q,k];lb=(k>>2)|(rr<<1)
      qb=q^(r if (q>>(r.bit_length()-1))&1 else 0)
      qq=0;jj=0
      for j in range(3):
       if j==r.bit_length()-1:continue
       if qb>>j&1:qq|=1<<jj
       jj+=1
      vals0=[]
      for vec0 in range(1<<ds[r]):
       if r==U and fl[2] and (vec0&1)!=z:continue
       if r==U and not fl[2] and z:continue
       x=lb
       for j in range(ds[r]):
        if vec0>>j&1:x^=qq<<(off[r]+2*j)
       vals0.append(x)
      cand.append(vals0)
     if not all(cand):continue
     if any(len(basis(x))==cur for x in product(*cand)):
      missingbud.setdefault(i,set()).add((kap,r2,tuple(fl)))
      KKK=tuple((p,q,k,*next((x,y) for pp,qq,kk,x,y in keys if (pp,qq,kk)==(p,q,k))) for p,q,k in KK)
      # preserve the actual selected active keys across the three colour tests
      for r0 in range(8):
       if 2*(8-r0)>nn or (fl[0] and r0==8):continue
       if not visible(i,0,KKK,fl[0],U,r0):continue
       for r1 in range(8):
        if 2*(8-r1)>nn or (fl[1] and r1==8):continue
        o1=visible(i,1,KKK,fl[1],U,r1)
        if o1:
         budgets.setdefault(i,set()).add((kap,r0,r1,r2,tuple(fl)))
         for p0,p1 in itertools.product(visible(i,0,KKK,fl[0],U,r0),o1):configs.add((i,kap,r0,r1,r2,tuple(fl),KKK,p0,p1,tuple(ds)))
 C[(i,d,len(survive))]+=1
 survs.setdefault(i,set()).update((tuple(x[2] for x in o),cap) for o,cap,r in survive)
 print(i,d,ZB,'U',U,'opts',list(map(len,opts)),'survive',len(survive),survive[:2])
print('configs',len(configs)); json.dump(sorted(configs),open(P/'configs.json','w'))
rows=[json.loads(l) for l in open(P/'rows.jsonl')]
rest=[]
for row in rows:
 sigs=[]
 for r,B,W,ps in row['width_signatures']:
  ok=[]
  for *perm,i in ps:
   rr=[r[c] for c in perm]
   for fl,cap in survs.get(i,[]):
    if cap>=16-row['kappa0'] and (row['kappa0'],*rr,fl) in budgets.get(i,set()) and all(rr[c]<[8,8,6][c] or not fl[c] for c in range(3)):
     ok.append([*perm,i]);break
  if ok:sigs.append([r,B,W,ok])
 if sigs:rest.append(dict(row,width_signatures=sigs))
print('rest rows',len(rest),'signatures',sum(len(row['width_signatures']) for row in rest),'by kappa',Counter(row['kappa0'] for row in rest))
print('gone',[(row['kappa0'],row['j'],row['r'],row['D']) for row in rows if not any(row['kappa0']==r['kappa0'] and row['j']==r['j'] and row['r']==r['r'] for r in rest)])
json.dump(rest,open(P/'scalarrest.json','w'))


for stage in ("scalar","missing"):
 n=0;ss=0
 for row in rows:
  count=0
  for r,B,W,ps in row["width_signatures"]:
   any0=False
   for *perm,i in ps:
    rr=[r[c] for c in perm]
    for fl,cap in scalar_only.get(i,[]):
     if cap<16-row["kappa0"] or any(rr[c]==[8,8,6][c] and fl[c] for c in range(3)):continue
     if stage=="missing" and (row["kappa0"],rr[2],fl) not in missingbud.get(i,set()):continue
     any0=True;break
    if any0:break
   count+=any0
  n+=bool(count);ss+=count
 print(stage,"rows",n,"signatures",ss)
