from collections import Counter
import json
from parse_lille import parse
P=5
def flatten(m):
    return [int(x.numerator)*pow(int(x.denominator),-1,5)%5 for row in m for x in row]
def transpose(m):return list(zip(*m))
def load():
    r=[tuple([int(x)%5 for row in t[k] for x in row] for k in ('alpha','beta','gamma')) for t in json.load(open('89.json'))['terms']]
    s=[]
    for a,b,c in parse('45.bz2'):
        for off in (0,7):
            def extend(m):
                return [[row[j-off] if off<=j<off+7 else 0 for j in range(14)] for row in m]
            s.append((flatten(transpose(a)),flatten(extend(transpose(c))),flatten(extend(b))))
    return r,s
def verify(terms):
    for a in range(8):
        for b in range(28):
            for c in range(56):
                want=int(a%2==b//14 and c==(a//2)*14+b%14)
                assert sum(x[a]*y[b]*z[c] for x,y,z in terms)%5==want,(a,b,c)
def cse(mat):
    rr=[{i:c for i,c in enumerate(row) if c!=0} for row in mat]
    d=len(mat[0]); nodes=[]
    while True:
        cnt=Counter()
        for row in rr:
            ks=sorted(row)
            for s,i in enumerate(ks):
                for j in ks[s+1:]:
                    cnt[i,j,row[j]*pow(row[i],-1,5)%5]+=1
        if not cnt:break
        pair=min(cnt,key=lambda p:(-cnt[p],p[2] not in (1,4),p))
        if cnt[pair]<2:break
        i,j,r=pair
        nodes.append({i:1,j:r})
        for row in rr:
            if i in row and j in row and row[j]*pow(row[i],-1,5)%5==r:
                row[d+len(nodes)-1]=row.pop(i);del row[j]
    return nodes,rr
def stats(v):
    nodes,rows=v
    return (len(nodes),sum(max(0,len(row)-1) for row in nodes+rows),sum(c in (2,3) for row in nodes+rows for c in row.values()))
def emit(f,n,terms,optim):
    a=[[t[0][i] for i in range(8)]for t in terms]
    b=[[t[1][i] for i in range(28)]for t in terms]
    c=[[t[2][i] for t in terms]for i in range(56)]
    mats=[a,b,c]
    if optim: m=[cse(x) for x in mats]
    else:m=[([],[{i:v for i,v in enumerate(row) if v} for row in x]) for x in mats]
    print(n,len(terms),[stats(v)for v in m])
    f.write(f'void {n}(int d,int A[8][MAX],int B[28][MAX],int O[56][2*MAX])'+'{\n')
    names=['U','V','W']; sizes=[8,28,len(terms)]; widths=['MAX','MAX','2*MAX']
    f.write(f'int M[{len(terms)}][2*MAX];\n')
    for k,(nodes,rows) in enumerate(m):
        v=names[k]; base=['A','B','M'][k]; dst=['LA','LB','O'][k]; D=['d','d','2*d-1'][k]
        if nodes:f.write(f'int {v}[{len(nodes)}][{widths[k]}];\n')
        if k<2:f.write(f'int {dst}[{len(terms)}][MAX];\n')
        def line(target,row):
            t='+'.join(f'{c}*'+(f'{base}[{i}][j]' if i<sizes[k] else f'{v}[{i-sizes[k]}][j]') for i,c in sorted(row.items())) or '0'
            if k==2:t=t.replace('4*','-1*').replace('3*','-2*')
            f.write(f'for(int j=0;j<{D};j++) {target}[j]=(({t})%5+5)%5;\n')
        for i,row in enumerate(nodes):line(f'{v}[{i}]',row)
        for i,row in enumerate(rows):line(f'{dst}[{i}]',row)
        if k==1:f.write(f'for(int t=0;t<{len(terms)};t++) mul(d,LA[t],LB[t],M[t]);\n')
    f.write('}\n')
with open('gen.h','w') as f:
    for n,terms in zip(('reye','lille'),load()):
        verify(terms)
        for o in (0,1):emit(f,n+str(o),terms,o)
