import weighted as K
from itertools import product
# pair f at v, g at v^2, linked by d_v^2*g=d_v*f on Ω. On Y independent.
v=(1,2,4);vs=(v,tuple(K.mul(x,x)for x in v));N=[];rows=[]
A=[tuple((a>>j)&1 for j in range(6))for a in range(1,64)]
for aa in A:
 p=aa[::2];q=aa[1::2];a,b=[K.XOR(x for x,y in zip(v,u)if y)for u in (p,q)];d=K.mul(K.mul(a,b),a^b)
 vv=[K.mul(a,a),K.mul(a,b),K.mul(b,b)];vv2=[K.mul(x,x)for x in vv]
 if d:
  cc=[K.mul(x,K.inv(d))for x in vv]+[K.mul(x,K.inv(K.mul(d,d)))for x in vv2]
  rows.append(K.pack(K.mul(x,y)for x in cc for y in aa))
 else:
  rows.append(K.pack(K.mul(x,y)for x in vv+[0]*3 for y in aa));rows.append(K.pack(K.mul(x,y)for x in [0]*3+vv2 for y in aa))
L=K.ker([K.pack(K.unpack(x,36)[j]for x in rows)for j in range(36)]);print('actual pair universal coefficient identities',len(L))
# N slot 3 outer X vectors per slot. Each v_i dot N_j=0. square slots also v_i² dot N=0.
eq=[]
for j in range(6):
 u=vs[j//3];eq.append(K.pack(x if i//3==j else 0 for i,x in enumerate(u*6)))
 if j%3!=1:eq.append(K.pack(x if i//3==j else 0 for i,x in enumerate(tuple(K.mul(x,x)for x in u)*6)))
for h in L:
 a=K.unpack(h,36)
 for row in (0,1):eq.append(K.pack(a[6*k+2*i+row]for k in range(6)for i in range(3)))
Sol=K.ker([K.pack(K.unpack(x,18)[j]for x in eq)for j in range(18)]);print('compatible output scalar space dim',len(Sol))
print('slot projection dimensions',[K.rank([K.pack(K.unpack(x,18)[3*j:3*j+3])for x in Sol])for j in range(6)])
print('first squared output pair parameter rank',K.rank([K.pack(K.unpack(x,18)[:3]+K.unpack(x,18)[6:9])for x in Sol]))
print('both squared pairs rank',K.rank([K.pack(sum((K.unpack(x,18)[3*j:3*j+3]for j in (0,2,3,5)),[]))for x in Sol]))
Om=[]
for aa in A:
 p=aa[::2];q=aa[1::2];a,b=[K.XOR(x for x,y in zip(v,u)if y)for u in (p,q)];d=K.mul(K.mul(a,b),a^b)
 if d:
  cc=[K.mul(x,K.inv(d))for x in (K.mul(a,a),K.mul(a,b),K.mul(b,b))];Om.append(K.pack(cc+[K.mul(x,x)for x in cc]))
print('six Ω coefficient functions rank',K.rank(Om))
