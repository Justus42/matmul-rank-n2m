from halfmodel import *
def targetC(m):return [XOR(ten(1<<(2*i+j),1<<(i*m+k),3*m)for i in range(3))for j in range(2)for k in range(m)]
def capC(Q,m):
 S=basis(targetC(m)+[ten(a,c,3*m)for a,b,c in Q]);N=null(S,18*m);P=[]
 for a in range(1,64):
  equations=[XOR((s>>(i*3*m))&((1<<(3*m))-1)for i in range(6)if a>>i&1)for s in N]
  P.extend((a,c)for c in null(equations,3*m))
 SP=basis(ten(a,c,3*m)for a,c in P)
 tc=targetC(m)
 print('C augmented dim',len(S),'C saturated products',len(SP),'target cap',len(tc)+len(SP)-rank(tc+SP),'row caps',[m+len(SP)-rank(SP+tc[j*m:(j+1)*m])for j in range(2)])
if __name__=='__main__':
 R=(11,51,56);U=(25,38,63);m,T,_=construction(R,U);Y,_=search();capC(T+Y,m)
