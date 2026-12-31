from wedge_test import *
def local_slices(B,V):
 keys=[]
 for a in sorted(B):
  for i,x in enumerate(B[a][1]):
   for j,y in enumerate(B[a][2]):keys.append((a,i,j))
 assert len(keys)==len(V)
 return keys
def check_kernel(T,F,B,V):
 keys=local_slices(B,V);K=ker(V);print('kernel',len(K),flush=True)
 if len(K)>20:return None
 # The original coordinate vector of the total tensor is explicit by factoring each term in B_a/C_a.
 orig=0;offset={k:i for i,k in enumerate(keys)}
 for a,x,y in T:
  X=solve_sum(B[a][1],x);Y=solve_sum(B[a][2],y);assert X is not None and Y is not None
  for i in range(len(B[a][1])):
   if X>>i&1:
    for j in range(len(B[a][2])):
     if Y>>j&1:orig^=1<<offset[a,i,j]
 # reconstruct tensor and compare literal.
 assert combvec(V,orig)==sum_tensor(T)
 def score(q):
  rows={a:[0]*len(B[a][1])for a in B};changes=0
  while q:
   t=(q&-q).bit_length()-1;q&=q-1;a,i,j=keys[t];rows[a][i]^=1<<j
  return sum(rk(R)for R in rows.values()),rows
 hist=Counter();new=[]
 for k in bitspan(K):
  r,R=score(orig^k);hist[r]+=1
  if r<=len(T) and k:new.append((k,r,R))
 print('hist',sorted(hist.items()),'new',len(new),flush=True)
 return new
def sum_tensor(T):
 r=0
 for a,b,c in T:r^=ten(a,ten(b,c,48),32*48)
 return r
if __name__=='__main__':
 T=load('s0');F={0,1,4,5,8,9,12,13,18,19,22,23,26,27,30,31,32,33,36,37,40,41,44,45,50,51,54,55,58,59,62,63};U=[t for t in T if t[0] in F];R=wcalc(U,F,detail=True);assert R
 B,rows,w,V=R;result=check_kernel(U,F,B,V);print('result',len(result)if result is not None else None)
 if result:
  print('nontriv',result[0][:2])
