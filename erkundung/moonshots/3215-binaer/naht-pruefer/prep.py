import json,sys,itertools,collections,struct,random
def rows(f):
    for t in json.load(open(f)):
        yield tuple(sum(int(x) << i for i,x in enumerate(sum(t[k],[]))) for k in ('u','v','w'))
class Basis(dict):
    def add(self,x):
        while x:
            i=x.bit_length()-1
            if i not in self: self[i]=x;return
            x^=self[i]
    def red(self,x):
        for i in sorted(self,reverse=True):
            if x>>i&1:x^=self[i]
        return x
def rk(xs):
    b=Basis()
    for x in xs:b.add(x)
    return len(b)
for fn in (sys.argv[1:] if __name__=="__main__" else []):
    P=Basis();C=[0]*48
    for a,b,c in rows(fn):
        g=sum(b<<(32*j) for j in range(6) if a>>j&1);P.add(g)
        for i in range(48):
            if c>>i&1:C[i]^=g
    assert len(P)==79
    assert all(C[16*i+j]==sum(1<<(32*(2*i+k)+16*k+j) for k in range(2))
               for i in range(3) for j in range(16))
    Q=[[P.red(1<<(16*i+j)) for i in range(12) if i not in (0,4,8)] for j in range(16)]
    # Removed indices 0,4,8 are one coordinate from each of the 3 target generators.
    assert all(P.red((1<<(32*(2*i)+j))^(1<<(32*(2*i+1)+16+j)))==0
               for i in range(3) for j in range(16))
    for k in (1,2,3):
        H=collections.Counter(12*k-rk(v for j in S for v in Q[j]) for S in itertools.combinations(range(16),k))
        print(fn,k,sorted(H.items()),flush=True)
    rng=random.Random(2341)
    cols=[rng.getrandbits(64) for _ in range(192)]
    def compress(x):
        y=0
        while x:
            z=x&-x;y^=cols[z.bit_length()-1];x^=z
        return y
    with open(fn+'.dat','wb') as f:
        for j in range(16):
            for x in Q[j]:
                f.write(struct.pack('<QQQQ',compress(x),*((x>>(64*i))&((1<<64)-1) for i in range(3))))
