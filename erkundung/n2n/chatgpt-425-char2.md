Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,5⟩ in Charakteristik 2: ein 2-adisches Orbit-Hindernis und Profilfilter bei Länge 32

## 0. Ergebnis zuerst

**[hergeleitet]** Das konkrete AlphaEvolve-Verfahren besitzt ein wesentlich stärkeres Hindernis gegen Reduktion in Charakteristik 2 als die sichtbaren Nenner. Für seine Terme 2 und 5 gibt es eine unter gemeinsamen Matrixbasiswechseln und termweisen Faktorumschichtungen invariante gemischte Spur, die genau $1/2$ beträgt. In der natürlichen Matrixmultiplikationsorbitklasse ist daher **keine termweise integrale Form über einem Bewertungsring mit Restcharakteristik 2 möglich**, auch nicht nach ramifizierter Erweiterung. Sogar eine termweise Spezialisierung aus dieser Orbitklasse ist ausgeschlossen. Die präzise polynomiale Identität ist $2\operatorname{tr}(M_2M_5)=1$; in Charakteristik 2 würde sie $0=1$ ergeben. Das betrifft die konkrete Orbitklasse, nicht alle 32er-Verfahren.

**[hergeleitet]** Bei Länge 32 lassen sich unabhängig von der Charakteristik die alten Profile mit $\rho=3,\delta\le1$ sowie alle mit $\dim D\ge2$ ausschließen. Darüber hinaus gilt: Ist $\dim D=1$, dann zwingend $\rho=4,\delta=0$, $l\in\{5,6,7\}$. Für $l=5$ bleibt $9\le h\le11$, für $l=6,7$ bleibt $h\in\{10,11\}$. Die gesamte hier erhaltene notwendige Restprofilliste steht in §2.5. Insbesondere verbleibt das Profil $(5,7,13,0,0)$ des AlphaEvolve-Verfahrens; die Profilzahlen allein erzwingen nicht die gemischte Spur.

**[offen]** Die Zielschranke $R_K(\langle4,2,5\rangle)\ge33$ für alle Körper der Charakteristik 2 ist nicht bewiesen. Zwei Ansätze wurden durchgeführt: (I) ein konkretes arithmetisches Hindernis, (II) die längenunabhängigen Ausschlüsse und die Erweiterung der Quadrikenanalyse auf Länge 32. Es fehlt eine Klassifikation aller verbleibenden Zerlegungen oder eine aus den Brent-Gleichungen zwingend folgende charakteristikempfindliche Identität. Ein anderes 32er-Verfahren über $\overline{\mathbb F}_2$ wird nicht ausgeschlossen. Keine Rechnersuche nach Verfahren.

**[übernommen (Auftrag; GitHub-Commitabfrage)]** Lesestand: [`9933ab9c6e3185c20d0c4bf95b4490e94facb4a9`](https://github.com/Justus42/matmul-rank-n2m/commit/9933ab9c6e3185c20d0c4bf95b4490e94facb4a9), erster Main-Commit mit dem Auftrag (Merge #1258; erster Elterncommit `e80e5b752bdacc45d4f3a47c108114c5ee46c29e`, zweiter `9341a1c54e868242899327ab1f3fbd806f67839c`). Beim anfänglichen Abruf lag der Auftrag noch im offenen PR; nach dem Merge wurden alle fünf einschlägigen Datei-Blobs am genannten Commit erneut abgerufen und auf Gleichheit mit den zuvor gelesenen Blobs geprüft. Alle waren identisch. Nur lesender Zugriff; keine Repo-Änderung, Kontaktaufnahme oder Einreichung.

**[übernommen (Auftrag; Obergrenzenbericht §§2,4,7)]** Die Untergrenze 32 über jedem Körper und die Obergrenze 32 für $2\ne0$ liegen laut Auftrag in Lean vor. Die angegebene Obergrenze 33 über $\mathbb F_2$ stammt aus der Literaturwache; sie wurde hier nicht unabhängig geprüft. Der ältere Prüfbericht §3a hatte nur eine Obergrenze 34 in Charakteristik 2 unmittelbar geprüft. Die folgende Untersuchung setzt die untere Schranke 32 bzw. die angegebenen Werkzeuge der Beweisfassung voraus, prüft nicht erneut den Lean-Kernel und verwendet keine externe Obergrenze als Beweiseingang.

## 1. Ansatz I: Was genau erzwingt die Halbierung im AlphaEvolve-Verfahren?

### 1.1 Einzeltermgehalt: eine Reproduktion

**[übernommen (Obergrenzenbericht §4; JSON)]** Das Verfahren liegt in der Spurkonvention $\operatorname{tr}(XYZ)=\sum_{t=1}^{32}\langle U_t,X\rangle\langle V_t,Y\rangle\langle W_t,Z\rangle$ vor, mit den Koeffizientenmatrizen $U_t$ (2×4), $V_t$ (4×5), $W_t$ (5×2). Der Übergang zu ⟨4,2,5⟩ ist die im Obergrenzenbericht beschriebene Transposition und Permutation. Hier benutze ich bewusst die ursprüngliche Konvention ⟨2,4,5⟩. Die Nummerierung ist die 1-basierte Reihenfolge der JSON-Liste `terms`.

**[hergeleitet]** Für eine rationale Matrix $A\ne0$ sei $v(A)$ das Minimum der 2-adischen Bewertungen ihrer nichtnull Einträge. Der Gehalt des einfachen Tensors eines Terms ist $g_t=v(U_t)+v(V_t)+v(W_t)$: In seinen Koordinaten treten sämtliche Produkte eines Eintrags aus jedem Faktor auf, insbesondere eines aus jedem der drei Minimalgehalte. Die Größe ist bei Umskalierung der drei Faktoren mit Produkt 1 invariant. Aus den vorhandenen Daten ergibt sich folgende Verteilung (exakt, keine neue Verfahrenssuche):

| $g_t$ | Anzahl | Termnummern |
|---:|---:|---|
| −3 | 20 | 1,4,6,12,13,14,15,16,17,18,19,20,21,23,24,25,26,27,31,32 |
| −2 | 4 | 8,9,11,29 |
| −1 | 4 | 2,3,7,22 |
| 0 | 4 | 5,10,28,30 |

**[hergeleitet]** Das reproduziert die 28 nichtintegralen Terme aus dem Prüfbericht §3a. Der Gehalt allein schließt jedoch keinen gemeinsamen nichtintegralen Matrixbasiswechsel aus, der die zugrundeliegenden Gitter ändert. Hier setzt die gemischte Spur an.

### 1.2 Kontraktion eines Terms und Invarianz

**[hergeleitet]** Setze $M_t=U_tV_tW_t\in\operatorname{Mat}_2(\mathbb Q)$. Dies ist eine lineare ganzzahlige Kontraktion des *einfachen Tensors* des Terms: $(M_t)_{ij}=\sum_{a=1}^4\sum_{b=1}^5 (U_t)_{ia}(V_t)_{ab}(W_t)_{bj}$. Insbesondere ist sie auch dann wohldefiniert und integral, wenn nur der Tensor des Terms, nicht dessen drei vorliegende Faktoren, integral ist. Sie ändert sich nicht bei Faktorumschichtungen mit Skalarprodukt 1.

**[hergeleitet]** Die natürlichen gemeinsamen Basiswechsel der Koeffizientenmatrizen haben die Form $U_t\mapsto S U_t T^{-1}$, $V_t\mapsto T V_t R^{-1}$, $W_t\mapsto R W_t S^{-1}$ mit $S\in GL_2$, $T\in GL_4$, $R\in GL_5$. Sie sind dual zu den üblichen, die Spurform erhaltenden Eingabewechseln (mit Transposition/Inverse je nach Konvention). Somit $M_t\mapsto S M_t S^{-1}$. Für zwei Terme ist $\tau_{tu}=\operatorname{tr}(M_t M_u)$ invariant; es ist ein ganzzahliges Polynom der Koordinaten der beiden einfachen Tensoren. Auch $\operatorname{tr}M_t$ und $\det M_t$ sind invariant, aber die gemischte Spur liefert hier das Hindernis.

### 1.3 Zwei konkrete Terme genügen

**[hergeleitet]** Die für den Beweis benötigten JSON-Einträge (Nullen in den Matrizen explizit) sind:

```text
Term 2:
U = [[1/2,-1/2,0,0],[1/2,-1/2,0,0]]
V = [[0,0,0,0,0],[-2,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]
W = [[1/2,1/2],[1/2,1/2],[0,0],[0,0],[0,0]]

Term 5:
U = [[0,0,1/2,1/2],[0,0,0,0]]
V = [[0,0,0,0,0],[0,0,0,0,0],[0,2,0,0,0],[0,0,0,0,0]]
W = [[0,0],[1,0],[1,0],[0,0],[0,0]]
```

**[hergeleitet]** Direkte Multiplikation liefert

$$
P:=M_2=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
Q:=M_5=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
$$

**[hergeleitet]** Beide sind Rang-1-Idempotente. Man erhält $PQ=\tfrac12\left(\begin{smallmatrix}1&0\\1&0\end{smallmatrix}\right)$ und daher

$$\boxed{\operatorname{tr}(PQ)=\tfrac12,\qquad 2\operatorname{tr}(PQ)=1.}\tag{I}$$

**[hergeleitet]** Die Halbierung lässt sich alternativ als Gleichgewicht zweier komplementärer Projektionen verstehen: $PQP=P(I-Q)P=\tfrac12 P$. Für beliebige Idempotente $P,Q$ über einem Körper der Charakteristik 2 wäre die Gleichheit $PQP=P(I-Q)P$ nur bei $P=0$ möglich, denn die Summe der beiden Seiten ist $P^2=P$. Das AlphaEvolve-Verfahren hat hier zusätzlich $\operatorname{tr}P=1$, also gerade kein Null-$P$. Diese Formulierung ist eine präzise konditionale Charakteristik-2-Barriere: Wenn eine andere Zerlegung einen solchen Projektorenbefund zwingend reproduzierte, wäre sie ausgeschlossen. Eine bloße Existenz zweier Rang-1-Idempotente ohne Gleichgewicht genügt dagegen nicht.

### 1.4 Konsequenz für Basiswechsel und Spezialisierung

**[hergeleitet]** Sei $\mathcal O$ ein Bewertungsring mit Restcharakteristik 2, dessen Quotientenkörper eine Erweiterung von $\mathbb Q$ ist. Angenommen, nach einem gemeinsamen Basiswechsel und beliebigen Faktorumschichtungen des AlphaEvolve-Verfahrens seien alle 32 einfachen Tensoren in der Standardkoordinatenbasis integral über $\mathcal O$. Dann sind insbesondere die kontrahierten Matrizen $M'_2,M'_5$ integral, also $\operatorname{tr}(M'_2M'_5)\in\mathcal O$. Nach Invarianz ist dies $1/2$. Da 2 im maximalen Ideal von $\mathcal O$ liegt, ist $1/2\notin\mathcal O$. Widerspruch. Das Argument erlaubt auch nichtintegrale Basiswechsel und ramifizierte Körpererweiterungen. Permutation der Terme ist unschädlich: Man verfolgt das betreffende Paar.

**[hergeleitet]** Stärker: In der affinen Koordinatenbeschreibung der geordneten 32 Termtensoren ist (I) eine Gleichung mit ganzzahligen Koeffizienten. Sie gilt auf der gemeinsamen Basiswechselorbitklasse und damit auf deren Zariski-Abschluss über $\mathbb Z$ (verstanden als Abschluss des charakteristiknullwertigen Orbits in dem affinen Raum der Termtensoren). Dieser Abschluss hat keine Punkte über einem Körper der Charakteristik 2. Die Gleichung würde dort $0=1$ lauten. Für eine beliebige feste Permutation gilt dasselbe mit umnummeriertem Paar; auch die endliche Vereinigung dieser abgeschlossenen Mengen hat keine Punkte in Charakteristik 2. Diese Aussage betrifft einen termweisen affinen Abschluss; sie behauptet nicht, dass die Summe der Terme (der Matrixmultiplikationstensor selbst) keine Spezialisierung besitze.

**[offen]** Nicht erfasst sind Flip-Graph-Schritte, Neuaufteilungen einer Summe von Termen oder sonstige echte Änderungen der Zerlegung, die nicht bloß gemeinsame Matrixbasiswechsel bzw. Umskalierungen sind. Insbesondere wurde nicht bewiesen, dass alle Zerlegungen der Länge 32 über Charakteristik null in dieser Orbitklasse liegen, geschweige denn, dass jede Charakteristik-2-Zerlegung daraus liftet. Der Invariant (I) ist kein universelles Brent-Identitätsresultat. Diese Lücke ist der genaue Abbruchpunkt von Ansatz I.

### 1.5 Reproduzierbarkeit

**[hergeleitet]** Die Gehalte und Kontraktionen wurden aus der gelesenen JSON-Liste berechnet (alle Werte sind kleine dyadische Zahlen, die Zwischenwerte exakt darstellbar). Das folgende eigenständige Python-Rezept reproduziert die Rechnung mit `Fraction` und kann neben der JSON-Datei ausgeführt werden. Es ist keine Suche; die entscheidenden zwei Matrizen sind bereits oben durch Handmultiplikation nachvollziehbar. Das Rezept selbst wurde in dieser Form nicht separat ausgeführt.

```python
import json
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path

terms = json.loads(Path('scheme-2x4x5-r32.json').read_text())['terms']

def mat(t, k):
    return [[F(x) for x in row] for row in t[k]]

def v2_int(n):
    n = abs(n)
    assert n != 0
    return (n & -n).bit_length() - 1

def val(A):
    return min(v2_int(x.numerator) - v2_int(x.denominator)
               for row in A for x in row if x)

def mm(A, B):
    return [[sum((a*b for a,b in zip(row,col)), F(0))
             for col in zip(*B)] for row in A]

G, M = defaultdict(list), []
for i,t in enumerate(terms,1):
    U,V,W = (mat(t,k) for k in ('U','V','W'))
    G[val(U)+val(V)+val(W)].append(i)
    M.append(mm(mm(U,V),W))
for k in sorted(G):
    print(k, len(G[k]), G[k])
P,Q = M[1],M[4]
trace = sum(mm(P,Q)[i][i] for i in range(2))
print(P,Q,trace)
assert trace == F(1,2)
```

## 2. Ansatz II: Profilfilter bei Länge 32

### 2.1 Eingang und Sternschranken

**[übernommen (Beweisfassung §§2–4)]** In der generischen inneren Scheibe über $F=K(z)$ sei $X=F^4,Y=F^5$, $a:X\to F^{32},b:Y\to F^{32}$, $W:F^{32}\to F^{4\times5}$ die Ausgabeabbildung und $\Psi(x,y)=a(x)\odot b(y)$. Die starke Normalisierung (SN) schließt Nullprodukte für zwei nichtnull Argumente auch über dem algebraischen Abschluss aus. Da die Untergrenze 32 bereits vorliegt, enthält eine hypothetische 32er-Zerlegung keine Nullterme. Wähle $x_0$ generisch mit invertierbarem $u=a(x_0)$; $J=\Psi(x_0,Y)$, $P_0=\langle\Psi(X,Y)\rangle\subseteq\ker W$, $Q_0=\ker W/J$, $F_x(y)=\Psi(x,y)\bmod J$. Hier verwende ich $P_0,Q_0$ für Räume, um Verwechslung mit den beiden Projektoren aus §1 auszuschließen. Schreibe $F_i=F_{x_i}$ für eine Ergänzungsbasis, $l=\dim(P_0/J)$, $\rho=\max_x\operatorname{rk} F_x$, $D=\bigcap_i\ker F_i$, $d=\dim D$, $N=\ker F_1$ für generisches maximalrangiges $F_1$ und $\delta=\dim(F_2N+F_3N)$. Der Rang $h$ gehört zu $H(s,t,w)=(F_2s+F_3t,-F_1s+F_3w,-F_1t-F_2w)$. Nulldiagonale der alternierenden Augmentation auch in Charakteristik 2.

**[hergeleitet]** Für $r=32$ gilt $\dim\ker W=12$, $\dim J=5$, $\dim Q_0=7$. Yangs Rangbudget (1) in Beweisfassung §3 wird damit zu $15+h\le l+21$, also $h\le l+6$. Der Sternbeweis (S) verwendet keine spezielle Länge, daher

$$3\le\rho\le\min(5,l),\quad l\le7,\quad 2h\ge3\rho+l+2\delta,\quad h\le\min(l+6,15-3d).\tag{2}$$

**[hergeleitet]** Die Untergrenze für $\rho$ ist die unveränderte Projektion auf drei Koordinaten aus §3 der Beweisfassung. Die letzte Schranke folgt zusätzlich aus $D^3\subseteq\ker H$. Ferner $0\le d\le5-\rho$. Die einfache Stapelabbildung $N\to (F_2N+F_3N)^2$ besitzt Kern $D$; insbesondere $5-\rho-d\le2\delta$ und $\delta\le2(5-\rho-d)$. Diese Aussagen verwenden keine Division durch 2.

**[hergeleitet]** Ein weiteres elementares Filter ist $F_jN\subseteq I:=\operatorname{im} F_1$ für $j=2,3$, also $\delta\le\rho$. Beweis: In geeigneten Basen hat $F_1$ den Block $I_\rho$ und sonst Nullen. Alle $(\rho+1)$-Minoren von $F_1+sF_j$ verschwinden identisch, da $F_1$ maximalrangig ist und $F$ unendlich. Der lineare Koeffizient derjenigen Minoren, die die ersten $\rho$ Zeilen und Spalten sowie je eine weitere enthalten, ist genau der entsprechende Eintrag des Blocks $N\to Q_0/I$ von $F_j$. Dieser Block ist also null. Der Beweis gilt auch in Charakteristik 2. Das Filter wird nur für die nachstehende Kandidatentabelle verwendet.

### 2.2 Längenunabhängige Ausschlüsse aus der Beweisfassung

**[übernommen (Beweisfassung §§4–5,7.1–7.2)]** (QS) besagt für einen vollen Multiplikator $0\ne\mu\in\mathfrak M(X)$, dass die Auswertung $xx'\mapsto\mu\odot a(x)\odot a(x')$ auf $\operatorname{Sym}^2X$ injektiv ist. Die polare Rückkehridentität beweist dies auch in Charakteristik 2: Ein in der Polarform verschwundener Quadratanteil ist additiv und verschwindet wegen der spannenden aktiven Formen selbst. (DK) schließt $d\ge2$ mit der Dreierkette aus. In beiden Argumenten sind weder $\dim Q_0=6$ noch $h\le l+3$ nötig. Die Sätze A/B schließen $\rho=3,\delta=1$ bei $d=0$ bzw. $d=1$ aus; ihre Transporter-, Dimensions- und Inzidenzargumente benutzen (SN), (QS), $\dim X=4,\dim Y=5$, nicht die Länge 31. Insbesondere hat Satz B die bereits reparierte Transversalität auch in positiver Charakteristik.

**[hergeleitet]** Daraus folgt bei Länge 32 $d\le1$. Für $\rho=3$ ist $\delta=0$ unmöglich ($d=\dim N=2$), und $\delta=1$ ist durch A/B ausgeschlossen. Also $\delta\ge2$ bei $\rho=3$. Für $\rho=4,d=1$ gilt $N=D$, also $\delta=0$. Für $\rho=4,d=0$ gilt $\delta\in\{1,2\}$, und für $\rho=5$ gilt $d=\delta=0$. Diese Einschränkungen sind charakteristikunabhängig.

### 2.3 Neuer Filter: Falls $d=1$, muss $\rho=4$ gelten

**[hergeleitet]** Angenommen $d=1$. Sei $E:X\hookrightarrow Y$ die Einbettung des vollen Multiplikators aus der Beweisfassung §4, sodass $b(Ex)=\mu\odot a(x)$, $D=FEx_0$. Der Raum $\mathcal Q=\langle\Psi(X,EX)\rangle\subseteq P_0$ ist nach (QS) isomorph zu $\operatorname{Sym}^2X$ und hat Dimension 10. Wähle $y'\notin EX$, $\beta=b(y')$. Dann $P_0=\mathcal Q+a(X)\odot\beta$. Setze $j=\dim P_0-10=l-5$. Es gilt $j\in\{0,1,2\}$, insbesondere $l\ge5$. Für die folgenden Aussagen über generische Ränge darf nach $k=\overline F$ erweitert werden; (QS) bleibt injektiv und $d$ unverändert. Es wird nicht auf $k$ differenziert.

**[hergeleitet]** Sei $V=X/kx_0$ (Dimension 3, nach Skalarerweiterung) und identifiziere $\mathcal Q$ mit $\operatorname{Sym}^2X$. Der Anteil $\Psi(x_0,EX)$ von $J$ entspricht $x_0X$. Für $j\ge1$ ist der Kern von $x\mapsto a(x)\odot\beta\bmod\mathcal Q$ ein echter, basispunktfreier Teilraum. Wähle $x_0$ außerhalb dieses Kerns und wie zuvor generisch. Dann $J\cap\mathcal Q=x_0X$. In $P_0/J$ liegt folglich eine Kopie von $\operatorname{Sym}^2V$, und $F_x(Ex')$ entspricht darin $\bar x\bar x'$. Für $j=0$ gilt dagegen $P_0=\mathcal Q$ und $J$ entspricht $x_0X+k q_0$ für eine Quadrik $q_0$ mit $\bar q_0\ne0$ in $\operatorname{Sym}^2V$. Denn $\Psi(x_0,y')$ ist nach (SN) unabhängig von $\Psi(x_0,EX)$. In diesem Fall ist $P_0/J\cong\operatorname{Sym}^2V/k\bar q_0$; $F_x(Ex')$ entspricht wieder dem Produkt, jetzt modulo $\bar q_0$.

**[hergeleitet]** Für $j=2$ besitzt die Projektion von $F_x(y')$ auf $P_0/(J+\mathcal Q)$ (Dimension 1) generisch einen nichtnull Wert: Die ursprüngliche Abbildung $x\mapsto a(x)\odot\beta\bmod\mathcal Q$ hat Rang 2, wovon nur die $x_0$-Gerade durch $J$ getötet wird. Dagegen liegt $F_x(EX)$ in $\operatorname{Sym}^2V$ und hat für $\bar x\ne0$ Dimension 3. Also $\rho=4$ für $j=2$ (größer ist wegen $D\ne0$ unmöglich).

**[hergeleitet]** Für $j=1$ liegt ganz $P_0/J$ in der beschriebenen Kopie von $\operatorname{Sym}^2V$; $x\mapsto F_x(y')$ wird zur linearen Abbildung $q:V\to\operatorname{Sym}^2V$. Wäre $\rho=3$, läge $q(v)$ für generisches $v\ne0$ in $vV$. Diese Inklusion gilt durch die konstant-rangige Multiplikation $V\xrightarrow{\cdot v}\operatorname{Sym}^2V$ sogar für alle $v\ne0$ (Minoren). Also $q(v)=v w(v)$ mit eindeutig bestimmtem $w(v)\in V$. In Basisvariablen $v_i$ sei $q(v_i)=v_i w_i$. Für $v_i+t v_j$ ($t\ne0$) ergibt die Teilbarkeit von $v_i w_i+t v_j w_j$ durch $v_i+t v_j$, dass $w_j-w_i$ in dessen linearer Spannrichtung liegt. Zwei verschiedene Werte von $t$ erzwingen $w_j=w_i$. Somit $q(v)=vw$ mit einem festen $w\in V$. Für einen Lift $\widetilde w\in X$ folgt $F_x(y'-E\widetilde w)=0$ für alle $x$, ein zweiter Kernvektor außerhalb $EX$. Widerspruch zu $d=1$. Also $\rho=4$ auch bei $j=1$.

**[hergeleitet]** Für $j=0$ setze $Q_*:=\bar q_0\ne0$, und schreibe $q:V\to\operatorname{Sym}^2V/kQ_*$ für $x\mapsto F_x(y')$. Für $[v]\in\mathbb P(V)$ außerhalb der (höchstens zwei) Punkte, deren Linearform $v$ die feste Quadrik $Q_*$ teilt, ist $w\mapsto vw\bmod kQ_*$ injektiv. Wäre $\rho=3$, läge $q(v)$ generisch im Bild dieser Abbildung. Da sie auf dem genannten offenen Ort konstanten Rang 3 besitzt, gilt die Inklusion dort überall (wieder Minoren). Damit gibt es dort ein eindeutiges $w(v)$ mit $q(v)=vw(v)\bmod kQ_*$. Die Koeffizienten von $w(v)$ sind durch Cramers Regel reguläre Funktionen auf diesem offenen Ort; sie sind homogen vom Grad 0, da sowohl $q(v)$ als auch die Multiplikation mit $v$ linear in $v$ sind. Präziser: Auf jedem projektiven Chart normiert man eine Koordinate von $v$ auf 1, löst lokal einen nichtverschwindenden maximalen Minor und klebt die wegen Eindeutigkeit übereinstimmenden Lösungen zusammen.

**[hergeleitet]** Eine reguläre Funktion auf $\mathbb P^2_k$ minus endlich vielen Punkten ist konstant. Zur elementaren Begründung: Auf jedem affinen Standardchart $\mathbb A^2_k$ schreibe die rationale Funktion als teilerfremden Bruch $p/q$. Ein nichtkonstanter irreduzibler Faktor von $q$ hat eine eindimensionale Nullmenge und würde einen Pol außerhalb der endlich vielen entfernten Punkte erzeugen (am generischen Punkt dieses Divisors kann $p$ nicht verschwinden). Also ist der Nenner konstant. Die Funktion erstreckt sich über alle Charts regulär und ist auf dem projektiven Raum konstant (globale reguläre Funktionen auf $\mathbb P^2$ sind Skalare). Dies benötigt keine Separabilität und gilt insbesondere in Charakteristik 2. Folglich ist $w(v)=w$ fest. Die lineare Identität $q(v)=vw\bmod kQ_*$ gilt durch Dichtheit für alle $v$. Wie im Fall $j=1$ ergibt $y'-E\widetilde w$ einen zweiten Kernvektor. Der Widerspruch beweist $\rho=4$ auch für $j=0$.

**[hergeleitet]** Zusammengefasst:

$$\boxed{d=1\ \Longrightarrow\ (\rho,\delta)=(4,0),\quad l\in\{5,6,7\}.}\tag{D32}$$

**[offen]** Dies ist eine neue, zur Gegenlesung vorgeschlagene Erweiterung des Quadrikenarguments; insbesondere der Fall $j=0$ mit der Fortsetzung rationaler Funktionen ist nicht aus der alten Beweisfassung übernommen. Keine Aussage über die tatsächliche Realisierbarkeit dieser drei $l$-Werte.

### 2.4 Schranken für $h$ bei $d=1$

**[hergeleitet]** Die drei Kopien von $EX$ in der Domäne von $H$ ergeben nach Quotientierung von $D^3$ die Koszul-Abbildung $\Lambda^2V\otimes V\to V\otimes\operatorname{Sym}^2V$ aus der Beweisfassung C4. Sie hat Rang 8, denn der Koszul-Komplex der drei Variablen ist in Grad 3 exakt, mit Dimensionen $1\to9\to18\to10$. Ihr Bild ist der Kern der Multiplikation $V\otimes\operatorname{Sym}^2V\to\operatorname{Sym}^3V$. Für $j\ge1$ bleibt dieser Rang 8 in $P_0/J$ unverändert. Für $j=0$ projiziert man die Zielkomponenten modulo $kQ_*$. Der Schnitt des Koszul-Bildes mit $V\otimes kQ_*$ ist null: Die Multiplikation auf diesem Unterraum ist $v\otimes Q_*\mapsto vQ_*$, injektiv im Polynomring. Damit bleibt der Rang auch dort 8. Die drei zusätzlichen Kopien von $y'$ tragen zusammen höchstens 3 Rang bei. Also in allen drei Fällen $8\le h\le11$.

**[hergeleitet]** Bei $j=0$ ($l=5$) liefert (2) mit $\rho=4$ zusätzlich $2h\ge17$, also $9\le h\le11$. Bei $j=1$ ($l=6$) gilt C4/C5 aus der Beweisfassung unverändert mit $P_0/J$ statt $\ker W/J$: Das Bild liegt ohnehin in $P_0/J$ und besitzt dieselbe Dimension. Es gilt $h=8+\dim\langle v_i q(v_j)-v_j q(v_i)\rangle$; wegen der linearen Syzygie der drei Minoren kann diese Dimension nicht 1 sein. Ist sie 0, ergibt die Teilerfremdheit der Variablen $q(v)=vw$ und den zweiten Kernvektor wie oben. Daher $h=10$ oder 11. Die alte Schlussfolgerung $h\le9$ darf bei Länge 32 gerade nicht mehr benutzt werden.

**[hergeleitet]** Bei $j=2$ ($l=7$) ist die Projektion von $F_x(y')$ nach $P_0/(J+\mathcal Q)$ eine nichtnull Linearform $f$ auf $V$. Die drei neuen $y'$-Beiträge in $H$ projizieren in die drei Kopien dieser eindimensionalen Zielkomponente mit der kontrahierenden Abbildung $\Lambda^2V\to V$, $v\wedge w\mapsto f(w)v-f(v)w$. Sie hat Rang 2: Wähle $v_1$ mit $f(v_1)=1$ und $v_2,v_3$ als Basis von $\ker f$; die Bilder der Paare $(1,2),(1,3)$ spannen den Kern von $f$, das Paar $(2,3)$ verschwindet. Da der Koszul-Anteil in der Projektion null ist, folgt $h\ge8+2=10$. Zusammen mit der oberen Schranke bleiben wieder 10 oder 11. Auch hier ist die Rechnung in Charakteristik 2 gültig.

### 2.5 Notwendige Restprofilliste (Länge 32)

**[hergeleitet]** Die folgende kompakte Tabelle gibt sämtliche Zahlenkandidaten an, die die in diesem Bericht tatsächlich hergeleiteten Filter (2), (DK), A/B, (D32) und §2.4 überstehen. Jede Zelle nennt die inklusive Spanne für $h$ beim betreffenden $l$; „–“ bedeutet ausgeschlossen. Die Tabelle ist eine notwendige Obermenge der realisierbaren Profile, keine Klassifikation. Alle Werte sind für generische Basispunkte/Richtungen gemeint.

| $\rho$ | $\delta$ | $d$ | $l=3$ | $l=4$ | $l=5$ | $l=6$ | $l=7$ |
|---:|---:|---:|---|---|---|---|---|
| 3 | 2 | 0 | 8–9 | 9–10 | 9–11 | 10–12 | 10–13 |
| 3 | 3 | 0 | 9 | 10 | 10–11 | 11–12 | 11–13 |
| 4 | 0 | 1 | – | – | 9–11 | 10–11 | 10–11 |
| 4 | 1 | 0 | – | 9–10 | 10–11 | 10–12 | 11–13 |
| 4 | 2 | 0 | – | 10 | 11 | 11–12 | 12–13 |
| 5 | 0 | 0 | – | – | 10–11 | 11–12 | 11–13 |

**[hergeleitet]** Die Zeilen für $d=0$ entstehen direkt aus $h\ge\lceil(3\rho+l+2\delta)/2\rceil$, $h\le l+6$, $l\ge\rho$ und den oben bewiesenen $\delta$-Grenzen. Die Zeile $d=1$ benutzt §2.4. Zum Beispiel bleibt bei $\rho=5,l=7$ der ganze Bereich $11\le h\le13$; das beobachtete AlphaEvolve-Profil ist $h=13$. Keine der hier hergeleiteten Schranken trennt die Charakteristiken. Dass manche Zahlenkandidaten durch weitere, hier nicht untersuchte Werkzeuge ausgeschlossen werden können, bleibt möglich.

**[übernommen (Prüfbericht §3b)]** Das AlphaEvolve-Verfahren hat in den dortigen beiden exakten modularen Stichproben $(\rho,l,h,\delta,d)=(5,7,13,0,0)$. Dies ist eine Positivkontrolle für die Tabelle, kein erneuter Nachweis des generischen Profils in dieser Arbeit. Insbesondere besitzt es keinen vollen Multiplikator, sodass die Rückkehridentität (R) und (QS) für einen solchen Multiplikator die charakteristische Halbierung dieses Verfahrens nicht erklären können.

**[offen]** Der Kern des Abbruchs von Ansatz II: Die zusätzlichen drei Einheiten im Yang-Budget ($h\le l+6$ statt $h\le l+3$) lassen insbesondere die kernfreien Fälle mit $\rho=5$ übrig. Die Matrizen $F_i$ und ihre Ränge erfassen den Spann der generischen Nullprodukte, aber die gemischte Spur aus §1 benutzt die einzelnen vollständigen Termtensoren. Es wurde keine Brücke bewiesen, die aus den Restprofilen ein Paar von kontrahierten Idempotenten mit gleicher Kompression durch komplementäre Projektoren erzwingt. Die Tatsache, dass $D=0$ ist, verhindert zudem die unmittelbare Anwendung des vollen Multiplikators. Der Beweis des Ziels bleibt hier hängen.

## 3. Körperfrage und Abbruch

**[hergeleitet]** Die universelle Untergrenzenfrage in Charakteristik 2 reduziert sich auf $\overline{\mathbb F}_2$: Die 1600 Brent-Gleichungen für Länge 32 sind Polynome über $\mathbb F_2$ in den endlich vielen Faktorvariablen. Existiert eine Lösung über irgendeinem Körper der Charakteristik 2, so ist das erzeugte Ideal in $\mathbb F_2[\text{Variablen}]$ echt (Auswertung einer Lösung). Ein maximaler Idealquotient ist nach Zariski-Lemma eine endliche algebraische Erweiterung von $\mathbb F_2$, also ein endlicher Körper $\mathbb F_{2^k}$. Die Bilder der Variablen liefern dort eine Lösung. Umgekehrt ist eine Lösung über einem solchen Körper bereits ein Gegenbeispiel zur universellen Behauptung. Insbesondere genügt ein Nichtexistenzbeweis über $\mathbb F_2$ allein nicht. Der Orbitbefund §1 gilt zwar über allen Restkörpern der Charakteristik 2, er schließt aber nur diese konkrete Orbitklasse aus.

**[offen]** Weder ein 32er-Verfahren über $\mathbb F_4$ oder größeren Körpern noch eine Existenz eines solchen Verfahrens wird behauptet. Die Gleichungen können nach den hier erhaltenen notwendigen Bedingungen weiterhin eine Lösung über einer Erweiterung besitzen. Der Beweis einer universellen gemischten Spuridentität oder der Ausschluss der zugehörigen anderen Komponenten des Lösungsraums wäre ein neuer Angriff. Nach den zwei durchgeführten Ansätzen greift die Abbruchregel. Kein dritter Ansatz, keine Rechnersuche, kein Lean-Lauf, keine Änderung eines Projektstatus.

## 4. Stellen für eine Gegenlesung

**[offen]** I. Prüfe an den Original-JSON-Daten die 1-basierte Nummerierung der Terme 2 und 5, die Konvention der Koeffizientenmatrizen und $M_2,M_5$. Ist die Kontraktion auf dem einfachen Termtensor ganzzahlig und unter allen hier beanspruchten gemeinsamen Basiswechseln simultan konjugationsäquivariant? Prüfe insbesondere die Formulierung des affinen Orbitabschlusses und die Einschränkung auf termweise Spezialisierungen. Das ist der wichtigste charakteristikempfindliche Befund.

**[offen]** II. Prüfe die längenunabhängige Anwendung von (DK), A und B, die generische Wahl von $x_0$ und $F_1$, den Blockminorbeweis $F_jN\subseteq I$ sowie die Änderung von Yangs Budget auf $l+6$. Kein Gleichheitsargument von Länge 31 darf stillschweigend mitgenommen werden.

**[offen]** III. Prüfe (D32) besonders für $l=5$: Identifikation von $J$ mit $x_0X+kq_0$, Nichtnullheit von $Q_*$, konstante Rangbedingung auf dem Komplement der endlich vielen Linearfaktoren, Regularität und Grad 0 der eindeutigen Lösung $w(v)$ sowie Fortsetzung über die fehlenden Punkte. Prüfe dann, dass der zweite Kernvektor tatsächlich außerhalb $EX$ liegt und dass der gemeinsame Kern unter Skalarerweiterung keine zusätzliche Dimension erhält.

**[offen]** IV. Prüfe §2.4: Der Quotient durch $Q_*$ darf dem Koszul-Bild keinen Rang nehmen, da Multiplikation auf $V\otimes kQ_*$ injektiv ist. Bei $l=7$ prüfe die zweidimensionale zusätzliche Projektion. Prüfe anschließend die reine Ganzzahlentabelle in §2.5. Sie enthält nur notwendige Bedingungen und keine behaupteten echten Profile.

## 5. Quellen am fixierten Lesestand

**[übernommen (Repository)]** Alle nachstehenden Links beziehen sich auf `9933ab9c6e3185c20d0c4bf95b4490e94facb4a9`. Der Dateibestand wurde beim Merge erneut abgeglichen. Der JSON-Blob lautet `bc4a5037201db91b16ae227b8a7b0696e835fd38`.

- **Auftrag:** [erkundung/n2n/auftrag-chatgpt-425-char2.md](https://github.com/Justus42/matmul-rank-n2m/blob/9933ab9c6e3185c20d0c4bf95b4490e94facb4a9/erkundung/n2n/auftrag-chatgpt-425-char2.md).
- **Beweisfassung:** [erkundung/chatgpt-425-geschlossene-beweisfassung.md](https://github.com/Justus42/matmul-rank-n2m/blob/9933ab9c6e3185c20d0c4bf95b4490e94facb4a9/erkundung/chatgpt-425-geschlossene-beweisfassung.md), §§2–7, insbesondere (1), (S), (R), (QS), (DK), Z/A/B/C. Yangs Rangbudget wird über diese Quelle übernommen.
- **Obergrenzenbericht:** [erkundung/n2n/lean/paket-425-obergrenze/bericht.md](https://github.com/Justus42/matmul-rank-n2m/blob/9933ab9c6e3185c20d0c4bf95b4490e94facb4a9/erkundung/n2n/lean/paket-425-obergrenze/bericht.md), insbesondere §§2–4,7.
- **JSON:** [erkundung/n2n/lean/paket-425-obergrenze/scheme-2x4x5-r32.json](https://github.com/Justus42/matmul-rank-n2m/blob/9933ab9c6e3185c20d0c4bf95b4490e94facb4a9/erkundung/n2n/lean/paket-425-obergrenze/scheme-2x4x5-r32.json). Quelle der Daten: Google DeepMind, AlphaEvolve, Copyright 2025 Google DeepMind Technologies Limited; `alphaevolve_results`, Commit `4226acbf237ff9ad10ba7673a2af127a2d8a5971`, `mathematical_results.ipynb`, `decomposition_245`; Apache-2.0 (Software) bzw. CC-BY-4.0 (übrige Materialien) laut Quellenmetadaten. Hier wurden lediglich zwei Terme zur Analyse wiedergegeben und Invarianten berechnet.
- **Prüfbericht:** [erkundung/claude-425-pruefung/bericht.md](https://github.com/Justus42/matmul-rank-n2m/blob/9933ab9c6e3185c20d0c4bf95b4490e94facb4a9/erkundung/claude-425-pruefung/bericht.md), §§3a–3b (Nenner, 28 nichtintegrale Terme, Profil-Stichprobe).

**[offen]** Gesamtstatus: ein konkretes Orbit-Hindernis und eine charakteristikunabhängige Profilreduktion, beide zur Gegenlesung; die universelle Schranke 33 in Charakteristik 2 bleibt offen.
