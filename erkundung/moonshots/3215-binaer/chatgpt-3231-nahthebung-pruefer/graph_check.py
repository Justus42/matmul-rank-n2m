from graph_search import *
def verify(P,Q,R):
 # removing any one label constraint cannot enlarge the all-good space
 rows={a:[prod(f,x,30) for f in orthbasis(Ls[a],9) for x in pts] for a,(K,pts) in R.items()}
 r=len(basis(sum(rows.values(),[])))
 num=sum(len(k) for k,x in R.values())
 minr=min(len(basis(sum([v for b,v in rows.items() if b!=a],[]))) for a in rows)
 relspace=kernel(sum([x[0] for x in R.values()],[]))
 G=orthbasis(sum(rows.values(),[]),270)
 seaml=[]
 for g in G:
  lift=[]
  for a,(K,pts) in R.items():
   for x in pts:
    e=sum(dot((g>>(i*30))&((1<<30)-1),x)<<i for i in range(9))
    b=next(b for b in range(4) if qv(prod(a,b,2))==e)
    lift.append(prod(a,b,2))
  seaml.extend(comb(lift,r) for r in relspace)
 return num,len(R),len(G),r-minr,len(basis(seaml))
if __name__=='__main__':
 hist=collections.Counter()
 for i in [0,2,3,4,5]:
  S=load(i);test(S,16)
  for j in range(16):
   v=verify(*priv(S,j));hist[v]+=1
   print(i,j,*v)
 print("TOTAL",hist)
 # an HK5 direct sum on 15 coordinates, using source integer factors mod2
 from itertools import chain
 ps=json.load(open('hk5.json'))['products']
 S=[tuple(sum((int(v)%2)<<i for i,v in enumerate(chain.from_iterable(t[k]))) for k in ('u','v','w')) for t in ps];test(S,5)
 def lift(x,m,n,shift):return sum(1<<(i%m+shift+(i//m)*n) for i in bititer(x))
 W=[(a,lift(b,5,15,shift),lift(c,5,15,shift)) for shift in [0,5,10] for a,b,c in S];test(W,15)
 P=basis(encode(W,15));Q=orthbasis(coordinates(P,targets(15)),75);R={}
 for a in range(1,64):
  i=(a&-a).bit_length()-1
  K=kernel([p^prod(a,(p>>(i*30))&((1<<30)-1),30) for p in P])
  if K:
   pts=[sum(dot(q,x)<<j for j,q in enumerate(Q)) for x in K]
   R[a]=(K,pts)
 print("HK5x3",verify(P,Q,R))
