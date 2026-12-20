Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Astras Nachtrag zu E.6–E.8

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/a10-a12/auftrag-opus-gegenlesung-e6.md` (Auftragsnummer `opus-gegenlesung-e6`).

**Lesestand:** `93c6567d415b5be355415031a53c2d4c0e979d98` (Merge von PR #1728). Das ist der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält. Die Auftragsdatei selbst entstand in `a90c7a6eebb7fa9a5bcebc6fd48a7971a496ca55` auf dem Seitenzweig. Gearbeitet habe ich an genau diesem Stand.

**Gegenstand.** `erkundung/a10-a12/codex-astra-e11-u2-luecke.md` (im Folgenden „Nachtrag“) mit `codex-astra-e11-u2-luecke/check.py`. Dazu die Grundlage `codex-astra-e11-c12-f2.md` (Astra-E) §§1–5 und meine Gegenlesung `opus-gegenlesung-m11.md` (im Folgenden „m11“).

**Belegarten.** *hergeleitet*: eigener Schluss in diesem Text. *nachgerechnet*: fremde Herleitung oder Zählung, Schritt für Schritt nachvollzogen oder mit eigenem Programm neu gezählt. *übernommen*: aus der genannten Quelle, nicht nachgeprüft.

**Verbrauch.** Keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke: `check.py` einmal (0,3 s), zwei eigene Programme (zusammen unter 2 s, Quelltext im Anhang).

**Projektgedächtnis.** Mir wurde kein Inhalt aus dem Projektgedächtnis eingeblendet.

---

## Teil 1: Urteil

**Gesamturteil.** Der Nachtrag trägt. Ich finde in §§2–4 keinen falschen Schritt und keine Lücke. Damit sind E.6, E.7 und E.8 aus m11 geschlossen, bedingt auf die Eingänge, die der Nachtrag in §1 übernimmt. Vier Stellen präzisiere ich unten. Keine davon ändert den Schluss.

`check.py` habe ich selbst ausgeführt. Die Ausgabe stimmt Zeichen für Zeichen mit `run.log` überein. Eine eigene Neuprogrammierung mit anderer Kodierung kommt auf dieselben Zahlen (Anhang).

### Punkt 1 (E.6, Nachtrag §2): **trägt**

| Schritt | Urteil | Beleg |
|---|---|---|
| M binär vor der Rangunterscheidung | trägt | nachgerechnet. Die Bedingungen an M sind Symmetrie und T(W_P) ⊆ FP für jede Spalte T. Beides ist linear mit binären Koeffizienten, sobald W_P binär erzeugt ist (übernommen, m11 E.4). Der Lösungsraum über F ist daher die Skalarerweiterung des binären, und dieser ist nicht null, weil der über F es ist (15 > 14, m11 E.5). Der Ausschluss von Rang zwei und der Übergang von Rang eins zu j (Astra-E §4, Absatz 7) gelten für jede Lösung, also auch für die binäre. Die Fallunterscheidung bleibt vollständig. |
| Zusatzabsatz „aus Rang drei folgt binärer Rang drei“ | trägt, nicht benötigt | nachgerechnet. Das ist der bekannte Satz über Räume von Rang-eins-Abbildungen (gemeinsames Bild oder gemeinsamer Kern). Für den Schluss genügt der erste Absatz. |
| Urbild von H ist d^⊥; Mx, My binär bei binärem d | trägt | nachgerechnet. Aus yᵀM(q)x = xᵀM(q)y folgt (yᵀa)h_x + (xᵀa)h_y = 0. Das ist R bis auf einen Skalar. Sein Bild ist ⟨h_x, h_y⟩, sein Nullpunkt ker x ∩ ker y. Eine dritte Urbildrichtung gäbe eine zu R nicht proportionale Relation. |
| Rückzug (1) | trägt | nachgerechnet. Im Produkt a⊗p + b⊗q paart a mit p und b mit q (Koeffizient von st in (sa+tb)⊗(sq+tp)). Für den inneren Wechsel B gilt B⁻¹ = J₂BᵀJ₂/det B. Damit ist e₂ᵀB⁻¹β proportional zu (Be₁)ᵀJ₂β = Q(Be₁), und links steht A(Be₁). Beide Pfade werden also am selben Argument ausgewertet, wie behauptet. Übernommen sind, dass die erste bewegte Richtung an allen Stellen dasselbe projektive (1, ζ) mit transzendentem ζ ist und dass äußere und rechte Wechsel Parallelität erhalten. |
| Binäres T ∈ H ⇒ u(h) = w(h) = 0 | trägt | nachgerechnet. A(s,t) × T(Q(s,t)) hat Einträge c₀s² + c₁st + c₂t² mit cᵢ ∈ F₂. Aus dem Verschwinden bei (1, ζ) folgt cᵢ = 0. Die Identität in (s,t) überträgt sich durch lineare Substitution und Stellenskalare auf die bewegten Argumente. Dort ist (sa+tb) × (s·ah + t·p(h)) = st·u(h) + t²·w(h), wie in m11 E.6 gerechnet. |
| Inklusion ⟨h_x, h_y⟩ ⊆ ker u ∩ ker w | trägt | hergeleitet aus der vorigen Zeile und der Linearität von u, w. |
| Direkter Abschluss über b·r = 0 | trägt | nachgerechnet. u(h) = a × (p(h) + bh) und w(h) = b × (p(h) + bh) in Charakteristik zwei. Auf Ω folgt daher p(h) = bh. Für R = a·r mit rᵢ = yᵢh_x + xᵢh_y ∈ ⟨h_x, h_y⟩ gilt aᵢrᵢ ∈ J, also π(Σaᵢrᵢ) = Σ p(rᵢ)ᵢ = b·r auf Ω. Auf Y ist b·r = b₀(a·r) = 0. Also liegt r im Kern von Θ auf T, ist also null (übernommen: Θ injektiv). Das ist derselbe Schluss wie am Ende von Astra-E §3. Das Argument mit dem Faktor c aus Astra-E §4 wird nicht mehr gebraucht. |

**Präzisierung 1 (hergeleitet).** Ob d binär ist, entscheidet man in den ursprünglichen Außenkoordinaten, in denen M und die sieben Y-Punkte binär sind. E.7 benutzt dieselben Koordinaten (d × d^[2] ≠ 0 an den Fano-Punkten). Deshalb ist die Aufteilung in binär und nicht binär vollständig. Der Nachtrag sagt das nicht ausdrücklich.

**Bemerkung (hergeleitet).** Der Mechanismus braucht weder Rang drei noch ein symmetrisches M. Er braucht nur einen binär definierten Teilraum von D ∩ H, der die drei H-Koeffizienten von R enthält.

### Punkt 2 (E.7, Nachtrag §3): **trägt**

| Schritt | Urteil | Beleg |
|---|---|---|
| Σ dim D_P = 19, ∩ D_P = 0 | trägt | nachgerechnet. Kubiken haben an den sieben Punkten den Auswertungsrang 7, Quadriken den Rang 6, mit der Summe als einziger Relation (eigenes Programm). Das Bild der Quadriken hat daher Dimension Σ dim D_P − dim ∩ D_P. Mit S_Y = C_Y der Dimension 19 (übernommen) folgen beide Gleichungen. |
| E bildet bijektiv auf ⊕ R(P)^⊥/D_P ab | trägt | nachgerechnet. E liegt in allen R(P)^⊥, der Kern ist E ∩ ∩D_P = 0, und beide Seiten haben Dimension 2 = 21 − 19. Eine an die Summanden angepasste Basis liegt je an mindestens sechs Punkten in D_P. Aus D_P + E = R(P)^⊥ folgt die volle Projektion von D_P auf ⟨(Y(P), X(P))⟩. |
| Sechs feste Richtungen ⇒ Skalar (Rang 8) | trägt | nachgerechnet. `check.py` kodiert die Bedingungen qᵀGp = 0 für q ⊥ p richtig. Mein Programm mit der Form p × Gp = 0 ergibt ebenfalls Rang 8 für alle sieben Auslassungen. Binär, über F durch Skalarerweiterung. |
| v × L(v)(Y, X)ᵀ = B(v × v^[2]) formal | trägt | nachgerechnet. Die Kubik verschwindet an allen sieben Punkten, und der Auswertungskern der Kubiken ist dreidimensional, aufgespannt von den Einträgen von v × v^[2]. |
| vᵀB(v × v^[2]) = 0 ⇒ B skalar (Rang 8) | trägt | nachgerechnet. `check.py` erzeugt genau die Monome vᵢv_k²v_l und vᵢv_kv_l². Mein Programm ergibt unabhängig Rang 8, die Identität liegt im Kern. |
| B = 0, L(v)(Y, X)ᵀ = v·ℓ(v), ℓ ∈ ⟨X, Y⟩, Zeilen ∝ (X, Y), D = H | trägt | nachgerechnet. d × d^[2] = 0 genau dann, wenn d proportional zu einem binären Vektor ist. Die Teilbarkeit folgt aus der Teilerfremdheit von v₁, v₂, v₃, die Zeilenform aus der Teilerfremdheit der unabhängigen Formen X, Y. c(Xh₁ + Yh₂) = c·R = 0 in J. Keine Parallelität an Ω benutzt. |

**Präzisierung 2 (hergeleitet).** Gebraucht wird nur die Richtung „T ∈ D ⇒ L(P)D_P ⊆ FP“, und diese folgt schon aus den q-Zeilen. Die Darstellung durch eine 3×4-Matrix setzt voraus, dass J der volle Dualraum von W ist (übernommen, dim J = m).

### Punkt 3 (E.8, Nachtrag §4): **trägt mit Präzisierung**

| Schritt | Urteil | Beleg |
|---|---|---|
| l ≤ 5 + b | trägt | nachgerechnet. Der gemeinsame Annullator des Bildspanns (Dimension 4 − b) liegt in allen lokalen Annullatoren N_Q und injiziert wegen ∩D_Q = 0 in ⊕N_Q/D_Q. b ist unabhängig vom Vertreter A₀, weil dieser nur bis auf cR bestimmt ist. |
| Rang R = 3 entfällt | trägt | nachgerechnet. Bei nichtverschwindender Projektion ist l ≥ 7 + 3 = 10 > 9. Der Nachtrag nennt die Schranke 9 nicht ausdrücklich. Bei A₀ = R∘G mit nicht skalarem G ist l ≥ 7 + 2 = 9 > 8. Eine F-Ebene enthält höchstens drei binäre Punkte, und die Eigenräume stehen direkt, also gibt es höchstens vier Eigenpunkte. |
| Rang R = 2, Projektion ≠ 0 entfällt; b = 2, l ≤ 7 | trägt | nachgerechnet. 6 + 3 > 8 und 6 + 5 > 9. Auch am binären Nullpunkt zählt die Projektion +1. |
| Determinante, A₀(C) = 0, genau eine Nicht-Eigenrichtung mit P darüber | trägt | nachgerechnet. Eine Quadrik über F, die nicht formal null ist, verschwindet höchstens an fünf binären Punkten (Quadrikauswertung injektiv, eigenes Programm). Die Fallzählung für C ≠ P und C = P ist richtig. Folgerung, hergeleitet: C ≠ P, denn sonst kostete die Nicht-Eigenrichtung zwei. |
| Normalform R = (X, Y, 0, 0), j = Xh₁ = Yh₂, C = (0,0,1), P = (1,1,0) | trägt | nachgerechnet. Alle Außenwechsel sind binär (Eigenachsen, C, Scherung z ↦ z + x). A₀ − μ₁R stellt dasselbe j dar. |
| j binär | trägt | nachgerechnet. Pj′ liegt in D, weil W_Q von den q-Zeilen über Q erzeugt wird (m11 E.4). Eine H-Abbildung, die auf Y nur auf einer Geraden trägt, ist null (K35a, J → J_Y injektiv). Daher ist der Raum der j′ eindimensional und binär definiert. |
| T₁ = Pj + fB₁, T₂ = Pj + gB₂ mit festen binären B₁, B₂ | trägt | nachgerechnet. Bei P gilt aₜh₁(t) = P·j(t), also T₁ + Pj = 0 dort in Charakteristik zwei. An den übrigen Punkten mit X ≠ 0 ist h₁ = 0. Der Teilraum von D mit Y-Träger in X = 0 ist binär definiert und schneidet H trivial, ist also höchstens eindimensional. |
| Unabhängigkeit der fünf Formen | trägt | nachgerechnet. Aus l = 7 folgt N_Q = D_Q + E an jedem Q. Bei (0,1,0) und (0,1,1) gibt es also Stellen mit h₁ ≠ 0. Dort ist B₁ ∝ Q, und die Werte (c, 0), (c′, c′) von (B₁₂, B₁₃) sind unabhängig. Analog für B₂, und j bei P. Die Blockgestalt (B₁ nur auf X = 0, B₂ nur auf Y = 0, j nur bei P, C ausgelassen) gibt die Unabhängigkeit. |
| Bedingungen (2) | trägt | nachgerechnet. Setzt man T₁(Q(1,ζ)) = (J′, J′, 0) + f(0, r, s) in (1) ein, folgt die erste Gleichung, analog die zweite. Bei J′ ≠ 0 ist V × P ≠ 0, weil α Rang zwei hat und ζ ∉ F₂. Bei J′ = 0 und f, g ≠ 0 müssen beide Kreuzprodukte verschwinden. |
| Zugelassene Y-Produkte (28) | trägt | nachgerechnet. Die projizierten rechten Zeilen über Q liegen in (1,0,0,0,0) bei P, in (0,Y,Z,0,0) auf X = 0, in (0,0,0,X,Z) auf Y = 0, beides bei C, und sind bei (1,1,1) null. Das gilt für beide Zeilen, weil W_Q beide enthält. Jedes wirkliche Y-Produkt (P·cᵀ) ⊗ β liegt im Spann der vier inneren Basisprodukte. |
| Zugelassene Ω-Produkte | trägt | nachgerechnet. Die 42 Rahmen sind genau die binären 3×2-Matrizen vom Rang zwei (mindestens zwei verschiedene von null verschiedene Zeilen). Die 4⁵ Tupel umfassen jede binäre Projektion βΦ. Das Nulltupel fehlt, liefert aber auch kein Produkt. |
| Ziele | trägt | nachgerechnet. Q(1,ζ) = ζβ₁ + β₂. Daher entspricht in `check.py` beim rechten Faktor Bit 0 dem inneren Index 1 und Bit 1 dem Index 0, beim linken ist es umgekehrt. Die antidiagonalen Ziele Σ_k e_{ik} ⊗ e_k e_ℓᵀ sind damit richtig kodiert. Wegen Rang Φ = 5 entstehen sie aus den 33 Ausgabescheiben durch Linearkombination. |
| Gruppierung nach (f, g) und Ausschluss | trägt | nachgerechnet. `solve` prüft f·lhs = rhs exakt durch Kreuzmultiplikation in F₂[ζ]. `ratio` wählt in fester Reihenfolge einen eindeutigen Vertreter der Bruchklasse. Jede Zerlegung mit einer Stelle J′ ≠ 0 fällt in eine der 139 Gruppen. Ohne solche Stelle greift der Fall `[]` (Defekt 6). Für alle Gruppen ist der Defekt positiv. |

**Nachgerechnet, eigenes Programm** (`indep_e8.py`, Anhang). Ich habe die Kodierung unabhängig gewählt: Brüche gekürzt mit dem ggT in F₂[ζ], das Produkt als α ⊗ βΦ mit eigenem Index (i,k,k′,ℓ), die innere Paarung aus Q(1,ζ) = ζβ₁ + β₂ selbst hergeleitet und die Ziele als Σ_k e_{(i,k)} ⊗ e_{(k,ℓ)}. Das Ergebnis ist dasselbe: 28 Y-Produkte vom Rang 28, 12 Ω-Produkte mit J′ = 0, 139 Paare, Defekt 6 ohne Stelle mit J′ ≠ 0, Defektverteilung {2: 12, 3: 21, 4: 18, 5: 28, 6: 60}.

**Präzisierung 3 (nachgerechnet).** Der Test hat Biss. Lässt man alle Ω-Tupel ohne gemeinsames (f, g) zu, ist der Defekt null. Dasselbe gilt für die Vereinigung aller 139 Gruppen. Der Ausschluss ruht also ganz darauf, dass f und g für alle Stellen dieselben sind. Das folgt aus T₁ = Pj + fB₁ mit festem binärem B₁, und dieser Schritt trägt (siehe oben).

**Präzisierung 4 (hergeleitet).** (2) wird nur an Ω-Stellen benutzt. Für die Y-Stellen nimmt der Test eine Obermenge. Ein positiver Defekt schließt daher jede wirkliche Zerlegung in diesem Sonderfall aus, wie im Nachtrag gesagt.

### Punkt 4: Bleibt für R_F₂(⟨3,2,11⟩) = 55 eine Stelle offen? **Im Zweig u = 2 nicht.**

Hergeleitet aus m11 und diesem Bericht. In m11 hing die untere Schranke 55 nur noch am Zweig u = 2 von E₁₁ (E.6 offen, E.7 und E.8 nicht abschließend geprüft). Mit diesem Bericht tragen alle drei. Die Kette aus m11 (1a, 1b, 1c, Dot-2) trägt damit vollständig, bedingt auf Folgendes:

- **Übernommene Eingänge**, nicht von mir nachgeprüft: die Rahmenaussagen aus RP (1), (3) (Θ auf T injektiv, Z ⊆ C ∩ F^Ω, q_Ω ≤ 1, dim C, dim S), dass W_P fest und binär ist (Astra-E §4, Absatz 2; in m11 E.4 nachgerechnet, aber auf den Rahmen aufgebaut) und die Konventionen des bewegten Rahmens (gemeinsames transzendentes ζ, Normierung a₀ = 1). K35a ist Lean (`degree_one_independent`).
- **Zwei Lücken aus m11, schließbar:** 1.4 (D₁₁, F₁₁) und A.4 (Pfadkoeffizienten in V). Die Lean-Bausteine liegen vor (`zero_d_brentU`, `zero_d_brentQ`), es fehlt jeweils nur der zusammensetzende Satz.
- **Obere Schranke 55** binär (Hopcroft–Kerr, m11 E.17), übernommen.

Geprüft im Sinn von Abschnitt 5 des Protokolls ist davon nichts. Den Status setzt Justus.

---

## Teil 2: Was sich ergibt

1. **vermutet.** Der Hebel aus E.6 ist allgemein. Jedes binäre Element von D ∩ H erzwingt u(h) = w(h) = 0, und ein binär definierter Teilraum, der die Koeffizienten einer linearen H-Relation enthält, ist sofort widersprüchlich. Es lohnt sich zu prüfen, ob derselbe Schritt in den C₁₂-Profilen (11,20), (11,21), (12,23) oder im Zweig u ≤ 1 einen Fall ohne Momenttest schließt.
2. **vermutet.** Der Endtest in E.8 lässt sich mit Zertifikaten führen. Für jede der 140 Gruppen genügt ein binäres lineares Funktional, das alle zugelassenen Produkte annulliert, aber nicht alle Ziele. So ein Zeugenvektor ist kurz und ohne Gauß-Elimination prüfbar, etwa mit `decide` in Lean. Der algebraische Teil von E.6 (binäre Quadrik verschwindet bei transzendentem ζ, also formal null) ist ebenfalls klein. Beides sind gute Kandidaten für eine spätere Formalisierung.
3. **vermutet.** Die schwächste verbleibende Stelle der Kette liegt jetzt in den übernommenen Rahmenaussagen, nicht mehr im Zweig u = 2. Eine Prüfung nach Abschnitt 5 sollte die Behauptung „W_P fest und binär“ und den Rückzug über J₂ (gleiches Argument links und rechts) gezielt einbeziehen, weil E.6 und E.8 beide daran hängen.

---

## Anhang: eigene Programme

Python 3, Standardbibliothek, mit `python3 -I` ausgeführt. Laufzeit zusammen unter 2 s.

`indep_e7.py`, Ausgabe:
```
six-point ranks [8, 8, 8, 8, 8, 8, 8]
quartic rank 8
degree 2 monomials 6 eval rank 6
degree 3 monomials 10 eval rank 7
```

```python
from itertools import product, combinations
def rank(rows):
    piv=[];n=0
    for r in rows:
        for p in piv:
            if r^p<r: r^=p
        if r: piv.append(r); piv.sort(reverse=True); n+=1
    return n
pts=[p for p in product((0,1),repeat=3) if any(p)]
# G (3x3) with G p parallel to p  <=>  p x (G p) = 0 ; unknown G[a][b] at bit 3a+b
def eqs(p):
    rows=[]
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        r=0
        for b in range(3):
            if p[j]&p[b]: r^=1<<(3*k+b)
            if p[k]&p[b]: r^=1<<(3*j+b)
        rows.append(r)
    return rows
print("six-point ranks",[rank([e for p in S for e in eqs(p)]) for S in combinations(pts,6)])
from collections import defaultdict
co=defaultdict(int)
for i,j in product(range(3),repeat=2):
    k,l=(j+1)%3,(j+2)%3
    for m in ((i,k,l,l),(i,l,k,k)):
        co[tuple(sorted(m))]^=1<<(3*i+j)
print("quartic rank",rank(list(co.values())))
def mons(d): return [m for m in product(range(d+1),repeat=3) if sum(m)==d]
def ev(m,p): return int(all(p[i] or m[i]==0 for i in range(3)))
for d in (2,3):
    rows=[sum(ev(m,p)<<t for t,p in enumerate(pts)) for m in mons(d)]
    print("degree",d,"monomials",len(mons(d)),"eval rank",rank(rows))
```

`indep_e8.py`, Ausgabe:
```
Y 28 rankY 28 zero-J Omega 12 pairs 139
no J'!=0 deficit 6
[(2, 12), (3, 21), (4, 18), (5, 28), (6, 60)]
all Omega allowed deficit 0
union of all groups deficit 0
```

```python
from itertools import product
from collections import Counter
def pmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return r
def pdivmod(a,b):
    q=0
    while a and a.bit_length()>=b.bit_length():
        s=a.bit_length()-b.bit_length(); q^=1<<s; a^=b<<s
    return q,a
def pgcd(a,b):
    while b: a,b=b,pdivmod(a,b)[1]
    return a
def frac(n,d):
    g=pgcd(n,d); return (pdivmod(n,g)[0],pdivmod(d,g)[0])
def cross(u,v):
    return [pmul(u[1],v[2])^pmul(u[2],v[1]), pmul(u[2],v[0])^pmul(u[0],v[2]),
            pmul(u[0],v[1])^pmul(u[1],v[0])]
def scal(lhs,rhs):
    f=None
    for x,y in zip(lhs,rhs):
        if x==0 and y==0: continue
        if x==0: return None
        c=frac(y,x)
        if f is None: f=c
        elif f!=c: return None
    return f
def idx(i,k,kp,l): return ((i*2+k)*10)+(kp*5+l)
def prod(alpha,beta):
    v=0
    for i,k,kp,l in product(range(3),range(2),range(2),range(5)):
        if alpha[i][k] and beta[kp][l]: v^=1<<idx(i,k,kp,l)
    return v
def rank(rows):
    piv=[];n=0
    for r in rows:
        for p in piv:
            if r^p<r: r^=p
        if r: piv.append(r); piv.sort(reverse=True); n+=1
    return n
# value bit0 = coefficient of 1, bit1 = coefficient of zeta
# left V = A(1,z) = alpha[:,0] + z alpha[:,1]; right Q(1,z) = z beta[0] + beta[1]
def left_alpha(V): return [[v&1, v>>1&1] for v in V]
def right_beta(R): return [[r>>1&1 for r in R],[r&1 for r in R]]
targets=[]
for i,l in product(range(3),range(5)):
    t=0
    for k in range(2): t^=1<<idx(i,k,k,l)
    targets.append(t)
pts=[p for p in product((0,1),repeat=3) if any(p)]
Y=[]
for X,Yc,Z in pts:
    dirs=[]
    if (X,Yc,Z)==(1,1,0): dirs.append((1,0,0,0,0))
    if X==0: dirs.append((0,Yc,Z,0,0))
    if Yc==0: dirs.append((0,0,0,X,Z))
    for w in dirs:
        for c in [(1,0),(0,1)]:
            for d in [(1,0),(0,1)]:
                alpha=[[X*c[0],X*c[1]],[Yc*c[0],Yc*c[1]],[Z*c[0],Z*c[1]]]
                beta=[[d[0]*x for x in w],[d[1]*x for x in w]]
                Y.append(prod(alpha,beta))
frames=[V for V in product(range(4),repeat=3) if len(set(V)-{0})>=2]
zero=[];groups={}
for V in frames:
    for R in product(range(4),repeat=5):
        if not any(R): continue
        Jp,r,s,t,u=R
        mid=cross(V,[Jp,Jp,0]); b=cross(V,[0,r,s]); c=cross(V,[t,0,u])
        pr=prod(left_alpha(V),right_beta(R))
        if Jp==0:
            if not any(b) and not any(c): zero.append(pr)
            continue
        f=scal(b,mid); g=scal(c,mid)
        if f and g: groups.setdefault((f,g),[]).append(pr)
base=Y+zero
print("Y",len(Y),"rankY",rank(Y),"zero-J Omega",len(zero),"pairs",len(groups))
print("no J'!=0 deficit",rank(base+targets)-rank(base))
cnt=Counter(rank(base+g+targets)-rank(base+g) for g in groups.values())
print(sorted(cnt.items()))
allom=[prod(left_alpha(V),right_beta(R)) for V in frames
       for R in product(range(4),repeat=5) if any(R)]
print("all Omega allowed deficit", rank(base+allom+targets)-rank(base+allom))
U=[x for g in groups.values() for x in g]
print("union of all groups deficit", rank(base+U+targets)-rank(base+U))
```
