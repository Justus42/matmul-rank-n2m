from scalar import *
from itertools import product
from model import rank as brank
# coordinate permutation of 14 projective points under binary GL3.
PD={project(a):j for j,a in enumerate(AA)}
GL=[]
for cols in product(range(1,8),repeat=3):
 if brank(cols)<3:continue
 def tr(x):return xor(cols[i]for i in range(3)if x>>i&1)
 perm=tuple(PD[project(tr(a&7)|tr(a>>3)<<3)]for a in AA)
 GL.append(perm)
assert len(set(GL))==168
def permute(f,p):return en(val(f,j)for j in p)
def key(F):
 B=base(F);return tuple(red(1<<(6*i),B)for i in range(14)) # normalized canonical annihilator remainders
MB=base(M);assert all(rank([permute(f,g)for f in M]+M)==9 for g in GL)
# For P transformations, record every optimal two-dimensional quotient after GL and Frob.
Dlist=[]
for tag,F in [('P',P),('Pb',[pm(f,f)for f in P])]:
 for d in range(7):
  for c in range(1,64):
   dd=en(poww(rho,d*i)for i in range(7));dd^=sc(dd,c)<<(6*7)
   FF=[pm(dd,f)for f in F]
   if rank(FF+M)==11:Dlist.append((tag,d,c,FF))
groups={}
for tag,d,c,F in Dlist:
 for i,g in enumerate(GL):
  FF=[permute(f,g)for f in F]
  q=key(FF+M);groups.setdefault(q,{})[key(FF)]=(tag,d,c,i,FF)
print('optimal plane quotient groups',len(groups),'multiplicities',__import__('collections').Counter(map(len,groups.values())))
def inter(F,G):return list(base(lin(F,k&((1<<(6*len(F)))-1))for k in ker(F+G)).values())
def cond(F,Y):
 YB=base(Y)
 co=ker([sum(red(val(f,j)<<(6*j),YB)<<(84*i)for i,f in enumerate(F))for j in range(14)])
 cover=sum(any(val(v,j)for v in co)for j in range(14))
 return len(co),cover
mn=99
for q,G in groups.items():
 for (tag,d,c,i,F),(t2,d2,c2,i2,F2) in __import__('itertools').combinations(G.values(),2):
  T=inter(F,F2)
  if len(T)<mn:mn=len(T);print('new min pair intersection',mn,tag,d,c,i,t2,d2,c2,i2,flush=True)
  for nm,Y in [('M',M),('Q',Q)]:
   co,cover=cond(T,Y)
   if cover==14:print('FOUND equal quotient with direct intersection',tag,d,c,i,t2,d2,c2,i2,nm,co,flush=True);raise SystemExit
print('no witness exact pair search, min intersection',mn)
