"""DIM/Frobenius-Profile; keine Verfahrenssuche."""

def rows(m,k):
    r=5*m-k
    t=m-8*k
    if t<0:return
    for g in range(t//2+1):
        for d in range((t-2*g)//3+1):
            for e in range((t-2*g-3*d)//3+1):
                h=t-2*g-3*d-3*e
                n=3*k+g+d+e
                S=2*m-k-g
                assert 5*r-24*m==n+g+2*d+2*e+h
                assert 3*m-8*(5*r-24*m)+10*g+15*d+15*e+5*h==0
                why=[]
                if 2*n>m:why.append("F2/2n")
                if d==0 and 6*n>S:why.append("Q0")
                if 6*n>S+h+12*g+24*d:why.append("Q+")
                if not why:
                    assert (2*m>=19*k if d==0 else m>=8*k+3)
                    assert 8*m>=67*k+7*g+24*e+5*h
                yield dict(g=g,d=d,e=e,h=h,n=n,S=S,why=why)

def closed(m,k):
    return not any(not a["why"] for a in rows(m,k))

def lo_formula(m):
    return max((24*m+11)//5,(327*m+66)//67,
               5*m-max(2*m//19,(m-3)//8))

if __name__=="__main__":
    for m in (18,19):
        k=2
        print("m =",m,"r =",5*m-k)
        for z in rows(m,k):print(z)
    print("m : B-040+39/8 alt, neue Formeln unten, B-043 oben")
    for m in list(range(18,33))+[33,34,40,41,42,100,200]:
        lo,hi=lo_formula(m),5*m-m//16
        old=max((24*m+11)//5,(39*m+7)//8)
        assert old<=lo<=hi
        assert closed(m,5*m-(lo-1)) or (lo-1)<(24*m+11)//5
        print(m,old,lo,hi)
    for k in range(2,31):
        for j in [0,1,2]:assert closed(8*k+j,k)
    print("Randklassen 0,1,2: Kontrolle für k=2..30")

