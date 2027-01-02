from fractions import Fraction
from math import lcm
import numpy as np
from scipy.optimize import linprog
names="m k g d e q D u mu rho K L M t eta".split()
def row(**kw):return tuple(kw.get(n,0) for n in names)
R={
'I1':row(m=2,k=-19,g=-7,d=-6,e=-6,K=1),
'I2':row(m=1,k=-9,g=-3,d=-3,e=-3,rho=1),
'P1':row(D=13,u=-13,eta=6,t=12,K=-1),
'P2':row(D=13,u=-7,t=2,eta=3,K=-1),
'P2s':row(D=13,u=-15,M=2,t=2,eta=3,K=-1),
'A':row(D=11,u=7,mu=-3,K=-2),
'R0':row(L=1,rho=-3),
'E1':row(u=3,L=-1,t=-1,eta=-1),
'E2':row(L=2,M=-1,eta=-1),
'Dcap':row(g=1,d=1,q=1,D=-1),
'qcap':row(g=1,d=1,q=-1),
'Ucap':row(D=1,u=-1),
'Rhocap':row(u=1,rho=-1),
'CV2':row(L=35,eta=-7,rho=-42,u=-22),
'Mu':row(mu=1,u=-2,M=1),
'F4':row(D=39,u=-32,eta=18,t=18,K=-3),
}
for x in names:R['nn_'+x]=row(**{x:1})
def solve(keys):
 A=np.array([R[n] for n in keys])
 obj=np.array(row(m=1)); eq=np.array([row(k=1)])
 res=linprog(obj,A_ub=-A,b_ub=np.zeros(len(A)),A_eq=eq,b_eq=[1],bounds=[(None,None)]*len(names),method='highs')
 print(res.message)
 if not res.success: return
 mult=[Fraction(-x).limit_denominator(10**7) for x in res.ineqlin.marginals]
 C=tuple(sum(v*r[i] for v,r in zip(mult,A)) for i in range(len(names)))
 assert all(v>=0 for v in mult)
 assert C[0]==1 and C[1]<0 and set(C[2:])=={0}, C
 l=-C[1]; print('m/k >=',l, 'R/m >=',5-1/l,float(5-1/l))
 den=lcm(*(x.denominator for x in mult));print('cert',den,l*den,{n:int(v*den) for n,v in zip(keys,mult) if v})
 xx=[Fraction(x).limit_denominator(10000000) for x in res.x]
 assert all(sum(x*v for x,v in zip(xx,R[n]))>=0 for n in keys)
 print('primal',{n:str(x) for n,x in zip(names,xx)})
if __name__=='__main__':
 solve([n for n in R if n!='F4'])
 solve(list(R))
if __name__=='__main__':
 R['F4b']=row(D=13,u=-6,eta=6,K=-1)
 R['F4c']=row(D=13,u=-10,t=4,eta=6,K=-1)
 R['F4d']=row(D=13,u=-4,t=-6,eta=6,K=-1)
 R['F4e']=row(D=26,u=-21,t=9,eta=12,K=-2)
 solve([x for x in R if x not in ('CV2','Mu')])
