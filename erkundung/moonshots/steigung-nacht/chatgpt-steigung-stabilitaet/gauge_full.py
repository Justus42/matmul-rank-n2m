from gauge_hom import *
def dual_matrix(P):
 return [sum(int(Blin(P,1<<i)>>j&1)<<(i)for i in range(len(P)))for j in range(len(P))]
def inverse(P):return [Bcoords(list(P),1<<j)for j in range(len(P))]
def rotate(T,m,P,Q):
 # A' columns P A Q; B' inner Q^-1; C' outer P^-T.
 Qi=inverse(Q);PiT=dual_matrix(inverse(P));
 def Bmap(b,R):return XOR(ten(R[i],(b>>(i*m))&((1<<m)-1),m)for i in range(len(R)))
 TT=[]
 for a,b,c in T:
  x=sum(((a>>(2*i))&1)<<i for i in range(3));y=sum(((a>>(2*i+1))&1)<<i for i in range(3));z=[Blin(P,Blin([x,y],j))for j in Q]
  A0=sum(((z[j]>>i)&1)<<(2*i+j)for i in range(3)for j in range(2));TT.append((A0,Bmap(b,Qi),Bmap(c,PiT)))
 return TT
if __name__=='__main__':
 R=(11,51,56);U=(25,38,63);m,T,_=construction(R,U);Y,_=search();Q0=T+Y
 GL3=[M for M in itertools.product(range(1,8),repeat=3)if rank(M)==3];GL2=[M for M in itertools.product(range(1,4),repeat=2)if rank(M)==2]
 for A,d,tag in [(unit(1),1,'naive')]+[(lambda a,b:(a,b,str(f)))(*load(f))for f in sorted(Path('.').glob('3x2x*.json'))]:
  cnt=Counter();examples=[]
  for P,Q in itertools.product(GL3,GL2):
   TT=rotate(A,d,P,Q)
   if not cnt:assert brent(TT,d)
   labs=set(a for a,b,c in TT);missing=[(a,b,c)for a,b,c in Q0 if a not in labs]
   dims=[rank((x>>(j*m))&((1<<m)-1)for a,b,c in missing for x in [b if d0==2 else c]for j in range(d0))for d0 in [2,3]]
   h=tuple(0 if dims[l-2]==m else len(rawhom(Q0,m,TT,d,l))for l in [2,3])
   cnt[h]+=1
   if any(h)and len(examples)<2:examples.append((P,Q,h))
  print(tag,'all gauges reverse raw Hom B/C',dict(sorted(cnt.items())),'examples',examples)
