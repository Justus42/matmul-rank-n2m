from realize import *
from kill import test
from multiprocessing import Pool
def one(w):
 name,p,l,d,F,s,G,Y=w
 S=system(F,G)
 bad=[(I,c,sum(Y[i] for i in bits(I))) for I,b,c,*_ in S if sum(Y[i] for i in bits(I))<c]
 if bad:ans=['weighted-rank',bad[0]]
 else:
  T=linear(F,G,Y,S,{})
  ans=['span-or-dim',T] if T[0] in ('dim','span') else ['quotient',test(F,G,Y,S,{})]
 return name,ans
if __name__=="__main__":
 with Pool(2) as pool:
  out=[]
  for name,a in pool.imap(one,windows()):
   out.append((name,a));print(name,a[0],str(a[1])[:160],flush=True)
 json.dump(out,open('witnesses.json','w'))
