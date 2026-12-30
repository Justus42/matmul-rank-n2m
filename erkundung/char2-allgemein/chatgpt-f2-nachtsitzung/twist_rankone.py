import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from twist import *
# G_s = f(s) G + g(s) (w ⊗ xi), with f,g coprime deg<=2, ratio nonconstant.
def equations(f,g,p,q,w):
    cols=[]
    for i in range(8):
        v=1<<(i%4);sh=i//4
        poly=[0]*4
        for j in range(3):
            if f>>j&1:poly[j+sh]^=v&7
            if (g>>j&1) and v&8:poly[j+sh]^=w
        z=[0]*5
        for j,x in enumerate(poly):z[j]^=cross(p,x);z[j+1]^=cross(q,x)
        cols.append(sum(x<<(3*j)for j,x in enumerate(z)))
    return tuple(bits(x>>j&1 for x in cols)for j in range(15))
def step(f,g,w,W):
    ann=null(W,4); products=[]
    for p,q in product(range(8),repeat=2):
        if not(p or q):continue
        R=null((*equations(f,g,p,q,w),*ann,*(x<<4 for x in ann)),8)
        products.extend(tensor(p|(q<<3),x,8)for x in R)
    P=basis(products);N=null(P,48);rows=list(ann)
    for n in N:
        for a in range(3):rows.append(((n>>(8*a+4))^(n>>(8*(a+3))))&15)
    return basis(null(rows,4)),len(P)
def run(f,g,w):
    W=(1,2,4,8);h=[]
    while True:
        V,r=step(f,g,w,W);h.append((len(W),r,len(V)))
        if len(V)==len(W):return V,h
        W=V
def main():
    H=Counter();more=[]
    for f,g in product(range(1,8),repeat=2):
        if f==g or gcd(f,g)!=1:continue
        W,h=run(f,g,1)
        # G_s is nonzero transporter rank 3; xi !=0.
        ok=len(W)>=3 and any(x&8 for x in W)
        H[len(W),ok]+=1
        print(f,g,W,h,'candidate',ok)
        if ok:more.append((f,g,W))
    print('summary',sorted(H.items()),'remain',len(more))
if __name__=='__main__':main()
