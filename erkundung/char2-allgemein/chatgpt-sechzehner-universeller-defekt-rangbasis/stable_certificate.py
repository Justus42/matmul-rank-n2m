from stabilized import *
# Eleven entries, zero indexed in the order of diag_data (global, then local).
I=[1767,2167,2325,2969,5295,5695,5853,6497,17646,17790,17934]

def parity(x):return x.bit_count()%2
if __name__=='__main__':
 m,T=load('k4-actual.json');brent(T,m);assert rank(sum(bb<<(2*m*j)for j in range(6)if a>>j&1)for a,bb,cc in T)==len(T)
 d,A,B,X=coeff(T,m);assert d==42 and len(A)==8
 D=diag_data(d,A,B,X);M=sum(1<<j for j in I);assert parity(D[0]&M)==1 and all(not parity(x&M)for x in D[1:]);assert rank(D[1:])==78 and rank(D)==79
 print('explicit 11-entry certificate on diagonal polynomial columns',len(I),len(D),'nonconstant rank',rank(D[1:]),'full rank',rank(D))
 hist=Counter();tested=0
 for g in gl3():
  C=gauge(B,g);S0=hom(d,C,B);S1=hom(d,B,C);L0=localmaps(d,S0,C,B);L1=localmaps(d,S1,B,C);hist[len(S0),len(S1)]+=1
  for x,l0 in zip(S0,L0):
   for y,l1 in zip(S1,L1):
    for s,t in product(range(2),repeat=2):
     assert not parity(M&cross_sig(d,B,C,x,y,l0,l1,s,t));tested+=1
 print('all relative outer gauges',sum(hist.values()),'hom dimension pairs',sorted(hist.items()),'annihilated cross monomials',tested)
