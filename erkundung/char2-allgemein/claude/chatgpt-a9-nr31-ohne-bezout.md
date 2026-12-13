Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, Nr. 31 — Torusschranke durch eine univariate Elimination

**hergeleitet (Prosa)** — Ergebnis dieses Durchgangs: Es gibt ein vollständiges elementares Argument für den Kopf `torus_bound`. Nach Normierung einer projektiven Koordinate genügt ein einziges univariates Polynom vom Grad höchstens drei. Die einzige möglicherweise mehrdeutige Faser verbraucht zwei der drei Grade; sie wird durch eine Quadrik in einer Variablen kontrolliert. Weder allgemeines Bézout noch Teilerfremdheit, lokale Längen, algebraischer Abschluss, Multivariatenpolynome oder ein Rangvergleich im Grad zehn sind dafür nötig. Die Aussage gilt bereits über jedem Körper der Charakteristik 2.

## 0. Quellen und Reichweite

**übernommen (Quelle)** — Gelesener Stand: `Justus42/matmul-rank-n2m`, `main`, auf den Commit [`68934490c7e2956e7449b00e7530123a4b60cc70`](https://github.com/Justus42/matmul-rank-n2m/commit/68934490c7e2956e7449b00e7530123a4b60cc70) fixiert. Die vier Quellen unter `erkundung/char2-allgemein/claude/` wurden an diesem Commit gelesen: [codex-astra-a9-lean-bauplan.md](https://github.com/Justus42/matmul-rank-n2m/blob/68934490c7e2956e7449b00e7530123a4b60cc70/erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md#L44-L74), Zeilen 44–47, 69, 74; [3578b6e8-chatgpt-a9-wegdatei-starrheit.md](https://github.com/Justus42/matmul-rank-n2m/blob/68934490c7e2956e7449b00e7530123a4b60cc70/erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md#L42-L45), Nr. 28, 29, 31 einschließlich Ergänzung 6; [chatgpt-a9-globaler-starrheitssatz.md](https://github.com/Justus42/matmul-rank-n2m/blob/68934490c7e2956e7449b00e7530123a4b60cc70/erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md#L142-L154), §4.2; [fable-gegenlesung-a9-starrheitssatz.md](https://github.com/Justus42/matmul-rank-n2m/blob/68934490c7e2956e7449b00e7530123a4b60cc70/erkundung/char2-allgemein/claude/fable-gegenlesung-a9-starrheitssatz.md#L79-L85), 4.2d. Kein Schreibzugriff auf das Repo.

**übernommen (Quelle)** — Nr. 28 liefert mindestens fünf verschiedene defekte Normalen. Nr. 29 liefert drei Linearformen $L_i$, deren jeweiliger $x_i$-Koeffizient null ist, und Kubiken $f_i=x_i^2L_i$. An den defekten Normalen gilt $f_1=f_2=f_3\ne0$, insbesondere liegen sie im projektiven Torus. Nr. 31 behandelt den Fall linear unabhängiger $L_i$. Die regulären Normalen liegen unter den drei Koordinatenpunkten. Der bisherige Weg nutzt zwei teilerfremde Kubiken und drei lokale Beiträge von mindestens zwei. Fables Karten in 4.2d machen diese lokalen Beiträge explizit: in der Karte $x_1=1$ gleiche Linearteile, bei $e_2$ liegt $f_1+f_3$ im Quadrat des maximalen Ideals, bei $e_3$ entsprechend $f_1+f_2$.

**übernommen (Quelle)** — Das Rangziel im Bauplan nutzt homogenen Grad zehn und die Quotientendimension $66-2\cdot36+15=9$, im Konflikt mit elf unabhängigen Auswertungs- und Tangentialbedingungen (fünf Toruspunkte plus je zwei Bedingungen an den Koordinatenpunkten). Es benötigt weiterhin Teilerfremdheit. Der nachstehende Weg ersetzt diesen ganzen Schnitt- bzw. Rangteil, nicht die vorgelagerte A₉-Kette.

## 1. Teilfrage 1: vollständige Herleitung

### 1.1 Aussage und Koordinaten

**hergeleitet (Prosa)** — Sei $K$ ein beliebiger Körper mit $2=0$. Insbesondere kann $K=F'$ oder ein algebraischer Abschluss davon sein. Seien $L_1,L_2,L_3$ linear unabhängige Linearformen in drei Variablen mit den jeweils fehlenden Diagonalkoeffizienten. Setze $f_i=x_i^2L_i$. Dann hat jede endliche Menge $S$ verschiedener projektiver Punkte mit $x_1x_2x_3\ne0$ und $f_1=f_2=f_3$ höchstens drei Elemente. Die Zusatzforderung, dass der gemeinsame Wert nicht null ist, ist für die Schranke nicht nötig. Tatsächlich könnte er im unabhängigen Fall ohnehin nicht null sein: dann wären alle drei $L_i$ am nichtnulligen Vertreter null, im Widerspruch zur Invertierbarkeit ihrer Koeffizientenmatrix.

**hergeleitet (Prosa)** — Schreibe ohne weitere Koordinatentransformation

$$
L_1=a x_2+b x_3,\qquad
L_2=c x_1+d x_3,\qquad
L_3=e x_1+f x_2.
$$

**hergeleitet (Prosa)** — Die sechs Koeffizienten $a,b,c,d,e,f$ liegen in $K$; das kleine $f$ bezeichnet hier einen Skalar, nicht eine der Kubiken $f_i$. Die Koeffizientenmatrix ist $M=\left(\begin{smallmatrix}0&a&b\\c&0&d\\e&f&0\end{smallmatrix}\right)$. Ihre Zeilen sind unabhängig, also ist

$$\Delta:=\det M=ade+bcf\ne0.\tag{1}$$

**hergeleitet (Prosa)** — Dies ist die einzige benötigte Bedingung an die Koeffizienten neben der Null-Diagonale. Insbesondere werden keine einzelnen Koeffizienten ungeprüft als nichtnull angenommen. Wegen $x_2\ne0$ besitzt jeder Toruspunkt den eindeutigen normierten Vertreter $(u,1,t)$ mit $u=x_1/x_2\ne0$, $t=x_3/x_2\ne0$. Zwei normierte Vertreter sind genau dann projektiv gleich, wenn beide Koordinaten $u,t$ übereinstimmen: ein Proportionalitätsfaktor zwischen ihnen muss wegen der mittleren Koordinate 1 gleich 1 sein. Die Gleichheiten der Kubiken sind homogen und bleiben bei der Normierung erhalten.

**hergeleitet (Prosa)** — In dieser Karte lautet das vollständige Gleichungssystem

$$
u^2(a+bt)=cu+dt=t^2(eu+f).\tag{2}$$

**hergeleitet (Prosa)** — Definiere die univariaten Ausdrücke $A(T)=a+bT$, $B(T)=d+fT$, $D(T)=c+eT^2$ und $E(T)=cf+deT$. Aus der zweiten Gleichheit in (2) folgt in Charakteristik 2

$$D(t)u=tB(t).\tag{3}$$

### 1.2 Elimination ohne Division

**hergeleitet (Prosa)** — Multipliziere die erste Gleichheit in (2) mit $D(t)^2$. Auf der linken Seite steht nach (3) $A(t)t^2B(t)^2$. Auf der rechten Seite steht

$$
\begin{aligned}
D(t)^2(cu+dt)
 &=D(t)(cD(t)u+dtD(t))\\
 &=tD(t)(cB(t)+dD(t))\\
 &=t^2D(t)(cf+de t)=t^2D(t)E(t).
\end{aligned}
$$

**hergeleitet (Prosa)** — In der letzten Zeile wurde $cB(t)+dD(t)=t(cf+de t)$ verwendet, da $cd+dc=0$. Weil $t\ne0$, darf man $t^2$ kürzen. Es folgt für jeden Toruspunkt, einschließlich der Fälle $D(t)=0$:

$$H(t)=0,\qquad H(T):=A(T)B(T)^2+D(T)E(T).\tag{4}$$

**hergeleitet (Prosa)** — Aus $(d+fT)^2=d^2+f^2T^2$ erhält man die Koeffizienten von $H=h_0+h_1T+h_2T^2+h_3T^3$:

$$
\begin{aligned}
h_0&=ad^2+c^2f,\\
h_1&=bd^2+cde,\\
h_2&=af^2+cef,\\
h_3&=bf^2+de^2.
\end{aligned}\tag{5}
$$

**hergeleitet (Prosa)** — Somit ist $\deg H\le3$, sofern $H$ nicht das Nullpolynom ist. Der entscheidende Nichtnullnachweis benötigt nur zwei Fälle. Ist $d\ne0$, gilt die Identität

$$ed\,h_0+cf\,h_1=d^2(ade+bcf)=d^2\Delta.\tag{6}$$

**hergeleitet (Prosa)** — Die gemischten Terme $c^2def$ treten links zweimal auf und verschwinden. Wären $h_0=h_1=0$, so wäre $d^2\Delta=0$, im Widerspruch zu (1) und $d\ne0$. Ist dagegen $d=0$, so folgt aus (1) $bcf\ne0$, also $b\ne0$ und $f\ne0$. Dann ist $h_3=bf^2\ne0$. Damit gilt in allen Fällen $H\ne0$ und $\deg H\le3$. Dies deckt insbesondere alle zulässigen Muster verschwindender Koeffizienten ab.

### 1.3 Reguläre Fasern

**hergeleitet (Prosa)** — Ein Punkt $(u,1,t)$ heiße regulär für diese Elimination, wenn $D(t)\ne0$ (nicht zu verwechseln mit einer regulären Geraden aus Nr. 28). Für ein festes solches $t$ gibt (3) genau einen möglichen Wert $u=tB(t)/D(t)$. Die Abbildung eines regulären Toruspunkts auf $t$ ist deshalb injektiv. Aus (4) liegt ihr Bild unter den Nullstellen des nichtnulligen Polynoms $H$ vom Grad höchstens drei. Ohne singuläre Faser in $S$ folgt sofort $|S|\le3$.

**hergeleitet (Prosa)** — Der Fall $D(t)=0$, aber $B(t)\ne0$, liefert überhaupt keinen Toruspunkt: (3) ergäbe $0=tB(t)$ trotz $t\ne0$. Es ist also nur noch eine Faser mit gleichzeitig $D(t)=B(t)=0$ zu behandeln. Diese kann nicht einfach als eine einzige Lösung des kubischen Eliminationspolynoms gezählt werden.

### 1.4 Singuläre Faser: höchstens zwei Punkte, außerhalb höchstens einer

**hergeleitet (Prosa)** — Angenommen, $S$ enthalte einen Punkt $(u_0,1,t_0)$ mit $D(t_0)=0$. Dann ist $t_0\ne0$ und (3) erzwingt $B(t_0)=0$. Folglich gelten

$$c=e t_0^2,\qquad d=f t_0.\tag{7}$$

**hergeleitet (Prosa)** — Setzt man (7) in (1) ein, ergibt sich

$$\Delta=e f t_0(a+b t_0)\ne0.\tag{8}$$

**hergeleitet (Prosa)** — Insbesondere sind $e,f,A(t_0)$ nichtnullig. Daraus folgen für alle $T$ die Identitäten

$$D(T)=e(T+t_0)^2,\qquad B(T)=f(T+t_0).\tag{9}$$

**hergeleitet (Prosa)** — Weil $e\ne0$ und ein Körper keine nichtnulligen nilpotenten Elemente besitzt, ist $D(t)=0$ äquivalent zu $t=t_0$. Es gibt also genau einen möglichen singulären Parameter, unabhängig davon, ob $K$ perfekt ist. Für diesen Parameter ist die erste Gleichheit in (2) die Gleichung $Q(u)=0$ mit

$$Q(U)=A(t_0)U^2+cU+dt_0.\tag{10}$$

**hergeleitet (Prosa)** — Wegen $A(t_0)\ne0$ ist $Q$ ein nichtnulliges Polynom vom Grad genau zwei. Die Abbildung der Punkte dieser Faser auf $u$ ist injektiv, da $t=t_0$ feststeht und die mittlere Koordinate 1 ist. Daher enthält die singuläre Faser höchstens zwei verschiedene Toruspunkte. Die Bedingungen $u\ne0$ oder ein möglicherweise nichtnulliger gemeinsamer Kubikwert können diese Zahl nur verkleinern.

**hergeleitet (Prosa)** — Zugleich erhält man aus (4) und (9) die explizite Faktorisierung

$$
H(T)=(T+t_0)^2J(T),\qquad
J(T):=f^2 A(T)+e E(T).
\tag{11}
$$

**hergeleitet (Prosa)** — $J$ hat Grad höchstens eins. Es ist nichtnull: Nach (7) gilt $E(t_0)=cf+de t_0=e f t_0^2+e f t_0^2=0$. Somit ist $J(t_0)=f^2 A(t_0)\ne0$ nach (8). Für jeden regulären Punkt ist $t+t_0\ne0$; (4) und (11) liefern daher $J(t)=0$. Das nichtnullige Polynom $J$ hat höchstens eine Nullstelle, und die regulären Fasern sind nach §1.3 injektiv über $t$. Es gibt somit höchstens einen regulären Toruspunkt außerhalb der singulären Faser.

**hergeleitet (Prosa)** — Zerlege $S$ in die Punkte mit $D(t)=0$ und diejenigen mit $D(t)\ne0$. Ist die erste Teilmenge leer, folgt die Schranke drei direkt aus $H$. Ist sie nicht leer, folgt aus (10) und (11) die Schranke $2+1=3$. Das sind alle Fälle. Insbesondere sind weder die Separabilität von $H$ oder $Q$ noch die Existenz irgendwelcher zusätzlicher Wurzeln nötig. Der verwendete univariate Nullstellensatz besagt lediglich, dass ein nichtnulliges Polynom vom Grad $n$ höchstens $n$ verschiedene Wurzeln im Körper hat; er folgt durch sukzessives Abspalten der Faktoren $T-r$ an verschiedenen Wurzeln, wobei die übrigen Faktoren an jeder anderen Wurzel nichtnull sind.

### 1.5 Anschluss an Nr. 31

**hergeleitet (Prosa)** — Der Kopf `torus_bound (h : CubicData Lf) (hi : LinearIndependent F' Lf) (s : Finset ProjPoint) (hs : ∀ p ∈ s, CommonTorusZero f p) : s.card ≤ 3` benötigt nur die in Nr. 29 angegebenen Null-Diagonalen, die Unabhängigkeit und die beiden gemeinsamen Kubikgleichungen im Torus. Die Herleitung gilt daher unmittelbar über $F'$; man braucht keinen weiteren Körperwechsel für Nr. 31. Mit Nr. 28 gibt es mindestens fünf verschiedene defekte Normalen, die nach Nr. 29 in die Menge der gemeinsamen Torusnullstellen gehören. Deren Kardinalität kann nach der hier hergeleiteten Schranke nicht größer als drei sein. Das ist der gewünschte lokale Widerspruch im unabhängigen Zweig, unter den Eingängen der Nrn. 28 und 29. Der abhängige Zweig Nr. 30 bleibt unverändert.

**hergeleitet (Prosa)** — Die Rolle der früheren sechs lokalen Bedingungen an den Koordinatenpunkten wird hier durch die Gradreduktion auf drei ersetzt; die doppelte Faser in (11) ist eine rein univariate Faktorisierung und keine Aussage über projektive Schnittmultiplizitäten. Insbesondere muss Fables Teilerfremdheitsargument nicht für dieses Lean-Paket implementiert werden. Das Rangziel in Grad zehn wird nicht benötigt. Es wurde keine zusätzliche Einschränkung an die drei Linearformen eingeführt.

## 2. Teilfrage 2: Lean-Baufolge

**hergeleitet (Prosa)** — Empfohlen wird ein selbstständiges skalares Hilfsmodul vor dem Adapter zu `CubicData`. Hauptsatz des Moduls (vorgeschlagener Name, kein kompilierter Lean-Code): `torus_bound_affine`. Eingänge: `[Field K] [CharP K 2]`, `a b c d e f : K`, `hΔ : a*d*e + b*c*f ≠ 0`, `S : Finset (K × K)` und für jedes `(u,t) ∈ S` die beiden Nichtnullbedingungen und die Gleichungen (2). Ausgang: `S.card ≤ 3`. Die generische Aussage vermeidet jegliche Abhängigkeit von der Projektivraumrepräsentation. Folgende Baureihenfolge hält die algebraischen Identitäten von der endlichen Zählung getrennt.

**hergeleitet (Prosa)** — **N1 (`charTwo_scalar_rules`, lokal):** Aus `[CharP K 2]` die Identitäten $z+z=0$, $-z=z$, $(x+y)^2=x^2+y^2$ gewinnen. `ring` allein behandelt die Koeffizientenzahl 2 nicht automatisch in jeder Situation; daher $(2:K)=0$ und die Quadratidentität gezielt als Rewrite-Lemmata bereitstellen. `mul_eq_zero`, `mul_ne_zero`, `pow_ne_zero`, additive Umformung und Kürzung in einem Körper sind Standardbibliothek; `ring`, `simp` und gegebenenfalls `linear_combination` dienen nur den skalaren Identitäten.

**hergeleitet (Prosa)** — **N2 (`card_le_degree_of_injective_eval_zero`, wiederverwendbar):** Für `U : Finset α`, `g : α → K`, `P : K[X]` mit `P ≠ 0`, `Set.InjOn g ↑U` und `∀ x ∈ U, P.eval (g x) = 0` folgt `U.card ≤ P.natDegree`. Verwende `classical`; mappe injektiv nach `P.roots.toFinset`. Mitgliedschaft folgt aus `Polynomial.mem_roots`, die Kardinalität der Zielmenge ist höchstens `P.roots.card`, diese wiederum höchstens `P.natDegree`. Dieses kleine Wrapper-Lemma wird dreimal aufgerufen (H, Q, J); keine Aussage über Wurzelmultiplizitäten ist erforderlich.

**hergeleitet (Prosa)** — **N3 (`torus_elim_coeffs`, `torus_elim_nonzero`):** Definiere die vier Koeffizienten `h0` bis `h3` aus (5) und `H := C h0 + C h1 * X + C h2 * X^2 + C h3 * X^3`. Die Gradschranke folgt unmittelbar aus dieser Darstellung. Nichtnull: `by_cases hd : d = 0`; im Nullfall `h3 ≠ 0`, sonst (6) und die Koeffizientenauswertung an 0 und 1 (hier sind die Koeffizientenindizes 0 und 1 gemeint, nicht die Werte des Polynoms an diesen Stellen). Bei Annahme `H = 0` liefert `congrArg (fun P => P.coeff i)` die entsprechenden Nullkoeffizienten; explizite `simp`-Schritte für `coeff_C`, `coeff_X_pow` und Monome genügen. Für die Gradschranke ist `Polynomial.natDegree_le_iff_coeff_eq_zero` verfügbar; alternativ die üblichen Gradabschätzungen für Summe, Produkt und Potenzen benutzen. Definition in ausmultiplizierter Form ist hier einfacher als ein Nachweis über Produkte von Polynomen in Charakteristik 2.

**hergeleitet (Prosa)** — **N4 (`torus_elim_eval`, `regular_t_injective`):** Definiere A, B, D, E als skalare Funktionen. Aus den Eingängen (2) zuerst (3), dann die explizite Rechnung in §1.2. Kürze erst nach dem Nachweis `t^2 ≠ 0`. Aus (5) folgt `H.eval t = A t * (B t)^2 + D t * E t` mittels N1 und `ring`. Damit `H.eval t = 0`. Kein `field_simp` mit möglicherweise nulligem `D t`. Injektivität der zweiten Projektion auf `D t ≠ 0` kann ohne Division formuliert werden: bei gleichen t folgt aus (3) `D t * u = D t * u'`; Kürzung ergibt `u = u'`, danach Paarextensionalität.

**hergeleitet (Prosa)** — **N5 (`singular_parameter`, `singular_fiber_bound`):** Bei Existenz eines Punkts mit `D t0 = 0` extrahiere (7) durch (3), Nichtnulligkeit von t0 und N1. Substituiere (7) in `hΔ` und leite (8) ab. Die daraus folgenden `e ≠ 0`, `f ≠ 0`, `A t0 ≠ 0` explizit speichern. Zeige punktweise (9) und `D t = 0 ↔ t = t0` mit N1 und Nullprodukt. Definiere `Q := C (A t0) * X^2 + C c * X + C (d*t0)`. Der Koeffizient bei 2 ist nichtnull, die Gradschranke ist zwei. Alle singulären Punkte liegen über demselben t0 und sind Nullstellen von Q in ihrer ersten Koordinate. N2, nun mit `Prod.fst`, ergibt die Kardinalitätsschranke zwei.

**hergeleitet (Prosa)** — **N6 (`regular_bound_with_singular`):** Definiere `J := C (f^2*a + e*c*f) + C (f^2*b + d*e^2) * X`. Zeige `J.natDegree ≤ 1` und `J.eval t0 = f^2 * A t0 ≠ 0`, insbesondere `J ≠ 0`. Es reicht, (11) als skalare Identität `H.eval t = (t+t0)^2 * J.eval t` für jedes t nachzuweisen. Das vermeidet einen Nachweis von Polynomgleichheiten und die Notwendigkeit einer eigenen `CharP`-Rechenroutine auf `K[X]`. Für reguläre Punkte folgt `J.eval t = 0`; N4 liefert Injektivität, N2 die Kardinalitätsschranke eins.

**hergeleitet (Prosa)** — **N7 (`torus_bound_affine`):** Unter `classical` definiere `Ssing := S.filter (fun p => D p.2 = 0)` und `Sreg := S.filter (fun p => D p.2 ≠ 0)`. Bei leerem `Ssing` wende N2 direkt mit H und N4 auf S an. Andernfalls wähle einen Punkt aus `Ssing` und verwende N5 und N6. `Finset.card_filter_add_card_filter_not` und `omega` (oder direkte Nat-Abschätzungen) liefern die Summe höchstens drei. Der einzige wesentliche Fallentscheid betrifft die Existenz eines singulären Punkts; der Entscheid `d = 0` steckt isoliert in N3.

**hergeleitet (Prosa)** — **N8 (`torus_chart`, Adapter `torus_bound`):** Aus `CubicData` die sechs Koeffizienten ablesen, die Diagonalkoeffizienten auf null setzen und aus der Unabhängigkeit von `Lf` (1) ableiten. Auswertung an den drei Standardbasisvektoren identifiziert die Linearformen mit den Zeilen ihrer Koeffizientenmatrix. `Matrix.det_fin_three` berechnet die Determinante. Für jeden projektiven Toruspunkt den Vertreter auf mittlere Koordinate 1 normieren; Wohldefiniertheit folgt aus dem Kürzen des gemeinsamen nichtnulligen Skalars, Injektivität aus der Eindeutigkeit dieses Vertreters. Je nach `ProjPoint`-Implementierung entweder direkt den Quotienten eliminieren oder auf dem Subtyp der Punkte von s Vertreter wählen. Im zweiten Fall bildet man `s.attach` injektiv auf `K × K` ab; eine beliebige Wahl außerhalb von s ist nicht nötig. Homogenität der Kubiken transportiert die Nullstellengleichungen zu (2). N7 auf das Bild anwenden und die Kardinalität zurücktransportieren. Hier wird weder ein Projektivraumwechsel noch eine neue algebraische Erweiterung gebraucht.

**hergeleitet (Prosa)** — Falls die Det-LI-Schnittstelle für N8 unhandlich ist, lässt sich die spezielle Nichtnullbedingung auch direkt aus der Unabhängigkeit gewinnen. Bei $d\ne0$ und angenommenem $\Delta=0$ gilt für $e\ne0$ die Relation $edL_1+ebL_2+bcL_3=0$ mit nichtnulligem ersten Koeffizienten. Bei $e=0$ ist $f\ne0$ (sonst $L_3=0$); dann gilt $fdL_1+fbL_2+adL_3=0$ mit nichtnulligem ersten Koeffizienten. Bei $d=0$ wäre $bcf=0$. Ist $c=0$, ist $L_2=0$; ist $f=0$, liegen $L_2,L_3$ beide im eindimensionalen Spann von $x_1$; ist $b=0$, liegen alle drei Formen im zweidimensionalen Spann von $x_1,x_2$. Jeder dieser Fälle widerspricht der Unabhängigkeit. Diese Alternative ist lediglich ein Rückfallweg; die Standarddeterminante ist vorzuziehen.

### 2.1 Bibliotheksbestand und verbleibende Implementierungsfragen

**übernommen (Quelle)** — In der öffentlichen Mathlib4-Dokumentation am 13.12.2026 nachgesehen: [`Mathlib.Algebra.Polynomial.Roots`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Polynomial/Roots.html) enthält `Polynomial.mem_roots` (mit Nichtnullhypothese), `Polynomial.card_roots'` (natürliche Gradschranke), ferner `Polynomial.card_le_degree_of_subset_roots`. [`Mathlib.Data.Finset.Card`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Finset/Card.html) enthält `Finset.card_le_card_of_injOn`, `Finset.card_image_of_injOn`, `Multiset.toFinset_card_le` und `Finset.card_filter_add_card_filter_not`. [`Mathlib.Algebra.Polynomial.Degree.Lemmas`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Polynomial/Degree/Lemmas.html) enthält `Polynomial.natDegree_le_iff_coeff_eq_zero`. [`Mathlib.LinearAlgebra.Matrix.Determinant.Basic`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/LinearAlgebra/Matrix/Determinant/Basic.html) enthält `Matrix.det_fin_three` und `Matrix.linearIndependent_rows_of_det_ne_zero`; letzteres ist die umgekehrte Richtung der hier benötigten Implikation und darf nicht dafür eingesetzt werden.

**hergeleitet (Prosa)** — Voraussichtlich sind nur die Wrapper N1–N8 projektspezifisch neu, insbesondere die algebraischen Identitäten und die Normierung. Standardmittel: Polynomkoeffizienten und -auswertung, Gradregeln, Nullprodukt/Kürzung, endliche Mengen, lineare Unabhängigkeit und quadratische Matrizen über einem Körper. Die genaue Feld-Schnittstelle `LI → det ≠ 0` kann über die Invertierbarkeit der Koeffizientenmatrix gefunden werden (`exact?`, Suche nach Determinante und Basis), oder durch den expliziten Rückfallweg ersetzt werden. Vorgeschlagene Imports neben den Paket-M-Definitionen: `Mathlib.Algebra.Polynomial.Roots`, `Mathlib.Algebra.Polynomial.Degree.Lemmas`, `Mathlib.Data.Finset.Card`, `Mathlib.LinearAlgebra.Matrix.NonsingularInverse`, `Mathlib.Tactic`. Der skalare Kern N1–N7 benötigt keine Matriximporte; diese betreffen N8.

**offen** — Keine Lean-Datei geschrieben oder kompiliert. Die öffentlich dokumentierten API-Namen sind nicht gegen die im Repo gepinnte Mathlib-Version geprüft. Die konkreten Typen und Felder von `CubicData`, `LinForm`, `ProjPoint` und `CommonTorusZero` sind aus den in Auftrag gegebenen Bauplan-Köpfen und der Prosa übernommen, nicht aus einer kompilierten Definition verifiziert. N8 muss deshalb an die tatsächliche Paket-M-Schnittstelle angepasst werden. Die expliziten skalaren Gleichungen und die Zählung in Teilfrage 1 hängen davon nicht ab. Keine unabhängige Gegenlesung dieses Durchgangs, keine neue formale A₉-Gesamtaussage und kein Statuswechsel.
