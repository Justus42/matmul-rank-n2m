import re, bz2, sys
from fractions import Fraction as Fr
def parse(path):
    t=bz2.open(path,'rt').read() if path.endswith('.bz2') else open(path).read()
    i=t.find('Tensor:=')
    body=t[i:t.find('map(expand')]
    mats=re.findall(r'Matrix\((\d+), (\d+), \[(.*?)\]\)',body,flags=re.S)
    out=[]
    for r,c,s in mats:
        rows=re.findall(r'\[([^\[\]]*)\]',s)
        M=[[Fr(x.strip()) for x in row.split(',')] for row in rows]
        assert len(M)==int(r) and all(len(x)==int(c) for x in M)
        out.append(M)
    assert len(out)%3==0
    return [(out[i],out[i+1],out[i+2]) for i in range(0,len(out),3)]
def rank(M):
    M=[row[:] for row in M]; r=0
    rows=len(M); cols=len(M[0])
    for c in range(cols):
        p=None
        for i in range(r,rows):
            if M[i][c]!=0: p=i;break
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(rows):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]
                M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    return r
if __name__=='__main__':
    from collections import Counter
    for f in sys.argv[1:]:
        T=parse(f)
        print(f,len(T),sorted(Counter((rank(U),rank(V),rank(W)) for U,V,W in T).items()))

