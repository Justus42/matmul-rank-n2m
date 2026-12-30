import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pairgap import *
H=Counter();E=defaultdict(list)
for i,(z,r) in enumerate(readforms()):
 if z[0]=='new':continue
 _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7])
 I_R=basis(tensor(p,v,5)for p,q in FR2 for v in set(M[p])&set(M[q]));d=len(U)-len(I_R)
 H[z[1],d]+=1;E[z[1],d].append(i)
 assert K<=12
print('inactive quotient codimensions',sorted(H.items()))
print('codim 1',sorted((k,tuple(v))for (k,d),v in E.items() if d))
assert H=={(0,0):152,(1,0):48,(1,1):6,(2,1):5}
