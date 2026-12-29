from core import *
from ledger import subs,coeff,ledger
from collections import Counter
import glob
def brent(fn):
 j=json.load(open(fn));m=j['format'][2]if 'format'in j else j['m']
 actual=[0]*(6*2*m)
 for t in j.get('summanden',j.get('products',[])):
  u=bits(x for row in t['u']for x in row);v=bits(x for row in t['v']for x in row);w=bits(x for row in t['w']for x in row)
  for a in range(6):
   if u>>a&1:
    for b in range(2*m):
     if v>>b&1:actual[a*2*m+b]^=w
 expected=[0]*(6*2*m)
 for i in range(3):
  for k in range(2):
   for j0 in range(m):expected[(2*i+k)*2*m+k*m+j0]=1<<(i*m+j0)
 assert actual==expected
 return len(expected)
def certificate(m,R,F,terms,H,mask):
 S=coeff(span(mask),H)
 k,SP,BK,K,V=ledger(m,R,F,terms,S,True)
 # rank-one target missed by pure-kernel span, with explicit coefficients in original basis
 T=[prodv(*t,m)for t in terms]
 bas={}
 for i,x in enumerate(T):
  w=1<<i
  while x:
   p=x.bit_length()-1
   if p not in bas:bas[p]=(x,w);break
   y,v=bas[p];x^=y;w^=v
 for a in (1,2,4):
  for x in K:
   z=tau(a,x,m)
   if rem(z,SP):
    w=0;z0=z
    while z:
     y,v=bas[z.bit_length()-1];z^=y;w^=v
    inds=[i+1 for i in range(len(T))if w>>i&1]
    assert reduce(xor,(T[i-1]for i in inds),0)==z0
    print('counterexample to splitting: coeffbasis',mask,'left',a,'right',x,'terms',inds,'ledger',k,'purekernel_rank',len(SP))
    return
def main():
 for fn in ['pappus79.json']+sorted(glob.glob('data/*.json')):
  m,terms=load(fn);br=brent(fn);R=full_check(m,terms);F=left_fibres(R,m);H=aligned(m,terms)
  # all subspaces for H dimension <=5; for larger H one/two and full only, deterministic
  if len(H)<=5:SS=subs(H)
  else:SS=[s for s in subs(H[:5])if len(s)<=4]+[frozenset(range(1<<len(H)))]
  print(Path(fn).name,'m',m,'r',len(R),'brent',br,'H',len(H),'sum fibers',sum(len(B)for B in F.values()),'cuts',len(SS)-1,flush=True)
  hist={}
  for S in SS:
   HH=coeff(S,H);h=len(HH)
   if not h:continue
   e,b,p,theta,Dc,Bc=ledger(m,R,F,terms,HH)
   hist.setdefault(h,Counter())[e,b,p]+=1
   # (for known k=1 in binary sparblocks) no cut proper with penalty failing IH; we report raw gap
  for h,C in sorted(hist.items()):
   print(' ',h,'count',sum(C.values()),'projection surplus range',(min(k[0]for k in C),max(k[0]for k in C)),'b range',(min(k[1]for k in C),max(k[1]for k in C)),'p range',(min(k[2]for k in C),max(k[2]for k in C)),'gap b-p-excess min/max',(min(b-p-e for e,b,p in C),max(b-p-e for e,b,p in C)),'hist',sorted(C.items()),flush=True)
  if m==16:certificate(m,R,F,terms,H,(1,))
if __name__=='__main__':main()
