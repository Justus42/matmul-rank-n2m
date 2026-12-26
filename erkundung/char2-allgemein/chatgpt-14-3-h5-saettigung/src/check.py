import os,sys,json,itertools
from collections import Counter,defaultdict
from functools import lru_cache,reduce
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
XOR=lambda it:reduce(int.__xor__,it,0)
def bas(vs):
 b={}
 for x in vs:
  while x:
   i=x.bit_length()-1
   if i in b:x^=b[i]
   else:b[i]=x;break
 return tuple(b[i] for i in sorted(b,reverse=True))
def rank(vs):return len(bas(vs))
def red(x,B):
 for b in B:
  if x>>(b.bit_length()-1)&1:x^=b
 return x
def tn(p,v,d):return sum(v<<(d*i)for i in range(3)if p>>i&1)
def par(x):return x.bit_count()%2
def wedge(p,q):
 return (((p>>1&1)*(q>>2&1)^(p>>2&1)*(q>>1&1))|(((p>>2&1)*(q&1)^(p&1)*(q>>2&1))<<1)|(((p&1)*(q>>1&1)^(p>>1&1)*(q&1))<<2))
def labs(a,e):
 x=a&1;y=a>>1&1;b=a>>2
 return tuple(v^(b if ec==1 else 2*b if ec==2 else 0)for v,ec in zip((x,y,x^y),e))
@lru_cache(None)
def keys(e):
 return tuple(((p,q,p^q),a,labs(a,e))for p,q in itertools.permutations(range(1,8),2)for a in range(1,8)if sum(bool(x)for x in labs(a,e))!=1)
def indices(mask):
 while mask:
  bit=mask&-mask;yield bit.bit_length()-1;mask^=bit
def coord(v,B):
 for m in range(1<<len(B)):
  if XOR(b for j,b in enumerate(B)if m>>j&1)==v:return m
 raise ValueError((v,B))
def normvec(vs):
 B=bas(vs);return tuple(coord(v,B)for v in vs),len(B)
def scalar_normal(n):
 s=n&7;t0=n>>3&7;t1=n>>6;return s,(t0,t1,t0^t1)
def u0data(a):
 Q,b,w,ts,t,name,d1,d2,hmin,hmax,m,cap=a
 g1=int(name!='two');g2=0 if name=='one' else (1 if name in ('equal','two') else 2)
 s=(0,g1,d1);t0=(0,g2,d2)if Q==1 else(g2,0,d2)
 vals,n=normvec(s+t0);s=vals[:3];t0=vals[3:]
 return n, (s,t0), (g1,g2), (Q==1), hmin,hmax
def u1data(a):
 P,Q,e,b,w,ts,t,ss,m,cap=a
 B=bas(ss);n=len(B);s=tuple(sum(((v>>i)&1)<<j for j,v in enumerate(B))for i in range(3))
 t0=tuple(sum(((v>>(3+i))&1)<<j for j,v in enumerate(B))for i in range(3))
 t1=tuple(sum(((v>>(6+i))&1)<<j for j,v in enumerate(B))for i in range(3))
 return n,s,(t0,t1,tuple(x^y for x,y in zip(t0,t1)))
def cmap(s,t):
 return ((0,0,0),s,t,tuple(x^y for x,y in zip(s,t)))
def ckrow(a,u):
 if not u:
  q,b,w,ts,t,*_=a;P=1;Q=(q,q,0);e=(2,2,0);n,(s,tt),_,_,_,_=u0data(a);C=tuple(cmap(s,tt if c!=2 else (0,0,0))for c in range(3))
 else:
  P,Q,e,b,w,ts,t,*_=a;e=tuple(e);Q=tuple(Q);n,s,tt=u1data(a);C=tuple(cmap(s,tt[c])for c in range(3))
 return P,Q,e,tuple(b),tuple(w),tuple(tuple(x)for x in ts),n,C
@lru_cache(None)
def afftable():
 D={}
 for v in itertools.product(range(8),repeat=4):
  a=tuple(v[0]^XOR(v[i+1]for i in range(3)if p>>i&1)for p in range(1,8))
  W=tuple(wedge(p,x)for p,x in enumerate(a,1))
  if not a[0]&1:
   assert W not in D;D[W]=a
 assert len(D)==2048
 return D
AFF=afftable()
@lru_cache(None)
def rr(ls):
 ps=[(p,t)for p in range(7)for t in ls[p]]
 rows=[]
 for m in range(1,1<<len(ps)):
  v=[0]*7
  for j,(p,t) in enumerate(ps):
   if m>>j&1:v[p]^=t
  if not XOR(v):rows.append(sum(t<<(2*p)for p,t in enumerate(v)))
 B=bas(rows)
 return tuple(XOR(b for j,b in enumerate(B)if m>>j&1)for m in range(1<<len(B)))
def labels(P,Q,e,S,c):
 L=[[]for _ in range(7)];L[P-1].append(1)
 if e[c]:L[Q[c]-1].append(e[c])
 for l,a,t in (keys(e)[j]for j in S):
  if t[c]:L[l[c]-1].append(t[c])
 return tuple(bas(x)for x in L)
@lru_cache(None)
def raw_affine(ls,C,n,price):
 # map raw coefficient section to its own n-dimensional span; zero-label bounds are necessary even if projected.
 R=rr(ls);allowed=[]
 for r in R:
  L=[r>>(2*p)&3 for p in range(7)]; v=[0]*7
  for j in range(n):
   pat=tuple(sum(((C[t][i]>>j)&1)<<i for i in range(3))for t in L)
   a=AFF.get(pat)
   if a is None:return False
   for p in range(7):v[p]^=tn(a[p],1<<j,n)
  Z=[]
  for nu in range(1<<n):
   zp=[p for p in range(1,8)if not L[p-1] and v[p-1]^tn(p,nu,n)]
   if len(zp)-rank(p|8 for p in zp)<=price:Z.append(nu)
  if not Z:return False
  allowed.append(set(Z))
 # section linear; require all sums in same linear map
 def rec(ch):
  j=len(ch).bit_length()-1
  if len(ch)==len(R):return True
  for v in sorted(allowed[1<<j]):
   ex=[x^v for x in ch]
   if all(y in allowed[(1<<j)+i]for i,y in enumerate(ex)) and rec(ch+ex):return True
  return False
 return rec([0])
def cross(P,Q,e,ts,u,l,a):
 aa=(a&1,a>>1&1,(a&1)^(a>>1&1));b=a>>2;out=[]
 for c in range(3):
  r=ts[c][0];z=ts[c][1] if e[c]==2 else r if e[c]==1 else 0
  vv=tn(P,r if aa[c]else 0,2)^tn(Q[c],z if b else 0,2)
  v=next((x for x in range(4)if tn(l[c],x,2)==vv),None)
  if v is None:return None
  q=(l[1],l[0],l[1])[c]; qc=(Q[1],Q[0],Q[1])[c]
  y=tn(q,v,2)^tn(P,r if ((a>>1)&1 if c!=1 else a&1)else 0,2)^tn(qc,z if b else 0,2)
  out.append(y*2+(b if u or c==2 else 0))
 return tuple(out)
def selections(a,u,k,minimum_override=None):
 P,Q,e,B,w,ts,n,C=ckrow(a,u)
 K=list(indices(int(a[-2],16)))
 # k=dim ker E; rho <=1 only when k=3 and price positive.
 minimum=(6+u) if minimum_override is None else minimum_override
 if a[-1]<minimum:return
 K0=keys(e);cr=[cross(P,Q,e,ts,u,*K0[i][:2])for i in K];assert all(v is not None for v in cr)
 required=tuple(max(0,17+u+b-3*ww)for b,ww in zip(B,w))
 required_index=next((j for j,i in enumerate(K)if K0[i][0]==Q and K0[i][1]==4),None) if u else None
 if u:assert required_index is not None
 for m in range(1<<len(K)):
  if m.bit_count()<minimum or m.bit_count()>17+u:continue
  if u and not m>>required_index&1:continue
  si=tuple(indices(m));S=tuple(K[j]for j in si)
  groups=defaultdict(list)
  for i in S:groups[K0[i][0]].append(K0[i][1])
  if sum(rank(z)for z in groups.values())!=len(S):continue
  if any(rank(cr[j][c]for j in si)<required[c]for c in range(3)):continue
  yield S
# raw N_b uniquely reconstructed by p wedge N on each coordinate of weighted Keil. 
@lru_cache(None)
def keytw(e,C,n,i):
 l,a,t=keys(e)[i];out=0
 for j in range(n):
  pat=tuple(sum(((C[c][t[c]][v]>>j)&1)<<v for v in range(3))for c in range(3))
  Z=[q for q in range(8)if tuple(wedge(p,q)for p in l)==pat]
  if len(Z)!=1:return None
  out^=tn(Z[0],1<<j,n)
 return out
def conv(x,n,D,c,tw):
 # D contains triples eps*each raw basis vector. 
 return XOR(tn(1<<i,XOR(D[j][c]for j in range(n)if x>>(n*i+j)&1),tw)for i in range(3))
def coefftypes(a):
 n,(s,t),(g1,g2),eq,hmin,hmax=u0data(a)
 if n>hmax-4:return
 # original raw basis used by u0data; recover normalized coordinates of g1,g2.
 Q,b,w,ts,tt,name,d1,d2,*_=a;sv=(0,g1,d1);tv=(0,g2,d2)if Q==1 else(g2,0,d2);bb=bas(sv+tv)
 g1=coord(g1,bb);g2=coord(g2,bb)
 ga=(1,2,3)
 if n==1:yield 'one',1,(ga,),2;return
 assert n==2
 mods=[('indep',2,ga,(4,8,12),4)]
 for c,d in itertools.permutations(range(3),2):
  gb=[0]*3;gb[c]=ga[d];j=next(j for j in range(3)if j!=c);gb[j]=4;gb[3-c-j]=gb[c]^gb[j]
  mods.append((f'{d+1}/{c+1}',1,ga,tuple(gb),3))
 for label,r,x,y,tw in mods:
  D=(x,y)
  if g1 and g2 and g1!=g2:
   if name=='indep' and r!=2 or name!='indep' and r==2:continue
   if name=='prop4':continue # n=2,r=1,disjoint would exceed h=6
   if name not in ('indep','equal','one','two'):
    u,v=map(int,name.split('/'))
    v1=XOR(D[j][u-1]for j in range(2)if g1>>j&1)
    v2=XOR(D[j][v-1]for j in range(2)if g2>>j&1)
    # name u/v => g1=v,g2=u, so g1*u=g2*v; yes 
    if v1!=v2:continue
  yield label,r,D,tw
def cutmodels(a,S,k):
 P,Q,e,B,w,ts,n,C=ckrow(a,0)
 ff=[f for f in range(1,8)if not par(f&P)and not any(par(f&q)for q in Q)]
 T=[keytw(e,C,n,i)for i in S]
 if None in T:return
 for nm,r,D,d in coefftypes(a):
  if d+4-r>a[-3]:continue # hmax index -3
  for h in range(max(a[-4],4+d-r),a[-3]+1):
   tw=h-(4-r);W=[]
   for f in ff:
    Wf=[]
    for i,x in zip(S,T):
     l,_,_=keys(e)[i];inn=[c for c,p in enumerate(l)if not par(f&p)]
     if len(inn)==1:Wf.append(conv(x,n,D,inn[0],tw))
    W.append(bas(Wf))
   cod=3*h-14+k
   if all(len(x)>=cod for x in W):yield nm,r,D,h,tuple(W)
def run(u):
 files=['nonbin-1','nonbin-2']if not u else['uone-nonbin'];data=[]
 for name in files:
  data.extend((name,i,json.loads(l))for i,l in enumerate(open(BASE/'input'/f'{name}.jsonl')))
 counts=defaultdict(Counter);bcounts=defaultdict(Counter)
 out=open(BASE/'work'/f'rest-u{u}.jsonl','w')
 for name,i,a in data:
  tag=name if not u else 'theta'+str(sum(x==2 for x in a[2]))
  P,Q,e,B,w,ts,n,C=ckrow(a,u);ct=counts[tag];ct['input']+=1
  ks=range(3+u);allres=[];didcap=False;didraw=False
  if not u and n>a[-3]-4:
   ct['growth']+=1;continue
  for k in ks:
   for S in selections(a,u,k):
    didcap=True
    if not all(raw_affine(labels(P,Q,e,S,c),C[c],n,B[c]-w[c])for c in range(3)):continue
    didraw=True
    if not u:
     for model in cutmodels(a,S,k):
      allres.append((k,S,model))
    else:allres.append((k,S))
  if not didcap:ct['key']+=1
  elif not didraw:ct['affine']+=1
  elif not allres:ct['cut']+=1
  else:
   ct['rest']+=1;ct['branches']+=len(allres)
   bcounts[tag].update(k for k,*_ in allres)
   print(json.dumps([name,i,a,allres],separators=(',',':')),file=out)
 out.close()
 for k,v in sorted(counts.items()):print(k,dict(v),'k',dict(sorted(bcounts[k].items())),flush=True)
 print('cache',raw_affine.cache_info(),flush=True)
if __name__=='__main__':run(int(sys.argv[1]))
