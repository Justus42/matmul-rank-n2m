from halfmodel import *
from collections import Counter
def target_cap(T,Y,m):
 S=basis(target(m)+[ten(a,b,2*m)for a,b,c in T+Y]);N=null(S,12*m);P=[]
 DL=[quotient(a,b,m)for a,b,c in T]
 for a in range(1,64):
  equations=[XOR((s>>(i*2*m))&((1<<(2*m))-1)for i in range(6)if a>>i&1)for s in N]
  P.extend((a,b)for b in null(equations,2*m))
 SP=basis(ten(a,b,2*m)for a,b in P)
 return len(S),len(SP),rank(SP)+m-rank(SP+target(m)[:m])
def main():
 Y,_=search();F=unit(1);cnt=Counter();examples=[]
 Rs=[R for R in subs0 if any(pure(R))and pure_rank1(R)==0];print('checked existing R models',len(Rs))
 for R in Rs:
  B,d,A,S=prodcols(R);DL=[quotient(((a&1)|((a>>2&1)<<1)|((a>>1&1)<<2)|((a>>3&1)<<3)), b|(b<<(3*d)),2*d)for a,b in zip(A,B)]
  p=pencil(DL,2*d)
  if p is None:cnt['no full pencil']+=1;continue
  cnt['pencil']+=1
  for U in subs0:
   if not pair(R,U):continue
   m,T,P=construction(R,U);Q=T+Y;cnt['model']+=1
   tc=target_cap(T,Y,m);cnt['TA row 0 absent' if tc[2]==0 else 'TA fail']+=1
   # exact End and both hom to naive
   b=rawhom(Q,m,Q,m,2);c=rawhom(Q,m,Q,m,3)
   pp=rank([trans(e,m,m)for e in b]+c)==len(b)==len(c)==1
   cnt['DH End scalar' if pp else 'DH End other']+=1
   oh=[len(rawhom(v,d,w,e,l))for v,d,w,e in [(Q,m,F,1),(F,1,Q,m)]for l in [2,3]]
   cnt['Hom naive zero' if not any(oh)else 'Hom naive nonzero']+=1
   if pp and not any(oh) and tc[2]==0:examples.append((R,U))
 print('existing 108 models full pencil / TA / DH End / naive',dict(cnt),'simultaneous',len(examples))
if __name__=='__main__':main()
