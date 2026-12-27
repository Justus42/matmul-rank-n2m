import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from indbase import *
from collections import Counter
from functools import lru_cache

def vs(bs):
 out=[0]
 for b in bs:out += [x^b for x in out]
 return out

def parse(l,r):
 v=l.split();i=v.index('|');j=v.index('wp')
 return tuple(map(int,v[i+1:i+1+18-r])),tuple(map(int,v[j+1:j+8])),int(v[1])
@lru_cache(None)
def local0(p,T):return local(p,T)

def get(T,wp):
 labs=[];E=[];Y=[];reached=[]
 for p,m in enumerate(wp,1):
  L=ker([reduce(xor,((t>>(6*i))&63 for i in range(3) if p>>i&1),0) for t in T],6);labs.append(L)
  w=span([j for j in range(8) if m>>j&1]);assert len(vs(list(w.values())))==m.bit_count()
  B,_=linlift(local0(p,T),lambda b:red(wlabel(p,b),w))
  reached.append(sum(1<<j for j in vs(list(span([wlabel(p,b) for b in B]).values()))))
  es=[];ys=[]
  for b in B:
   for c in (1,2,3):
    a=(p if c&1 else 0)^((p<<3) if c&2 else 0);es.append(eps(a,b));ys.append(prod(a,b))
  E.append(list(span(es).values()));Y.append(list(span(ys).values()))
 return labs,E,Y,tuple(reached)
wlabel=w

def dep(E):
 piv={};K=[];B=[]
 for p,bs in enumerate(E,1):
  for x in bs:
   i=len(B);B.append((p,x));a=x;c=1<<i
   while a:
    j=a.bit_length()-1
    if j in piv:a^=piv[j][0];c^=piv[j][1]
    else:piv[j]=(a,c);break
   if not a:K.append(c)
 return K,B

def emb(p,x):return reduce(xor,(x<<(6*i) for i in range(3) if p>>i&1),0)
def pair(p,x,c):
 b=emb(p,x);a=[p,p,p<<3][c];b=[b<<18,b|(b<<18),b|(b<<18)][c]
 return prod(a,b),eps(a,b)
def decode(p,v):
 i=(p&-p).bit_length()-1
 a,b,c=[(v>>(54*j+18*i+6*i))&63 for j in range(3)];q=(a^b^c,a,c)
 assert reduce(xor,(pair(p,x,j)[1] for j,x in enumerate(q)),0)==v
 return q

def check_family(r,L,E):
 I=set(vs(L[0])).intersection(*(set(vs(s)) for s in L[1:]));K,B=dep(E);assert len(K)==3*(len(I).bit_length()-1)
 for x in vs(K)[1:]:
  e=[0]*7
  for j,(p,v) in enumerate(B):
   if x>>j&1:e[p-1]^=v
  q=[decode(p,v) for p,v in enumerate(e,1)];assert all(q[i]==q[0] for i in range(1,7));assert all(c in I for c in q[0]);assert any(q[0]);
 return len(K)

for name in ['17-r15-B26','17-r15-B25','17-r14-B24','11-r15-B26','11-r15-B25','11-r14-B24']:
 r=int(name[4:6]);lines=Path('input',name+'.txt').read_text().splitlines();alive=[];hist=Counter()
 for j,l in enumerate(lines,1):
  T,wp,B=parse(l,r);L,E,Y,R=get(T,wp)
  assert all((a&b)==a for a,b in zip(R,wp))
  assert sum(len(s) for s in L)-(len(set(vs(L[0])).intersection(*(set(vs(s)) for s in L[1:]))).bit_length()-1)==B
  if R!=wp:continue
  alive.append(j);k=len(dep(E)[0]);hist[k]+=1
  if name.startswith('17'):assert check_family(r,L,E)==k
 print(name,'total',len(lines),'reachable',len(alive),'kernel histogram',sorted(hist.items()))
 Path(sys.argv[1],name+'-reachable.txt').write_text(''.join(f'{j} {lines[j-1]}\n' for j in alive))
# Counterprobe 1: a genuine attainable marking at p=6 becomes fictitious if moved to p=1.
T,wp,B=parse(Path('input/17-r15-B26.txt').read_text().splitlines()[0],15);assert get(T,wp)[3]==wp
bad=(65,)+wp[1:];got=get(T,bad)[3];assert got!=bad and got[0]==1
print('mutated Wp rejected',bad,got)
# Counterprobe 2: all ordered bases of F2^3, independently obtain color decompositions.
from itertools import permutations,product
D=set()
for B in permutations(range(1,8),3):
 if len(span(B))!=3:continue
 for c in product(range(3),repeat=3):D.add(tuple(tuple(sorted(vs([x for x,j in zip(B,c) if j==i]))) for i in range(3)))
assert len(D)==339
valid=[d for d in D if 1 in d[0]];wrong=[d for d in D if 1 in d[0] and 1 in d[1]]
assert valid and not wrong
print('direct decompositions',len(D),'one color of I',len(valid),'forged two colors',len(wrong))

# Counterprobe 3: independent exact two-signature span calculation on a concrete
# positive relaxed model from width 14. GF(256) specialization distinguishes degree <=6.
T,wp,B=parse(Path('input/17-r14-B24.txt').read_text().splitlines()[0],14)
L,E,Y,R=get(T,wp)
# primitive cofactor polynomial list, independent determinant by permutations.
def det2(A):
 return reduce(xor,(reduce(polmul,(A[i][j] for i,j in enumerate(p)),1) for p in permutations(range(len(A)))),0)
def gcd(a,b):
 while b:a,b=b,mod(a,b)
 return a
def div(a,b):
 q=0
 while a and a.bit_length()>=b.bit_length():
  k=a.bit_length()-b.bit_length();q^=1<<k;a^=b<<k
 assert a==0;return q
A=[[((t>>(6*i+5))&1)^(((t>>(6*i+4))&1)*2) for t in T] for i in range(3)]
cof=[det2([[v[k] for k in range(4) if k!=j] for v in A]) for j in range(4)];gg=reduce(gcd,cof);cof=[div(x,gg) for x in cof]
R8=[reduce(xor,(mod(cof[j],283) for j,t in enumerate(T) if t>>i&1),0) for i in range(18)]
OM=[]
for a in range(1,64):
 if cross(a&7,a>>3):
  for b in vs(local(a,T))[1:]:
   q=xi(a,b,R8,8)
   if q in (0,1):OM.append((prod(a,b),eps(a,b),q))
goals=[target(p,y) for p in range(3) for y in ker(T,18)]

def fixed(p,M):
 ys=[];es=[]
 for x in L[p-1]:ys.append(prod(p,emb(p,x)<<18)^prod(p<<3,emb(p,x)))
 for c,m in enumerate(M):
  for x in range(1,64):
   if m>>x&1:
    a,b=pair(p,x,c);ys.append(a);es.append(b)
 return ys,es

def feasible(fixeds,mut=False):
 yy=[];ee=[]
 for p in range(1,8):
  a,b=fixed(p,fixeds[p]) if p in fixeds else (Y[p-1],E[p-1]);yy+=a;ee+=b
 ey=span(ee);base=span(yy);G={}
 for p,e,q in OM:
  if mut and q:continue
  s=(red(e,ey)<<1)|q
  if s:G.setdefault(s,[]).append(p)
  else:base=span(list(base.values())+[p])
 gs=list(span([red(g,base) for g in goals]).values());GG={s:list(span([red(p,base)^(1<<216) for p in pp]).values()) for s,pp in G.items()}
 for i in GG:
  if not i&1:continue
  for j in [0]+sorted(k for k in GG if k!=i):
   keys=[i] if j==0 else [i,j,i^j];B=span([(v&((1<<216)-1))^((v>>216)*k<<216) for k,s in enumerate(keys,1) for v in GG.get(s,[])])
   if all(red(g,B)==0 for g in gs):return True
 return False
fixeds={7:(1,5,26265)}
assert feasible(fixeds);assert not feasible(fixeds,True)
print('independent width14 relaxed witness',len(OM),'positive; remove necessary nonzero Frobenius class: rejected')
F=(1<<64)|27
x=2
for j in range(1,65):
 x=mod(polmul(x,x),F)
 if j==32:assert gcd(x^2,F)==1
assert x==2
print('GF(2^64) modulus irreducible by Rabin')
