from price import *
def main():
 T79=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];data=[(T79,16,'79')]
 for f in ('q_generic_seed13.json','q_seed13.json','q_degree2_seed13.json','q_degree3_seed13.json','q_degree4_seed13.json'):
  T,m=complete(f);data.append((T,m,f))
 for T,m,k in data:
  assert brent(T,m)
  UU=uparts(T,m);K=Bker(UU);sup=0
  for z in K:sup|=z
  i0=0;J=[]
  for i,(a,b,c) in enumerate(T):
   d=2 if cross(*acol(a))else 1
   if d==2 and (sup>>i0)&3==0:J.append(i)
   i0+=d
  I=[i for i in range(len(T))if i not in J]
  h,e,db,dc,u,eps,rc=subprice(T,m,I,J);g=eps-db;v=len(J)-rc
  W=rank(b0 for j in I for b0 in rows_B(T[j][1],m))
  d=rank(span(T,m))-3*m
  # d-v quotient span of I, direct computation
  D0=rank([quotient(a,b,m)for a,b,c in T for j in []]) if False else rank(span([T[j]for j in I],m)+target(m))-3*m
  assert D0==d-v and W<=m
  assert g==e==v==0 and h==len(J)
  print('defect-free Omega complement',k,'m,J,h,g,v,W,dimD_I',m,len(J),h,g,v,W,D0)
if __name__=='__main__':main()
