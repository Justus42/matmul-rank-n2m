Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ über F₂: sieben Punkte und sieben Geraden statt allgemeiner Charts

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen. Keine Lean-Ausführung, keine vollständige Aufzählung von Verfahren. Lesestand: [`main`, `914e6d74`](https://github.com/Justus42/matmul-rank-n2m/tree/914e6d74ab2ff12241db6223e6538a97908a5769).

## Kurztabelle

„Leer“ bedeutet hier **aus den genannten Eingängen hergeleitet**, kein Projektstatus. Bei (a)–(i) ist die alte Spalte der Index aus Landkarte §4; dieser ist primär für ungerade Charakteristik geschrieben. Ein Ausschluss des regulären Blatts schließt insbesondere nicht sein singuläres Gegenstück aus.

| Blatt | Lage vorher | Lage über F₂ | Begründung / Beleg |
|---|---|---|---|
| (a) größerer Träger | Regulärer größerer Chart offen; reine Viererträger bereits bei Astra §6 behandelt | **Leer** in der regulären Form, auch bei Sondergeraden. Überlappungen mit (c)/(d) nur bei echter Nichtinzidenz möglich | 19 Dimensionen auf höchstens sieben regulären Zweierblöcken unmöglich. Bei Geradenlage höchstens drei Trägerpunkte. **Hergeleitet**, §§1–2. |
| (b) andere reguläre Dreierpartitionen, keine Sondergerade | Bei 2≠0 in beiden Haushalten ausgeschlossen; für char 2 Transfer offen | **Leer** ohne Transfer | Dasselbe Dimensionsargument. **Hergeleitet**, §1. |
| (c) singulär außerhalb des Basispunkts | Offen | **Nicht ausgeschlossen; stark eingeengt.** Ohne markierten Basispunkt: genau sieben Y-Punkte, mindestens fünf singulär, mindestens einer regulär | Rangbudget, plus Koszul-Bedingung gegen sieben Nullwerte. **Hergeleitet**, §§1, 3. |
| (d) Basispunkt markiert | Offen | **Nicht ausgeschlossen.** Der Basispunkt ist dann ein Fano-Punkt; höchstens drei verschiedene Sondergeraden. Bei sechs Y-Punkten müssen alle sechs Blöcke ihre maximale Größe haben | Kapazitäten 4−ρ und 3. Bei sieben Y-Punkten mindestens 3+ρ singuläre Punkte außerhalb des Basispunkts. **Hergeleitet**, §1. |
| (e) einzelne/mehrere Sondergeraden | Reguläre Teilfälle separat; gemischte Fälle offen | Regulärer Teil **leer**. Singulärer Teil: höchstens eine Sondergerade bei nichtbinärem Basispunkt, höchstens drei sonst. Keine neue Leere für alle singulären Sondergeraden | Fano-Inzidenz, lokale Belegungsgrenze. **Hergeleitet**, §§1, 3. |
| (f) echte Nichtinzidenz | Offen in (8,1) | **Nicht ausgeschlossen.** Mindestens ein größerer Träger nach dem Dreipunkt-Eingang. Defektträger K muss für jede nichtinzidente Stelle eine zur Rohgeraden disjunkte Fano-Teilmenge sein | Bei \|K\|≥5 unmöglich; bei \|K\|=3 auf einer Fano-Geraden unmöglich. Bei \|K\|=3 nichtkollinear oder \|K\|=4 bleibt höchstens eine nichtinzidente Rohgerade. **Hergeleitet / nachgerechnet**, §4; Defektgleichung **übernommen, konditional**. |
| (g) K₀≠0 | Ohne Sondergerade nur reguläres Blatt erledigt; gemischte Ausnahmen offen | Regulärer Teil **leer**; im singulären Teil kein Ausschluss allein durch Binärität | K₀ ist ein Raum von konstanten Relationen der Kubikkoeffizienten; nicht aus dem Punktzählargument bestimmt. **Hergeleitet**, §1; Definition **übernommen**. |
| (h) unreine Stelle trotz Geradenlage | Vor allem größere Träger offen | **Leer**, auch an singulären Punkten, sofern die betreffende Stelle Geradenlage hat | Alle binären Endpunkte eines quadratischen Pfades zerlegen sich in genau drei Punktblöcke; siehe §2, ohne regulären Eigenwerttest. **Hergeleitet** aus der AF-Normalform. |
| (i) κ nicht primitiv | Offen, Querschnittstyp | **Nicht ausgeschlossen**. Bei genau vier verschiedenen Rohgeraden sogar **notwendig**: κ hat drei Fano-Geraden als Faktoren, Basispunkt ist eine Ecke ihres Dreiecks, ρ=0 | Vier Geraden müssen Belegungen 3,3,3,2 haben; volle Belegung und Verklebung der linearen Quotienten. **Hergeleitet**, §3. |
| R3-0, R3-1, R3-2, R3-3+, R3-mult*, R3-K* aus §3 | Bei 2≠0 teils ausgeschlossen, teils Transfer/offen; char 2 nicht pauschal erledigt | **Alle regulären Blätter leer**; auch R3 ohne K₀=0 und beliebige Multiplizitäten | Sieben statt mindestens zehn Y-Punkte. **Hergeleitet**, §1. |
| Transfer auf (8,1) | Transfer E/NEU konditional | Für die **regulären** Blätter über F₂ unnötig: dimensionsbedingt leer, wie (9,0). Der **singuläre** (8,1)-Haushalt bleibt offen, insbesondere (f) | Der Punkt-Rangtest braucht weder Z7 noch das alte Matching. **Hergeleitet**, §§1–4. |
| L=17, insbesondere (G1*) | Ursprünglicher char-2-Zweig | **Nicht erneut untersucht.** Über F₂ bereits nach Opus §3.3 ausgeschlossen | Opus’ binärer Frobenius-Schritt plus Diagonalreduktion. **Übernommen**, kein neuer Nachweis für (G1*). |

**Ertrag.** Im binären A₁₀ muss es stets einen **singulären Nichtbasispunkt** geben. Bei Geradenlage fallen zusätzlich die größeren und unreinen Träger, auch im singulären Teil. Es bleiben der singuläre Dreipunktzweig und die echte Nichtinzidenz. Der Rang 50 folgt daraus nicht.

## 1. Was im bewegten Rahmen wirklich binär bleibt

**Übernommen.** Opus reduziert auf A₁₀, L=18. Aus AF §§0–3.2 und (29) nehme ich: 11 Ω-Stellen (links Rang zwei), 38 Y-Stellen (links Rang eins), den 19-dimensionalen gemeinsamen Zeilenraum V mit V=⊕X_P, d_P=dim X_P=|Y_P|/2, Θ-Unabhängigkeit und die beiden gemischten Relationen F_i·h=ℓ_i x. Die ℓ_i sind unabhängig; P_* ist ihr gemeinsamer Nullpunkt und κ=ℓ₂F₁−ℓ₁F₂≠0. Die lokale Dimension von V_P beträgt 2 am regulären Punkt, 3 am singulären Nichtbasispunkt, 4−ρ am Basispunkt, mit ρ=Rang(F₁(P_*),F₂(P_*)). Die Kapazitätsrechnung folgt auch in char 2 direkt aus (21): außerhalb P_* eliminiert man x, am P_* ist x frei. Die kubische Syzygie und die Pfadgleichungen (13) verwenden keine Division durch zwei. Die Benennung (8,1)/(9,0) und das Defektmodell in §4 sind zusätzliche übernommene Eingänge der Landkarte; der Ausschluss regulärer Blätter hängt nicht an ihnen.

**Hergeleitet.** Ziehe die gemeinsame äußere Rahmenmatrix projektiv zurück und nenne das Bild der ursprünglichen PG(2,2) „Fano-Ebene“. Ein binärer ursprünglicher Linksfaktor vom Rang eins ist u vᵀ, u∈F₂³\{0}, v∈F₂²\{0}. Nach einem gemeinsamen invertierbaren Außenwechsel und einem gemeinsamen inneren Wechsel bleiben seine beiden Spalten in derselben äußeren Richtung u. Der skalierte a-Punkt ist daher einer von genau sieben möglichen Punkten. Für Rang zwei bleibt der Spaltenraum das Bild einer der sieben Fano-Geraden. Eine solche projektive Gerade enthält genau drei Punkte der ausgewählten Fano-Ebene, auch über dem Erweiterungskörper. Der einzelne a-Punkt auf Ω muss dagegen kein Fano-Punkt sein; ebensowenig muss P_* ein Fano-Punkt sein. Man darf auch b₀ im bewegten Rahmen nicht als 0 oder 1 testen.

**Hergeleitet.** Ohne P_* auf Y braucht man alle sieben Punkte, denn 6·3<19; bei sieben Punkten kostet jeder reguläre Punkt einen der 21 Plätze, also gibt es höchstens zwei. Ist P_* markiert, reichen fünf Punkte nicht; sechs erzwingen ρ=0, fünf weitere singuläre Punkte und d_*=4. Bei sieben sind 19≤(4−ρ)+12+s, also s≥3+ρ singuläre Nichtbasispunkte. Eine Nicht-Fano-Lage des Basispunkts erlaubt höchstens eine Sondergerade: Zwei verschiedene Fano-Geraden schneiden sich in einem Fano-Punkt. Ein Fano-Punkt liegt auf genau drei Fano-Geraden.

## 2. Geradenlage erzwingt drei reine Blöcke

**Hergeleitet.** Schreibe für einen Ω-Term im AF-Rahmen den Pfad
\[
  Z(s,t)=(sa+tb)\otimes(sq-tp),\qquad
  sq-tp=((sa+tb)\otimes h,\;sx-ty),\quad h\ne0 .
\]
Hier ist die letzte Koordinate der einzige Ergänzungskanal. Ist z=Z(1,0) nur auf Blöcken der Rohgeraden L getragen, gilt dasselbe für alle drei Pfadkoeffizienten: Die beiden anderen sind Tz und Nz und T,N erhalten X_P (AF (20)–(22)). Auf L gibt es höchstens die drei möglichen Y-Punkte. Für jeden der drei Fano-Endpunkte P∈L werte den Pfad in einer Parametrisierung mit sa+tb=P aus. In der H-Projektion ist diese Zeile P⊗P⊗h. Die Tensoren Q⊗Q für die drei verschiedenen Q∈L sind unabhängig: In einer Basis u,v der Geraden ergeben u, v, u+v die zwei quadratischen Diagonalen und durch Subtraktion den nichtnulligen Mischterm. Folglich muss P als Block vorkommen, und die Anteile der Pfadzeile an allen Q≠P haben H-Anteil null. Ein Nichtnullanteil mit reinem Ergänzungsanteil ist nach (21) höchstens bei Q=P_* möglich. Falls P_*≠P, kann er nicht auftreten: Der Ergänzungsanteil der Pfadzeile liegt in FP, der Beitrag des P-Blocks ebenfalls, und FP∩FP_*=0. Damit liegt die ganze Pfadzeile in X_P.

Die Auswertungen an den drei Endpunkten bestimmen die drei quadratischen Koeffizienten (dieselbe unabhängige Dreipunktmatrix). Jede Komponente der Anfangszeile z liegt somit auf ihrer kanonischen Pfadrichtung. Keine verschwindet: Eine der drei Lagrange-Quadriken verschwindet genau an den beiden anderen Endpunkten, und der tatsächlich benutzte a-Punkt liegt außerhalb der Y-Fasern (FE). Also ist der Träger rein und hat drei Punkte. Insbesondere entsteht bei Geradenlage kein Viererträger, unabhängig von K₀, ρ oder Primitivität. Die schon vorhandene Astra-Aussage „rein ⇒ genau drei“ ist schwächer als dieser binäre Schluss.

## 3. Zwei zusätzliche Filter für Codex

### 3.1 Punktbudget aus den elf unabhängigen Θ-Klassen

**Hergeleitet.** Für eine Fano-Gerade L schreibe m_L für ihre Ω-Belegung. Es gilt m_L≤3: AF (13) bestimmt aus h eindeutig die Ergänzungslinearform auf L (mindestens eines der ℓ_i ist dort nicht identisch null), und h hat drei Koordinaten. Unter einem Wechsel des lokalen Paares (a,b) auf derselben Rohgeraden ändert sich die Θ-Klasse nur um den Determinantenfaktor für denselben Pfad. Elf unabhängige Klassen können daher auf einer Geraden nicht mehr als drei Beiträge haben. Insbesondere braucht man mindestens vier verschiedene Rohgeraden.

Fixiere einen Fano-Punkt P. Für jede Ω-Stelle auf einer durch P laufenden Rohgeraden wähle neue Pfadbasis (P,Q), Q unabhängig von P. Setze q_P=sq−tp, wenn P=sa+tb. Dann ist P⊗q_P∈V_P und die Θ-Klasse proportional zu Q⊗q_P mod V. Zum letzten Schluss expandiert man Q⊗q_P und benutzt modulo V die drei Pfadkoeffizienten a⊗q, b⊗q−a⊗p und −b⊗p. Daher liegen **alle** diese unabhängigen Klassen im Bild des 2·dim(V_P)-dimensionalen Raums
\[
  (F^3/FP)\otimes\{u:P\otimes u\in V_P\}.
\]
Damit gilt für t_P=Σ_{L∋P}m_L überall t_P≤2·dim(V_P), auch für P, das gar kein Y-Punkt ist und ohne Annahme der Geradenlage. Wenn alle Stellen Geradenlage haben, liegt P⊗q_P sogar in X_P (§2). Dann gilt
\[
   \lceil t_P/2\rceil\le d_P\le \min(t_P,\dim V_P).
\]
Oben benutze ich AF (26), dessen Herleitung aus (9) charakteristikfrei ist: projizierte Ω-Zeilen spannen X_P. Nichtinzidente Stellen dürfen diesen oberen Schluss nicht unverändert benutzen.

**Hergeleitet.** Mit binären Normalen n_L gilt t_P≡1+P·(⊕_{m_L ungerade} n_L) mod 2. Denn die Summe der m_L ist 11. Die Zahl der ungeraden t_P ist daher sieben oder drei. Bei Geradenlage ist der erste Fall unmöglich: Σt_P=33, somit wäre Σ ceil(t_P/2)=20>19. Dies ist ein Test auf den bloßen Belegungsvektor, ohne algebraische Rahmensuche.

### 3.2 Nullwert- und Viergeradenfilter

**Hergeleitet.** In den zurückgezogenen Fano-Koordinaten hat die skalare Kubikauswertung an den sieben Punkten Rang sieben. Auf diesen Punkten sind ihre Bilder die sieben nichtleeren quadratfreien Monome; Unabhängigkeit folgt auch durch Auswertung auf nichtleeren Teilmengen in aufsteigender Größe. Der Kern hat Basis der drei Komponenten von X×X^[2]. Wäre κ an allen sieben Punkten null, wäre κ=M(X×X^[2]) für eine konstante Matrix M≠0. Auf einer binären Geraden mit Basis u,v gilt
\[
  (su+tv)\times(su+tv)^{[2]}=st(s+t)(u\times v).
\]
Also erzwingt der Pfadtest κ|_L·h=0 für jede Ω-Stelle hᵀM n_L=0. Das ist eine nichtnullige Relation zwischen den neun Koszul-Spalten (AF (15) und §2.3), deren Rang neun betragen muss. Projektive Skalierung von n_L ändert den Schluss nicht. Also ist mindestens ein Fano-Punkt regulär. Dieser Punkt muss nicht auf Y liegen, wenn nur sechs Y-Punkte verwendet werden.

**Hergeleitet.** Drei Ω-Stellen auf derselben Geraden liefern drei unabhängige h. Damit verschwindet κ auf der Geraden identisch und sämtliche Komponenten haben ihren linearen Faktor. Bei genau vier Rohgeraden sind die Belegungen (3,3,3,2). Die drei Dreiergeraden sind nicht konkurrent: Ihre Normalen hätten sonst Rang zwei und lieferten höchstens 2·3=6 Koszul-Dimensionen; die vierte Gerade liefert höchstens zwei weitere. Für jede Dreiergerade L gelten die vektoriellen Identitäten F_i|_L=ℓ_i|_L G_L mit einer H-wertigen linearen Form G_L. Das folgt einmal für jede der drei unabhängigen h aus (13), dann linear kombiniert. An einem Schnittpunkt verschieden von P_* müssen die beiden G_L übereinstimmen, weil mindestens ein ℓ_i dort nicht null ist. Läge P_* an keiner der drei Ecken, ließen sich die drei G_L zu einer einzigen linearen Form G verkleben (die drei Eckvektoren sind eine Basis). Die Quadriken F_i−ℓ_i G hätten dann drei verschiedene Geradenfaktoren und wären null. Das widerspricht κ≠0. Also liegt P_* an einer Ecke und F_i(P_*)=0, mithin ρ=0. Zugleich ist κ das Produkt der drei Geradengleichungen mal einem nichtnulligen konstanten Vektor. Insbesondere ist der Viergeradenzweig bei primitivem κ leer. Bei Geradenlage mit fünf oder mehr Rohgeraden sind immer alle sieben Y-Punkte besetzt: Jeder fehlende Fano-Punkt ließe nur die vier nicht durch ihn laufenden Geraden zu.

## 4. Der Nichtinzidenzrest und der endliche Test

**Übernommen (konditional).** Landkarte §1.3, §4.3: Bei D=Fk gilt (n_ω·P)z_{ω,P}=s_ω k_P. Für s_ω≠0 ist K=supp k disjunkt von L_ω und liegt im Träger. Der Dreipunkt-Eingang der Landkarte schließt echte Nichtinzidenz mit genau drei Trägerpunkten aus; §2 oben braucht ihn nicht.

**Hergeleitet/nachgerechnet.** Eine Fano-Gerade lässt vier Außenpunkte. Je nach K ergibt sich die folgende Zahl möglicher nichtinzidenter Rohgeraden: für ein Punkt vier, für zwei Punkte zwei, für drei kollineare null, für drei nichtkollineare eine, für vier Punkte nur dann eine, wenn K ein Geradenkomplement ist, sonst null. Ab fünf keine. Diese Aussage verbietet **nicht** mehrere Ω-Stellen gleicher Rohgerade; dafür gilt separat m_L≤3 und gegebenenfalls ein schärferer lokaler Rangtest. Insbesondere bleibt ohne eine neue untere Schranke an |K| oder einen gekoppelten Rangtest ein echter Rest.

**Nachgerechnet.** Der Anhang enumeriert nur die Belegungsvektoren (m_L), mit frei gewähltem, nichtleerem Nullwert-Komplement von κ, Dimensionsbudget, Viergeradenfilter und Punktbudgets. Bei binärem P_* setzt er diesen durch Fano-Symmetrie auf 1. Die Anzahlen sind **labelled**, nicht modulo Fano-Gruppe; sie sind Obermengen, keine realisierbaren Charts und nicht disjunkt über ρ.

| P_* | ρ | zulässige Belegungsvektoren nach den universellen Filtern | zusätzlich alle Ω in Geradenlage |
|---|---:|---:|---:|
| nicht Fano | – | 497 | 490 |
| Fano | 0 | 700 | 661 |
| Fano | 1 | 496 | 478 |
| Fano | 2 | 174 | 150 |

**Für Codex, in dieser Reihenfolge:**
1. **Hergeleitet:** Linksformen nach äußerem binären Punkt (Rang 1) bzw. binärer Rohgerade (Rang 2) gruppieren. Für Rang zwei gibt es genau sechs Formen je Rohgerade (geordnete unabhängige Spalten), insgesamt 42; Rang eins hat drei innere Richtungen je Punkt, insgesamt 21. Forderung |Y_P|=2d_P, Σ d_P=19. Die Budgets oben sind billige Vorfilter. Sie testen keine Rang-49-Zerlegung für sich.
2. **Hergeleitet aus AF:** Falls T_P,N_P schon vorliegen, darf die Begleitmatrix nicht einfach über dem algebraischen Abschluss beliebig diagonalisieren. Die drei möglichen inneren binären Richtungen sind nach gemeinsamem Rahmenwechsel drei verschiedene endliche Werte b₀ (SC). Das Minimalpolynom muss das Produkt der **drei vorgegebenen linearen Faktoren** teilen, nicht nur quadratfrei sein. Die Dimension jedes Eigenraums entspricht der Multiplizität der jeweiligen inneren Richtung im gewählten Y-Block; sie ist höchstens d_P, da (z,b₀z) in den ersten Faktor injiziert.
3. **Übernommen/elementar:** Für konkrete binäre linke und rechte Faktoren ist der direkte Brent-Test die Forderung, dass ihr gemeinsamer Produktraum die 30 Ausgabescheiben enthält. Er eliminiert die Ausgabefaktoren durch lineare Algebra über F₂. Bei einem minimalen 49er sind die 49 Produkte unabhängig. Der angehängte Code ersetzt weder diesen Test noch Codex’ laufende Aufzählung.

## Quellen und Reichweite

Gelesen: [CLAUDE.md (Regeln 5, 6, 9, 11)](https://github.com/Justus42/matmul-rank-n2m/blob/914e6d74ab2ff12241db6223e6538a97908a5769/CLAUDE.md), [Opus: binärer Schritt, §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/914e6d74ab2ff12241db6223e6538a97908a5769/erkundung/a10-a12/opus-binaerer-schritt-m10-12.md), [Bestandsaufnahme, §§2.1, 9](https://github.com/Justus42/matmul-rank-n2m/blob/914e6d74ab2ff12241db6223e6538a97908a5769/erkundung/a10-a12/opus-bestandsaufnahme-a10-a12.md), [Kartenlandkarte, §§1, 3–6](https://github.com/Justus42/matmul-rank-n2m/blob/914e6d74ab2ff12241db6223e6538a97908a5769/erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md), [AF: A-Familie, §§0–4](https://github.com/Justus42/matmul-rank-n2m/blob/914e6d74ab2ff12241db6223e6538a97908a5769/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md), [Astra §§6,8](https://github.com/Justus42/matmul-rank-n2m/blob/914e6d74ab2ff12241db6223e6538a97908a5769/erkundung/char2-allgemein/codex-astra-a10-a11.md). Der Außenquotient zu 3,2,13 motiviert das Ziel, ist aber keine Voraussetzung der Filter. Kein ungerader Prosaausschluss wird als char-2-Eingang eingesetzt.

## Anhang: ausgeführter Python-Prüfer

```python
from itertools import product
from collections import Counter

F = range(1,8)
dot = lambda a,b: (a & b).bit_count() & 1
line = {n: {p for p in F if dot(n,p)==0} for n in F}
assert all(len(L)==3 for L in line.values())
assert all(sum(p in L and q in L for L in line.values())==1
           for p in F for q in F if p<q)

def rank(rows):
    B = {}
    for u in rows:
        while u:
            i = u.bit_length()-1
            if i not in B:
                B[i] = u
                break
            u ^= B[i]
    return len(B)

# Evaluation of degree d at the seven nonzero binary vectors.
def mons(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d-i+1)]

def ev(p, mon):
    return int(all(not e or (p>>i)&1 for i,e in enumerate(mon)))

def evalrank(d):
    return rank([sum(ev(p,mon)<<i for i,mon in enumerate(mons(d))) for p in F])

assert evalrank(2)==6 and evalrank(3)==7
multiplicities = [m for m in product(range(4), repeat=7) if sum(m)==11]
for m in multiplicities:
    xor = 0
    for n in F:
        if m[n-1] % 2:
            xor ^= n
    assert sum(sum(m[n-1] for n in F if p in line[n])%2 for p in F)==(3 if xor else 7)

# Weak necessary tests only; count distinct labelled m-vectors, not realizations.
# Pstar=0 denotes non-Fano, Pstar=1 a representative Fano point.
for Pstar,rho in [(0,0),(1,0),(1,1),(1,2)]:
    universal, incident = set(),set()
    for m in multiplicities:
        three = [n for n in F if m[n-1]==3]
        used = [n for n in F if m[n-1]]
        covered = set().union(*(line[n] for n in three))
        if len(used)==4:
            assert len(three)==3
            if rank(three)<3:
                continue
            vertices = set().union(*(line[a]&line[b] for a in three for b in three if a<b))
            if Pstar not in vertices or rho!=0:
                continue
        t = {p:sum(m[n-1] for n in F if p in line[n]) for p in F}
        for mask in range(1,128):
            regular = {p for p in F if (mask>>(p-1))&1}
            if (Pstar in regular) or (regular & covered):
                continue
            cap = {p:(4-rho if p==Pstar else 2 if p in regular else 3) for p in F}
            if sum(cap.values())<19 or any(t[p]>2*cap[p] for p in F):
                continue
            universal.add(m)
            # If every support is on its raw line, AF (26) yields d[p]<=t[p].
            if sum((t[p]+1)//2 for p in F)<=19<=sum(min(cap[p],t[p]) for p in F):
                incident.add(m)
    histogram = lambda data: dict(sorted(Counter(sum(x>0 for x in m) for m in data).items()))
    print(Pstar,rho,len(universal),histogram(universal),len(incident),histogram(incident))

for s in range(1,8):
    H=Counter()
    for K in range(1,128):
        if K.bit_count()!=s:
            continue
        S={p for p in F if (K>>(p-1))&1}
        H[sum(not(S & L) for L in line.values())]+=1
    print(s,dict(sorted(H.items())))
```
