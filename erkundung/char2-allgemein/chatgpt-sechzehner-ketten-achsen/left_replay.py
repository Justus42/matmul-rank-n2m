from left_actual import *
from left_shrink import vals,project
from left_exact_tail import exact_tail
import json
Zs=[(0,1,2),(0,1,2,6,2,2)]
cuts=[[502036079678,1343225856,5368750080,1161838657,23762904304,9135194127,526344,4000100311],[3850469908572,8396800,4362076164,262664,1765349590586,554136043535,90194658355]]
for l,Z in enumerate(Zs,1):
 complete(Z,l)
 E=left_spaces(Z,l);c,sigma,ba,m,o,X,frames=realization(E,l+1);assert c==sigma==0 and ba==l+1
 rows=[(fr,[X[2*j],X[2*j+1],X[2*j]^X[2*j+1]])for j,(fr,f)in enumerate(frames)]
 for u in cuts[l-1]:
  D,D0,U=vals(rows,m);a=3-rank(red(ten(P,u,m),D0)for P in (1,2,4));b=3-rank(red(ten(P,u,m),U)for P in (1,2,4));assert a==b
  rows=project(rows,m,u);m-=1
  D,D0,U=vals(rows,m);assert len(U)==len(D0)+o
 Q0=json.loads(PTH.joinpath('left%d-tail.json'%l).read_text());assert Q0=={'m':m,'rows':[[list(fr),z]for fr,z in rows]}
 gap,Q,L,I=exact_tail(rows,m);assert not Q;print('replayed chain',l,'m',m,'o',o,'gap',gap,'all possible further lines',len(Q),'pure spaces',L)
 T,_=complete_rows(rows,m,l,'positive');O,Pi,Y,I,D,L,*_=data(T,m);o=len(O);v=rank(Pi);d0=rank(sum(D,[]));xi=sum(map(rank,D))-d0;theta=sum(map(rank,D))-v;sig1=o-3*m+d0;sig3=[v-rank(D[c])-len(Y[c])for c in range(3)];ea=o-rank(Pi[j]for j in I)-len(L)
 delta=sum(rank(row[c][1]for row in O if row[c][0]==P)for P in range(1,8)for c in range(3))-rank(ten(P,x,m)for row in O for P,x in row)
 print('compressed k,theta,xi,sigma1,sigma3,ea,Delta',5*m-len(T),theta,xi,sig1,sig3,ea,delta)
 if l==2:assert (m,len(T),theta,xi,sig1,sig3,ea,delta)==(38,189,0,0,0,[0,0,0],0,0)
