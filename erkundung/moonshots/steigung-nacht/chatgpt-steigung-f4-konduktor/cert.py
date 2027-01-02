"""Integer certificate for the new slope, no optimizer."""
names="m k g d e q D u mu rho K L M t eta v delta".split()
def row(**kw):return tuple(kw.get(n,0)for n in names)
R={
'I1':row(m=2,k=-19,g=-7,d=-6,e=-6,K=1),
'I2':row(m=1,k=-9,g=-3,d=-3,e=-3,rho=1),
'A':row(D=11,u=7,mu=-3,K=-2),
'R0':row(L=1,rho=-3),'E1':row(u=3,L=-1,t=-1,eta=-1),'E2':row(L=2,M=-1,eta=-1),
'Dcap':row(g=1,d=1,q=1,D=-1),'qcap':row(g=1,d=1,q=-1),
'g':row(g=1),'e':row(e=1),'mu':row(mu=1),'delta':row(delta=1),
'F4v':row(D=26,u=-26,t=9,v=5,eta=12,K=-2),
'Vcap':row(u=1,v=-1),
'F4exact':row(D=13,u=-13,t=15,v=-1,eta=6,K=-1,delta=-1),
'P2union':row(D=195,u=-210,M=30,t=-36,v=-4,eta=45,K=-15,delta=7)}
co={'I1':99351,'I2':565110,'A':9723,'R0':188370,'E1':317730,'E2':64680,'Dcap':1145718,'qcap':1145718,'g':99351,'e':2291436,'mu':29169,'F4v':15149,'Vcap':49854,'F4exact':17267,'delta':2175,'P2union':2156}
def identity(c):return tuple(sum(c.get(j,0)*r[i]for j,r in R.items())for i in range(len(names)))
target=row(m=763812,k=-6973659)
assert all(x>=0 for x in co.values()) and identity(co)==target
assert 763812==63*12124 and 6973659==63*110693
assert 541341==5*110693-12124 and 541341*9163>44811*110693
print("integer certificate 12124 m >= 110693 k; equivalently 110693 R >= 541341 m")
p=dict(zip(names,[110693,12124,0,849,0,849,1698,1350,0,970,14064,2910,5130,450,690,1350,0]))
for name in R:assert sum(p[n]*z for n,z in zip(names,R[name]))==0,name
print("new equality profile",tuple(p[n]for n in names))
for name in ('P2union','F4exact'):
 bad=dict(co);bad[name]=0
 assert identity(bad)!=target
print("two corrupted certificates rejected")
