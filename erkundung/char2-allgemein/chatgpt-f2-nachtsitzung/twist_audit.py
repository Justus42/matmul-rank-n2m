import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from twist_output import *
from twist_rankone import equations
import ast,re,json
# Independent field calculation: GF(8) with irreducible x^3+x+1.
def fm(a,b):
    v=0
    while b:
        if b&1:v^=a
        b>>=1;a<<=1
        if a&8:a^=11
    return v
def addv(a,b):return tuple(x^y for x,y in zip(a,b))
def scale(a,s):return tuple(fm(x,s)for x in a)
def getv(x):return tuple((x>>j)&1 for j in range(3))
def cr(a,b):return (fm(a[1],b[2])^fm(a[2],b[1]),fm(a[2],b[0])^fm(a[0],b[2]),fm(a[0],b[1])^fm(a[1],b[0]))
def ev(f,s):return (f&1)^fm((f>>1)&1,s)^fm((f>>2)&1,fm(s,s))
def pack(X):return sum(x<<(3*i)for i,x in enumerate(X))
def rowsfrom(C):return tuple(bits(x>>j&1 for x in C)for j in range(max(C,default=0).bit_length()))
def rlow(rows):
    B={}
    for x in rows:
        while x:
            t=(x&-x).bit_length()-1
            if t not in B:B[t]=x;break
            x^=B[t]
    return len(B)
def eqspace(A,B):
    return rlow(A)==rlow(B)==rlow((*A,*B))
def symeval(b,p,q):
    C=[]
    for i in range(12):
        L=[]
        for s in range(8):
            ell=addv(getv(p),scale(getv(q),s))
            bb=addv(getv(b[0]),addv(scale(getv(b[1]),s),scale(getv(b[2]),fm(s,s))))
            Z=matrix(1<<(i%6));fac=1 if i<6 else s
            for w in (1,2,4):
                v=cr(bb,getv(w));z=tuple(reduce(xor,(v[j]for j in range(3)if R>>j&1),0)for R in Z)
                L.extend(cr(ell,scale(z,fac)))
        C.append(pack(L))
    return rowsfrom(C)
def multieval(FG,p,q):
    d=3*len(FG)+1;C=[]
    for i in range(2*d):
        v=1<<(i%d);L=[]
        for s in range(8):
            fac=1 if i<d else s;ell=addv(getv(p),scale(getv(q),s))
            for t,(f,g) in enumerate(FG):
                a=getv((v>>(3*t))&7);bb=getv(1 if v>>(d-1)&1 else 0)
                y=addv(scale(a,fm(fac,ev(f,s))),scale(bb,fm(fac,ev(g,s))))
                L.extend(cr(ell,y))
        C.append(pack(L))
    return rowsfrom(C)
def independent_price(FG,L):
    d=3*len(FG)+1;W=basis(null(L,d));q=len(W)
    # Independent use of coefficient equations by evaluations, including all 8 points.
    A0=null(W,d);YY=[]
    for p,r in product(range(8),repeat=2):
        if not(p or r)or(p and r and p!=r):continue
        eqs=multieval(FG,p,r)
        for v in null((*eqs,*A0,*(u<<d for u in A0)),2*d):YY.append(tensor(p|(r<<3),v,2*d))
    py=basis(YY)
    E=[tensor(a,v,d)for a in (1,2,4)for v in W];tau=[]
    for x in E:
        # alternate construct tau in blocks via left a and right u
        T=0
        for a in range(3):
            u=(x>>(a*d))&((1<<d)-1)
            T^=tensor(1<<a,u<<d,2*d)^tensor(1<<(a+3),u,2*d)
        tau.append(T)
    L0=[]
    for i in range(len(FG)+1):
        for w in (1,2,4):
            vals=[]
            for a in (1,2,4):
                for v in W:
                    y=(v>>(3*i))&7 if i<len(FG)else (v>>(d-1))&1
                    vals.append(dot(a,cross(w,y)))
            L0.append(bits(vals))
    Q=[bits(dot(h,x)for x in tau)for h in null(py,12*d)]
    return rlow((*L0,*Q))-rlow(L0)
def main():
 reps=[(1,0,0),(1,0,2),(1,1,2),(1,2,0),(1,2,1),(1,2,2),(1,2,4)]
 ct=0
 for b in reps:
    for p,q in product(range(8),repeat=2):
        if p or q:assert eqspace(polynomial_constraints(b,p,q),symeval(b,p,q));ct+=1
 print('symmetric GF8 comparisons',ct)
 ct=0
 for f,g in product(range(1,8),repeat=2):
    if f==g or gcd(f,g)!=1:continue
    for p,q in product(range(8),repeat=2):
        if p or q:assert eqspace(equations(f,g,p,q,1),multieval(((f,g),),p,q));ct+=1
 print('rank one GF8 comparisons',ct)
 ct=0
 for F in FAMES:
    for r in range(6):
        FG=F+((1,0),)*r
        for p,q in product(range(8),repeat=2):
            if p or q:assert eqspace(equations_multi(FG,p,q),multieval(FG,p,q));ct+=1
 print('multi GF8 comparisons',ct)
 # Independent dual-price computation for all surviving degree-one planes.
 H=Counter();N=0
 for line in open('twist_plane1.txt'):
    if line.startswith('TOTAL'):continue
    b,s=line.split(' L ');B=ast.literal_eval(b);L=ast.literal_eval(s[:s.index(' [')])
    if len(L)!=2:continue
    F=((1,2),)+((1,0),)*len(B);r=independent_price(F,L);assert r==outputcheck(F,L)[-1] and r>0
    H[len(B),r]+=1;N+=1
 print('independent prices',N,sorted(H.items()))
 N=0
 for line in open('twist_plane2.txt'):
    if not line.startswith('PRICE '):continue
    M=re.match(r'PRICE (\(.*?\)) (\(.*?\)) (\(.*?\)) (\d+)',line); assert M
    S=ast.literal_eval(M[2]);L=ast.literal_eval(M[3]);r=int(M[4])
    F=((2,1),(2,4))+((1,0),)*len(S)
    assert independent_price(F,L)==r and r>0;N+=1
 print('independent two-moving prices',N)
 # True 79-term algorithm: verify the Brent contraction for the actual output L, and compare its Koszul subspace.
 j=json.load(open('pappus79.json'));m,terms=load('pappus79.json');full_check(m,terms)
 YY=[];L=[];P=[]
 for t,r in zip(terms,j['summanden']):
    p,q,x,y=t;out=bits(int(v)for row in r['w']for v in row)
    prod=prodv(*t,m)
    if p and q and p!=q:L.append(out)
    else:YY.append(prod)
    P.append((prod,out))
 # exact output coefficient test
 for a in range(3):
    for v in range(m):
        assert reduce(xor,(p for p,o in P if (o>>(a*m+v))&1),0)==tau(1<<a,1<<v,m)
 print('79 Brent',m,len(P),'Lrank',rank(L),'Yrank',rank(YY))
 Py=basis(YY)
 R=[bits(dot(z,tau(1<<a,1<<v,m))for a in range(3)for v in range(m))for z in null(Py,12*m)]
 assert rank((*L,*R))==rank(L)
 # Remove a genuine output direction required by target modulo Y.
 LB=list(basis(L));mut=None
 for i in range(len(LB)):
    M=LB[:i]+LB[i+1:];pr=rank((*M,*R))-rank(M)
    if pr>0:mut=(i,pr);break
 assert mut
 print('counterprobe remove output direction',mut)
 # Mutate one polynomial equation: omit highest term of a nonconstant pair.
 wit=None
 for f,g,p,q in product(range(1,8),range(1,8),range(8),range(8)):
    if not(p or q)or f==g or gcd(f,g)!=1:continue
    A=equations(f,g,p,q,1);B=A[:9] # intentionally omit degrees 3 and 4
    if not eqspace(A,B):wit=(f,g,p,q,rank(A),rank(B));break
 assert wit
 print('counterprobe omitted top coefficients',wit)
if __name__=='__main__':main()
