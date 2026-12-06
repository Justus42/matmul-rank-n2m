Außerhalb der Stufen, ungeprüft, kein Status.

# B₁₀ und B₁₁, Charakteristik 2: Gram-Defekte vom Rang zwei und Ausschluss durch Ratio-Sättigung

## 0. Lesestand, Rahmen und Ergebnis

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, fixierter SHA [`cdecc732fddfeb8eb2b7325e7187972a659cb2bc`](https://github.com/Justus42/matmul-rank-n2m/commit/cdecc732fddfeb8eb2b7325e7187972a659cb2bc). Gelesen: `erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md` (im Folgenden G1-Datei; insbesondere (G1)–(G16), §6) und `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` (im Folgenden Restprofile; §6.1, dazu die dort vorausgesetzten (3)–(8), (14)–(19), (25)–(27), (32)–(33) und der Code in §9). Keine weitere Repo-Datei geöffnet. Die Gram-Faktorisierung wird eigenständig aus Brent fortgesetzt; kein Lean-Lauf, keine Änderung des Repositories.

**hergeleitet (Prosa)** — Ergebnis: Die spezialisierte Abzählung liefert acht Hilfstupel für B₁₀ und sechzehn für B₁₁ bei Δ_A=2. In allen ist U=0, d_Ω=q=1 und (ε,σ,ν)=(2,0,2). Der Paarraum 𝒟 hat exakt Dimension zwei; seine erste Projektion ist injektiv und das generische gerichtete Paarbild bereits auf H surjektiv auf 𝒟. Alle 24 Hilfstupel fallen in zwei gemeinsamen Argumenten, ohne eine Fallunterscheidung nach k_H oder L. Der Hebel ist die volle Paar-Sättigung **auf H**, nicht ein nur numerischer Rangfilter: Sie erzwingt Ratio-Invarianz eines Ω-Defektraums, der mit der gemischten Koszul-Identität und dem Lift auf dem eindimensionalen V₀ unvereinbar ist.

**hergeleitet (Prosa)** — Optional E₁₁, Δ_A=2, ebenfalls Charakteristik 2: 66 Hilfstupel vor den neuen Argumenten. Vier mit k_H=7,L=9 fallen über den fehlerfreien Diagonalkern, zwei weitere mit U=0,B=2,R=0,k_H≥10 über Ratio-Sättigung und das Annullatorverbot. Die 60 übrigen werden hier nicht ausgeschlossen.

**offen** — Alle neuen Ausschlüsse sind Prosa zur unabhängigen Gegenlesung. Keine vollständige Entscheidung der Profile B₁₀, B₁₁ oder E₁₁: Andere Werte von Δ_A bleiben außerhalb dieser Rechnung. Die Abzählung zählt notwendige Hilfsdimensionentupel, keine Verfahren. Es wurde ausschließlich das ganzzahlige Skript in §8 ausgeführt, keine Suche nach Brent-Verfahren.

## 1. Notation und selbständige Abzählung

**übernommen (Quelle)** — Ein gemeinsamer bewegter SC/FE-Rahmen F=k(z) in Charakteristik 2, bei Bedarf Konstantenkörpererweiterung. V=F^r, a=(1,a₁,a₂), b=(b₀,b₁,b₂), c_i=b_i−a_i b₀; Ω die Rang-zwei-Stellen, Y die Rang-eins-Stellen. K′ ist der Kern der Ausgabeabbildung Γ, S=JP₁, C=K″=K′P₁. Für B₁₀ bzw. B₁₁ gilt (v,g,d,e,h*,n,s)=(3,0,1,0,m−10,4,1), r=5m−1. Also

\[
 S=K',\quad k'=2m-1,\quad \dim C=3m+1,\quad
 \rho_J=\dim J^3_0=m+1,\quad \dim H=4,\quad \dim W=1,\quad W=V_0.
 \tag{1}
\]

**übernommen (Quelle)** — Auf J³₀ ist Θ(j)=Σ b_i j_i injektiv, sein Bild Z liegt in F^Ω und Z∩K′=0. Auf H² ist die Abbildung (x,y)↦c₁x+c₂y injektiv. Nichtnullvektoren in J haben drei unabhängige lineare Monommultiplikate (K35a). Setze A=S∩ker(Pb₀|K′), dim A=d=1, P:V→V/C; U=K′∩F^Ω, u=dim U. Die Namen B=dim ψ(H), E=ker ψ|H, R=rk(u_λ|E) bei generischer Richtung, t=dim(W∩E), k_H=dim HP₁, L=dim HP₂, ε,ν,σ,p,q,q_Y,e_Ω,η,d_Ω sind wie in Restprofile. Die Bezeichnung B für den Rang von ψ ist nicht der Name B₁₀/B₁₁. Die Gleichung (2) der Restprofile lautet in der jetzigen Charakteristik (alle Pluszeichen sind äquivalent zu den dortigen Minuszeichen):

\[
\begin{aligned}
 u_i(x)&=\pi(a_ix)+a_i\pi(x)+c_ix,\\
 w_i(x)&=b_0\pi(a_ix)+b_i\pi(x),\\
 b_0u_i(x)+w_i(x)&=c_i\psi(x),\\
 \psi(a_ix)&=a_i\psi(x)+u_i(x)|_\Omega+c_ix\qquad(x\in H),\\
 \psi(j)&=(\pi(j)+b_0j)|_\Omega\quad(j\in J).
\end{aligned}\tag{2}
\]

**hergeleitet (Prosa)** — Nullfortsetzung von Ω-Vektoren ist immer gemeint. Die Ausdrücke u_i,w_i liegen in K′; insbesondere u_i(E)⊆A. Für jede Richtung λ werden sie auf H linear in λ kombiniert. Die generische Richtung kann konstant gewählt werden und c_λ auf ganz Ω ungleich null haben. Spätere lineare Richtungswechsel mit Koeffizienten aus F sind lediglich algebraische Linearkombinationen in (2), keine neue Scherung und keine Differentiation.

**hergeleitet (Prosa)** — Aus (G1)/(G2) der G1-Datei, oder direkt aus r+|Ω|−6m, folgt

\[
 \Delta_A=u+d_\Omega+q,\qquad
 |\Omega|=m+1+u+d_\Omega+q,\qquad
 |Y|=4m-2-\Delta_A.
 \tag{3}
\]

**hergeleitet (Prosa)** — Bei Δ_A=2 sind |Ω|=m+3 und |Y|=4m−4. Für W_Y=K′|Y liefert die Brent-Zerlegung F^Y=W_Y+b₀W_Y. Der Raum M_{Y,0}={f_Y∈W_Y:b₀f_Y∈W_Y} hat daher Dimension

\[
 \ell_0=2(2m-1-u)-(4m-4)=2-2u=d_\Omega+q-u.
 \tag{4}
\]

**hergeleitet (Prosa)** — Somit u≤1. Mit d_Ω,q≤1 gibt es vor den übrigen Filtern genau die drei Verteilungen (u,d_Ω,q)=(0,1,1),(1,1,0),(1,0,1). Weil g=0 ist u_S=u. Bei u=1 ist ℓ₀=0 und ν=0. Die in Restprofile §5.1 enthaltenen Sättigungsfilter und §6.1 schließen diese Alternativen für B₁₀/B₁₁ aus. §8 führt die vollständige spezialisierte Abzählung einschließlich der noch möglichen t-Werte aus, statt die Zahlen aus dem Radarbericht zu übernehmen.

**hergeleitet (Prosa)** — Resultat der Abzählung: für beide B-Profile gilt durchgehend

\[
\boxed{u=u_S=a_U=a_b=p=\sigma=0,\qquad d_\Omega=q=1,
 \quad \epsilon=\nu=q_Y=2.}
\tag{5}
\]

**hergeleitet (Prosa)** — Ferner (B,R,e_Ω,η)=(1,1,1,1) oder (2,0,0,0), und t∈{0,1}. Die möglichen (k_H,L) sind (8,13),(9,16) bei B₁₀; bei B₁₁ zusätzlich (8,12),(9,15). Insgesamt 2·2·2=8 bzw. 4·2·2=16 Hilfstupel. q_Y ist hier exakt zwei, da ν≤q_Y≤ℓ₀. Die Abzählung verwendet die notwendigen Filter der Restprofile einschließlich der allgemeinen Kernabrechnung; es wird nicht behauptet, dass jeder Treffer algebraisch realisierbar ist. Für das neue Argument werden nach (5) nur die Paar-Sättigung, W≠0, die lineare E-Relation bei B=1 und die elementaren Brent-Identitäten benutzt.

## 2. Gram-Form und exakte Identifikation von 𝒟

**hergeleitet (Prosa)** — Definiere den vollständigen Paarraum und seine erste Projektion

\[
 \mathscr D=\{(f,w)\in K'\times K':w|_Y=b_0f|_Y\},
 \qquad \mathcal L=\operatorname{pr}_1\mathscr D.
 \tag{6}
\]

**hergeleitet (Prosa)** — Die Restriktion eines Paars auf Y hat Bild parametrisiert durch M_{Y,0}; jede der beiden Ω-Liftwahlen hat Kern U. Folglich dim 𝒟=2u+ℓ₀=Δ_A=2, auch für den optionalen E₁₁-Fall. Bei U=0 ist die erste Projektion injektiv: (0,w)∈𝒟 erzwingt w∈U=0. Damit ist 𝒟 der Graph einer eindeutigen linearen Abbildung F_w:ℒ→K′ mit dim ℒ=2. Für u=1,ℓ₀=0 gilt dagegen 𝒟=U×U und die erste Projektion hat nur Rang eins. Dieser Unterschied darf bei E₁₁ nicht verwischt werden.

**hergeleitet (Prosa)** — Die Fortsetzung von (G5) der G1-Datei erfolgt mit zyklischer Konvention α_t∈F^{3×2}, β_t∈F^{2×m}, γ_t∈F^{m×3}. Faktorisiere α_t=L_t R_t^T mit L_t=α_t,R_t=I₂ auf Ω und L_t=a_t,R_t=(1,b₀(t))^T auf Y. Schreibe X_A,Y_A für die Split-Flattening-Faktoren mit den Spaltenblöcken L_t⊗vec(β_t), R_t⊗vec(γ_t). Die Permutationsmatrix 𝒫 der Größe 6m erfüllt

\[
 \mathscr P=X_A Y_A^T,\qquad
 \mathscr G=Y_A^T\mathscr P^{-1}X_A,\qquad
 \Pi=I_{6m+2}-\mathscr G.
 \tag{7}
\]

**hergeleitet (Prosa)** — Die beiden Faktoren haben vollen Zeilenrang. 𝒢 ist ein Idempotent vom Rang 6m; Π ist ein Idempotent vom Rang zwei. Wähle eine Matrix Q mit zwei Spalten als Basis von ker Y_A und eine dazu dual normierte Matrix P_A mit Spalten in ker X_A, so dass Π=P_A Q^T und Q^T P_A=I₂. Dies ist möglich, weil die Projektion Π Bild ker X_A und die transponierte Projektion Bild ker Y_A hat; die Paarung auf diesen beiden Kernräumen ist nichtausgeartet. Die Blockformel aus (G5) ergibt (𝒢)_{ts}=R_t^T β_s γ_t L_s. Für M_s=R_s Q_s (2×2) und U_ω=(P_A)_ω (2×2) folgt

\[
 \boxed{\beta_s\gamma_\omega\alpha_s
       =\delta_{s\omega}I_2-U_\omega M_s^T\qquad(\omega\in\Omega).}
 \tag{8}
\]

**hergeleitet (Prosa)** — Die beiden Spalten von M_s enthalten die beiden Koordinatenpaare an Stelle s: M_s=[(f^{(1)}_s,w^{(1)}_s)^T,(f^{(2)}_s,w^{(2)}_s)^T]. Y_A Q=0 ist genau die Aussage f^{(i)},w^{(i)}∈K′; der Y-Block hat m_{s,1}=b₀(s)m_{s,0}. Umgekehrt lässt sich jedes Paar aus 𝒟 eindeutig auf den jeweiligen Blockvektor im Kern von Y_A zurückheben, wegen der injektiven R_s. Damit

\[
 \ker Y_A\simeq\mathscr D,\qquad
 ((f^{(1)},w^{(1)}),(f^{(2)},w^{(2)}))\text{ Basis von }\mathscr D.
 \tag{9}
\]

**hergeleitet (Prosa)** — Für j=(j_i)∈J³₀ und Ξ^T=Σ_ω Θ(j)_ω γ_ω lautet die Sandwichmatrix (G8) der G1-Datei auch jetzt

\[
 \beta_s\Xi^T\alpha_s=
 \begin{pmatrix}\Theta(j)_s+u_B(j)_s&w_B(j)_s\\0&\Theta(j)_s\end{pmatrix},
 \quad
 u_B(j)=\sum_i a_i\pi(j_i)-\Theta(j),\quad
 w_B(j)=\sum_i b_i\pi(j_i).
 \tag{10}
\]

**hergeleitet (Prosa)** — Mit (8) ist die Abweichung vom Skalarteil gleich −(Σ Θ(j)_ω U_ω)M_s^T. Da die beiden Paare eine Basis bilden, ist die Abbildung von einer Zeile x∈F^{1×2} auf die Familie (xM_s^T)_s injektiv. Der untere Fehlerzeile ist null; also existiert eine eindeutige lineare Abbildung τ:J³₀→F^{1×2} mit

\[
 (u_B(j),w_B(j))=\sum_{k=1}^2\tau_k(j)(f^{(k)},w^{(k)}),\qquad
 \sum_\omega\Theta(j)_\omega U_\omega=-\begin{pmatrix}\tau(j)\\0\ 0\end{pmatrix}.
 \tag{11}
\]

**hergeleitet (Prosa)** — Dies ist die gesuchte Rang-zwei-Version von (G10). Die zweite Zeile der Matrixfunktion ω↦U_ω annihiliert Z in beiden Spalten; die erste Zeile liefert die beiden Gram-Fehlerkoordinaten auf Z. Die Spur-Normierung ist Q^T P_A=I₂, nicht bloß tr Π=2. Letztere Spur ist in Charakteristik zwei null und allein kein Widerspruch. Der nachfolgende Ausschluss nutzt (11) über den exakt identifizierten Paarraum, also lässt sich das Argument auch ohne explizite Wahl der Gram-Basen formulieren.

## 3. Gemeinsame Sättigung und gemischte Koszul-Identität

**hergeleitet (Prosa)** — Für (5) ist 𝒟→ℒ ein Isomorphismus; schreibe δ:ℒ→F^Ω für die auf null fortgesetzte zweite Fehlerkombination

\[
 \delta(f)=b_0 f+F_w(f),\qquad D_\Omega^{\rm err}=\delta(\mathcal L).
 \tag{12}
\]

**hergeleitet (Prosa)** — Das ist keine neue Definition von d_Ω: D_Ω^{err} ist ein Unterraum von F^Ω, während d_Ω die in (3) benutzte Überschussdimension ist. Für generische λ gilt δ(u_λ(h))=c_λψ(h) nach (2). Der Rang der Paarabbildung auf H ist B+R, weil der Defektwert die ψ-Komponente bis auf invertierbare Ω-Multiplikation bestimmt und auf ker ψ die Paarabbildung Rang R hat. Nach (5) und der Abzählung B+R=2. Somit ist die Paarabbildung auf H für jede generische gute Richtung surjektiv auf 𝒟; äquivalent ist u_λ(H)=ℒ. Insbesondere

\[
 \boxed{D_\Omega^{\rm err}=c_\lambda\mathcal B\quad\text{für jede gute generische Richtung }\lambda,\qquad
 \mathcal B=\psi(H),\quad \dim D_\Omega^{\rm err}=B.}
 \tag{13}
\]

**hergeleitet (Prosa)** — Wähle zwei unabhängige solche Richtungen λ,μ. Der Multiplikator c_μ/c_λ auf Ω ist wohldefiniert und stabilisiert D_Ω^{err}, denn (c_μ/c_λ)c_λ𝓑=c_μ𝓑=D_Ω^{err}. Als diagonaler Operator hat er ein quadratfreies, über F zerfallendes Minimalpolynom (nur die tatsächlich auftretenden Ratio-Werte); die Restriktion auf den invarianten Unterraum ist deshalb diagonalisierbar. Der Träger von 𝓑 ist gleich dem Träger von D_Ω^{err}; dieser zerfällt in höchstens B Ratio-Klassen. Auf einer Klasse ist c_μ/c_λ konstant. Keine FE-Interpolation in a ist hierfür nötig. Insbesondere ist für B=1 die ganze Unterstützung von 𝓑 eine einzige Ratio-Klasse. Neue Koordinaten in der Richtungsebene dürfen nun mit F-Koeffizienten gewählt werden. Die Identitäten (2) bleiben gültig, ebenso die kombinierte c-Injektivität, K35a und W=V₀. Im folgenden werden die neuen Koordinaten wieder mit 1,2 bezeichnet.

**hergeleitet (Prosa)** — Der zweite entscheidende Baustein ist die gemischte Syzygie j_h=(0,a₂h,a₁h)∈J³₀ (Charakteristik 2), h∈H. Die Identitäten der G1-Datei lassen sich um die zweite Komponente ergänzen. Direktes Einsetzen in (10), unter Benutzung von π(a_i h)=a_iπ(h)+c_i h+u_i(h), liefert

\[
\begin{aligned}
 u_B(j_h)&=a_2u_1(h)+a_1u_2(h),\\
 w_B(j_h)&=b_2u_1(h)+b_1u_2(h)+(a_2c_1+a_1c_2)\psi(h).
\end{aligned}\tag{14}
\]

**hergeleitet (Prosa)** — In der zweiten Zeile gilt (b₁a₂+b₂a₁)π(h)+(b₁c₂+b₂c₁)h=(a₂c₁+a₁c₂)(π(h)+b₀h), wobei der Faktor vor der Klammer auf Y null ist. Dies kontrolliert die Indexführung und die Nullfortsetzung. Aus (11)/(12) folgt daher die gemeinsame **erste und zweite** Fehlergleichung

\[
\boxed{\begin{aligned}
 m(h)&=a_2u_1(h)+a_1u_2(h)\in\mathcal L,\\
 \delta(m(h))&=c_2u_1(h)+c_1u_2(h)+(a_2c_1+a_1c_2)\psi(h).
\end{aligned}}\tag{15}
\]

**hergeleitet (Prosa)** — Auf Y sind die c_i null, und die zweite Zeile ist dort automatisch null. Die erste Zeile ist global im Raum K′ zu lesen, nicht nur auf Ω. Insbesondere dürfen ihre Koeffizienten bezüglich einer Basis von ℒ in der zweiten Zeile wiederverwendet werden. Diese Kopplung ist die wesentliche Verstärkung gegenüber einer bloßen Abschätzung des ersten Fehlerbilds.

**hergeleitet (Prosa)** — Für jedes h₀∈W und jede Richtung i folgt aus (2) zusätzlich auf Ω außerhalb S_ψ=supp 𝓑:

\[
 \boxed{c_i h_0=u_i(h_0)|_\Omega\quad\text{auf }\Omega\setminus S_\psi.}
 \tag{16}
\]

**hergeleitet (Prosa)** — Denn sowohl h₀ als auch a_i h₀ gehören zu H, ihre ψ-Bilder sind auf S_ψ getragen. Die Existenz eines solchen Nichtnullvektors ist gerade der Unterschied zu E₁₁. Auf Ω sind c₁,c₂ nach jedem invertierbaren Richtungswechsel nicht beide null. Auf Y sind beide null. Für jede nichtnullige Richtung i ist die Multiplikation c_i auf H injektiv (aus der kombinierten c-Injektivität); eine nichtnullige affine Linearform mit nichtverschwindendem linearem Teil annulliert keinen Nichtnullvektor in J (K35a).

## 4. Ausschluss von B=2,R=0

**hergeleitet (Prosa)** — In diesem Fall ist δ:ℒ→D_Ω^{err} ein Isomorphismus. Der Defektraum hat Dimension zwei. Wir unterscheiden seine Ratio-Zerlegung, nicht die Y-Ränge oder den quadratischen Rang L.

### 4.1 Ein Ratio-Wert

**hergeleitet (Prosa)** — Ist c_μ/c_λ auf S_ψ konstant r₀, wähle c₂=c_μ−r₀c_λ, c₁=c_λ; die Richtungen sind unabhängig. Dann c₂ψ(H)=0, also δ(u₂(h))=0 für alle h. Da δ injektiv ist, gilt u₂(H)=0. Für 0≠h₀∈W liefert (16) c₂h₀=0 außerhalb S_ψ; auf S_ψ ist c₂=0, auf Y ebenfalls. Also c₂h₀=0 global. Widerspruch zur c-Injektivität. Dieser Teil braucht (15) nicht.

### 4.2 Zwei verschiedene Ratio-Werte

**hergeleitet (Prosa)** — Seien v₁,v₂ eine Eigenbasis von D_Ω^{err} zu den verschiedenen Ratio-Werten r₁,r₂. Ihre Träger S₁,S₂ sind disjunkt, S_ψ=S₁∪S₂. Wähle als neue c-Richtungen c₁=c_μ−r₂c_λ, c₂=c_μ−r₁c_λ. Dann ist c₁ auf S₁ nirgends null und auf S₂ null; für c₂ umgekehrt. Die beiden Richtungen sind unabhängig. Für f_i=δ^{-1}(v_i) bilden f₁,f₂ eine Basis von ℒ. Es gibt unabhängige Funktionale χ₁,χ₂∈H* mit

\[
 c_1\psi(h)=\chi_1(h)v_1,\quad c_2\psi(h)=\chi_2(h)v_2,\qquad
 u_1(h)=\chi_1(h)f_1,\quad u_2(h)=\chi_2(h)f_2.
 \tag{17}
\]

**hergeleitet (Prosa)** — Die Unabhängigkeit folgt daraus, dass 𝓑 beide Eigenlinien nach Multiplikation mit c_λ surjektiv erzeugt. Wähle h∈H mit χ₁=1,χ₂=0, bzw. umgekehrt. Aus (15) folgen Skalare α,β,γ,ζ mit

\[
 \begin{array}{ll}
 a_2f_1=\alpha f_1+\beta f_2,&c_2f_1+a_2v_1=\alpha v_1+\beta v_2,\\
 a_1f_2=\gamma f_1+\zeta f_2,&c_1f_2+a_1v_2=\gamma v_1+\zeta v_2.
 \end{array}\tag{18}
\]

**hergeleitet (Prosa)** — Die erste Spalte gilt global, die zweite auf Ω mit Nullfortsetzung. Auf S₁ gibt die erste Zeile rechts (a₂−α)v₁=0 (weil c₂=0 und v₂=0). Also a₂=α auf S₁. Analog a₁=ζ auf S₂. Außerhalb S_ψ verschwinden v₁,v₂, und die zweite Spalte gibt

\[
 c_2 f_1=0,\qquad c_1 f_2=0\quad\text{auf }\Omega\setminus S_\psi.
 \tag{19}
\]

**hergeleitet (Prosa)** — Sei 0≠h₀∈W. Auf S₁ gilt (a₂−α)h₀=0, auf S₂ gilt c₁=0. Betrachte eine Ω-Stelle außerhalb S_ψ mit c₁h₀≠0. Nach (16)/(17) ist dort χ₁(h₀)f₁=c₁h₀≠0, also f₁≠0. Wegen (19) ist c₂=0; weil c₁≠0, ist zugleich f₂=0. Die erste Zeile links von (18) erzwingt a₂=α. Damit verschwindet das folgende Produkt an jeder Stelle, auch auf Y:

\[
 \boxed{c_1(a_2-\alpha)h_0=0.}\tag{20}
\]

**hergeleitet (Prosa)** — Der Vektor (a₂−α)h₀ liegt in H, weil h₀∈W. Er ist nach K35a nicht null, da a₂ eine nichtnullige Richtung ist. (20) widerspricht der Injektivität der c₁-Multiplikation auf H. Keine Annahme an die Nichtnulligkeit von β,γ oder an die Anzahl der Y-Fasern. Somit fallen alle vier B₁₀- und alle acht B₁₁-Tupel mit (B,R)=(2,0).

## 5. Ausschluss von B=1,R=1

### 5.1 Lineare E-Relation, Spur und Unabhängigkeit

**hergeleitet (Prosa)** — Jetzt dim E=3, dim W=1. Für 0≠h₀∈W gilt dim h₀P₁=3, h₀P₁⊆H. Also dim(E∩h₀P₁)≥2. Zwei unabhängige Elemente h₀ℓ,h₀ℓ′ daraus liefern die nichtnullige formale lineare Relation ℓ′(h₀ℓ)−ℓ(h₀ℓ′)=0; d.h. ein j=(e₀,e₁,e₂)≠0 in E³ mit Σ a_i e_i=0. Die Existenz folgt allein aus der Polynomblockstruktur in Restprofile §6.1; kein Rückgriff auf das Annullatorverbot auf ganz K′. Nach dem linearen Kernlemma ist η=1; die Konstruktion unten benötigt nur diese explizite Relation.

**hergeleitet (Prosa)** — Wegen ψ(E)=0 ist die Richtungspaarabbildung auf E im Kern von δ. Da R=1 und dim D_Ω^{err}=1, ist ker δ=A=Ff für einen Nichtnullvektor f∈K′; hier bedeutet ker δ die erste Projektion der Kernpaare. Genau: u_i(E)⊆A, und mindestens ein solcher Fehler ist nicht null, also f∈A und F_w(f)=b₀f. Schreibweise u_i(e)=φ_i(e)f auf E. Anwendung der ψ-Liftidentität auf die lineare Relation liefert

\[
 \Theta(j)=c_1e_1+c_2e_2=(\varphi_1(e_1)+\varphi_2(e_2))f|_\Omega=\alpha_0 f|_\Omega.
 \tag{21}
\]

**hergeleitet (Prosa)** — Θ ist auf J³₀ injektiv; deshalb α₀≠0 und f|Ω≠0. Weil e_i∈H liegen j,a₁j,a₂j in J³₀. Sie sind unabhängig: Eine Abhängigkeit würde eine nichtnullige affine Linearform auf mindestens einer nichtnulligen Komponente e_i∈J annullieren, entgegen K35a. Ihre Θ-Bilder sind α₀f|Ω, α₀a₁f|Ω, α₀a₂f|Ω. Daher

\[
 \boxed{f|_\Omega,\quad a_1f|_\Omega,\quad a_2f|_\Omega\text{ sind unabhängig}.}\tag{22}
\]

**hergeleitet (Prosa)** — Diese Unabhängigkeit ist invariant unter den nachfolgenden Richtungswechseln. Sie ist stärker als das benötigte Annullatorverbot auf der Fehlergeraden f, und gilt auch in B₁₁ mit h*=1. Der Spurtest der G1-Datei überträgt sich in folgender Form. Auf Ω gilt π(e_i)=b₀e_i, so u_B(j)|Ω=Θ(j), w_B(j)|Ω=b₀Θ(j); der Defektwert des Paars ist null, auch auf Y. Damit u_B(j)∈ker δ=Ff, und durch (21) u_B(j)=α₀f global. Einsetzen von π(a_i e_k) aus (2) liefert

\[
 u_B(a_i j)=f\left(\sum_{k=0}^2a_k\varphi_i(e_k)+\alpha_0a_i\right)\in\mathcal L.
 \tag{23}
\]

**hergeleitet (Prosa)** — Mit M=(φ_i(e_k))_{i,k=1,2} gilt tr M=α₀. Da ℒ zweidimensional ist und (22) gilt, haben die beiden nichtkonstanten Koeffizientenzeilen in (23) Rang höchstens eins; also det(M+α₀I₂)=0. In Charakteristik zwei ist diese Determinante det M+α₀ tr M+α₀²=det M. Also det M=0 und rk M=1. Anders als bei Δ_A=1 liefert die Spur allein noch keinen Widerspruch. Der folgende Trägerschluss vervollständigt ihn und benötigt nur (22), nicht eigens die Rang-eins-Normalform von M.

### 5.2 Ein Ratio-Wert des eindimensionalen Defektraums

**hergeleitet (Prosa)** — Nach (13) ist S_ψ eine einzige Ratio-Klasse. Wähle die beiden neuen unabhängigen Richtungen so, dass c₂=0 auf S_ψ, c₁ dort nirgends null ist. Schreibe ψ(h)=χ(h)ψ₀ mit χ≠0, ψ₀≠0 und E=ker χ; v=c₁ψ₀ ist ein Erzeuger des Defektraums. Wähle g∈ℒ mit δ(g)=v. Dann bilden f,g eine Basis von ℒ, δ(f)=0. Aus (2)/(12) folgt für Funktionale φ,θ∈H*

\[
 \boxed{u_1(h)=\varphi(h)f+\chi(h)g,\qquad u_2(h)=\theta(h)f.}
 \tag{24}
\]

**hergeleitet (Prosa)** — Auf E sind φ und θ nicht beide null, denn R=1. Wären ihre Restriktionen auf E unabhängig, könnten wir die beiden Werte auf E getrennt vorschreiben. Die erste Zeile von (15) ergäbe dann a₁f,a₂f∈ℒ. Das widerspricht (22), weil f∈ℒ und dim ℒ=2. Also sind φ|E und θ|E abhängig. Es bleiben genau die folgenden zwei Alternativen.

### 5.3 θ|E=0

**hergeleitet (Prosa)** — Dann φ|E≠0. Wähle e∈E mit φ(e)=1. (15) ergibt a₂f∈ℒ und δ(a₂f)=c₂ f (weil u₂(e)=0 und ψ(e)=0). Der rechte Ausdruck liegt in Fv, also ist er auf S_ψ getragen; auf S_ψ ist c₂=0. Somit c₂f=0 auf Ω (und auf Y ohnehin). Wegen (22) gilt ℒ=span(f,a₂f), also sogar c₂ℒ=0.

**hergeleitet (Prosa)** — Für 0≠h₀∈W liefert (16) außerhalb S_ψ c₂h₀=θ(h₀)f. An einer Stelle mit c₂≠0 ist f=0, also c₂h₀=0. Auf S_ψ ist c₂=0. Damit c₂h₀=0 global, Widerspruch. Es ist nicht erforderlich, θ auf ganz H null zu setzen.

### 5.4 θ|E≠0

**hergeleitet (Prosa)** — Wegen der Abhängigkeit gilt φ|E=κ θ|E. Ersetze die erste Richtung durch die erste plus κ-mal die zweite; dann ist die erste Fehlerkomponente auf E null. c₁ bleibt auf S_ψ unverändert und v=c₁ψ₀ bleibt derselbe Vektor, weil c₂=0 dort. Das verbleibende φ ist ein Vielfaches von χ und kann durch Ersetzen von g durch g+cf absorbiert werden, ohne δ(g)=v zu verändern. In der neuen Notation haben wir also

\[
 u_1(h)=\chi(h)g,\qquad u_2(h)=\theta(h)f,\qquad \theta|_E\ne0.
 \tag{25}
\]

**hergeleitet (Prosa)** — Wähle e∈E mit θ(e)=1. Gleichung (15) gibt a₁f∈ℒ und δ(a₁f)=c₁f∈Fv. Nach (22) sind f und a₁f unabhängig. Deshalb gibt es α,β mit β≠0, so dass

\[
 a_1f=\alpha f+\beta g,\qquad c_1f=\beta v.
 \tag{26}
\]

**hergeleitet (Prosa)** — Die zweite Identität ist δ der ersten und stimmt mit (15) überein. Nun sind χ und θ auf H unabhängig, da θ|ker χ≠0. Wähle h∈H mit χ(h)=1 und θ(h)=0. Gleichung (15) ergibt a₂g∈ℒ und δ(a₂g)=c₂g+a₂v∈Fv. Insbesondere

\[
 c_1f=0,\qquad c_2g=0\qquad\text{auf }\Omega\setminus S_\psi.
 \tag{27}
\]

**hergeleitet (Prosa)** — Aus g=β^{-1}(a₁−α)f folgt dort auch c₁g=0. Weil c₁,c₂ auf Ω nicht beide null sind, gilt g=0 auf Ω\S_ψ. Also dort (a₁−α)f=0. Für 0≠h₀∈W folgt aus (16)/(25) außerhalb S_ψ c₂h₀=θ(h₀)f; Multiplikation mit a₁−α ergibt null. Auf S_ψ ist c₂=0, auf Y ebenso. Damit

\[
 \boxed{c_2(a_1-\alpha)h_0=0.}\tag{28}
\]

**hergeleitet (Prosa)** — Wieder liegt der Nichtnullvektor (a₁−α)h₀ in H (W und K35a), während (28) die c₂-Injektivität verletzt. Das schließt die zweite Alternative aus. Also fallen auch alle vier B₁₀- und acht B₁₁-Tupel mit (B,R)=(1,1).

## 6. Einordnung der beiden Ausschlüsse

**hergeleitet (Prosa)** — Die neuen Argumente verwenden nur die erste Projektion des Gram-Paarraums (injektiv wegen U=0), die Surjektivität der gerichteten Paare auf H (B+R=2), die beiden Komponenten der gemischten Koszul-Identität (15) und die Liftidentität auf W. Der B=1-Zweig benötigt zusätzlich die Nichtnullrelation in E³, die aus dim(E∩h₀P₁)≥2 folgt. Der Spurtest ist mit dieser Rechnung verträglich; der Widerspruch selbst stammt aus (20) bzw. (28). Insbesondere ist es nicht nötig, ein Annullatorverbot für ganz K′ auf B₁₁ mit h*=1 zu übertragen. Es genügt K35a auf dem einen Nichtnullvektor h₀ und die kombinierte c-Injektivität auf H. Der quadratische Diagonalkern der B-Profile wird nicht als null vorausgesetzt; er spielt bei diesen 24 Tupeln nach Eintritt der Paar-Sättigung keine weitere Rolle.

**hergeleitet (Prosa)** — Rechnerprüfbarer Kern der Rechnung: Für eine hypothetische Zerlegung bestimme zuerst die Basis der zwei-dimensionalen Lösung (6) als lineares System in zwei K′-Vektoren. Prüfe U=0 und bilde die Matrix δ, ihre Bildbasis und den Rang. Prüfe (13) für zwei gute unabhängige Richtungen sowie die beiden Gleichungen (15) auf einer Basis von H. Bei B=2 zerlege δ(ℒ) nach dem diagonalen Ratio-Operator; bei B=1 bestimme eine lineare Relation in E∩h₀P₁ und bilde (21)/(22). Die Vektoren in (20) oder (28) werden dann direkt ausgerechnet, einschließlich ihrer Zugehörigkeit zu H. Damit ist jeder Widerspruch auf lineare Algebra, punktweise Multiplikation und einen invertierbaren Richtungswechsel zurückgeführt. Es gibt keinen Suchschritt mit unbekanntem Träger, der als Eingabe benötigt würde.

**offen** — Bei Δ_A>2 kann B+R kleiner als dim 𝒟 sein; dann ist (13) mit dem ganzen Defektraum nicht mehr gerechtfertigt. Bei U≠0 ist die erste Paarprojektion nicht injektiv; dann kann der erste Fehlerwert das zweite Fehlerbild nicht mehr eindeutig bestimmen. Beide Voraussetzungen müssen bei jeder Weiterverwendung ausdrücklich geprüft werden. Der Ausschluss der B-Profile als Ganzes folgt hier nicht.

## 7. Optional E₁₁ mit Δ_A=2 (Charakteristik 2)

**hergeleitet (Prosa)** — Hier n=4,s=0,h*=0,g=0,d=1, m=11,r=54, ρ_J=12, |Ω|=14, |Y|=40, dim S=21, dim C=34. Der Paarraum ist nach (4)/(6) erneut zweidimensional. Die Abzählung in §8 liefert 66 Hilfstupel, darunter 20 mit u=0 und 46 mit u=1. Bei u=0 gilt d_Ω=q=1, ℓ₀=2; bei u=1 gilt d_Ω+q=1, ℓ₀=0 und 𝒟=U². W=0, also ist der Lift-Schluss (20)/(28) nicht verfügbar. Die folgenden zwei Teilfilter sind unabhängig davon.

### 7.1 B=2,R=0 und L<10: fehlerfreier Diagonalkern

**hergeleitet (Prosa)** — E hat Dimension zwei und u_i(E)=ψ(E)=0. Für x∈K₂(E) schreibe wie in (G18) der G1-Datei T_x als obere Dreiecksmatrix der sechs Koeffizienten, j(x)=T_xa∈J³₀, G(x)=(T_x+T_x^T)a∈J³₀. Die Abbildung x↦(u_B(j(x)),w_B(j(x))) hat Rang höchstens dim 𝒟=2. Ihr Kern hat Dimension mindestens dim K₂(E)−2≥12−L−2. Auf diesem Kern verschwinden beide Fehler, und die Kopplung (G19) liefert Θ(G(x))=0; also G(x)=0. In Charakteristik zwei sind x₁=a₂x₄, x₂=a₁x₄; wegen x₁,x₂,x₄∈H folgt x₄∈W=0. Somit ist x rein diagonal. Für seine drei Diagonalkoeffizienten e_i∈E gilt

\[
 \sum_i a_i^2 e_i=0\text{ global},\qquad \sum_i b_i^2e_i=0\text{ auf }\Omega.
 \tag{29}
\]

**hergeleitet (Prosa)** — Die zweite Gleichung benutzt w_B=0 und π(a_i e)=b_i e auf Ω aus ψ(E)=u_i(E)=0. Schreibe n_ω=a_ω×b_ω; dann ist das Tripel auf Ω punktweise proportional zu n_ω^{[2]}. Die drei e_i sind wegen dim E=2 linear abhängig. Wähle eine Nichtnullrelation Σ l_i e_i=0 und erweitere F, falls nötig, um die Quadratwurzeln der l_i. An jeder Ω-Stelle, an der eine Komponente nichtnull ist, gilt Σ√l_i n_i=0; auf Y sind n_i=0. Für eine nichtnullige Komponente e_j ergibt sich Σ n_i(√l_i e_j)=0 global. Aber die Abbildung H³→F^Ω, (h_i)↦Σ n_i h_i, ist injektiv: sie ist Θ∘Δ bis auf Vorzeichen/Permutation und W=0. Das widerspricht der Nichtnulligkeit des Tripels (Körpererweiterungen erhalten alle verwendeten Ränge). Also ist der fehlerfreie Teil des quadratischen Kerns null und

\[
 \dim K_2(E)\le2,\qquad L\ge12-2=10.
 \tag{30}
\]

**hergeleitet (Prosa)** — Dieses Argument benutzt die gesamte Paarabbildung, nicht ihre erste Projektion, und gilt daher für u=0 und u=1. Es schließt alle vier Treffer mit k_H=7,L=9 aus.

### 7.2 u=0,B=2,R=0,k_H≥10: Ratio-Sättigung und Annullatorverbot

**hergeleitet (Prosa)** — Hier gelten (12)–(15) mit δ Isomorphismus genau wie in §4. Das Annullatorverbot (25) der Restprofile bzw. §5.1 der G1-Datei gilt für dieses E₁₁-Profil bei k_H≥10; seine Präsentationsvoraussetzungen n=4,h*=0,g=0,e=0 sind erfüllt. Wir können das fehlende W durch dieses stärkere Verbot ersetzen. Im Ein-Ratio-Fall wähle wie in §4.1 u₂(H)=0. Da u₁(H)=ℒ (erste Richtung gut auf S_ψ und δ Isomorphismus), folgt aus (15) a₂ℒ⊆ℒ. Der diagonale Multiplikator a₂ ist auf jedem invarianten Unterraum diagonalisierbar über F (seine Eigenwerte sind die auftretenden Koordinatenwerte). Eine Nichtnull-Eigenlinie in ℒ liefert den verbotenen affinen Annullator.

**hergeleitet (Prosa)** — Im Zwei-Ratio-Fall gilt (18)/(19) unverändert. Ist β=0 oder γ=0, so liefert a₂f₁=αf₁ bzw. a₁f₂=ζf₂ sofort einen affinen Annullator. Andernfalls haben f₁,f₂ denselben Träger, da beide aus der jeweils anderen durch affine Multiplikation entstehen. Auf S₁ gilt a₂=α, also f₂=0 durch die erste Gleichung in (18), und somit auch f₁=0. Auf S₂ analog. Außerhalb S_ψ geben (19) und der gleiche Träger: Wo eine der beiden f_i nicht null wäre, müssten c₁=c₂=0 gelten. Also ist ℒ ganz auf Y getragen.

**hergeleitet (Prosa)** — In dieser Lage folgt a_iℒ⊆ℒ auch global. In der Tat d_Ω=1=d und U=0 implizieren dim(C|Y)=dim(K′|Y)=21, also C|Y=K′|Y. Da a_iK′⊆C, ist W_Y=K′|Y invariant unter a_i. Damit ist auch M_{Y,0}={x∈W_Y:b₀x∈W_Y} invariant unter a_i, da die Multiplikatoren kommutieren. Wegen U=0 identifiziert die Restriktion ℒ mit M_{Y,0}; weil ℒ ganz auf Y getragen ist, hebt sich die Invarianz ohne Ω-Abweichung auf ℒ zurück. Eine Eigenlinie liefert erneut den affinen Annullator. Damit fallen die beiden Treffer u=0,B=2,R=0,k_H=10,11.

**offen** — Für E₁₁ verbleiben nach diesen beiden Filtern 60 Hilfstupel. Insbesondere bei u=1 ist 𝒟=U² nicht der Graph eines Operators auf der ersten Projektion, und bei B+R<2 ist die Sättigung (13) nicht automatisch vorhanden. Bei u=0,B=1,R=1,k_H≥10 kann man die Trägerrechnung bis (24) und (27) mit dem Annullatorverbot statt (22) führen; ohne W≠0 folgt jedoch nicht derselbe Widerspruch. Diese weiteren Fälle sind nicht als Ausschlüsse gezählt. §8 gibt die verbleibenden Gruppen aus. Der Fall E₁₁ mit Δ_A=2 ist nicht vollständig bearbeitet.

## 8. Ausgeführte Abzählung mit Code und Rohausgabe

**hergeleitet (Prosa)** — Das folgende eigenständig auf Δ_A=2 spezialisierte Skript implementiert die in §1 genannten Filter aus Restprofile §9; die Produktbereiche sind durch (3)/(4) verkleinert, keine aus dem Radarbericht übernommenen Trefferzahlen. Die Ausgabe für B₁₀/B₁₁ listet jedes Hilfstupel, die optionale E-Liste gibt alle verbleibenden Gruppen mit Anzahl aus. Die Zeile `after new arguments` kodiert die oben symbolisch hergeleiteten Ausschlüsse; sie ist keine numerische Brent-Prüfung. Bei E₁₁ werden nur die zwei in §7 explizit behandelten Filter angewendet.

```python
from itertools import product
from collections import Counter

# Specialization of the filters of Restprofile (3),(4),(6),(14)-(19),
# (25)-(27) to g=0,d=1,n=4,e=0, Delta_A=2, char=2.
def enumerate2(m,s,h):
    n=4; v=n-s; rho=m+1; S=2*m-1
    for k in range(max(n+3,8 if s else 7),min(m,3*v)+1):
      for L in range(max(3*k-rho,10 if s else 6), min(S,3*k-rho+h,n+5*v)+1):
       for u,dO,q in product(range(2),repeat=3):
        if u+dO+q!=2: continue
        ell=1+q-u; ell0=dO+q-u
        if min(ell,ell0)<0: continue
        us=u
        for eps,sig,p in product(range(3),range(3),range(2)):
         if p>min(q,sig) or sig>1+p or s>2*(eps+sig): continue
         for nu,B,R,t in product(range(eps+1),range(5),range(min(eps,1)+1),range(s+1)):
          N=4-B
          if B+R>min(4,eps+sig) or nu+sig>2: continue
          if s>t+B or t>N or 2*t>B+min(1,2*R,2*nu): continue
          if R==nu==0 and B==2*t and s>t: continue
          jrel=12-k-2*s
          if jrel<0: continue
          extra=0 if jrel<=2 else jrel//2
          if eps+sig>B+R+h+extra: continue
          for aU,ab,eo,eta in product(range(2),repeat=4):
           if aU>min(1,us) or ab>u or ab>aU: continue
           if 1-aU>ell or nu>ell0: continue
           if sig>us or eps-nu>us or p>us-aU: continue
           if not max(0,sig+aU-us)<=sig-p<=aU: continue
           if eo>min(1,2*R) or eta>eo: continue
           if R==1 and aU==1 and eo!=1: continue
           if aU==1 and eta!=0: continue
           if R==1 and 1-aU>ell0: continue
           if nu==0 and (B>2*u-ab or R>ab): continue
           if 2*t>B+min(0 if aU==1 else eo,2*nu): continue
           if 6*N>L+h+3*B+3*eta-s: continue
           qY=min(ell0,4*nu+h)
           if nu>qY or eps+sig>2*u+ell0: continue
           if 3*N-eta>k: continue
           j=max(0,3-B) if s==1 else 0
           if j*(j-1)//2>eta: continue
           if s and nu==0 and u==1 and B+R==2: continue
           if s and nu==0 and u==1 and B==1 and ab==1: continue
           if not s and k>=10 and nu==0 and u==1 and B+R==2: continue
           delta=min(2*v+B,2*N,h+v+B)
           if s: delta=min(delta,3,16-L)
           if not s and k==11 and h==0: delta=0
           if 6*N>L+qY+3*eo+delta: continue
           yield (k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO)

def main():
    for name,m,s,h in [('B10',10,1,0),('B11',11,1,1),('E11',11,0,0)]:
        rows=list(enumerate2(m,s,h))
        print(name,'Delta_A=2:',len(rows))
        if name.startswith('B'):
            print('k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO')
            for row in rows: print(row)
            print('B,R:',sorted(Counter(row[7:9] for row in rows).items()))
            # New proof: u=0, B+R=2 and s=1, both branches.
            assert all(row[10]==0 and row[7]+row[8]==2 and row[7:9] in [(1,1),(2,0)] for row in rows)
            print('after new arguments:',0)
        else:
            print('u counts:', sorted(Counter(row[10] for row in rows).items()))
            def why(row):
                k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO=row
                if B==2 and R==0 and L<10: return 'diagonal'
                if u==0 and B==2 and R==0 and k>=10: return 'annihilator'
                return 'open'
            print('new filter:',sorted(Counter(map(why,rows)).items()))
            print('remaining groups (k,L,u,B,R): count')
            for key,count in sorted(Counter((a[0],a[1],a[10],a[7],a[8]) for a in rows if why(a)=='open').items()):
                print(key,count)
if __name__=='__main__': main()
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe (`python /tmp/gram2_enum.py`):

```text
B10 Delta_A=2: 8
k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO
(8, 13, 1, 0, 2, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1)
(8, 13, 1, 0, 2, 0, 2, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1)
(8, 13, 1, 0, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1)
(8, 13, 1, 0, 2, 0, 2, 2, 0, 1, 0, 0, 0, 0, 0, 0, 1)
(9, 16, 1, 0, 2, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1)
(9, 16, 1, 0, 2, 0, 2, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1)
(9, 16, 1, 0, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1)
(9, 16, 1, 0, 2, 0, 2, 2, 0, 1, 0, 0, 0, 0, 0, 0, 1)
B,R: [((1, 1), 4), ((2, 0), 4)]
after new arguments: 0
B11 Delta_A=2: 16
k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO
(8, 12, 1, 0, 2, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1)
(8, 12, 1, 0, 2, 0, 2, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1)
(8, 12, 1, 0, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1)
(8, 12, 1, 0, 2, 0, 2, 2, 0, 1, 0, 0, 0, 0, 0, 0, 1)
(8, 13, 1, 0, 2, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1)
(8, 13, 1, 0, 2, 0, 2, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1)
(8, 13, 1, 0, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1)
(8, 13, 1, 0, 2, 0, 2, 2, 0, 1, 0, 0, 0, 0, 0, 0, 1)
(9, 15, 1, 0, 2, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1)
(9, 15, 1, 0, 2, 0, 2, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1)
(9, 15, 1, 0, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1)
(9, 15, 1, 0, 2, 0, 2, 2, 0, 1, 0, 0, 0, 0, 0, 0, 1)
(9, 16, 1, 0, 2, 0, 2, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1)
(9, 16, 1, 0, 2, 0, 2, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1)
(9, 16, 1, 0, 2, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1)
(9, 16, 1, 0, 2, 0, 2, 2, 0, 1, 0, 0, 0, 0, 0, 0, 1)
B,R: [((1, 1), 8), ((2, 0), 8)]
after new arguments: 0
E11 Delta_A=2: 66
u counts: [(0, 20), (1, 46)]
new filter: [('annihilator', 2), ('diagonal', 4), ('open', 60)]
remaining groups (k,L,u,B,R): count
(8, 12, 0, 1, 1) 1
(8, 12, 0, 2, 0) 1
(8, 12, 1, 2, 0) 3
(9, 15, 0, 1, 0) 2
(9, 15, 0, 1, 1) 3
(9, 15, 0, 2, 0) 1
(9, 15, 1, 1, 0) 15
(9, 15, 1, 1, 1) 2
(9, 15, 1, 2, 0) 3
(10, 18, 0, 1, 0) 1
(10, 18, 0, 1, 1) 3
(10, 18, 1, 1, 0) 10
(11, 21, 0, 0, 1) 1
(11, 21, 0, 1, 0) 1
(11, 21, 0, 1, 1) 3
(11, 21, 1, 1, 0) 10
```

**offen** — Keine Behauptung über die Realisierbarkeit eines der übrigen E-Hilfstupel, keine rechnerische Suche nach Verfahren. Die numerische Basis sind die Filter der Restprofile, deren Prosaabhängigkeiten bei einer späteren Formalisierung beibehalten werden müssen. Die hier neue Ausschlusskette selbst braucht nach Feststellung (5) keine vollständige allgemeine Kernabrechnung mehr.

## 9. Bilanz

| Gegenstand | Hilfstupel vorher | Neu ausgeschlossen | Ergebnis / Hebel |
|---|---:|---:|---|
| B₁₀, Δ_A=2, B=2,R=0 | 4 | 4 | **hergeleitet (Prosa)** — Ratio-Zerlegung, (18)–(20) |
| B₁₀, Δ_A=2, B=1,R=1 | 4 | 4 | **hergeleitet (Prosa)** — (21)–(28), beide Fälle |
| B₁₁, Δ_A=2, B=2,R=0 | 8 | 8 | **hergeleitet (Prosa)** — gleicher Lift, unabhängig von h*=1 |
| B₁₁, Δ_A=2, B=1,R=1 | 8 | 8 | **hergeleitet (Prosa)** — gleicher Fehlergeradenhebel |
| B₁₀/B₁₁ zusammen, Δ_A=2 | 24 | 24 | **hergeleitet (Prosa)** — kein verbleibendes Hilfstupel |
| E₁₁, Δ_A=2, k_H=7,L=9 | 4 | 4 | **hergeleitet (Prosa)** — Diagonalkern (29)–(30) |
| E₁₁, Δ_A=2,u=0,B=2,R=0,k_H≥10 | 2 | 2 | **hergeleitet (Prosa)** — Ratio und Annullatorverbot |
| E₁₁, Δ_A=2 insgesamt | 66 | 6 | **offen** — 60 verbleibende Hilfstupel nach diesen Filtern |
| Größere Überschüsse, unabhängige Gegenlesung, Lean | — | — | **offen** — nicht Gegenstand der Ausschlüsse |
