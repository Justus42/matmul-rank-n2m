# Was-waere-wenn-Rechnung: Annahme eta <= C*d in den Restfaellen (C = 0: K'' ist dort ein Modul),
# dazu (B): e <= 2 delta + 2 eta und (K3): s <= 2e. Die Annahme ist in dieser Allgemeinheit FALSCH
# (siehe m3probe-ausgabe.txt); die Rechnung zeigt nur, was ein Lemma fuer die offenen Restfaelle braechte.
# Fuer welche m schliessen dann alle Restfaelle bei Laenge ceil((24m+2)/5)? Nur Ganzzahlrechnung.
import sys
from pathlib import Path
src=(Path(__file__).resolve().parent/"karte2.py").read_text().split("for arg in sys.argv")[0]; ns={}; exec(src,ns)
cases=ns['cases']
def open_cases(m, r, C=1, prosa=False):
    q=r-4*m; out=[]
    for (l,h,n,s) in cases(m,r):
        u=r-m-l; o=3*r-12*m+n
        for D in range(u,o+1):
            d=D-u; delta=D-3*m; eta_max=C*d
            lo=max(q-l,(s+1)//2); hi=2*delta+2*eta_max
            E=[e for e in range(lo,hi+1) if not (e==0 and 3*n>m) and not (e==1 and s>1)]
            if prosa: E=[e for e in E if not (e>=1 and s>2*e-1) and 3*n-m<=6*e]
            if E: out.append(((l,h,n,s),D,d,E))
    return out
for C in (0,1,2):
    offen=[m for m in range(7,120) if open_cases(m,-(-(24*m+2)//5),C)]
    print(f"eta <= {C}*d: offen bleibt etwas bei m =",offen)
print("ohne (M3), nur Lean-Werkzeuge, alles zu bei m =",[m for m in range(7,60) if not any(True for (c,D,d,E) in open_cases(m,-(-(24*m+2)//5),0) ) and all((3*(-(-(24*m+2)//5))-12*m+c[2])==(-(-(24*m+2)//5)-m-c[0]) for c in cases(m,-(-(24*m+2)//5)))])
# Laenge Yang+1 fuer m = 5k+2 (das waere "plus zwei"):
for m in (12,17,22,27,32,37,42,47,52,62,72):
    r=-(-(24*m+2)//5)+1; oc=open_cases(m,r,1)
    print("plus zwei? m",m,"r",r,"Restfaelle",len(cases(m,r)),"offen unter (M3):",len(oc), [x[0] for x in oc][:4])
print("--- groesster Zuschlag ueber Yang, bei dem unter (M3) alles schliesst")
for m in (32,42,62,102,152,202,302):
    base=-(-(24*m+2)//5); x=0
    while not open_cases(m,base+x,1): x+=1
    print("m",m,"Yang",base,"geschlossen bis Laenge",base+x-1,"also Schranke",base+x,"= Yang +",x,"; 5m =",5*m, "; 29m/6 =",round(29*m/6,1))
