#!/usr/bin/env python3
import sys,json,itertools
from pathlib import Path
from collections import Counter
BASE=Path(__file__).resolve().parents[1]
# Independent low-pivot rank, not imported from the main program.
def rk(rows):
 B={}
 for x in rows:
  while x:
   m=x&-x
   if m in B:x^=B[m]
   else:B[m]=x;break
 return len(B)
def span(rows):
 S={0}
 for x in rows:S|={v^x for v in S}
 return S
def T(p,x,d):
 z=0
 for j in range(3):
  if p&(1<<j):z^=x<<(j*d)
 return z
def read(name):return [json.loads(l)for l in open(BASE/'ref'/name)]
def inspect(a):
 m,P,d,nu,k,X,b,w,r,dc=a;n=3*d+k;G=[[]for _ in range(21)];g=[];pairs=[];cross=[]
 for i,(p,q,s) in enumerate(P):
  x,y=X[2*i:2*i+2];assert p^q==s and x and y and x^y
  assert x&((1<<(3*d))-1)==T(p,nu[i],d) and y&((1<<(3*d))-1)==T(q,nu[i],d)
  z=0
  for c,(p,v)in enumerate(zip((p,q,s),(x,y,x^y))):
   j=c*7+p-1;G[j].append(v);z^=v<<(n*j)
  g.append(z);pairs.append(x|(y<<n));cross.append(T(q,x,n))
 # Alternative explicit relation enumeration, 2048 subsets.
 rr=[0]
 for v in g:rr += [x^v for x in rr]
 assert [j for j,x in enumerate(rr)if x==0]==[0,(1<<m)-1]
 bd=tuple(sum(rk(v)for v in G[7*c:7*c+7])for c in range(3));wd=tuple(rk(x for v in G[7*c:7*c+7]for x in v)for c in range(3));assert tuple(b)==bd and tuple(w)==wd
 assert tuple(dc)==tuple(x-y for x,y in zip(bd,wd))==(0,0,0)
 assert rk(X)==r and sum(b)-r==10 and rk(pairs)==10
 pure=[T(j%7+1,x,n)for j,Gj in enumerate(G)for x in Gj]
 assert rk(pure)==sum(b) and rk(pure+cross)==sum(b)+11
 occupied=set()
 for V in G:
  W=span(V)-{0};assert not (occupied&W);occupied|=W
 return rk(g)
# Independent raw relation test: keep formal 2m-dimensional right variables and add A⊗R,
# instead of using a quotient basis from the C++ program.
def formal_rank(P):
 m=len(P);n=2*m;g=[0]*21;ep=[];cr=[]
 for i,(p,q,s) in enumerate(P):
  x=1<<(2*i);y=2<<(2*i)
  for c,(a,v)in enumerate(zip((p,q,s),(x,y,x^y))):g[c*7+a-1]^=v;ep.append(T(a,v,n))
  cr.append(T(q,x,n))
 R=[T(p,x,n)for p in (1,2,4)for x in g if x]
 return rk(R+ep+cr)-rk(R+ep)
def formal_all():
 L=sorted({tuple(sorted((p,q,p^q)))for p in range(1,8)for q in range(p+1,8)})
 maps=[]
 for a,b,c in itertools.product(range(1,8),repeat=3):
  if rk((a,b,c))!=3:continue
  f=lambda p: (a if p&1 else 0)^(b if p&2 else 0)^(c if p&4 else 0)
  maps.append(tuple(L.index(tuple(sorted(map(f,t))))for t in L))
 assert len(maps)==168
 for m in (9,10,11):
  count=0;good=set();ref={tuple(tuple(map(int,t))for t in l.split())for l in open(BASE/'ref'/f'pattern{m}.txt')}
  for ls in itertools.combinations_with_replacement(range(7),m):
   if len(set(ls))<6 or any(tuple(sorted(g[i]for i in ls))<ls for g in maps):continue
   suffix=[Counter(p for j in ls[i:]for p in L[j])for i in range(m+1)];cnt=Counter();opts=[tuple(itertools.permutations(L[j]))for j in ls]
   def rec(i,path,last):
    nonlocal count
    if i==m:
     count+=1
     if formal_rank(path)==m:good.add(tuple(path))
     return
    for j in range(last if i and ls[i]==ls[i-1] else 0,6):
     t=opts[i][j];cnt.update((c,p)for c,p in enumerate(t))
     if all(sum(cnt[c,p]==1 for c in range(3))<=suffix[i+1][p]for p in t):rec(i+1,path+[t],j)
     cnt.subtract((c,p)for c,p in enumerate(t))
   rec(0,[],0)
  assert good==ref,(m,len(good),len(ref));assert count==int(open(BASE/'ref'/f'rel{m}.out').readline().split()[-1]);print('independent formal',m,count,len(good),flush=True)
# Separate tensor encoding: coordinates (row-left, col-left, row-right, col-right, right-index),
# build rank-one outer products by direct multiplication of matrix entries.
def product(p,q,x,y,d):
 left=tuple((a>>j)&1 for a in (p,q)for j in range(3));right=tuple((a>>j)&1 for a in (x,y)for j in range(d))
 return sum((a*b)<<(i*2*d+j)for i,a in enumerate(left)for j,b in enumerate(right))
def target(d):
 return tuple(product(p,0,0,x,d)^product(0,p,x,0,d)for p in (1,2,4)for x in (1<<j for j in range(d)))
def witness_check():
 rows=read('quotient-witness-u0-0.jsonl');assert len(rows)==24
 # key ordering independent of check.py
 E=(2,2,0);keys=[]
 for p,q in itertools.permutations(range(1,8),2):
  for a in range(1,8):
   b=a>>2;lab=(a&1^2*b,(a>>1&1)^2*b,(a&1)^(a>>1&1))
   if sum(v!=0 for v in lab)!=1:keys.append(((p,q,p^q),lab))
 assert len(keys)==294
 inputs={j:a for _,j,a,_ in (json.loads(l)for l in open(BASE/'input'/'pilot-u0-0.jsonl'))}
 for name,i,k,S,surv in rows:
  a=inputs[i];q=a[0];B=a[1]
  for bc,wit in surv:
   pp,r,z,R,rank0=wit;d=len(pp);assert d==1 and k==1
   extra=next(c for c in range(3)if B[c]>bc[c]);p=pp[0]
   pair=((p,0,1,1),(p,p,1,0))if extra==0 else ((0,p,1,1),(p,p,0,1))if extra==1 else ((p,0,0,1),(0,p,1,0))
   terms=list(pair)+[(0,1,r[1]^r[2],r[1]),(1,0,r[0],r[0]^r[2]),(1,1,r[0],r[1]),(q,q,z[0],z[1])]
   for j,(x,y) in zip(S,R):
    l,lab=keys[j];terms.append((l[0],l[1],x,y))
    for c,v in enumerate((x,y,x^y)):
     lhs=l[c]*v ^ (r[c] if lab[c]&1 else 0) ^ (q*z[c] if lab[c]&2 else 0)
     assert lhs in ((0,p) if c==extra else (0,))
   W=span(product(*t,d)for t in terms);assert len(W)==1<<rank0==64 and set(target(d))<=W
 print('independent quotient witnesses',len(rows),'all six-dimensional, true Brent target contained',flush=True)
def km_control():
 # Read actual surviving pure/image model from five.py, evaluate KM by explicit tensor spans.
 sys.path.insert(0,str(BASE/'src'))
 from uone import wfdata,con
 P,Q,e,C,S,TT,U,bb,ab,act,good=json.load(open(BASE/'ref'/'five-control.json'))
 U=tuple(U);e=tuple(e);C=tuple(tuple(tuple(x)for x in y)for y in C);S=tuple(S)
 W,K=wfdata(e,C,1,S,((1,2,3),),2);assert act and not good
 for a,b in act:
  def im(v):return sum(((a if v>>(2*j)&1 else 0)^(b if v>>(2*j+1)&1 else 0))<<(5*j)for j in range(3))
  us=span(U);assert len(us)==8192
  for p,q,x,y in K:assert any(T(p,v,5)^im(x)in us and T(q,v,5)^im(y)in us for v in range(32))
  failures=[]
  for f in range(1,8):
   d=span(tuple(U)+tuple(im(v)for v in W[f-1]));N=span(con(f,x,5)for x in U)
   w=next(((p,v)for p in (1,2,4)for v in sorted(N)if T(p,v,5)not in d),None)
   if w is not None:failures.append((f,w))
  assert failures
  print('independent KM control C pair',a,b,'failed contractions',failures,flush=True)
 return True
if __name__=='__main__':
 if '--false' in sys.argv:
  a=read('inactive.jsonl')[0]
  if inspect(a)==10:
   print('FALSE assertion detected: saturated group rank is 10, not <10');sys.exit(1)
  raise RuntimeError('false control did not trigger')
 A=read('inactive.jsonl');ct=Counter()
 for a in A:assert inspect(a)==10;ct[a[4]]+=1
 assert ct=={0:432,1:3073} and any(a[4] and any(x>>(3*a[2])for x in a[5])for a in A)
 print('independent raw models:',dict(ct),'including nontrivial kernel-bit lift',flush=True)
 witness_check();km_control()
 if '--full' in sys.argv:formal_all()
