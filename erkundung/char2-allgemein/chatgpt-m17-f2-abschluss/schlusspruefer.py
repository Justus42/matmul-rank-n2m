"""Finite transcription checks and Opus tuple census. Python 3."""
from itertools import product
from profile_m17 import aux_tuples, inner_options

def mult(a,b,q,mod):
    s=0
    while b:
        if b&1:s^=a
        a<<=1;b>>=1
        if a&q:a^=mod
    return s

def cube_identity(q,mod):
    mul=lambda a,b:mult(a,b,q,mod)
    n=0
    for t,x,y in product(range(2,q),range(8),range(8)):
        a=[(x>>i)&1 for i in range(3)]
        b=[(y>>i)&1 for i in range(3)]
        v=[a[i]^mul(t,b[i]) for i in range(3)]
        T=mul(t,t^1)
        for i,j in [(1,2),(2,0),(0,1)]:
            p=(a[i]&b[j])^(a[j]&b[i])
            assert mul(mul(v[i],v[j]),v[i]^v[j])==mul(T,p)
        n+=1
    print('Fano-Kubiken, q =',q,':',n,'Paare mit Parameter, je drei Koeffizienten')
    return n

def last():
    profiles=[
        ('M17a',(5,0,1,0,0,7,2),124),
        ('M17b',(4,0,1,0,1,7,3),72),
        ('M17c',(4,1,1,0,0,8,4),3351),
    ]
    for name,p,expected in profiles:
        total=0
        for w,k,L,tag in inner_options(17,83,p):
            if tag:continue
            tuples=list(aux_tuples(17,83,p,2,w,k,L))
            if not tuples:continue
            assert all(x[9]<=p[2]+x[0]<=p[1]+2*p[2] for x in tuples)
            lower=3*p[-1]-w
            assert lower>p[1]+2*p[2]
            print(name,'(w,k,L) =',(w,k,L),'Tupel =',len(tuples),
                  'untere Schranke u_S =',lower,'obere =',p[1]+2*p[2])
            total+=len(tuples)
        assert total==expected
        print(name,': alte Tupel',total,'nach Kubikfilter 0')
    assert (24*17+7+4)//5==83
    assert 5*17-17//16==84
if __name__=='__main__':
    assert cube_identity(4,0b111)==128
    assert cube_identity(8,0b1011)==384
    last()
