from common import *
def calc(T,m,tag):
 brent(T,m);assert rank(sum(bb<<(2*m*j)for j in range(6)if a>>j&1)for a,bb,cc in T)==len(T)
 O,Pi,Y,I,D,L,*_=data(T,m);o=len(O);b=len(L)
 U={(P,c):basis(sum(((l>>t)&1)<<i for i,l in enumerate(L))for t,row in enumerate(O)if row[c][0]==P)for P in range(1,8)for c in range(3)}
 M={key:null(W,b)for key,W in U.items()};S=sum(map(len,U.values()))
 Dsum=basis(sum(D,[]));Ccols=[red(ten(row[0][0],row[1][1],m),Dsum)for row in O];C=[xor(l for i,l in enumerate(L)if h>>i&1)for h in fk([xor(Ccols[j]for j in range(o)if l>>j&1)for l in L])];cl=len(C)
 delta=sum(rank(row[c][1]for row in O if row[c][0]==P)for P in range(1,8)for c in range(3))-rank(ten(P,x,m)for row in O for P,x in row)
 T0=[(P,c,x)for (P,c),Y in M.items()for x in Y];A=[(ten(P|8,x,b) if False else 0)^(sum(x<<(b*j)for j in range(4)if (P|8)>>j&1) if c in (0,2)else 0)^(sum(x<<(b*j)for j in range(4)if (P|8)>>j&1)<<(4*b)if c in (1,2)else 0) for P,c,x in T0]
 Csyn=fk(A);eta=8*b-rank(A);assert len(Csyn)==13*b-S+eta
 W=[(l,i)for i in range(3)for l in L];ww=[[sum(1<<j for j,row in enumerate(O)if row[c][0]>>i&1)&l for l,i in W]for c in range(3)]
 K=fk([red(x,L0)|(red(y,L0)<<o) for x,y in zip(ww[0],ww[1]) for L0 in (basis(L),)])
 V=[[xor(x for j,x in enumerate(ww[c])if z>>j&1)for z in K]for c in range(3)]
 J=rank(x|(y<<o)for x,y in zip(V[0],V[1]));d=b-J
 # explicitly rebuild syndrome elements from K′ to prove image inclusion in test data
 v0=[]
 for z in K:
  Wc=[xor(x for i,x in enumerate(ww[c])if z>>i&1)for c in range(3)]
  for ell in (1,2,4):
   cc=0
   for P,c in M:
    w=xor(l for i,l in enumerate(L)for j in range(3)if (P>>j&1)and (z>>(j*b+i)&1))^Wc[c]
    if not ((ell&P).bit_count()%2):w=0
    w0=coord(L,w);assert w0 is not None
    u=coord(M[P,c],w0);assert u is not None
    for k in range(len(M[P,c])):
     if u>>k&1:cc^=1<<sum(len(M[key])for key in list(M)[:list(M).index((P,c))])+k
   assert xor(x for i,x in enumerate(A)if cc>>i&1)==0;v0.append(cc)
 assert rank(v0)>=3*J
 CP=[fi(L,null([1<<j for j,row in enumerate(O)if P in [q for q,x in row]],o))for P in range(1,8)];assert all(red(x,basis(C))==0 for U0 in CP for x in U0)
 cp=sum(map(len,CP))-rank(sum((list(U0)for U0 in CP),[]));assert cp<=3*cl
 assert 3*J<=len(Csyn)<=3*J+delta+cl+cp
 print(tag,'b,c,δ,J,d,Csyn,eta,CP,bonus',b,cl,delta,J,d,len(Csyn),eta,cp,3*d,'S',S,'lower',13*b-3*J+eta-delta-cl-cp)
 # improved SG check
 k=5*m-len(T);ll=m-rank(x for row in O for p,x in row);sigma1=o-3*m+len(Dsum);sigma2=sum(map(rank,D))-len(Dsum);sigma3=sum(rank(Pi)-rank(D[c])-len(Y[c])for c in range(3));assert m>=16*k+17*ll+8*(sigma2+sigma3)-sigma1-10*delta-cl-cp+3*d+eta
if __name__=='__main__':
 for tag in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','c_positive.json','dual-shrink.json','normal-counter.json','normal-circuit.json','weight-counter.json','left1-actual.json','left2-actual.json','left1-positive.json','left2-positive.json','eta-scalar13.json'):
  m,T=load(tag);calc(T,m,tag)
