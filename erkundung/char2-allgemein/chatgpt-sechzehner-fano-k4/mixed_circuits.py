from k4_search import *
def cond(A,B,t):
 for i in range(4):
  if spanint(A[i],B[i],t):return False
 for i,j in itertools.combinations(range(4),2):
  if spanint(A[i]+B[j],B[i]+A[j],t):return False
 for V,W in [(A,B),(B,A)]:
  for i in range(4):
   A0=V[i];ls=[rank(A0+W[j])-len(A0)for j in range(4)if j!=i]
   if sum(ls)!=rank(A0+sum((W[j]for j in range(4)if j!=i),[]))-len(A0):return False
 return True

def components(A,B,t):
 SA=len(sum(A,[]));SB=len(sum(B,[]));KA=SA-rank(sum(A,[]));KB=SB-rank(sum(B,[]));K=SA+SB-rank(sum(A+B,[]));C=sum(len(spanint(A[i],B[j],t))for i in range(4)for j in range(4)if i!=j)
 # cross relation rank compute explicitly on external space
 VA=A+B;V=sum(VA,[]);F=[]
 for i in range(4):
  for j in range(4):
   if i==j:continue
   for v in spanint(A[i],B[j],t):F.append((Bcoords(A[i],v)<<sum(map(len,VA[:i])))^(Bcoords(B[j],v)<<sum(map(len,VA[:4+j]))))
 # relations within each side
 F.extend(Bker(sum(A,[])));F.extend(v<<SA for v in Bker(sum(B,[])))
 return K,KA,KB,C,rank(F),K-rank(F)
if __name__=='__main__':
 rng=random.Random(9384);hist=Counter();ex=[]
 for t in range(2,10):
  for j in range(5000):
   A=[[]for _ in range(4)];B=[[]for _ in range(4)]
   for _ in range(rng.randrange(t,2*t+1)):
    C=rng.choice([A,B]);i=rng.randrange(4);C[i]=basis(C[i]+[rng.randrange(1,1<<t)])
   if not cond(A,B,t):continue
   v=components(A,B,t);hist[(t,v[-1])]+=1
   if v[-1] and len(ex)<10:ex.append((t,A,B,v));print('mixed circuit',ex[-1],flush=True)
 print('hist',sorted(hist.items()))
