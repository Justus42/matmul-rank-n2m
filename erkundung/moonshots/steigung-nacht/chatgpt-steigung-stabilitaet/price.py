from completion_gate import *
from fullc_test import vf
from q_models import complete

def rows_B(b,m):return [b&((1<<m)-1),b>>m]
def subprice(T,m,I,J):
 QI=[T[i]for i in I];QJ=[T[j]for j in J]
 assert not set(I)&set(J) and all(cross(*acol(a))for a,b,c in QJ)
 UI=uparts(QI,m);VJ=vrows(QJ,m)
 h=3*m-rank(ten(p,b0,m)for a,b,c in QI for p in (acol(a)if cross(*acol(a))else (acol(a)[0]or acol(a)[1],))for b0 in rows_B(b,m))
 e=rank(sum(((u&v).bit_count()%2)<<j for j,u in enumerate(UI))for v in VJ)
 dB=len(UI)-rank(UI)
 dC=sum(bool(cross(*acol(a)))for a,b,c in QI)-rank(c for a,b,c in QI if cross(*acol(a)))
 OO=[c for a,b,c in T if cross(*acol(a))];u=len(OO)-rank(OO)
 eps=len(T)+len(OO)-6*m
 rc=rank(c for a,b,c in QJ)
 assert len(J)-u+dC<=rc<=h+2*e
 if set(I)|set(J)==set(range(len(T))):
  g=eps-dB;v=len(J)-rc;gamma=2*(3*m-h)-rank(UI)
  if brent(T,m):
   assert g>=2*v and gamma==2*len(J)-g-2*h and 0<=gamma<=4*e<=4*g

 if brent(T,m):assert e<=eps-dB
 return h,e,dB,dC,u,eps,rc
if __name__=='__main__':
 rng=random.Random(33)
 data=[([tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))],16,'79')]
 for f in ('q_generic_seed13.json','q_seed13.json','q_degree2_seed13.json'):
  A,m=complete(f);data.append((A,m,f))
 for T,m,k in data:
  assert brent(T,m);O=[i for i,(a,b,c) in enumerate(T)if cross(*acol(a))];vals=[]
  for trial in range(50):
   J=[j for j in O if rng.randrange(3)==0];I=[i for i in range(len(T))if i not in J];h,e,db,dc,u,eps,rc=subprice(T,m,I,J)
   vals.append((h+2*e-rc,eps-db-e,2*len(J)-(eps-db)-2*h,4*e))
  print('genuine price',k,'samples',len(vals),'slack ranges',[min(v[i]for v in vals)for i in range(4)],[max(v[i]for v in vals)for i in range(4)])
 Q,L=completeC();m=8;I=list(range(15));J=list(range(15,22));ans=subprice(L,m,I,J)
 print('virtual C completion I/J h,e,dB,dC,u,eps,rank C_J',ans)
 assert ans[0]==0 and ans[2]==4 and ans[3]==2 and ans[4]==2 and ans[5]==4 and ans[6]==7 and ans[1]>=4
 print('genuine extension retaining these I and J sizes must have eps >= 4+ceil(7/2)=8, at u=2,q=1 Delta>=4')
