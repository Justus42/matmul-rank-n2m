Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, VN6: Paarbedingung für die vier Pfadräume

**hergeleitet (Prosa)** — VQ2 liefert genau eine gemeinsame Gerade der Pfadräume im sechsdimensionalen Fernraum W. Modulo dieser Geraden ist jeder Pfadraum der Graph einer eindeutig bestimmten linearen Abbildung von einem festen Zweierraum in einen festen Fünferraum. Ich gebe diese Abbildungen ausdrücklich in Blockkoordinaten an. Damit reduziert sich die Paarbedingung auf zehn skalare Gleichungen, die Gleichheit aller vier Räume auf drei solche Systeme. Insbesondere lässt sich der Rang ihrer Vereinigung durch eine einzige 5×6-Differenzmatrix ausdrücken. Die Bedingungen enthalten keine unbekannten Defektpfade, keine Operatoren T,N und keine unbekannte Paarraumfortsetzung.

**offen** — Ich kann die Leerheit dieses expliziten Restortes unter VQ2 und kubischer Unisolvenz nicht herleiten. Die Reduktion ist eine exakte Charakterisierung der Raumgleichheit bei gegebenen zulässigen Blockdaten, keine Klassifikation der zulässigen Normalen allein und kein Ausschluss von VN6.

## 0. Lesestand

**übernommen (Quelle)** — `Justus42/matmul-rank-n2m`, `main`, Commit [`8b82973f11d8e16a4a20eb26abbc93b4720c0a50`](https://github.com/Justus42/matmul-rank-n2m/commit/8b82973f11d8e16a4a20eb26abbc93b4720c0a50). Gelesen: `auftrag-chatgpt-a9-vn6-pfadraeume.md` und `CLAUDE.md` ganz; unter `erkundung/char2-allgemein/claude/` `chatgpt-a9-vn6.md` und `codex-astra-a9-kernsatz-vq3.md` ganz, `chatgpt-a9-lean-bruecke.md` §§1, 2.4, 2.5 und `chatgpt-a9-wegdatei-rho3-v2.md` §2 (VN6-Zeilen). Keine gesperrte Datei geöffnet. Früherer Projektkontext war eingeblendet; die mathematischen Eingänge stammen aus der Positivliste. Die besondere Lieferanweisung (Justus legt die Datei ab) geht der allgemeinen PR-Anweisung vor. Keine Repository-Änderung, keine Endkörperrechnung, kein Lean.

## 1. Struktur und exakte Paarbedingung

**übernommen (Quelle)** — VN6, D=∅, Charakteristik 2: V ist der 17-dimensionale spurfrei-symmetrische Tensorraum mit Blockzerlegung V=⊕_P X_P, X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])⊥. Es gibt sechs reguläre L∈Λ und vier leere H∈Δ. Für jede leere H mit Normale n gilt n(P)≠0 an allen tatsächlichen Blockpunkten. Setze ν_n=n^[2], U_n=Γ²(ker n)⊗Fν_n und E_n=A_n U_n. Die gemeinsame Pfadbedingung fordert E_n=im K, rk K=3. Die blocktreue Multiplikation A_n wirkt mit n(P). Ferner V∞=ker π₀, dim V∞=8, π₀ A_n=π_n (Brücke §2.5). W=⟨w_L:L∈Λ⟩ hat Dimension 6.

**hergeleitet (Prosa)** — A_n ist invertierbar und E_n⊆V∞, da π_n auf U_n verschwindet. Daher dim E_n=3. Die vorliegende Frage betrifft zunächst die Räume E_n ohne Festlegung einer gemeinsamen geordneten Pfadbasis. Eine Raumgleichheit garantiert nicht die strengeren Pfadgleichungen von VQ3.

### 1.1 VQ1/VQ2 fixieren den Schnitt mit W exakt

**übernommen (Quelle)** — Normiere n_L fest, wähle A_L∈L mit A_{L,0}=1, δ_L=(0,n_{L,2},n_{L,1}), P_{Li}=A_L+t_{Li}δ_L (i=1,2,3) die drei tatsächlichen Markierungen. Schreibe w_L=δ_L²⊗ν_L und

\[
 G_L(n)=\prod_i n(P_{Li}),\quad Q_L(n)=n\times n_L,
 \quad D_L(n)=\prod_{M\ne L}\det(n,n_L,n_M).
\]

VQ1 lautet A_n⁻¹w_L=Q_L(n)²⊗ν_L/G_L(n). Die sechs Schnittpunkte L∩H sind verschieden (p_H=6), also D_L(n)≠0. Die gemeinsame VQ2-Bedingung lautet c_L D_L(n)=t_H G_L(n) mit c_1=1, allen c_L,t_H≠0. Setze j=Σ_L c_L w_L.

**hergeleitet (Prosa)** — Die Blockkoordinaten von w_L sind an den drei Markierungen gegeben durch

\[
 (w_L)_{P_{Li}}=\frac{P_{Li}^{2}\otimes\nu_L}{\prod_{k\ne i}(t_{Li}+t_{Lk})},
\]

sonst null. Dies folgt aus homogener Quadrikinterpolation wie in VN6 §1.1. Treffen mehrere Markierungen an einem Block zusammen, addieren sich die Beiträge im selben X_P; es gibt dort keine zusätzlichen unabhängigen Koordinaten pro Markierung. Die Blockkomponente von j ist die entsprechende Summe mit Faktoren c_L. Für jedes H sind die inversen Übertragungen von j damit sowohl blockweise als auch intrinsisch fixiert:

\[
 u_n=A_n^{-1}j=\sum_L\frac{c_L}{G_L(n)}Q_L(n)^2\otimes\nu_L
     =t_H\sum_L\frac{Q_L(n)^2\otimes\nu_L}{D_L(n)}.
\]

Die Gleichheit gilt ohne affine Normierung der Schnittpunkte und auch bei Fernschnitten. Nach der Quartikprojektion von VN6 §1.2 haben die sechs übertragenen w_L modulo U_n Rang fünf: ihre Bilder entsprechen sechs verschiedenen binären Quartikauswertungen. VQ2 stellt den nichtnulligen Kernvektor bereit. Insbesondere ist der Schnitt von A_n⁻¹W mit U_n **genau** Fu_n, nicht lediglich mindestens eindimensional. Folglich gilt für jedes der vier H:

\[
 E_n\cap W=J:=Fj,\qquad E_n+W=V_\infty.\tag{P1}
\]

Der zweite Schluss ist die Dimensionsformel 3+6−1=8. Hier wurde keine Gleichheit der E_n vorausgesetzt. Umgekehrt ist (bei den übernommenen p_H- und Blockannahmen) die gemeinsame Schnittgerade mit W in den festen w-Koordinaten genau die VQ2-Bedingung. In P1 ist die Gleichheit der Schnittgeraden noch keine Gleichheit der Pfadräume.

### 1.2 Deterministische Blockmatrix für E_n

**hergeleitet (Prosa)** — Wähle je tatsächlichem P eine Basis g_{P,a} von G_P. Nummeriere die insgesamt 17 Blockbasisspalten b_i=P_i²⊗g_i (P_i kann bei einem Zweierblock wiederholt auftreten). B sei die 18×17-Matrix dieser Spalten in den symmetrischen Tensorkoordinaten. Benutze einen festen Zeilenselektor R mit det(RB)≠0. Für jedes H wähle eine beliebige Basis a,b von ker n und bilde

\[
 T_n=(a^2,\ a\otimes b+b\otimes a,\ b^2)\otimes\nu_n,
 \quad D(n)=\operatorname{diag}_i(n(P_i)),\quad
 S_n=B D(n)(RB)^{-1}R T_n.\tag{P2}
\]

T_n ist eine 18×3-Matrix, und die Klammer (RB)⁻¹RT_n liefert ihre **eindeutigen** Blockkoordinaten: T_n liegt in V, B ist eine Basis von V. Der mittlere symmetrische Tensor ist in Charakteristik 2 nicht null. S_n spannt E_n auf. Die i-te Blockbasiskoordinate der drei Bildspalten ist n(P_i) mal die i-te Zeile von (RB)⁻¹RT_n. Die Gewichte sind damit durch die tatsächlichen Blockpunkte bestimmt; sie sind keine freien Transferskalare. Die Formel ist unabhängig vom Zeilenselektor und, als Raum, von der Wahl der Basis a,b und der Blockbasen.

Für die von Astra betrachtete Karte, auf der die 18 markierten Richtungsvektoren Rang 17 haben, darf B direkt aus 17 unabhängigen markierten Vektoren P_{Li}²⊗ν_L gewählt werden. Dann sind P2 und die nachstehenden Bedingungen ausschließlich Funktionen der Normalen und der Markierungspunkte. Die Markierungskubiken aus VQ2 geben diese Punkte bis auf die dort beschriebenen Interpolationsfreiheiten. Die Spaltenwahl ist eine Pivotkarte, keine Annahme eines stets eindeutigen Dreifachpunkts. Bei kleinerem Markierungsrang sind die restlichen tatsächlichen Blockdaten weiterhin erforderlich; ich setze ihren Rang nicht ohne Begründung gleich 17.

### 1.3 Zwei-dimensionale Graphkoordinaten: genaue Paarbedingung (P3)

**hergeleitet (Prosa)** — Ergänze (j,w₂,…,w₆) zu einer festen Basis C=(j,w₂,…,w₆,z₁,z₂) von V∞. Die ersten sechs Spalten sind eine Basis von W wegen c₁=1. Die Ergänzung z₁,z₂ kann allein aus diesen Vektoren und dem feststehenden Raum V∞ gewählt werden. Sie ist für alle H dieselbe. Benutze einen festen Zeilenselektor R∞ mit det(R∞ C)≠0. Zerlege die Koordinaten von P2 nach Zeilenblöcken:

\[
 (R_\infty C)^{-1}R_\infty S_n=
 \begin{pmatrix}a_n\\ B_n\\ C_n\end{pmatrix},
 \qquad a_n:1\times3,\ B_n:5\times3,\ C_n:2\times3.
\]

P1 impliziert rk C_n=2; außerdem B_n ker C_n=0: Eine Linearkombination von S_n mit verschwindenden letzten zwei Koordinaten gehört zu E_n∩W=J, hat also auch verschwindende mittlere fünf Koordinaten. Somit gibt es genau eine 5×2-Matrix F_n mit B_n=F_n C_n. Wähle je n zwei Spalten I_n mit nichtnulligem 2×2-Minor C_n[:,I_n]. Dann ist die Matrix explizit

\[
 F_n=B_n[:,I_n] (C_n[:,I_n])^{-1}.
\]

Es gibt keinen freien Skalar und keine unbekannte 3×3-Identifikation der H-Pfade mehr. Die Wahl der Pivotspalten ändert F_n nicht. Im gemeinsamen Quotienten V∞/J=(W/J)⊕⟨z₁,z₂⟩ ist E_n/J genau der Graph x↦F_n x, wobei x die letzten beiden Koordinaten sind. In der vollen Basis C ist E_n daher die Menge aller Koordinatentupel (s,F_n x,x) mit s∈F, x∈F².

Für n=n_H, m=n_{H′} ist die **notwendige und hinreichende Paarbedingung**

\[
 \boxed{F_n=F_m.}\tag{P3}
\]

Ausgeschrieben in zehn skalaren Bedingungen an den Normalen, Blockpunkten und den tatsächlichen Blockrichtungen (keine weiteren Pfadparameter): Setze M_n=C_n[:,I_n], N_n=B_n[:,I_n] und entsprechend für m. Dann

\[
 \boxed{N_n\operatorname{adj}(M_n)\det M_m
       =N_m\operatorname{adj}(M_m)\det M_n.}\tag{P3'}
\]

Alle Einträge sind durch P2, die VQ1/VQ2-Koordinaten von j und die gemeinsamen Pivotbasen vorgegeben. Auf jeder Pivotkarte können die festen Basisnenner beseitigt werden; die jeweiligen Nichtnullbedingungen müssen mitgeführt werden. Hierdurch erhält man Bedingungen an die ursprünglichen Geometriedaten, nicht lediglich einen Rangtest mit unbekanntem K. Ohne VQ2 bzw. P1 wäre die Reduktion auf diese zehn Gleichungen nicht gerechtfertigt.

Eine alternative direkt blockweise Schreibweise ohne den Quotienten: Für T̃_n=(RB)⁻¹RT_n wähle eine geordnete Dreierzeilenmenge I, auf der det T̃_n[I]≠0. Definiere Δ_I(n)=det T̃_n[I], und I(a→b) als Ersetzung der Zeile a∈I durch b∉I an derselben Stelle. Da H leer ist, erhält die Diagonalmultiplikation alle Zeilenpivotlagen. Paarweise Gleichheit fordert auch Δ_I(m)≠0 und für alle a,b

\[
 \frac{n(P_b)\Delta_{I(a\to b)}(n)}{n(P_a)\Delta_I(n)}
 =\frac{m(P_b)\Delta_{I(a\to b)}(m)}{m(P_a)\Delta_I(m)}.\tag{P4}
\]

Dies sind die Koeffizienten der übrigen Blockzeilen in der gemeinsamen Pivotzeilenbasis der jeweiligen Bildmatrix (Cramers Regel). Die Gleichheit dieser Koeffizienten ist äquivalent zur Raumgleichheit, einschließlich der Nullmuster. P4 zeigt ausdrücklich, wie sich n(P)/m(P) auf die ungewichteten Unterrauminvarianten auswirkt; P3' benutzt zusätzlich VQ2 und ist kleiner. Keine der beiden Formeln setzt voraus, dass H,H′ auf jeder regulären Geraden verschiedene Projektionsbilder besitzen.

## 2. Vier Räume gleichzeitig; Abbruch

**hergeleitet (Prosa)** — Für vier H nummeriere die Normalen n₁,…,n₄ und setze F_i=F_{n_i}. Die VQ2-Gleichungen liefern das eine gemeinsame J und damit dieselbe Darstellung P1–P3 für alle vier. Im Quotienten V∞/J wird die Summe der vier Graphen durch den Graphen von F₁ und die rein vertikalen Vektoren ( (F_i−F₁)x,0 ) für i=2,3,4 aufgespannt. Diese vertikalen Vektoren schneiden den ersten Graphen nur in null. Rückkehr aus dem Quotienten ergibt die exakte Formel

\[
 \dim\sum_{i=1}^{4}E_{n_i}=3+\operatorname{rk}
 [\,F_2-F_1\mid F_3-F_1\mid F_4-F_1\,].\tag{P5}
\]

Insbesondere dim(E_n∩E_m)=3−rk(F_n−F_m). Der mögliche Paarschnitt ist daher J (Rang zwei der Differenz), eine Ebene (Rang eins) oder der ganze Pfadraum (Rang null). Die Formel unterscheidet diese drei Möglichkeiten auch dann, wenn die sechs regulären Quadraträume nicht ganz V erzeugen.

**hergeleitet (Prosa)** — Expliziter Restort für die Raumgleichheit: Auf jeder zulässigen Block-/Interpolationskarte mit VQ2 sind genau die Konfigurationen zu behalten, bei denen P3' für die Paare (1,2),(1,3),(1,4) gilt (30 skalare Gleichungen, nicht als algebraisch unabhängig beansprucht). Die übrigen drei Paarbedingungen folgen daraus. Alle bereits erforderlichen offenen Bedingungen — zehn verschiedene kubisch unisolvente Normalen, p_H=6, leere H, drei tatsächliche Markierungen, zulässige G_P und Rang 17 der Blockbasis — bleiben bestehen. Auf der Vollrang-Markierungskarte enthält dieses System nur die Normalen, VQ2-Interpolationswerte und gegebenenfalls freie Kubikkoeffizienten; die Punkte werden aus der Zerlegung der Kubiken gewonnen. Keine Vollständigkeit einer bestimmten Pivotkarte wird behauptet. Die vier Bildräume haben im Restort tatsächlich dieselbe Dimension drei, nicht bloß eine gemeinsame J-Gerade. Das ist eine exakte Restbedingung für den hier verlangten Raumtest, nicht für den Gesamtrahmen A₉.

**offen** — Die verbleibende stärkere Frage ist, ob der eben beschriebene Nullort überhaupt eine zulässige Konfiguration enthält bzw. ob aus seinen Gleichungen und der Unisolvenz eine geometrische Sonderlage der Normalen folgt. VQ2 kontrolliert nur B_n ker C_n=0 (die gemeinsame J-Gerade), nicht den Wert der induzierten Abbildung F_n. Ich erhalte keine Identität, die für mindestens ein Paar rk(F_n−F_m)>0 erzwingt. Die genaue fehlende Aussage wäre: Für jede zulässige VN6-Blockkonfiguration mit VQ2 ist mindestens einer der 30 Ausdrücke in P3' ungleich null, oder eine explizit geometrisch beschriebene Ausnahmefamilie enthält sämtliche gemeinsamen Nullstellen. Ich kann diese Aussage nicht herleiten. Auf den von Astra beschriebenen Daten wären die Ränge sechs bis acht der Vereinigung nach P5 gleich Differenzrängen drei bis fünf; dies ist ausschließlich eine Plausibilitätskontrolle der Reichweite, kein eigener Test und kein Beweisbaustein.

**offen** — Abbruch hier: Schritt 1 einschließlich genauer Paarbedingung abgeschlossen, Schritt 2 als expliziter algebraischer Resttest reduziert, kein geometrischer Ausschluss oder Nachweis der Nichtleerheit. Keine Untersuchung von D≠∅, Operatorenfortsetzung, Paarrelationen, weiteren Profilen, kein Statuswechsel.
