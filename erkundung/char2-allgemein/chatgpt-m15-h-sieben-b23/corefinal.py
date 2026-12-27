from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
from diag import *
from endom import *
from coreorbit import mul as f4mul
from functools import lru_cache
import time
def pmul(a,b):
 z=0
 while b:
  if b&1:z^=a
  a<<=1;b>>=1
 return z
def divmodp(a,b):
 assert b
 q=0
 while a and a.bit_length()>=b.bit_length():
  k=a.bit_length()-b.bit_length();q^=1<<k;a^=b<<k
 return q,a
def gcd(a,b):
 while b:a,b=b,divmodp(a,b)[1]
 return a
def pdet(A):
 n=len(A);D={0:1}
 for row in A:
  E={}
  for mask,f in D.items():
   for j,x in enumerate(row):
    if (mask>>j&1) or not x:continue
    k=mask|(1<<j);E[k]=E.get(k,0)^pmul(f,x)
  D=E
 return D.get((1<<n)-1,0)
def sumxor(xs):
 q=0
 for x in xs:q^=x
 return q
def eval4(a):
 while a.bit_length()>2:a^=7<<(a.bit_length()-3)
 return a
def f4rank(A):
 D={}
 for row in A:
  row=list(row)
  while any(row):
   k=next(i for i,x in enumerate(row) if x);a=row[k]
   if k in D:row=[x^f4mul(a,y) for x,y in zip(row,D[k])]
   else:
    inv=next(y for y in range(1,4) if f4mul(a,y)==1);D[k]=[f4mul(x,inv) for x in row];break
 return len(D)
def primM(P,Q,C):
 # C: J-index, H-index 3 bitmask of V-coordinates
 n=len(C);A=[]
 for row in (P,Q):
  for i in range(3):A.append([sumxor((row>>(3*k))&7 for k in bits(c[i])) for c in C])
 selected=[]
 for a in A:
  if f4rank([[eval4(x) for x in b] for b in selected+[a]])>len(selected):selected.append(a)
 assert len(selected)==n-1
 ker=[pdet([a[:j]+a[j+1:] for a in selected]) for j in range(n)]
 if any(sumxor(pmul(a,b) for a,b in zip(row,ker)) for row in A):return None
 g=0
 for x in ker:g=gcd(g,x)
 assert g
 ker=[divmodp(x,g)[0] for x in ker]
 return ker
def rows_mask(P,Q,a,V):
 # exact allowed b kernel, W map projected in 5 labels (three coefficients/label)
 B=basis([P,Q,Q<<1]+([] if P.bit_length()==0 else [])) # overwritten by caller
def setup_W(V):
 W={}
 for a in range(1,64):
  L=(a&7,a>>3);cols=[]
  for k in range(16):
   rows=[0]*3
   for j,G in enumerate(V):
    g=sum(((G>>(8*i+k%8))&1)<<i for i in range(3))
    for l in (0,1):
     w=cross(L[l],g)
     for i in bits(w):rows[i]^=1<<(3*j+l+(k//8))
   cols.append(rows)
  W[a]=cols
 return W
def allowed_b(W,a,P,Q,mode):
 if not rank2(a):
  kap=1 if a>>3==0 else 2 if a&7==0 else 3
  H=basis([pmulrow(Q,kap)]+([pmulrow(P,kap)] if mode=='L' else []))
 else:H=basis([P,Q,Q<<1]+([P<<1] if mode=='L' else []))
 rows=[0]*45
 for i,ww in enumerate(W[a]):
  for j,w in enumerate(ww):
   for k in bits(red(w,H)):rows[15*j+k]^=1<<i
 return kernel(rows,16)
def pmulrow(a,kap):return a if kap==1 else (a<<1) if kap==2 else (a^(a<<1))
def prod8(a,b):return tp(a,b,16)
def Esym(a,b):
 al,ar=a&7,a>>3;bl,br=b&255,b>>8
 return tp(al,bl,8)|((tp(al,br,8)^tp(ar,bl,8))<<24)|(tp(ar,br,8)<<48)
T8=[prod8(1<<i,1<<(j+8))^prod8(1<<(i+3),1<<j) for i in range(3) for j in range(8)]
def mat_poly(J,ker,n=8):
 degree=max(k.bit_length() for k in ker)
 return [sumxor(A for A,c in zip(J,ker) if c>>i&1) for i in range(degree)]
def gpolys(M,H,a,b):
 # M is polynomial 8x8; trace normalized g_i= (G^0_i M rho)_i / ell_i.
 # For xi only coordinates with a1_i=1 used.
 g=[]
 for i,h in enumerate(H):
  # evaluate i-th row of G^0_i times M at each coefficient
  r=[(mult(h,A,8,3)>>(8*i))&255 for A in M]
  z=sumxor((((x&(b&255)).bit_count()%2)|(((x&(b>>8)).bit_count()%2)<<1))<<n for n,x in enumerate(r))
  l=col(a,i)
  if l:
   q,rest=divmodp(z,l);assert rest==0
   g.append(q)
  else:assert z==0;g.append(0)
 return sumxor(g[i] for i in range(3) if a>>(3+i)&1)
def basic(P,Q,mode,J,H,ker,V,W,u):
 M=mat_poly(J,ker);Y=basis([]);E=basis([])
 O=[]
 for a in range(1,64):
  K=allowed_b(W,a,P,Q,mode)
  if not rank2(a):
   for b in K:
    Y=basis(list(Y.values())+[prod8(a,b)])
    E=basis(list(E.values())+[Esym(a,b)])
  else:
   if u==1 and K:
    vals=[gpolys(M,H,a,b)>>1 for b in K]
    R=[sum(((x>>i)&1)<<j for j,x in enumerate(vals)) for i in range(max([x.bit_length() for x in vals]+[0]))]
    K=[sumxor(K[j] for j in bits(z)) for z in kernel(R,len(K))]
   if K:O.append((a,K))
 # quotient signature with xi polynomial as additional coordinates
 def elevY(x):return red(x,Y)
 def sig(a,b):return red(Esym(a,b),E)|(gpolys(M,H,a,b)<<72)
 # base for kernel-zero products, actual sig classes, with xi in product lift
 K0=list(Y.values())
 A={}
 for a,BB in O:
  D={};zero=[]
  for b in BB:
   s=sig(a,b);x=b
   while s:
    k=s.bit_length()-1
    if k in D:s^=D[k][0];x^=D[k][1]
    else:D[k]=(s,x);break
   if not s:
    K0.append(prod8(a,x)) # xi=0
  Wsig=[(0,0)]
  for s,x in D.values():Wsig += [(s^t,x^y) for t,y in Wsig]
  for s,b in Wsig:
   if s:A.setdefault(s,[]).append(prod8(a,b)|((s>>72)<<96))
 base=basis(K0)
 R={s:canonical([red(v,base) for v in vs]) for s,vs in A.items()}
 tg=canonical([red(x,base) for x in T8])
 return R,tg,len(Y),len(base)
def test_u1(R,tg):
 # any 1-d signature including possibly 0
 if not tg:return True
 for s,V in R.items():
  if not s>>72:continue # xi nonzero for u=1
  B=basis(V)
  if all(not red(x,B) for x in tg):return True
 return False
def analyze():
 path=Path(__file__).parent
 Models={}
 for line in (path/'data'/'core-models.txt').read_text().splitlines():
  a=list(map(int,line.split()));m=tuple(a[:7]);V=a[7:]
  X,F,L=make_core(m);J=endom(F,8);H=canonical_H(X,3)
  C=[tuple(encode(mult(h,k,8,3),V) for h in H) for k in J]
  Models[m]=(J,H,C,V,setup_W(V))
 R=Counter();ex=Counter();output=[]
 for line in (path/'core-polynomial-rest.txt').read_text().splitlines():
  mode,*a=line.split();m=tuple(map(int,a[:7]));P,Q,um=map(int,a[7:]);J,H,C,V,W=Models[m]
  K=primM(P,Q,C)
  R[m,mode,'input']+=1
  if K is None:continue
  deg=max(x.bit_length()-1 for x in K)
  cr=rk(sum((x>>i&1)<<j for j,x in enumerate(K)) for i in range(deg+1))
  R[m,mode,'exact']+=1
  for u in (1,2,3):
   if not (um>>(u-1)&1):continue
   if cr>2*u or (u==1 and deg>1):continue
   R[m,mode,'price',u]+=1
   # Only first u1 actual joint raw quotient with all Y; no budget yet for u2/u3.
   if u==1:
    tab,tg,y,b=basic(P,Q,mode,J,H,K,V,W,u)
    ex[m,max(len(tab),0),len(tg)]+=1
    if not test_u1(tab,tg):continue
   R[m,mode,'remain',u]+=1
   output.append(dict(m=m,mode=mode,P=P,Q=Q,u=u,degree=deg,coefrank=cr))
 print('counts',sorted((str(k),v) for k,v in R.items()))
 print('u1 table dimensions',sorted((str(k),v) for k,v in ex.items()))
 (path/'core-final-rest.jsonl').write_text(''.join(json.dumps(a,separators=(',',':'))+'\n' for a in output))
if __name__=='__main__':analyze()
