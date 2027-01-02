from flats import *
Hs=[sum(1<<j for j,i in enumerate(jpts)if S>>i&1)for c,S in G]
def dual(P,n):return gfker([en([val(f,j)for f in P.values()])for j in range(n)])
D={S:(r,m,q,dual(P,8),dual(M,9),dual(Q,6))for S,(r,m,q,P,M,Q)in Fl.items()}
# Rank in an arbitrary union of point labels, precomputed.
pr={};mr={}
for s in range(1<<14):
 pr[s]=len(spanmask(s,Ppts));mr[s]=len(spanmask(s,Mpts))
# We can exclude the common hyperplane case by the verified conductor, but include it
# independently in this finite test: H1==H2, then all supports lie there.
six={h:[s for s,(r,m,q,*_)in D.items()if r==6 and m>=6 and s&~h==0]for h in Hs}
third={}
stats=Counter();witness=None
for i,H1 in enumerate(Hs):
 for j,H2 in enumerate(Hs):
  if j<i:continue
  # first two rank6, their pair with third must span exceptional hyperplanes.
  H12=H1&H2
  if H12 not in third:third[H12]=[s for s,(r,m,q,*_)in D.items()if 4<=r<=6 and m>=4 and s&~H12==0]
  for s1 in six[H1]:
   r1,m1,q1,p1,m1d,q1d=D[s1]
   for s2 in six[H2]:
    r2,m2,q2,p2,m2d,q2d=D[s2]
    if m1+m2+7<18:continue
    # r3<=6, m3<=7. At least one of the six-dimensional flats can be m6 if third rank6,m7.
    if mr[s1|s2]!=9:continue
    PD=gfbase(p1+p2);MD=gfbase(m1d+m2d);QD=gfbase(q1d+q2d)
    if len(MD)!=len(m1d)+len(m2d) or len(QD)!=len(q1d)+len(q2d):continue
    if len(PD)>5:continue # L=6+6+r3-(8-rankPDall) =4+r3+rankPDall; r3>=4, target<=13
    stats['pairs']+=1
    for s3 in third[H12]:
     r3,m3,q3,p3,m3d,q3d=D[s3]
     if m1+m2+m3<18 or q1+q2+q3<12:continue
     if pr[s1|s3]!=7 or pr[s2|s3]!=7 or mr[s1|s3]!=9 or mr[s2|s3]!=9:continue
     if 4+r3+len(PD)>13:continue
     stats['arithmetic & scalar pair']+=1
     if 4+r3+gf_rank(list(PD.values())+p3)>13:continue
     stats['P rank <=13']+=1
     if gf_rank(list(MD.values())+m3d)!=len(m1d)+len(m2d)+len(m3d):continue
     stats['M full']+=1
     if gf_rank(list(QD.values())+q3d)!=len(q1d)+len(q2d)+len(q3d):continue
     witness=(s1,s2,s3);print('WITNESS',witness,flush=True);break
    if witness:break
   if witness:break
  if witness:break
 if witness:break
 print('through exceptional hyperplane',i,dict(stats),flush=True)
print('final',dict(stats),'witness',witness,flush=True)
