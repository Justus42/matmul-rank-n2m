"""Binary path evaluations and the Fano incidence test. Python 3.10+."""
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from functools import lru_cache
import json
from pathlib import Path


def bits(row):
    return sum((int(x) & 1) << i for i, x in enumerate(row))


def tensor(a, b, width):
    return sum(b << (i * width) for i in range(a.bit_length()) if a >> i & 1)


def reduce_row(x, basis):
    mask = 0
    while x and x.bit_length() in basis:
        y, coeff = basis[x.bit_length()]
        x ^= y
        mask ^= coeff
    return x, mask


def span(rows):
    basis = {}
    for i, row in enumerate(rows):
        x, mask = reduce_row(row, basis)
        if x:
            basis[x.bit_length()] = x, mask ^ (1 << i)
    return basis


def rank(rows):
    return len(span(rows))


def endpoints(a, b):
    return a, b, a ^ b


def check(ok):
    if not ok:
        raise ValueError("consistency check failed")


def recover(terms):
    # Forget the ordered frames on the five rank-two lines.
    choices = []
    for term in terms:
        a, b = map(bits, zip(*term["u"]))
        p, q = (bits(row) for row in term["v"])
        line = sorted(endpoints(a, b))
        frames = []
        if 0 in line:
            frames.append((a, b))
        else:
            for color in permutations(range(3)):
                frames.append((line[color.index(0)], line[color.index(1)]))
        choices.append([(x, y, p, q) for x, y in frames])
    hits = []
    count = passed = 0
    for candidate in product(*choices):
        count += 1
        paths = [sum(tensor(u, v, 5) << (15*c)
                     for c, (u, v) in enumerate(zip(endpoints(x, y), endpoints(q, p))))
                 for x, y, p, q in candidate]
        if rank(paths) > 10:
            continue
        passed += 1
        basis = span(tensor(x | y << 3, p | q << 5, 10) for x, y, p, q in candidate)
        if all(not reduce_row((1 << (10*i+j)) | (1 << (10*i+j+35)), basis)[0]
               for i, j in product(range(3), range(5))):
            hits.append(candidate)
    print("HK 5: frames", count, "path rank <=10", passed, "completions", len(hits))
    check(any(all((x, y) == tuple(map(bits, zip(*term["u"])))
                  for (x, y, p, q), term in zip(hit, terms)) for hit in hits))
    return hits[0]


def control():
    # Two disjoint column blocks. Do not read the output factors.
    source = Path(__file__).resolve().parents[3] / "verfahren/3x2x5-r25-hk71.json"
    terms = json.loads(source.read_text())["products"]
    rows, paths, omega = [], [], []
    recovered = recover(terms)
    for offset in (0, 5):
        for a, b, raw_p, raw_q in recovered:
            p, q = raw_p << offset, raw_q << offset
            rows.append(tensor(a | b << 3, p | q << 10, 20))
            path = sum(tensor(x, y, 10) << (30 * c)
                       for c, (x, y) in enumerate(zip(endpoints(a, b), endpoints(q, p))))
            paths.append(path)
            if 0 not in endpoints(a, b):
                omega.append(path)
    basis = span(rows)
    check(len(rows) == len(basis) == 50)
    for i, j in product(range(3), range(10)):
        target = sum(1 << ((i + 3*k)*20 + 10*k + j) for k in range(2))
        residual, mask = reduce_row(target, basis)
        check(residual == 0)
        for l, r in product(range(6), range(20)):
            parity = sum((mask >> t & 1) * (row >> (20*l+r) & 1)
                         for t, row in enumerate(rows)) % 2
            check(parity == (l % 3 == i and r % 10 == j and l // 3 == r // 10))
    check(rank(paths) == 20)
    print("HK 5+5: products=50 outputs=30 equations=3600 errors=0",
          "path_rank=", rank(paths), "omega=", len(omega),
          "omega_path_nullity=", len(omega)-rank(omega))


from itertools import combinations
# GF(2^10), t^10+t^3+1. All checked minors have degree <= 9.
# The powers of t visit the 1023 nonzero elements (checked below).
ex=[]; log={}
v0=1
for i in range(1023):
    assert v0 not in log
    ex.append(v0); log[v0]=i
    v0<<=1
    if v0&1024: v0^=1033
assert v0==1 and len(log)==1023
ex+=ex
def mul(x,y):
    return ex[log[x]+log[y]] if x and y else 0
inv={x:ex[1023-log[x]] for x in log}
def rk(vecs):
    base={}
    for vv in vecs:
        v=list(vv)
        for i in range(len(v)):
            x=v[i]
            if x:
                if i not in base:
                    base[i]=[mul(inv[x],y) for y in v]; break
                v=[y^mul(x,z) for y,z in zip(v,base[i])]
    return len(base)
def dot(a,b):
    return (a&b).bit_count()%2
AA=[(p,q) for p in range(1,8) for q in range(1,8) if p!=q]
P=[(1,)+tuple(((p>>i)&1)^(((q>>i)&1)<<1) for i in range(3)) for p,q in AA]
N=[next(n for n in range(1,8) if not dot(n,p) and not dot(n,q)) for p,q in AA]
C=[tuple(x if (n>>i)&1 else 0 for i in range(3) for x in v) for n,v in zip(N,P)]
def flats(depth):
    out=set()
    for I in combinations(range(42),depth):
        vs=[P[i] for i in I]
        if rk(vs)==depth:
            out.add(tuple(j for j in range(42) if rk(vs+[P[j]])==depth))
    return out

def geometry():
    for d in (2,3):
        groups=flats(d)
        bad=[I for I in groups if rk([C[i] for i in I])<len(I)]
        print("flats",d,len(groups),"deficient (size, normals, raw rank)",
              sorted(Counter((len(I),len({N[i] for i in I}),rk([P[i][1:] for i in I])) for I in bad).items()))
        if d==2:
            check(not bad)
        else:
            for I in bad:
                for J in combinations(I,3):
                    if rk([P[i] for i in J])==3 and rk([P[i][1:] for i in J])<3:
                        check(len({N[i] for i in I})==1)
    for n in range(1,8):
        line=[i for i in range(42) if N[i]==n]
        for J in combinations(line,3):
            check(rk([P[i] for i in J])==3)
    print("all line triples independent")
control()
geometry()

def budgets():
    for m in (11,12):
        out=set()
        for k,t,u in product(range(7,m+1),range(m-10),range(3)):
            L=3*k-12-t
            if L>2*m-1 or (k==m and L!=2*m-1):
                continue
            G=m-k
            if L-u+12+6*G-3*(m-11-t)<=3*m+1:
                out.add((k,L,u))
        print("cubic budget",m,sorted(out))
        check(all(k>=11 or (k,L,u)==(10,18,2) for k,L,u in out))
    # Maps from a 3 by 2 tensor to a 3-vector, tested on all fibres.
    constraints=[tensor(q,tensor(p,h,2),6) for p,q,h in
                 product(range(1,8),range(1,8),range(1,4))
                 if not dot(p,h) and not dot(p,q)]
    print("two coordinates: constraint rank",rank(constraints))
    check(rank(constraints)==13)
    for skip in range(1,8):
        check(rank(tensor(q,p,3) for p,q in product(range(1,8),repeat=2)
                   if p!=skip and not dot(p,q))==8)
    print("six fixed points: constraint rank 8 for every omission")
budgets()

def project(f,g,es):
    def div(x,y):
        return mul(x,inv[y])
    # coordinates j, Y and Z of first map, X and Z of second
    def prod(x,y,z,b):
        return tensor(x|(y<<2)|(z<<4),sum(v<<(2*k) for k,v in enumerate(b)),10)
    def path(x,y,z,b):
        return sum(mul(a,v)<<(3*(5*i+k)) for i,a in enumerate((x,y,z)) for k,v in enumerate(b))
    Y=[]; Yp=[]
    for p in range(1,8):
        x,y,z=[p>>i&1 for i in range(3)]
        for w in ([1] if p==3 else [])+([] if x else [2*y+4*z])+([] if y else [8*x+16*z]):
            for l,r in product((1,2),repeat=2):
                Yp.append(path(x*l,y*l,z*l,[r*(w>>i&1) for i in range(5)]))
                Y.append(prod(x*l,y*l,z*l,[r*(w>>i&1) for i in range(5)]))
    O=[]; Op=[]
    for i,j in es+[(i,0) for i,(_,x,y,z) in enumerate(P) if not x or not y]:
        _,x,y,z=P[i]
        b=[j,div(mul(x^y,j),mul(f,x)) if x else y,div(mul(z,j),mul(f,x)) if x else z,
           div(mul(x^y,j),mul(g,y)) if y else x,div(mul(z,j),mul(g,y)) if y else z]
        check(max(b)<4)
        O.append(prod(x,y,z,b))
        Op.append(path(x,y,z,b))
    # Every diagonal target must be obtainable.
    base=span(Y+O)
    deficit=15+rank(Yp+Op)-len(base)
    deficits[deficit]+=1
    for i,k in product(range(3),range(5)):
        if reduce_row((1<<(20*i+2*k+1))|(1<<(20*i+2*k+10)),base)[0]:
            check(deficit>0)
            return False
    check(deficit==0)
    return True

deficits=Counter()
def exceptional():
    def div(x,y):
        return mul(x,inv[y])
    def options(x,y,z,j,a):
        row=[mul(j,div(v,a)) for v in (x^a,y^a,z)]
        s=next(v for v in row if v)
        return [div(s,l) for l in (1,2,3) if
                all(div(v,div(s,l))<4 for v in row)]
    groups={}
    for i,(_,x,y,z) in enumerate(P):
        if not x or not y or x==y:
            continue
        for j in (1,2,3):
            for f,g in product(*(options(x,y,z,j,a) for a in (x,y))):
                groups.setdefault((f,g),[]).append((i,j))
    survivors=[]
    for (f,g),es in groups.items():
        rows=[[1,0,0,0,0,0],[0,0,0,1,0,0],[1,1,1,1,0,0]]
        for i,j in es:
            _,x,y,z=P[i]
            rows.append([v if N[i]>>b&1 else 0 for b in range(3)
                         for v in (div(j,x),div(j,y))])
        if rk(rows)<6:
            continue
        survivors.append((f,g,es))
    print("exceptional pairs",len(groups),"rank six upper bound",len(survivors))
    final=Counter()
    for f,g,es in survivors:
        es=es+[(i,j) for i,(_,x,y,z) in enumerate(P) if x==y and x
               for j in (1,2,3) if div(mul(z,j),mul(x,f))<4 and div(mul(z,j),mul(x,g))<4]
        paths=[]; terms=[]; normals=[]
        for i,j in es:
            _,x,y,z=P[i]
            paths.append(mul(x^y,j) | mul(z,j)<<3)
            terms.append(tensor((x^y)|(z<<2),j,2))
            normals.append([v if N[i]>>b&1 else 0 for b in range(3)
                            for v in (div(j,x),div(j,y))])
        for a,b in combinations(sorted(set(paths)),2):
            if a>b or a^b<max(a,b) and a^b in paths:
                continue
            I=[i for i,v in enumerate(paths) if v in (a,b,a^b)]
            if rank(terms[i] for i in I)<4: continue
            if rk([[1,0,0,0,0,0],[0,0,0,1,0,0]]+[normals[i] for i in I])<6:continue
            if not project(f,g,[es[i] for i in I]):continue
            final[(f,g,tuple(sorted({N[es[i][0]] for i in I})))]+=1
    print("projected deficits",sorted(deficits.items()),"completions",len(final))
    check(deficits and not final)
exceptional()
