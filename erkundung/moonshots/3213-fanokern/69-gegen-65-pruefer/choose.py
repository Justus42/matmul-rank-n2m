from makecases import *
A,D=inputs()
def fibers(P):return {a:set(b for u,b,c in P if u==a) for a,b,c in P}
P=sorted(json.load(open('whole.json')),key=lambda z:(z[-1]['intersections'],z[-1]['same_products']),reverse=True)
record=[]
with open('whole-input.txt','w') as f:
 for i,(X,Y) in enumerate([([1,2,4],[1,2])]+[(x,y) for x,y,z in P[:8]]):
  C=transform(A,X,Y);V=B(products(C+D));co=coord([v for j,v in V])
  A0,D0=fibers(C),fibers(D);ks=sorted(A0.keys()|D0.keys());F=[]
  for a in ks:
   W=[B(embed(a,b,26) for b in Z) for Z in (A0.get(a,set()),D0.get(a,set()))]
   opts=list(dict.fromkeys([(),tuple(sorted(co(x) for k,x in W[0])),tuple(sorted(co(x) for k,x in W[1]))]))
   def priority(a):
    s=B(embed(u,b,26) for u,bb,c in C+D if u!=a for b in [bb])
    return len(B(R(v,s) for v in T))
   F.append((a,opts,priority(a)))
  F.sort(key=lambda x:(-x[2],len(x[1]),-max(map(len,x[1]))))
  print(i,len(F),file=f);print(*(write128(co(t)) for t in T),file=f)
  for a,O,z in F:
   print(len(O),file=f)
   for L in O:print(len(L),*(write128(x) for x in L),file=f)
  record.append([X,Y,[x[0] for x in F],[v for j,v in V],[x[1] for x in F]])
json.dump(record,open('whole-input.json','w'))
