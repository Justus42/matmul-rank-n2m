from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import pruefer as p
def ten(P,x,n):
 return sum(x<<(i*n) for i in range(3) if P>>i&1)
def test(u,src):
 cnt=0;direct=0
 for line in open(src):
  v=json.loads(line);B,W,m,masks,cap,rs,witness=v[:7]
  P,Qs,ds,ns,_,_=m
  for c in range(3):
   w=W[c];h=1+(ds[c]==2);d=B[c]-w;n1,n2,t=ns[c]
   if witness[c] is None:
    assert t==h
    direct+=1;continue
   extra,roles=witness[c]
   assert len(extra)==d and len(roles)==w
   points=extra+[P]+([Qs[c]] if h==2 else [])
   n=w+t
   vec=[ten(L,1<<j,n) for j,(L,coeff) in enumerate(roles)]
   for i,L in enumerate(points):
    r=sum(1<<j for j,(P0,coeff) in enumerate(roles) if coeff>>i&1)
    if i>=d:r^=(n1,n2)[i-d]<<w
    vec.append(ten(L,r,n))
   assert p.rank(vec)==B[c]+h
   pure={0}
   for x in vec[:B[c]]:pure|={x^y for y in pure}
   mm=[254]
   for l in range(1,1<<h):
    x=0
    for j in range(h):
     if l>>j&1:x^=vec[B[c]+j]
    mask=0
    for y in pure:
     z=x^y
     for R in range(1,8):
      r=(z>>(((R&-R).bit_length()-1)*n))&((1<<n)-1)
      if z==ten(R,r,n):mask|=1<<R
    mm.append(mask)
   assert mm==masks[c],(u,c,mm,masks[c])
   cnt+=1
 print('u',u,'verified explicit local masks',cnt,'label-direct',direct)
for u in (0,1):test(u,Path(sys.argv[1])/f'contract-{u}.jsonl')
