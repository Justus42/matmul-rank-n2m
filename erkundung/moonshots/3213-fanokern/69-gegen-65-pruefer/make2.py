from makecases import *
from random import Random
def filt(G,Bd,X):
 F=[]
 for a,L in G:
  J=ker([R(R(embed(a,b,26),Bd),X) for b in L])
  if J:F.append((a,[reduce(xor,[L[i] for i in bits(j)],0) for j in J]))
 return F
if __name__=="__main__":
 A,D=inputs();Bd=B(products(D));data=json.load(open('pool.json'));nr=0
 with open('cases2.txt','w') as f,open('index2.jsonl','w') as ix:
  for i,(X,Y,S,G,C) in enumerate(data):
   G=[(a,list(map(int,L))) for a,L in G]
   C=[(int(c),len(L)) for c,L in C]
   PL=sorted({tuple(sorted((a,b,a^b))) for (a,v),(b,w) in combinations(C,2)},key=lambda P:(-sum(next((j for b,j in C if b==a),0) for a in P),P))
   rng=Random(13942+i)
   choices=PL[:32]+rng.sample(PL[32:],min(96,len(PL)-32))
   for cz,cy,_ in choices:
    F=filt(G,Bd,B([cz,cy]))
    ext=[v for _,v in B(embed(a,b,26) for a,L in F for b in L)];assert len(ext)==67
    c=coord(ext)
    Gd=[[c(embed(a,b,26)) for b in L] for a,L in F];tt=[c(t) for t in T]
    h=ker([sum(((t>>j)&1)<<i for i,t in enumerate(tt)) for j in range(67)]);assert len(h)==28
    print(nr,len(Gd),len(tt),len(h),file=f);print(*(write128(q) for q in tt),file=f);print(*(write128(x) for x in h),file=f)
    for L in Gd:print(len(L),*(write128(t) for t in L),file=f)
    ix.write(json.dumps([i,cz,cy,ext,F])+'\n');nr+=1
 print('planes',nr)
