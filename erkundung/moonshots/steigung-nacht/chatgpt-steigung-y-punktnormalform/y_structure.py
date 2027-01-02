from check import *
from framebase import gadget
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def red(x,B):
 for b in sorted(B,reverse=True):
  if x>>(b.bit_length()-1)&1:x^=b
 return x
def run(T,m,tag):
 assert brent(T,m);r=len(T);k=5*m-r;O=[];Y=[];DD=[[],[],[]];P=[[],[]];X=[[],[]]
 C=basis([sum(((c>>j)&1)<<i for i,(a,b,c) in enumerate(T))for j in range(3*m)]);K=null(C,r)
 for i,(a,b,c) in enumerate(T):
  p=sum((a>>(2*j)&1)<<j for j in range(3));q=sum((a>>(2*j+1)&1)<<j for j in range(3));x=b>>m;y=b&((1<<m)-1);P[0].append(p);P[1].append(q);X[0].append(x);X[1].append(y);row=[(p,x),(q,y),(p^q,x^y)];
  for j,(P0,X0)in enumerate(row):DD[j].append(ten(P0,X0,m))
  if cross(p,q):O.append(i)
  else:Y.append((i,p or q,0 if not p else 1 if not q else 2,b))
 om=sum(1<<j for j in O);Eps=len(O)-m-k;U=null(C+[1<<i for i in range(r)if not om>>i&1],r);u=len(U);T_Y=basis(null(K+[1<<i for i in O],r));v=r-3*m;D=Eps-u;assert len(T_Y)==v-D
 pcols=[[sum((a>>j&1)<<i for i,a in enumerate(pp))for j in range(3)]for pp in P];alph=[bits(p,r)^sc(bits(q,r),2)for p,q in zip(*pcols)];xcols=[[sum((a>>j&1)<<i for i,a in enumerate(pp))for j in range(m)]for pp in X];rho=[bits(p,r)^sc(bits(q,r),2)for p,q in zip(*xcols)]
 g=v-gf_rank([prod(a,x)for a in alph for x in rho]);Cspace=gfbase([prod(a,bits(z,r))for a in alph for z in K]);d=len(Cspace)-3*m-g;q=len(O)-len(Cspace)+gf_rank([proj(z, [i for i in range(r)if not om>>i&1])for z in Cspace.values()]);dO=D-g-q;h=d-dO
 # output W at F4 and its projection; Y target contains almost invariant L_Y
 yp=[sum(1<<i for i,P0,c,b in Y if P0>>j&1)for j in range(3)];L=Bker([sum(red(p&z,T_Y)<<(r*j)for j,p in enumerate(yp))for z in T_Y]);L=[Blin(T_Y,h0)for h0 in L];independent=rank(ten(a,b,2*m)for a,b,c in T)==r
 if independent:assert len(T_Y)-len(L)==h,(tag,h,len(T_Y),len(L))
 # stable local target decomposition
 Tloc=[];ls=[];ep=[];yc=[]
 for p in range(1,8):
  ids=[i for i,P0,c,b in Y if P0==p];B_P=null(K+[1<<i for i in range(r)if i not in ids],r);Tloc+=B_P;ls.append(len(B_P));ep.append(len(ids)-2*len(B_P));yc.append([sum(1<<i for i,P0,cc,b in Y if P0==p and cc==c)for c in range(3)]);assert ep[-1]>=0
 if independent:assert len(T_Y)-len(Tloc)<=7*h
 # E_c as target coefficients; E_c direct; rank of residue (D_c mod E_c) <= intrinsic generic h_gen, here tested stronger using h_F4.
 Cperp=null(C,r);Es=[]
 for c,pp in enumerate(pcols+[ [a^b for a,b in zip(*pcols)] ]):
  Es.append(Bker([sum(red(a&z,C)<<(r*j)for j,a in enumerate(pp))for z in C]));
 Erows=[[Blin(C,z)for z in e]for e in Es];assert rank(sum(Erows,[]))==sum(map(len,Erows))
 # M(w) target output matrix via mixed product p*y.
 Eout=[[XOR(ten(P[0][i],X[1][i],m)for i in range(r)if z>>i&1)for z in e]for e in Erows];res=[rank(e+d)-rank(e)for e,d in zip(Eout,DD)];assert max(res)<=g+d,(tag,res,g,d)
 xi=sum(rank(d)for d in DD)-rank(sum(DD,[]));sig3=2*Eps-xi-(len(O)-(3*m-rank(sum(DD,[]))));
 print(tag,'g,d,q,dOm,δYh',g,d,q,dO,h,'local deficit',len(T_Y)-len(Tloc),'sig3,xi',sig3,xi,'Yslack',sum(ep),'independent',independent,'L deficit (measured)',len(T_Y)-len(L),'Wresidue',res,'E dims',list(map(len,Erows)))
 if independent and not(h or sig3 or xi):
  # local normal form dimensions, and exact 1/2 degree Y indices
  triple=0;zero=0
  for p,s0,e0,groups in zip(range(1,8),ls,ep,yc):
   ids=[i for i,P0,c,b in Y if P0==p];Bs=[T[i][1]for i in ids];assert rank(Bs)==len(ids)
   Z=null(K+[1<<i for i in range(r)if i not in ids],r);ranks=[rank(z&ss for z in Z)for ss in groups];trip=sum(ranks)-2*s0;assert 0<=trip<=e0;triple+=trip;zero+=e0-trip
  print('  exact point modes: pairs',sum(ls)-triple,'triples',triple,'zero terms',zero,'width',sum(ls),'Y indices1,2',sum(ls)-triple,triple)
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];run(T,16,'actual79');run(gadget(T,16),16,'gadget86');TT,mm=moving();run(TT,mm,'nonminimal121');from transpose_lift9 import build,M;run(build(M,6),6,'exotic46');run(json.load(open('twist_counter.json')),8,'counter77');run(json.load(open('q_example12.json')),16,'q_example')
