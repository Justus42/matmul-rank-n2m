#!/usr/bin/env python3
"""Compact generator/Brent verifier, Python 3 standard library only."""
import argparse
import itertools as it
import json
from collections import Counter, defaultdict
from pathlib import Path
from math import comb

N, P, M, K = 4, 4, 744, 18
H = N*P-1
HERE = Path(__file__).resolve().parent

def make():
    ts = list(range(K))
    fam = sorted(it.combinations(ts, H), key=lambda I: I[::-1])[:M]
    shadow = sorted({I[:j]+I[j+1:] for I in fam for j in range(H)})
    return {"n":N, "p":P, "m":M, "h":H, "parameters":ts,
            "order":"colex, increasing, zero-indexed",
            "points":fam, "lines":shadow,
            "claimed_multiplications":(N+P)*M+len(shadow)}

def load():
    data = json.loads((HERE/"daten-444-744.json").read_text())
    assert data == json.loads(json.dumps(make()))
    assert len(data["lines"]) == 2970 and data["claimed_multiplications"] == 8922
    return data

def verify(data, p):
    ts, pts, lines = data["parameters"], data["points"], data["lines"]
    assert p in (19,23) and len({t % p for t in ts}) == len(ts)
    def coef(I):
        v = [1]
        for t in I:
            v = [((v[j] if j < len(v) else 0) -
                  (t*v[j-1] if j else 0)) % p for j in range(len(v)+1)]
        return v
    def outer(i,j):
        return [pow(i,P*(N-1-r),p)*pow(j,P-1-c,p)%p
                for r in range(N) for c in range(P)]
    a = [coef(I) for I in pts]
    e0 = [1]+[0]*H
    inc = defaultdict(list)
    for i,I in enumerate(pts):
        for j,t in enumerate(I):
            inc[tuple(I[:j]+I[j+1:])].append((i,t))
    assert set(inc) == set(map(tuple, lines))
    sums = [[[(int(j==0)*a[s][v]) % p for j in range(H+1)]
             for v in range(H+1)] for s in range(M)]
    supported = set()
    for S, vertices in inc.items():
        d = [0]+coef(S)
        for t,v in vertices:
            den = 1
            for z in S:
                den = den*(v-z) % p
            assert den
            factor = pow(den,-1,p)
            for s,u in vertices:
                B = [factor*x%p for x in outer(u,v)]
                if s==t:
                    for j in range(H+1):
                        for l in range(H+1):
                            sums[s][j][l] = (sums[s][j][l]+d[j]*B[l])%p
                else:
                    assert (s,t) not in supported
                    supported.add((s,t))
                    delta = (v-u)%p
                    assert delta
                    # P_st = Q_st = B/delta. Check every nonzero-support block.
                    c = [pow(delta,-1,p)*x%p for x in B]
                    for j in range(H+1):
                        for l in range(H+1):
                            assert ((a[t][j]-a[s][j])*c[l]+d[j]*B[l])%p==0
    for s in range(M):
        for j in range(H+1):
            for l in range(H+1):
                assert sums[s][j][l] == (j==l)
    # By definition no product nor P,Q-block connects the remaining pairs.
    line_degree = Counter(map(len,inc.values()))
    plane_degree = Counter(t for I in pts for t in I)
    return dict(p=p,points=M,lines=len(lines),rank_bound=data["claimed_multiplications"],
                multiplicities_by_line_degree=dict(sorted(line_degree.items())),
                explicit_ordered_offdiag_blocks=len(supported),
                structural_zero_offdiag_blocks=M*(M-1)-len(supported),
                explicit_coefficients=(len(supported)+M)*(H+1)**2,
                implicit_zero_coefficients=(M*(M-1)-len(supported))*(H+1)**2,
                largest_zero_fibre=max(plane_degree.values()),
                full_network_zero_fibre=comb(K-1,H-1))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--make", action="store_true", help="regenerate data JSON")
    a = parser.parse_args()
    if a.make:
        (HERE/"daten-444-744.json").write_text(json.dumps(make(),separators=(",",":"))+"\n")
    data = load()
    for p in (19,23):
        print(json.dumps(verify(data,p),sort_keys=True))
if __name__=="__main__":
    main()

