Außerhalb der Stufen, ungeprüft, kein Status.

# F1 – Fano-Verklebung über F₂: 79 Produkte bei m = 16

**Gerechnet (Programm).** Der vorgeschriebene Doppelkeim trägt. Er liefert eine explizite Zerlegung mit 79 Produkten für ⟨3,2,16⟩ über F₂. Alle 192 Matrixeinheitenpaare bzw. 9.216 Brent-Gleichungen der wieder eingelesenen JSON stimmen. Eine gesonderte ganzzahlige Tensorakkumulation mit anschließender Reduktion mod 2 bestätigt den Sollträger (96 ungerade Einträge, 0 Abweichungen). Dies ist eine Obergrenze, keine Minimalitätsaussage.

## Lesestand

`Justus42/matmul-rank-n2m`, `main`, Commit `70d9329c32bac557a72796f895ddd0e97323c451`. Die vier gelesenen Blob-IDs wurden gegen diesen Commit kontrolliert.

- [fable-dichte.md](https://github.com/Justus42/matmul-rank-n2m/blob/70d9329c32bac557a72796f895ddd0e97323c451/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md), §§2, 5, 6 (F1), Blob `2fb13456b0984b26a4a2df4dd7f8c8ab3d00081b`.
- [codex-pappus-m1.md](https://github.com/Justus42/matmul-rank-n2m/blob/70d9329c32bac557a72796f895ddd0e97323c451/erkundung/steigung-fuenf/pappus/codex-pappus-m1.md), Blob `ab35332f286cce44de5ba31576f71554579e5e84`.
- [codex-pappus-koerper.py](https://github.com/Justus42/matmul-rank-n2m/blob/70d9329c32bac557a72796f895ddd0e97323c451/erkundung/steigung-fuenf/pappus/codex-pappus-koerper.py), insbesondere `Field.complete`, Blob `e87888c239546030aab87f7e4ebcd1e2ff21d624`.
- [3x2x17-r84-gf2.json](https://github.com/Justus42/matmul-rank-n2m/blob/70d9329c32bac557a72796f895ddd0e97323c451/erkundung/steigung-fuenf/pappus/3x2x17-r84-gf2.json), Kopf und Produktformat, Blob `1075ceb53fb9e0a44996af197b245a54d2d3e85a`.

Keine Repo-Änderung.

## Aufbau und Messung

Erster Keim wie M1: a = (100,010,110), b = (101,011,111), neun lexikographisch angeordnete Terme. Die zehn farbigen Punktrelationen haben Rang neun im formalen 18-dimensionalen Zeilenraum. Zweiter Keim unter g(x,y,z)=(x+z,y+z,z), mit eigenen rechten Zeilen. Der einzige identifizierte Term ist (0,1) der ersten Kopie und (0,0) der zweiten. Quotient der direkten Summe der beiden 9-dimensionalen Räume durch genau zwei unabhängige Relationen: Gleichheit der beiden ρ-Zeilen und Gleichheit der beiden σ-Zeilen. Danach wird der zweite gemeinsame Term als Duplikat entfernt. Die übrigen fünf geometrisch übereinstimmenden Paare behalten ihre getrennten rechten Rahmen.

| Kern | ℓ | m | P1 | P2 | P3 | Q | W | W+Q | ε | σ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ein Keim |9|9|6|6|5|9|17|26|1|1|
| F1 |17|16|11|11|9|17|31|48|2|0|

Blockkontrolle vor jeder Rangmessung: Löse B_u C_t A_u = δ_ut I₂ und kontrolliere alle Blöcke. Für F1 289 Blöcke und 1156 skalare Kontrollen, keine Fehler. Farbsumme direkt, Q unabhängig modulo W. Alle Zielwerte stimmen. Die C5-Ergänzung wählt eine Basis aus 17 Q-Erzeugern und 31 farbigen Ecken; 17 Produkte vom Typ (2,2) und 62 vom Typ (1,1), insgesamt 79. JSON nach dem Format der M1-Datei, Koeffizienten als Strings.

**Abgrenzung:** Nur die verlangte Verklebung, keine Alternativsuche (der erste Test trägt), kein vollständiger Sweep der 168·6 Bilder, keine Lean-Formalisation. Die Rechnung verwendet einen eigenständigen GF(2)-Bitvektor-Algorithmus und die C5-Formeln aus der Lesebasis; keine Gleitkommazahlen und keine externen Bibliotheken. Die Koordinatenbasis des Quotienten wird per RREF gewählt. Aus direkten Summen folgt eine asymptotische Obergrenze 79/16 = 4,9375 über F₂.

## Unveränderte Rohausgabe

Python 3.13.5, `python -B fano_f1.py`.

```text
seed colored points 10 relation rank 9
seed blocks 81 scalar checks 324 errors 0
seed ell m P1 P2 P3 Q W total eps sig 9 9 6 6 5 9 17 26 1 1
geometrically coincident term pairs [((0, 0), (0, 1)), ((0, 1), (0, 0)), ((1, 0), (1, 1)), ((1, 1), (1, 0)), ((2, 0), (2, 1)), ((2, 1), (2, 0))]
identified term (0, 1) (0, 0) right relation rank 2
other coincident pairs retain separate right frames True
glued blocks 289 scalar checks 1156 errors 0
glued ell m P1 P2 P3 Q W total eps sig 17 16 11 11 9 17 31 48 2 0
products 79
3x2x16-r79-gf2.json sha256 ce5e9d5f50a8953af043b2a003c835d4504919354faee664b4fced3e287d11ef
types [((1, 1), 62), ((2, 2), 17)]
unit pairs 192 failed 0 Brent equations 9216 errors 0
integer tensor nonzero 3250 odd 96 mismatches 0
```

## Vollständiger ausführbarer Code (`fano_f1.py`)

```python
"""F1: exact GF(2) Fano gluing; standalone Python standard library."""
from itertools import product
from collections import Counter
from functools import reduce
from operator import xor
from pathlib import Path
import hashlib, json


def sum2(xs):
    return reduce(xor, xs, 0)


def bits(x, n):
    return [(x >> i) & 1 for i in range(n)]


def support(x):
    while x:
        b = x & -x
        yield b.bit_length()-1
        x ^= b


def dot(x, y):
    return (x & y).bit_count() % 2


def rref(rows, n):
    a = list(rows)
    piv = []
    for j in range(n):
        i = len(piv)
        k = next((k for k in range(i, len(a)) if (a[k] >> j) & 1), None)
        if k is None:
            continue
        a[i], a[k] = a[k], a[i]
        for k in range(len(a)):
            if k != i and (a[k] >> j) & 1:
                a[k] ^= a[i]
        piv.append(j)
    return a, piv


def rank(rows, n):
    return len(rref(rows, n)[1])


def quotient(rel, n):
    a, piv = rref(rel, n)
    free = [j for j in range(n) if j not in piv]
    image = [0]*n
    for k,j in enumerate(free):
        image[j] = 1 << k
    for i,j in enumerate(piv):
        image[j] = sum(((a[i] >> k) & 1) << l for l,k in enumerate(free))
    assert all(not apply(r, image) for r in rel)
    return image, len(free)


def apply(v, image):
    return sum2(image[i] for i in support(v))


def outer(x, y, m):
    return sum(y << (i*m) for i in support(x))


def seed():
    a = [1,2,3]  # 100,010,110 (coordinate 0 is low bit)
    b = [x ^ 4 for x in a]
    frames = list(product(a,b))
    sums = {}
    for k,(g,h) in enumerate(frames):
        r,s = 1 << (2*k), 1 << (2*k+1)
        for c,(x,y) in enumerate(((g,s),(h,r),(g^h,r^s))):
            sums[c,x] = sums.get((c,x),0) ^ y
    assert len(sums) == 10
    image,m = quotient(sums.values(),18)
    print('seed colored points',len(sums),'relation rank',18-m)
    return [(g,h,image[2*k],image[2*k+1]) for k,(g,h) in enumerate(frames)],m


def transform(x):
    return x ^ (3 if x & 4 else 0)


def glue(c,m):
    i,j = 1,0  # (0,1) of first, (0,0) of second
    g,h,r,s = c[i]
    G,H,R,S = c[j]
    assert (g,h) == (transform(G),transform(H))
    rel = [r ^ (R << m), s ^ (S << m)]
    image,d = quotient(rel,2*m)
    first = [(g,h,apply(r,image),apply(s,image)) for g,h,r,s in c]
    second = [(transform(g),transform(h),apply(r<<m,image),apply(s<<m,image)) for g,h,r,s in c]
    assert first[i] == second[j]
    duplicates = [(a,b) for a,t in enumerate(first) for b,u in enumerate(second) if t[:2]==u[:2]]
    print('geometrically coincident term pairs',[(divmod(a,3),divmod(b,3)) for a,b in duplicates])
    print('identified term',divmod(i,3),divmod(j,3),'right relation rank',2*m-d)
    print('other coincident pairs retain separate right frames',all(first[a][2:]!=second[b][2:] for a,b in duplicates if (a,b)!=(i,j)))
    assert all(first[a][2:]!=second[b][2:] for a,b in duplicates if (a,b)!=(i,j))
    return first+second[:j]+second[j+1:],d


def groups(c,m):
    return [list(z) for z in zip(*[(outer(g,r,m),outer(g,s,m),outer(h,r,m),outer(g^h,r^s,m)) for g,h,r,s in c])]


def measure(label,c,m):
    n,d = len(c),3*m
    system = []
    for i,(g,h,r,s) in enumerate(c):
        assert g and h and g!=h and r and s and r!=s
        for j,x in enumerate((g,h)):
            for k,y in enumerate((r,s)):
                system.append(outer(x,y,m) | ((1 << (d+i)) if j==k else 0))
    red,piv = rref(system,d)
    assert all(row==0 for row in red[len(piv):])
    dual = [0]*d
    for row,p in zip(red,piv):
        dual[p] = row >> d
    assert all(apply(row & ((1<<d)-1),dual)==row>>d for row in system)
    print(label,'blocks',n*n,'scalar checks',4*n*n,'errors 0')
    z = groups(c,m)
    dims = [rank(x,d) for x in z]
    w = rank(sum(z[1:],[]),d)
    total = rank(sum(z,[]),d)
    dr = rank([x for t in c for x in t[2:]],m)
    print(label,'ell m P1 P2 P3 Q W total eps sig',n,dr,*dims[1:],dims[0],w,total,n+dr-w,3*dr-n-w)
    assert dr==m and dims[0]==n and total==sum(dims)
    return n,dr,*dims[1:],w,total


def matrix(x,nr,nc):
    return [bits(x >> (i*nc),nc) for i in range(nr)]


def complete(c,m):
    # C5 completion from codex-pappus-koerper.py, specialized to GF(2).
    n,d = len(c),3*m
    z = groups(c,m)
    rows = sum(z,[])
    chosen = []
    span = {}
    for p,row in enumerate(rows):
        x = row
        while x:
            j = (x & -x).bit_length()-1
            if j in span:
                x ^= span[j]
            else:
                span[j] = x
                chosen.append(p)
                break
    assert len(chosen)==d and chosen[:n]==list(range(n))
    a,piv = rref([rows[p] | (1 << (d+i)) for i,p in enumerate(chosen)],d)
    assert piv==list(range(d))
    dual = [sum(((row >> (d+j)) & 1) << i for i,row in enumerate(a)) for j in range(d)]
    assert all(dot(rows[p],v)==int(i==j) for i,p in enumerate(chosen) for j,v in enumerate(dual))
    terms = [(matrix(outer(g,1,2)^outer(h,2,2),3,2),matrix(r | (s<<m),2,m),matrix(v,3,m)) for (g,h,r,s),v in zip(c,dual)]
    forms = {1:((3,2),(1,3)),2:((2,3),(3,1)),3:((2,2),(1,1))}
    for p,v in zip(chosen[n:],dual[n:]):
        color,i = divmod(p,n)
        g,h,r,s = c[i]
        x,y = [(g,r),(g,s),(h,r),(g^h,r^s)][color]
        adj = v ^ sum2(t for row,t in zip(z[color],dual[:n]) if dot(row,v))
        for (u,b),out in zip(forms[color],(adj,v)):
            terms.append((matrix(outer(x,u,2),3,2),matrix(outer(b,y,m),2,m),matrix(out,3,m)))
    assert len(terms)==2*d-n
    return terms


def verify(path):
    raw = path.read_bytes()
    data = json.loads(raw)
    m = data['m']
    assert (data['format_version'],data['n'],data['k'],m,data['rank'],data['ring'])==(1,3,2,16,79,'GF(2)')
    assert len(data['products'])==79
    terms=[]
    for p in data['products']:
        term=[]
        for key,(nr,nc) in zip('uvw',((3,2),(2,m),(3,m))):
            rows=p[key]
            assert len(rows)==nr and all(len(row)==nc for row in rows)
            assert all(x in ('0','1') for row in rows for x in row)
            a=[[int(x) for x in row] for row in rows]
            assert any(map(any,a))
            term.append(a)
        terms.append(term)
    print(path.name,'sha256',hashlib.sha256(raw).hexdigest())
    types=Counter((len(set(zip(*u))-{(0,0,0)}),len(set(map(tuple,v))-{(0,)*m})) for u,v,w in terms)
    print('types',sorted(types.items()))
    assert types=={(2,2):17,(1,1):62}
    pairs=failed=errors=0
    for i,j,k,l in product(range(3),range(2),range(2),range(m)):
        out=[[0]*m for _ in range(3)]
        for u,v,w in terms:
            if u[i][j] and v[k][l]:
                for a,b in product(range(3),range(m)):
                    out[a][b]^=w[a][b]
        bad=sum(out[a][b]!=int(i==a and j==k and l==b) for a,b in product(range(3),range(m)))
        pairs+=1; failed+=bad>0; errors+=bad
    print('unit pairs',pairs,'failed',failed,'Brent equations',pairs*3*m,'errors',errors)
    assert pairs==192 and errors==0
    # Separate integer tensor accumulation, followed by reduction modulo 2.
    coeff=Counter()
    for term in terms:
        coeff.update(product(*([i for i,x in enumerate(sum(a,[])) if x] for a in term)))
    odd={pos for pos,count in coeff.items() if count%2}
    target={(2*i+j,m*j+l,m*i+l) for i,j,l in product(range(3),range(2),range(m))}
    print('integer tensor nonzero',len(coeff),'odd',len(odd),'mismatches',len(odd^target))
    assert odd==target and len(odd)==96


def main():
    c,m=seed()
    assert measure('seed',c,m)==(9,9,6,6,5,17,26)
    pair,m=glue(c,m)
    result=measure('glued',pair,m)
    assert result==(17,16,11,11,9,31,48),result
    terms=complete(pair,m)
    print('products',len(terms))
    name='3x2x16-r79-gf2'
    data=dict(format_version=1,id=name,n=3,k=2,m=m,rank=len(terms),ring='GF(2)',origin=dict(source='claude/fable-dichte.md, sections 5 and 6, F1; codex-pappus-m1.md',method='Fano pair under g(x,y,z)=(x+z,y+z,z), identify both right rows of first (0,1) and second (0,0) only',created='2026-12-12',created_by='ChatGPT'),products=[{key:[list(map(str,row)) for row in mat] for key,mat in zip('uvw',term)} for term in terms])
    path=Path(__file__).with_name(name+'.json')
    path.write_text(json.dumps(data,indent=2)+'\n')
    verify(path)


if __name__=='__main__':
    main()
```

## Zertifikat

Begleitdatei `3x2x16-r79-gf2.json` (durch den Code reproduzierbar).
