from c_completion2 import *
def acol(a):return tuple(sum(((a>>(2*i+j))&1)<<i for i in range(3))for j in range(2))
def uparts(Q,m):
 return [ten(p,b,2*m)for a,b,c in Q for p in (acol(a) if cross(*acol(a)) else (acol(a)[0] or acol(a)[1],))]
def allowed(a,m,Uold,M):
 p,q=acol(a);alpha=en([((p>>i)&1)^(((q>>i)&1)*2)for i in range(3)])
 Vmaps=[sum(((1<<j)>>(i*m+k)&1)<<(i*2*m+l*m+k)for i in range(3)for k in range(m)for l in range(2)if c>>l&1)for c in ((1,2)if cross(p,q)else (int(bool(p))+2*int(bool(q)),))for j in range(3*m)]
 cs=(1,2)if cross(p,q)else (int(bool(p))+2*int(bool(q)),)
 rows=[]
 for l,c in enumerate(cs):
  rows.extend(sum(((u&Vmaps[l*3*m+j]).bit_count()%2)<<j for j in range(3*m))for u in Uold)
 # alpha_i w constraints, if Ω new w=0.
 if cross(p,q):rows+=M
 else: rows.extend(Blin(M,h)for h in null([alpha,sc(alpha,2)],6))
 return null(rows,3*m)
def main():
 R=(11,51,56);U=(25,38,63);m,T,_=construction(R,U);Y,_=search();Q=T+Y;_,M=local_lift(T,R,U,m)
 Uold=uparts(Q,m);assert rank(Uold)==17
 V0=vrows(Q,m);assert rank(V0)==17
 allowedCs={a:allowed(a,m,Uold,M)for a in range(1,64)}
 print('C complement admissible dims O/Y',Counter((bool(cross(*acol(a))),len(cs))for a,cs in allowedCs.items()))
 VO=[];VY=[]
 for a,cs in allowedCs.items():
  (VO if cross(*acol(a))else VY).extend(vrows([(a,0,c)for c in cs],m))
 assert all(not ((u&v).bit_count()%2)for u in Uold for v in VO+VY)
 print('span V new O/Y/all versus required',rank(VO),rank(VY),rank(VO+VY),31)
 print('new Omega label base dims nonzero',[(a,len(cs))for a,cs in allowedCs.items()if cross(*acol(a))and cs])
 # capacity bound at most14 Omega+17 Y (rather than arbitrary counts)
 if rank(VO)<14: print('exact gate: rank Omega part below14')
 # test genuine 79: V_new U_old zero because whole flat epsilon0, controls
if __name__=='__main__':main()
