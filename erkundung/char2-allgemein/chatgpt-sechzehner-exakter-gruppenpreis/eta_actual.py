from complete_rows0 import *
from group_price import calc
mask=584656160394;E=[[1]if mask>>e&1 else []for e in range(42)];c,sig,ba,m,o,X,frames=realization(E,1);assert (c,sig,ba,m,o)==(0,0,1,12,12)
rows=[(fr,[X[2*j],X[2*j+1],X[2*j]^X[2*j+1]])for j,(fr,f)in enumerate(frames)];T,m=complete_rows(rows,m,0,'scalar13');O,Pi,Y,I,D,L,*_=data(T,m);assert len(T)==60 and len(O)==12
assert sum(map(rank,D))-rank(Pi)==sum(map(rank,D))-rank(sum(D,[]))==0
D0=basis(sum(D,[]));assert len(D0)==3*m-len(O) and all(rank(Pi)-rank(D[c])==len(Y[c])for c in range(3))
calc(T,m,'fresh scalar13 reconstruction')
