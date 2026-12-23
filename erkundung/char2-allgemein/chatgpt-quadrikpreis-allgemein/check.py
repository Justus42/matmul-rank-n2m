"""Own finite GF(4) identity check and exact linear certificates.
The profile enumerations are necessary budgets, not decompositions.
"""
from fractions import Fraction as F
from itertools import product
from functools import reduce
from operator import xor

def mul(a,b):
    v=0
    while b:
        if b&1: v ^= a
        b >>= 1
        a <<= 1
        if a&4: a ^= 7
    return v
M=[[mul(a,b) for b in range(4)] for a in range(4)]
def sm(*v): return reduce(xor,v,0)
def dot(a,b): return sm(*(M[x][y] for x,y in zip(a,b)))
def vecadd(a,b): return tuple(x^y for x,y in zip(a,b))
def sc(k,a): return tuple(M[k][v] for v in a)
def cross(a,b): return tuple(M[a[(i+1)%3]][b[(i+2)%3]]^M[a[(i+2)%3]][b[(i+1)%3]] for i in range(3))
inv=[0]+[M[i][i] for i in range(1,4)]
assert all(M[i][inv[i]]==1 for i in range(1,4))
checks=0
# For each frame, all maps being tested are linear in (h,p).
# Consequently testing the four basis vectors checks all GF(4)^4 inputs.
for a in product(range(4),repeat=3):
    for b in product(range(4),repeat=3):
        N=cross(a,b); q0=N[2]
        if not q0: continue
        x,y,z=a; X,Y,Z=b
        r,s=M[N[0]][inv[q0]],M[N[1]][inv[q0]]
        assert z==M[r][x]^M[s][y] and Z==M[r][X]^M[s][Y]
        for j in range(4):
            h=int(j==0); p=tuple(int(j==i+1) for i in range(3))
            E=vecadd(cross(a,p),sc(h,N)); Ep=cross(b,p)
            assert dot(a,E)==dot(b,Ep)==0 and dot(a,Ep)==dot(b,E)
            P=E[2]; Xi=Ep[2]; eta=M[dot(b,E)][inv[q0]]
            phi=M[P][inv[q0]]; xi=M[Xi][inv[q0]]
            assert vecadd(p,sc(h,b))==vecadd(vecadd(sc(phi,b),sc(xi,a)),(0,0,eta))
            assert M[r][P]^M[y][eta]==E[0]
            assert M[s][P]^M[x][eta]==E[1]
            assert M[r][Xi]^M[Y][eta]==Ep[0]
            assert M[s][Xi]^M[X][eta]==Ep[1]
            left=sm(M[Z][P],M[z][Xi],M[q0][eta])
            right=sm(M[X][E[0]],M[Y][E[1]],M[x][Ep[0]],M[y][Ep[1]],M[q0][eta])
            assert left==right
            for i in range(3):
                for k in range(i,3):
                    assert M[q0][M[a[i]][p[k]^M[b[k]][h]]] == M[a[i]][sm(M[b[k]][P],M[a[k]][Xi],M[q0][eta] if k==2 else 0)]
            checks+=1
print("GF4 frame/basis checks:", checks, "(all scalar h,p by linearity)")

# Exact certificates in the same linear-form format as Fable's schranke.py.
VARS="m k g d e q rho u D mu K t".split()
def form(**v): return tuple(F(v.get(k,0)) for k in VARS)
def add(*terms): return tuple(sum(F(w)*a[i] for w,a in terms) for i in range(len(VARS)))
I1=form(m=2,k=-19,g=-7,d=-6,e=-6,K=1)
I2=form(m=1,k=-9,g=-3,d=-3,e=-3,rho=1)
OLD=form(D=7,u=5,mu=-3,K=-1)
C2=form(D=13,u=5,rho=-18,t=6,K=-1)
C3=form(D=13,u=2,rho=-9,t=-1,K=-1)
TMAX=form(u=3,rho=-3,t=-1)
NEW=add((1,C2),(6,C3))
RAW=add((1,C2),(6,TMAX))
assert NEW==form(D=91,u=17,rho=-72,K=-7)
assert RAW==form(D=13,u=23,rho=-36,K=-1)
assert add((1,NEW),(5,RAW)) == form(D=156,u=132,rho=-252,K=-12)
print("new: 7K <= 91D+17u-72rho")
print("desired: K <= 13D+11u-21rho <= 24A-21rho")
TOTAL=add((28,I1),(216,I2),(7,OLD),(3,NEW),(86,form(D=1,u=-1)),
          (408,form(g=1,d=1,q=1,D=-1)),(408,form(g=1,d=1,q=-1)),
          (21,form(mu=1)),(28,form(g=1)),(816,form(e=1)))
assert TOTAL==form(m=272,k=-2476)
print("certificate: 68m >= 619k + 7g + 204e")
ONLY=add((7,I1),(72,I2),(1,NEW),(17,form(D=1,u=-1)),
         (108,form(g=1,d=1,q=1,D=-1)),(108,form(g=1,d=1,q=-1)),
         (49,form(g=1)),(42,form(d=1)),(258,form(e=1)))
assert ONLY==form(m=86,k=-781)
print("without old quadratic bound: 86m >= 781k + 49g + 42d + 258e; slope",F(3819,781))

OLDTOTAL=add((1,I1),(18,I2),(1,OLD),(18,form(u=1,rho=-1)),(23,form(D=1,u=-1)),
             (30,form(g=1,d=1,q=1,D=-1)),(30,form(g=1,d=1,q=-1)),
             (3,form(mu=1)),(1,form(g=1)),(60,form(e=1)))
assert OLDTOTAL==form(m=20,k=-181)
QZERO=add((32,I1),(72,I2),(25,OLD),(1,NEW),(142,form(D=1,u=-1)),
          (408,form(g=1,d=1,D=-1)),(75,form(mu=1)),(32,form(g=1)),(408,form(e=1)))
assert QZERO==form(m=136,k=-1256)
print("q=0 conditional certificate: 17m >= 157k + 4g + 51e; slope",F(768,157))

new=F(3027,619); old=F(885,181)
print("slope:",new, "decimal %.10f"%new, "gain:",new-old,"equivalent beta:",F(96,7))
# Rational boundary of the relaxed constraints, not a decomposition.
# Set d=1, rho=2/3, D=u=2, t=0, g=e=mu=0, q=1, K=24
# k=68/3, m=(619/68)k=619/3.
corner=form(m=F(619,3),k=F(68,3),d=1,q=1,rho=F(2,3),u=2,D=2,K=24)
def val(a,b): return sum(x*y for x,y in zip(a,b))
for row in (I1,I2,OLD,C2,C3,TMAX,NEW):
    assert val(row,corner)>=0
assert val(TOTAL,corner)==0
print("relaxed corner (d=1): rho",F(2,3),"k",F(68,3),"m",F(619,3))

# Fable baseline and added new row (not existence of any procedures).
def feasible(m,k,mode):
    rest=m-8*k
    if rest<0:return False
    for g in range(rest//2+1):
        for d in range((rest-2*g)//3+1):
            for e in range((rest-2*g-3*d)//3+1):
                n=3*k+g+d+e
                if 2*g>d+e or 2*n>m:continue
                need=6*n-(2*m-k-g)
                if d==0 and need>0:continue
                rho=max(0,3*n-m)
                if rho>g+2*d-(not g and d>0):continue
                if need>24*(g+d):continue
                # monotone in rho: choose smallest admissible rho (as in Fable).
                if mode:
                    if 7*need>216*(g+d)-72*rho:continue
                    if need>72*(g+d)-36*rho:continue
                return True
    return False

def kmax(m,mode):
    k=68*m//619 if mode else 20*m//181
    while k>0 and not feasible(m,k,mode):k-=1
    return k
tab={m:(kmax(m,False),kmax(m,True)) for m in range(1,701)}
imp=[m for m,(x,y) in tab.items() if y<x]
assert all(y<=x for x,y in tab.values())
assert all(619*(5*m-y)>=3027*m for m,(x,y) in tab.items())
print("m<=700, improved versus Fable:",len(imp),"first twelve:",imp[:12])
for m in sorted(set([99,209,218,227,371,380,500,600,700]+imp[:4])):
    x,y=tab[m];print(m,x,y,5*m-x,5*m-y)
