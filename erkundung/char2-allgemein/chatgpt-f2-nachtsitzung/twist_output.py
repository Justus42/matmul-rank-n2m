import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from twist_hyper import *
def outputcheck(FG,L):
    n=len(FG);d=3*n+1;W=basis(null(L,d));ann=null(W,d);q=len(W)
    # All allowed Y products, including left rank one from binary p,q.
    Y=[]
    for p,r,eqs in kernels(FG):
        if p and r and p!=r:continue
        R=null((*eqs,*ann,*(x<<d for x in ann)),2*d)
        Y.extend(tensor(p|(r<<3),v,2*d)for v in R)
    P=basis(Y)
    # output covectors cross T. Basis of A⊗W and coordinates for linear constraints.
    E=[tensor(a,v,d)for a in (1,2,4)for v in W]
    rows=[]
    for i in range(n+1):
        for a in (1,2,4):
            def evalY(x):
                # contraction sum a_row^T cross(w, G_i(v_row))
                r=0
                for j in range(3):
                    v=(x>>(j*d))&((1<<d)-1)
                    g=((v>>(3*i))&7) if i<n else (1 if v>>(d-1)&1 else 0)
                    r^=(cross(a,g)>>j)&1
                return r
            rows.append(bits(evalY(x)for x in E))
    Q=null(rows,3*q);bad=[]
    for v in Q:
        y=reduce(xor,(E[j]for j in range(3*q)if v>>j&1),0)
        t=0
        for j in range(3):
            w=(y>>(j*d))&((1<<d)-1)
            t^=w<<(2*d*j+d);t^=w<<(2*d*(j+3))
        if rem(t,P):bad.append((v,y,t))
    return q,len(P),len(Q),rank(rem(t,P)for _,__,t in bad)
def main():
 H=Counter()
 for line in open('twist_plane1.txt'):
    if line.startswith('TOTAL'):continue
    b,s=line.split(' L ');B=eval(b,{'__builtins__':{}});L=eval(s[:s.index(' [')],{'__builtins__':{}})
    if len(L)!=2:continue
    F=((1,2),)+((1,0),)*len(B);h=outputcheck(F,L);H[len(B),h]+=1
    print(B,h)
 print('TOTAL',sorted(H.items()))
if __name__=='__main__':main()
