"""Integer certificate. No LP solver required."""
names="m k g d e q D u mu rho K L M t eta".split()
def row(**kw):return tuple(kw.get(n,0)for n in names)
R={
'I1':row(m=2,k=-19,g=-7,d=-6,e=-6,K=1),
'I2':row(m=1,k=-9,g=-3,d=-3,e=-3,rho=1),
'P1':row(D=13,u=-13,eta=6,t=12,K=-1),
'P2s':row(D=13,u=-15,M=2,t=2,eta=3,K=-1),
'A':row(D=11,u=7,mu=-3,K=-2),
'R0':row(L=1,rho=-3),
'E1':row(u=3,L=-1,t=-1,eta=-1),
'E2':row(L=2,M=-1,eta=-1),
'Dcap':row(g=1,d=1,q=1,D=-1),
'qcap':row(g=1,d=1,q=-1),
'F4e':row(D=26,u=-21,t=9,eta=12,K=-2),
'g':row(g=1),'e':row(e=1),'mu':row(mu=1)}
co={'I1':1905,'I2':11250,'P1':103,'P2s':660,'A':145,'R0':3750,'E1':6390,'E2':1320,'Dcap':22590,'qcap':22590,'g':1905,'e':45180,'mu':435,'F4e':426}
target=row(m=15060,k=-137445)
def identity(c):
 return tuple(sum(c.get(j,0)*r[i]for j,r in R.items())for i in range(len(names)))
assert all(x>=0 for x in co.values()) and identity(co)==target
print('integer certificate 15060m >= 137445k; equivalently 9163R >= 44811m')
assert 44811*3401>16632*9163
print('strictly improved 16632/3401')
# New scalable arithmetic extreme: multiply normalized m/k solution by 7028.
p=dict(zip(names,[64141,7028,0,483,0,483,966,810,0,560,8148,1680,2880,270,480]))
for name in R:
 assert sum(p[n]*z for n,z in zip(names,R[name]))==0,name
print('new equality profile',tuple(p[n]for n in names))
# It still obeys the auxiliary constraints (not used as inputs).
assert p['u']==3*p['t'] and p['M']<4*p['u']
bad=dict(co);bad['F4e']=0
assert identity(bad)!=target
bad=dict(co);bad['E1']+=1
assert identity(bad)!=target
print('both corrupted certificates rejected')
