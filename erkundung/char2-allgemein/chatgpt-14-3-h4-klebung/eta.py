import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from planespilot import *
U=(16384,8192,4096,2048,1024,512,256,128,96,16,8,4,3)
def eta(x):return par((x>>10)&3)
def pr(p,q,x,y):return p*x|(p*y<<3)|(q*x<<6)|(q*y<<9)
def pp(c,p):return [(pr(p,0,1,1),pr(p,p,1,0)),(pr(0,p,1,1),pr(p,p,0,1)),(pr(p,0,0,1),pr(0,p,1,0))][c]
def pack(p,r):
 x,y,z=r
 return (pr(0,p,y^z,y),pr(p,0,x,x^z),pr(p,p,x,y))
def main():
 ms=dict(map(json.loads,open(root/'input/in-old.jsonl')))
 rows=list(map(json.loads,open(root/'input/raw-reps.jsonl')))
 for idx,(i,r,j,P,ids) in enumerate(rows):
  a=ms[i];S=r[3];C=tuple(coeff(a,(1,2,3),(0,0,0),c)for c in range(3));nat=[]
  for e,p in ((1,1),(2,2)):
   for c in range(3):
    q,K=solve(sv(C[c],e,5),[wd(p,x,5)for x in U])
    assert not any(eta(image(U,z)) for z in K)
    nat.append(eta(image(U,q)))
  AP=[]
  for j0 in S:
   p,q,_=KEYS[j0][0];v=three_twists(1,2,a[7],a[8],a[9],j0,(1,2,3),(0,0,0),5)
   V={(eta(tn(p,nu,5)^v[0]),eta(tn(q,nu,5)^v[1]))for nu in range(32)if not red(tn(p,nu,5)^v[0],U)and not red(tn(q,nu,5)^v[1],U)}
   assert len(V)==1
   AP.append(pr(p,q,*V.pop()))
  test=[]
  for colors in range(1,8):
   B=basis(tuple(AP)+pack(1,nat[:3])+pack(2,nat[3:])+tuple(x for c in range(3)if colors>>c&1 for x in pp(c,4)))
   if not any(red(x*72,B) for x in (1,2,4)):test.append(colors)
  print(idx,i,17-len(S),nat,test)
if __name__=='__main__':main()
