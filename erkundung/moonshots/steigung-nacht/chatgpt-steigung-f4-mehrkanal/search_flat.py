from multichannel import *
# Projective directions represented by a,b labels grouped by binary p and F4 scalar l.
# Each P row (up to scaling) carries 3 actual labels, choose all.
def norm(r):
 return sc(r,iv(val(r,(r.bit_length()-1)//2)))
groups={}
for j,a in enumerate(A):
 k=norm(Prow[j]);groups.setdefault(k,[]).append(j)
assert len(groups)==14 and all(len(v)==3 for v in groups.values())
# Actual binary covectors in t=2.
rows=[];FM=[];FQ=[]
for pp,js in groups.items():
 for xi in (1,2,3):
  rows.append(xt(pp,xi,8))
  FM.append([xt(en([val(Mf,j)for Mf in M]),xi,9)for j in js])
  FQ.append([xt(en([val(Qf,j)for Qf in Q]),xi,6)for j in js])
def score(B):
 P=gfbase(rows[i]for i in B);r=len(P)
 I=[i for i,x in enumerate(rows)if gf_red(x,P)==0]
 m=gf_rank(x for i in I for x in FM[i]);q=gf_rank(x for i in I for x in FQ[i])
 return (m+q,r,m,q,len(I)),I
rng=random.Random(38403);best=(0,0,0,0,0);bestB=None
for tr in range(1000):
 B=[]
 J=list(range(42));rng.shuffle(J)
 for i in J:
  if gf_rank(rows[j]for j in B+[i])>len(B):B.append(i)
  if len(B)==13:break
 sc0,I=score(B)
 for it in range(1000):
  if sc0[0]>best[0]:best,bestB=sc0,B.copy();print('best',best,'B',bestB,flush=True)
  if sc0[0]==30:
   print('countermodel',sc0,B,I,flush=True);exit()
  cand=B.copy();j=rng.randrange(13);cand[j]=rng.randrange(42)
  sc1,I1=score(cand)
  if sc1[1]>13 or sc1[1]<13:continue
  if sc1[0]>=sc0[0] or rng.random()<0.01:
   B,sc0,I=cand,sc1,I1
print('no witness',best,bestB)
