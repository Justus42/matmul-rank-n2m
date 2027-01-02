from flats import *
Pi=list(gfbase(proj(f,jpts)for f in a1).values());PB=[prod(f,f)for f in Pi];Mi=list(gfbase(proj(f,jpts)for f in M).values());H=gfker(Mpts)
def Ann(U):return gfker([en([val(f,j)for f in U])for j in range(14)])
MB=gfbase(Mi);HB=gfbase(H)
def cond(A,B):
 return gfker([sum(gf_red(val(f,j)<<(2*j),B)<<(2*14*i)for i,f in enumerate(A))for j in range(14)])
def cover(C):return sum(1 for j in range(14)if any(val(f,j)for f in C))
hist=Counter()
for ln in open('phase_lows.txt'):
 d,s=map(int,ln.split())
 DP=[prod(d,f)for f in PB]
 U=list(gfbase(Pi+DP).values());assert len(U)==s
 I=list(gfbase(gflin(Pi,c&((1<<(2*len(Pi)))-1))for c in gfker(Pi+DP)).values())
 UC=cond(Ann(U),HB); a=cover(UC)
 IC=cond(I,MB);b=cover(IC)
 hist[s,a,b]+=1
 if (s==11 and (a==14 or b==14)) or (s==12 and a==b==14):print('possible',d,s,a,b,flush=True)
print(hist)
