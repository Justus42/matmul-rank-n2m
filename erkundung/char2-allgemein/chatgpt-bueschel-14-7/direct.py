"""Independent direct enumeration of products for all coefficient-space quotients."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pencil import spaces,basis,red,rank3_pencil,test,tensor,pmul
from collections import Counter

def direct(forms,d):
    # explicitly enumerate every binary right matrix, no equation solver
    by_sig={}
    for b in range(1<<(2*d)):
        lo=b&((1<<d)-1);hi=b>>d
        qr=[]
        for i in range(3):
            p,q=forms[2*i:2*i+2]
            qr.append(((p&lo).bit_count()%2)
               |((((q&lo).bit_count()^(p&hi).bit_count())%2)<<1)
               |(((q&hi).bit_count()%2)<<2))
        sig=tuple(qr);by_sig.setdefault(sig,[]).append(b)
    rows=[]
    for a in range(1,16):
        ls=(a&3,a>>2,(a&3)^(a>>2))
        for sig,bs in by_sig.items():
            ds=tuple(pmul(l,q) for l,q in zip(ls,sig))
            if ds not in ((0,0,0),(6,6,6)):continue
            for b in bs:rows.append(tensor(a,b,d))
    P=basis(rows)
    targets=[(1<<(2*d*(2*i)+d+j)) ^ (1<<(2*d*(2*i+1)+j)) for i in range(2) for j in range(d)]
    miss=sum(bool(red(t,P)) for t in targets)
    return len(P),miss

counts=Counter(); n=0
for L in spaces(6):
    n+=1
    piv=basis(L); nonpiv=[j for j in range(6) if j not in piv]
    d=len(nonpiv); forms=[]
    for j in range(6):
        q=red(1<<j,piv)
        forms.append(sum(1<<i for i,p in enumerate(nonpiv) if q>>p&1))
    if not rank3_pencil(forms):continue
    a=test(forms,d)
    b=direct(forms,d)
    assert a[:2]==b,(L,a,b)
    assert b[1]>0
    counts[d,b[1]]+=1
print("all relation spaces",n)
print("independent direct product enumeration agrees")
for (d,miss),count in sorted(counts.items()):
    print("dimension",d,"missed target basis vectors",miss,"cases",count)
