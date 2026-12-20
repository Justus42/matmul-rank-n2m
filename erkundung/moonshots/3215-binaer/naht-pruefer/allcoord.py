import sys
from prep import rows
for f in sys.argv[1:]:
    C=[[0]*12 for _ in range(16)]
    for k,(a,b,_) in enumerate(rows(f)):
        for i in range(6):
            if a>>i&1:
                for j in range(32):
                    if b>>j&1: C[j%16][i*2+j//16]^=1<<k
    M=[-1]*17;W=[0]*17;P=[0]*79
    def dfs(j,k,r,mask):
        d=79-r
        if d>M[16-k]:M[16-k]=d;W[16-k]=65535^mask
        for l in range(j,16):
            p=[]
            for x in C[l]:
                while x:
                    v=x.bit_length()-1
                    if P[v]:x^=P[v]
                    else:P[v]=x;p.append(v);break
            dfs(l+1,k+1,r+len(p),mask|1<<l)
            for v in p:P[v]=0
    dfs(0,0,0,0)
    print(f,M,'widths allowing strict improvement:',[16-j for j,x in enumerate(M) if 16*x>79*j],flush=True)
