from pilot import *
def rawhom(T,d,U,m,leg):
    j=1 if leg==2 else 2
    H={a:null([x[j]for x in U if x[0]==a],leg*m)for a in range(1,64)}
    D=(1<<d)-1;M=(1<<m)-1
    rows=[XOR(ten((x[j]>>(k*d))&D,(z>>(k*m))&M,m)for k in range(leg))for x in T for z in H[x[0]]]
    return null(rows,d*m)
def trans(e,d,m):return sum(((e>>(i*m+j))&1)<<(j*d+i)for i in range(d)for j in range(m))
def indep(T,m,leg):return rank(ten(a,b if leg==2 else c,leg*m)for a,b,c in T)==len(T)
def compare(T,d,U,m,tag):
    b=rawhom(T,d,U,m,2);c=rawhom(U,m,T,d,3)
    bt=[trans(e,d,m)for e in b]
    eq=rank(bt+c)==len(b)==len(c)
    # B=>C if target's A×B independent.
    if indep(U,m,2):
        assert rank(bt+c)==len(c)
    # C=>B if source's A×C independent.
    if indep(T,d,3):
        assert rank(bt+c)==len(b)
    print(tag,'HomB / reverse HomC',len(b),len(c),'exact',eq,'sourceAC',indep(T,d,3),'targetAB',indep(U,m,2))
if __name__=='__main__':
    T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
    F=unit(1)
    for X,m,tag in [(F,1,'naive'),(T,16,'79'),(direct(T,16,F,1),17,'79+6'),(direct(T,16,T,16),32,'79+79')]+[(lambda a,b:(a,b,f))(*complete(f))for f in ('q_generic_seed13.json','q_seed13.json','q_degree2_seed13.json')]:
        compare(X,m,X,m,tag+' End');compare(F,1,X,m,tag+' naive->'); compare(X,m,F,1,tag+' ->naive')
