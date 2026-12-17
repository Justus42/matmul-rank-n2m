import itertools, numpy as np
# Reye configuration = D4 root lines. points: e_i +- e_j (12). lines: triples of points with a linear dependency a+b+c=0 up to signs (16)
def reye():
    pts=[]
    for i,j in itertools.combinations(range(4),2):
        for sg in (1,-1):
            v=[0]*4; v[i]=1; v[j]=sg; pts.append(tuple(v))
    # colour classes (triality frames): pairs {i,j} | complement
    def col(v):
        supp=tuple(i for i in range(4) if v[i])
        return {(0,1):0,(2,3):0,(0,2):1,(1,3):1,(0,3):2,(1,2):2}[supp]
    lines=[]
    for a,b,c in itertools.combinations(pts,3):
        if len({col(a),col(b),col(c)})<3: continue
        M=np.array([a,b,c])
        if np.linalg.matrix_rank(M)==2:
            tri=sorted([a,b,c],key=col)
            lines.append(tuple(tri))
    return pts,col,lines
def framed(line):
    # return g,h with g prop to colour0 pt, h prop colour1 pt, g+h prop colour2 pt
    a,b,c=[np.array(x) for x in line]
    for sa in (1,-1):
        for sb in (1,-1):
            v=sa*a+sb*b
            if (v==c).all() or (v==-c).all(): return tuple(sa*a),tuple(sb*b)
    raise Exception
if __name__=='__main__':
    pts,col,lines=reye()
    print(len(pts),len(lines))
    from collections import Counter
    print(Counter(p for l in lines for p in l))
    for i,l in enumerate(lines): print(i,l,framed(l))
