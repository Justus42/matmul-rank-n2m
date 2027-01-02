from k4_search import *
from mixed_circuits import cond
from construct import construct
from normalbox import get
from pilot import hspace,unit
if __name__=='__main__':
 A=[[],[1],[6],[]];B=[[2],[5],[],[]];assert cond(A,B,3)
 F=setup(A,B,3);m,T=get_terms(F,3);D,dp,k=prop(T,m);r,c,P=sat(D,m,T);assert m==22 and len(F)==24 and dp==43 and sum(map(len,D))==43
 R=calc(F,3);assert R[3]==23 and R[2]==24;print('negative mixed four-circuit: class rank',R[3], 'of',R[2],'saturation',r,c)
 J=json.load(open('k4-actual.json'));T=J['terms'];assert brent(T,22)
 D0=Dspaces(T,22) if False else None
 print('109 exact independent products',rank(ten(a,b,44)for a,b,c in T),rank(ten(a,c,66)for a,b,c in T),rank(ten(b,c,66)for a,b,c in T))
 assert all(x==109 for x in [rank(ten(a,b,44)for a,b,c in T),rank(ten(a,c,66)for a,b,c in T),rank(ten(b,c,66)for a,b,c in T)])
