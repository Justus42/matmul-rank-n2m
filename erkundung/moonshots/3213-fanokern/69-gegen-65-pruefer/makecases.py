from liftopt import *
def write128(k):return f'{k>>64} {k&((1<<64)-1)}'
if __name__=="__main__":
 A,D=inputs();Bd=B(products(D));data=json.load(open('pool.json'));nr=0
 with open('cases.txt','w') as f,open('index.jsonl','w') as ix:
  for i,(X,Y,S,G,C) in enumerate(data):
   G=[(a,list(map(int,L))) for a,L in G]
   for cz,active in C:
    F=canon(int(cz),G,Bd)
    ext=[v for _,v in B(embed(a,b,26) for a,L in F for b in L)];assert len(ext)==66
    c=coord(ext)
    Gd=[[c(embed(a,b,26)) for b in L] for a,L in F]
    tt=[c(t) for t in T]
    h=ker([sum(((t>>j)&1)<<i for i,t in enumerate(tt)) for j in range(66)]);assert len(h)==27
    print(nr,len(Gd),len(tt),len(h),file=f);print(*(write128(q) for q in tt),file=f);print(*(write128(x) for x in h),file=f)
    for L in Gd:print(len(L),*(write128(t) for t in L),file=f)
    ix.write(json.dumps([i,cz,active,ext,F])+'\n');nr+=1
 print('cases',nr)
