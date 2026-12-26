"""Independent integer-column checks. No import of the C++ eliminators."""
import argparse,json,collections
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--false',action='store_true');a=p.parse_args()
def xor_basis(values):
 b={}
 for x in values:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return b
def red(x,b):
 for k in sorted(b,reverse=True):
  if x>>k&1:x^=b[k]
 return x
def tensor(p,x,d):
 return sum(x<<(d*i) for i in range(3) if p>>i&1)
def transform(x,g):
 return sum((((((x>>(5*j))&3).bit_count()%2)*16)^(((x>>(5*j+1))&1)*g))<<(5*j)for j in range(3))
t=iter(map(int,open('labkeys.txt').read().split()));graphs=[]
for _ in range(23):
 assert next(t)==1
 gid=next(t);N=[next(t)for _ in range(6)]
 B=[(next(t),[[next(t)for _ in range(3)] for j in range(7)])for _ in range(next(t))]
 K=[[next(t)for _ in range(8)]for _ in range(next(t))]
 graphs.append((gid,N,B,K))
def imagecheck(g,nu,ori,G,slot,loose=False):
 gid,N,BR,K=g
 C=[[]for _ in range(3)]
 for n,(p,q) in zip(nu,ori):
  for c,v in enumerate((p,q,p^q)):C[c].append(tensor(v,tensor(v,n,5),15))
 C[2].append(tensor(4,tensor(4,16|slot,5),15))
 C=[xor_basis(x)for x in C]
 if loose:C=[{j:1<<j for j in range(45)}for _ in range(3)]
 nat=[transform(x,G)for x in N]
 acts=[]
 for _,p,q,t0,t1,x,y,z in K:
  P=(p,q,p^q);Y=[transform(w,G)for w in (x,y,z)]
  opt=[a for a in range(2) if all((y^tensor(p,a*16,5))&tensor(7,16,5) in (0,tensor(4,16,5))for p,y in zip(P,Y))]
  # parenthesize checks explicitly (Python comparison precedence)
  assert len(opt)==1
  acts.append((P,(t0,t1,t0^t1),[y^tensor(p,opt[0]*16,5)for p,y in zip(P,Y)]))
 def res(u):
  R=[nat[i]^tensor(1<<(i//3),(u>>(4*i))&15,5)for i in range(6)]
  out=[]
  def add(c,p,t,z):
   v=tensor(p,z,15)
   if t&1:v^=tensor(1,R[c],15)
   if t&2:v^=tensor(2,R[3+c],15)
   out.append(red(v,C[c]))
  for c,row in BR:
   for p,z,t in row:add(c,p,t,transform(z,G))
  for j,(P,T,Y) in enumerate(acts):
   a=(u>>(24+4*j))&15
   for c,p in enumerate(P):add(c,p,T[c],Y[c]^tensor(p,a,5))
  return sum(v<<(45*j)for j,v in enumerate(out))
 r=res(0); cols=xor_basis(res(1<<j)^r for j in range(56))
 return not red(r,cols)
# Match phi=0 new positive sets to the old scalar register. The new graph order
# is obtained by matching the full active keys and the eta tuple, not by guessing IDs.
old=[]
for l in open('input/scalar9.in'):
 z=list(map(int,l.split()));old.append((z[1],tuple(z[2:])))
new=[]
for l in open('plus.in'):
 z=list(map(int,l.split()));e=z[1];keys=z[8:8+8*6];key=tuple(x for j in range(8)for x in keys[6*j:6*j+4]);new.append((e,key))
masks=[sum(1<<i for i,x in enumerate(old)if x==k) for k in new];assert all(masks)
D=collections.defaultdict(int)
for line in open('input/scalarrest.txt'):
 hit,s,d,*keys=map(int,line.split());D[s,d,tuple(keys)]|=hit
n=0
for l in open('plusrest.raw'):
 h,hit,s,d,*keys=map(int,l.split())
 if h:continue
 for j,m in enumerate(masks):
  if hit>>j&1:
   assert D[s,d,tuple(keys)]&m
   n+=1
print('phi0 positive incidences included in old positive register',n)
# Independent direct rank and actual image affine systems at one model per graph.
seen=set();count=0;bad=0;first=None
for l in open('image-models.txt'):
 G,m,hit,*z=map(int,l.split());nu=z[::5];ori=list(zip(z[1::5],z[2::5]));X=z[3::5];Y=z[4::5]
 assert len(nu)==9
 assert all(x&4095==tensor(p,n,4) and y&4095==tensor(q,n,4)for n,(p,q),x,y in zip(nu,ori,X,Y))
 assert len(xor_basis(X+Y))==13 and len(xor_basis(x&4095 for x in X+Y))==12
 Q=[[]for _ in range(21)]
 for (p,q),x,y in zip(ori,X,Y):
  for c,(v,w) in enumerate(((p,x),(q,y),(p^q,x^y))):Q[7*c+v-1].append(w)
 bases=[xor_basis(q)for q in Q];assert [sum(len(b)for b in bases[i*7:i*7+7])for i in range(3)]==[7,7,8]
 count+=1
 for j in range(23):
  if hit>>j&1 and j not in seen:
   assert not imagecheck(graphs[j],nu,ori,G,m,loose=a.false), 'false full-group image condition detected'
   seen.add(j);bad+=1
   if first is None:first=(j,nu,ori,G,m)
assert first and imagecheck(graphs[first[0]],*first[1:],loose=True)
print('raw model rank and group checks',count)
print('independent column elimination: no solution',bad,'graphs',sorted(graphs[j][0]for j in seen))
print('positive control: enlarged color image spaces admit a solution')
