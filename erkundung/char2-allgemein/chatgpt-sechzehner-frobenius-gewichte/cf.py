from mrd_certificate import *
def class_operator(Q,d):
 B=boxspaces(Q);offs={};N=0;dirs={}
 for p,c in BX:
  U=B[p,c];offs[p,c]=N;N+=2*len(U);dirs[p,c]=[j for j in range(3)if (1<<j)!=(p&-p)]
 def ev(B0,n,x):
  U=B[B0];z=coord(U,x);assert z is not None
  return sum(z<<(offs[B0]+k*len(U))for k,j in enumerate(dirs[B0])if n>>j&1)
 eq=[ev((fr[0],0),n,x)^ev((fr[c],c),n,x)for(n,fr),U in zip(FR,Q)for x in U for c in (1,2)]
 K=null(eq,N)
 def val(B0,h,x):return sum(((h&ev(B0,1<<j,x)).bit_count()%2)<<j for j in dirs[B0])
 out=[]
 for h in K:
  v=[]
  for(n,fr),U in zip(FR,Q):
   for x in U:
    a,b,c=[val((p,k),h,x)for k,p in enumerate(fr)]
    z=coord([fr[0],fr[2]],a^c);w=coord([fr[1],fr[2]],b^c);assert z is not None and w is not None
    v.append((z^w)>>1)
  out.append(sum(b<<i for i,b in enumerate(v)))
 return basis(out)
def restrict(Q,d,C):
 s=0;Y=[]
 for W in Q:
  c=[(h>>s)&((1<<len(W))-1)for h in C];Y.append([xor(W[i]for i in range(len(W))if h>>i&1)for h in null(c,len(W))]);s+=len(W)
 return Y
def test():
 d,E,Z,obs=scalar();H=[17,34,28];rows=[xor(Z[j]for j in range(6)if a>>j&1)for a in null(H,6)];Q=[inter(W,null(rows,d),d)for W in E];Q,d,obs=compress(Q,d,obs);C=class_operator(Q,d);print('full CF rank',len(C));Qf=restrict(Q,d,C);Q,d,obs=compress(Qf,d,obs);C=class_operator(Q,d);print('Qf CF rank',len(C),'slots',len(sum(Q,[])))
 # supported on a single normal, or single frame
 def section(groups):
  off=[0]
  for U in Q:off.append(off[-1]+len(U))
  caps=[]
  for group in groups:
   K=xor(((1<<off[e+1])-1)^((1<<off[e])-1)for e in group)
   Z=[xor(C[i]for i in range(len(C))if h>>i&1)for h in deps([x&~K for x in C])];caps+=Z
  print('groups',len(groups),'sum CF rank',rank(caps),'local',Counter(map(len,[Z])),'remaining d',rank(sum(restrict(Q,d,caps),[])))
  return caps
 caps=section(NF);section([[e]for e in range(42)])
 print('per normal CF rank ranges',Counter(rank([x&xor(((1<<(3*(e+1)))-1)^((1<<(3*e))-1)for e in ids)for x in caps])for ids in NF))
if __name__=='__main__':test()
