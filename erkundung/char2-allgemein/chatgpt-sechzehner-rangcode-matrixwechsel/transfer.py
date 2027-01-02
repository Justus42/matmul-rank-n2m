from test import *
def local(T):
 K={}
 for a in range(1,64):
  B=[b for u,b,c in T if u==a];C=[c for u,b,c in T if u==a]
  assert rank(B)==len(B)==rank(C)
  K[a]=B,C
 return K
def supp(U):
 U={a:canonical(B)for a,B in U.items()if B}
 I=lat(list(U.values()))
 return [(W,tuple(a for a,B in U.items() if all(not red(x,B)for x in W)))for W in sorted(I)]
def localc(K,a,b,c):
 B,C=K[a];x=coord(B,b);y=coord(C,c)
 if x is None and y is None:return 1
 if x is not None and y is not None and (x&y).bit_count()%2:return -1
 return 0
def runtransfer(tag):
 m,T=load(tag);brent(T,m);K=local(T)
 Bs=supp({a:B for a,(B,C)in K.items()});Cs=supp({a:C for a,(B,C)in K.items()})
 print(tag,'lattice B C',len(Bs),len(Cs),'max membership',max(len(s)for W,s in Bs),max(len(s)for W,s in Cs),flush=True)
 tested=0;bad=[]
 for W,S in Bs:
  for U,H in Cs:
   neg=set(S)&set(H)
   if not neg:continue
   v=set(S)|set(H)
   for a in neg:
    if red(a,basis(v-{a})):continue
    tested+=1
    B,C=K[a]
    xs=[coord(B,b)for b in W];ys=[coord(C,c)for c in U]
    bc=next(((b,c)for b,x in zip(W,xs)for c,y in zip(U,ys)if(x&y).bit_count()%2),None)
    if bc:
     b,c=bc;mask=coord(basis(v-{a}),a)
     # use original labels, not reduced basis
     vs=sorted(v-{a})
     mask=next(w for w in range(1<<len(vs))if xor(vs[j]for j in range(len(vs))if w>>j&1)==a)
     circuit=[a]+[vs[j]for j in range(len(vs))if mask>>j&1]
     assert xor(circuit)==0
     costs=[localc(K,l,b,c)for l in circuit];assert sum(costs)<0
     bad.append((a,b,c,circuit,costs))
     return bad
 print('zero-cost closure tests',tested,'violations',len(bad),flush=True)
 return bad
if __name__=='__main__':
 for tag in ('s0.json','k4-actual.json','left1-positive.json','left2-positive.json','mixed-mult.json'):
  bad=runtransfer(tag);print('bad',bad[:1],flush=True)
