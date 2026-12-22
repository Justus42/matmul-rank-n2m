from itertools import product
F=range(1,8)
keys=[(p,q,a,b) for p in F for q in F if p!=q for a,b in product(range(4),repeat=2) if a or b]
keep=[i for i,(p,q,a,b) in enumerate(keys) if a==0 or (a==1 and p==1) or (a==2 and p==2)]
def dot(p,q):return (p&q).bit_count()%2
rows={}
with open('table.txt') as f:
    N,K=map(int,f.readline().split());assert K==630
    for line in f:
        R,S,bits,mask,z=line.split();R,S,bits=map(int,(R,S,bits))
        n=next(n for n in F if not dot(n,R) and not dot(n,S))
        a0=bits&1;b0=bits>>3&1
        feature=((n if a0 else 0)|((n if b0 else 0)<<3))
        # n⊗r0 represented as coordinates for n*a0 and n*b0
        for i in keep:
            if z[i]=='.':continue
            p,q,a,b=keys[i]
            x=(a0 if a==1 else b0 if a==2 else 0)
            pred=(dot(n,q)*x)^((b&1)*a0*dot(n,1))^((b>>1&1)*b0*dot(n,2))^((b&1)*int(mask[0]))^((b>>1&1)*int(mask[1]))
            assert pred==int(z[i]),(R,S,bits,keys[i],pred,z[i])
        zz=''.join(z[i] for i in keep)
        if '1' in mask or '1' in zz:
            # including feature in dedup has no effect on row independence criterion
            rows.setdefault((mask,zz,feature),(R,S,bits))
print(len(rows),len(keep))
for (mask,z,feat),(R,S,bits) in rows.items():print(R,S,bits,mask,z,feat)
