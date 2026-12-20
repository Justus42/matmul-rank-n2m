from shared import *
def pencil(P):
 G=collections.defaultdict(list)
 for u,v,w in P:
  if all((u,v,w)):G[u].append((v,w))
 R={u:fact(g) for u,g in G.items()}
 S={u:len(R.get(u,[])) for u in range(64)}
 F=lambda i:R.get(i,[])
 for a,b in itertools.combinations(range(1,64),2):
  c=a^b
  if c<b:continue
  if sum(x>0 for x in (S[a],S[b],S[c]))<2:continue
  ga,gb,gc=F(a),F(b),F(c)
  P0,P1,P2=[fact(x+y) for x,y in [(ga,gb),(gb,gc),(gc,ga)]];pair=list(map(len,[P0,P1,P2]))
  s=sum([S[a],S[b],S[c]])
  if max(max(pair),(sum(pair)+1)//2,len(basis([v for v,w in P0+P1])),len(basis([w for v,w in P0+P1])))<s:
   print("window",a,b,c,[S[a],S[b],S[c]],pair)
   return True
 return False
for i in range(6):
 p=f"s{i}.json";S=read(p)
 print(i,sum(pencil(induced(S,l,d)) for l,d in read_cuts(p)["best"]))
