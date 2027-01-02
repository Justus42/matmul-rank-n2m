from output_geometry import *
from dual_transport import moment,cross
def check(T,m,tag):
 brent(T,m);assert rank(sum(b<<(2*m*i)for i in range(6)if a>>i&1)for a,b,c in T)==len(T)
 O,Pi,Y,I,D,L,LL,M,H=data(T,m)
 V=basis(Pi);sigma=[len(V)-rank(D[c])-len(Y[c])for c in range(3)]
 mask=(1<<(3*m))-1
 NN=[xor(ten(cross(row[0][0],row[1][0]),T[I[j]][1],2*m)for j,row in enumerate(O)if l>>j&1)for l in L]
 N=basis(NN);ker=len(L)-len(N);s=sum(sigma)
 cap=min(s//2,min(sigma[c]+sigma[d]for c,d in combinations(range(3),2)))
 assert 4*ker<=21*cap and 8*ker<=21*s
 def embed(z,c,w):
  d=[(z>>(3*m*i))&mask for i in range(3)]
  low,high= (d[1],d[1]^d[2])if c==0 else (d[0]^d[2],d[0])if c==1 else (d[1],d[0])
  return xor(ten(cross(w,1<<i),((low>>(m*i))&((1<<m)-1))|(((high>>(m*i))&((1<<m)-1))<<m),2*m)for i in range(3))
 E=[];Ep=[]
 for c in range(3):
  W=[xor(v for i,v in enumerate(V)if h>>i&1)for h in fk([(v>>(3*m*c))&mask for v in V])]
  Q=basis(embed(v,c,w)for v in W for w in (1,2,4));P=basis(embed(Pi[t],c,w)for t in Y[c]for w in (1,2,4))
  assert len(Q)-len(P)<=3*sigma[c] and rank(P+N)<=len(P)+3*sigma[c] and rank(Q+N)==len(Q)
  E.append(P);Ep.append(Q)
 print(tag,'b,normalrank,kernel,sigma,actual defects',len(L),len(N),ker,sigma,[rank(P+N)-len(P)for P in E])
 valid=[]
 def Hp(p,c,l):return xor(row[(c+1)%3][1]for j,row in enumerate(O)if row[c][0]==p and l>>j&1)
 # independent verification of degree-2 interpolation and actual polar/Y identities
 Cs=[basis(Pi[i]for i in Y[c])for c in range(3)]
 obs=[sum(red(xor(Pi[I[j]]for j,row in enumerate(O)if row[c][0]==p and l>>j&1),Cs[c])<<(9*m*(7*c+p-1))for c in range(3)for p in range(1,8))for l in L]
 valid=[xor(l for i,l in enumerate(L)if h>>i&1)for h in fk(obs)]
 assert len(valid)>=len(L)-6*s
 for l in L:
  N0=xor(ten(row[0][0],row[1][1],m)for i,row in enumerate(O)if l>>i&1)
  for c in range(3):
   for p in range(1,8):
    q=xor(Hp(1<<j,c,l)for j in range(3)if p>>j&1)^xor((N0>>(m*(3-i-j)))&((1<<m)-1)for i,j in combinations(range(3),2)if p>>i&1 and p>>j&1)
    assert q==Hp(p,c,l)
 for l in valid:
  M01=[Hp(1<<i,0,l)^Hp(1<<i,1,l)for i in range(3)];M02=[Hp(1<<i,0,l)^Hp(1<<i,2,l)for i in range(3)]
  K0=[x^y for x,y in zip(M01,M02)];K1=M02
  def polar(c,M):
   C=[(c>>(m*i))&((1<<m)-1)for i in range(3)]
   return sum((((C[p]&M[q]).bit_count()^(C[q]&M[p]).bit_count())%2)<<j for j,(p,q)in enumerate(((1,2),(0,2),(0,1))))
  E0=[0,0,0]
  for t,(a,b,c0)in enumerate(T):
   u,w=polar(c0,K0),polar(c0,K1)
   p=sum(((a>>(2*j)&1)<<j)for j in range(3));q=sum(((a>>(2*j+1)&1)<<j)for j in range(3));fr=(p,q,p^q)
   if t in I:
    e=1 if l>>I.index(t)&1 else 0
    assert (u,w)==(e*p,e*q)
   else:
    s0=fr.index(0);assert (u==0 if s0==0 else w==0 if s0==1 else u==w)
    E0[s0]^=ten(cross(p or q,u or w),b,2*m)
  n0=xor(ten(cross(row[0][0],row[1][0]),T[I[j]][1],2*m)for j,row in enumerate(O)if l>>j&1)
  assert E0==[n0]*3
 print('valid channels',len(valid),'polar and Y tensor checks passed')
if __name__=='__main__':
 for p in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json','normal-counter.json'):
  m,T=load(p);check(T,m,p)
