from multichannel import *
def norm(r):return sc(r,iv(val(r,(r.bit_length()-1)//2)))
groups={}
for j,a in enumerate(A):
 k=norm(Prow[j]);groups.setdefault(k,[]).append(j)
Ppts=list(groups);jpts=[I[0]for I in groups.values()]
Mpts=[en([val(f,j)for f in M])for j in jpts]
Qpts=[en([val(f,j)for f in Q])for j in jpts]
def spanmask(mask,pts):
 return gfbase(r for i,r in enumerate(pts)if mask>>i&1)
def encp(P,n):return tuple(gf_red(x,P)for x in [1<<(2*j)for j in range(n)])
Fl={}
for mask in range(1<<14):
 P=spanmask(mask,Ppts);r=len(P)
 cl=sum(1<<i for i,x in enumerate(Ppts)if gf_red(x,P)==0)
 if cl in Fl:continue
 MP=spanmask(cl,Mpts);QP=spanmask(cl,Qpts)
 Fl[cl]=(r,len(MP),len(QP),P,MP,QP)
print('canonical flats',len(Fl),Counter(x[0]for x in Fl.values()))
print('by ranks',Counter((r,mm,qq)for r,mm,qq,*_ in Fl.values()))
