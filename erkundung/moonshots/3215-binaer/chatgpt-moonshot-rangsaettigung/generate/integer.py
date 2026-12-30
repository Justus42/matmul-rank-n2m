from wedge_test import *
def literal(T,F,U,s,z):
 k,D=gauge(F,U);w=32 if z==1 else 48;other=48 if z==1 else 32
 cap=comb(k-1,s);l=comb(k,s);h=comb(k,s+1)
 E={a:ext(k,s,D[a])for a in F};R={a:trans(E[a],h)for a in F}
 C=[0]*(l*other)
 for t in T:
  if t[0] in U:continue
  # precompute col factor coordinates
  V=t[3-z];J=[]
  while V:j=(V&-V).bit_length()-1;J.append(j);V&=V-1
  for i,x in enumerate(E[t[0]]):
   if x:
    y=ten(x,t[z],w)
    for j in J:C[i*other+j]^=y
 X=basis(C)
 return (len(X),cap,(U,s,z,cap,k,E,R,X,basis(trans(C,h*w))))
def allrows(T,F,withwedge=True):
 A=sorted(F-{0});n=len(T);orig=[sum(t[0]==a for t in T)for a in A]
 cons=[];S={frozenset({0})};dim=len(F).bit_length()-1
 for d in range(dim):
  for U in sorted(S,key=lambda x:tuple(sorted(x))):
   c=tuple(int(a not in U) for a in A);r=sum(x*y for x,y in zip(c,orig));best=0;good=[]
   for s in range((dim-d)//2+1 if withwedge else 1):
    for z in (1,2):
     v,cap,test=literal(T,F,U,s,z)
     assert v<=cap*r
     best=max(best,(v+cap-1)//cap)
     if v==cap*r:good.append(test)
   cons.append((U,c,best,good,r))
  S={frozenset(set(W)|{x^v for x in W})for W in S for v in A if v not in W}
 return cons
def rat_witness(rows,A,sol,vals):
 C=np.array([r[1]for r in rows]).T
 w=[Fraction(float(x)).limit_denominator(10000)for x in sol.x]
 def check(w):
  return all(x>=0 for x in w) and all(sum(w[j]*rows[j][1][i]for j in range(len(rows)))<=1 for i in range(len(A)))
 if not check(w):
  import sympy as sp
  J=[j for j,x in enumerate(sol.x)if x>1e-8];I=[i for i in range(len(A))if abs((C@sol.x)[i]-1)<1e-7]
  try:
   X,pars=sp.Matrix([[rows[j][1][i]for j in J]for i in I]).gauss_jordan_solve(sp.Matrix([1]*len(I)))
   if pars.rows:return None
   w=[Fraction(0)]*len(rows)
   for j,x in zip(J,X):w[j]=Fraction(int(x.p),int(x.q))
  except ValueError:return None
 if not check(w):return None
 d=lcm(*(x.denominator for x in w));v=[int(x*d)for x in w]
 return d,v,sum(x*y for x,y in zip(v,vals))
def force_rows(T,F,rows):
 A=sorted(F-{0});n=len(T);C=np.array([r[1]for r in rows]).T;vals=[r[2]for r in rows];cert=[];hist=Counter()
 # For each saturated test, prove count cannot exceed orig. Use its stronger right side alone.
 for j,row in enumerate(rows):
  if not row[3]:continue
  z=vals[:];assert z[j]==row[4];z[j]+=1
  r=linprog(-np.array(z),A_ub=C,b_ub=np.ones(len(A)),bounds=(0,None),method='highs')
  if not r.success or -r.fun<=n+1e-7:hist['not forced']+=1;continue
  q=rat_witness(rows,A,r,z)
  if q is None or q[2]<=q[0]*n:hist['no exact']+=1;continue
  cert.append([j,q[0],[(i,x)for i,x in enumerate(q[1])if x]]);hist['forced']+=1
 return cert,hist
def pins(T,F,rows,cert):
 A=sorted(F-{0});B={a:{z:[1<<i for i in range(32 if z==1 else 48)]for z in [1,2]}for a in A}
 for j,_,_ in cert:
  U,c,r,tests,_=rows[j]
  for _,s,z,cap,k,E,R,V1,V2 in tests:
   D1,D2=piv(V1),piv(V2)
   for a in A:
    if a in U:continue
    for ax,RR,D in ((z,E[a],D1),(3-z,R[a],D2)):
     W=32 if ax==1 else 48
     for x in basis(RR):
      R0=B[a][ax];B[a][ax]=[combvec(R0,k)for k in ker([red(ten(x,y,W),D)for y in R0])]
 V=[ten(a,ten(x,y,48),32*48)for a in A for x in B[a][1]for y in B[a][2]]
 return len(V),rk(V)
if __name__=='__main__':
 T=load('s0');F={a for a in range(64)if not a&16};T=[t for t in T if t[0] in F];print('n',len(T),flush=True)
 for w in [False,True]:
  R=allrows(T,F,w);print('rows',len(R),'sat',sum(bool(r[3])for r in R),flush=True)
  c,h=force_rows(T,F,R);print('forced',h,flush=True)
  if c:print('pins',pins(T,F,R,c),flush=True)
