import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rest import *
def span(B):
 Z={0}
 for x in B:Z|={y^x for y in Z}
 return Z
def direct_sig(U,W):
 B=span(U);UW=[span(U+w)for w in W];free=sorted({red(x,U)for x in range(64)})
 L=[]
 for cs in itertools.product(free,repeat=3):
  if all((tn(a,con(f,cs[pi],2),2)^(cs[ai]if par(f&p)else 0))in UW[f-1]
    for f in range(1,8)for pi,p in enumerate((1,2,4))for ai,a in enumerate((1,2,4))):
   L.append(cs)
 assert {pack(x,6)for x in L}==span(sig_full(U,W))
 return L
def shared_signature_counter():
 # Find concrete counterexample to fitting two observed rights separately.
 for line in open(BASE/'input'/'rest-u1.jsonl'):
  nm,i,a,R=json.loads(line);P,Q,e,B,w,ts,n,C=ckrow(a,1)
  for b,old in R:
   k,S,model=b[:3];J,d,h,kind,U,W=model
   if h!=5:continue
   W=tuple(tuple(v)for v in W)
   for U0,_ in U:
    U0=tuple(U0);L=direct_sig(U0,W)
    for p,q in ((1,2),(1,4),(2,4)):
     z1=p.bit_length()-1;z2=q.bit_length()-1
     T={(cs[z1],cs[z2])for cs in L}
     M=[(x,y)for x in sorted({v[0]for v in T})for y in sorted({v[1]for v in T})if (x,y)not in T]
     if not M:continue
     x,y=M[0]
     r=tn(p,4,h)^lift(x,2,h);s=tn(q,4,h)^lift(y,2,h)
     assert fit_extensions(U0,W,(r,),h,k)is not None and fit_extensions(U0,W,(s,),h,k)is not None
     joint=fit_extensions(U0,W,(r,s),h,k)
     assert joint is None
     # The independent direct enumeration proves the same statement without gauss().
     print('signature counterexample',i,'k',k,'U_C',U0,'W',W,'p,q',p,q,'rhs',x,y,'individual',len({v[0]for v in T}),len({v[1]for v in T}),'joint-pairs',len(T))
     return True
 raise AssertionError('no counterexample')
def gauge_check():
 # On raw affine relations, adding a linear map of image rights preserves affine property.
 # Enumerate 16 choices, normalize all first independent image values of a fixed affine relation.
 V=tuple(1^(p&1)*2^((p>>1)&1)*4 for p in range(1,8))
 B=bas(V);good=0;maps=[]
 for v in KMAP:
  normalized=[]
  # functions of image bits, linear shears into F2
  for f in range(8):
   w=tuple(x^par(f&r)for x,r in zip(v,V))
   assert not XOR(tn(p,w[p-1],1)for p in range(1,8))
   b=();ok=True
   for x,y in zip(V,w):
    if red(x,b):
     if y:ok=False;break
     b=bas(b+(x,))
   if ok:normalized.append(w)
  assert len(set(normalized))==1
  maps.append(normalized[0])
 print('gauge affine 16 lifts, normalized orbits',len(set(maps)),'image rank',len(B))
def point_counter():
 # Linear tensor independence alone cannot replace f_1: two pure groups on same raw right.
 n=4;D=tuple(tn(p,1,n)for p in (1,2))
 P=((1,1),(2,1));parts=((P,bas(D),(1,),0),)
 assert len(span(D))==4
 stat=Counter()
 # beta=w relaxed to allow both pure groups before f1; choose surplus 1.
 assert not raw_valid(parts,n,(2,1,1),(1,1,1),(0,0,0),(2,2,0),0,stat) and stat['raw-point-line']==1
 print('point counterexample independent tensor rank',rank(D),'f1 detected',stat['raw-point-line'])
def main():
 a=shared_signature_counter();gauge_check();point_counter()
 if '--false' in sys.argv:
  # Incorrect rule would accept whenever observed rights individually fit.
  print('VERFAELSCHT: separate Signaturen akzeptieren den Zeugen')
  assert not a, 'joint signature required'
if __name__=='__main__':main()
