from k4_complete import *
import math
def get_terms(F,tt):
 O=len(F);E=[(j,c,P,(1<<(2*j+c))if c<2 else 3<<(2*j),a)for j,(n,t,a) in enumerate(F)for c,P in enumerate(t)];K=[XOR([x for j,c,p,x,a in E if p==P and c==C and a>>i&1])for P in range(1,8)for C in range(3)for i in range(tt)];W=null(K,2*O);m=len(W);q=lambda x:sum(((x&w).bit_count()%2)<<j for j,w in enumerate(W));
 return m,[[(p,q((1<<(2*j+c))if c<2 else 3<<(2*j)))for c,p in enumerate(t)]for j,(n,t,a) in enumerate(F)]
def solve():
 A=[[]]*4;B=[[1],[2],[4],[7]];t=3;s,r,F=univ(A,B,t);m,terms=get_terms(F,t);o=len(terms);D=[[ten(p,x,m)for p,x in t]for t in terms];perms=list(itertools.permutations(range(3)));d=rank(sum(D,[]));print('start',m,o,d,flush=True)
 def val(st):return sum(rank(D[j][perms[st[j]][c]]for j in range(o))for c in range(3))
 rng=random.Random(31);best=100
 orig=[0]*o
 for restart in range(3000):
  st=orig[:]if restart==0 else (bestst[:]if restart%5 else [rng.randrange(6)for i in range(o)])
  if restart%5:
   for _ in range(2+rng.randrange(8)):st[rng.randrange(o)]=rng.randrange(6)
  v=val(st)
  for it in range(1200):
   j=rng.randrange(o);old=st[j];st[j]=rng.randrange(6);z=val(st);temp=max(.15,1.5*(1-it/1200))
   if z<=v or rng.random()<math.exp((v-z)/temp):v=z
   else:st[j]=old
   if v<best:
    best=v;bestst=st[:];print('best',best,restart,it,bestst,flush=True)
    if best==d:
     json.dump({'m':m,'terms':[[terms[j][i]for i in perms[st[j]]]for j in range(o)]},open('k4-oriented.json','w'));return
  if restart%100==0:print('restart',restart,'best',best,flush=True)
 print('not found',best)
if __name__=='__main__':solve()
