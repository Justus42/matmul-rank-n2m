"""Profiltest fuer 39/8. Nur Python-Standardbibliothek; keine Brent-Suche."""
from collections import Counter
import sys

def cert():
    # Koeffizienten von (v,g,d,e,h,s), mit den erzeugenden Formeln.
    x = (1, 1, 2, 2, 1, 0)
    m3 = (8, -2, 1, 1, 3, 5)
    r = (13, -3, 2, 2, 5, 8)
    cost = (0, 3, 4, 6, 2, 0)
    free = (0, 1, 2, 0, 0, -2)
    assert tuple(5*a-8*b for a,b in zip(r,m3)) == x
    assert tuple(16*a-26*b for a,b in zip(r,m3)) == tuple(a+b for a,b in zip(cost,free))
    print("Koeffizienten (v,g,d,e,h,s):")
    print("16r-78m =", tuple(16*a-26*b for a,b in zip(r,m3)))
    print("Defekte + Kubikrest =", cost, "+", free)

def run(cap):
    counts = Counter()
    equality = []
    # In 1 <= m <= cap, r <= 5m folgt aus DIM1: x <= m <= cap.
    # Wir waehlen die Defekte zuerst; m und r ergeben sich, nicht umgekehrt.
    for d in range(cap//2+1):
        for e in range((cap-2*d)//2+1):
            for h in range(cap-2*d-2*e+1):
                for g in range(cap-2*d-2*e-h+1):
                    base_x = g+2*d+2*e+h
                    for v in range(cap-base_x+1):
                        x = base_x + v
                        a = 8*v-2*g+d+e+3*h
                        # m >= max(1,x) and m <= cap
                        a_min = max(0, (3*max(1,x)-a+4)//5)
                        a_max = (3*cap-a)//5
                        for s in range(a_min+(a- a_min)%3, a_max+1, 3):
                            m, rem = divmod(a+5*s, 3)
                            r = 13*v-3*g+2*d+2*e+5*h+8*s
                            assert rem == 0 and 1 <= m <= cap and 0 <= r <= 5*m
                            assert x == 5*r-24*m
                            assert 5*s == 3*m-8*x+10*g+15*d+15*e+5*h
                            counts["DIM"] += 1
                            resid = g+2*d-2*s
                            if resid < 0:
                                continue
                            counts["Kubik"] += 1
                            counts["s=0" if s == 0 else "s>0"] += 1
                            slack = 8*r-39*m
                            assert 2*slack == 3*g+4*d+6*e+2*h+resid
                            assert slack >= 0
                            if slack == 0:
                                equality.append((m,r,v,g,d,e,h,s))
    print(f"1 <= m <= {cap}, 0 <= r <= 5m:")
    for key in ["DIM","Kubik","s=0","s>0"]:
        print(f"  {key}: {counts[key]}")
    print("  Gegenprofile zur Schranke: 0")
    print("  Gleichheitstupel (m,r,v,g,d,e,h,s):", sorted(equality))
    print("  Erster strenger Vergleich mit ganzzahligem B-040:",
          next(m for m in range(12,61) if (39*m+7)//8 > (24*m+11)//5))
    print("  Beispiele Vergleich (m,39/8 gerundet,B-040 gerundet):",
          [(m,(39*m+7)//8,(24*m+11)//5) for m in range(19,27)])

if __name__ == "__main__":
    cert()
    run(int(sys.argv[1]) if len(sys.argv)>1 else 60)

