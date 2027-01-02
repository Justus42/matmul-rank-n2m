from complete import *
import gf8 as F
from cut2 import make,dfs
from compress import candidate

def check(VS,shape,rank4,cut=False):
 b,m,o,rows,frames=input_data(VS);T=complete_rows(rows,m,'mixed '+str(len(VS)));assert (m,len(T),o,b)==shape
 O,Pi,Y,I,D,L,*_=data(T,m);D=list(map(basis,D));Dsum=basis(sum(D,[]));Ccols=[red(ten(row[0][0],row[1][1],m),Dsum)for row in O];assert rank(Ccols)==o and len(L)==b and len(Dsum)==sum(map(len,D));assert rank(sum(bb<<(2*m*j)for j in range(6)if a>>j&1)for a,bb,cc in T)==len(T);assert all(a and bb and cc for a,bb,cc in T)
 delta=sum(rank(row[c][1]for row in O if row[c][0]==P)for P in range(1,8)for c in range(3))-rank(ten(P,x,m)for row in O for P,x in row);assert delta==0 and len(T)==6*m-o
 a=[row[0][0]for row in O];q=[row[1][0]for row in O];M=[a,q,[F.mul(x,x)for x in a],[F.mul(x,x)for x in q]];B=[F.bits(l,o)for l in L];R=[F.en(F.mul(F.val(l,t),x) for t,x in enumerate(v))for v in M for l in B];assert F.rank(R)==rank4
 # explicitly reconstruct prescribed four linked lists over GF(8)
 lists=[F.en(F.xor((f>>(12*s+3*j))&7 for s in range(len(VS)))for fr,f in frames)for j in range(4)]
 assert any(lists) and all(not F.red(v,F.base(B))for v in lists)
 assert all(not F.xor(F.mul(F.val(v,t),w[t])for v,w in zip(lists,M))for t in range(o))
 print('class independent, pointdirect, straff, no zero factors; b',b,'four rank',rank4,'versus',4*b,'k',5*m-len(T),'gap',m-16*(5*m-len(T)))
 if cut:
  W,ds=candidate(D,m);assert not W and not ds;print('right one-dimensional cuts: no path rank 2')
  sets=make(D,m);print('two-cut auxiliary spaces',sorted(Counter(map(len,sets.values())).items()));seen,hist,best,wit,finished=dfs(sets,m,4);assert finished and best<4;print('right two-dimensional cuts: exhaustive nodes',len(seen),'ranks with rank-two member',sorted(hist.items()),'no path rank 4')
 return T
if __name__=='__main__':
 check([(4,0),(2,1)],(216,1068,228,24),95,True)
 check([(4,0),(2,1),(3,2)],(354,1767,357,36),143)
