Außerhalb der Stufen, ungeprüft, kein Status.

# Fano-SAT-Daten ($\mathbb{F}_2$, $\ell = 14$, $e = 2$)

## 1. Dateien

- `sat_cegar3.py`: Kodiert die exakten lokalen Rangbedingungen für gewichtserzeugte GF(2)-Fano-Kerne (Modell 1, $\Delta = 0$) mit Theoremen 1–3, bidirektionalen unären Zählern und CEGAR-Schleife und enthält den F1-Positivtest (`test_f1`).
- `search_model2_d16.py`: Reduziert Modell 2 mit einer zusätzlichen lokalen Fächerrelation ($\Delta = 1$, $D^0 = 16$) auf ein SAT-Problem und prüft gefundene $x^0 = 0$-Kandidaten erschöpfend auf alle möglichen Zusatzrelationen $n^* \in \mathbb{F}_2^{\Omega_c} \setminus N_c^0$.
- `check_model2_d15.py`: Führt die unabhängige Gegenprüfung von Modell 1 ($\Delta = 0$, reine Vollenumeration) und Modell 2 ($\Delta = 1$) mit Glucose 4.2 (`g42`) aus und testet anschließend einen ersten $\Delta = 2$-Vorlauf für $D^0 = 15$.
- `check_delta2_and_orbits.py`: Verifiziert Theorem 3 sauber für $(\ell = 14, D^0 = 15)$ ohne Theorem 2, erschöpft Modell 2 für $\Delta = 2$ ($D^0 = 15$, $k_0 = 0$, verschiedene $(t,w)$-Paare) und exportiert die 3 Isomorphie-Orbits der 588 Modell-1-Lösungen.
- `model1_gf2_e2_ell14_best1_orbits.json`: Speichert je einen Vertreter der genau 3 $GL(3,2) \times S_3 \times S_3$-Orbits aus Modell 1 ($\ell = 14$, $D = 17$, $m = 13$, $x = 1$, $\sigma_{\text{actual}} = 1$, $\dim U = 38$, alle $2^{14}$ Teilmengen bestehen (H)).
- `LIESMICH.md`: Dokumentiert die abgelegten Dateien, die exakten Reproduktionsbefehle und die Klarstellung zur Einzelgewichts-Schranke aus (H).

## 2. Reproduktion der Tabelle aus §3

Umgebung: **Python 3.12.16**, **python-sat 1.9.dev27** (mit den eingebauten Solvern `cadical195` und `g42`).

Hinweis zu den unverändert abgelegten Skripten: `search_model2_d16.py`, `check_model2_d15.py` und `check_delta2_and_orbits.py` enthalten noch den ursprünglichen Scratch-Pfad in `sys.path.insert(0, ...)` (sowie in `check_delta2_and_orbits.py` Zeile 216 als Zielpfad der JSON-Ausgabe); bei Ausführung aus diesem Ordner findet `PYTHONPATH=.` die lokalen Module direkt.

### Positivkontrollen ($\ell = 17$, $D = 20$)

```sh
# F1-Kern erfüllt alle Klauseln von sat_cegar3.py (break_sym=False, use_thm3=True)
python3 sat_cegar3.py test_f1

# End-to-End-Fund eines (ell=17, D=20, e=2, etilde=6, x=0, sigma=0)-Kerns (CaDiCaL 1.9.5)
python3 sat_cegar3.py 17 20 500
```

### Hauptläufe ($\ell = 14$, $e = 2$)

```sh
# 1. Modell 1 (Delta=0, D=17), CEGAR-SAT (CaDiCaL 1.9.5) -> UNSAT nach 294 Iter. (37,48 s)
python3 sat_cegar3.py 14 17 5000

# 2. Modell 1 (Delta=0, D=17), reine Vollenumeration ohne CEGAR (CaDiCaL 1.9.5) -> 588 Modelle, alle (e=2,et=7,x=1) (20,97 s)
PYTHONPATH=. python3 -c "
import time
from collections import Counter
from pysat.solvers import Solver
from sat_cegar3 import build_sat, analyze_model
t0 = time.time()
clauses, x, nv = build_sat(14, 17, break_sym=True, use_thm3=True)
hist = Counter(); n = 0
with Solver(name='cadical195', bootstrap_with=clauses) as s:
    while s.solve():
        mset = set(v for v in s.get_model() if v > 0)
        terms = [(ti, wi) for ti in range(42) for wi in range(3) if x[ti][wi] in mset]
        res = analyze_model(terms)
        hist[(res['e'], res['etilde'], res['x'])] += 1
        n += 1
        s.add_clause([-x[ti][wi] for ti, wi in terms])
print(f'TOTAL pure models = {n} in {time.time()-t0:.2f}s, hist={dict(hist)}')
"

# 3. Modell 1 (Delta=0, reine Vollenumeration, 70,37 s) und Modell 2 (Delta=1, 43,21 s) mit Glucose 4.2
PYTHONPATH=. python3 check_model2_d15.py

# 4. Theorem-3-SAT-Verifikation (beide (z0,z1)-Orbits, ohne Symmetriebrechung) für D=17 und D0=16
PYTHONPATH=. python3 -c "
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from sat_cegar3 import build_sat, TRIPLE_ETA, VECS, popcount
from search_model2_d16 import build_sat_d0
for label, (cls, xv, nv) in [
    ('D=17', build_sat(14, 17, break_sym=False, use_thm3=False)),
    ('D0=16', build_sat_d0(14, 16, require_room_for_delta=0, use_thm3=False, break_sym=False)),
]:
    for name, z0, z1 in [('Orbit A (rk1)', 1, 0), ('Orbit B (rk2)', 1, 2)]:
        ones = [xv[ti][wi] for ti in range(42) for wi in range(3)
                if (VECS[wi][0]*(popcount(TRIPLE_ETA[ti]&z0)%2) + VECS[wi][1]*(popcount(TRIPLE_ETA[ti]&z1)%2))%2 == 1]
        enc1 = CardEnc.equals(lits=ones, bound=1, top_id=nv, encoding=EncType.totalizer)
        with Solver(name='cadical195', bootstrap_with=cls + enc1.clauses) as s:
            print(label, name, 'SAT=', s.solve())
"

# 5. Modell 2, Delta=1 (D0=16, CaDiCaL 1.9.5) -> rein UNSAT, 0 Iter. (21,55 s)
PYTHONPATH=. python3 search_model2_d16.py 5000

# 6. Theorem-3-Verifikation für D0=15 (ohne Thm. 2, mit p_w >= k_w), Modell 2 Delta=2 (38,96 s) und Orbit-Export
PYTHONPATH=. python3 check_delta2_and_orbits.py
```

## 3. Klarstellung zur Einzelgewichts-Schranke aus (H)

Die beiden Schranken gelten für **verschiedene** Modellklassen (verschiedene Werte von $\Delta = D - D^0$ bei festem $D = 17$, $\ell = 14$):

- **`sat_cegar3.py` (Modell 1, $\Delta = 0$, $D = \ell + 3$):** kodiert **$p_w \ge k_w + 2$** (für $k_w \ge 1$) in den Zeilen **604–618** (`diff_need = (2 * (D_target - ell) - 3 + 1) // 2`, `assert diff_need == 2`, `t_idx = j + diff_need`, `clauses.append([-ku[j], pu[t_idx]])`).
- **`search_model2_d16.py` (Modell 2, $\Delta = 1$, $D^0 = 16$):** kodiert **$p_w \ge k_w + 1$** (für $k_w \ge 1$) in den Zeilen **157–173** (`t_idx = j + 1`, `clauses.append([-ku[j], pu[t_idx]])`), weil bei einer zusätzlichen lokalen Fächerrelation am Punkt $c^*$ das Entfernen von $S_w$ die Fächerzahl $D = 17$ um höchstens $p_w + 1$ senken kann ($2(17 - p_w - 1) \le 2(14 - k_w) + 3 \iff p_w \ge k_w + 1$).
- **`check_model2_d15.py` (Zeilen 114–116)** und **`check_delta2_and_orbits.py` (Zeilen 115–116)** (Modell 2, $\Delta = 2$, $D^0 = 15$): kodieren analog **$p_w \ge k_w$** (`clauses.append([-ku[j], pu[j]])`), da bei $\Delta = 2$ gilt $2(17 - p_w - 2) \le 2(14 - k_w) + 3 \iff p_w \ge k_w$. (Für die Modell-1- bzw. $\Delta = 1$-Prüfungen importieren diese Skripte unverändert `build_sat` aus `sat_cegar3.py` mit $p_w \ge k_w + 2$ bzw. `build_sat_d0` aus `search_model2_d16.py` mit $p_w \ge k_w + 1$.)

### Herleitung von $p_w \ge k_w + 2$ in Modell 1 ($\Delta = 0$, $D = \ell + 3$, $e = 2$)

1. Sei $S_w = \{t \in \Omega : w_t = w\}$ mit $k_w = |S_w| \ge 1$ und $\Omega' = \Omega \setminus S_w$, also $|\Omega'| = \ell - k_w$.
2. Jedes Gewicht $\mu \in M(\Omega')$ (durch 0 fortgesetzt) liegt in $M(\Omega) = \mathrm{rowspace}(A)$ und verschwindet auf $S_w$, daher gilt $e(\Omega') \le 2 - \mathrm{rk}(A|_{S_w}) = 1$.
3. An jedem gefärbten Punkt $c$ gilt $\dim(N_c \cap \mathbb{F}_2^{\Omega'}) = \mathrm{rk}(A|_{\Omega_c}) - \mathrm{rk}(A|_{S_w \cap \Omega_c}) = r_c - u_{c,w}$, also $D(\Omega') = D - \sum_c u_{c,w} = D - p_w$.
4. Einsetzen in die Erblichkeitsbedingung (H) $2 D(\Omega') \le 2|\Omega'| + 3 e(\Omega')$ mit $D = \ell + 3$ liefert $2(\ell + 3 - p_w) \le 2(\ell - k_w) + 3$, umgeformt $2 p_w \ge 2 k_w + 3$.
5. Da $p_w$ und $k_w$ ganze Zahlen sind, folgt $p_w \ge k_w + 2$.
