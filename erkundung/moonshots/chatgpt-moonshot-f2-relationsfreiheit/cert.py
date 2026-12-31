"""Pure integer verification; no numerical LP solver."""
from fractions import Fraction
V='m k g d e q D u rho mu t K L M eta'.split()
def row(**kw): return tuple(kw.get(v,0) for v in V)
R={
'I1': row(m=2,k=-19,g=-7,d=-6,e=-6,K=1),
'I2': row(m=1,k=-9,g=-3,d=-3,e=-3,rho=1),
'QP1':row(D=13,u=-13,eta=6,t=12,K=-1),
'QP2':row(D=13,u=-7,t=2,eta=3,K=-1),
'rank':row(L=1,rho=-3),
'eta1':row(u=3,L=-1,t=-1,eta=-1),
'eta2':row(L=2,M=-1,eta=-1),
'cover':row(L=7,M=7,rho=-21,u=-11),
'D-u':row(D=1,u=-1),
'A*-D':row(g=1,d=1,q=1,D=-1),
'qmax':row(g=1,d=1,q=-1),
'g':row(g=1),'e':row(e=1)}
W=dict(zip(R,[511,3744,52,459,1101,1542,147,21,506,7149,7149,511,14298]))
def combine(W):return tuple(sum(W[k]*R[k][i] for k in R)for i in range(len(V)))
target=row(m=4766,k=-43405)
assert all(x>=0 for x in W.values())
assert combine(W)==target
print('integer certificate:', combine(W))
# Negative check: one missing cover row no longer verifies target.
assert combine(dict(W,cover=0))!=target
print('countercheck omitted cover: rejected')
# Exact feasible integer-scaled point of the relaxation.
x=(43405,4766,0,252,0,252,504,504,245,0,99,5256,735,792,678)
assert all(sum(a*b for a,b in zip(r,x))>=0 for r in R.values())
assert sum(a*b for a,b in zip(target,x))==0
print('equality profile:',tuple(zip(V,x)))
new=Fraction(212259,43405);old=Fraction(3027,619)
print('slopes:',old,new,'gain',new-old)
assert 5-Fraction(4766,43405)==new>old
print('effective beta:',4+1/(Fraction(43405,4766)-9))
# Compare only the two homogeneous rational slope bounds, not other profile filters.
improved=[(m,-(-old.numerator*m//old.denominator),-(-new.numerator*m//new.denominator)) for m in range(1,10001) if -(-old.numerator*m//old.denominator)<-(-new.numerator*m//new.denominator)]
print('first slope-only improvements:',improved[:8])
print('number of slope-only improvements m<=10000:',len(improved))
