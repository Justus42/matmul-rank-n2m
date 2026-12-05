Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Antwort von ChatGPT auf `auftrag-kernungleichung.md`, von Justus übergeben.

# Kernungleichung in Charakteristik 2 bei d ≥ 1

**übernommen (Quelle)** — Auftrag: `erkundung/char2-allgemein/auftrag-kernungleichung.md`, Repo `Justus42/matmul-rank-n2m`, `main` am SHA [`e2c53106f3252ad7de2103a213e8d1d38d13f19a`](https://github.com/Justus42/matmul-rank-n2m/commit/e2c53106f3252ad7de2103a213e8d1d38d13f19a), Merge von PR #506. Gelesen wurden nur der Auftrag und die dort genannten sieben Dateien (einschließlich Bericht 11). Die Zeilennummern unten beziehen sich auf diesen Commit. Abkürzungen: Q = `erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean`; B = `…/paket-2/SlopeBrentMoving.lean`; QB = `…/paket-4/SlopeQuadraticBound.lean`; Ha = `…/paket-11/SlopeHasse.lean`. Kein Lean-Lauf, keine Änderung am Repo, keine numerische Suche ausgeführt. Alle neuen Rechnungen unten sind symbolisch.

**hergeleitet (Prosa)** — Ergebnis: W2a lässt sich durch einen anderen Zeugen tatsächlich umgehen, ohne das Zielbudget `qY + 3 dim EE` zu vergrößern. Übrig bleibt ein reiner Diagonalkern mit zusätzlichen ersten Brent-Bedingungen. Für W1 liefert T-17′ die gerichtete Dimensionsfassung mit dem Zusatzraum S∩U. Außerdem gibt es einen direkten, charakteristikfreien Weg über V₀, der W2 vollständig umgeht und nur noch die Größe eines projizierten zweiten Fehlerraums benötigt. Eine absolute Konstante K ≤ 3 oder eine unbedingte Schranke s ≤ Ax+B folgt daraus noch nicht.

## 1. W2: exakter Verlust des alten Zeugen und ein anderer Zeuge

### 1.1 Der alte Zeuge in Charakteristik 2

**übernommen (Quelle)** — Q:29–57,111–122,244–292,321–325. Schreibe F für den Rahmenkörper, E=H_e=ker ψ, N=dim E=n−b_E, a=(1,a₁,a₂)^T und b=(b₀,b₁,b₂)^T. Alle Produkte von Vektoren im Koeffizientenraum sind koordinatenweise. K₂ ist der Kern der Auswertung E⁶ → V mit Gewichten (1,a₁,a₂,a₁²,a₁a₂,a₂²). Der alte Zeuge W ist `quadraticWitness`; seine Zielräume können auf drei Kopien von EE|_Ω und eine Kopie von im(u|_Y) eingeschränkt werden (Q:435–456). Θ ist auf J³₀ injektiv (Q:351–354), sein Bild ist Z, und Z∩K′=0 (Q:380–384). Der Fehler u ist in K′.

**hergeleitet (Prosa)** — Trenne die Diagonalkoeffizienten x_D=(x₀,x₃,x₅) und die gemischten x_M=(x₁,x₂,x₄). Setze

\[
D(x_D)=x_0+a_1^2x_3+a_2^2x_5,\qquad
M_2(x_M)=a_1x_1+a_2x_2+a_1a_2x_4.
\]

**hergeleitet (Prosa)** — In Charakteristik 2 ist `symmSix` die alternierende Matrix mit Null auf der Diagonale. Sie und folglich der alte Zeuge W hängen nur von x_M ab. Auf dem ganzen E³ der gemischten Koeffizienten ist die Zeugenformel definiert: die Zeilensyzygie ist dort immer eine Syzygie, weil a^T symmSix(x) a=0 identisch (Q:278–292). Nenne diese Abbildung W_M. Sei

\[
C_M=\{y\in E^3:M_2(y)\in\operatorname{im}D,\ W_M(y)=0\}.
\]

**hergeleitet (Prosa)** — Projektion auf die gemischten Koeffizienten liefert eine kurze exakte Folge

\[
0\longrightarrow\ker D\longrightarrow\ker(W|_{K_2})
\longrightarrow C_M\longrightarrow0.
\tag{1}
\]

**hergeleitet (Prosa)** — Die Surjektivität rechts gilt, weil für jedes y∈C_M ein Diagonalvektor mit D(x_D)=−M₂(y) existiert; alle solchen Urbilder unterscheiden sich um ker D. Damit ist der Verlust an Injektivität des alten Zeugen exakt

\[
\ell_{\rm alt} = 3N-\operatorname{rk}D+\dim C_M.
\tag{2}
\]

**hergeleitet (Prosa)** — W2b ist also nicht einfach „drei Dimensionen“, sondern der Kern einer Auswertung mit drei E-Eingaben. Schon die erste Komponente D|_{E⊕0⊕0} ist injektiv, folglich 0≤dim ker D≤2N. Der zusätzliche Term dim C_M gehört zu W2a. Bei x im Zeugen-Kern folgt aus Q:327–349 und :371–388 in Charakteristik 2 nur u(j)=0, nicht Θ(j)=0. Gleichwohl ist die Abbildung C_M → ker u, y↦symmSix(y)a, injektiv: Falls ihr Wert null ist, sind alle Zeilensummen null; zusammen mit den verschwindenden Zeilenfehlern auf Ω liefert Q:392–406 (ohne jede Division durch 2) das Verschwinden aller Matrixeinträge. Für die gemischten Einträge genügt das unmittelbar. Ihr Bild liegt sogar im Koszulbild auf E³, denn die alternierenden Zeilen sind die Koszul-Syzygie mit Koeffizienten (x₁,x₂,x₄) bis auf die in Charakteristik 2 unerheblichen Vorzeichen (vgl. Q:596–619). Damit dim C_M≤dim(ker u ∩ im(koszulOnH)).

**hergeleitet (Prosa)** — Wichtig: (2) misst den exakten Verlust der Injektivität, nicht notwendigerweise den kleinsten Zusatz in der Ungleichung `dim K2 ≤ qY+3 dim EE+c`. Denn die tatsächliche Bilddimension des Zeugen kann deutlich unter seinem Zielraumbudget liegen. Aus (2) folgt ein zulässiger, aber nicht notwendig scharfer Zusatz ℓ_alt. Insbesondere wäre es unzulässig, den Zielraumverlust und die Nullität des Zeugen gleichzusetzen.

### 1.2 Neuer oberer Dreieckszeuge: W2a wird umgangen

**hergeleitet (Prosa)** — Anstelle der Verdoppelung der Diagonale wähle für x∈K₂ die obere Dreiecksmatrix

\[
T(x)=\begin{pmatrix}
x_0&x_1&x_2\\0&x_3&x_4\\0&0&x_5
\end{pmatrix}.
\tag{3}
\]

**hergeleitet (Prosa)** — Definiere j=T(x)a. Jede Zeile ist eine E-Linearkombination in dem Sinn, dass ihre Koeffizienten in E liegen; die mit a multiplizierten Koeffizienten liegen in J nach Q:80–87. Weil a^T T(x)a genau die quadratische Auswertung (nicht das Doppelte davon) ist, gilt j∈J³₀. Außerdem ist j_A=(T+T^T)a∈J³₀, da a^T(T+T^T)a=2a^TTa=0. In Charakteristik 2 hat T+T^T nur die drei gemischten Koeffizienten als obere bzw. untere Einträge.

**hergeleitet (Prosa)** — Für Zeile i definiere e_i=rowError(T_i)=u₁(T_{i1})+u₂(T_{i2}), wobei hier u₁,u₂ die beiden `uOnHE`-Richtungen sind und die Spaltenindizes 0,1,2 laufen. Es gilt e_i∈EE nach Q:294–299. Der neue Zeuge sei

\[
W_T(x)=(e_0|_\Omega,e_1|_\Omega,e_2|_\Omega,u(j)|_Y).
\tag{4}
\]

**hergeleitet (Prosa)** — Die Zeilenidentität Q:301–319 gilt für jede Zeile aus E³, nicht nur für symmetrische Matrizen. Auf Ω lautet sie e_i=π(j_i)+∑_k b_kT_{ik}. Mit `brentU_apply` aus Q:345–349 bzw. B:124–134 folgt deshalb

\[
\begin{aligned}
\sum_i a_i e_i
 &=\sum_i a_i\pi(j_i)+a^T T b\\
 &=u(j)+b^T T a+a^T T b\\
 &=u(j)+\Theta(j_A).
\end{aligned}
\tag{5}
\]

**hergeleitet (Prosa)** — Genau hierin liegt der Unterschied zur alten Kopplung u(j)+2Θ(j): Wir erhalten Θ einer anderen, alternierenden Syzygie, ohne davor einen Faktor 2 zu haben. Sei nun W_T(x)=0. Auf Ω ergibt (5) u(j)=−Θ(j_A). Auf Y sind beide Seiten null, die linke nach (4), die rechte nach Q:75–78. Somit u(j)∈K′∩Z=0; also Θ(j_A)=0. Die charakteristikfreie Injektivität aus Q:351–354 ergibt j_A=0.

**hergeleitet (Prosa)** — Aus den Zeilen 1 und 2 von j_A=0 (Indizes 0,1,2) folgt mit h=x₄:

\[
x_1=a_2h,\qquad x_2=a_1h.
\tag{6}
\]

**hergeleitet (Prosa)** — Nun benutzt man gezielt nur die erste Zeile des neuen Zeugen. Da h,x₁,x₂∈E⊆H, ist a₁a₂h∈J. Auf Ω gilt nach Q:231–242

\[
\begin{aligned}
0=e_0&=u_1(a_2h)+u_2(a_1h)\\
 &=\pi(a_1a_2h)+b_1a_2h+
   \pi(a_2a_1h)+b_2a_1h\\
 &=c_1a_2h+c_2a_1h.
\end{aligned}
\tag{7}
\]

**hergeleitet (Prosa)** — Hier verschwinden die beiden π-Terme wegen Charakteristik 2; ferner b_i=c_i+a_i b₀, sodass die beiden zusätzlichen a₁a₂b₀h-Terme ebenfalls verschwinden. Auf Y gilt dieselbe letzte Gleichung, weil c₁=c₂=0 (Q:59–65). `c_comb_injective` ist charakteristikfrei, wird z.B. in Ha:514 verwendet; angewandt auf die H-Eingaben x₁=a₂h und x₂=a₁h liefert es x₁=x₂=0. Nun gilt a₁h=0. Für ein nichtnulles h∈H sind h,a₁h,a₂h linear unabhängig; dies ist genau der Dreierminor, den die gelesene Astra-Antwort `erkundung/astra-lage-10/openrouter/astra-char2-k52.md` im Absatz zu `degree_two_independent` verwendet. Daraus h=0. Selbst ohne diesen letzten übernommenen Eingang wäre der verbleibende Rest klar isoliert: h∈H∩ker(a₁·)∩ker(a₂·). Mit K35a verschwindet er.

**hergeleitet (Prosa)** — Damit ist jedes Element des Kerns von W_T rein diagonal. Für ein rein diagonales Element (h₀,h₁,h₂) in E³ lautet j=(h₀,a₁h₁,a₂h₂). Die erste Zeile des Zeugen ist dann automatisch null, die anderen beiden sind u₁(h₁)|_Ω und u₂(h₂)|_Ω. Wenn sie verschwinden, gibt (5) u(j)|_Ω=0, weil j_A=0. Der Y-Teil ist genau der letzte Teil des Zeugen. Folglich ist sein Kern exakt der folgende Raum:

\[
\begin{split}
D_*:=\{(h_0,h_1,h_2)\in E^3:\;&h_0+a_1^2h_1+a_2^2h_2=0,\\
&u_1(h_1)|_\Omega=0,\ u_2(h_2)|_\Omega=0,\\
&u(h_0,a_1h_1,a_2h_2)=0\}.
\end{split}
\tag{8}
\]

**hergeleitet (Prosa)** — Schreibe δ_T=dim D_*. Wegen (4) und Rang-Nullität erhält man die neue W2-Fassung

\[
\boxed{\dim K_2\le q_Y+3\dim EE+\delta_T.}
\tag{9}
\]

**hergeleitet (Prosa)** — Genauer darf 3 dim EE durch 3 dim(EE|_Ω) ersetzt werden. Außerdem gilt

\[
0\le\delta_T\le\dim\ker D\le2N,
\quad
\delta_T\le\dim\ker(u_1|_\Omega:E\to F^\Omega)+
              \dim\ker(u_2|_\Omega:E\to F^\Omega).
\tag{10}
\]

**hergeleitet (Prosa)** — Der letzte Schritt ist die Injektivität der Projektion auf (h₁,h₂), da h₀ durch die quadratische Relation bestimmt ist. Damit ist W2a in der Dimensionsschranke tatsächlich umgangen: Der zusätzliche gemischte Beitrag C_M aus (2) ist im neuen Zeugen nicht mehr vorhanden. Das gilt unabhängig von d und setzt keine Division durch 2 voraus. Für die Lean-Übertragung kann man die vorhandenen Definitionen `rowHE`, `rowError`, `row_error_identity`, `theta_inj_zero` und den Rangteil von `quadratic_kernel_bound` weiterverwenden; ersetzt werden `symmSix`, `sum_alpha_rows`, `quadratic_coupling` und der Injektivitätsschritt. Statt Injektivität wird die Kernidentifikation (8) benötigt.

**offen** — Die Frage nach einem absoluten Zusatz ≤3 reduziert sich auf δ_T (oder auf eine bessere Schätzung der tatsächlich genutzten Zeugen-Bilddimension). Weder δ_T≤3 noch ein in zulässigen Algorithmen beliebig großer δ_T ist hier hergeleitet. Insbesondere ist der neue Zeuge kein Ausschluss des Profils A bei d=0. In diesem Profil könnten bei verschwindenden ersten Fehlern die Bedingungen in (8) auf die nackte Diagonalrelation zurückfallen.

### 1.3 Warum der bekannte Frobenius-Minor allein keinen konstanten Diagonalverlust garantiert

**hergeleitet (Prosa)** — Folgendes ist ein Gegenmodell nur für den Schluss von der Unabhängigkeit der sechs Monome auf einem h auf eine konstante Nullität der Diagonalauswertung, kein BilinearAlgorithm. Über GF(8) nehme den Auswertungsraum auf dem Gitter GF(8)² und a₁=X, a₂=Y als Koordinatenfunktionen. Setze E₀=span{1,X²}. Polynome vom Grad in jeder Variablen <8 werden injektiv ausgewertet (zweimal das Nullstellenargument für univariate Polynome). Für jedes nichtnulles h∈E₀ sind h,Xh,Yh,X²h,XYh,Y²h unabhängig: Eine Relation wäre das Produkt des nichtnullen Polynoms h mit einem nichtnullen Polynom vom Gesamtgrad ≤2, dessen Einzelgrade höchstens 4 sind. Das Produkt kann nicht identisch null auswerten. Dennoch hat D auf E₀³ Rang 5, da seine fünf verschiedenen Monome 1,X²,X⁴,Y²,X²Y² unabhängig sind; seine Quelle hat Dimension 6. Die Diagonalrelation (X²,1,0) ist nichtnull.

**hergeleitet (Prosa)** — Nimmt man L disjunkte Kopien des Gitters und die direkte Summe der E₀, so bleibt die Sechsmonom-Unabhängigkeit für jedes feste nichtnulles h erhalten (wähle eine nichtnullte Komponente). Die Diagonalauswertung hat Nullität L. Das zeigt, warum der Frobenius-Minor allein die gewünschte absolute Konstante nicht liefert. Es prüft weder Brent, Θ, FE noch die zusätzlichen Bedingungen von D_*. Kein Gegenbeispiel zur Zielungleichung.

## 2. W1: gerichtete Hasse-Schranke und ein Weg ohne W2

### 2.1 Der charakteristikfreie gerichtete Ersatz

**übernommen (Quelle)** — B:247–274,342–407 und Ha:340–387. Für eine konstante Richtung λ sei u_λ=`directionalU`, w_λ=`directionalW`, H_λ ihr gemeinsamer Domain, ε=dim im u_λ, ν=dim im(u_λ|_Y). Die beiden gerichteten Fehler sind bis zum Vorzeichen die Brent-Fehler der gerichteten Syzygie. Es gilt ε≤g+2d ohne 2≠0 (B:256–274). Ha:376–387 liefert w(ker u)⊆S∩U.

**hergeleitet (Prosa)** — Ist h∈ker u_λ, so ist die gerichtete Syzygie j im Kern von u. Daher folgt unmittelbar aus Ha:376 und B:247–253:

\[
W_\lambda:=w_\lambda(\ker u_\lambda)\subseteq S\cap U.
\tag{11}
\]

**hergeleitet (Prosa)** — Dies ist eine gerichtete Fassung von T-17′, aber nicht die ursprüngliche stärkere Fassung T-18 mit im u_λ∩U. Man muss dafür die Hasse-Koordinatenrechnung nicht nochmals auf die gerichtete Syzygie einschränken. Setze σ=dim W_λ und τ=dim(S∩U). Rang-Nullität für die erste Projektion des Paarbildes (B:409–439) liefert exakt

\[
\operatorname{rk}(u_\lambda,w_\lambda)=\epsilon+\sigma\le\epsilon+\tau.
\tag{12}
\]

**hergeleitet (Prosa)** — Für eine gute Richtung folgt mit Q:496–513 und der Einschränkung H⊆H_λ (Q:565–571)

\[
b_E+r_E(\lambda)\le\epsilon+\sigma\le\epsilon+\tau.
\tag{13}
\]

**hergeleitet (Prosa)** — Der frühere T-18-Zielraum hat Dimension ε−ν (Q:537–551). Für T-18 mit Zusatz t wäre σ≤ε−ν+t hinreichend. Wenn man nur τ benutzt, muss also τ≤ε−ν+t gezeigt werden. Es ist nicht erforderlich, die volle stärkere Bildinklusion zu retten.

### 2.2 Der verbliebene Projektionsparameter

**übernommen (Quelle)** — B:180–193: Für einen Teilraum von S ist der Kern von P∘mul(b₀) in S∩L₀ enthalten; dim(S∩L₀)=d. P ist die Quotientenabbildung modulo K″. Ha:399–417 benutzt für d=0 die stärkere Aussage U⊆L₀, aus `zero_d_omega_le_Kpp` mit FE und d=0. Der Auftrag und die Bestandsaufnahme weisen ausdrücklich darauf hin, dass dieser Schluss für d≥1 nicht vorliegt.

**hergeleitet (Prosa)** — Definiere

\[
p_\lambda=\dim P(b_0 W_\lambda),\qquad
p_\Omega=\dim P(b_0(S\cap U)).
\tag{14}
\]

**hergeleitet (Prosa)** — Dann gilt unmittelbar aus (11) und B:180–193

\[
\sigma=\dim(W_\lambda\cap L_0)+p_\lambda
\le d+p_\lambda\le d+p_\Omega,
\qquad\tau\le d+p_\Omega.
\tag{15}
\]

**hergeleitet (Prosa)** — Der Gleichheitsschritt in (15) benutzt, dass W_λ⊆S⊆K′, weshalb der Kern der projizierten b₀-Multiplikation genau W_λ∩L₀ ist. So ist präzise isoliert, welcher Quotientenrang im positiven Defekt noch gebraucht wird. Eine Abschätzung des ersten gerichteten Fehlers durch `projected_direction_bound` (B:264–272) kann nicht einfach auf den zweiten Fehler übertragen werden: Dort ist gerade die Inklusion des projizierten ersten Bildes in `image cLam Kprime` durch `directional_projected` der Eingang. Für P(b₀ W_λ) fehlt diese Inklusion.

**offen** — Es fehlt eine Abschätzung von p_λ bzw. p_Ω mit FE bei d≥1. Aus dim(S∩L₀)=d allein folgt keine solche Abschätzung, da S∩U nicht als Unterraum von L₀ bekannt ist. Selbst die hypothetische Schranke σ≤d würde nicht ohne Weiteres σ≤ε−ν liefern, da ε−ν kleiner als d sein könnte.

### 2.3 Warum Hasse-Ordnung drei und Frobenius allein nicht schließen

**hergeleitet (Prosa)** — In der Schreibweise der Astra-Antwort sei L(X)=Σ_i(A_i+XB_i)(q−Xp) auf Syzygiekoordinaten, und L(z+T)=L₀+TL₁+T²L₂. In diesem Absatz bezeichnet L_j eine Matrix, nicht den oben benutzten Raum L₀. Für die Koeffizienten ξ^[j] einer rationalen Syzygie folgen die Identitäten

\[
L_0\xi^{[1]}+L_1\xi=0,\quad
L_0\xi^{[2]}+L_1\xi^{[1]}+L_2\xi=0,\quad
L_0\xi^{[3]}+L_1\xi^{[2]}+L_2\xi^{[1]}=0.
\tag{16}
\]

**hergeleitet (Prosa)** — Die dritte Gleichung enthält L₂ξ^[1], nicht L₂ξ. Sie beseitigt also den Term L₀ξ^[2] in der zweiten Gleichung nicht. Ein elementares Gegenmodell zum allgemeinen Schluss aus quadratischen Matrixpolynomen: über GF(2)(z) sei L(X)=(1,X²) und ξ(z)=(z²,1)^T. Dann L(z)ξ=0, L₁=0, L₂ξ=1, ξ^[1]=0, ξ^[2]=(1,0)^T, ξ^[3]=0. Alle Hasse-Identitäten gelten, aber der zweite Fehler ist nicht im ersten Fehlerbild. Disjunkte Blockkopien machen den Unterschied der beiden Bildränge beliebig groß. Dies ist nur ein Gegenmodell auf der Ebene der Jet-Identitäten, keine Realisierung des vollständigen Brent-Rahmens und insbesondere kein Gegenbeispiel zu T-18 unter allen Hypothesen des Auftrags.

**hergeleitet (Prosa)** — Der Frobenius-Minor aus der Astra-Antwort behandelt eine andere Abbildung: aus der Unabhängigkeit von h,a₁h,a₂h folgt die Unabhängigkeit des komponentenweise quadrierten Tripels h²,a₁²h²,a₂²h². Er erzwingt nicht die Bildinklusion (11) mit dem kleineren Zielraum. Ebenso darf er bei W2 nicht auf drei verschiedene H-Koeffizienten angewandt werden; §1.3 gibt dafür ein explizites Gegenmodell.

### 2.4 Direkte Schranke für s, ohne quadratischen Kern und ohne 2≠0

**hergeleitet (Prosa)** — Dieser zusätzliche Weg ist eine Verallgemeinerung des Rechenschrittes in Ha:427–465 und der letzten Rechnung der Astra-Antwort. Er benötigt nicht u=0 oder w=0. Wähle eine Richtung λ mit c=c_λ überall auf Ω ungleich null; setze a=l_λ, u=u_λ, w=w_λ und ρ(h)=π_N(h)+b₀h für h∈H. Die Existenz einer guten konstanten Richtung über unendlichem Konstantenkörper ist Q:867–892; bei endlichem Grundkörper kann man für diesen Rangschluss die Konstanten algebraisch erweitern. Für h∈V₀ liegen h und ah in H, also in H_λ (Q:159–165; die Inklusion von H in H_λ in Q:41–45).

**hergeleitet (Prosa)** — Die Formel für den ersten Fehler Q:197–201 und die G-Identität Q:458–461, Ha:458–462 geben

\[
u(h)=\rho(ah)-a\rho(h)+ch,\qquad
w(h)=b_0u(h)-c\rho(h).
\tag{17}
\]

**hergeleitet (Prosa)** — Die erste Gleichung benutzt πAlong(h)=π_N(ah), genau wie Ha:437–442; die zweite gilt für jedes h∈H. Multiplikation der ersten Gleichung mit c und zweimaliges Einsetzen der zweiten (an h und ah) ergibt

\[
\boxed{c^2h=(c+ab_0)u(h)-b_0u(ah)+w(ah)-aw(h).}
\tag{18}
\]

**hergeleitet (Prosa)** — Diese Identität ist charakteristikfrei. Die Abbildung h↦c²h auf H ist injektiv: Wenn c²h=0, verschwindet h auf Ω wegen der Wahl der Richtung. Da c₁=0 auf Y, gilt c₁h=0 überall. Die charakteristikfreie Injektivität `c_comb_injective` (Ha:514) mit Eingaben (h,0) liefert h=0. Insbesondere ist die folgende Abbildung auf V₀ injektiv:

\[
h\longmapsto ((u(h),w(h)),(u(ah),w(ah))).
\]

**hergeleitet (Prosa)** — Beide Komponenten liegen im selben Paarbild von H_λ. Zusammen mit (12) und (15) folgt die Rückfallfassung

\[
\boxed{s\le 2(\epsilon+\sigma)\le2g+6d+2p_\lambda.}
\tag{19}
\]

**hergeleitet (Prosa)** — Aus DIM1 (v+g+2d+2e+h*=x, alle Defekte nichtnegativ; vgl. die Rechnung in §5 der Bestandsaufnahme) erhält man 2g+6d≤3x. Also

\[
\boxed{s\le3x+2p_\lambda.}
\tag{20}
\]

**hergeleitet (Prosa)** — Diese Schranke benötigt keinerlei Kontrolle der Quadratrelationen aus §1. Wenn p_λ≤Cx+B₀ mit festen C,B₀≥0 gezeigt werden könnte, ergäbe sich s≤(3+2C)x+2B₀. Nach §6 der Bestandsaufnahme folgte für d≥1 daraus 3m≤(23+10C)x+10B₀ und somit

\[
5(23+10C)r\ge [24(23+10C)+3]m-10B_0.
\tag{21}
\]

**hergeleitet (Prosa)** — Insbesondere würde p_λ=0 bereits die Rückfallsteigung 111/23 liefern, ohne W2 und ohne die ursprüngliche T-18-Inklusion. Dies ist eine Wenn-dann-Aussage, keine behauptete Schranke für p_λ. Bei d=0 und FE ist p_λ tatsächlich null und σ=0 nach Ha:406–417; dort steht zusätzlich die stärkere Aussage s=0 aus Ha:488–514 zur Verfügung. Bei d≥1 ist der Quotientenrang offen. Vorteil von (20): Für eine Verbesserung der Yang-Steigung wäre schon lineares Wachstum des Quotientenrangs in x ausreichend; die Konstante drei und der gesamte Diagonalkern sind dafür nicht mehr erforderlich.

## 3. Zusammensetzen: genauer gemeinsamer Rest

**übernommen (Quelle)** — QB:20–42 und :52–73. Rang-Nullität für die quadratische Auswertung ist charakteristikfrei bis auf die Benutzung von `quadratic_kernel_bound` in Zeile 40. Q:148–189 liefert dim HP₂≤n+5v; Q:587–594 liefert dim EE≤2r_E; Q:648–704 liefert q_Y≤4ν+h*. Alle drei Schritte benötigen keine Division durch 2.

**hergeleitet (Prosa)** — Ersetze den Kernbound durch (9). Dann erhält man in Charakteristik 2

\[
6(n-b_E)\le n+5v+q_Y+3\dim EE+\delta_T,
\]

**hergeleitet (Prosa)** — und daraus mit (13), n−v=s und den beiden anderen Budgets

\[
\boxed{5s\le 6(\epsilon+\sigma)+4\nu+h^*+\delta_T.}
\tag{22}
\]

**hergeleitet (Prosa)** — Mit t=σ−(ε−ν) (hier als vorzeichenbehaftete Differenz, nicht zwingend nichtnegativ) und ε≤g+2d ergibt sich

\[
\boxed{5s\le12g+24d+h^*+\delta_T+6t-2\nu.}
\tag{23}
\]

**hergeleitet (Prosa)** — Präziser, vor der Vergrößerung von ε, ist der gegenüber dem geforderten Ziel zulässige Zusatz

\[
K_{\mathrm{eff}}=\delta_T+6t-2\nu-12(g+2d-\epsilon).
\tag{24}
\]

**hergeleitet (Prosa)** — Somit reichen δ_T+6t−2ν≤3 oder die etwas schwächere Voraussetzung K_eff≤3. Die Bestandsaufnahme verwendet die hinreichende, aber stärkere Forderung t=0 und c≤3; hier ersetzt δ_T das dortige c. Ein Gewinn im ersten Rangbudget oder ν>0 könnte einen größeren Diagonalkern kompensieren. Alternativ liefert (15) in (22) die explizite Messgrößenschranke 5s≤6g+18d+6p_λ+4ν+h*+δ_T. Alle Aussagen folgen symbolisch; es wird kein endliches Profil als ausgeschlossen behauptet, solange die Messgrößen nicht kontrolliert sind.

**offen** — K≤3 ist nicht erreicht. Es fehlt für den starken Weg die gemeinsame Kontrolle von δ_T und σ (oder direkt der rechte Zusatz aus (24)). Für den schwächeren, aber W2-freien Weg fehlt nur eine Abschätzung von p_λ in x. Die Aussagen zu m=20, „eins über Yang“ und 606/125 aus §6 der Bestandsaufnahme sind daher hier nicht neu abgesichert. Für eine weitere Sitzung würde ich zuerst p_λ statt des größeren p_Ω untersuchen und anschließend D_* aus (8) statt des alten gemischten Zeugen-Kerns.

## 4. Gegenprobe: konkrete Such- und Prüfdaten

**übernommen (Quelle)** — Bestandsaufnahme §4.2 nennt für m=20, x=5 das bei Wegfall der Kernungleichung verbleibende Profil (v,g,d,e,h*,n,s)=(3,0,1,0,0,10,7). Daraus folgt r=(24m+x)/5=97. Das ist ein arithmetisch zulässiges Restprofil nach den dortigen Filtern, keine konkrete Zerlegung.

**hergeleitet (Prosa)** — Dieses Profil ist ein zielgerichteter erster Suchfall: 5s=35, 12g+24d+h*+3=27. Jede tatsächliche Realisierung im SC/FE-Rahmen würde den Satz mit K=3 verletzen (sogar jedes K<11). Für die direkte Schranke (19) wären ε≤2 und s=7; daraus folgte zwingend σ≥2, und falls ε=0 bzw. 1, sogar σ≥4 bzw. 3. Ein genauerer notwendiger Test ist σ≥ceil(s/2)−ε. Auch p_λ≥σ−d nach (15); in diesem Profil also mindestens 1. Diese Bedingungen dienen lediglich dem Filtern von Kandidaten.

**hergeleitet (Prosa)** — Konkretes, wenn auch sehr großes, endliches Suchverfahren über k=GF(2^j), beginnend mit j=1,2,3 (oder mit einem SAT/SMT-Modell der gleichen Gleichungen): Für festes m=20,r=97 suche r Dreiergruppen α_t∈k⁶, β_t∈k^{2m}, γ_t∈k^{3m}. Indizes i,i′=0,1,2; ℓ,ℓ′=0,1; j,j′=0,…,m−1. Prüfe für sämtliche Indizes exakt die Brent-Gleichungen

\[
\sum_{t=1}^{r}\alpha_{t,i\ell}\beta_{t,\ell'j}\gamma_{t,i'j'}
=\delta_{ii'}\delta_{jj'}\delta_{\ell\ell'}.
\tag{25}
\]

**hergeleitet (Prosa)** — Für jede gefundene Lösung bilde die bewegte Familie über F=k(z) aus A_i=α_{i0}, B_i=α_{i1}, p=β_{0,*}, q=β_{1,*}: C=A₀+zB₀, a_i=(A_i+zB_i)/C, b_i=B_i/C, Q=q−zp. Die Outputkoeffizienten werden koordinatenweise mit C multipliziert, sodass die Normierung die Tensoridentität erhält. Verwirf eine Rahmenwahl mit einer identisch verschwindenden C-Koordinate. Prüfe `Moves`, `Scaled` und `FiberProp` nach den Repo-Definitionen. Insbesondere genügt nicht, nur an einem einzelnen z∈k auszuwerten; das würde den generischen Rang und die bewegte Bedingung nicht sichern. Falls eine Rahmenwahl nicht SC/FE erfüllt, ist sie für diese Gegenprobe kein Kandidat; geeignete Rahmenwechsel müssten gesondert durchsucht und jeweils neu geprüft werden.

**hergeleitet (Prosa)** — Mit exakter Gauß-Elimination über k(z) berechne danach die in den Lean-Köpfen benannten Räume und Maße. Die aus den gelesenen Dateien direkt gegebenen Schritte sind: J=im Q und π(Qξ)=pξ (B:115–122,142–148); S=J+a₁J+a₂J; J³₀=ker[(j₀,j₁,j₂)↦j₀+a₁j₁+a₂j₂]; Θ(j)=Σ b_i j_i; u(j)=Σ a_iπ(j_i)−Θ(j); w(j)=Σ b_iπ(j_i) (B:124–140). H, V₀, K′, K″, L₀, FE und die übrigen Profildimensionen sind nach ihren Repo-Definitionen zu bestimmen, nicht durch frei gewählte Ersatzräume. Ω/Y sind nach der skalaren c₁,c₂-Zerlegung zu bilden (Q:59–78,808–831). Bestimme n=dim H, s=dim V₀, v=n−s, g=r−3m−dim S und d=dim(S∩L₀); verifiziere e,h* und die Dimensionsidentitäten aus dem Repo. Für E=ker ψ ist ψ(h)=(π(h)+b₀h)|_Ω (Q:29–39). Für eine gute Richtung bilde u_λ,w_λ auf H_λ nach den Definitionen; σ ist der Rang von w_λ auf einer Basis von ker u_λ. p_λ ist der Rang modulo K″ von b₀W_λ, also die Differenz dim(K″+b₀W_λ)−dim K″. D_* wird als gemeinsamer Kern der vier linearen Bedingungen (8) berechnet, die Diagonalkoeffizienten also nicht nur gezählt. W_T und der alte Zeuge können als Matrizen auf K₂ aufgebaut und ihre Nullitäten gegen (1) und (8) geprüft werden.

**hergeleitet (Prosa)** — Eine überprüfbare Ausgabe sollte den irreduziblen Körpermodulus, sämtliche r Tripel α_t,β_t,γ_t, die Rahmenwahl, das Ergebnis aller Brent- und FE-Prüfungen, die Basismatrizen der benutzten Räume (über k(z)), ihre Ränge sowie (v,g,d,e,h*,n,s,ε,ν,σ,p_λ,δ_T) enthalten. Der Test für den eigentlichen Zielkopf ist d≥1 und 5s−12g−24d−h*>3. Für die beiden Teilziele sind getrennt σ>ε−ν und dim K₂>q_Y+3 dim EE+3 zu prüfen; das Scheitern nur eines Teilziels ist kein Gegenbeispiel zum gemeinsamen Kopf. Ein Suchlauf über kleine k ohne Treffer schließt die Aussage über beliebigen Körpern nicht ab. Die endliche Suche ist konkret spezifiziert, aber hier weder implementiert noch ausgeführt; die vollständigen Definitionen von FE und der importierten Räume gehören nicht zu der erlaubten Leseliste und wurden nicht durch Raten ersetzt.

**offen** — Es liegt kein konkreter Brent-Kandidat mit positivem Defekt vor, der die Zielungleichung verletzt. Das Beispiel in §1.3 und die Jet-Matrix in §2.3 sind bewusst nur Gegenmodelle zu zwei unzulässigen Zwischenfolgerungen. Insbesondere wird aus einem überlebenden skalaren Profil keine Existenz einer Tensorzerlegung abgeleitet.

## Bilanz

| Frage | Ergebnis | Offene Stelle |
|---|---|---|
| 1 — W2 | **hergeleitet (Prosa):** exakte alte Zeugen-Nullität (2); neuer Dreieckszeuge (3)–(9) beseitigt W2a als zusätzlichen Verlust. | **offen:** δ_T≤3 bzw. unbeschränktes δ_T in tatsächlichen SC/FE-Algorithmen; die reine Diagonalauswertung allein reicht nicht. |
| 2 — W1 | **hergeleitet (Prosa):** gerichtetes Hasse-Budget ε+σ; σ≤d+p_λ. Dritte Hasse-Ableitung bzw. Frobenius allein geben die fehlende Schranke nicht. | **offen:** p_λ im positiven Defekt, oder direkt σ≤ε−ν+t. |
| 3 — Zusammensetzen | **hergeleitet (Prosa):** (23) mit δ_T+6t−2ν; W2-freier Rückfall (20), bedingte Steigung (21). | **offen:** K_eff≤3 bzw. p_λ=O(x) mit uniformen Konstanten. |
| 4 — Gegenprobe | **hergeleitet (Prosa):** konkreter Zielprofiltest m=20,r=97 über GF(2^j) und exakte Prüfvorschrift (25). | **offen:** kein tatsächlicher Kandidat; keine Suche oder Lean-Ausführung in dieser Sitzung. |
