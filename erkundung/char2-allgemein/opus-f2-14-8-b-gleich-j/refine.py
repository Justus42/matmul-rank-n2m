from itertools import product,combinations
from collections import Counter
import json
from mu import basis,red,dot,cross
from fullgen import poly_mul,f4eval
def ker_cols(cols):
 B={};K=[]
 for i,x in enumerate(cols):
  m=1<<i
  while x:
   j=x.bit_length()-1
   if j in B:y,n=B[j];x^=y;m^=n
   else:B[j]=(x,m);break
  if not x:K.append(m)
 return K
def ker_rows(rows,n):return ker_cols([sum(((x>>i)&1)<<j for j,x in enumerate(rows)) for i in range(n)])
def norm_model(si,mi,shapes):
 name,pts,ids,n,mm=shapes[si]
 nx,rr=mm[mi];s=len(pts);f=7-s;G=[]
 for i in range(f):G.append([1<<(3*i+j) for j in range(3)])
 for a,i in zip(pts,ids):G.append([((a>>j)&1)<<(3*f+i) for j in range(3)])
 B=basis(rr)
 G=[[red(x,B) for x in g] for g in G]
 return G
def m4(a,b):
 z=0
 if b&1:z^=a
 if b&2:z^=(a<<1)^(7 if a&2 else 0)
 return z
def fmv(a,x):
 r=0
 for i in range((x.bit_length()+1)//2):r|=m4(a,x>>(2*i)&3)<<(2*i)
 return r
def gfcols(xs):
 B={};K=[]
 for i,x in enumerate(xs):
  c=1<<(2*i)
  while x:
   j=(x.bit_length()-1)//2;a=x>>(2*j)&3
   if j in B:y,n=B[j];x^=fmv(a,y);c^=fmv(a,n)
   else:
    iv=(1 if a==1 else 5-a);B[j]=(fmv(iv,x),fmv(iv,c));break
  if not x:K.append(c)
 return B,K
def spec(G,code,mode):
 lw=3 if mode==42 else 2
 L=[c&((1<<lw)-1) for c in code];P=[c>>lw for c in code]
 # full fixed error rank, kernel H0
 const=ker_cols(code)
 if len(const)>4:return 'c'
 def Gcomb(c,j):
  v=0
  for i in range(7):
   if c>>i&1:v^=G[i][j]
  return v
 if len(basis(Gcomb(c,j) for c in const for j in range(3)))!=3*len(const):return 'crows'
 det=lambda i,j:poly_mul(L[i],P[j])^poly_mul(L[j],P[i])
 piv=next(((i,j) for i,j in combinations(range(7),2) if f4eval(det(i,j))),None)
 if piv is None:return 'rank2'
 i,j=piv
 syz=[]
 for k in range(7):
  if k in piv:continue
  w=[0]*7;w[k]=det(i,j);w[i]=det(j,k);w[j]=det(i,k);syz.append(w)
 if len(basis(sum(((w[i]>>d)&1)<<i for i in range(7)) for w in syz for d in range(5)))!=7:return 'h'
 def evalG(w,j):
  v=0
  for i in range(7):
   xx=G[i][j];a=f4eval(w[i]);v^=sum(a<<(2*k) for k in range(xx.bit_length()) if xx>>k&1)
  return v
 HG=[evalG(w,j) for w in syz for j in range(3)]
 B,K=gfcols(HG)
 if len(B)!=14 or len(K)!=1:return 'rowrank'
 R=K[0]
 B,_=gfcols([sum(((R>>(2*(3*i+j)))&3)<<(2*i) for i in range(5)) for j in range(3)])
 if len(B)!=3:return 'R'
 return 'pass'
def load():
 it=iter(open('full.in'));ns=int(next(it));shapes=[]
 for i in range(ns):
  name,s,n,nm=next(it).split();s,n,nm=map(int,(s,n,nm));x=list(map(int,next(it).split()));pts=x[:s];ids=x[s:];mm=[]
  for j in range(nm):
   nx,nr,*rr=map(int,next(it).split());mm.append((nx,rr))
  shapes.append((name,pts,ids,n,mm))
 nc=int(next(it));cards=[]
 for i in range(nc):
  si,mode,k,nr=map(int,next(it).split());rows=[tuple(map(int,next(it).split())) for j in range(nr)]
  cards.append((si,mode,k,rows))
 meta=json.load(open('fullmeta.json'))
 return shapes,cards,meta
def main():
 shapes,cards,meta=load();stats=Counter();out=[]
 for path in ('full0.out','full1.out'):
  for l in open(path):
   x=l.split()
   if x[0]!='PASS':continue
   idx=int(x[1]);si,mode,k,rows=cards[idx];mi,ll=map(int,x[4:6]);G=norm_model(si,mi,shapes);f=7-len(shapes[si][1])
   for mid,(codes,cb,p,d,b,keys) in enumerate(meta[idx]):
    q=ll;C=[]
    for i in range(f):C.append(cb[q%k]);q//=k
    C+=codes
    a=spec(G,C,mode);stats[(x[2],mode,a)]+=1
    out.append((idx,mid,mi,ll))
 print('specialization',sorted(stats.items()))
 print('survivors',len(out))
 with open('refine.in','w') as f:
  print(len(out),file=f)
  for idx,mid,mi,ll in sorted(out):
   si,mode,k,rows=cards[idx];codes,cb,p,d,b,keys=meta[idx][mid]
   # raw keys T1 modulo two-dimensional Y row span, T2 (or k)
   ybasis=basis([d,d<<3]) if mode in (31,32) else {}
   kk=[red(t,ybasis)|(t2<<6) for t,t2 in keys]
   print(idx,mid,mi,ll,*kk,file=f)
if __name__=='__main__':main()
