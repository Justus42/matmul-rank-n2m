from fractions import Fraction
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
'P2union':row(D=195,u=-210,M=30,t=-36,v=-4,eta=45,K=-15,delta=7),
'Singerfull':row(L=17,t=-113,delta=17)}
co={'I1':339741,'I2':1931310,'A':33363,'R0':643770,'E1':1098015,'E2':216030,'Dcap':3916188,'qcap':3916188,'g':339741,'e':7832376,'mu':100089,'F4v':46204,'Vcap':129624,'F4exact':72592,'P2union':7201,'Singerfull':1305}
def identity(c):return tuple(sum(c.get(j,0)*r[i]for j,r in R.items())for i in range(len(names)))
target=row(m=2610792,k=-23836869)
assert all(x>=0 for x in co.values()) and identity(co)==target
assert 2610792==27*96696 and 23836869==27*882847
assert 4317539==5*882847-96696
assert Fraction(4317539,882847)>Fraction(541341,110693)
print('integer certificate 96696 m >= 882847 k; equivalently 882847 R >= 4317539 m')
bad=dict(co);bad['Singerfull']=0
assert identity(bad)!=target
print('negative: removal of Singer row invalidates identity')
