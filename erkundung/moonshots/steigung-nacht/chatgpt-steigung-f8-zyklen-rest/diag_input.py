from check import *
l,b,n,Q,M=functions(A)
a1=list(gfbase(prod(nn,ll)for nn in n for ll in l).values());D={}
for j in range(42):
 r=en(val(f,j)for f in a1);D.setdefault(sc(r,iv(val(r,(r.bit_length()-1)//2))),j)
pts=list(D.values());H=gfker([en(val(f,j)for f in M)for j in pts]);QQ=[proj(f,pts)for f in Q]
s='uint32_t Q[6]={' + ','.join(map(str,QQ))+'};\nuint32_t H[5]={'+','.join(map(str,H))+'};\n'
assert Path('qhdiag.h').read_text()==s
print('F4 diagonal input reproduced; ranks',gf_rank(QQ),gf_rank(H))
