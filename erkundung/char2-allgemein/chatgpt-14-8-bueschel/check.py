def gm(x,y):
    # F4 = F2[w]/(w^2+w+1)
    return (x if y&1 else 0)^(((x<<1) ^ (7 if x&2 else 0)) if y&2 else 0)
class Basis:
    def __init__(self):self.b={}
    def red(self,x):
        while x:
            k=x.bit_length()-1
            if k not in self.b:return x
            x^=self.b[k]
        return 0
    def add(self,x):
        x=self.red(x)
        if x:self.b[x.bit_length()-1]=x
    def rank(self):return len(self.b)
def tensor(a,b):
    return sum(b<<(12*i) for i in range(6) if a>>i&1)
def tau(p,y):
    return tensor(1<<p,y)^tensor(1<<(p+3),y<<6)
for mode in (0,1):
    S=Basis()
    count=0
    for A in range(1,64):
        ell=[((A>>i)&1)^(((A>>(i+3))&1)<<1) for i in range(3)]
        X,Y=(ell[0],ell[1]) if mode==0 else (gm(2,ell[0])^ell[1],ell[2])
        for b in range(1,4096):
            rho=[gm(2,(b>>(2*i))&3)^((b>>(6+2*i))&3) for i in range(3)]
            if gm(X,rho[0])==gm(Y,rho[1])==gm(X^Y,rho[2]):
                S.add(tensor(A,b));count+=1
    allowed=[y for y in range(64) if all(S.red(tau(p,y))==0 for p in range(3))]
    assert S.rank()==66 and allowed==[0,21,42,63]
    print('GF4-Modus',mode,'Produkte',count,'Spannrang',S.rank(),'Zielrichtungen',allowed)
# Full arithmetical tuple list after G3, K+, Omega budget.
rows=[(a,b,u) for a in range(3) for b in range(3)
      if a+b>=2 for u in range(1,a+b+1)]
assert len(rows)==16
def j(d):return {1:0,2:0,3:1,4:3}[d]
for a,b,u in rows:
    D=a+b
    if D==2:
        print((a,b,u),'Rang2 und Rang3 ausgeschlossen')
    else:
        print((a,b,u),'Rang3-Rest','c>=',max(0,5-j(D)-j(u)),
              'Omega=',15+u+D,'Ausgabespann=',15+D)
print('Rest',sum(a+b>2 for a,b,u in rows))
