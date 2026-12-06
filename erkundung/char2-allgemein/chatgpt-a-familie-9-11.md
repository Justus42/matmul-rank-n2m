Außerhalb der Stufen, ungeprüft, kein Status.

# A-Familie für m = 9, 10, 11: einheitliche Präsentation, Ω-Normalform und reduzierte Y-Suche

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, festgehaltener Lesestand [`6eec188694ed24568e42d0f8c55ab4fc5bb198db`](https://github.com/Justus42/matmul-rank-n2m/commit/6eec188694ed24568e42d0f8c55ab4fc5bb198db). Grundlage: `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, insbesondere §0, §2 und (11)–(13), (20); `erkundung/fable-char2/fable-char2-fallA-antwort.md`, §§1–7; zur Abgrenzung gegen frühere Rechnungen die einschlägigen Abschnitte von `erkundung/steigung-150-31/quadratisch/chatgpt-16-m10-kubische-relation-y-transfer.md` (Polarisierung, Y-Transfer), `chatgpt-22-m10-fall1-haushalte.md` (Haushalte und Konkurrenz) und `chatgpt-29-m11-zweites-tupel.md` (Präsentation, gemischte Matrix und Graphinjektivität). Keine Wiederholung von C16, kein Lean-Lauf, keine Änderung des Repositories.

**hergeleitet (Prosa)** — Ergebnis: Ich erhalte ein einheitliches, exakt prüfbares System für alle A-Profile. Es eliminiert die Ausgabevektoren vollständig; eine zweite, äquivalente Fassung eliminiert zusätzlich sämtliche einzelnen Y-Summanden. Für A₁₀ bei L=18 genügen als freie Daten eine H-wertige Kubik mit 27 Koeffizienten (vor weiteren Basiswechseln), elf lokale Ω-Datensätze und eine Zerlegung eines 19-dimensionalen Raums in Y-Punktblöcke. Die beiden Operatoren auf jedem Block sind anschließend durch kleine lineare Gleichungen eindeutig festgelegt. Die verbleibende nichtlineare Bedingung ist die Diagonalisierbarkeit einer quadratischen Begleitmatrix je Block. Das ist eine kleinere, aber immer noch große exakte Suche; ich behaupte keine absolute Minimalität der Variablenzahl.

**hergeleitet (Prosa)** — Für 2≠0 ist A₉ bereits durch L=18>17 ausgeschlossen. A₁₀ und A₁₁ führen auf gemischte Relationen, nicht auf Fables reine Frobenius-Kubiken. In Charakteristik 2 und L=17 erhält man für A₁₀ eine zusätzliche nichtverschwindende, quadratfreie Quartik auf den Normalen. Für A₁₁ mit rang-eins-Projektion der gemischten Relationen entsteht ein weiterer bedingter Ausschluss über Schnittpunkte der Ω-Geraden. Eine Restriktion auf die neun H-Produkt-Koordinaten ergibt eine exakte Brücke zu A₉, deren fehlender Schritt als Rang eines kleinen Kopplungsoperators formuliert werden kann.

**hergeleitet (Prosa)** — Zwei ausgeführte lokale Kontrollen im Anhang: über GF(7) (L=18) und GF(16) (L=17) gibt es jeweils elf Ω-Zeilen, welche die binären Relationsgleichungen und den vollen Θ-Rang erfüllen. Nach unabhängiger Wahl der lokalen Rahmen erfüllen sie zudem den globalen linearen Operator-Konsistenztest auf Ω und haben verschiedene a-Punkte. Diese Daten sind **keine Brent-Verfahren**: Die Y-Zerlegung und ihre Begleitmatrizen fehlen. Gerade deshalb dürfen die bloße Ω-Normalenbedingung und der volle Θ-Rang nicht als Ausschluss benutzt werden.

**offen** — Kein vollständiger Ausschluss von A₁₀, A₁₁ oder A₉ in Charakteristik 2. Die neuen allgemeinen Herleitungen benötigen unabhängige Gegenlesung. Keine Suche nach einem vollständigen Verfahren der Länge 49 durchgeführt; die beiden tatsächlich ausgeführten Python-Läufe prüfen nur die angegebenen Ω-Teilsysteme. Das kleinste fehlende globale Problem wird in §6 und §8 angegeben.

## 0. Rahmen und Notation

**übernommen (Quelle)** — Ein gemeinsamer bewegter SC/FE-Rahmen F=k(z), bei Bedarf mit Körpererweiterung. Es geht ausschließlich um das vorgegebene Profil

\[
(v,g,d,e,h^*,n,s)=(3,0,0,0,m-8,3,0),\quad r=5m-1,\quad m\in\{9,10,11\}.
\tag{1}
\]

**übernommen (Quelle)** — Schreibe kₛ=2m−1 für die Dimension des Ausgabekerns (nicht für den Konstantenkörper k), j=m−9 für die Zahl der Ergänzungskoordinaten, t=m−8=j+1. Wie in der Vorarbeit: a=(1,a₁,a₂), b=(b₀,b₁,b₂), c_i=b_i−a_i b₀, J=im Q, π(Qξ)=pξ, H={h∈J:a₁h,a₂h∈J}. K′=S=JP₁, C=K″=K′P₁, U=K′∩F^Ω, Z=Θ(J³₀). Es gilt

\[
\begin{gathered}
\dim J=m,\quad \dim H=3,\quad V_0=0,\quad U=0,\quad \dim S=k_s,\quad \dim C=3m,\\
Z=F^\Omega,\quad C=K'\oplus F^\Omega,\quad |\Omega|=m+1,\quad |Y|=4m-2=2k_s,\\
J=HP_1\oplus G_0,\quad \dim HP_1=9,\quad \dim G_0=j.
\end{gathered}
\tag{2}
\]

**übernommen (Quelle)** — Bei d=0 mit FE verschwinden beide Brent-Fehler und alle gerichteten Fehler. Für h∈H gilt π(h)=−b₀h auf Ω und, für i=0,1,2,

\[
\pi(a_i h)|_\Omega=-b_i h|_\Omega,\qquad
\pi(a_i h)|_Y=a_i\pi(h)|_Y.
\tag{3}
\]

**übernommen (Quelle)** — Nach der Kernschranke der Vorarbeit ist L=dim HP₂=18 bei 2≠0, und L∈{17,18} bei 2=0. Bei L=17 ist der quadratische H-Kern genau eine reine Diagonalrelation. Man darf ihre drei unabhängigen Koeffizienten als Basis h₀,h₁,h₂ von H wählen. Auf Ω folgt dann h(ω)=λ_ω n_ω^{[2]}, wobei n_ω=a_ω×b_ω die projektive Normale ist, h=(h₀,h₁,h₂) die lokale Auswertungszeile meint und [2] eintragsweises Quadrieren bedeutet. λ_ω darf für m>9 zunächst null sein.

**hergeleitet (Prosa)** — Ich verwende im Folgenden h(x), g(x) für lokale Dreierzeilen, x,y für lokale j-Zeilen der Ergänzungskoordinaten, und P_d für ausgewertete homogene Formen vom Grad d. Der formale Polynomraum heißt 𝒫_d=F[X₀,X₁,X₂]_d. Der Buchstabe n_ω bezeichnet immer die Normale, nicht die konstante Dimension n=3. Die Operatoren in der Y-Rechnung werden mit T und N bezeichnet; N ist keine Normale. Zeilen und Spalten werden für Tensorprodukte durch die natürliche Paarung identifiziert; in den Matrix-Rangtests unten ist die Spaltenkonvention ausdrücklich angegeben.

## 1. Charakteristik ≠2 zuerst: vollständige Präsentation bis Grad drei

### 1.1 Gemeinsames Relationslemma (auch in Charakteristik 2)

**hergeleitet (Prosa)** — Setze die formalen Räume

\[
\begin{aligned}
\mathcal M_1&=(H\otimes\mathcal P_1)\oplus G_0,\\
\mathcal M_2&=(H\otimes\mathcal P_2)\oplus(G_0\otimes\mathcal P_1),\\
\mathcal M_3&=(H\otimes\mathcal P_3)\oplus(G_0\otimes\mathcal P_2).
\end{aligned}
\tag{4}
\]

**hergeleitet (Prosa)** — Die Auswertungsabbildung auf 𝓜₁ ist bijektiv nach J; auf 𝓜₂ bzw. 𝓜₃ hat sie Bild S bzw. C. Setze \(\mathscr R=\ker(\mathcal M_2\to S)\). Die Zahlen aus (2) geben

\[
\dim\mathcal M_2=18+3j,\quad \dim\mathscr R=t,
\quad \dim\mathcal M_3=30+6j,\quad
\dim\ker(\mathcal M_3\to C)=3t.
\tag{5}
\]

**hergeleitet (Prosa)** — Stärker als die bloßen Dimensionsangaben (13) der Vorarbeit gilt exakt

\[
\boxed{\ker(\mathcal M_3\to C)=\mathcal P_1\mathscr R,
\qquad \mathcal P_1\otimes\mathscr R\longrightarrow\mathcal M_3\text{ injektiv}.}
\tag{6}
\]

**hergeleitet (Prosa)** — Nachrechnung: Der Kern der Summenabbildung S³→C hat Dimension 3kₛ−3m=3m−3. Das Bild der Koszul-Abbildung Δ auf J³ liegt darin und hat Rang 3m−dim H=3m−3. Also ist dieser Kern genau Δ(J³). Schreibe eine formale kubische Relation Q als Σ X_i Q_i mit Q_i∈𝓜₂. Das evaluierte Tripel (Q_i(a)) liegt in diesem Koszul-Bild. Hebe dessen drei Koszul-Koeffizienten nach 𝓜₁ und bilde dort die formale Abbildung

\[
\Delta_X(f,g,k)=(X_1f+X_2g,-X_0f+X_2k,-X_0g-X_1k).
\]

**hergeleitet (Prosa)** — Subtraktion dieses Tripels ändert Σ X_iQ_i nicht, da Σ X_iΔ_X(·)_i=0. Danach sind alle drei Q_i in 𝓡. Das zeigt die erste Aussage von (6); die zweite folgt aus (5). Das Argument benutzt weder 2≠0 noch L=18. Für m=10,11 mit L=18 sind entsprechende Präsentationen bereits in den früheren Einzelarbeiten vorhanden; neu ist hier die einheitliche Behandlung einschließlich L=17.

### 1.2 Die Rolle der Ergänzungskoordinaten

**hergeleitet (Prosa)** — Eine Relation R_j∈𝓡 schreibe als

\[
F_j(a)\cdot h=\ell_j(a)\cdot x,
\qquad F_j\in(\mathcal P_2)^3,\quad \ell_j\in(\mathcal P_1)^j.
\tag{7}
\]

**hergeleitet (Prosa)** — Hier steht der Index an R_j,F_j,ℓ_j nur für einen Relationsgenerator; die Zahl j=m−9 bleibt fest. Der reine H-Kern hat Dimension 18−L. Die Projektion von 𝓡 nach G₀⊗𝒫₁ hat daher Rang t−(18−L). Bei L=18 sind alle t Relationen gemischt und ihre ℓ-Spalten konstant unabhängig. Bei L=17 ist eine Relation rein, und es bleiben j gemischte Relationen. Mit einer Basis von 𝓡 bezeichne ℓ(X) die j×(Zahl der gemischten Relationen)-Matrix der ℓ-Spalten.

**hergeleitet (Prosa)** — Für A₁₀ und L=18 gibt es genau zwei unabhängige Linearformen ℓ₁,ℓ₂ im einzigen G₀-Kanal. Ihre einzige lineare Syzygie ist (ℓ₂,−ℓ₁). Somit erzeugt

\[
\kappa=\ell_2F_1-\ell_1F_2\in(\mathcal P_3)^3
\tag{8}
\]

**hergeleitet (Prosa)** — den reinen kubischen H-Kern; κ≠0 wegen der Injektivität in (6). Also dim HP₃=29. Dies erklärt den Unterschied zu A₉: Dort gibt es keinen Ergänzungskanal, die reine quadratische Auswertung mit Rang 18 passt nicht in S der Dimension 17. Hier gibt es statt dessen eine gemischte Präsentation in einem 19-dimensionalen S; die beiden gemischten Relationen erzeugen genau eine reine Kubik, nicht eine reine Quadrik.

**hergeleitet (Prosa)** — Für A₁₁ und L=18 besitzt ℓ(X) Größe 2×3. Hat sie rationalen Rang 1, ist sie ein konstanter Richtungsvektor mal eine Zeile von drei unabhängigen Linearformen: Ein primitiver gemeinsamer Vektor vom Grad 1 würde nur konstant proportionale Spalten zulassen. Dann beträgt die Dimension der linearen Syzygien drei. Hat sie Rang 2, so liefert das Kreuzprodukt der beiden Zeilen einen primitiven Kernvektor vom Grad 2−deg gcd der drei Zweierminoren. Der gcd hat Grad 0 oder 1, da Grad 2 einen konstanten Kernvektor ergäbe. Es gibt also null oder eine lineare Syzygie. Mit (6) folgen die bereits in C29 erhaltenen Möglichkeiten, hier direkt aus der gemeinsamen Präsentation:

| Fall | Reiner quadratischer Kern | Lineare Syzygien der gemischten ℓ-Matrix | dim HP₃ |
|---|---:|---:|---:|
| A₉, L=17 | 1 | 0 | 27 |
| A₁₀, L=18 | 0 | 1 | 29 |
| A₁₁, L=18, ℓ-Rang 1 | 0 | 3 | 27 |
| A₁₁, L=18, ℓ-Rang 2, gcd-Grad 1 | 0 | 1 | 29 |
| A₁₁, L=18, ℓ-Rang 2, gcd-Grad 0 | 0 | 0 | 30 |
| A₁₀, L=17 | 1 | 0 | 27 |
| A₁₁, L=17, ℓ-Rang 1 | 1 | 1 | 26 |
| A₁₁, L=17, ℓ-Rang 2 | 1 | 0 | 27 |

**hergeleitet (Prosa)** — Die letzten beiden Zeilen: ℓ hat Größe 2×2 und konstant unabhängige Spalten. Bei rationalem Rang 1 ist es wieder ein konstanter Vektor mal zwei unabhängige Linearformen; die lineare Syzygie hat Dimension eins. Die Vielfachen der reinen Quadrik kosten weitere drei Dimensionen im kubischen Kern, unabhängig von jener Syzygie nach (6). Bei Rang 2 gibt es keine solche Syzygie. Die Tabelle ist eine notwendige Präsentationsrechnung, keine Realisierbarkeit der Typen.

### 1.3 Verstärkung des Faserverbots

**hergeleitet (Prosa)** — In den Fällen A₉, A₁₀ (beide L) ist die volle Relationsmatrix \(\mathscr R(X)=(F(X),-\ell(X))\) über F(X₀,X₁,X₂) spaltenunabhängig. Bei A₉ gibt es nur die eine nichtnullige Relation. Bei A₁₀,L=18 würde eine rationale Abhängigkeit wegen der zwei unabhängigen ℓ-Spalten zu der formalen linearen Nullsyzygie ℓ₂R₁−ℓ₁R₂=0 führen, im Widerspruch zu (6). Bei A₁₀,L=17 hat die reine Relation keine ℓ-Komponente und die gemischte eine nichtnullige ℓ-Komponente, also sind sie unabhängig. Dasselbe Lemma gilt für A₁₁, wenn die volle Relationsmatrix rational vollen Spaltenrang besitzt; für L=18 ist dies der Schluss von C29 §2.4 (dort 2≠0), hier nicht erneut hergeleitet.

**hergeleitet (Prosa)** — Unter dieser rationalen Unabhängigkeit kann kein nichtnulliger Vektor f∈S von zwei unabhängigen homogenen Linearformen D₁,D₂ annulliert werden. Wähle einen Vertreter Q∈𝓜₂. Dann gilt nach (6) D_i Q=𝓡 A_i mit A_i einem t-Tupel von Linearformen. Kreuzmultiplikation und rationale Unabhängigkeit geben D₂ A₁=D₁ A₂. Da D₁,D₂ teilerfremd sind, ist A_i=D_i c mit konstantem c. Damit Q=𝓡 c, f=0.

\[
\boxed{S\cap F^{\{t:a(t)=P\}}=0\quad\text{für jeden einzelnen a-Punkt P}.}
\tag{9}
\]

**hergeleitet (Prosa)** — Das verstärkt (20) der Vorarbeit, das nur Ω-Fasern und Minimalität behandelte. Für Ω ist hier ohnehin U=0. Der eigentliche neue Nutzen von (9) liegt auf Y: Der Graph Γ:W=S|Y→F^Ω ist auf jedem einzelnen Y-Block W_P injektiv. Sonst wäre ein nichtnulliger Graphvektor ganz auf Y_P getragen. Dieser Schluss für A₁₀ mit L=18 entspricht dem Graphinjektivitätsweg der älteren Arbeiten; die einheitliche Herleitung gilt auch bei L=17. Er wird unten benutzt, um beide Y-Operatoren vollständig aus Ω-Daten zu bestimmen.

## 2. Gemeinsame Normalform und Rangsystem ohne Ausgabevariablen

### 2.1 N1–N6 mit Ergänzung

**hergeleitet (Prosa)** — Fixiere die Eingabebasis entsprechend \(F^m=(F^3\otimes F^3)\oplus F^j\), die ersten neun Koordinaten zu HP₁, die letzten j zu G₀. Für jede Stelle schreibe die beiden rechten Zeilen als p,q. Mit (3) gilt einheitlich

\[
\begin{array}{c|c|c}
&\alpha=(a\ b)&\beta=(p;q)\\\hline
\omega\in\Omega&(a\ b),\ a_0=1,\ a\times b\ne0&
 p=(-b\otimes h,y),\quad q=(a\otimes h,x)\\
t\in Y&(a\ b_0 a),\ a_0=1&
 p=(a\otimes g,y),\quad q=(a\otimes h,x).
\end{array}
\tag{10}
\]

**hergeleitet (Prosa)** — Die neun Koszul-Syzygien auf HP₁ sind die schiefsymmetrischen linearen Summen im ersten Faktor, auch in Charakteristik 2 mit der alternierenden Konvention. Für jeden Generator der t-dimensionalen Relation 𝓡 kommt ein weiterer Syzygienlift hinzu. Denn die formale Multiplikation F³⊗𝓜₁→𝓜₂ hat Kern der Dimension neun (gerade die Koszul-Syzygien), und der tatsächliche Syzygienraum 𝒳 ist das Urbild von 𝓡. Damit dim 𝒳=9+t=m+1. Auf 𝒳 gilt auf allen Stellen

\[
\sum_i a_i q\xi_i=0,\quad
\sum_i a_i p\xi_i=\sum_i b_i q\xi_i=\Theta(\xi),\quad
\sum_i b_i p\xi_i=0.
\tag{11}
\]

**hergeleitet (Prosa)** — Hier ξ_i sind die Eingabekoeffizienten der drei Syzygienzeilen. Weil Θ:𝒳→F^Ω bijektiv ist, wähle Ξ_ω als Urbild der Einheitskoordinate ω. Kontraktion der Brent-Gleichungen liefert die Ausgabe γ_ω=Ξ_ω^T in der üblichen Matrixidentifikation und

\[
\beta_t\gamma_\omega\alpha_t=\delta_{t\omega}I_2.
\tag{12}
\]

**hergeleitet (Prosa)** — Das ist Fables N1 ohne Änderung der Charakteristik oder der Zahl der Ergänzungskoordinaten. Insbesondere sind p_ω und q_ω unabhängig. Für j=1 folgt daraus h_ω≠0: Ohne H-Anteil lägen beide Zeilen in derselben eindimensionalen Ergänzung. Für j=2 kann h_ω=0 zunächst vorkommen, dann müssen x,y in F² unabhängig sein. Der vollständige Θ-Rang bleibt dafür entscheidend.

### 2.2 Exakte binäre Relationsgleichung

**hergeleitet (Prosa)** — Für jede gemischte Relation (7) gilt auf Ω die ganze binäre Identität

\[
\boxed{F_j(sa+tb)\cdot h=\ell_j(sa+tb)\cdot(sx-ty)\quad\text{in }F[s,t]_2.}
\tag{13}
\]

**hergeleitet (Prosa)** — Die Variablen s,t in (13) sind formal und unabhängig vom Scherparameter. Nachrechnung ohne Division durch zwei: Schreibe F_j(X)=Σ_{i≤k}X_iX_k f_{ik}, f_{ik}∈F³. Wähle den dreizeiligen Syzygienlift mit i-ter Zeile ℓ_{j,i}(G₀)−Σ_{k≥i}a_k f_{ik}(H). Die nullte Relation ist (7). Der erste Brent-Fehler null gibt den gemischten Koeffizienten \(\ell_j(b)\cdot x-\ell_j(a)\cdot y=\sum_{i\le k}(a_i b_k+b_i a_k) f_{ik}\cdot h\). Der zweite Fehler null gibt \(-\ell_j(b)\cdot y=F_j(b)\cdot h\). Zusammen genau (13). Die gleiche Rechnung mit ℓ=0 gilt für die reine Relation. Auf Y lauten die Bedingungen

\[
 F_j(a)\cdot h=\ell_j(a)\cdot x,\qquad
 F_j(a)\cdot g=\ell_j(a)\cdot y.
\tag{14}
\]

**hergeleitet (Prosa)** — Für die reine Relation bei L=17 ist F₀=(X₀²,X₁²,X₂²), ℓ₀=0. (13) wird genau h⊥a^[2],b^[2], also h=λ n^[2]. Auf Y ist h,g⊥a^[2]. Damit werden N3/N4 tatsächlich reproduziert, statt sie in unpassende Charakteristiken zu übertragen. Bei L=18 fehlt diese Relation und h ist kein vorgegebener Frobenius-Vektor.

### 2.3 Der Θ-Rang: was die Kubiken leisten und was nicht

**hergeleitet (Prosa)** — Neun Spalten der Θ-Matrix auf Ω sind bis zu einer festen invertierbaren Vorzeichen-/Spaltenkonvention \((n_{\omega,i}h_{\omega,l})_{i,l=0}^2\). Für einen gemischten Generator ist die zusätzliche Spalte in der oben gewählten Dreieckskonvention

\[
 \theta_{\omega,j}=\ell_j(b_\omega)\cdot x_\omega-
 \sum_{i\le k}b_{\omega,i}a_{\omega,k} f_{ik}\cdot h_\omega.
\tag{15}
\]

**hergeleitet (Prosa)** — Bei L=17 ist die zehnte Spalte (reine Relation) bis auf das feste Vorzeichen λ n₀n₁n₂: In Charakteristik 2 gilt \(\sum_i a_i b_i n_i^2=n_0n_1n_2\), durch Expansion von n=a×b. Die neun Koszul-Spalten λ n_i n_l² und diese zehnte Spalte sind sämtliche zehn kubischen Monome. Daher ist der Rang dieser gewichteten Kubikmatrix genau zehn, und mindestens zehn Ω-Stellen haben λ≠0 und mindestens zehn verschiedene projektive Normalen. Zusätzlich sind j gemischte Spalten nötig. Für A₉ sind zehn Kubiken die ganze Θ-Matrix; für A₁₀ und A₁₁ mit L=17 nicht.

**hergeleitet (Prosa)** — Bei L=18 dagegen müssen neun Spalten n_i h_l und t gemischte Spalten zusammen Rang m+1 besitzen. Es gibt keine automatische Gleichsetzung dieser m+1 Spalten mit Kubiken der Normalen. Eine Matrix aus sämtlichen skalaren kubischen Monomen in drei Variablen hat überhaupt nur zehn Spalten. Ihr Rang elf oder zwölf ist daher nicht die richtige notwendige Bedingung für A₁₀ bzw. A₁₁. Die Beiträge von G₀ sind gerade der Grund, weshalb man das Argument für A₉ nicht einfach mit mehr Normalen wiederholen kann.

### 2.4 Exaktes Rangsystem S_m

**hergeleitet (Prosa)** — Bezeichne den 3m-dimensionalen Zeilenraum der Ausgabe-Koeffizientenform mit E_out=F³⊗F^m (hier ohne Ausgabevektoren γ). Für jede Stelle sei

\[
 w=(a\otimes p,a\otimes q,b\otimes p,b\otimes q)\in E_{out}^4,
 \quad \bar w=(a\otimes q,b\otimes q-a\otimes p,-b\otimes p)\in E_{out}^3.
\tag{16}
\]

**hergeleitet (Prosa)** — Die folgende Aussage gilt charakteristikfrei, unabhängig von einem Faserargument. Aus der Minimalität bei der kritischen Länge und den Brent-Gleichungen folgen

\[
\boxed{\operatorname{rk}(w_t)_{t=1}^r=r,\qquad
\operatorname{rk}(\bar w_t)_{t=1}^r=k_s.}
\tag{17}
\]

**hergeleitet (Prosa)** — Umgekehrt implizieren diese beiden Rangbedingungen für beliebige w_t der Produktform (16) die Existenz der Ausgabevektoren für das Verfahren. Denn die lineare Abbildung ν:E_out⁴→E_out³, ν(w)=w̄, hat Kern D={(v,0,0,v):v∈E_out} der Dimension 3m. Sei M=span(w_t). Dann hat M∩D Dimension r−kₛ=3m, also D⊆M. Die Matrixmultiplikation verlangt genau die 3m Standarddiagonalvektoren in D als lineare Kombinationen der w_t. Diese Kombinationen liefern die γ-Spalten durch Gauß-Elimination. Umgekehrt wäre bei einem kritischen Verfahren mit abhängigen w_t ein Summand entfernbar, was Yang widerspricht. D liegt in M, daher hat die Projektion ν(M) Rang r−3m. In Charakteristik 2 sind die Vorzeichen in (16) Fables Pluszeichen.

**hergeleitet (Prosa)** — Als explizites Gleichungssystem für die ganze Familie: wähle 𝓡 der Dimension t mit dem gewünschten reinen H-Kern, die Zeilen in (10), prüfe SC/FE, (13),(14), die Θ-Basisbedingung (15) und (17). Zusätzlich verlange rk(a⊗q)=kₛ sowie die exakten Profilränge aus (2), (5),(6) oder berechne sie nach Rekonstruktion der γ. Die Rangbedingungen lassen sich mit Minoren ausdrücken. Für ein Verfahren in der Familie sind alle diese Bedingungen notwendig; ein Datensatz, der (17) erfüllt, genügt bereits für die Existenz eines kritischen Verfahrens. Die Zusatztests sichern die bezeichnete Familie, nicht erst die Existenz des Verfahrens. Die folgende Fassung erreicht die A-Profilränge durch Konstruktion und ist sparsamer als dieses unmittelbare System.

## 3. Brent auf Y: vollständige Elimination der einzelnen Y-Summanden

### 3.1 Gemeinsamer Raum und die beiden Operatoren

**hergeleitet (Prosa)** — Setze \(\mathcal V=\mathcal X^\perp\subset E_{out}\), mit dim 𝓥=kₛ. Für jede Stelle definiere drei Zeilen

\[
 z=a\otimes q,\qquad l=b\otimes q-a\otimes p,\qquad n^{\mathrm{row}}=-b\otimes p.
\tag{18}
\]

**hergeleitet (Prosa)** — Alle drei liegen in 𝓥. Der von ihnen gebildete Polynomialpfad ist

\[
 (sa+tb)\otimes(sq-tp)=s^2 z+st l+t^2n^{\mathrm{row}}.
\tag{19}
\]

**hergeleitet (Prosa)** — Auf Ω sind die binären Gleichungen (13) gerade die Aussage, dass alle drei Koeffizienten in 𝓥 liegen. Auf Y folgt dies aus (14). Die Zeilen \(b_\omega\otimes q_\omega+\mathcal V\) bilden eine Basis von E_out/𝓥 genau dann, wenn die Θ-Matrix in (15) invertierbar ist. Das ist ein weiterer Weg, den Θ-Rang ohne Wahl der Syzygienlifts zu prüfen.

**hergeleitet (Prosa)** — Sei Zmat die Matrix der z-Zeilen, Lmat und Nmat die Matrizen der l- bzw. n^row-Zeilen (nicht zu verwechseln mit dem Raum Z=F^Ω). Dann col Zmat=S=K′ und col Lmat,col Nmat⊆K′, nach den Brent-Gruppen. Somit gibt es eindeutig bestimmte Endomorphismen T,N von 𝓥 mit

\[
Tz_t=l_t,\qquad Nz_t=n_t^{\mathrm{row}}\quad(t\in Y\cup\Omega).
\tag{20}
\]

**hergeleitet (Prosa)** — Denn jede lineare Relation der Zeilen z annihiliert die Spalten von Zmat und damit auch die beiden anderen Spaltenräume. Dies ist der direkte globale Konsistenztest auf Ω allein: Die Matrix der z_ω und die horizontale Verkettung [Zmat_Ω | Lmat_Ω | Nmat_Ω] müssen denselben Zeilenrang haben. Dieser Test prüft noch keine Y-Faser.

### 3.2 Blockzerlegung und quadratisches Eigenproblem

**übernommen (Quelle)** — W=K′|Y ist a-invariant, da C=K′⊕F^Ω a-invariant ist. Aus T8 und (2) folgt \(F^Y=W\oplus\beta W\) mit β=b₀|Y. Für jeden verschiedenen a-Punkt P auf Y sei Y_P die entsprechende Faser und W_P=W∩F^{Y_P}. Dann W=⊕ W_P. Die direkte Summe mit βW zerfällt ebenfalls nach diesen Fasern, daher |Y_P|=2d_P, d_P=dim W_P. Dies ist die bekannte Y-Struktur aus den älteren Arbeiten.

**hergeleitet (Prosa)** — In der dualen Zeilenform setze \(X_P=\operatorname{span}\{z_t:t\in Y_P\}\subset\mathcal V\). Weil die Restriktion von K′ nach Y injektiv ist, spannen die Y-Zeilen die ganze 𝓥; die W-Zerlegung dualisiert zu \(\mathcal V=\bigoplus_P X_P\), dim X_P=d_P. Die möglichen Räume liegen in

\[
\begin{aligned}
\mathcal V_P&=\{P\otimes(P\otimes h,x):F_j(P)\cdot h=\ell_j(P)\cdot x\ \forall j\},\\
X_P&\subseteq\mathcal V_P.
\end{aligned}
\tag{21}
\]

**hergeleitet (Prosa)** — P ist für tatsächliche Y-Daten mit P₀=1 normiert. (21) enthält bereits die neun Koszul-Bedingungen. Die beiden Operatoren T,N erhalten jedes X_P. Zur Nachrechnung in der Spaltenform: auf Y ist l=βz−a⊗p und n^row=−β(a⊗p), folglich β²z=βl−n^row. Für f=Zmat_Y v∈W ist die Zerlegung β²f=−Nmat_Y v+βLmat_Y v bezüglich W⊕βW eindeutig. Die so definierten Spaltenoperatoren kommutieren mit allen a-Multiplikationen auf W, weil β mit diesen kommutiert und W a-invariant ist. Dual erhält man genau T,N aus (20) und deren Blockinvarianz auf X_P.

**hergeleitet (Prosa)** — Auf einer Y-Stelle folgt deshalb

\[
 (\beta_t^2 I-\beta_t T_P+N_P)z_t=0,
 \qquad T_P=T|_{X_P},\quad N_P=N|_{X_P}.
\tag{22}
\]

**hergeleitet (Prosa)** — Definiere die Begleitmatrix auf X_P⊕X_P durch

\[
\boxed{\mathcal C_P=\begin{pmatrix}0&I\\-N_P&T_P\end{pmatrix}.}
\tag{23}
\]

**hergeleitet (Prosa)** — Die Paare (z_t,β_t z_t) für t∈Y_P bilden eine Basis von X_P²: Dies ist die duale Fassung von W_P⊕βW_P=F^{Y_P}. Sie sind Eigenvektoren der Matrix (23) zu den Eigenwerten β_t. Also muss die Begleitmatrix über F diagonalisierbar sein; bei Suche über den algebraischen Abschluss genügt, dass ihr Minimalpolynom keine mehrfachen Nullstellen hat. Verschiedene Eigenwerte sind nicht notwendig, wenn der Eigenraum die erforderliche Multiplizität besitzt. Diese Präzisierung ist wichtig bei mehrdimensionalen Fasern.

### 3.3 Umkehrung: vollständiger Ersatz der Y-Summanden

**hergeleitet (Prosa)** — Das folgende System verwendet keine einzelnen Y-Summanden, keine Ausgabevektoren und, in den Fällen von (9), keine freien Operatoren. Seine Daten sind (a) die Relationsmatrix 𝓡, (b) die m+1 Ω-Zeilen der Normalform (10), (c) eine Menge verschiedener Y-Punkte P und Räume X_P⊆𝓥_P. Prüfe:

1. 𝓡 hat Dimension t und den gewünschten reinen quadratischen H-Kern. Definiere 𝒳 als das Urbild von 𝓡 im formalen linearen Syzygienraum und 𝓥=𝒳^⊥. Auf Ω gilt (13), a₀=1, a×b≠0; die Ω-Zeilen b⊗q mod 𝓥 bilden eine Basis.
2. Die Räume X_P sind nichtnullig und 𝓥=⊕ X_P. Sei pr_P die zugehörige Projektion. Für jeden P existieren T_P,N_P auf X_P mit

\[
T_P\operatorname{pr}_P z_\omega=\operatorname{pr}_P l_\omega,
\quad N_P\operatorname{pr}_P z_\omega=\operatorname{pr}_P n_\omega^{\mathrm{row}}\qquad(\omega\in\Omega).
\tag{24}
\]

3. Jede Begleitmatrix (23) besitzt eine Eigenbasis (über dem gewählten Körper, gegebenenfalls nach Erweiterung). Falls ein SC/FE-Rahmen verlangt wird, ergänze die FE-Gleichheitsbedingungen an den a-Punkten: keine gemeinsame Ω-/Y-Faser, gleiche normierte α auf einer mehrfachen Ω-Faser. Die Y-Punkte dürfen von Anfang an entsprechend gewählt werden.

**hergeleitet (Prosa)** — Notwendigkeit wurde in §§2–3.2 hergeleitet. Zur Hinlänglichkeit: Wähle auf jedem X_P² eine Eigenbasis der Begleitmatrix. Jeder Nichtnull-Eigenvektor hat die Form (z,β z) mit z≠0. Erzeuge daraus eine Y-Stelle mit a=P, b=β P, und q,p eindeutig aus

\[
 P\otimes q=z,\qquad P\otimes p=\beta z-T_P z.
\tag{25}
\]

**hergeleitet (Prosa)** — Wegen (21) und der Blockinvarianz besitzen beide q,p genau die Y-Form aus (10). Die erzeugte Stelle hat l=T_P z und n^row=N_P z nach (22). Damit liegen für alle Stellen die drei Zeilen (18) in demselben Graphen der beiden globalen Endomorphismen T=⊕T_P,N=⊕N_P auf 𝓥. Da die Y-z die ganze 𝓥 spannen, hat die Matrix der w̄-Zeilen exakt Rang kₛ. Die Y-Paare (a⊗q,b⊗q) bilden eine Basis von 𝓥². Eine Relation unter allen w-Zeilen würde nach Projektion auf b⊗q mod 𝓥 wegen der Θ-Basisbedingung zunächst alle Ω-Koeffizienten null machen und danach wegen der Y-Paarbasis alle übrigen Koeffizienten. Also rk w=r. (17) liefert die Ausgabevektoren. Es gibt genau 2Σ d_P=2kₛ Y-Zeilen und m+1 Ω-Zeilen, also r=5m−1.

**hergeleitet (Prosa)** — Auch die bezeichneten Profilränge folgen für diesen skalierten Rahmen: K′=col Zmat, weil die Ausgabe Γ die drei Störspalten aus (16) annihiliert und dim K′=kₛ. S=K′, U=0 aus dem Y-Rang. Die direkte Y-Blockzerlegung impliziert C|Y=W, also dim C≤kₛ+|Ω|=3m; die Brent-Zerlegung K′⊕Θ(J³₀)⊆C erzwingt Gleichheit, somit g=d=0. Die ersten neun q-Spalten sind h_l,a₁h_l,a₂h_l; alle m q-Spalten sind unabhängig, weil aus den Brent-Gleichungen Σ ξ_i q_i=0 nur ξ=0 folgt. Also dim H≥3. Wegen D=0 (hier W⊕βW=F^Y,U=0) gilt ψ=0 auf H und u_i=0; das lineare Kernlemma (6) der Vorarbeit gibt 3 dim H≤m≤11, mithin dim H=3. Aus ψ(a_i h)=−c_i h für h∈V₀ folgt V₀=0. e=0 und h*=m−8 folgen aus den Dimensionsidentitäten. Der gewünschte L-Wert ist durch den reinen Teil von 𝓡 festgelegt, denn die Auswertung von 𝓜₂ hat Rang kₛ und enthält 𝓡 im Kern. Damit ist das System exakt für solche skalierten A-Rahmen und insbesondere notwendig für die bewegte Familie und hinreichend für ein kritisches Verfahren. Soll der konkrete generische `Moves`-Rahmen selbst zusätzlich geprüft werden, kann man die rekonstruierte Zerlegung scheren und die Profilränge rational in z testen; diese zusätzliche Prüfung ist für die Existenz eines Verfahrens der Länge r nicht erforderlich.

### 3.4 Eindeutigkeit der Operatoren und kleinste lokale Tests

**hergeleitet (Prosa)** — In den Fällen mit (9), insbesondere A₁₀ bei 2≠0, gilt notwendig

\[
\boxed{\operatorname{span}\{\operatorname{pr}_P z_\omega:\omega\in\Omega\}=X_P.}
\tag{26}
\]

**hergeleitet (Prosa)** — Andernfalls wähle ein nichtnulliges Funktional auf X_P, das alle projizierten Ω-Zeilen annihiliert, und setze es auf allen anderen Blöcken null fort. Die Auswertung dieses Funktionals auf allen z_t ergibt einen Nichtnullvektor in K′ mit Ω-Anteil null und Y-Träger ausschließlich auf P. Das widerspricht (9). Die Herleitung benötigt weder vollständige gute Graphlage noch einen der Haushalte t=8,9 aus C22.

**hergeleitet (Prosa)** — Somit sind T_P,N_P in (24) eindeutig bestimmt. In Spaltenkoordinaten auf X_P schreibe Z_P,L_P^{data},N_P^{data} für die d_P×(m+1)-Matrizen der projizierten Daten. Der lokale Test lautet

\[
\operatorname{rk} Z_P=d_P,\quad
\operatorname{rk}\begin{bmatrix}Z_P\\ L_P^{data}\\N_P^{data}\end{bmatrix}=d_P.
\tag{27}
\]

**hergeleitet (Prosa)** — Wenn (27) gilt, löse T_P Z_P=L_P^{data} und N_P Z_P=N_P^{data}; dann nur noch (23) prüfen. Falls (9) nicht zur Verfügung steht, darf (26) nicht als notwendige Bedingung unterstellt werden. In diesem Fall behalten (24) ihre allgemeine, exakte Bedeutung mit möglicherweise freien Fortsetzungen der Operatoren auf ein Komplement. Das ist der einzige Unterschied in der Block-Suchform.

## 4. A₁₀ in Charakteristik ≠2: Kubik, lokale Normalen und konkrete Grenze des Ausschlusses

### 4.1 Kanonische gemischte Relationen

**hergeleitet (Prosa)** — Da ℓ₁,ℓ₂ unabhängige Linearformen sind, können die homogenen Koordinaten so gewählt werden, dass ℓ₁=X₁, ℓ₂=X₂ und ihr Basispunkt P*=(1,0,0) ist. Wähle X₀ außerhalb ihrer Spanne und nichtnull an den endlich vielen tatsächlichen a-Punkten und an P*. Das ist nach Körpererweiterung möglich. Der entsprechende gemeinsame linke Basiswechsel ist zulässig: q_H transformiert im ersten H-Produkt-Faktor ebenso wie a, und bei Normierung des neuen a₀ wird h mit dem gemeinsamen Normierungsfaktor multipliziert, sodass (10) und die homogenen Relationen erhalten bleiben. Der Ergänzungsvektor darf um ein Element von HP₁ verändert werden. Das entspricht der Eichung F_i↦F_i+ℓ_i B mit B einer H-wertigen Linearform. Das Invariant ist κ=X₂F₁−X₁F₂.

**hergeleitet (Prosa)** — Umgekehrt ist jedes κ mit κ(P*)=0 eindeutig bis zu dieser Eichung darstellbar. Eine explizite Wahl: F₁ enthält nur die Monome, die nicht durch X₁ teilbar sind; setze X₂F₁ gleich dem Teil von κ ohne X₁ und F₂=(X₂F₁−κ)/X₁. Das sind 27 skalare Koeffizienten für κ (drei kubische Komponenten, jeweils neun Monome außer X₀³); κ≠0 ist erforderlich. Die frühere 36-Koeffizienten-Darstellung von F₁,F₂ hat neun Eichfreiheiten. Weitere H- und Koordinatenbasiswechsel können ausgenutzt werden, sind aber zur exakten Prüfung nicht nötig.

### 4.2 Konkrete Ω- und Y-Filter aus κ

**hergeleitet (Prosa)** — Für jede Ω-Rohgerade L=ℙ span(a,b) gilt nach (13)

\[
 \kappa|_L\cdot h=0.
\tag{28}
\]

**hergeleitet (Prosa)** — Falls L nicht durch P* läuft, sind ℓ₁|L,ℓ₂|L teilerfremde binäre Linearformen. (28) ist dann äquivalent zur Existenz einer eindeutigen binären Linearform G mit F_i|L·h=ℓ_i|L·G. Ihre Werte G(a)=x, G(b)=−y geben die Ergänzungskoordinaten. Falls L durch P* läuft, sind die beiden ℓ-Einschränkungen proportional (eine kann null sein), aber nicht beide null. Zusätzlich zu (28) muss die entsprechende F-Quadrik am Basispunkt verschwinden, damit die Division durch die nichtnullige ℓ-Einschränkung zulässig ist. Der universelle Test ohne Fallunterscheidung ist die 6×5-Matrix aus den drei Koeffizienten der beiden Gleichungen (13) in den fünf Unbekannten (h₀,h₁,h₂,x,y). Ihr Kern projiziert injektiv auf h, weil h=0 in (13) wegen mindestens einer nichtnulligen ℓ-Einschränkung G=0 erzwingt. Die Geraden müssen einen nichtnulligen Kern haben. Die mögliche Anzahl Ω-Stellen mit derselben Rohgeraden ist höchstens die Dimension dieses lokalen Lösungsraums: ihre Θ-Zeilen hängen linear von der Lösung ab, für eine andere Basis a,b derselben Geraden bis auf einen nichtnulligen Determinantenfaktor. Das folgt auch direkt aus (11), wenn man (a,q),(b,−p) gleichzeitig umbasisiert.

**hergeleitet (Prosa)** — Auf Y gibt (21) die exakten lokalen Obergrenzen

\[
\dim\mathcal V_P=\begin{cases}
2,&P\ne P_*,\ \kappa(P)\ne0,\\
3,&P\ne P_*,\ \kappa(P)=0,\\
4-\operatorname{rk}\big(F_1(P_*),F_2(P_*)\big),&P=P_*.
\end{cases}
\tag{29}
\]

**hergeleitet (Prosa)** — Im letzten Rang werden die beiden H-wertigen Quadrikwerte als Zeilen verwendet. Für P≠P* kann x eliminiert werden, und nur die skalare Gleichung κ(P)·h=0 bleibt. Am Basispunkt ist x frei. Also ist d_P≤dim 𝓥_P, und Σ d_P=19. Im regulären Zweig sind die Y-Begleitmatrizen höchstens 4×4, selbst am Basispunkt höchstens 8×8. Das Minimalitäts-/Faserverbot (9) liefert (26), somit die eindeutige Operatorprüfung (27), nicht nur eine geometrische Zählung. Die übrigen Bedingungen sind die gleichzeitige direkte Zerlegung der 19 Dimensionen und die Verträglichkeit der beiden Operatoren für alle elf Ω-Zeilen.

### 4.3 Was beim Ausschluss fehlt — ein exakter lokaler Gegenbefund

**hergeleitet (Prosa)** — Die Ω-Bedingungen sind für sich verträglich. Beispiel über GF(7), ℓ₁=X₁, ℓ₂=X₂, die drei Komponenten von κ sind

\[
\begin{aligned}
\kappa_0&=(2X_1+X_2)(5X_1+X_2)(X_0+3X_1+5X_2),\\
\kappa_1&=(4X_1+X_2)(3X_1+X_2)(X_0+X_1+X_2),\\
\kappa_2&=(2X_1+X_2)X_2(X_0+5X_1+2X_2).
\end{aligned}
\tag{30}
\]

**hergeleitet (Prosa)** — Mit der in §4.1 beschriebenen Eichung liefert der ausgeführte Anhang A elf unabhängige Θ-Zeilen aus den lokalen binären Kernen, Koszul-Rang neun. Die drei Komponenten von κ haben keinen gemeinsamen Faktor, wie an den drei Faktorisierungen ablesbar ist. Der erste gewählte lokale Rahmen hat einen zu kleinen Z-Rang; unabhängige lokale Verschiebungen a↦a+t_ω b, x↦x−t_ω y, bei festem b,y,h liefern dagegen elf verschiedene a-Punkte und Z-Rang elf. Die binären Identitäten und Θ-Zeilen bleiben bei jeder solchen lokalen Umparametrisierung erhalten (b⊗(q−t_ω p) mod 𝓥=b⊗q mod 𝓥). Es handelt sich um freie Wahl der **lokalen** Daten, nicht um erlaubte unabhängige Scherungen eines schon vorhandenen vollständigen Verfahrens. Damit ist auch die notwendige globale Zeilen-Konsistenz aus (20) auf Ω erfüllt.

**offen** — Es fehlt für dieses Beispiel und für die allgemeinen zulässigen Ω-Daten eine Y-Zerlegung (21),(24),(23). Die obige Rechnung ist kein Gegenbeispiel zur Hopcroft–Kerr-Aussage und kein Nachweis der Verträglichkeit der Y-Bedingungen. Sie widerlegt lediglich einen möglichen Ausschluss aus den angegebenen binären Relationen, der Primitivität der Kubik, der vollen Θ-Auswertung und der Ω-Zeilen-Konsistenz allein. Für einen Ausschluss muss mindestens eine zusätzliche globale Bedingung an Y (oder eine andere bisher nicht geprüfte Brent-Folge) verwendet werden.

## 5. A₁₁ in Charakteristik ≠2

**hergeleitet (Prosa)** — Die gleiche Konstruktion (10)–(27) gilt mit j=2, t=3, dim 𝓥=21 und zwölf Ω-Zeilen. Die drei gemischten binären Relationen ergeben pro Ω-Stelle ein lineares System von neun Gleichungen in sieben Unbekannten h∈F³,x,y∈F². Auf Y lautet das lokale Budget d_P≤5−rk 𝓡(P). Bei rationalem ℓ-Rang zwei und von null verschiedenem Zweierminor auf L können die beiden Ergänzungsformen nach Wahl zweier Gleichungen durch Cramer im binären Bruchkörper bestimmt werden; die dritte Gleichung und die polynomiale Teilbarkeit (Grad eins) sind zusätzliche Tests. Bei Rangabfall auf L muss der volle lineare Kern benutzt werden. Diese Fassung schließt H-inaktive Stellen nicht stillschweigend aus: Bei h=0 müssen x,y unabhängig und sämtliche drei ℓ-Relationen binär erfüllt sein.

**übernommen (Quelle)** — C29 §2 liefert für L=18 und 2≠0 den vollen rationalen Rang der gemischten Matrix und die Graphinjektivität auf einzelnen Y-Fasern; die Haushalte aus C29 §§2–4 und Fables/Astras spätere inverse Paarrechnung bleiben zusätzliche notwendige Bedingungen. Ich habe deren vollständige Klassifikation hier nicht wiederholt. Im vollständig guten Haushalt entsprechen die Ω-Operator-Daten dem früheren konstanten Graphsystem; das neue System (24) erfasst zugleich auch die nicht vollständig guten Haushalte, ohne Inzidenz oder Geradenträger für eine schlechte Graphzeile zu unterstellen.

**offen** — Der größere Ergänzungskanal bringt mehr gemischte Beziehungen, aber auch zusätzliche Freiheitsgrade in den lokalen binären Lösungen und den Y-Blöcken. Die in §1.2 genannten HP₃-Ränge erzwingen keinen Widerspruch zu dim C=33. Der direkte Profilweg beseitigt das inverse Rangproblem von Fable nicht; er ersetzt es durch die exakte globale Blockexistenzfrage. In §7 ergibt sich ein zusätzlicher kleiner Mischrangtest für den rang-eins-Typ der ℓ-Matrix.

## 6. Charakteristik 2, L=17: neue Normalenfilter

### 6.1 A₁₀: eine notwendige quadratfreie Quartik

**hergeleitet (Prosa)** — In diesem Zweig gibt es genau eine reine Frobeniusrelation und eine gemischte Relation mit ℓ≠0. Auf Ω ist h=λ n^[2], und λ≠0 an jeder der elf Stellen wegen der Unabhängigkeit von p,q aus (12) und j=1. Daher ist der Rang der gewöhnlichen, ungewichteten Kubikmatrix der elf projektiven Normalen zehn (Zeilenskalierung durch λ ändert den Rang nicht). Für die folgende homogene Rechnung wähle Koordinaten mit ℓ=X₀ und Basis von H kompatibel zur Frobeniusrelation. Diese Koordinatenwahl verlangt keine neue SC-Normierung mit ℓ(a)≠0: Es ist eine homogene Rechnung; die Frobeniusbasis transformiert dual zur quadrierten Koordinatenmatrix.

**hergeleitet (Prosa)** — Nach Eichung um ℓ-Vielfache hat jede Komponente der gemischten Quadrik die Form

\[
F_i|_{X_0=0}=A_i X_1^2+B_i X_1X_2+C_i X_2^2.
\]

**hergeleitet (Prosa)** — Für eine Ω-Gerade n·X=0 mit n nicht proportional zu ℓ ist ihr Schnitt mit ℓ=0 der Punkt (0,n₂,n₁). Die binäre Relation (13) verlangt dort F(n-Schnitt)·n^[2]=0. Bei n proportional zu ℓ ist der folgende Ausdruck ohnehin null, und zusätzlich muss F·n^[2] auf der ganzen Geraden ℓ=0 verschwinden. Somit gilt auf sämtlichen elf Normalen

\[
\boxed{D(n)=\sum_{i=0}^2 n_i^2(A_i n_2^2+B_i n_1n_2+C_i n_1^2)=0.}
\tag{31}
\]

**hergeleitet (Prosa)** — Über einer algebraischen Erweiterung, in der die Koeffizienten Quadratwurzeln besitzen, ist dies eine sehr spezielle Quartik

\[
 D(n)=Q(n)^2+n_1n_2 R(n)^2,
\quad Q(n)=\sum_i n_i(\sqrt{A_i}n_2+\sqrt{C_i}n_1),
\quad R(n)=\sum_i\sqrt{B_i}n_i.
\tag{32}
\]

**hergeleitet (Prosa)** — D kann nicht identisch null sein: In der Expansion von (31) sind außer dem doppelt auftretenden Monom n₁²n₂² alle neun Beiträge monomial verschieden. Aus D=0 folgt B_i=0 für alle i, A₀=C₀=C₁=A₂=0 und A₁=C₂. Daher ist F mod ℓ ein konstantes Vielfaches von (0,X₁²,X₂²). Subtraktion des entsprechenden Vielfachen der reinen Frobeniusrelation macht F durch ℓ teilbar. Die gemischte Relation lautet dann ℓ(a)(g₀−B(a)·h)=0, mit B einer H-wertigen Linearform und g₀ dem Ergänzungsvektor. Der Klammervektor liegt in J und ist wegen G₀∩HP₁=0 nichtnullig. K35a widerspricht einem solchen linearen Annullator.

**hergeleitet (Prosa)** — Ferner muss D über dem algebraischen Abschluss quadratfrei sein. Hätte die nichtnullige homogene Quartik einen mehrfachen irreduziblen Faktor, hätte das Produkt ihrer verschiedenen irreduziblen Faktoren Grad höchstens drei. Dieses Produkt verschwindet auf allen Normalen. Durch Multiplikation mit einer beliebigen nichtnulligen Form ergänzenden Grades entstünde eine nichtnullige Kubik, die an allen Normalen verschwindet. Das widerspricht dem Rang zehn der Kubikmatrix. Insbesondere R≠0 in (32); sonst wäre D ein Quadrat. Dieser Filter benutzt die volle Kubik-Auswertung und die Ergänzungsrelation zugleich. Er ist stärker als die bloße Forderung, dass wenigstens zehn Normalen aktiv sind.

**hergeleitet (Prosa)** — Eine weitere konkrete Einschränkung: Für einen festen Quotientenwert (n₁:n₂) mit (n₁,n₂)≠(0,0) enthält D nur n₀², nicht n₀-linear. Wenn dessen Koeffizient A₀ n₂²+B₀n₁n₂+C₀n₁² nicht null ist, gibt es höchstens einen projektiven Normalenpunkt über diesem Wert (Frobenius-Injektivität). Ist dieser Koeffizient als binäre Quadrik nicht identisch null, bleiben höchstens zwei Ausnahmequotientenwerte. Ist er identisch null, hängt D nur von n₁,n₂ ab; die Normalen müssen dann auf höchstens vier Geraden durch den Normalenpunkt (1,0,0) liegen. Diese Alternativen sind exakte zusätzliche Filter, aber noch kein Widerspruch.

### 6.2 Lokales Modell, das auch die Quartik-Bedingung erfüllt

**hergeleitet (Prosa)** — Wähle ℓ=X₀, F=(X₁²,X₁X₂,X₂²) in der Frobeniusbasis. Dann lautet D=n₂[n₂(n₀+n₁)²+n₁³]. Diese Quartik ist quadratfrei: Der Klammerfaktor ist nicht durch n₂ teilbar, und seine partiellen Ableitungen nach n₁,n₂ sind n₁²,(n₀+n₁)²; ein mehrfacher Faktor müsste beide teilen, deren gcd eins ist. Über GF(16) wähle neun unabhängige Kubik-Auswertungszeilen auf der Komponente n=(t²+t³,t²,1), dazu (0,1,0),(1,1,0). Der tatsächlich ausgeführte Anhang B liefert den Kubikrang zehn und den gemeinsamen Θ-Rang elf, einschließlich der binären gemischten Relation. Nach lokalen Verschiebungen ist auch der Z-Rang elf und die a-Punkte sind verschieden. Die genaue Feldarithmetik und die gewählten Daten stehen im Anhang.

**offen** — Es fehlen wiederum die Y-Daten. Die Quartik aus (31) schließt A₁₀ nicht allein aus; auch eine reduzible quadratfreie Quartik kann die verlangten Ω-Ränge tragen. Es wäre unzulässig, aus der Kubik-Rangbedingung pauschal Irreduzibilität von D oder das Nichtvorhandensein mehrerer Geradengruppen zu folgern. Der Gewinn ist ein niedriggradiger und gut prüfbarer Filter für die gemeinsame Suche.

### 6.3 A₁₁: binäre Divisibilität und ein neuer bedingter Ausschluss

**hergeleitet (Prosa)** — Bei L=17 und j=2 gibt es die reine Quadrik und zwei gemischte Relationen. Auf Ω sind mindestens zehn Stellen aktiv, mit mindestens zehn verschiedenen Normalen. Für eine aktive Stelle setze h=λ n^[2]. Ist det ℓ|L nicht identisch null, bestimme die beiden binären Ergänzungsformen durch Adjunkte und Division durch det ℓ^T|L. Die Zähler sind binär-kubisch, der Nenner binär-quadratisch; sie müssen exakt durch den Nenner teilbar sein, mit linearem Quotienten. Die Prüfung umfasst auch mehrfache Nullstellen des Nenners. Bei det ℓ|L=0 verwende das vollständige binäre lineare System, einschließlich der reinen Relation. Auf H-inaktiven Stellen muss die Θ-Zeile allein von den zwei gemischten Spalten kommen; es gibt insgesamt höchstens zwei solche Stellen. Der volle gemeinsame Θ-Rang verhindert, dass die beiden p,q dort proportional sind.

**hergeleitet (Prosa)** — Rang-eins-Typ von ℓ: Nach §1.2 entsteht eine zusätzliche reine H-Kubik κ, die nicht im Raum F₀𝒫₁ liegt. Für jede aktive Ω-Gerade gilt κ(X)·n^[2]=0 auf der Geraden. Zugleich gilt n^[2]·X^[2]=0 dort. An einem Schnittpunkt P zweier verschiedener aktiver Geraden sind ihre quadrierten Normalen unabhängig. Ihr gemeinsamer Orthogonalraum ist eindimensional; darin liegen κ(P) und P^[2]. Also verschwindet die H-wertige Quintik

\[
\mathcal D(X)=\kappa(X)\times X^{[2]}
\tag{33}
\]

**hergeleitet (Prosa)** — an sämtlichen paarweisen Schnittpunkten aktiver Geraden. Hat eine aktive Gerade mindestens sechs verschiedene solche Schnittpunkte, verschwindet jede binäre Quintik-Komponente von 𝓓 identisch auf ihr. Gibt es mindestens sechs solche Geraden, muss 𝓓 identisch null sein (sechs verschiedene Linearformen teilen jede Quintik-Komponente). Dann ist κ rational proportional zu X^[2]; wegen gcd(X₀²,X₁²,X₂²)=1 ist der Proportionalitätsfaktor eine polynomiale Linearform. Das widerspricht κ∉F₀𝒫₁ und (6).

\[
\boxed{\text{Im Rang-eins-Typ von A}_{11},L=17,\text{ gibt es höchstens fünf aktive Geraden}\
\text{mit jeweils mindestens sechs verschiedenen Schnittpunkten mit anderen aktiven Geraden.}}
\tag{34}
\]

**hergeleitet (Prosa)** — Dies schließt insbesondere allgemeine Geradenlagen in diesem Typ aus. Da es mindestens zehn verschiedene aktive Geraden gibt, muss jede noch zulässige Lage eine erhebliche Konkurrenz von Schnittpunkten aufweisen. Ich behaupte nicht, dass die Kubik-Auswertung zehn allein (34) verletzt; hochkonkurrente endliche projektive Lagen sind gerade zu prüfen. Der Test lässt sich durch Normalen-Kreuzprodukte und projektive Gleichheit ohne Suche nach γ berechnen.

## 7. Brücke A₉ ↔ A₁₀ ↔ A₁₁: exakte Restriktion und Mischrang

**hergeleitet (Prosa)** — Eine Subraumrestriktion auf rechte Eingabekoordinaten ist immer zulässig; die entsprechenden Ausgabe-Spalten werden mitprojiziert. Für einen ausgewählten Eingaberaum F^{m'} sei pr die lineare Projektion E_out→F³⊗F^{m'} in der gewählten Eingabebasis. Schreibe \(\mathcal K_{pr}=\ker(\operatorname{pr}|_{\mathcal V})\) und

\[
\delta_{pr}=\operatorname{rk}\left(\begin{bmatrix}\operatorname{pr}\,T\\\operatorname{pr}\,N\end{bmatrix}\Big|_{\mathcal K_{pr}}\right).
\tag{35}
\]

**hergeleitet (Prosa)** — Die projizierten Störzeilen sind (pr z_t,pr T z_t,pr N z_t). Weil z_t die ganze 𝓥 spannen, hat ihr Rang exakt

\[
 \operatorname{rk}\bar w^{pr}=\dim\operatorname{pr}(\mathcal V)+\delta_{pr}.
\tag{36}
\]

**hergeleitet (Prosa)** — Nach Projektion der Produktzeilen liegt der ganze diagonale Zielraum der Dimension 3m' in ihrer Spanne, da dies schon für die ursprünglichen Produktzeilen gilt. Also hat diese Spanne Dimension 3m'+rk w̄^{pr}. Wähle aus den projizierten (weiterhin rang-eins-)Produktzeilen eine Basis ihrer Spanne und rekonstruiere damit die Ausgaben. Folglich

\[
\boxed{R_F(\langle3,2,m'\rangle)\le3m'+\dim\operatorname{pr}(\mathcal V)+\delta_{pr}.}
\tag{37}
\]

**hergeleitet (Prosa)** — Das ist keine Annahme der Additivität des Tensorrangs. Es benutzt nur Restriktion und Auswahl einer Basis aus vorhandenen rank-one Produktzeilen. Es ist auch der Grund, warum die bloße Projektion der 𝓡-Relationen nicht ohne Prüfung von δ_pr ausreicht: Die drei projizierten Störblöcke können zusammen größeren Rang besitzen als der erste projizierte Block.

### 7.1 Projektion auf den H-Produktblock

**hergeleitet (Prosa)** — Für m'=9 ist dim pr(𝓥)=L, denn der reine H-Kern ist genau der Annihilator dieser Projektion im symmetrischen H-Block. Bei L=17 hat 𝓚_pr Dimension kₛ−17=2(m−9). (37) gibt

\[
 R_F(\langle3,2,9\rangle)\le44+\delta_H,\qquad 0\le\delta_H\le2(m-9).
\tag{38}
\]

**hergeleitet (Prosa)** — Insbesondere folgt aus einem A₁₀- oder A₁₁-Verfahren mit L=17 und δ_H=0 ein Verfahren der Länge genau 44 für m=9 (Yang), also ein A₉-Fall nach der vorhandenen Restliste. Die Bedingung δ_H=0 ist exakt die gemeinsame Invarianz des reinen Ergänzungskerns 𝓚_pr unter T,N. Sie kann durch einen einzigen gestapelten Matrixrang geprüft werden. Dies ist eine neue, kurze bedingte Brücke. Sie benötigt nicht zusätzlich, dass die Projektion der Y-Punktblöcke eine direkte Summe bildet.

**hergeleitet (Prosa)** — Ein hinreichender Spezialfall für A₁₀,L=17: 𝓚_pr besteht aus den reinen G₀-Zeilen a⊗x mit ℓ(a)x=0, also ist sie zweidimensional. Falls zwei verschiedene eindimensionale Y-Blöcke ganz darin liegen, spannen sie den Kern (verschiedene projektive Punkte geben unabhängige G-Zeilen), und beide Operatoren erhalten ihn. Dann δ_H=0. Allgemein muss der Kern aber nicht durch solche Blöcke erzeugt werden; er kann eine quer über mehreren Blöcken liegende Ebene sein, oder ein Teil eines größeren Blocks, den T,N mischen. Die Invarianz ist nicht aus der Präsentation allein hergeleitet.

**hergeleitet (Prosa)** — Bei L=18 gibt die analoge Rechnung 45+δ_H, also selbst bei δ_H=0 keinen Widerspruch zur vorhandenen m=9-Schranke in anderer Charakteristik. Das erklärt einen weiteren grundlegenden Unterschied der beiden L-Zweige. Die Projektion auf neun Eingabekoordinaten ist nicht automatisch ein kürzeres Verfahren unterhalb des bekannten Rangs.

### 7.2 Zusätzlicher Test für A₁₁ mit ℓ-Rang eins

**hergeleitet (Prosa)** — Falls die gemischten ℓ-Spalten rational Rang eins besitzen, liegen sie nach konstantem Wechsel der beiden Ergänzungskoordinaten alle in demselben G₀-Kanal (vgl. §1.2). Behalte bei der Restriktion genau den H-Block und diesen Kanal, also m'=10. Sämtliche drei Relationen von A₁₁ bleiben auf diesen Koordinaten sichtbar; der Raum der ersten Störzeilen hat dort Dimension 18+3−3=18. Begründung: Der Annihilator der Projektion entspricht genau den Syzygien auf den beibehaltenen Eingabekoordinaten; diese sind die neun H-Koszul-Syzygien und die drei Relationslifts. Daher ist dim pr(𝓥)=18, und 𝓚_pr hat Dimension 3. Aus (37) und Yang für m'=10 folgt

\[
49\le48+\delta_{pr},\qquad
\boxed{\delta_{pr}\ge1.}
\tag{39}
\]

**hergeleitet (Prosa)** — Also ist der unbenutzte Ergänzungskanal nicht invariant unter beiden Operatoren. Dieser Ausschluss des entkoppelten Rang-eins-Typs gilt sowohl bei L=17 als auch bei L=18, charakteristikfrei, unter der genannten ℓ-Rang-eins-Annahme. Er benötigt nicht die späteren D_inv- oder Rohsteigungshaushalte. Für δ_pr>0 bleibt die Möglichkeit einer echten Kopplung.

**offen** — Ein Rückschluss von einem zukünftigen Ausschluss bei m=10 oder 11 auf A₉ wäre nur mit einer Verlängerungskonstruktion sinnvoll. Eine solche Konstruktion habe ich nicht gefunden. Die naive direkte Summe mit einem weiteren Eingabekanal benötigt mindestens sechs neue Multiplikationen, weil ⟨3,2,1⟩ schon durch Abflachung Rang sechs hat. Sie liefert daher aus einer Länge 44 höchstens die Länge 50, nicht die benötigte Länge 49. Das ist kein Verbot einer nichtadditiven Verlängerung, sondern der genaue Grund, warum die triviale Induktion nicht greift. Ebenso kann (38) ohne δ_H=0 nicht als unbedingter Abstieg verwendet werden. Die Mischränge (35), (39) sind konkrete neue Ansatzpunkte für die Kopplung, keine vollständigen Ausschlüsse.

## 8. Kompaktes exakt prüfbares Problem für r=49 bei 2≠0

**hergeleitet (Prosa)** — Für die verlangte Suche bei m=10, L=18 lässt sich die Normalform auf die folgende Datenmenge reduzieren. Alle Schritte sind über exakter Feldarithmetik auszuführen; ein generischer Rationalfunktionsrahmen kann anschließend geprüft werden. Dies ist die kleinste Fassung, die ich in dieser Rechnung erhalte, nicht eine Behauptung über die kleinstmögliche algebraische Beschreibung überhaupt.

**hergeleitet (Prosa)** — **Eingabe A:** die drei Komponenten von κ aus §4.1 mit insgesamt 27 Koeffizienten und κ≠0. Setze ℓ₁=X₁,ℓ₂=X₂, rekonstruiere F₁,F₂ mit der festen Eichung. Erzeuge den 11-dimensionalen Syzygienraum 𝒳 in F^{30}: neun Koszulspalten und zwei dreizeilige Lifts wie in §2.2. Berechne dessen Annihilator 𝓥 der Dimension 19. Das ist eine lineare Rechnung.

**hergeleitet (Prosa)** — **Eingabe B:** elf Ω-Daten. Pro Stelle wähle a=(1,a₁,a₂), b∈F³ mit a×b≠0 und einen nichtnulligen Projektivvektor (h₀,h₁,h₂,x,y) im Kern der 6×5-Matrix aus §4.2. Die Projektivierung ist zulässig, da gemeinsame Skalierung von p,q in den Ausgabevektor absorbiert werden kann. Berechne q,p nach (10), z,l,n^row nach (18); prüfe Θ-Rang elf (z.B. die 11×11-Matrix (15)), die globale Konsistenz (20) und FE. Für festes κ kann man zunächst die projektiven Normalen bestimmen, deren binärer Kern nichtnullig ist; für Geraden außerhalb des Basispunktes ist dies der Rangabfall der 4×3-Matrix der restringierten kubischen Komponenten κ|L. Auf Geraden durch P* ist die zusätzliche Divisibilität zu prüfen. Über einem kleinen endlichen Körper sind diese linearen Tests je Gerade sehr billig. Nicht jede Wahl elf solcher Stellen ist zulässig; die volle Θ-Matrix koppelt sie.

**hergeleitet (Prosa)** — **Eingabe C:** eine endliche Menge Y-Punkte P=(1,P₁,P₂) mit Unterräumen X_P⊆𝓥_P gemäß (29), so dass Σ d_P=19 und der Rang der verketteten Basen von X_P genau 19 beträgt. Es müssen keine 38 einzelnen Y-Paare, Steigungen oder β-Zeilen geraten werden. Berechne die Koordinaten aller Ω-z,l,n^row bezüglich dieser verketteten Basis durch Gauß-Elimination; ihre Zeilenblöcke liefern Z_P,L_P^data,N_P^data. Prüfe (27), löse die beiden eindeutigen Matrixgleichungen und teste das Minimalpolynom von (23) auf Quadratfreiheit über dem algebraischen Abschluss bzw. auf Zerfallen in verschiedene Linearfaktoren über dem Suchkörper. Nur wenn alle Blöcke bestehen, konstruiere die Y-Daten aus einer Eigenbasis und γ aus (17). Diese letzte Rekonstruktion ist zugleich eine vollständige Brent-Kontrolle. Es genügt somit ein einziger kompletter Kandidat mit den genannten Rangtests; ein bloßer Ω-Treffer wie in Anhang A genügt ausdrücklich nicht.

**hergeleitet (Prosa)** — Exakte Suchreihenfolge für festes κ: (i) lokale binäre Lösungsräume nach Normalen, (ii) Auswahl von elf Θ-unabhängigen Zeilen und Prüfung des globalen Zeilen-Kernels, (iii) Auswahl eines direkten Systems von Y-Teilräumen, (iv) blockweise (27) und (23), (v) tatsächliche Rekonstruktion und Brent-Prüfung. Bei (iii) kann man das Problem auch als Basisauswahl aus einer Vereinigung lokaler Grassmannräume betrachten. Weder T noch N als freie 19×19-Matrizen zu enumerieren ist nötig. Eine nützliche alternative Umsetzung bei gegebenem Kandidaten ist die Spaltenmatrix der gewählten 19 Basisvektoren in 𝓥: einmal invertieren bzw. linksinvertieren, dann je Block ausschließlich die kleinen Matrizen prüfen. Die Stufen (i), (ii), (iv), (v) sind algebraisch exakt; die schwierige kombinatorisch-algebraische Stufe ist (iii), zusammen mit der Wahl von κ.

**hergeleitet (Prosa)** — Größenordnung vor den Gleichungen, nicht Dimension des Lösungsraums: Die 27 globalen Kubikkoeffizienten sind fest durch die Eichung reduziert. Pro Ω-Zeile haben a,b fünf Koordinatenparameter und der projektivierte lokale Kern höchstens zwei weitere, da er injektiv auf F³ projiziert. Bei regulären Y-Punkten ist dim 𝓥_P=2; ein eindimensionaler Block benötigt zwei Punktkoordinaten und eine Grassmann-Koordinate, ein voller zweidimensionaler Block nur die zwei Punktkoordinaten. Für vollständig reguläre Y-Blöcke ist die Zahl dieser Chartparameter damit höchstens 3·19. Unter Einbezug der Sonderpunkte mit dim 𝓥_P≤4 genügt die grobe Obergrenze 5·19, denn ein d-dimensionaler Unterraum eines D-dimensionalen Raums hat in einem Grassmann-Chart d(D−d) freie Koordinaten. Diese Zahlen sind obere Parameterbudgets der gewählten Darstellung; weitere Eichungen und Relationsbedingungen können die tatsächliche Zahl stark verringern. Die entscheidende Reduktion liegt nicht in einer behaupteten niedrigen Gesamtzahl, sondern in der Eliminierung aller 30×49 Ausgabevariablen, aller einzelnen Y-Summanden und beider freien globalen Operatoren.

**offen** — Einschätzung zur Praktikabilität: Für ein festes κ und eine feste Y-Basisauswahl sind sämtliche Rang- und Spektraltests sehr klein. Eine vollständige direkte Enumeration aller κ, Ω- und Y-Daten ist dagegen selbst über kleinen Körpern wegen der vielen möglichen Punkt- und Teilraumauswahlen nicht als realistisch einzustufen. Sinnvoll erscheint zuerst die Schichtung nach dem Basispunkt, der Faktorisierung von κ, der lokalen Kerndimension je Normaler, der Zahl der Sonder-Y-Punkte und den ein-/zweidimensionalen Blöcken. Die GF(7)-Kontrolle aus Anhang A ist ein konkreter Startwert für die Prüfung der globalen Obstruktion; sie ist keine Empfehlung, nur dieses Feld oder nur diese Kubik abzusuchen.

**hergeleitet (Prosa)** — Für festes positives p ist die Existenz eines Datensatzes über irgendeinem Körper der Charakteristik p gleichwertig zur Existenz über dem algebraischen Abschluss von GF(p), und damit zu einem Datensatz über einer geeigneten endlichen Erweiterung: Alle Bedingungen lassen sich endlich polynomial formulieren, einschließlich Nichtnullminoren; für die Diagonalisierbarkeit darf man dazu die Eigenbasis als Existenzvariable wieder einführen. Ein erfolgloser Lauf über GF(p^a) für endlich viele a ist deshalb kein allgemeiner Ausschluss. Für 2≠0 über *alle* Körper braucht man eine uniforme algebraische Obstruktion bzw. ein entsprechend umfassendes Zertifikat, nicht nur Stichproben in ungeraden Primfeldern. Für Charakteristik null ist die analoge algebraische Existenzfrage über dem algebraischen Abschluss von Q formulierbar. Keine solche Zertifikatssuche wurde hier ausgeführt.

## 9. Wo die frühere Familie tatsächlich weiterhilft

**hergeleitet (Prosa)** — Die einheitliche Konstruktion ersetzt Fables N1–N6 nicht durch bloße Dimensionszahlen: (13), (15), (21), (24) und (23) geben die vollständige konkrete Kopplung von Normalen, Ergänzungskanal und Y-Fasern. Bei j=0, L=17 wird genau die zehnkubische Frobenius-Normalform und das 17-dimensionale Blocksystem reproduziert. Bei j>0 entstehen die zusätzlichen gemischten Spalten, die in Fables Normalform fehlen mussten. Die neue bedingte Brücke (38) macht den gemeinsamen Invarianzdefekt eines höchstens vierdimensionalen Ergänzungskerns zum klaren Angriffsziel. Bei A₁₁ mit ℓ-Rang eins erzwingt (39) sogar ohne Annahme zu A₉ eine nichtverschwindende Kopplung. Der Gradienten- und Frobeniusweg hat hier somit nicht denselben Sättigungseffekt wie bei C16: V₀=0, die relevanten Fehlerräume verschwinden schon; der offene Teil ist der global gekoppelte Kern der Ergänzungsrelationen.

**offen** — Mein konkretes nächstes mathematisches Ziel wäre ein allgemeines Verbot der Blockexistenz (24),(23) für die aus §4.2 zulässigen Ω-Daten, zunächst für dim X_P≤2 überall. Für die L=17-Familie wäre ein Nachweis von δ_H=0 ein sinnvoller separater Reduktionssatz. Weder dieses Verbot noch diese Invarianz ist hier erreicht. Die älteren ρ-/D_inv-Haushalte werden dadurch nicht ohne weitere Rechnung beseitigt.

## Anhang A — GF(7): lokale Ω-Kontrolle für A₁₀, L=18

**hergeleitet (Prosa)** — Vollständig ausgeführter Python-Code (Standardbibliothek). Die drei kubischen Komponenten aus (30) sind fest vorgegeben. `find_rows` prüft für alle affinen Geraden der angegebenen Normierung die binären Koeffizientengleichungen, wählt unabhängige Θ-Zeilen und gibt die lokalen Daten aus. Die danach getesteten gemeinsamen Scherwerte und unabhängigen lokalen Verschiebungen prüfen nur die Z-/Θ-Konsistenz auf Ω. Keine Y-Daten werden konstruiert. Die unabhängigen Verschiebungen sind keine Transformation eines vollständigen Verfahrens. Die Rohausgabe gehört zum folgenden Code.

```python
# Prime field; only Omega binary constraints and Theta rows, not a decomposition.
from itertools import product
p=7
mon=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
def rref(A,n):
    A=[list(v) for v in A]; piv=[]; r=0
    for j in range(n):
        i=next((i for i in range(r,len(A)) if A[i][j]%p),None)
        if i is None: continue
        A[i],A[r]=A[r],A[i]
        v=pow(A[r][j]%p,-1,p); A[r]=[(v*x)%p for x in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][j]:
                v=A[i][j]; A[i]=[(x-v*y)%p for x,y in zip(A[i],A[r])]
        piv.append(j);r+=1
        if r==len(A):break
    return A,piv
def rank(A):return len(rref(A,len(A[0]))[1]) if A else 0
def kernel(A,n):
    R,P=rref(A,n)
    for j in range(n):
        if j not in P:
            v=[0]*n;v[j]=1
            for i,k in enumerate(P):v[k]=-R[i][j]%p
            yield v
def pmul(F,G):
    R={}
    for a,x in F.items():
        for b,y in G.items():
            c=tuple(i+j for i,j in zip(a,b));R[c]=(R.get(c,0)+x*y)%p
    return {a:v for a,v in R.items() if v}
def lin(v):return {tuple(int(i==j) for i in range(3)):x%p for j,x in enumerate(v) if x%p}
def poly(*vs):
    R={(0,0,0):1}
    for v in vs:R=pmul(R,lin(v))
    return R
def F_from_K(K):
    # K=X2*F1-X1*F2, ell1=X1, ell2=X2. F1 has no X1 term.
    F=[[[0]*6 for _ in range(3)] for j in range(2)]
    for l,P in enumerate(K):
        for a,x in P.items():
            assert a[1] or a[2]
            b=list(a)
            if b[1]:j=1;b[1]-=1;x=-x
            else:j=0;b[2]-=1
            ij=tuple(i for i in range(3) for _ in range(b[i]))
            F[j][l][mon.index(ij)]=x%p
    return F
def find_rows(K):
    F=F_from_K(K); rows=[]; dat=[]
    normals=[(u,v,1) for u,v in product(range(p),repeat=2)]+[(u,1,0) for u in range(p)]
    for n in normals:
        a=(1,0,(-n[0]*pow(n[2],-1,p))%p) if n[2] else (1,-n[0]%p,0)
        b=(0,n[2],-n[1]%p)
        v0=[a[i]*a[j]%p for i,j in mon];v1=[(a[i]*b[j]+b[i]*a[j])%p for i,j in mon];v2=[b[i]*b[j]%p for i,j in mon]
        A=[]
        for k in range(2):
            for v,xx,yy in ((v0,-a[k+1],0),(v1,-b[k+1],a[k+1]),(v2,0,b[k+1])):
                A.append([(sum(u*w for u,w in zip(f,v)))%p for f in F[k]]+[xx%p,yy%p])
        for sol in kernel(A,5):
            h=sol[:3];x,y=sol[3:]; assert any(h)
            assert all(sum(u*v for u,v in zip(row,sol))%p==0 for row in A)
            th=[]
            for k in range(2):
                th.append((b[k+1]*x-sum(h[l]*sum(fij*b[i]*a[j] for fij,(i,j) in zip(F[k][l],mon)) for l in range(3)))%p)
            row=[u*v%p for u in n for v in h]+th
            if rank(rows+[row])>len(rows):rows.append(row);dat.append((n,a,b,tuple(sol)))
    return rows,dat,F
K=[poly((0,2,1),(0,5,1),(1,3,5)),
   poly((0,4,1),(0,3,1),(1,1,1)),
   poly((0,2,1),(0,0,1),(1,5,2))]
rows,dat,F=find_rows(K)
print('Field GF(7)')
print('F (monomial order 00,01,02,11,12,22):',F)
print('Independent Omega rows:',len(rows))
print('Koszul rank:',rank([v[:9] for v in rows]))
print('Data (n,a,b,(h0,h1,h2,x,y)):')
for d in dat: print(d)
assert len(rows)==11 and rank([v[:9] for v in rows])==9
print('All binary equations checked: OK')
# Additional, necessary global row-map test before any Y search.
def tensor(a,q):return [u*v%p for u in a for v in q]
def sub(u,v):return [(x-y)%p for x,y in zip(u,v)]
def zln(a,b,sol):
    h=sol[:3];x,y=sol[3:];q=tensor(a,h)+[x]; pp=[-v%p for v in tensor(b,h)]+[y]
    return tensor(a,q),sub(tensor(b,q),tensor(a,pp)),[-v%p for v in tensor(b,pp)]
Z,L,N=map(list,zip(*(zln(a,b,s) for _,a,b,s in dat)))
# A global shear replaces (a,q) by (a+t*b,q-t*p); b0=0 here.
# l -> l+2t*n, n unchanged.
for t in range(p):
    zz=[[(z+t*l+t*t*n)%p for z,l,n in zip(zr,lr,nr)] for zr,lr,nr in zip(Z,L,N)]
    ll=[[(l+2*t*n)%p for l,n in zip(lr,nr)] for lr,nr in zip(L,N)]
    rr=rank(zz); joint=rank([z+l+n for z,l,n in zip(zz,ll,N)])
    print('shear',t,'rank Z',rr,'joint rank',joint)
# These shifts are independent choices of local data, NOT one change of a full algorithm.
# Retain a,b independent and choose distinct a-points for the partial model.
import random
rng=random.Random(44)
for trial in range(1,1001):
    ts=[rng.randrange(p) for _ in dat]
    aa=[tuple((v+t*w)%p for v,w in zip(a,b)) for t,(_,a,b,_) in zip(ts,dat)]
    if len(set(aa))!=len(aa): continue
    zz=[[(z+t*l+t*t*n)%p for z,l,n in zip(zr,lr,nr)] for t,zr,lr,nr in zip(ts,Z,L,N)]
    if rank(zz)==11:
        print('independent local shifts:',ts,'trial',trial)
        print('new a-points:',aa)
        print('rank Z and joint rank: 11, 11')
        break
else: print('No such independent local shifts in 1000 trials')
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe:

```text
Field GF(7)
F (monomial order 00,01,02,11,12,22): [[[0, 0, 1, 0, 0, 5], [0, 0, 1, 0, 0, 1], [0, 0, 1, 0, 0, 2]], [[0, 4, 0, 5, 6, 4], [0, 2, 0, 2, 2, 6], [0, 0, 5, 0, 4, 5]]]
Independent Omega rows: 11
Koszul rank: 9
Data (n,a,b,(h0,h1,h2,x,y)):
((0, 0, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1, 0, 0))
((0, 1, 1), (1, 0, 0), (0, 1, 6), (5, 3, 3, 3, 1))
((0, 2, 1), (1, 0, 0), (0, 1, 5), (5, 0, 5, 1, 0))
((0, 2, 1), (1, 0, 0), (0, 1, 5), (4, 0, 3, 0, 1))
((0, 3, 1), (1, 0, 0), (0, 1, 4), (0, 3, 0, 5, 1))
((0, 4, 1), (1, 0, 0), (0, 1, 3), (5, 4, 3, 1, 0))
((1, 1, 1), (1, 0, 6), (0, 1, 6), (0, 6, 0, 6, 1))
((3, 2, 1), (1, 0, 4), (0, 1, 5), (1, 0, 0, 2, 1))
((3, 6, 1), (1, 0, 4), (0, 1, 1), (5, 3, 3, 3, 1))
((4, 6, 1), (1, 0, 3), (0, 1, 1), (0, 0, 3, 4, 1))
((5, 1, 1), (1, 0, 2), (0, 1, 6), (3, 0, 6, 2, 1))
All binary equations checked: OK
shear 0 rank Z 9 joint rank 11
shear 1 rank Z 9 joint rank 11
shear 2 rank Z 9 joint rank 11
shear 3 rank Z 9 joint rank 11
shear 4 rank Z 9 joint rank 11
shear 5 rank Z 8 joint rank 11
shear 6 rank Z 9 joint rank 11
independent local shifts: [2, 6, 3, 5, 3, 4, 6, 4, 1, 1, 3] trial 8
new a-points: [(1, 2, 0), (1, 6, 1), (1, 3, 1), (1, 5, 4), (1, 3, 5), (1, 4, 5), (1, 6, 0), (1, 4, 3), (1, 1, 5), (1, 1, 4), (1, 3, 6)]
rank Z and joint rank: 11, 11
```

## Anhang B — GF(16): lokale Ω-Kontrolle für A₁₀, L=17

**hergeleitet (Prosa)** — Vollständig ausgeführter Python-Code (Standardbibliothek), GF(16) mit Modulus X⁴+X+1 und Polynomkoeffizienten in der Bitdarstellung. Die Rechnungen prüfen die binären Bedingungen zur reinen und gemischten Relation aus §6.2, Koszul- und Kubikränge sowie den zusätzlichen gemischten Rang. Die abschließenden unabhängigen lokalen Verschiebungen prüfen erneut die volle Ω-Zeilen-Konsistenz, keine globale Zerlegung. Die Feldarithmetik ist exakt.

```python
# GF(16) = GF(2)[t]/(t^4+t+1). Integers encode polynomial coefficients.
def add(a,b): return a^b
def mul(a,b):
    z=0
    while b:
        if b&1: z^=a
        b>>=1; a<<=1
        if a&16: a^=0x13
    return z
def powf(a,n):
    z=1
    for _ in range(n): z=mul(z,a)
    return z
def inv(a):
    assert a
    return powf(a,14)
def dot(a,b):
    z=0
    for x,y in zip(a,b): z^=mul(x,y)
    return z
def rank(rows):
    A=[list(row) for row in rows]; k=0
    if not A: return 0
    for j in range(len(A[0])):
        p=next((i for i in range(k,len(A)) if A[i][j]),None)
        if p is None: continue
        A[k],A[p]=A[p],A[k]; v=inv(A[k][j]); A[k]=[mul(v,x) for x in A[k]]
        for i in range(k+1,len(A)):
            v=A[i][j]
            if v: A[i]=[x^mul(v,y) for x,y in zip(A[i],A[k])]
        k+=1
        if k==len(A): break
    return k
def row(n):
    n0,n1,n2=n
    if n2==1:
        a=(1,0,n0); b=(0,1,n1)
    else:
        assert n1==1
        a=(1,n0,0); b=(0,0,1)
    h=tuple(mul(x,x) for x in n)
    # ell=X0; F=(X1^2,X1*X2,X2^2).
    def F(v): return dot(h,(mul(v[1],v[1]),mul(v[1],v[2]),mul(v[2],v[2])))
    x=F(a); y=mul(h[1],n0)
    # Check all three coefficients of ell(a+s*b)*(x+s*y)=F_h(a+s*b).
    assert F(b)==0
    assert F(tuple(u^v for u,v in zip(a,b)))==x^y
    assert dot(h,tuple(mul(u,u) for u in a))==0
    assert dot(h,tuple(mul(u,u) for u in b))==0
    pure=dot(h,tuple(mul(u,v) for u,v in zip(a,b)))
    assert pure==mul(mul(n0,n1),n2)
    extra=mul(b[1],mul(a[1],h[0])^mul(a[2],h[1]))^mul(b[2],mul(a[2],h[2]))
    return [mul(u,v) for u in n for v in h]+[pure,extra]
chosen=[]; params=[]
for t in range(16):
    n=(powf(t,2)^powf(t,3),powf(t,2),1)
    if rank([row(v)[:10] for v in chosen+[n]])>len(chosen):
        chosen.append(n); params.append(t)
assert len(chosen)==9
print('Feld: GF(16), Modulus 0x13')
print('Parameter auf der Kubik:',params)
print('Normalen auf der Kubik:',chosen)
print('Kubikrang auf der Kubik:',rank([row(n)[:10] for n in chosen]))
chosen.extend([(0,1,0),(1,1,0)])
print('Alle Normalen:',chosen)
print('Rang Koszul:',rank([row(n)[:9] for n in chosen]))
print('Rang der zehn Kubiken:',rank([row(n)[:10] for n in chosen]))
print('Rang mit gemischter Spalte:',rank([row(n) for n in chosen]))
print('Binaere Relationen und Frobenius-Bedingungen: OK')
assert rank([row(n) for n in chosen])==11
# Additional necessary row-map condition; independent local choices only.
def tens(a,q):return [mul(x,y) for x in a for y in q]
def xorv(a,b):return [x^y for x,y in zip(a,b)]
def zln(n):
    n0,n1,n2=n
    if n2==1:a=(1,0,n0);b=(0,1,n1)
    else:a=(1,n0,0);b=(0,0,1)
    h=[mul(x,x) for x in n]
    x=dot(h,[mul(a[1],a[1]),mul(a[1],a[2]),mul(a[2],a[2])]);y=mul(h[1],n0)
    q=tens(a,h)+[x]; pp=tens(b,h)+[y]
    return a,b,tens(a,q),xorv(tens(b,q),tens(a,pp)),tens(b,pp)
raw=[zln(n) for n in chosen]
import random
rng=random.Random(44)
for trial in range(1,1001):
    ts=[rng.randrange(16) for _ in raw]
    aa=[tuple(x^mul(t,y) for x,y in zip(a,b)) for t,(a,b,z,l,n) in zip(ts,raw)]
    if len(set(aa))!=len(aa):continue
    zz=[[x^mul(t,y)^mul(mul(t,t),z) for x,y,z in zip(z,l,n)] for t,(a,b,z,l,n) in zip(ts,raw)]
    if rank(zz)==11:
        print('Independent local shifts:',ts,'trial',trial)
        print('New a-points:',aa)
        print('rank Z and joint rank: 11, 11')
        break
else: print('No such independent local shifts in 1000 trials')
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe:

```text
Feld: GF(16), Modulus 0x13
Parameter auf der Kubik: [0, 1, 2, 3, 4, 5, 6, 7, 8]
Normalen auf der Kubik: [(0, 0, 1), (0, 1, 1), (12, 4, 1), (10, 5, 1), (15, 3, 1), (8, 2, 1), (6, 7, 1), (7, 6, 1), (6, 12, 1)]
Kubikrang auf der Kubik: 9
Alle Normalen: [(0, 0, 1), (0, 1, 1), (12, 4, 1), (10, 5, 1), (15, 3, 1), (8, 2, 1), (6, 7, 1), (7, 6, 1), (6, 12, 1), (0, 1, 0), (1, 1, 0)]
Rang Koszul: 9
Rang der zehn Kubiken: 10
Rang mit gemischter Spalte: 11
Binaere Relationen und Frobenius-Bedingungen: OK
Independent local shifts: [5, 9, 12, 12, 10, 11, 2, 10, 9, 5, 3] trial 2
New a-points: [(1, 5, 0), (1, 9, 9), (1, 12, 9), (1, 12, 3), (1, 10, 2), (1, 11, 13), (1, 2, 8), (1, 10, 14), (1, 9, 0), (1, 0, 5), (1, 1, 3)]
rank Z and joint rank: 11, 11
```

**offen** — Die beiden Anhangsmodelle enthalten jeweils ausschließlich Ω-Stellen. Die Y-Operatoren werden nicht gesucht und nicht als vorhanden ausgegeben. Kein neuer Rangabschluss für m=9,10,11; die Rechnungen und die Hinlänglichkeit des kompakten Systems sollen unabhängig gegengelesen werden. Insbesondere sind die Vorzeichen in (13),(18),(22) bei 2≠0, die Umkehrung §3.3 und die neue Restriktionsrechnung (35)–(39) die wichtigsten Kontrollstellen.

## Bilanz

| Teilauftrag | Ergebnis | Marke / fehlender Schritt |
|---|---|---|
| A₉, 2≠0 | L=18>17 | **übernommen (Quelle):** ausgeschlossen |
| A₁₀, L=18, 2≠0 | Zwei gemischte Relationen, HP₃=29, κ mit 27 Koeffizienten, vollständiges Blocksystem | **hergeleitet (Prosa):** reduziert; **offen:** globale Y-Zerlegung |
| A₁₁, L=18, 2≠0 | Drei gemischte Relationen, HP₃=27,29,30; gleicher Blocktest | **hergeleitet (Prosa):** reduziert; **offen:** globale Y-Zerlegung |
| N1–N6 mit G₀ | (10)–(15); exakt m+1 Θ-Spalten | **hergeleitet (Prosa)** |
| Rangsystem S_m | (16)–(17), ohne γ-Variablen | **hergeleitet (Prosa)** |
| Elimination sämtlicher Y-Summanden | (21)–(27), Begleitmatrix je Faser | **hergeleitet (Prosa)**; Eindeutigkeit unter (9) |
| A₁₀, L=17, 2=0 | Nichtnullige quadratfreie Normalenquartik (31)–(32) | **hergeleitet (Prosa):** neuer Filter; **offen:** Ausschluss |
| A₁₁, L=17, 2=0 | Rang-eins-Typ mit generischer Geradenlage ausgeschlossen (34) | **hergeleitet (Prosa):** bedingter Ausschluss; konkurrierende Lagen offen |
| Brücke zu A₉ | L=17 und δ_H=0 implizieren Länge 44 auf dem H-Block | **hergeleitet (Prosa):** bedingt; δ_H=0 offen |
| A₁₁, ℓ-Rang eins | δ_pr≥1 bei Restriktion auf zehn Kanäle (39) | **hergeleitet (Prosa):** Entkopplung ausgeschlossen |
| Rechenproblem Länge 49 | Daten A–C aus §8, keine freien γ-, Y-Summanden- oder globalen Operatorvariablen | **hergeleitet (Prosa):** exakt prüfbar; keine absolute Minimalitätsbehauptung |
| Zwei Ω-Teillagen | GF(7): Θ-Rang 11; GF(16): Kubikrang 10, Θ-Rang 11; jeweils volle Z-Zeilen-Konsistenz nach lokalen Verschiebungen | **hergeleitet (Prosa):** ausgeführte lokale Tests, kein vollständiges Verfahren |
| Gesamtausschluss und unabhängige Prüfung | A₉ (2=0), A₁₀ und A₁₁ weiter offen | **offen** |
