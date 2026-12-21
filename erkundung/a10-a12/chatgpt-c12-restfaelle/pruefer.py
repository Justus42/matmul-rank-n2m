#!/usr/bin/env python3
from collections import Counter

def dot(a,b):
    return sum((x&y).bit_count() for x,y in zip(a,b))%2

def vec(a):
    return tuple((a>>i)&1 for i in range(3))

def cross(a,b,mul):
    return tuple(mul(a[(i+1)%3],b[(i+2)%3]) ^ mul(a[(i+2)%3],b[(i+1)%3]) for i in range(3))

def pm(a,b):
    c=0
    while b:
        if b&1: c^=a
        a<<=1;b>>=1
    return c

F=[(tuple(x+2*y for x,y in zip(vec(a),vec(b))),cross(vec(a),vec(b),pm))
   for a in range(1,8) for b in range(1,8) if a!=b]

def rank(rows,mul):
    piv={}
    for row in rows:
        row=list(row)
        for i in range(len(row)):
            if not row[i]: continue
            if i not in piv:
                piv[i]=row
                break
            p=piv[i]
            row=[mul(v,p[i])^mul(w,row[i]) for v,w in zip(row,p)]
    return len(piv)

def exceptional7():
    E=[]
    for (x,y,z),n in F:
        f=pm(z,pm(z^x,z^y))
        index=sum(c<<i for i,c in enumerate(n))
        row=tuple(c*v for c in n for v in (z,y))
        E.append((index,f,row))
    done={}
    def rec(span,start):
        act=tuple(i for i,(n,f,_) in enumerate(E) if span.get(n)==f)
        if act not in done: done[act]=rank([E[i][2] for i in act],pm)
        for i in range(start,len(E)):
            n,f,_=E[i]
            if n not in span:
                rec(span|{k^n:v^f for k,v in span.items()},i+1)
    rec({0:0},0)
    h=dict(sorted(Counter(done.values()).items()))
    assert h=={0:1,1:20,2:147,3:220,4:189,5:32}
    print('Nr. 7, Ausnahme (rang R=2, Q in Koeffizientenebene):',h)

if __name__=='__main__':
    exceptional7()
