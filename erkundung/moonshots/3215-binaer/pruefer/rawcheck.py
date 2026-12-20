from cut import *
import hashlib
for i in range(6):
 p=f"s{i}.json";S=read(p)
 L=collections.defaultdict(set);D=collections.defaultdict(set)
 for j,(u,v,w) in enumerate(S):
  if (l:=ray(v,2)):L[l].add(j)
  if (d:=ray(w,3)):D[d].add(j)
 H=collections.Counter()
 for l,x in L.items():
  n=0
  for d,y in D.items():
   if (l&d).bit_count()%2:H[79-len(x|y)]+=1;n+=1
  H[79-len(x)]+=32768-n
 for d,y in D.items():
  H[79-len(y)]+=32768-sum((l&d).bit_count()%2 for l in L)
 H[79]+=(65535-len(L)-len(D))*32768+sum((l&d).bit_count()%2 for l in L for d in D)
 assert sum(H.values())==65535*32768
 P=json.load(open(p+".best"));assert len(P)==75;verify(P,15)
 print(p,hashlib.sha256(str(sorted(S)).encode()).hexdigest()[:12], sorted(H.items()),flush=True)
