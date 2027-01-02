from check import *
from framebase import gadget
from pathlib import Path
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def red(x,B):
 for b in sorted(B,reverse=True):
  if x>>(b.bit_length()-1)&1:x^=b
 return x
def run(T,m,tag):
 assert brent(T,m);O=[];D=[]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1);row=[(p,x),(q,y),(p^q,x^y)];D+=row
  if cross(p,q):O.append(row)
 o=len(O);Ns=[cross(row[0][0],row[1][0])for row in O];M=[sum(1<<j for j,n in enumerate(Ns)if n==a)for a in range(1,8)];DP=basis([ten(p,x,m)for row in O for p,x in row]);D0=basis([ten(p,x,m)for p,x in D]);w=rank(x for row in O for p,x in row);kap=2*m-len(D0);l=m-w;s=len(D0)-len(DP)-3*l
 C=[ten(row[0][0],row[1][1],m)for row in O];C0=[red(c,D0)for c in C];sig=o-rank(C0);L=Bker([sum(x<<((3*p+c)*m)for c,(p,x)in enumerate(row))for row in O]);lam=len(L)
 # Select a class-injective complement in actual coefficient space.
 B={};L1=[]
 for x in L:
  y=Blin(C0,x)
  while y:
   i=y.bit_length()-1
   if i in B:y^=B[i]
   else:B[i]=y;L1.append(x);break
 t=len(L1);assert t>=lam-sig
 Ks=[Bker([x&a for x in L1])for a in M];ks=sum(map(len,Ks));assert rank(ten(n,k,t)for n,K in enumerate(Ks,1)for k in K)==ks
 ar=rank(ten(p,k,t)for n,K in enumerate(Ks,1)for k in K for p in range(1,8)if not (p&n).bit_count()%2);assert 2*ks-ar<=sig
 assert 11*t<=2*o+sig
 # Local point-colour relation spaces / actual projection defects.
 Es=[[sum(1<<j for j,row in enumerate(O)if row[c][0]==p)for c in range(3)]for p in range(1,8)];dims=[];Tmat=[[],[],[]];ED=[[],[],[]];errs=[]
 for p,es in enumerate(Es,1):
  maskP=sum(es);J=[j for j in range(o)if maskP>>j&1];K=Bker([sum(x<<(c*m)for c,(P,x)in enumerate(O[j])if P==p)for j in J]);K=[Blin([1<<j for j in J],k)for k in K];d=[x&maskP for x in L1];assert rank(d)==t
  Ext=d[:]
  for k in K:
   if Bcoords(Ext,k) is None:Ext.append(k)
  assert len(Ext)==len(K);dims.append(len(K));
  for c,e in enumerate(es):
   proj=[Bcoords(Ext,x&e)for x in d];assert None not in proj
   Tmat[c].append([v&((1<<t)-1)for v in proj]);ED[c].append([v>>t for v in proj]);assert rank(ED[c][-1])<=len(K)-t
 Delt=sum(dims)-7*t;assert t<=5*Delt,(tag,t,Delt)
 Wc=[]
 for c in range(2):
  cols=[sum(v[j]<<(o*i)for i,v in enumerate(ED[c]))for j in range(t)];Wc.append(Bker(cols));assert t-len(Wc[-1])<=Delt
 # Check affine identity on no-error sets and polynomial obstruction.
 Lin=[]
 for c in range(2):
  Lc=[[x^(1<<j)for j,x in enumerate(Tmat[c][p-1])]for p in (1,2,4)];Lin.append(Lc)
  for h in Wc[c]:
   for p in range(1,8):assert Blin(Tmat[c][p-1],h)==h^XOR(Blin(Lc[i],h)for i in range(3)if p>>i&1)
 E0=[sum(v[j]<<(o*i)for i,v in enumerate(ED[0]))for j in range(t)];E1=[sum(v[j]<<(o*i)for i,v in enumerate(ED[1]))for j in range(t)];cols=[sum(v<<(o*7*i)for i,v in enumerate([E0[j],E1[j]]+[Blin(E0,Lc[j])for Lc in Lin[1]]))for j in range(t)];assert not Bker(cols)
 Lcol=sum(dims);delta=sum(rank(x for row in O for P,x in row if P==p)for p in range(1,8))-len(DP);dc=3*o-Lcol-len(DP)-delta
 assert t>=2*kap+2*l+s-delta-dc
 assert 5*m>=52*kap+57*l+31*s-31*delta-31*dc-15*sig
 print(tag,'m,r,κ,σ,λ,λ0,ks,dA,L0c,Δ,ker0,ker1',m,len(T),kap,sig,lam,t,ks,2*ks-ar,Lcol,Delt,*map(len,Wc))
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];run(T,16,'actual79');run(gadget(T,16),16,'gadget86');TT,mm=moving();run(TT,mm,'nonminimal121');from transpose_lift9 import build,M;run(build(M,6),6,'exotic46');run(json.load(open('twist_counter.json')),8,'counter77')
 # genuine direct sum of two 79ers: expand both right factors / outputs.
 def embed(b,n,k):return sum(((b>>(i*n))&((1<<n)-1))<<(2*n*i+n*k)for i in range(2))
 def embc(c,n,k):return sum(((c>>(i*n))&((1<<n)-1))<<(2*n*i+n*k)for i in range(3))
 T2=[(a,embed(b,16,k),embc(c,16,k))for k in range(2)for a,b,c in T];run(T2,32,'double158')
