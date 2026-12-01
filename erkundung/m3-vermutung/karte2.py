# Restfaelle fuer <3,2,m> bei Laenge r = ceil((24m+2)/5) (+extra), mit den Werkzeugen aus Stufe 11/12.
# Nur Ganzzahlrechnung; beweist nichts.
import sys
def cases(m, r):
    q = r - 4*m; out = []
    for l in range(0, q+1):                      # (I1)
        for h in range(0, m+1):
            n = m - h                            # (R)
            if 2*m + h > l + 2*q: continue       # (I2)
            if l + min(2, n) > 2*h: continue     # (I3)
            for s in range(0, n+1):              # (S)
                if n + l > s + 2*h: continue     # (I4)
                if s != 0 and s + 2 > n: continue# (I5)
                out.append((l, h, n, s))
    return out
def judge(m, r, c):
    l, h, n, s = c; q = r - 4*m; p = r - 3*m
    u = r - m - l; o = 3*r - 12*m + n
    res = []
    for D in range(u, o+1):
        d = D - u; delta = D - 3*m
        if d == 0:   # Modulfall nach (K1): (K2) e <= 2 delta, (K3) s <= 2e, e >= q-l
            lo = max(q - l, (s+1)//2); hi = 2*delta
            E_lean = [e for e in range(lo, hi+1)
                      if not (e == 0 and 3*n > m) and not (e == 1 and s > 1)]
            E_prosa = [e for e in E_lean if not (e >= 1 and s > 2*e - 1) and 3*n - m <= 6*e]
            res.append((D, d, delta, E_lean, E_prosa))
        else:        # kein Modul erzwungen: nur (K3) und e >= q-l; (K2) fehlt
            res.append((D, d, delta, None, None))
    return u, o, res
def slack(m, r, c):
    l, h, n, s = c; q = r - 4*m
    return dict(I1=q-l, I2=l+2*q-2*m-h, I3=2*h-l-min(2,n), I4=s+2*h-n-l, I5=(n-s-2 if s else None))
for arg in sys.argv[1:]:
    m, extra = (int(x) for x in (arg.split('+') + ['0'])[:2])
    r = -(-(24*m+2)//5) + extra
    cs = cases(m, r); print(f"m={m} r={r} q={r-4*m} dimK'={r-3*m}  Restfaelle={len(cs)}")
    for c in cs:
        u, o, res = judge(m, r, c)
        parts = []
        for D, d, delta, EL, EP in res:
            if d == 0:
                parts.append(f"K''={D}(Modul,delta={delta}): Lean e={EL or 'ZU'}; Prosa e={EP or 'ZU'}")
            else:
                # waere K'' ein Modul: e <= 2 delta, s <= 2e
                closed_if_module = c[3] > 4*delta
                parts.append(f"K''={D}(d={d},delta={delta}): OFFEN" + (", zu falls Modul" if closed_if_module else ", offen auch als Modul"))
        allclosed = all((d == 0 and not EL) for D, d, delta, EL, EP in res)
        if not allclosed:
            print("  ", c, "| " + " ; ".join(parts), "| Spiel:", slack(m, r, c))
