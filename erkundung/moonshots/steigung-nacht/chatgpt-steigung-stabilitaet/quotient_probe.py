from dualcap import *
def main():
 R=(11,51,56);U=(25,38,63);m,T,_=construction(R,U);Y,_=search();Q=T+Y
 S=basis(target(m)+[ten(a,b,2*m)for a,b,c in Q]);SC=basis(targetC(m)+[ten(a,c,3*m)for a,b,c in Q])
 # each nonzero f on width, ranks of target-augmented image B and C
 hist=Counter();examples=[]
 for f in range(1,1<<m):
  g=[(f>>j)&1 for j in range(m)]
  pi=lambda x,d:transform(x,m,1,g)
  br=rank(target(1)+[ten(a,pi(b,2),2)for a,b,c in Q]);cr=rank(targetC(1)+[ten(a,pi(c,3),3)for a,b,c in Q]);hist[br,cr]+=1
  if br<=6 or cr<=6:examples.append((f,br,cr))
 print('all rank1 quotient ranks B/C',sorted(hist.items()),'small',examples[:20])
if __name__=='__main__':main()
