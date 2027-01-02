from k4_search import *
from pilot import direct

def Dspaces(T,m):
 D=[[]for c in range(3)]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  for c0,(p0,x0) in enumerate([(p,x),(q,y),(p^q,x^y)]):D[c0].append(ten(p0,x0,m))
 return list(map(basis,D))
def points(D,m):
 Ns=[null(d,3*m)for d in D]
 return {(p,c):null([XOR((a>>(j*m))&((1<<m)-1)for j in range(3)if p>>j&1)for a in Ns[c]],m)for p in range(1,8)for c in range(3)}
def test79():
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];m=16;assert brent(T,m);D=Dspaces(T,m);P=points(D,m);print('79 D,ranks point sums',[len(d)for d in D],[[len(P[p,c])for p in range(1,8)]for c in range(3)])
forbid={}
if __name__=='__main__':test79()

def satpoints(P,m):
 D=[basis(ten(p,x,m)for p in range(1,8)for x in P[p,c])for c in range(3)]
 B=basis(sum(D,[]));nn=len(B);P0=[]
 P1={k:v for k,v in P.items()}
 # P may be only a generating family; saturated points can only grow, so recompute exactly
 P=points(D,m)
 for n,fr in FR:
  X,Y,Z=[P[p,c]for c,p in enumerate(fr)];L=X+Y+Z
  for v in Bker(L):
   x=Blin(X,v&((1<<len(X))-1));y=Blin(Y,(v>>len(X))&((1<<len(Y))-1))
   q=ten(fr[0],y,m)
   for vv in sorted(B,reverse=True):
    if q>>(vv.bit_length()-1)&1:q^=vv
   if q:B.append(q);P0.append([(fr[0],x),(fr[1],y),(fr[2],x^y)])
 return len(B)-nn,3*m-nn,D,P0

def hyp(T,m,tag):
 D=Dspaces(T,m);P=points(D,m);print(tag,'dims',list(map(len,D)),'point sum',sum(map(len,P.values())),flush=True);cnt=Counter();best=None;tests=0
 for (p,c),B in P.items():
  d=len(B)
  for f in range(1,1<<d):
   X=[Blin(B,h)for h in null([f],d)];Q=dict(P);Q[p,c]=X
   r,k,Ds,Ts=satpoints(Q,m);cost=3*m+sum(map(len,Ds));cnt[(k-r,cost)]+=1;tests+=1
   if r==k:
    print('HYP SUCCESS',tag,m,cost,'p,c,f',p,c,f,'ranks',r,k,flush=True);json.dump({'m':m,'terms':Ts,'D':Ds},open('hypcounter.json','w'));return True
 print('hyp tests',tests,'hist',dict(cnt),flush=True);return False
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];assert brent(T,16)
 hyp(T,16,'79');hyp(direct(T,16,T,16),32,'79+79')
 J=json.load(open('k4-actual.json'));hyp(J['terms'],J['m'],'109')
