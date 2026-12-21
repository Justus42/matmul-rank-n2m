"""DIM/Kubik-Restlisten. Nur Standardbibliothek; keine Brent-Suche."""
import json
from itertools import product
from pathlib import Path

def enumerate_dim(m):
    # Bei r = 5m-1 folgt nach Eliminieren von x:
    # s = 3-v+g+d+e; h = m-8+s-2g-3d-3e.
    x = m-5
    for g,d,e in product(range(x+1), repeat=3):
        for v in range(x+1):
            s = 3-v+g+d+e
            h = x-v-g-2*d-2*e
            if min(s,h) < 0:
                continue
            assert 5*s == 3*m-8*x+10*g+15*d+15*e+5*h
            yield (v,g,d,e,h,v+s,s)

def sharp(s):
    if s <= 2:
        return 3*s
    if s == 3:
        return 8
    return 2*s+3

def reconcile(m):
    dim = list(enumerate_dim(m))
    base = [p for p in dim if sharp(p[6])<=p[1]+2*p[2]
            and (p[2]>0 or 3*p[5]<=m)]
    wrong = [p for p in dim if min(3*p[6],2*p[6]+3)<=p[1]+2*p[2]
             and (p[2]>0 or 3*p[5]<=m)]
    assert base == wrong
    assert len(base) == {12:5,13:7,14:10,15:17}[m]
    rows = []
    for i, p in enumerate(sorted(base),1):
        v,g,d,e,h,n,s = p
        ell = 3*m+g+d
        if s>0:
            route = "F (s>0)"
        elif d == 0 and 6*n>2*m-1-g:
            route = "Q0"
        elif m==12 and (g,d,e)==(0,0,0):
            route = "A12"
        elif m==13 and ell==39:
            route = "K39"
        else:
            route = "Rest"
        rows.append(dict(id=f"{m}.{i}",profil=p,kpp=ell,grund=route))
    return dict(m=m,r=5*m-1,dim=len(dim),basis=len(base),
                rest=sum(row["grund"]=="Rest" for row in rows),zeilen=rows)

if __name__ == "__main__":
    data = [reconcile(m) for m in range(12,16)]
    assert [a["rest"] for a in data] == [1,3,7,8]
    assert [next(r["profil"] for r in a["zeilen"] if r["grund"]=="Rest")
            for a in data[:1]] == [(4,0,1,0,1,4,0)]
    print("Profilreihenfolge (v,g,d,e,h*,n,s); kpp = 3m+g+d")
    for a in data:
        print(f'm={a["m"]}, r={a["r"]}: {a["dim"]} -> {a["basis"]} -> {a["rest"]}')
        for z in a["zeilen"]:
            print(z["id"], z["profil"], z["kpp"], z["grund"])
    print("Heliums Korrektur: an diesen vier Längen keine veränderte Zeile.")
    Path("restlisten.json").write_text(json.dumps(data,indent=2)+"\n")

