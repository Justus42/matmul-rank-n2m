from fractions import Fraction
from math import gcd
V='m k g d e q D u rho mu t K L M eta'.split()
def row(**kw): return tuple(kw.get(v,0) for v in V)
R={
'I1':row(m=2,k=-19,g=-7,d=-6,e=-6,K=1),
'I2':row(m=1,k=-9,g=-3,d=-3,e=-3,rho=1),
'QP1':row(D=13,u=-13,eta=6,t=12,K=-1),
'QP2':row(D=13,u=-7,t=2,eta=3,K=-1),
'rank':row(L=1,rho=-3),
'eta1':row(u=3,L=-1,t=-1,eta=-1),
'eta2':row(L=2,M=-1,eta=-1),
'A*-D':row(g=1,d=1,q=1,D=-1),
'qmax':row(g=1,d=1,q=-1),
'QP2*':row(D=13,u=-15,M=2,t=2,eta=3,K=-1),
'Alt*':row(D=11,u=7,mu=-3,K=-2),
'g':row(g=1),'e':row(e=1),'mu':row(mu=1)}
W=dict(zip(R,[2112,13680,190,1491,4560,5964,702,26856,26856,351,40,2112,53712,120]))
def comb(W):return tuple(sum(W[k]*R[k][i]for k in R)for i in range(len(V)))
target=row(m=17904,k=-163248)
assert all(x>=0 for x in W.values())
assert comb(W)==target
print('integer certificate:',comb(W))
print('slope:',Fraction(5*163248-17904,163248))
assert Fraction(5*163248-17904,163248)==Fraction(16632,3401)
print('gain vs previous:',Fraction(16632,3401)-Fraction(212259,43405))
print('effective beta:',4+1/(Fraction(3401,373)-9))
# equality point scaled to integer, not a scheme
X=(6802,746,0,51,0,51,102,90,65,0,45,876,195,360,30)
assert all(sum(a*b for a,b in zip(r,X))>=0 for r in R.values())
assert sum(a*b for a,b in zip(target,X))==0
print('equality profile:',tuple(zip(V,X)))
# Both improvements indispensable for this exact certificate.
for k in ('QP2*','Alt*'):
 assert comb(dict(W,**{k:0}))!=target
 print('counterprobe omitted',k,'rejected')
old=Fraction(212259,43405);new=Fraction(16632,3401)
I=[(m,-(-old.numerator*m//old.denominator),-(-new.numerator*m//new.denominator))for m in range(1,10001)if -(-old.numerator*m//old.denominator)<-(-new.numerator*m//new.denominator)]
print('first improvements of homogeneous bounds:',I[:8]);print('number up to 10000:',len(I))
