"""Exact certificate of the new sigma3 price, not an LP search."""
from fractions import Fraction as F
exec(open('prior_slope.py').read().split("co={")[0])
names+=['sig3'];R={k:v+(0,)for k,v in R.items()}
R['D2q']=row(D=1,q=-2)
# 76m >= 686k+410u-482D+456q-57 sigma3
R['mixed2']=row(m=76,k=-686,u=-410,D=482,sig3=57,q=-456)
c={'I1':F(323,2478),'I2':F(261,413),'A':F(1,21),'R0':F(87,413),'E1':F(87,413),'Dcap':F(98,59),'qcap':F(60,59),'g':F(323,2478),'e':F(158,59),'mu':F(1,7),'delta':F(29,5782),'F4v':F(87,5782),'Vcap':F(29,413),'F4exact':F(29,5782),'mixed2':F(1,708)}
def combine(c):return tuple(sum(c.get(j,0)*r[i]for j,r in R.items())for i in range(len(names)))
target=tuple(F(1)if n=='m'else -F(3772,413)if n=='k' else F(19,236)if n=='sig3' else 0 for n in names)
assert all(x>=0 for x in c.values()) and combine(c)==target
print('exact certificate: m + (19/236) sigma3 >= (3772/413) k')
prior=F(882847,96696)
assert F(3772,413)>prior
S=(F(3772,413)-prior)/F(19,236)
assert S==F(121501,3215142)
print('at old equality sigma3/k >=',S)
assert 5-F(413,3772)==F(18447,3772)
print('sigma3=0: 3772 R >= 18447 m')
# Negative numerical probes, not a purported Brent profile
c1=dict(c);c1.pop('mixed2');assert combine(c1)!=target
c2=dict(c);c2['g']+=1;assert combine(c2)!=target
print('negative certificate mutations rejected: 2')
