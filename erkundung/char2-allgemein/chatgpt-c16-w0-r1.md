Außerhalb der Stufen, ungeprüft, kein Status.

# C16, Charakteristik 2, w = 0, R = 1: elementarer Ausschluss ohne Normalform

**hergeleitet (Prosa)** — Urteil zu Aufgabe 1: **erreicht**. Unter den im Auftrag genannten Rahmenbausteinen folgt der Widerspruch. Der neue Weg benötigt weder Kreuzproduktprimitivität noch ggT, weder Polynombruchkörper noch algebraischen Abschluss, weder reguläre Begleitmatrizen noch singuläre Büschelnormalformen. Er benutzt zwei lineare Syzygien als lineare Abbildungen von einem dreidimensionalen Richtungsraum nach W. Die entscheidende Zwischenfolgerung ist die Existenz einer Ebene, auf der *jedes nichtnullige Büschelglied injektiv* ist und auf der zwei Richtungen verschiedene zweidimensionale Bildräume der Syzygien besitzen. Zwei Komponentenbilder der Tripel (A12) haben dann je Dimension 3 und schneiden sich modulo dem Syzygienraum in höchstens einer Dimension. Ihr gemeinsamer Spann in H hat daher Dimension mindestens 5, gegen D_E = D_H und dim E = 4.

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, festgeschriebener Commit `aff6e5a000060b8cc51a2a8da693072abd2f10a3`. Die Lesung benutzt ausschließlich die im Auftrag genannten Dateien; die nachstehenden Werte sind Blob-SHA, keine Commit-SHA. Für die neueren Lean-Eingänge ist insbesondere der letzte Abschnitt des Berichts maßgeblich. Eine erste Abfrage über den beweglichen Ref `main` gab eine ältere Berichtsfassung zurück und fand die Wzero-Datei nicht; die erneute Abfrage mit dem aufgelösten Commit lieferte beide. Die übrigen gelesenen Prosa-Blobs stimmen mit den am festgeschriebenen Commit abgefragten Blob-SHA überein.

| Kürzel | Pfad relativ zum Repo | Blob-SHA |
|---|---|---|
| Auftrag | `erkundung/char2-allgemein/auftrag-chatgpt-c16-w0-r1.md` | `7d46e73380095597f632198bd17c7d0b2d328519` |
| L16 | `erkundung/steigung-150-31/lean/paket-16/bericht-16.md`, letzte zwei große Abschnitte | `620caf545eba9dfbce8c515005c6c96b083ff72a` |
| A | `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md`, §§0,1,3 | `c4bf348d72eb7cdf107ef88bcfe11b4bb40ed7a2` |
| G | `erkundung/char2-allgemein/gegenlesung-c16-char2-claude.md`, §§2,4,7,8 | `20bc8a38481cb553357dc94a9e350df58b603fd9` |
| Wzero | `erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzero.lean`, Schnittstellen 419–532 | `e4bef406572fd381a1ea60061d6b821c9021ee57` |
| Close | `erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoClose.lean`, Satzköpfe bei 532–622 | `3d698f7f6014ae896281d65c8fc053282c9e7b2c` |

**offen** — Keine Lean-Ausführung und kein Repo-Eingriff. Die Lean-Fahrplan-Namen unten sind Arbeitsnamen. Die Python-Kontrolle im Anhang wurde ausgeführt; sie ist ein Test der linearen Algebra über GF(2), kein vollständiger Brent-Rahmen. Die Prosa ist zur unabhängigen Gegenlesung bestimmt.

## 0. Rahmen und Reduktion

**übernommen (Quelle)** — Ein einziger bewegter Rahmen, F = RatFunc k = k(z), char F = 2. Insbesondere ist F unendlich, auch bei k endlich. Es gelten W = V₀, I = {h ∈ W : a₁h,a₂h ∈ W}, H = {h ∈ J : a₁h,a₂h ∈ J}, W ⊆ H ⊆ J, a₀ = 1, und im Zweig B = 3, w = 0, R = 1:

\[
\dim W=3,\quad \dim H=7,\quad I=0,\quad \dim E=4,
\quad D_E=D_H.
\tag{1}
\]

**übernommen (Quelle)** — D_H = {(h₀,h₁,h₂) ∈ H³ : Σ aᵢ²hᵢ = 0}, D_E = D_H ∩ E³. Das letzte Gleichheitszeichen in (1) kommt aus `c16_w0_R1_DE_eq_DH'`, nicht aus einer neuen Abrechnung. Dessen tatsächliche Schnittstelle verlangt `Moves`, `Scaled`, `(2 : F) = 0`, g = 0, d = 1, n = 7, s = 3, B = 3, dim I = 0, u = 2, q = 1, dim EE = 1. Die Zweigdaten stammen aus A §0 und `c16_B3_branch_any` bzw. `c16_B3_branch_of_good`. Die Dimension von E ist n−B. `mem_DE` liefert die Komponentenzugehörigkeiten. Es wird keine weitere Behauptung über Fehlerprojektionen benutzt.

**übernommen (Quelle)** — Nach `H_le_WP1_of_w0` und der definitorischen Inklusion WP₁ ⊆ H gilt H = WP₁. Die bereits verwendete lineare Auswertungsinjektivität (K35a, A §0, L16 Ziel 2 im vorletzten Abschnitt) besagt: Für 0 ≠ h ∈ J und eine nichtnullige homogene Linearform ℓ gilt ℓ(a)h ≠ 0. Insbesondere darf eine solche ℓ(a) auf J gekürzt werden, ohne dass ℓ(a) an jeder Koordinate ungleich null sein müsste. Weiter gilt für X ⊆ W mit dim X = 2: dim XP₁ ≥ 5 (`degree_two_growth`, in L16 letzter Abschnitt Ziel 1 genau für die Schranke dim Syz(X) ≤ 1 eingesetzt). Diese Eingänge reichen für den neuen Teil aus. Kubische Unabhängigkeit wird nur mittelbar über den bereits vorhandenen Satz `H_le_WP1_of_w0` verwendet.

**hergeleitet (Prosa)** — Schreibe

\[
\mathcal S=\ker[\operatorname{ev}:W^3\to H],\qquad
\operatorname{ev}(d_0,d_1,d_2)=\sum_i a_i d_i.
\tag{2}
\]

Wegen H = WP₁ ist ev surjektiv. Also dim S = 9−7 = 2. Wähle eine F-Basis x = (x₀,x₁,x₂), y = (y₀,y₁,y₂) von S. Der abstrakte Richtungsraum sei V_d = F³ (nicht der Umgebungsraum des Brent-Rahmens). Definiere lineare Abbildungen

\[
A,B:V_d\longrightarrow W,\qquad
A v=\sum_i v_i x_i,\quad Bv=\sum_i v_i y_i.
\tag{3}
\]

Die Bezeichnung B für die Abbildung wird nur in §§1–3 verwendet und ist nicht die Profilzahl B = 3. Es sei M_t = t₁A+t₂B für t ∈ F², D_v:F²→W mit D_v(t)=M_t v.

## 1. Aufgabe 1 — elementare Richtungsgeometrie

### 1.1. Zwei elementare Voraussetzungen des Büschels

**hergeleitet (Prosa)** — Für jedes t ≠ 0 gilt rk M_t ≥ 2. Denn die Koeffizientenspalte t₁x+t₂y ist eine nichtnullige Syzygie. Rang null ist ausgeschlossen, da x,y unabhängig sind. Bei Rang eins haben ihre drei Koeffizienten die Form λᵢh für einen nichtnulligen h ∈ W und ein nichtnulliges λ ∈ F³. Die Syzygie ergäbe (Σλᵢaᵢ)h = 0, im Widerspruch zu K35a auf W ⊆ J. Also

\[
\forall t\ne0:\quad \operatorname{rank}M_t\ge2.
\tag{4}
\]

**hergeleitet (Prosa)** — Ferner gilt im A + im B = W. Andernfalls liegen die sechs Koeffizienten in einer Ebene X ⊂ W. Beide unabhängigen Syzygien gehören dann zu Syz(X). Rang-Nullität auf X³ und dim XP₁ ≥ 5 geben dim Syz(X) ≤ 6−5 = 1. Widerspruch. Damit

\[
\operatorname{im}A+\operatorname{im}B=W.
\tag{5}
\]

Dieser Schritt ist derselbe Wachstumshebel wie in L16 `V0_le_midSet` bzw. im letzten Abschnitt Ziel 1. Keine Eigenschaft des Kreuzprodukts wird vorausgesetzt.

### 1.2. Ein identisch singuläres Büschel besitzt eine gemeinsame Kerngerade

**hergeleitet (Prosa)** — Wähle irgendeine Basis von W zur Determinantenrechnung. Angenommen det(A+T B) ist als Polynom in T identisch null. Insbesondere sind det A = det B = 0; wegen (4) haben A und B Rang genau zwei. Wir zeigen ker A = ker B. Angenommen, die beiden Kerngeraden sind verschieden. Wähle nichtnullige p ∈ ker A, q ∈ ker B und ergänze p,q zu einer Basis p,q,r von V_d. Setze

\[
u=Aq\ne0,\quad v=Bp\ne0,\quad f=Ar,\quad g=Br.
\tag{6}
\]

Dabei sind u,f unabhängig und v,g unabhängig. Dies folgt jeweils aus Rang zwei und daraus, dass p,q,r eine Basis ist.

**hergeleitet (Prosa)** — Die Spalten von A+TB bezüglich dieser Eingabebasis sind T v, u, f+Tg. Multilinearität der 3×3-Determinante ergibt (bis zum festen nichtnulligen Basisfaktor)

\[
0=T\det(v,u,f)+T^2\det(v,u,g).
\tag{7}
\]

Folglich verschwinden beide Determinanten. Wären u,v unabhängig, lägen f und g in span(u,v); damit wäre im A + im B höchstens zweidimensional, entgegen (5). Also v=λu mit λ≠0. Bis hierher wurden nur die beiden Kerngeraden, eine Basisergänzung und zwei Determinanten verwendet; keine Büschelklassifikation.

**hergeleitet (Prosa)** — Jetzt kommt der entscheidende Rahmenhebel. Seien α,β,γ die drei dualen Linearformen zur Basis p,q,r, ausgewertet am ursprünglichen a=(1,a₁,a₂). Sie werden als Vektoren im koordinatenweisen Multiplikationsraum verstanden. Die ursprünglichen Syzygien (2)–(3) lauten nach diesem bloßen linearen Koordinatenwechsel

\[
\beta u+\gamma f=0,\qquad \lambda\alpha u+\gamma g=0.
\tag{8}
\]

Da die neuen Formen eine Basis des Raums der homogenen Linearformen sind, gibt es Konstanten cα,cβ,cγ ∈ F mit 1=cαα+cββ+cγγ (als Auswertungsidentität). Setze

\[
h=c_\gamma u-c_\beta f-c_\alpha\lambda^{-1}g\in W.
\tag{9}
\]

**hergeleitet (Prosa)** — Multiplizieren mit γ und Einsetzen aus (8) liefert γh=u≠0, also h≠0. Ferner

\[
\begin{aligned}
\gamma(\beta h+f)&=\beta u+\gamma f=0,\\
\gamma(\alpha h+\lambda^{-1}g)&=\alpha u+\lambda^{-1}\gamma g=0.
\end{aligned}
\tag{10}
\]

Die beiden geklammerten Vektoren liegen in WP₁=H⊆J. Die Linearform γ ist nichtnullig. K35a auf J erzwingt deshalb βh=−f und αh=−λ⁻¹g. Zusammen mit γh=u liegen alle drei Produkte αh,βh,γh in W. Weil a₁,a₂ Linearkombinationen von α,β,γ sind, gilt a₁h,a₂h∈W. Also 0≠h∈I, im Widerspruch zu w=0.

**hergeleitet (Prosa)** — Damit ist ker A = ker B =: L im identisch singulären Fall. Jedes nichtnullige M_t hat wegen (4) Rang mindestens zwei, zugleich L im Kern; also hat es Rang zwei und ker M_t = L. Der Beweis von (6)–(10) gilt sogar in beliebiger Charakteristik. Er ersetzt hier den gesamten singulären Teil des früheren Normalformarguments. Insbesondere muss weder ein gemeinsamer Linearfaktor eines Kreuzprodukts konstruiert noch dessen Nichtvorhandensein formalisiert werden.

### 1.3. Endlich viele schlechte Kerngeraden und Wahl einer Ebene

**hergeleitet (Prosa)** — Ist det(A+TB) nicht das Nullpolynom, so besitzt es über F höchstens drei Nullstellen. Für t₁≠0 hängt die Kerngerade des singulären M_t nur vom Quotienten t₂/t₁ ab. Hinzu kommt höchstens die Richtung t₁=0 (M_t proportional zu B). Insgesamt gibt es höchstens drei projektive singuläre Richtungen: Falls det B=0, hat das Polynom Grad ≤2. Jede der singulären Abbildungen hat Rang zwei nach (4), also eine eindimensionale Kerngerade. Im identisch singulären Fall gibt es nach §1.2 genau eine gemeinsame Kerngerade. In beiden Fällen gibt es somit eine endliche Familie L₁,…,L_m von Geraden in V_d, welche sämtliche Kerne nichtnulliger singulärer M_t enthält. Hier werden nur F-rationale Nullstellen betrachtet; weder eine Aufspaltung des Polynoms noch eine Körpererweiterung ist nötig.

**hergeleitet (Prosa)** — Wähle eine Richtung p≠0 außerhalb aller L_j. Dann ist D_p:F²→W injektiv: D_p(t)=0 für t≠0 würde p in eine der schlechten Kerngeraden legen. Also W_p:=im D_p ist eine Ebene in W. Der Unterraum

\[
T_p=\{v\in V_d: Av\in W_p,\ Bv\in W_p\}
\tag{11}
\]

ist echt, denn T_p=V_d widerspräche (5). Wähle q außerhalb T_p, Fp und aller Ebenen Fp+L_j. Dies ist möglich, weil F unendlich und eine endliche Vereinigung echter Unterräume nie der ganze Raum ist. Elementarer Beleg dieses Hilfslemmas: induktiv wähle v außerhalb der ersten n−1 Unterräume; liegt v im letzten, wähle z außerhalb des letzten. Die Gerade v+tz trifft jeden der ersten n−1 Unterräume für höchstens einen Parameter (oder gar nicht) und den letzten nur bei t=0. Endlich viele Parameter lassen sich vermeiden. Der Induktionsanfang ist unmittelbar.

**hergeleitet (Prosa)** — Für P=span(p,q) gilt P∩L_j=0 für jedes j: Enthielte P die Gerade L_j, läge q in Fp+L_j, da p∉L_j. Damit ist jedes M_t (t≠0) auf P injektiv. Auch D_q ist injektiv. Wegen q∉T_p sind W_p und W_q verschiedene Ebenen. Also haben wir genau die beiden Eigenschaften

\[
\begin{split}
&\forall t\ne0:\quad M_t|_P\text{ injektiv},\\
&\dim W_p=\dim W_q=2,\quad W_p\ne W_q,
\quad \dim(W_p\cap W_q)=1.
\end{split}
\tag{12}
\]

Der letzte Dimensionswert folgt aus der Dimensionsformel in W der Dimension drei. Diese Auswahl ist über F selbst möglich; der endliche Grundkörper k bleibt unverändert. Die Unendlichkeit wird nur hier und, falls (7) als Punktidentität statt Koeffizientenrechnung implementiert wird, beim Vergleich der Determinantenkoeffizienten benutzt.

## 2. Aufgabe 1 — zwei Komponentenbilder von (A12)

### 2.1. Koordinatenwechsel der linearen Formen, nicht des Brent-Rahmens

**hergeleitet (Prosa)** — Ergänze p,q zu einer Basis v₀=p, v₁=q, v₂=r von V_d. Bezeichne mit C die invertierbare 3×3-Matrix mit diesen Spalten und mit b=(b₀,b₁,b₂)^T=C⁻¹a die neuen ausgewerteten Linearformen. Insbesondere ist b₀ nicht notwendig 1. Die Buchstaben bᵢ in §§2–3 bezeichnen ausschließlich diese Linearformen, nicht die bᵢ des Brent-Rahmens. Es wird weder geschert noch ein anderer Rahmen angenommen. Schreibe Aᵢ=Avᵢ, Bᵢ=Bvᵢ und Dᵢ(t)=t₁Aᵢ+t₂Bᵢ. Dann gelten

\[
\sum_i b_i A_i=\sum_i b_i B_i=0,
\qquad \operatorname{ev}_b:W^3\to H,\quad
\operatorname{ev}_b(z)=\sum_i b_i z_i.
\tag{13}
\]

Das Bild von ev_b ist H, und sein Kern ist genau

\[
S_b=\{(D_0(t),D_1(t),D_2(t)):t\in F^2\}.
\tag{14}
\]

In der Tat ist dies der über C transformierte alte Syzygienraum. Alternativ: Die beiden transformierten Syzygien sind unabhängig und liegen im Kern, dessen Dimension nach Rang-Nullität zwei beträgt.

**hergeleitet (Prosa)** — Definiere den dreidimensionalen Parameterkern

\[
K=\{(r_0,r_1,r_2)\in(F^2)^3:\ D_0(r_0)+D_1(r_1)+D_2(r_2)=0\}.
\tag{15}
\]

Die Summenabbildung ist wegen (5) und der Basis vᵢ surjektiv auf W. Also dim K=6−3=3. Für r∈K seien die Koeffiziententripel in W³

\[
\begin{aligned}
G_0(r)&=(0,D_0(r_2),D_0(r_1)),\\
G_1(r)&=(D_1(r_2),0,D_1(r_0)),\\
G_2(r)&=(D_2(r_1),D_2(r_0),0),\\
h_i(r)&=\operatorname{ev}_b(G_i(r)).
\end{aligned}
\tag{16}
\]

Dies ist genau (A12) in den neuen Variablen; die ursprünglichen Parametervektoren der zwei Syzygien sind die beiden Einträge der rᵢ. Wir werden nur h₀ und h₁ zählen.

### 2.2. Diagonalsättigung ist für diese Komponenten gültig

**hergeleitet (Prosa)** — Aus (13) und (15) folgt die Identität

\[
\sum_i b_i^2 h_i(r)=0.
\tag{17}
\]

Explizit setze r_i=(r_{i1},r_{i2}), Q_j=r_{0j}b_1b_2+r_{1j}b_0b_2+r_{2j}b_0b_1. Dann ist die linke Seite von (17) gleich

\[
Q_1\Big(\sum_i b_i A_i\Big)+Q_2\Big(\sum_i b_i B_i\Big)
-b_0b_1b_2\sum_i D_i(r_i)=0.
\tag{18}
\]

Dies ist eine punktweise kubische Multiplikationsidentität, keine Aussage über einen Polynomring und keine kubische Injektivität. Sie ist die Rechnung aus `syz_pair_triple_mem_DH`, jetzt mit b₀ beliebig. Der dortige Satzkopf benutzt a₀=1; ihn unverändert auf b anzuwenden wäre nicht gerechtfertigt. Entweder generalisiert man seinen punktweisen Rechenkern, oder man verwendet (18) direkt. Die Zugehörigkeit h_i∈H ist aufgrund WP₁⊆H klar.

**hergeleitet (Prosa)** — Setze T=C⁻¹. In Charakteristik zwei gilt b_i²=Σ_j T_ij² a_j². Daher ist das ursprüngliche Tripel

\[
e_j=\sum_i T_{ij}^{\,2} h_i(r),\quad j=0,1,2,
\tag{19}
\]

in D_H. Aus (1) folgt e_j∈E. Die Matrix (T_ij²) ist invertierbar: Ihr Inverses entsteht durch eintragsweises Quadrieren von T⁻¹, weil Quadrieren in Charakteristik zwei ein Ringhomomorphismus ist. Nach Rücktransformation liegen folglich auch alle h_i(r) in E. Das funktioniert über einem nichtperfekten Körper, ohne Quadratwurzeln zu ziehen. An dieser Stelle wird die Charakteristikannahme im neuen Argument wesentlich benutzt. Insbesondere wird keine falsche Aussage über D_H unter gewöhnlichem Variablenwechsel in ungerader Charakteristik benötigt.

### 2.3. Rang der zwei Komponentenbilder

**hergeleitet (Prosa)** — Setze P_i=G_i(K) ⊆ W³ und C_i=ev_b(P_i) ⊆ H für i=0,1. Nach (19) gilt C₀+C₁ ⊆ E. Wir zeigen dim C₀=dim C₁=3. Aus (12) sind D₀,D₁ injektiv. Für i=0: G₀(r)=0 impliziert r₂=r₁=0, danach D₀(r₀)=0 aus (15), also r₀=0. Somit G₀|K injektiv. Falls G₀(r) in S_b liegt, gilt nach Vergleich des nullten Koeffizienten 0=D₀(t), also t=0 und G₀(r)=0. Damit ist auch ev_b auf P₀ injektiv. Für i=1 identisch: G₁(r)=0 ergibt r₂=r₀=0, danach r₁=0; aus G₁(r)∈S_b folgt D₁(t)=0 und damit t=0. Also

\[
\dim C_0=\dim C_1=\dim K=3.
\tag{20}
\]

**hergeleitet (Prosa)** — Nun seien r,s∈K und h₀(r)=h₁(s). Aus (14) gibt es t∈F² mit G₀(r)−G₁(s)=(D₀(t),D₁(t),D₂(t)). Der nullte und erste Koeffizient lauten

\[
-D_1(s_2)=D_0(t),\qquad D_0(r_2)=D_1(t).
\tag{21}
\]

Damit liegen D₀(t),D₁(t) beide in W_p∩W_q, einem eindimensionalen Unterraum. Für t≠0 wären sie aber unabhängig: Es sind die Bilder von p,q unter M_t, das nach (12) auf P injektiv ist. Also t=0. Folglich G₀(r)=G₁(s), d.h. die Gleichheit modulo Syzygien ist bereits eine Gleichheit im freien Koeffizientenraum.

**hergeleitet (Prosa)** — Jedes Element von C₀∩C₁ ist daher das Bild eines Tripels (0,0,z) mit z∈W_p∩W_q. Die ersten beiden Komponenten verschwinden aufgrund der Nullkomponenten in (16); für die dritte gilt z=D₀(r₁)=D₁(s₀). Der mögliche freie Schnitt liegt somit in einem eindimensionalen Unterraum. Durch Anwenden von ev_b bleibt seine Dimension höchstens eins. Das genügt, unabhängig davon, ob der Schnitt sogar null ist:

\[
\dim(C_0\cap C_1)\le1,\qquad
\dim(C_0+C_1)\ge3+3-1=5.
\tag{22}
\]

**hergeleitet (Prosa)** — Wegen C₀+C₁⊆E und dim E=4 ist (22) unmöglich. Damit ist der Zweig w=0, R=1 unter (1) und den übernommenen Rahmenbausteinen ausgeschlossen. Keine Behauptung über die exakte Dimension des gesamten Koeffizientenspanns (etwa 6) ist erforderlich. Auch dim HP₂=18, η=0 und die vollständige Dreieckszeugen-Kappe (A8) werden nicht erneut benötigt. Die verwendete Sättigung ist der bereits vorhandene Satz, nicht die alte Prosa-Abrechnung.

## 3. Aufgabe 2 — schwächere Brücke statt Primitivität

**hergeleitet (Prosa)** — Die bedingte Aufgabe 2 muss nicht mehr über primitives Kreuzprodukt und Komponentenunabhängigkeit bearbeitet werden. Die Ersatzbrücke ist die Kombination (4),(5),(12). Für den reinen Koeffizientenspann-Teil reicht sogar die folgende abstrakte Aussage: Seien A,B:V_d→W, beide Räume dreidimensional, im A+im B=W. Es gebe p,q unabhängig, sodass jedes nichtnullige M_t auf span(p,q) injektiv ist und die Bilder D_p(F²),D_q(F²) verschieden sind. Dann gilt für jede Basisergänzung und die Konstruktionen (14)–(16) im Quotienten W³/S_b: Die Bilder von G₀,G₁ haben jeweils Dimension drei und ihre Summe hat Dimension mindestens fünf. Der Beleg ist vollständig in §2.3 und gilt in jeder Charakteristik. Für den Anschluss der Tripel an das ursprüngliche D_H wird Charakteristik zwei gebraucht (§2.2).

**hergeleitet (Prosa)** — Die Brücke (12) ist im Rahmen durch (4),(5), K35a und I=0 elementar hergestellt, und zwar ohne jede Aussage darüber, ob das Kreuzprodukt der beiden linearen Syzygien primitiv ist. Insbesondere wird kein Ersatzkriterium für ggT über eine Körpererweiterung benötigt. Das Problem eines nichtperfekten Körpers entfällt. Dies ist eine stärkere Erfüllung des Auftrags im Sinn des gewünschten elementaren Wegs, nicht eine Herleitung der alten beiden Brückeneigenschaften selbst.

## 4. Aufgabe 3 — Lean-Fahrplan

**hergeleitet (Prosa)** — Empfehlung: Die geometrische Auswahl und die Quotientenrechnung getrennt halten. Für die erste kann mit `V_d := Fin 3 → F` und dem tatsächlichen Subtyp `W := V0 M` gearbeitet werden. Für die zweite genügt `W × W × W` bzw. `Fin 3 → W`, die Auswertung nach H, und ein Parameterraum `Fin 3 → (Fin 2 → F)`. Keine neue multivariate Polynom-Infrastruktur. Nachstehend sind präzise mathematische Satzköpfe (keine behauptete kompilierbare Lean-Syntax).

| Neuer Arbeitsname | Aussage | Verwendete vorhandene Eingänge |
|---|---|---|
| `c16_syzW_finrank_two` | Unter `Moves`, dim H=7, dim W=3, dim I=0: dim SyzW=2 und ev3 auf W³ hat Bild H. | `H_le_WP1_of_w0`, `subP1_le_map_cube`, `finrank_inf_ker_add`, `finrank_cube`; die Inklusion WP₁≤H steht im Weg von `H_le_WP1_of_w0`. |
| `syz_pencil_rank_ge_two` | Für eine Basis x,y von SyzW und A,B wie (3): ∀t≠0, 2≤rank(t₁A+t₂B). | `syz_mem`, `syz_rel`, K35a (lineare Auswertungsinjektivität, im Bericht bei `offdiag_zero` genannt); Rang-eins-Argument §1.1. |
| `syz_pencil_range_sup` | Für dieselben A,B: range A ⊔ range B = W. | `syz_bound`, `degree_two_growth`, `syz_mem`; der dim-2-Unterraum-Schritt wie in `false_of_syz_of_Isp_zero` bzw. `V0_le_midSet`. |
| `det_pencil_two_coeff` | Für p∈ker A, q∈ker B, p,q,r Basis: det(A+TB) in dieser Eingabebasis = T det(Bp,Aq,Ar)+T² det(Bp,Aq,Br). Ist das Büschel identisch singulär, verschwinden beide Determinanten. | Keine neue projektspezifische Voraussetzung; feste 3×3-Determinante, `det_cubic` als Muster, nicht als erforderlicher Aufruf. Alternativ punktweise bei zwei verschiedenen nichtnulligen T auswerten. |
| `distinct_pencil_kernels_inner` | Für rank A=rank B=2, im A+im B=W, ker A≠ker B, identisch singulärem Büschel und den Rahmen-Syzygien: ∃h∈I, h≠0. | `syz_rel`, `syz_mem`, WP₁≤H, K35a; `det_pencil_two_coeff`; expliziter Vektor (9), zweimalige Kürzung (10). |
| `singular_pencil_common_kernel` | Unter den vorigen Rängen und dim I=0: Falls alle M_t (t≠0) singulär, existiert eine Gerade L mit ker M_t=L für jedes t≠0. | `distinct_pencil_kernels_inner`, `syz_pencil_rank_ge_two`; gemeinsame Kerngerade von A,B und Rang-Nullität. |
| `pencil_bad_lines_finite` | Unter (4),(5), dim I=0: ∃ endliche Familie eindimensionaler Subräume L_j, sodass für jedes t≠0 entweder ker M_t=0 oder ker M_t eines der L_j ist. | `singular_pencil_common_kernel`; im anderen Fall univariates Polynom det(A+TB) vom Grad ≤3, endliche Nullstellen, zusätzliche Richtung B. Nur Grundkörper F. |
| `finite_submodule_avoid` | In einem Vektorraum über unendlichem Körper liegt die Vereinigung endlich vieler echter Unterräume nicht über dem ganzen Raum. | Elementarer Geradenbeweis §1.3 (oder vorhandener Mathlib-Satz); F=RatFunc k unendlich wie in `false_of_syz_of_Isp_zero`. |
| `syz_pencil_good_plane` | Unter den vorigen Eingängen: ∃p,q unabhängig mit ∀t≠0, M_t auf span(p,q) injektiv und range D_p≠range D_q, beide Rang 2. | `pencil_bad_lines_finite`, `finite_submodule_avoid`, `syz_pencil_range_sup`; Unterraum (11), Wahl §1.3. |
| `syz_pair_triple_mem_DH_basis` | Sei C∈GL₃(F), b=C⁻¹a, A_i,B_i transformierte Syzygien, K wie (15). Für jedes r∈K liegen die h_i aus (16) in H und (Σ_i (C⁻¹)_ij² h_i)_j ∈ DH, falls 2=0. | `syz_rel`, `syz_mem`, `syz_pair_triple_mem_DH` als Muster der kubischen Identität (18); `diagEval`, `DH`; Frobenius-Identität für Quadrate. |
| `syz_component_images_dim` | Mit (12) und (14)–(16): dim K=3, dim ev_b(G₀(K))=dim ev_b(G₁(K))=3, dim ihres Schnitts≤1. | Rang-Nullität, `c16_syzW_finrank_two`, `syz_pencil_range_sup`, `syz_pencil_good_plane`; explizite Koeffizientenvergleiche (20),(21). |
| `c16_w0_diag_coeff_span_ge_five` | Unter `Moves`, dim H=7, dim W=3, dim I=0, 2=0: Der Spann aller Komponenten von DH hat Dimension≥5. | Alle vorigen Sätze; (19) ist invertierbar, daher gehören h_i zum Spann der Komponenten der ursprünglichen DH-Tripel. |
| `c16_w0_R1_false` | Unter denselben Eingängen wie `c16_w0_R1_DE_eq_DH'`: False. | `c16_w0_R1_DE_eq_DH'`, `mem_DE`, dim E=n−B=4, `c16_w0_diag_coeff_span_ge_five`. |

**hergeleitet (Prosa)** — Hinweise zur Umsetzung der kritischen Schritte:

1. `det_pencil_two_coeff` lässt sich ohne die Definition eines Polynoms durch Multilinearität bzw. `Matrix.det_fin_three` formulieren. Sind alle M_t singulär, so gilt bei jedem nichtnulligen T: d₁+T d₂=0; zwei verschiedene nichtnullige T liefern d₂=d₁=0. Im regulären Zweig kann die Nullstellen-Endlichkeit über einen univariaten Grad-≤3-Ausdruck gewonnen werden. Alternativ genügt das elementare Nullstellenlemma für vier Koeffizienten. Kein ggT.
2. Für den Rahmenhebel (9)–(10) sollte ein kleines Lemma `linear_form_cancel_on_J` die K35a-Injektivität als „ℓ(a)h=0, h∈J, ℓ≠0 ⇒ h=0“ verfügbar machen. Der genaue Lean-Identifier des K35a-Kerns ist in den beiden erlaubten Berichtsabschnitten nicht angegeben; der Bericht nennt seine Benutzung in `offdiag_zero`. Keine Behauptung über einen neu geprüften Import. Eintragsweises Multiplizieren von W mit beliebigen Linearkombinationen der aᵢ liegt in WP₁≤H; das ist der Mitgliedschaftsinput für (10).
3. Die neue Variable b₀ nicht als Eins behandeln. In (18) einfach `Fin.sum_univ_three` ausrollen und die drei punktweisen Nullidentitäten kombinieren, wie im vorhandenen `syz_pair_triple_mem_DH`. Die Frobenius-Transformationsmatrix erhält ihr explizites Inverses durch Quadrieren der Einträge von C. Das genügt auch ohne eine API für semilineare Abbildungen.
4. In `syz_component_images_dim` ist es günstiger, nicht alle DH-Komponenten zu definieren: direkt die zwei Unterräume C₀,C₁ konstruieren. `LinearMap.ker_eq_bot` bzw. die Injektivitätsform von Rang-Nullität für die zwei Kompositionen K→H liefert (20). Zum Schnitt: Gleichheit im Bild bedeutet Differenz in ker ev_b; wähle t über (14). Die ersten zwei Koeffizienten liefern (21), erzwingen t=0 und damit die Inklusion des Schnitts in ev_b({(0,0,z):z∈W_p∩W_q}). Die Dimensionsformel für Summe und Schnitt schließt.

**hergeleitet (Prosa)** — Noch kürzere abschließende Schnittstelle, falls nur der Widerspruch benötigt wird: `c16_w0_no_small_DE (hm) (hTwo) (hn) (hW) (hw) (E : Submodule F V) (hE : E ≤ H M) (hED : ∀ e ∈ DH M, ∀ i, e i ∈ E) : 5 ≤ finrank F E`. Dann benötigt man keine separate Definition des gesamten Koeffizientenspanns; man zeigt C₀+C₁≤E direkt über (19). Mit `c16_w0_R1_DE_eq_DH'` und `mem_DE` liefert dies 5≤4. Dies ist die bevorzugte Implementierungsvariante.

**hergeleitet (Prosa)** — Anschluss in der Zweiglogik: `c16_B3_char_two_w_zero` (unter FiberProp) liefert w=0. `c16_B3_char_two_R0_false` behandelt R=0. Im einzigen verbleibenden R=1-Zweig liefert die bisherige Restliste u=2, q=1 und dim EE=1; genau diese Eingänge des tatsächlichen Satzkopfs `c16_w0_R1_DE_eq_DH'` sind an `c16_w0_R1_false` weiterzureichen. Danach erst die vorhandenen B≠3-Ausschlüsse und die Hauptsatz-Schnittstelle zusammensetzen. Keine Aussage über die erfolgreiche Lean-Umsetzung des neuen Teils.

## 5. Aufgabe 4 — endliche Kontrolle

**hergeleitet (Prosa)** — Der Anhang enthält ein vollständig ausgeführtes GF(2)-Skript. Es prüft vier ausdrücklich angegebene Paare von 3×3-Matrizen: regulär ohne rationale singuläre Richtung, regulär mit rationalen singulären Richtungen, identisch singulär mit gemeinsamer Kerngerade und identisch singulär mit verschiedenen Kerngeraden. Die Matrizen sind durch ihre Spalten angegeben; eine ganze Zahl 0…7 codiert einen Vektor mit den drei Binärkoordinaten als Bits (niedrigstes Bit = erste Koordinate). `model` benutzt das Kreuzprodukt ausschließlich zur Erstellung kleiner unabhängiger Polynomtestdaten, nicht in der Herleitung. Es wertet X₀=1 aus und verwendet die drei Kreuzproduktkomponenten als Erzeuger eines Test-W in GF(2)[X₁,X₂]. H und I werden in diesem Modell explizit bestimmt. Es ist kein vollständiger SC/FE-Rahmen und nicht als solcher zu verstehen.

**hergeleitet (Prosa)** — In den ersten drei Beispielen gilt im Modell (dim W,dim H,dim I)=(3,7,0). Der Parameterkern K hat je acht Elemente, also Dimension drei. Die beiden ausgewählten Komponentenbilder haben im Quotienten je Dimension drei; ihre Summe hat in diesen Beispielen Dimension sechs (Schnitt null). Im vierten Beispiel ist dim I=1 und dim H=6. Das stimmt mit §1.2 überein: verschiedene Kerngeraden im identisch singulären Büschel führen im Rahmen zu einem nichtnulligen inneren Vektor.

**hergeleitet (Prosa)** — Zusätzlich 4096 reproduzierbare Zufallspaare (Seed 1601). Nach dem Filter (4),(5) bleiben 2849; davon 2625 regulär, 122 identisch singulär mit gemeinsamer Kerngerade, 102 identisch singulär mit verschiedenen Kerngeraden. Für die letzten 102 prüft das Skript die Proportionalität aus (7) (über GF(2) Gleichheit) und dim I>0 im Polynommodell. Für alle übrigen 2747 Paare wird eine Ebene gefunden, und (20)–(22) werden im Quotienten kontrolliert. Diese Stichprobe ist keine Aussage über alle Matrixpaare; insbesondere wird die unendliche Körperauswahl aus §1.3 nicht aus einer endlichen Stichprobe gefolgert.

**offen** — Ein GF(2)- oder GF(4)-Brent-Verfahren ist nicht konstruiert oder gesucht worden. Die Probe kontrolliert nur die lineare Algebra und das kleine Polynommodell. Der analytische Beweis über F=k(z) ist davon unabhängig. Die mathematische Gegenlesung und Lean-Übertragung stehen aus.

## 6. Bilanz

| Auftrag | Ergebnis |
|---|---|
| 1. Elementarer Widerspruch | **hergeleitet (Prosa)** — erreicht, §§1–2. |
| 2. Brücken | **hergeleitet (Prosa)** — alte Brücken entbehrlich; direkte schwächere Ersatzbrücke (12), §3. |
| 3. Lean-Fahrplan | **hergeleitet (Prosa)** — genaue Aussagen und Anschlussnamen, §4; keine kompilierte Umsetzung. |
| 4. Kontrolle | **hergeleitet (Prosa)** — ausgeführte GF(2)-Kontrolle, vier Beispiele und 4096 Zufallspaare; Anhang. |
| Projektinterne Abnahme | **offen** — Gegenlesung und Lean-Build ausstehend; keine Repo-Änderung. |

**hergeleitet (Prosa)** — Der entscheidende Vorteil gegenüber A §1.3 ist, dass keine Aussage über Kreuzproduktkomponenten mehr zwischen Rahmen und Matrixrechnung liegt. Die Wahl der Richtungsfläche und der Koeffizientenschnitt folgen allein aus Rang, zwei Determinantenkoeffizienten, K35a, w=0 und den verfügbaren Wachstums- und Sättigungssätzen. Das Kernargument für den singulären Fall (9)–(10) und die Nullkomponentenrechnung (21) sind die beiden neuen Schritte, die bei der Abnahme besonders nachgerechnet werden sollten.

## Anhang A — vollständiges ausgeführtes Python-Skript und Rohausgabe

**hergeleitet (Prosa)** — Das folgende Skript wurde mit Python 3 ausgeführt, ohne Fremdbibliotheken. Die vollständige Ausgabe folgt unverändert.

```python
from itertools import product
from random import Random

# GF(2): vector coordinates are bits; 3x3 matrices are column triples.
def basis(vs):
    p = {}
    for v in vs:
        while v:
            j = v.bit_length()-1
            if j in p: v ^= p[j]
            else:
                p[j] = v
                break
    return list(p.values())

def rk(vs): return len(basis(vs))
def xor(vs):
    s=0
    for v in vs: s ^= v
    return s

def act(M,x): return xor(M[i] for i in range(len(M)) if (x>>i)&1)
def add(A,B): return tuple(a^b for a,b in zip(A,B))
def pack(M): return sum(v<<(3*i) for i,v in enumerate(M))
def pencil(A,B): return (A,B,add(A,B))
def detcoeff(A,B):
    c=[0]*4
    for mask in range(8):
        c[mask.bit_count()] ^= int(rk([B[i] if mask>>i&1 else A[i] for i in range(3)])==3)
    return c

def find_pair(A,B):
    for x in range(1,8):
        for y in range(x+1,8):
            if all(rk([act(M,x),act(M,y)])==2 for M in pencil(A,B)):
                if rk([act(A,x),act(B,x),act(A,y),act(B,y)])==3:
                    return x,y,next(z for z in range(1,8) if z not in (x,y,x^y))
    return None

# Dehomogenized polynomials GF(2)[x,y], bit number 8*i+j for x^i y^j.
# Only degrees <= 5 are used; no carry in the exponent encoding.
def mul(f,g):
    return xor(f<<j for j in range(g.bit_length()) if g>>j&1)
X,Y=1<<8,1<<1

def model(A,B):
    la=[xor(v for i,v in enumerate((1,X,Y)) if A[i]>>j&1) for j in range(3)]
    lb=[xor(v for i,v in enumerate((1,X,Y)) if B[i]>>j&1) for j in range(3)]
    q=[mul(la[(i+1)%3],lb[(i+2)%3])^mul(la[(i+2)%3],lb[(i+1)%3]) for i in range(3)]
    W=basis(q); H=basis([mul(v,b) for v in W for b in (1,X,Y)])
    Wset={act(W,i) for i in range(1<<len(W))}
    I=[v for v in Wset if mul(v,X) in Wset and mul(v,Y) in Wset]
    return len(W),len(H),rk(I)

def check(A,B,xyz):
    C=tuple(act(A,x) for x in xyz); D=tuple(act(B,x) for x in xyz)
    L=[pack(C),pack(D)]
    def di(i,t): return act((C[i],D[i]),t)
    K=[r for r in product(range(4),repeat=3) if xor(di(i,r[i]) for i in range(3))==0]
    assert len(K)==8
    G=[]
    for i in range(3):
        G.append([pack(tuple(0 if j==i else di(i,r[3-i-j]) for j in range(3))) for r in K])
    dims=[rk(L+g)-2 for g in G]
    pair=rk(L+G[0]+G[1])-2
    inter=dims[0]+dims[1]-pair
    assert dims[:2]==[3,3] and inter<=1 and pair>=5
    return len(K),dims,pair,inter,rk(L+sum(G,[]))-2

examples=[('regular, irreducible cubic',(1,2,4),(2,4,3)),
          ('regular, rational singular member',(1,2,4),(0,2,6)),
          ('singular, common kernel',(1,2,0),(2,4,0)),
          ('singular, distinct kernels',(0,1,2),(1,0,4))]
for name,A,B in examples:
    print(name, 'A=',A,'B=',B)
    print('  det coefficients:',detcoeff(A,B),'pencil ranks:',[rk(M) for M in pencil(A,B)],'rank block:',rk(A+B))
    print('  model (dim W,H,I):',model(A,B))
    xyz=find_pair(A,B)
    print('  basis:',xyz)
    if xyz: print('  |K|, component dims, pair dim, intersection, all dim:',check(A,B,xyz))
    else: print('  no selected plane over GF(2)')

rng=Random(1601)
counts={'eligible':0,'regular':0,'singular_common':0,'singular_distinct':0,'plane_found':0,'plane_missing':0}
for _ in range(4096):
    A=tuple(rng.randrange(8) for _ in range(3)); B=tuple(rng.randrange(8) for _ in range(3))
    if min(map(rk,pencil(A,B)))<2 or rk(A+B)<3: continue
    counts['eligible']+=1
    if any(detcoeff(A,B)): counts['regular']+=1
    else:
        ka=next(x for x in range(1,8) if act(A,x)==0)
        kb=next(x for x in range(1,8) if act(B,x)==0)
        if ka==kb: counts['singular_common']+=1
        else:
            counts['singular_distinct']+=1
            assert act(A,kb)==act(B,ka)!=0
            # The polynomial model has the nonzero inner vector of the proof.
            assert model(A,B)[2]>0
            continue
    xyz=find_pair(A,B)
    if xyz:
        counts['plane_found']+=1
        check(A,B,xyz)
    else: counts['plane_missing']+=1
print('random sample (4096 pairs, seed 1601):',counts)
```

**hergeleitet (Prosa)** — Rohausgabe (Exitcode 0):

```text
regular, irreducible cubic A= (1, 2, 4) B= (2, 4, 3)
  det coefficients: [1, 0, 1, 1] pencil ranks: [3, 3, 3] rank block: 3
  model (dim W,H,I): (3, 7, 0)
  basis: (1, 2, 4)
  |K|, component dims, pair dim, intersection, all dim: (8, [3, 3, 3], 6, 0, 6)
regular, rational singular member A= (1, 2, 4) B= (0, 2, 6)
  det coefficients: [1, 0, 1, 0] pencil ranks: [3, 2, 2] rank block: 3
  model (dim W,H,I): (3, 7, 0)
  basis: (3, 4, 1)
  |K|, component dims, pair dim, intersection, all dim: (8, [3, 3, 2], 6, 0, 6)
singular, common kernel A= (1, 2, 0) B= (2, 4, 0)
  det coefficients: [0, 0, 0, 0] pencil ranks: [2, 2, 2] rank block: 3
  model (dim W,H,I): (3, 7, 0)
  basis: (1, 2, 4)
  |K|, component dims, pair dim, intersection, all dim: (8, [3, 3, 0], 6, 0, 6)
singular, distinct kernels A= (0, 1, 2) B= (1, 0, 4)
  det coefficients: [0, 0, 0, 0] pencil ranks: [2, 2, 2] rank block: 3
  model (dim W,H,I): (3, 6, 1)
  basis: None
  no selected plane over GF(2)
random sample (4096 pairs, seed 1601): {'eligible': 2849, 'regular': 2625, 'singular_common': 122, 'singular_distinct': 102, 'plane_found': 2747, 'plane_missing': 0}
```
