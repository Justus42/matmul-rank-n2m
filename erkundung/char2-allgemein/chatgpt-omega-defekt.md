Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Dritte Antwort von ChatGPT im Fenster der Kernungleichung (Datei mit Formeln), von Justus übergeben.

# Folgeuntersuchung: Ω-Quotient bei positivem Defekt

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`. Zu Beginn der Sitzung lag main bei `66810086f0abeb575e9fab51e2c7b817c0e8e4c1`; beim ersten Zugriff war `messung-p-delta.md` noch nicht vorhanden. Für die Schlussfassung wurde der neuere Stand [`e1e8e256a40ee97e2a7a183465990af8674f8b39`](https://github.com/Justus42/matmul-rank-n2m/commit/e1e8e256a40ee97e2a7a183465990af8674f8b39) herangezogen, der die Messung enthält. Die fünf zentralen Lean-Dateien wurden dort erneut abgerufen. Die Quellen der bisherigen Herleitungen sind meine Dateien `chatgpt-char2-kernungleichung.md` und `chatgpt-char2-p-lambda.md`. Neu gelesen: die erlaubte Messdatei, die Definitionen und die Abhängigkeiten des Beweises von `zero_d_omega_le_Kpp`, einschließlich der unten zitierten Projektions- und Brent-Hilfssätze. Die zusätzlichen Definitions-/Beweisdateien sind `lean/YangBounds/{K327Defs,FamDefs,FamFrame,Fam3K1,Fam3K2,Fam3Kpp,FamBrent,R328Fasern}.lean`, `erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean`, `…/paket-1/SlopeBrentFixed.lean` und `erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean` (Dimensionsdefinitionen und -identitäten). Keine Repo-Änderung, kein Lean-Lauf, keine numerische Messung; die Rechnungen und das neue Gegenbeispiel sind vollständig symbolisch.

**hergeleitet (Prosa)** — Hauptergebnis: Im festen skalierten Brent-Rahmen gilt über jedem Körper, sogar ohne FE und ohne eine bewegte Familie,

\[
\boxed{q_\Omega=\dim P(F^\Omega)\le g+d\le x.}
\tag{1}
\]

**hergeleitet (Prosa)** — Im bewegten Rahmen folgt damit insbesondere p_λ≤g+d, also p_λ≤d im Teilfall g=0. Die direkte Rückfallebene aus meiner ersten Antwort erhält s≤4g+8d≤4x. Verwendet man die vollständige DIM2, erhält man 198m≤41r (Steigung 198/41). Die stärkeren Inklusionen U⊆L₀ und F^Ω⊆K″ sind dagegen im allgemeinen SC/FE-Rahmen falsch: §3 gibt eine explizite Brent-Zerlegung in Charakteristik 2, sogar in einem bewegten Rahmen über GF(4)(z), mit d=2 und U⊄L₀. Das Beispiel hat p_λ=0; es widerlegt nicht die gewünschte Schranke für p_λ oder die starke Kernungleichung.

## 0. Notation und Quellenschlüssel

**übernommen (Quelle)** — Alle Vektorprodukte sind koordinatenweise; V=F^r, W_out:V→F^{3m} ist `Wmap`, K′=ker W_out, J=span(q_k), S=J+a₁J+a₂J, C=K″=K′+a₁K′+a₂K′, P:V→V/C. a₀=1 (SC); c_i=b_i−a_i b₀, Ω={t:(c₁(t),c₂(t))≠(0,0)}, Y=Ω^c. U=K′∩F^Ω, L₀=K′∩ker(P∘mul(b₀)); g=dim K′−dim S, ρ=dim J³₀, d=dim C−dim K′−ρ. Z=Θ(J³₀), K′∩Z=0, K′+Z⊆C. Defekte und Dimensionen wie zuvor. Der Buchstabe C bezeichnet hier den Raum K″, nicht die Normierungsdiagonale einer Scherung. Für λ=(λ₁,λ₂) schreibe a=a_λ=λ₁a₁+λ₂a₂, b=b_λ=λ₁b₁+λ₂b₂, c=c_λ=b−ab₀.

**übernommen (Quelle)** — Quellenschlüssel (jeweils relative Pfade im Repo):

- KD = `lean/YangBounds/K327Defs.lean`.
- FK = `lean/YangBounds/Fam3K1.lean`.
- RF = `lean/YangBounds/R328Fasern.lean`.
- FB = `lean/YangBounds/FamBrent.lean`.
- BF = `erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean`.
- BM = `erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean`.
- Q = `erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean`.
- F52 = `erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean`.
- Ha = `erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean`.
- DIM = `erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean`.

## 1. Wo d=0 im alten Faserargument eingeht

**übernommen (Quelle)** — KD:78–83, `FiberProp`: Für verschiedene t,t′ mit aPoint(t)=aPoint(t′) gilt α_t=α_t′ oder beide Alpha-Matrizen haben Rang 1. Unter SC hat jede Alpha-Matrix Rang 1 oder 2. Deshalb liegen ganze a-Fasern in Y oder Ω, und auf einer Ω-Faser ist α konstant (RF:106–127, `fibers_YO`). Insbesondere ist b₀ auf jeder Ω-Faser konstant. FE fordert keine Invarianz eines Koeffizientenraumes unter den Faserindikatoren.

**übernommen (Quelle)** — F52:111–122, `zero_d_isAModule` und `zero_d_omega_le_Kpp`: d=0 wird ausschließlich zunächst in den Gleichheitsfall von K1 übersetzt. In FK:88–91 folgt aus Gleichheit der Dimensionen die Raumgleichheit

\[
C=K'\oplus Z.
\tag{2}
\]

**übernommen (Quelle)** — FK:61–65 und :92–100: a_i Z⊆C (alle i), ebenso a_i K′⊆C per Definition von C. Mit (2) folgt a_i C⊆C für i=1,2. Das ist `IsAModule` (KD:156–158). Genau diese Gleichheit geht bei d>0 verloren. Es gibt dann einen d-dimensionalen Komplementärraum zu K′+Z in C, dessen a_i-Multiplikate nicht als in C liegend bekannt sind.

**übernommen (Quelle)** — RF:70–102, `fas_cover`: Aus der allgemeinen Brent-Zerlegung V=C+b₀K′ und der Modulstruktur von C werden durch Multiplikation mit dem Faserindikator χ_ξ die lokalen Summen

\[
F^{T_\xi}=(C\cap F^{T_\xi})+b_0(C\cap F^{T_\xi})
\tag{3}
\]

**übernommen (Quelle)** — gewonnen. Der entscheidende Einsatz der Modulstruktur steht RF:74–77: `fiber_decomposition` gibt χ_ξ C=C∩F^{T_ξ}. In RF:96–102 wird diese Identität auf beide aus der globalen Summe stammenden Komponenten angewendet. Auf Ω ist b₀ nach FE auf T_ξ konstant; daher liegt der zweite Summand in (3) im ersten. RF:130–152, `fas_Om_eq`, liefert C∩F^{T_ξ}=F^{T_ξ}. RF:334–359 summiert diese lokalen Inklusionen und erhält F^Ω⊆C.

**hergeleitet (Prosa)** — Anschließend ist für u∈U auch b₀u∈F^Ω⊆C, also U⊆L₀ (F52:277–285; Ha:406–417). Bei d=0 gilt zusätzlich dim(S∩L₀)=d=0 (BF:175–183), also S∩U=0. Die beiden Einsätze von d=0 sind zu unterscheiden: der erste erzwingt die Modulstruktur und damit die Ω-Inklusion; der zweite lässt den Schnitt verschwinden. Der zweite Schritt besitzt bereits die exakte quantitative Verallgemeinerung dim(S∩L₀)=d. Der erste braucht bei positivem d einen anderen Weg.

**hergeleitet (Prosa)** — Für d>0 hat man immerhin für jede Richtung a den Projektionsrang dim P(aC)≤d. BF:185–205, `projected_l_dim`, benutzt dazu K′+Z als einen mindestens dim C−d dimensionalen Kernraum. Daraus folgt nicht, dass die Faserindikatoren, die als Polynome in a₁,a₂ dargestellt werden, denselben kleinen Projektionsrang besitzen. Dieser Mangel an globaler Modulinvarianz ist der alte Engpass. Der folgende Ansatz benutzt keine Faserindikatoren.

## 2. Quantitative Verallgemeinerung: q_Ω≤g+d

### 2.1 Die drei vorhandenen Eingänge

**übernommen (Quelle)** — BF:185–205 (`projected_l_dim`) und :207–239 (`projected_direction_on_J`, `projected_direction_on_S`) liefern charakteristikfrei

\[
R_a:=P(aC),\qquad \dim R_a\le d,\qquad P(cS)\subseteq R_a.
\tag{4}
\]

**hergeleitet (Prosa)** — Die letzte Inklusion ist stärker als die bloße Schranke dim P(cK′)≤g+d: Für j∈J und jedes i gilt a_i c j−a c_i j als Linearkombination von Minor-Multiplikaten (a_i b_ℓ−a_ℓ b_i)j, die in C liegen (BF:112–121, :207–225). Auch c_i j∈C (BF:138–141). Folglich P(c a_i j)=P(a c_i j)∈R_a. Summieren über S=Σ a_i J ergibt (4). Das ist wichtig, weil beide Projektionsbedingungen gemeinsam, nicht getrennt, bezahlt werden können.

**übernommen (Quelle)** — FB:51–60, `brent_groups_gen`: Für alle i=0,1,2 und k=0,…,m−1 liegen b_i p_k in K′, die Differenzen a_i p_k−b_i q_k liegen in K′, und die Klassen der b_i q_k bilden eine Basis von V/K′. Die Unabhängigkeit steht FB:56–57, die Erzeugung FB:58–60. Daher bilden auch die Klassen der a_i p_k eine Basis. Mit

\[
T=\operatorname{span}_F\{a_i p_k:0\le i\le2,\ 0\le k<m\}
\]

**hergeleitet (Prosa)** — gilt also V=K′⊕T, dim T=3m. Da S⊆K′, folgt dim(S+T)=dim S+3m und damit

\[
\dim (S+T)^\perp=g.
\tag{5}
\]

**hergeleitet (Prosa)** — Alle Orthogonalräume in diesem Text sind Annihilatoren für die nichtentartete Standardbilinearform ⟨y,v⟩=Σ_t y_t v_t auf F^r, auch in Charakteristik 2; keine positive Definitheit wird benutzt. Diagonaloperatoren sind bezüglich dieser Paarung selbstadjungiert.

### 2.2 Der eigentliche Rangschluss

**hergeleitet (Prosa)** — Wähle eine Richtung λ mit c(t)≠0 für alle t∈Ω. Sie existiert über einem unendlichen Körper, denn nur endlich viele Geraden im Richtungsraum sind ausgeschlossen (Q:808–831 und :867–892). Bei endlichem Körper kann man die linearen Daten zu einer unendlichen Körpererweiterung tensorieren; alle hier auftretenden Dimensionen, Schnitte und Ränge bleiben unverändert, ebenso die Klassifikation in Y/Ω. Für (1) ist keine konstante Richtung in z nötig: Wir arbeiten zunächst im festen Rahmen und können λ über F wählen. Für die bewegte Anwendung in §4 wählt man λ konstant nach Erweiterung des Konstantenkörpers.

**hergeleitet (Prosa)** — Setze D=C^⊥ und

\[
D_a:=\{y\in D:a y\in D\}=D\cap(aC)^\perp.
\tag{6}
\]

**hergeleitet (Prosa)** — Weil D der Dual des Quotienten V/C ist, ist D_a genau der Annihilator von R_a=P(aC) in D. Daraus folgt exakt

\[
\operatorname{codim}_D D_a=\dim P(aC)\le d.
\tag{7}
\]

**hergeleitet (Prosa)** — Behauptung: cD_a⊆(S+T)^⊥. Sei y∈D_a. Für h∈S liefert (4) ein v∈C mit c h−a v∈C. Da y∈D und a y∈D, folgt

\[
\langle c y,h\rangle=\langle y,c h\rangle
=\langle y,a v\rangle=\langle a y,v\rangle=0.
\tag{8}
\]

**hergeleitet (Prosa)** — Somit annihiliert c y den Raum S. Für jedes i=0,1,2 gilt a_i y∈(K′)^⊥, denn a_i K′⊆C und y∈D. Aus a y∈D folgt ebenso a_i a y∈(K′)^⊥. Die Brent-Zugehörigkeiten b p_k,b₀ p_k∈K′ (b ist eine Linearkombination von b₁,b₂) ergeben

\[
\begin{aligned}
\langle c y,a_i p_k\rangle
&=\langle a_i y,b p_k\rangle
 -\langle a_i a y,b_0 p_k\rangle\\
&=0-0=0.
\end{aligned}
\tag{9}
\]

**hergeleitet (Prosa)** — Das gilt für alle i,k, also c y∈T^⊥. Mit (8) und (5) folgt

\[
 cD_a\subseteq(S+T)^\perp,
 \qquad \dim cD_a\le g.
\tag{10}
\]

**hergeleitet (Prosa)** — Der Multiplikator c ist null auf Y und invertierbar auf Ω. Daher hat die Abbildung y↦cy auf jedem Unterraum denselben Rang wie die Restriktion y↦y|_Ω. Insbesondere rk(D_a→F^Ω)≤g. Erweiterung des Definitionsraumes von D_a zu D kann den Rang höchstens um codim_D D_a erhöhen. Andererseits ist die Ranggleichheit

\[
\dim P(F^\Omega)=\operatorname{rk}(D\longrightarrow F^\Omega)
\tag{11}
\]

**hergeleitet (Prosa)** — schlicht Dualität: Die Abbildung P|_{F^Ω} hat als duale Abbildung die Restriktion von C^⊥ auf die Ω-Koordinaten. Mit (7) und (10) erhalten wir

\[
\boxed{q_\Omega\le g+\dim P(aC)\le g+d.}
\tag{12}
\]

**hergeleitet (Prosa)** — Noch genauer: Im Quotienten V/C sei R_Ω=P(F^Ω). Dann

\[
\dim\big((R_\Omega+R_a)/R_a\big)
=\operatorname{rk}(D_a\to F^\Omega)\le g.
\tag{13}
\]

**hergeleitet (Prosa)** — Für g=0 folgt sogar R_Ω⊆R_a. Das ist stärker als eine reine Rangschranke. Für allgemeines g wird nur der g-dimensionale Rest außerhalb von R_a bezahlt. Die entscheidende gemeinsame Abrechnung liegt in (8): Die zuvor bezahlte Bedingung a y∈D erledigt zugleich die c-Multiplikation auf S. Man darf deshalb g+d statt g+2d schreiben. Weder FE noch eine Ableitung wird in (4)–(13) benutzt. FE wird erst für den stärkeren Null-Defekt-Satz q_Ω=0 bei beliebigem g gebraucht.

**hergeleitet (Prosa)** — Es folgen die verlangten Schranken

\[
\begin{aligned}
\dim P(b_0U)&\le q_\Omega\le g+d,\\
\dim U/(U\cap L_0)&\le g+d,\\
\dim(S\cap U)&\le d+q_\Omega\le g+2d,\\
p_\lambda&\le q_\Omega\le g+d\le x.
\end{aligned}
\tag{14}
\]

**hergeleitet (Prosa)** — Zur dritten Zeile: Der Kern der Abbildung P∘mul(b₀) auf S∩U ist S∩U∩L₀, dessen Dimension nach BF:175–183 höchstens d ist. Das Bild liegt in R_Ω. Die vierte Zeile braucht nur W_λ⊆U (BM:301–311 und `directional_d2` BF:413–417), also b₀W_λ⊆F^Ω. Der erste Fehler muss dafür nicht analysiert werden. DIM:56–58, :65–79, :93–96 geben g+2d≤x. Insbesondere C=1, B=0 in der vom Auftrag verlangten Form (hier C wieder als numerische Konstante verstanden).

**offen** — Eine allgemeine Verbesserung auf q_Ω≤d oder p_λ≤d ohne g=0 folgt nicht aus dieser Herleitung. Es ist möglich, dass zusätzliche Brent-Struktur den Rest in (13) weiter einschränkt. Das ist hier nicht entschieden. Für den Transportquotienten aus meiner zweiten Antwort folgt hingegen sofort q_λ^tr≤p_λ≤g+d, unabhängig davon, ob der Transportoperator stabil ist.

### 2.3 Vorschlag für die formale Umsetzung (nur mathematischer Kopf)

**hergeleitet (Prosa)** — Ein neuer Satz im festen Rahmen könnte `omega_projection_bound` heißen und unter `Scaled M` die Aussage `(finrank K ((KOn (Om M)).map (P M)) : ℤ) ≤ g M + d M` tragen (die genaue Lean-Schreibweise des Quotientenmaps ist zu prüfen). Kein `Moves`, kein `FiberProp`, kein `hTwo` im mathematischen Kopf. Man kann den Hilfssatz zunächst mit einer Richtung l und Nichtverschwindensannahme auf Ω formulieren und danach die Richtungswahl über eine unendliche Körpererweiterung erledigen. In den bereits bewegten Anwendungen ist RatFunc ohnehin unendlich. Benötigt werden die in (4) genannten Sätze, die Erzeugung/Unabhängigkeit der Brent-Klassen aus FB:51–60, Annihilator-Dualität und Rang-Nullität. Keine neue Hasse-Identität erforderlich. Es wurde kein Lean-Code erstellt oder ausgeführt.

## 3. Gegenbeispiel zu U⊆L₀ und F^Ω⊆K″ mit FE

### 3.1 Vollständig spezifizierte konstante Zerlegung

**hergeleitet (Prosa)** — Das Beispiel verwendet GF(4)=F₂[ω]/(ω²+ω+1). Beginne bei m=1 mit drei linear unabhängigen Spalten A^(0)=(1,0,0)^T, A^(1)=(1,1,0)^T, A^(2)=(1,0,1)^T. Seien G_i die dazu dualen Ausgabespalten, d.h. (A^(j))^T G_i=δ_ji. Explizit G₀=(1,1,1)^T, G₁=(0,1,0)^T, G₂=(0,0,1)^T. Eine Alpha-Form wird durch ihre beiden Spalten (A,B) notiert, Beta durch (p,q) für m=1, Gamma durch eine Ausgabespalte. Für jedes i gehören zunächst genau zwei Terme zur Zerlegung:

| Term | Alpha-Spalte A | Alpha-Spalte B | Beta (p,q) | Gamma |
|---|---|---|---|---|
| i,0 | A^(i) | 0 | (1,1) | G_i |
| i,1 | A^(i) | A^(i) | (0,1) | G_i |

**hergeleitet (Prosa)** — Für eine Eingabematrix mit Spalten X₀,X₁ und Betavektor (y₀,y₁) addieren sich die beiden Beiträge pro i zu G_i((A^(i))^T X₀ y₀+(A^(i))^T X₁ y₁), denn der doppelte Kreuzterm verschwindet in Charakteristik 2. Summation über die dualen Basen ergibt X₀y₀+X₁y₁. Die sechs Terme bilden somit ein tatsächliches Verfahren für ⟨3,2,1⟩. Alle haben Alpha-Rang 1 und SC.

**hergeleitet (Prosa)** — Füge für jedes ungeordnete Paar ij aus {01,02,12} zwei identische Terme hinzu (sechs weitere Terme, jedes Paar hebt sich auf). Setze

\[
f_0(z)=1,\qquad f_1(z)=\omega+z,\qquad f_2(z)=\omega^2+z,
\quad D_{ij}=f_i(0)+f_j(0)\ne0.
\tag{15}
\]

**hergeleitet (Prosa)** — Die konstanten Alpha-Spalten und die übrigen Daten eines solchen doppelten Terms lauten

\[
\begin{aligned}
A_{ij}&=\frac{f_j(0) A^{(i)}+f_i(0) A^{(j)}}{D_{ij}},\\
B_{ij}&=\frac{f'_j A^{(i)}+f'_i A^{(j)}}{D_{ij}},\\
\beta_{ij}&=(1,0),\qquad \gamma_{ij}=G_i+G_j.
\end{aligned}
\tag{16}
\]

**hergeleitet (Prosa)** — Hier sind f′₀=0 und f′₁=f′₂=1 konstante Koeffizienten, keine numerische Ableitung. Explizit, zur direkten Eingabe in ein Programm:

| ij | A_ij | B_ij | Beta | Gamma | Multiplizität |
|---|---|---|---|---|---|---|
| 01 | (1,ω,0) | (ω,0,0) | (1,0) | G₀+G₁ | 2 |
| 02 | (1,0,ω²) | (ω²,0,0) | (1,0) | G₀+G₂ | 2 |
| 12 | (1,ω²,ω) | (0,1,1) | (1,0) | G₁+G₂ | 2 |

**hergeleitet (Prosa)** — Zur Kontrolle der Tabelle: D₀₁=ω², D₀₂=ω, D₁₂=1; ω^{-1}=ω² und (ω²)^{-1}=ω. Die Alpha-Spalten in jedem der drei Zeilenpaare sind unabhängig, wie an den sichtbaren Koordinaten zu erkennen ist. Alle Beta- und Gamma-Formen sind ungleich null, auch alle Alpha-Formen. Weil die sechs neuen Beiträge sich paarweise aufheben, bleibt die vollständige Tensoridentität unverändert. Damit liegt ein SC-Verfahren der Länge r=12 über GF(4) vor. Kein bloßes Unterraummodell.

### 3.2 Bewegter Rahmen und FE

**hergeleitet (Prosa)** — Um auch den in der Messung verwendeten Typ eines bewegten Rahmens zu erfassen, arbeite jetzt über F=GF(4)(z). Schere jeden Term wie zuvor: A+zB, Beta (p,q−zp), normiere Alpha durch C_t=A₀+zB₀ und multipliziere Gamma mit C_t. (Die C_t sind Skalare, nicht der Raum C=K″.) Dies ist der inverse interne Basiswechsel der beiden Faktoren und erhält die Tensoridentität. Bei den Rang-1-Termen sind C_t=1 bzw. 1+z und die a-Punkte bleiben die drei Ecken A^(i) mit erster Koordinate 1. Bei den Rang-2-Termen sind

\[
C_{ij}=\frac{f_i+f_j}{D_{ij}}\ne0,
\qquad
\mathbf a_{ij}:=(1,a_1,a_2)^T
=\frac{f_j A^{(i)}+f_i A^{(j)}}{f_i+f_j},
\qquad
b_{0,ij}=\frac{f'_i+f'_j}{f_i+f_j}.
\tag{17}
\]

**hergeleitet (Prosa)** — Die drei Punkte a_ij liegen jeweils auf einer anderen Kante des Dreiecks der drei unabhängigen A^(i), außerhalb der Ecken. Ihre baryzentrischen Gewichte f_i/(f_i+f_j), f_j/(f_i+f_j) sind beide ungleich null. Daher sind alle drei Ω-Fasern verschieden und von den Y-Fasern verschieden. Die jeweiligen beiden Rang-2-Terme sind identisch; auf den Y-Fasern haben beide Terme Rang 1. Damit gilt FE über F exakt, nicht nur bei Spezialisierung an einem Parameterwert. SC gilt ebenso. Für das konstante Verfahren bei z=0 gilt dieselbe Faserprüfung.

### 3.3 Dualer Zeuge außerhalb von K″

**hergeleitet (Prosa)** — Definiere drei lineare Funktionale ℓ_j auf dem dreidimensionalen Ausgaberaum durch ihre Werte auf der Basis G_i:

\[
\ell_0(G_i)=1/f_i,\qquad
\ell_j(G_i)=A_j^{(i)}/f_i\quad(j=1,2).
\tag{18}
\]

**hergeleitet (Prosa)** — Definiere y=W_out^*ℓ₀, also y_t=C_tℓ₀(γ_t). Für k=1,2 gilt a_k y=W_out^*ℓ_k: auf den Rang-1-Termen ist dies unmittelbar (18); auf einem ij-Term ist

\[
\frac{\ell_k(G_i+G_j)}{\ell_0(G_i+G_j)}
=\frac{A_k^{(i)}f_j+A_k^{(j)}f_i}{f_i+f_j}
\tag{19}
\]

**hergeleitet (Prosa)** — Dieser Quotient ist gerade die k-te Komponente von a_ij aus (17). Der Nenner ist ungleich null. Weil y,a₁y,a₂y∈(K′)^⊥, annihiliert y den Raum C=K′+a₁K′+a₂K′. Auf jedem Ω-Term ist y_t=C_ij(1/f_i+1/f_j)≠0. Insbesondere ist P(F^Ω)≠0 und F^Ω⊄K″.

**hergeleitet (Prosa)** — Wähle nun u∈V, getragen auf genau einem der beiden Terme jeder Ω-Faser 01,02,12, mit Koeffizient 1/C_ij auf den drei ausgewählten Termen und 0 sonst. Dann

\[
W_{out}u=(G_0+G_1)+(G_0+G_2)+(G_1+G_2)=0.
\tag{20}
\]

**hergeleitet (Prosa)** — Also u∈U. Aber mit (17), (18) und f′=(0,1,1) folgt

\[
\begin{aligned}
\langle y,b_0u\rangle
&=\sum_{ij}\frac{f'_i+f'_j}{f_i+f_j}
                 \left(\frac1{f_i}+\frac1{f_j}\right)\\
&=\frac1{f_0f_1}+\frac1{f_0f_2}+0\\
&=\frac{f_1+f_2}{f_0f_1f_2}
=\frac1{f_1f_2}\ne0.
\end{aligned}
\tag{21}
\]

**hergeleitet (Prosa)** — Somit b₀u∉C, u∉L₀, und U⊄L₀. (20) ist eine über drei verschiedene Ω-Fasern laufende Gamma-Abhängigkeit, (21) die Zerstörung dieser Abhängigkeit durch den unterschiedlichen Faserwert von b₀, nach Projektion auf K″. Das ist die konkrete Struktur, die in den Messdaten offenbar nicht aufgetreten ist. FE verbietet diese Gamma-Abhängigkeit über verschiedene Fasern nicht.

### 3.4 Exakte Defekte und Grenzen des Beispiels

**hergeleitet (Prosa)** — Die folgenden Dimensionen sind symbolisch ermittelt; kein Computerlauf wird behauptet. W_out ist surjektiv (die Rang-1-Terme enthalten die drei Basisrichtungen G_i mit von null verschiedenen Skalaren). Daher dim K′=12−3=9. Um C^⊥ genau zu bestimmen, schreibe ein beliebiges Element als W_out^*L mit L(G_i)=h_i. Die Bedingungen a_k W_out^*L∈im W_out^* erzwingen an den Y-Termen die Werte A_k^(i)h_i der zugehörigen Funktionale auf G_i. An der Ω-Faser ij erhält man die Vektorgleichung

\[
\frac{f_jA^{(i)}+f_iA^{(j)}}{f_i+f_j}(h_i+h_j)
=A^{(i)}h_i+A^{(j)}h_j.
\tag{22}
\]

**hergeleitet (Prosa)** — Da A^(i), A^(j) unabhängig sind und f_i+f_j≠0, ist (22) äquivalent zu f_i h_i=f_j h_j. Alle drei Paare ergeben einen eindimensionalen Lösungsraum, erzeugt von h_i=1/f_i. Somit dim C^⊥=1, dim C=11 und wegen des nichtverschwindenden Ω-Anteils des Zeugen q_Ω=1 exakt. Die Projektion P(b₀U) hat nach (21) ebenfalls Rang 1.

**hergeleitet (Prosa)** — J ist eindimensional, erzeugt vom q-zp-Vektor. Die drei Vektoren q_z,a₁q_z,a₂q_z sind unabhängig: Restriktion auf je den zweiten Rang-1-Term einer jeden Ecke (dort q_z=1) ergibt die invertierbare Matrix der drei a-Punkte. Somit dim S=3 und ρ=3m−dim S=0. Daraus g=dim K′−dim S=6 und d=dim C−dim K′−ρ=2. Ferner x=5r−24m=36. Auf Ω spannt Gamma einen zweidimensionalen Raum (die drei Paar-Summen, mit genau einer Relation), also dim U=6−2=4. Die Restriktion S→F^Y ist injektiv nach demselben Dreierminor; daher S∩U=0. Aus dieser letzten Eigenschaft folgen p_Ω=0 und W_λ=0 im bewegten Rahmen nach der Hasse-Inklusion, also p_λ=0. Auch unmittelbar ist H_λ=0 für jede nichtverschwindende Richtung, da J eindimensional ist und die drei a-Punkte auf Y keine gemeinsame Richtungskonstante besitzen.

**hergeleitet (Prosa)** — Für m≥3 kann man dieses Verfahren spaltenweise direkt summieren, entweder mit weiteren naiven Spalten oder mit weiteren Kopien des gleichen Zwölftermverfahrens. Der linke Input X bleibt gemeinsam; die Beta- und Gamma-Koordinaten sitzen je in der entsprechenden Ausgabespalte. K′, K″, J, S, U und die Quotienten zerfallen nach den Spaltenblöcken, FE bleibt gültig (wiederholte Ω-Formen sind genau gleich). Für N Kopien des Zwölftermverfahrens ergibt sich m=N, r=12N, g=6N, d=2N, x=36N, q_Ω=N, dim P(b₀U)=N. Damit ist sogar eine absolute, von x unabhängige Konstante für q_Ω oder dim P(b₀U) unmöglich im allgemeinen SC/FE-Rahmen. Die lineare Schranke (12) bleibt gültig. Diese Beispiele sind redundant und weit von kurzen Verfahren entfernt; sie sagen nichts gegen eine mögliche stärkere Aussage unter Irredundanz oder kleiner Länge. Insbesondere liefern sie keine positive Messung p_λ>0 oder p_Ω>0.

**hergeleitet (Prosa)** — Konkreter Rechnerauftrag: Verwende die zwölf oben angegebenen Tripel (GF(4) mit Modulus T²+T+1), führe die Scherung über GF(4)(z) aus, bilde W_out als 3×12-Matrix der skalierten Gamma-Spalten und K′ als ihren Kern, dann K″ als Spaltenraum [K′|diag(a₁)K′|diag(a₂)K′]. Prüfe alle Brent-Gleichungen und FE, und berechne q_Ω=rank[K″|I_Ω]−dim K″, U als Kern der auf Ω beschränkten W_out-Matrix mit Nullfortsetzung, sowie rank[K″|diag(b₀)U]−dim K″. Die aus der symbolischen Herleitung erwarteten Ränge sind (dim K′,dim K″,dim S,dim U,q_Ω,dim P(b₀U))=(9,11,3,4,1,1). Der Zeuge (20)–(21) erlaubt einen zusätzlichen Test ohne Raumränge. Die Tabelle enthält alle Eingabedaten; kein numerischer Lauf wurde durchgeführt.

## 4. Konsequenzen für die früheren Aufgaben

### 4.1 Der direkte W2-freie Weg

**übernommen (Quelle)** — Aus BM:247–253, Ha:376–387 folgt W_λ⊆S∩U, wenn W_λ=w_λ(ker u_λ). Schreibe ε=rank u_λ und σ=dim W_λ. BM:256–274 liefert ε≤g+2d; BM:409–439 liefert rank(u_λ,w_λ)=ε+σ. Die Hasse-Inklusion gilt charakteristikfrei. Aus (14) folgt jetzt unbedingt σ≤g+2d. Die Richtungswahl muss hier konstant sein, damit die bewegten Argumente anwendbar sind. Falls der Konstantenkörper endlich ist, erweitere ihn zunächst; die Defekte bleiben unter dieser Erweiterung erhalten.

**hergeleitet (Prosa)** — Zur Erinnerung und unabhängigen Kontrolle des direkten s-Schrittes: Für h∈V₀ liegen h und a h in H⊆H_λ. Schreibe ϱ(h)=π(h)+b₀h. BF:281–289 und :413–424 (vgl. Q:197–201 und :458–461) liefern u(h)=ϱ(ah)−aϱ(h)+ch und w(h)=b₀u(h)−cϱ(h). Einsetzen an h und ah ergibt die Identität

\[
c^2h=(c+ab_0)u(h)-b_0u(ah)+w(ah)-aw(h).
\tag{23}
\]

**hergeleitet (Prosa)** — c²-Multiplikation ist auf H injektiv: c²h=0 ⇒ h|_Ω=0 ⇒ c₁h=0, und `c_comb_injective` F52:299–320 mit den Eingaben (h,0) erzwingt h=0. Deshalb ist h↦((u(h),w(h)),(u(ah),w(ah))) auf V₀ injektiv. Beide Komponenten liegen im selben Paarbild, also

\[
\boxed{s\le2(\epsilon+\sigma)\le4g+8d\le4x.}
\tag{24}
\]

**hergeleitet (Prosa)** — Dieser Schluss setzt keinen Wert von 2, keine Kontrolle des quadratischen Kerns und auch keine FE-Anwendung voraus. Im vorherigen Auftrag war p_λ≤g+d die hinreichende, noch offene Bedingung für genau diese Schranke; (12)–(14) schließen sie nun. Die zuvor untersuchte Transportstabilität q_λ^tr=0 muss dafür nicht hergeleitet werden.

### 4.2 Rangsteigung mit vollständiger DIM2

**übernommen (Quelle)** — DIM:55–58 und :64–96 geben

\[
x=v+g+2d+2e+h^*,\qquad
5s=3m-8x+10g+15d+15e+5h^*,
\tag{25}
\]

**übernommen (Quelle)** — mit v,g,d,e,h*≥0. Insbesondere g+2d≤x. Mit der groben Folge 3m≤8x+5s erhält man aus (24) 3m≤28x und damit 135m≤28r, die in der Vorarbeit bedingte Steigung. Die vollständige DIM2 ergibt aber mehr:

\[
\begin{aligned}
3m&=5s+8x-10g-15d-15e-5h^*\\
&\le8x+10g+25d-15e-5h^*\\
&\le8x+\frac{25}{2}(g+2d)\\
&\le\frac{41}{2}x.
\end{aligned}
\tag{26}
\]

**hergeleitet (Prosa)** — Somit 6m≤41x=41(5r−24m), also

\[
\boxed{198m\le41r.}
\tag{27}
\]

**hergeleitet (Prosa)** — Die Steigung 198/41=24/5+6/205≈4,829268 ist strikt größer als 24/5. Der Rangübergang in Prosa: Ein beliebiges Verfahren ohne Null-Alpha-Formen kann nach Erweiterung zu einem unendlichen Körper in einen skalierten Rahmen gebracht werden (`FamFrame.lean`:52–58); die Scherung und Normierung über dem rationalen Funktionenkörper erhält die Tensoridentität. Für ein Verfahren minimaler Länge sind Null-Alpha-Formen ausgeschlossen, da man sie sonst streichen könnte. Jede solche Erweiterung transportiert ein ursprüngliches Verfahren unverändert in seiner Länge; eine untere Schranke für den erweiterten Rahmen gilt deshalb auch für die ursprüngliche Länge. (27) hat so den mathematischen Gehalt 198m≤41 R_K(⟨3,2,m⟩) für alle Körper. Diese neue Kette ist nicht in Lean gebaut oder unabhängig geprüft; sie wird hier ausschließlich als Herleitung in Prosa angegeben. Die vorhandene Rahmen- und Rangbrücke kann für die Umsetzung wiederverwendet werden.

**hergeleitet (Prosa)** — Ohne Aufzählung erhält man auch einen konkreten, nicht optimalen sicheren Schwellenwert für „eins über Yang“: Sobald 198m/41−(24m+2)/5≥1, liegt die ganzzahlige neue Schranke mindestens um eins über der aufgerundeten Yang-Schranke. Die Differenz ist (6m−82)/205; für m≥48 gilt 6m−82≥205. Der exakte kleinste Schwellenwert wird hier nicht bestimmt. Für den kritischen Fall m=20,r=97 liefert (27) keinen Widerspruch; die stärkere Kernungleichung ist weiterhin erforderlich, wenn man gerade dieses Ziel über diesen Weg erreichen will.

**hergeleitet (Prosa)** — Eine weitere Folgerung für δ_T aus der zweiten Vorarbeit: Dort wurde δ_T≤2v+b_E hergeleitet. Mit b_E≤ε+σ (Q:496–513 und Paar-Rang) gilt nun δ_T≤2v+2g+4d≤2x. Das ist linear, keine absolute Konstante drei. Die Hauptschranke (27) benötigt dieses Diagonalkernresultat überhaupt nicht. Insbesondere sind für (27) weder die frühere Dreieckszeugen-Konstruktion noch deren Restkern Voraussetzung.

**offen** — Die ursprüngliche stärkere Ungleichung 5s≤12g+24d+h*+3 ist nicht erreicht. Aus (12) folgt im Profil g=0,d=1 nur p_λ≤1, σ≤2, ε≤2 und s≤8. Das Restprofil (v,g,d,e,h*,n,s)=(3,0,1,0,0,10,7) bei m=20,r=97 wird dadurch nicht ausgeschlossen. Ebenso ist die Steigung 606/125 hier nicht erreicht. Eine weitere Verbesserung müsste die gemeinsame Abrechnung von ε,σ und dem Restkern δ_T verschärfen, statt lediglich q_Ω=O(x) zu suchen.

## 5. Einordnung der vorhandenen Messung

**übernommen (Quelle)** — `erkundung/char2-allgemein/messung-p-delta.md`, Kurzfassung und §§2,5–7: Die Messung berichtet U⊆L₀ für alle untersuchten Datensätze mit d≥1, auch bei nichttrivialem S∩U. Die Ränge wurden bei festen zufälligen z-Werten über endlichen Körpern gemessen (FE als Polynomidentität), nicht über dem rationalen Funktionenkörper. Die Daten haben über GF(2¹⁶) s=0 und überall K₂=0; sie decken nicht die kritischen Restprofile ab. Ich habe die Skripte und Rohdaten nicht erneut gelesen oder ausgeführt. Die in der Messung benannte Größe p_Ω=dim P(b₀(S∩U)) ist nicht dasselbe wie q_Ω=dim P(F^Ω).

**hergeleitet (Prosa)** — Die Messbeobachtung U⊆L₀ ist keine Konsequenz von FE allein, selbst bei redundanten Verfahren: Das Gegenbeispiel in §3 ist ebenfalls durch Addition von Paaren gewonnen, benutzt jedoch drei unterschiedliche Ω-Fasern mit einer gezielten Gamma-Abhängigkeit zwischen ihnen. Es zeigt, dass die konkrete Redundanzstruktur relevant ist. Im Beispiel ist p_Ω=0 trotz U⊄L₀; deshalb könnte eine kleinere Klasse von Inklusionen für S∩U oder W_λ durchaus noch gelten. Das ist ein sinnvoller nächster Test für die Messung. Für die asymptotische Rückfallebene ist er nach (12) nicht mehr notwendig.

## Bilanz

| Frage | Ergebnis | Offene Stelle |
|---|---|---|
| (1) Einsatz d=0 | **hergeleitet (Prosa):** Gleichheit K″=K′⊕Z in FK:88–91; dadurch Modulstruktur und Faserprojektion in RF:74–77 und :96–102. | **offen:** Verallgemeinerte exakte Modulinvarianz bei positivem d ist nicht gegeben. |
| (2) Quantitative Kontrolle | **hergeleitet (Prosa):** q_Ω≤g+dim P(a_λK″)≤g+d≤x, ohne FE und ohne Charakteristikannahme; p_λ≤g+d. | **offen:** q_Ω≤d oder p_λ≤d für beliebiges g>0. |
| (2) Starke Inklusionen | **hergeleitet (Prosa):** U⊆L₀ und F^Ω⊆K″ scheitern unter SC/FE im Beispiel m=1,r=12,d=2,g=6 über GF(4)(z). | **offen:** Zusätzliche Hypothesen wie Irredundanz oder kurze Länge; S∩U⊆L₀ und p_λ=0 nicht widerlegt. |
| (3) Verletzende Struktur | **hergeleitet (Prosa):** Drei Ω-Fasern mit γ-Abhängigkeit (20), die die gewichtete Projektion (21) nicht überlebt; vollständige Tripel und erwartete Ränge angegeben. | **offen:** Rechnerische Reproduktion und Suche im kritischen Defektprofil. |
| Rückfallebene | **hergeleitet (Prosa):** s≤4g+8d, 198m≤41r, δ_T≤2x (letzteres mit der Diagonalkernabschätzung der Vorarbeit). | **offen:** Unabhängige Gegenlesung und Lean-Umsetzung; K≤3, m=20 und 606/125 nicht erreicht. |
