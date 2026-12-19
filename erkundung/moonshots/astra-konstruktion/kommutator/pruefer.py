from itertools import product

def test_operator(s,q):
    # q is prime in this test. Coefficients in F_q.
    count=0
    for ex in product(range(q),repeat=s):
        for i in range(s):
            for j in range(s):
                def der(e):
                    x=list(e); c=x[i]; x[i]-=1
                    return tuple(x),c
                def mulx(e):
                    x=list(e); x[j]=1 if x[j]==q-1 else x[j]+1
                    return tuple(x)
                a,c=der(mulx(ex))
                b,d=der(ex)
                acc={}
                def add(t,u):
                    if u: acc[t]=(acc.get(t,0)+u)%q
                add(a,c)
                if d: add(mulx(b),-d)
                if i==j:
                    add(ex,-1)
                    if ex[i]==q-1:
                        x=list(ex); x[i]=0; add(tuple(x),-1)
                assert not any(acc.values()),(s,q,ex,i,j,acc)
                count+=1
    return count

def rank(A,q):
    B={}
    for v in A:
        z=v[:]
        for j,c in enumerate(z):
            if c==0: continue
            if j in B:
                z=[(a-c*b)%q for a,b in zip(z,B[j])]
            else:
                B[j]=[(a*pow(c,-1,q))%q for a in z]
                break
    return len(B)

def test_projective(s,q):
    points=[x for x in product(range(q),repeat=s)
            if next((a for a in x if a),0)==1]
    N=(q**s-1)//(q-1)
    assert len(points)==N
    totals=[]
    from math import prod
    for d in (1,2):
        mons=[v for v in product(range(q),repeat=s)
              if sum(v)>0 and (sum(v)-d)%(q-1)==0]
        assert len(mons)==N
        A=[[prod(pow(a,b,q) for a,b in zip(x,v))%q for v in mons]
           for x in points]
        assert rank(A,q)==N
        totals.append(N)
    return tuple(totals)

if __name__=="__main__":
    for s,q in ((4,3),(8,3),(4,5),(9,2)):
        print("Operator",s,q,test_operator(s,q))
    for s,q in ((4,3),(4,5)):
        print("Auswertung",s,q,test_projective(s,q))

