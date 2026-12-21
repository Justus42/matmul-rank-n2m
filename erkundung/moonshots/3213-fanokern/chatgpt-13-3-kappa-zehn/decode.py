#!/usr/bin/env python3
"""Compute output masks from a product basis and check every coefficient."""
import json,sys
def verify(factors, m=13):
    allrows={}
    nr=len(factors)
    for h,(a,b,x,y) in enumerate(factors):
        assert 0<=a<8 and 0<=b<8 and 0<=x<1<<m and 0<=y<1<<m
        # The in-code right colors are contracted by the swap matrix J.
        left, right = a|(b<<3), y|(x<<m)
        assert left and right
        col=sum(right<<(2*m*i) for i in range(6) if left>>i&1)
        w=1<<h
        while col:
            i=col.bit_length()-1
            if i not in allrows:
                allrows[i]=col,w; break
            c,v=allrows[i];col^=c;w^=v
        assert col, ("dependent product",h)
    targets=[]; decoder=[0]*nr
    for i in range(3):
        for j in range(m):
            wanted=sum(1<<(2*m*(i+3*k)+k*m+j) for k in range(2))
            targets.append(wanted)
            col=wanted;w=0
            while col:
                idx=col.bit_length()-1
                c,v=allrows[idx];col^=c;w^=v
            for h in range(nr):
                if w>>h&1:decoder[h]|=1<<(i*m+j)
    flat=[0]*(12*m)
    for h,(a,b,x,y) in enumerate(factors):
        left,right=a|(b<<3),y|(x<<m)
        for i in range(6):
            if left>>i&1:
                for j in range(2*m):
                    if right>>j&1:flat[2*m*i+j]^=decoder[h]
    for i in range(12*m):
        expect=sum(1<<j for j in range(3*m) if targets[j]>>i&1)
        assert flat[i]==expect,("Brent coefficient vector",i)
    return [{"left_mask": a|(b<<3), "right_mask": y|(x<<m), "output_mask": o}
            for (a,b,x,y),o in zip(factors,decoder)]
def main():
    hits=0
    for f in sys.argv[1:]:
        with open(f) as file:
            records=iter(file)
            for line in records:
                if not line.startswith("hit "):continue
                F=[tuple(map(int,next(records).split())) for _ in range(64)]
                obj=verify(F); hits+=1
                with open(f"64er-{hits}.json","w") as dest:
                    json.dump(obj,dest,indent=2)
    print("Vollstaendig Brent-gepruefte 64er:",hits)
if __name__=="__main__":main()
