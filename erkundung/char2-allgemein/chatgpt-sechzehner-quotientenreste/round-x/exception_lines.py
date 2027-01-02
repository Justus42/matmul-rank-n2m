from line_cut import *
def aq(a,p):
 k=a.bit_length()-1
 if p>>k&1:p^=a
 return (p&((1<<k)-1))|((p>>(k+1))<<k)
def pat(w,v,m):
 return sum(v<<(m*i)for i in range(10)if w>>i&1)
def masks_for(a):
 W=[]
 for i in range(3):
  # tau target for v: left e_{2i} times right first row, left e_{2i+1} times second
  W.append(sum(1<<(2*j)for j in range(5)if aq(a,1<<(2*i))>>j&1)^sum(1<<(2*j+1)for j in range(5)if aq(a,1<<(2*i+1))>>j&1))
 W=basis(W);assert len(W)==3
 return sorted({red(w,W)for w in range(1024)}-{0})
def calc(T,m):
 ex=defaultdict(list);hist=Counter()
 for a in range(1,64):
  R=basis(sum(b<<(2*m*j)for j in range(5)if aq(a,p)>>j&1)for p,b,c in T)
  for w in masks_for(a):
   K=fk([red(pat(w,1<<i,m),R)for i in range(m)])
   hist[len(K)]+=1
   if K:
    for s in range(1,1<<len(K)):ex[xor(x for i,x in enumerate(K)if s>>i&1)].append((a,w))
 print('patterns',sorted(hist.items()),'exception lines',len(ex),flush=True)
 V=json.load(open('line-cuts.json'));p4={v for d,v in V}
 H=Counter();best={}
 for v,L in ex.items():
  g=sum(rank(w for aa,w in L if aa==a)for a in {a for a,w in L})
  H[v in p4,g]+=1
  best.setdefault((v in p4,g),[]).append(v)
 print('extra generic patterns',sorted(H.items()),flush=True)
 json.dump(best.__str__(),open('exception-summary.json','w'))
 json.dump({str(v):sum(rank(w for aa,w in L if aa==a)for a in {a for a,w in L})for v,L in ex.items()},open('exception-lines.json','w'))
 print('few representatives',{str(k):v[:10]for k,v in best.items()})
 return ex
from collections import defaultdict
if __name__=='__main__':
 m,T=load('s0.json');calc(T,m)
