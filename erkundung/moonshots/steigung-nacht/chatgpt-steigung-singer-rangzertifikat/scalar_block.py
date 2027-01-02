from scalar import *
H=ker([en(val(f,j)for f in M)for j in range(14)])
const=[en([1]*7+[0]*7),en([0]*7+[1]*7)]
assert len(H)==5 and rank(H+N+const)==5
print('H=M^perp: two orbit constants and three normal coordinates')
assert [rank(coeff(N,w))for w in range(7)]==[0,1,1,0,1,0,0]
tau=[]
for w in (3,5,6):
 x=next(iter(base(coeff(Q,w)).values()))
 assert val(x,0) and val(x,1)==1
 tau.append(IV[val(x,0)])
assert len(set(tau))==3
print('normal weights 1,2,4; distinct Q linking factors at 3,5,6',tau)
