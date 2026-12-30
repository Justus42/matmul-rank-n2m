import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from boundary_more import *
from budget_unfiltered import label_info,minbeta
from pairgap import gap
# Lower bound from combined label geometry (third relation cannot be dropped).
sig=(18,20,8)
assert all(gap(1,(s,))==0 for s in sig)
assert gap(2,sig)==1
print('mutant separate labels: 0; actual joint price:',gap(2,sig))
# Without B10, there is a concrete one-dimensional projected boundary witness.
H,w=test(78,13,(1,2),6)
assert H['pass']==1 and w is not None
z=list(readforms())[78][0];_,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7])
ks=tuple(k[:3]for k in w[2]);info=label_info(Y,ks);b=minbeta(info,-1)
assert sum(b)>25
print('mutant no B10:',w,'minimum beta',b,'sum',sum(b))
