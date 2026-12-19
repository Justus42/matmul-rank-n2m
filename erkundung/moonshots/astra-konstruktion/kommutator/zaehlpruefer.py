from math import comb

S,R,N=16,4,4**15
RECT=[sum(1<<(4*i+j) for i in rows for j in cols)
      for rows in __import__("itertools").combinations(range(4),2)
      for cols in __import__("itertools").combinations(range(4),2)]
def count(z,d):
    t=S-z
    return ((R-1)**t+(R-1 if d==0 else -1)*(-1)**t)//R

def shell(k,d):
    return sum(comb(S,z)*count(z,d) for z in range(min(k,S)+1))

def desired(k,sign):
    # For plus: the four coordinates of one input column; for minus:
    # the four coordinates of one output row. Their positions do not matter.
    state={(0,0,False,True):1}
    for i in range(S):
        nxt={}
        for (z,w,hit,all_bad),c in state.items():
            for a in range(R):
                key=(z+(a==0),(w+a)%R,hit or (i<4 and a==0),
                     all_bad and (i>=4 or a==(1 if sign==1 else 3)))
                nxt[key]=nxt.get(key,0)+c
        state=nxt
    return sum(c for (z,w,hit,all_bad),c in state.items()
               if w==(1+sign)%R and
               (z<k or (z==k and not all_bad) or (z==k+1 and hit)))

def main():
    dp=[0]*(1<<S)
    save=[0]*(S+1)
    for I in range(1<<S):
        dp[I]=max([0]+[1+dp[I^r] for r in RECT if I&r==r])
        z=I.bit_count()
        save[z]+=dp[I]*(count(z,1)//2)
    assert sum(save)==59517152
    def ceildiv(a,b): return (a+b-1)//b
    for k in (0,5,6,7,15):
        m=shell(k,1)
        plus=shell(k+1,2)
        minus=shell(k+1,0)-(k==0)
        repair=sum(z*comb(S,z)*count(z,1)-save[z] for z in range(k+1))
        products=4*(plus+minus)+repair
        d_plus,d_minus=desired(k,1),desired(k,-1)
        args=[(e,d) for e,d in ((plus,d_plus),(minus,d_minus))]
        F=[ceildiv(N*d,N-(e-d)) for e,d in args]
        floor=4*sum(F)+repair
        print(k,m,products,products/m,products-floor,floor/m)
    # Restriction and evaluation counts are combinatorial; no giant tensor is formed.
if __name__=="__main__":
    main()

