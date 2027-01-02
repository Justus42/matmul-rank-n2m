from completion_gate import *
from fullc_test import vf

def main():
 Q,L=completeC();m=8
 UI=uparts(Q,m);R=basis(Bker(UI));assert len(R)==4
 V=vrows(L,m);assert rank(V)==48;K=basis(Bker(V));assert len(K)==4
 assert rank([sum(((a&b).bit_count()%2)<<j for j,b in enumerate(K))for a in R])==4
 Vm=[sum(((v>>i)&1)<<j for j,v in enumerate(V))for i in range(48)]
 F=Vm+R;assert rank(F)==52
 U=[]
 for i in range(52):
  x=Bcoords(F,1<<i);assert x is not None;U.append(x&((1<<48)-1))
 assert all(Blin(U,Vj)==1<<j for j,Vj in enumerate(Vm));assert rank(U)==48 and rank(Bker(U)+R)==4
 # t slots, check factorizability with prescribed A
 bad=[];good=[];j=0;badI=[]
 for t,(a,b,c) in enumerate(L):
  p,q=acol(a);pp=p or q
  if cross(p,q):
   x=U[j];y=U[j+1];b0=(x>>( (p&-p).bit_length()-1)*2*m)&((1<<(2*m))-1)
   ok=(x==ten(p,b0,2*m)and y==ten(q,b0,2*m));same=(b0==b and ok);j+=2
  else:
   x=U[j];b0=(x>>((pp&-pp).bit_length()-1)*2*m)&((1<<(2*m))-1)
   ok=(x==ten(pp,b0,2*m));same=(b0==b and ok);j+=1
  (good if ok else bad).append(t)
  if t<15 and not same:badI.append(t)
 print('unique U: pair rank4, UV=I, local kernel exact; A factorization good/bad',good,bad,'old fragment not retained',badI)
 assert len(bad)>0 and len(badI)>0
if __name__=='__main__':main()
