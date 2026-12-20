from planes import *
def weak(s,k):
 if k==1:
  yield (s,);return
 for a in range(s+1):
  for y in weak(s-a,k-1):yield (a,)+y
def budgets(R,F,s):
 C=basis(F); vals={0:0}
 for j,v in enumerate(C): vals.update({u^v:x^(1<<j) for u,x in list(vals.items())})
 hit=lambda x,z:(x&z).bit_count()%2
 A={z:fact(sum((R.get(u,[]) for u in F if hit(vals[u],z)),[])) for z in range(1,8)}
 rr={z:len(a) for z,a in A.items()}
 upper={}
 for u in range(1,8):
  z=[z for z in range(1,8) if not hit(z,u)]
  fl=max(len(basis([t[i] for j in z for t in A[j]])) for i in [0,1])
  upper[u]=s-max(fl,max(rr[j] for j in z),(sum(rr[j] for j in z)+1)//2)
 slack=4*s-sum(rr.values())
 assert 0<=slack<=3
 out=[]
 for e in weak(slack,7):
  h=[0]+[rr[z]+e[z-1] for z in range(1,8)]
  d=[sum(h[z] for z in range(1,8) if hit(u,z))-2*s for u in range(1,8)]
  if any(x<0 or x%2 or x//2>upper[i] for i,x in enumerate(d,1)):continue
  out.append({u:d[vals[u]-1]//2 for u in F})
 return out
if __name__=="__main__":
 out=[]
 for p,l,d,n,win in json.load(open("planes.out.json")):
  G=collections.defaultdict(list)
  for u,v,w in induced(read(p),l,d):
   if all((u,v,w)):G[u].append((v,w))
  R={u:fact(g) for u,g in G.items()}
  for F,s,lb,supp in win:
   assert lb==s-1
   N=budgets(R,F,s-1)
   if N:out.append([p,l,d,F,s,N])
 print("remaining windows",len(out),"support budgets",sum(len(x[-1]) for x in out),flush=True)
 for x in out[:3]:print(x)
 json.dump(out,open("counts.out.json","w"))
