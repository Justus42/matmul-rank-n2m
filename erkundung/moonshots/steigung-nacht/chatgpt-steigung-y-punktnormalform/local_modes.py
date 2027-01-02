from check import *
# Local expanded scalar block: A inner directions 1,2,3, B1=(x+y,z),B2=(y,x+z),B3=(y,z), x,y,z independent.
s=1;m=3;P=1;a=[1,2,3];B=[(1^2)|(4<<m),2|((1^4)<<m),2|(4<<m)]
M=[ten(a0,b,2*m)for a0,b in zip(a,B)];assert rank(M)==3 and Blin(M,7)==ten(1,1,2*m)^ten(2,1<<m,2*m)
# Pfad rows swapped; left scalar at colour c indicates a dot v_c.
D=[[]for c in range(3)];rows=[]
for a0,b in zip(a,B):
 p=a0&1;q=a0>>1;x=b>>m;y=b&7;row=[p*x,q*y,(p^q)*(x^y)];rows.append(row)
 for i,x in enumerate(row):D[i].append(x)
assert [rank(d)for d in D]==[1,1,1] and rank(sum(D,[]))==3 and rank(sum(x<<(3*i)for i,x in enumerate(t))for t in rows)==2
print('local scalar triple q=3,s=1,e=1, D_c=1,1,1, direct right dim3, target coeff dim1, colour coupling1')
