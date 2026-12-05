Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Folgeantwort von ChatGPT zu p_λ und δ_T (gleiches Fenster wie `chatgpt-kernungleichung.md`), von Justus übergeben.

# Folgeuntersuchung: der Quotientenrang p_λ und der Diagonalkern δ_T

**übernommen (Quelle)** — Ausgangspunkt: meine Datei `chatgpt-char2-kernungleichung.md`, insbesondere (8), (11)–(15) und (19)–(20). Derselbe gelesene Repository-Stand: `Justus42/matmul-rank-n2m`, [`e2c53106f3252ad7de2103a213e8d1d38d13f19a`](https://github.com/Justus42/matmul-rank-n2m/commit/e2c53106f3252ad7de2103a213e8d1d38d13f19a). Erneut herangezogen wurden nur Dateien aus der ursprünglichen Leseliste: B = `erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean`, Q = `…/paket-3/SlopeQuadratic.lean`, Ha = `…/paket-11/SlopeHasse.lean` sowie `erkundung/char2-allgemein/bestandsaufnahme.md`. Keine neue Fremddatei, kein Lean-Lauf, keine Änderung am Repo, kein numerischer Suchlauf. Alle neuen Rechnungen sind symbolisch. Der Körper der importierten Sätze `zero_d_omega_le_Kpp` und `directional_projected` gehört nicht zur erlaubten Leseliste; verwendet werden ihre sichtbaren Aufrufe und die daraus hervorgehenden Aussagen.

**hergeleitet (Prosa)** — Ergebnis vorweg: Die gesuchte Abschätzung von p_λ selbst bleibt offen. Es gibt jedoch einen neuen charakteristik-2-spezifischen Zwischenbefund: **P(b₀²W_λ) ⊆ P(c_λK′)**, also hat diese Projektion Rang höchstens g+d. Damit lässt sich der fehlende Anteil von p_λ auf eine Multiplikation mit einem ausdrücklich konstanten Diagonaloperator reduzieren. Außerdem gilt für den Diagonalkern (8) der Vorarbeit **δ_T ≤ v₁+v₂+b_E ≤ 2v+b_E ≤ 2x+p_λ**. Die beiden Verbesserungen benötigen keine weitere Fallannahme an d; für die Anwendung wird der verlangte SC/FE-Rahmen mit d≥1 beibehalten.

## 1. Was bei d=0 funktioniert und wo es bei d≥1 fehlt

**übernommen (Quelle)** — F=k(z), a=l_λ, c=c_λ, b_λ=λ₁b₁+λ₂b₂, λ eine konstante Richtung. Alle Vektorprodukte sind koordinatenweise. P ist die Quotientenabbildung V→V/K″. Setze u=u_λ, w=w_λ und W=W_λ=w(ker u), σ=dim W. Nach B:247–253 und Ha:376–387 gilt W⊆S∩U, wobei U=K′∩F^Ω. Nach B:180–193 gilt dim(S∩L₀)=d und damit exakt σ=dim(W∩L₀)+p_λ. Insbesondere σ≤d+p_λ. Die Voraussetzungen und die Richtung bleiben während der Rechnung fest.

**hergeleitet (Prosa)** — Setze q_Ω=dim P(F^Ω). Dann

\[
q_\Omega=|\Omega|-\dim(K''\cap F^\Omega)
=|\Omega|-\dim K''+\dim(K''|_Y),\qquad
p_\lambda\le q_\Omega.
\tag{1}
\]

**übernommen (Quelle)** — Ha:406–417, insbesondere Zeile 408: `zero_d_omega_le_Kpp M hs hf hd` liefert F^Ω⊆K″, und damit q_Ω=0. In Zeilen 409–414 wird b₀U⊆F^Ω benutzt, um U⊆L₀ zu erhalten. Ha:399–403 liefert S∩L₀=0 bei d=0. Daher S∩U=0, W=0 und p_λ=0. FE tritt hier im Aufruf von `zero_d_omega_le_Kpp` zusammen mit d=0 ein.

**offen** — Bei d≥1 fehlt an genau dieser Stelle, Ha:408, eine quantitative Variante, beispielsweise q_Ω≤d oder wenigstens q_Ω≤Cx+B. Der nachfolgende Schritt b₀W⊆F^Ω bleibt gültig. Aus der bloßen Null-Defekt-Aussage folgt keine Abschätzung des Rangs bei positivem Defekt. Da ihr Satzkörper nicht in der erlaubten Leseliste steht, behaupte ich nicht, dass dessen interner Beweis bei einer bestimmten anderen Zeile scheitert. Eine Aussage darüber würde eine zusätzliche Quellenlesung erfordern.

**hergeleitet (Prosa)** — Ein weiterer notwendiger Strukturtest für eine große Projektion ergibt sich ohne zusätzliche Definitionen: Z⊆K″∩F^Ω. Denn für j∈J³₀ setze κ_i=π(j_i)−b₀j_i∈K′ (B:195–210). Dann Θ(j)=Σ a_iπ(j_i)−u_Brent(j)=Σ a_iκ_i−u_Brent(j), da Σ a_ij_i=0. Wegen a_iK′⊆K″ und K′⊆K″ (B:207–210) liegt Θ(j) in K″; die Trägeraussage steht in Q:75–78. Da Z∩K′=0 (Q:380–384), gilt

\[
p_\lambda\le q_\Omega\le |\Omega|-\dim U-\dim Z.
\tag{2}
\]

**hergeleitet (Prosa)** — Eine Zerlegung mit p_λ≥L muss somit mindestens L weitere Ω-Koordinatendimensionen jenseits der disjunkten Räume U und Z besitzen. Dies ist ein notwendiger, kein hinreichender Profiltest.

### 1.1 Der erste projizierte Fehler kontrolliert noch nicht den zweiten

**übernommen (Quelle)** — B:264–272: `directional_projected` liefert für h∈H_λ die beiden Informationen κ(h)∈K′ und P(b₀u(h))=−P(cκ(h)), wobei κ(h)=π(h)−b₀h. Die erste Information folgt auch aus B:195–210 (`brent_groups_gen`) für h∈J. `projected_direction_bound` gibt für I_λ:=P(cK′) die Schranke dim I_λ≤g+d. B:256–274 liefert ε=dim im u≤g+2d.

**hergeleitet (Prosa)** — Die Formeln für die gerichtete Syzygie j=(-ah,λ₁h,λ₂h), die beiden Faktoren B:247–253, die Normierungen B:124–140 und die in B:351–369 verwendeten Komponenten ergeben auf ganz H_λ (nicht nur H):

\[
\begin{aligned}
u(h)&=\pi(ah)-a\pi(h)+ch,\\
w(h)&=b_0\pi(ah)-b_\lambda\pi(h),\\
b_0u(h)-w(h)&=c(\pi(h)+b_0h).
\end{aligned}
\tag{3}
\]

**hergeleitet (Prosa)** — In Charakteristik 2 ist π(h)+b₀h=κ(h). Daher gilt für h∈ker u: w(h)=cκ(h) und P(cκ(h))=0, denn w(h)∈K′. Der gesuchte Wert ist aber

\[
p_\lambda=\dim P(cb_0\mathcal R_\lambda),\qquad
\mathcal R_\lambda:=\kappa(\ker u)\subseteq K',\quad c\mathcal R_\lambda=W\subseteq K'.
\tag{4}
\]

**hergeleitet (Prosa)** — Man darf P(cκ)=0 nicht mit b₀ multiplizieren und daraus P(b₀cκ)=0 folgern: P ist nur F-linear, nicht linear über den Ring der Koordinatenmultiplikatoren. Auch die Schranke dim P(cK′)≤g+d ist nur unmittelbar auf K′-Eingaben anwendbar; b₀κ∈K′ ist nicht gegeben. Mit T_c=P∘mul(c) wäre die ausreichende Transportinklusion b₀\mathcal R_λ⊆K′+ker T_c; sie ist nicht hergeleitet.

## 2. Neuer Schritt: die zweite Potenz von b₀ ist kontrolliert

**hergeleitet (Prosa)** — Die folgenden Rechnungen nutzen die bewegte Familie und die Charakteristik 2 wirklich, nicht nur den festen Rahmen. Schreibe A_i,B_i∈k^r für die ursprünglichen Alpha-Spalten, p,q:k^m→k^r für die ursprünglichen Beta-Matrizen. B:55–66 und :90–96 geben Q(z)=q−zp, C=A₀+zB₀, a_i=(A_i+zB_i)/C, b_i=B_i/C; C ist koordinatenweise invertierbar. Der Buchstabe Q(z) in dieser Rechnung ist die Beta-Abbildung, nicht die Dateiabkürzung Q. A_λ=λ₁A₁+λ₂A₂ und B_λ analog. Für h=Q(z)ξ und ah=Q(z)η (Koordinatenexistenz B:349–355) betrachte die quadratische Matrix über k[X]:

\[
L(X)(\eta,\xi)=(A_0+XB_0)(q-Xp)\eta
 -(A_\lambda+XB_\lambda)(q-Xp)\xi
 = (L_0+XL_1+X^2L_2)(\eta,\xi).
\tag{5}
\]

**hergeleitet (Prosa)** — Die L_i in (5) sind Koeffizientenmatrizen, nicht der Raum L₀ des Defekts. Setze X_0=(η,ξ). Dann L(z)X_0=0 genau für solche Paare. Durch Ausmultiplizieren (3) erhält man auf diesem Kern

\[
L_{[1]}(z)X_0=-C u(h),\qquad L_2X_0=-C w(h),
\tag{6}
\]

**hergeleitet (Prosa)** — wobei L_[1](z)=L₁+2zL₂. Zur Indexkontrolle: L₁X_0=B₀qη−A₀pη−B_λqξ+A_λpξ; L₂X_0=−B₀pη+B_λpξ. Die erste Gleichung in (6) benutzt B₀Q(z)η=B₀aQ(z)ξ. In Charakteristik 2 ist L_[1](z)=L₁. Die Urbilder von ker u sind folglich exakt der gemeinsame Kern von L₁ und L₀+z²L₂.

**hergeleitet (Prosa)** — Setze ζ=z² und E₀=k(ζ)⊆F. Dieser gemeinsame Kern ist durch Matrizen über E₀ definiert. Gauß-Elimination über E₀ liefert eine Basis aus Paaren X_0=(η,ξ) mit Einträgen in E₀; dieselben Paare bilden nach Skalarerweiterung eine F-Basis. Ihre w-Bilder erzeugen W. Für diese Paare sind auch die folgenden unskalierten Vektoren in E₀^r:

\[
\widetilde\kappa=C\kappa(h)=A_0p\xi-B_0q\xi,\qquad
\widetilde w=Cw(h)=B_0p\eta-B_\lambda p\xi.
\tag{7}
\]

**hergeleitet (Prosa)** — Bei der ersten Gleichung in (7) ist das Verschwinden von 2zB₀pξ entscheidend. Beide rechten Seiten sind konstante lineare Abbildungen der Koordinaten. Mit D_λ=B_λA₀−A_λB₀ gilt ebenfalls in E₀^r

\[
c=\frac{D_\lambda}{C^2}=\frac{D_\lambda}{A_0^2+\zeta B_0^2},\qquad
\partial_\zeta c=b_0^2c.
\tag{8}
\]

**hergeleitet (Prosa)** — Die Ableitung ∂_ζ wird nur auf k(ζ) gebildet, nicht als gewöhnliche z-Ableitung auf F. Aus w=cκ und damit \widetilde w=c\widetilde κ folgt

\[
b_0^2\widetilde w=\partial_\zeta\widetilde w+c\,\partial_\zeta\widetilde\kappa.
\tag{9}
\]

**hergeleitet (Prosa)** — Die nach der Division durch C erhaltenen beiden Ableitungsvektoren haben die benötigte K′-Zugehörigkeit. Für den zweiten gilt ausdrücklich

\[
C^{-1}\partial_\zeta\widetilde\kappa
=\pi(Q(z)\partial_\zeta\xi)-b_0Q(z)\partial_\zeta\xi\in K',
\tag{10}
\]

**hergeleitet (Prosa)** — nach demselben `brent_groups_gen`-Eingang hκ wie in B:201–206. Für den ersten gilt

\[
C^{-1}\partial_\zeta\widetilde w
=b_0p(\partial_\zeta\eta)-b_\lambda p(\partial_\zeta\xi)\in K',
\tag{11}
\]

**hergeleitet (Prosa)** — nach dem Eingang hbp aus B:201 und :207–210 (b_i p(ξ)∈K′). Insbesondere wird an dieser Stelle NICHT vorausgesetzt, dass die abgeleiteten Koordinaten wieder eine Syzygie oder im Kern von u sind. Die beiden K′-Zugehörigkeiten gelten für beliebige Koordinaten. Auch wird keine Differenzierbarkeit eines Quotientenraums K″ vorausgesetzt. Weil die w-Bilder der E₀-Basis W über F erzeugen, geben (9)–(11) durch F-lineare Fortsetzung die neue Inklusion

\[
\boxed{b_0^2 W_\lambda\subseteq K'+c_\lambda K',\qquad
P(b_0^2W_\lambda)\subseteq I_\lambda.}
\tag{12}
\]

**hergeleitet (Prosa)** — Insbesondere dim P(b₀²W_λ)≤g+d. Die Rechnung setzt FE nicht eigens ein und funktioniert auch für d=0. Sie ist kein Schluss aus der gewöhnlichen dritten Hasse-Ableitung allein: Der entscheidende Schritt ist die Wahl einer Basis über k(z²) und die Ableitung nach ζ innerhalb dieses Teilkörpers.

### 2.1 Der verbleibende Anteil ist ein konstanter Diagonaloperator

**hergeleitet (Prosa)** — Wähle nun λ gut im Sinne c(t)≠0 auf Ω (Q:808–831,867–892; bei Bedarf unendliche Erweiterung des Konstantenkörpers). Auf Ω ist dann D_λ(t)≠0. Definiere den konstanten Diagonaloperator R_λ durch Multiplikation mit A₀B₀/D_λ auf Ω und 0 auf Y. Er ist über k definiert, unabhängig von z. Es gilt auf Ω

\[
b_0=\frac{A_0B_0+zB_0^2}{C^2}=cR_\lambda+z b_0^2.
\tag{13}
\]

**hergeleitet (Prosa)** — Da W auf Ω getragen ist, gilt diese Zerlegung auf W überall. Nach (12) verschwindet der zweite Summand nach Projektion modulo I_λ. Sei \bar P_λ:V→(V/K″)/I_λ die zusammengesetzte Quotientenabbildung. Setze

\[
q_\lambda^{\rm tr}:=\dim\bar P_\lambda(cR_\lambda W).
\tag{14}
\]

**hergeleitet (Prosa)** — Dann gilt exakt q_λ^tr=dim \bar P_λ(b₀W), also

\[
\boxed{q_\lambda^{\rm tr}\le p_\lambda\le q_\lambda^{\rm tr}+g+d.}
\tag{15}
\]

**hergeleitet (Prosa)** — Ein weiterer exakter Ausdruck, diesmal als Quotient im Eingaberaum, ist

\[
q_\lambda^{\rm tr}=
\dim\frac{R_\lambda W+(K'+\ker T_c)}{K'+\ker T_c}
\le\dim\frac{R_\lambda W+K'}{K'},\qquad T_c=P\circ\mathrm{mul}(c).
\tag{16}
\]

**hergeleitet (Prosa)** — Damit ist p_λ=O(x+1) äquivalent zu q_λ^tr=O(x+1) mit uniformen Konstanten, weil g+d≤x. Insbesondere wäre R_λW⊆K′+ker T_c hinreichend für p_λ≤g+d≤x; bei g=0 ergäbe sich sogar p_λ≤d. Es würde auch eine Schranke für den Rang in (16) genügen. Der Transport betrifft jetzt einen KONSTANTEN Operator und nicht die rationale b₀-Multiplikation; dies ist eine echte Einschränkung des verbleibenden Problems.

**offen** — FE im positiven Defekt müsste beispielsweise eine Kontrolle der R_λ-Faserprojektionen auf W liefern, oder unmittelbar den Rang (16) beschränken. Die bisher gelesenen FE-Anwendungen geben nur die Null-Defekt-Inklusion aus §1. Insbesondere ist eine Invarianz von K′ oder K″ unter R_λ nicht aus ihnen entnehmbar. Die bekannte Schranke für P(cK′) kontrolliert den Bildrang auf K′, nicht den zusätzlichen Quotientenrang (16). Hier fehlt der positive-Defekt-Schritt; keine unbedingte Schranke p_λ≤Cx+B oder p_λ≤d wird behauptet.

### 2.2 Konkrete hinreichende Spezialbedingungen

**hergeleitet (Prosa)** — (i) Ist W nach den Fasern des konstanten Diagonaloperators R_λ zerlegbar (oder sind seine Faserprojektionen sämtlich in K′), so R_λW⊆K′; (15) gibt p_λ≤g+d. Es genügt bereits die schwächere Inklusion in (16). Dies ist eine überprüfbare Bedingung, keine behauptete Konsequenz von FE.

**hergeleitet (Prosa)** — (ii) Wenn A₀B₀ auf Ω im k-linearen Spann von D₁=B₁A₀−A₁B₀ und D₂=B₂A₀−A₂B₀ liegt, so ist der gerade Anteil A₀B₀/C² eine konstante Linearkombination von c₁,c₂. Daher P(b₀W)⊆P(c₁K′)+P(c₂K′) (auch I_λ liegt hierin). B:230–240 gibt für diesen Summenraum Rang höchstens 2g+2d. Bei einer Abweichung auf höchstens L Koordinaten steigt die Schranke um höchstens L. Auch dies ist direkt testbar.

**hergeleitet (Prosa)** — (iii) Sind auf dem Träger von W höchstens zwei verschiedene b₀-Werte vorhanden, so gibt es α,β∈F mit b₀=α+βb₀² dort: Die Quadrate zweier verschiedener Körperwerte sind verschieden. Weil W⊆K′, liefert (12) p_λ≤g+d. Dieselbe Abschätzung mit Zusatz L gilt, wenn bis auf L Koordinaten höchstens zwei Werte auftreten. Kein allgemeiner Nachweis einer solchen Faserschranke liegt vor.

### 2.3 Warum (12) allein nicht genügt

**hergeleitet (Prosa)** — Als abstraktes Rangmodell, NICHT als Brent-Zerlegung: Über GF(8) wähle fünf verschiedene von null verschiedene Elemente β_t. In jedem von N disjunkten Fünferblöcken seien b=(β_t), c=b², K′=S=span(1,b^{-2}), K″=span(1,b^{-2},b²), W=span(1). Alle Potenzen sind koordinatenweise. Ergänze einen Singleton, der in K′,S,K″ liegt, mit b=0 und c=1. Setze Ω gleich allen Koordinaten. Dann W⊆S∩U, W=c\mathcal R für \mathcal R=span(b^{-2}) auf den Blöcken, cK′⊆K″ und b²W⊆cK′. Auf einem Block ist aber die Abbildung P∘mul(b) auf S injektiv: Eine Relation zwischen b,b^{-1},1,b^{-2},b² würde nach Multiplikation mit b² ein Polynom vom Grad ≤4 ergeben, das an fünf verschiedenen β_t verschwindet; alle Koeffizienten müssten null sein. Auf dem Singleton ist sie null. Somit d=dim ker(P∘mul(b)|_S)=1, während p=dim P(bW)=N und dim P(cK′)=0 bleiben. Diese symbolische Konstruktion zeigt, dass selbst die stärkere Inklusion (12) und die genannten Rangbedingungen für sich keine obere Schranke durch d liefern. Sie erfüllt nicht die geforderte vollständige Brent-/Moves-/FE-Struktur und ist kein Gegenbeispiel zur Zielaussage.

## 3. Wie eine Zerlegung mit großem p_λ aussehen müsste: exakter Rechentest

**hergeleitet (Prosa)** — Für einen Kandidaten über GF(2^k) sind zunächst sämtliche Brent-Gleichungen und SC/FE im selben Rahmen zu prüfen (vgl. (25) meiner Vorarbeit). Der folgende Test ersetzt keine dieser Prüfungen; er bestimmt anschließend p_λ exakt. Verwende die Matrizen L₀,L₁,L₂ aus (5), bilde über k(ζ) die Matrix

\[
M(\zeta)=\begin{pmatrix}L_1\\ L_0+\zeta L_2\end{pmatrix},
\quad T=\text{Basismatrix von }\ker M(\zeta).
\tag{17}
\]

**hergeleitet (Prosa)** — T enthält 2m Zeilen, die L_i je r Zeilen und 2m Spalten. Setze \widetilde K″=C K″; berechne eine Quotientenmatrix P₀ mit Kern \widetilde K″ über F. Dann ergeben (5)–(6), unabhängig von der Wahl der Kernbasis,

\[
\begin{aligned}
\sigma&=\operatorname{rk}_F(L_2T),\\
p_\lambda&=\operatorname{rk}_F(P_0\operatorname{diag}(b_0)L_2T),\\
\dim P(b_0^2W)&=\operatorname{rk}_F(P_0\operatorname{diag}(b_0^2)L_2T),\\
\dim I_\lambda&=\operatorname{rk}_F(P_0\operatorname{diag}(c)K_0),
\end{aligned}
\tag{18}
\]

**hergeleitet (Prosa)** — wobei K₀ hier eine Basismatrix von CK′ bezeichnet (keine zusätzliche Behauptung über deren Konstanz). Die Vorzeichen in (6) sind in Charakteristik 2 unerheblich. Mit I als Basismatrix des letzten Bildraums kann q_λ^tr aus (14) ebenso durch

\[
q_\lambda^{\rm tr}=\operatorname{rk}_F\big[ I\mid P_0\operatorname{diag}(cR_\lambda)L_2T\big]-\operatorname{rk}_F I
\tag{19}
\]

**hergeleitet (Prosa)** — berechnet werden. Kontrollgleichung für einen Suchlauf: Die dritte Zeile in (18) muss ≤ dim I_λ sein, und ihre Bildmatrix muss sogar im Spaltenraum I liegen. Die Ränge in (18)–(19) müssen (15) erfüllen. Für einen unabhängigen Rangtest ohne Kernbasis kann man p_λ als Rangdifferenz der vertikal gestapelten Matrix (M; P₀ diag(b₀)L₂) gegenüber M bestimmen (über F, ζ=z²).

**hergeleitet (Prosa)** — Das gerade Büschel (17) beschreibt die erforderliche Struktur noch anschaulicher. Sei D=ker L₁ über k. Auf D ist L₀+ζL₂ ein lineares Büschel. Nichtkonstante polynomiale Nullvektoren X(ζ)=Σ_{j=0}^ℓ ζ^j X_j entstehen genau aus den Ketten

\[
X_j\in D,\qquad L_0X_0=0,\qquad
L_0X_j=-L_2X_{j-1}\ (1\le j\le\ell),\qquad L_2X_\ell=0.
\tag{20}
\]

**hergeleitet (Prosa)** — Rationale Nullvektoren lassen sich durch Nennerbeseitigung in solche Ketten überführen. Eine konstante Nullkette hat L₂X=0, liefert also keinen zweiten Fehler. Eine große Projektion p_λ≥L benötigt L über F unabhängige projizierte L₂-Ausgänge solcher Ketten. Ein exakter Rohmaßstab für die Zahl unabhängiger zweiter Ausgänge ist

\[
\sigma=\operatorname{rk}_k\begin{pmatrix}L_0|_D\\L_2|_D\end{pmatrix}
-\operatorname{rk}_{k(\zeta)}(L_0+\zeta L_2)|_D.
\tag{21}
\]

**hergeleitet (Prosa)** — Denn auf dem Kern des Büschels ist L₂X=0 genau dann, wenn L₀X=L₂X=0; Rang-Nullität gibt (21). Für großes p müssen diese Ausgänge außerdem außerhalb von K″ nach b₀-Multiplikation unabhängig bleiben. Für einen Verstoß gegen eine vorgegebene lineare Schranke p≤Cx+B muss zusätzlich q_λ^tr>Cx+B−g−d gelten. Für einen Verstoß gegen p≤d genügt der exakte Rangtest p>d; q_λ^tr>d ist hierfür hinreichend, aber nicht notwendig.

**hergeleitet (Prosa)** — Um jede uniforme lineare Schranke zu widerlegen, wäre eine Familie tatsächlicher SC/FE-Zerlegungen mit d≥1 und unbeschränktem p_λ/(x+1) erforderlich. Nach (15) ist dies äquivalent zu unbeschränktem q_λ^tr/(x+1). Eine solche Familie muss gleichzeitig (a) genügend nichtkonstante Nullketten in (20), (b) genügend freie Ω-Quotientenrichtungen in (1)–(2) und (c) großen Rang des konstanten Transports in (16)/(19) aufweisen, obwohl der quadratische Multiplikator aus (12) einen kleinen Rang hat. Das sind konkrete, separate Matrixprüfungen, keine bloßen Profiltupel.

**hergeleitet (Prosa)** — Als weitere notwendige Bedingung aus der Vorarbeit (20) und der DIM2-Folge 3m≤8x+5s (Bestandsaufnahme §6) gilt

\[
p_\lambda\ge \frac{s-3x}{2}\ge\frac{3m-23x}{10}\quad\text{(zusätzlich stets }p_\lambda\ge0\text{)}.
\tag{22}
\]

**hergeleitet (Prosa)** — Eine hypothetische Familie mit x=o(m) müsste also p_λ mindestens linear in m wachsen lassen und damit auch q_λ^tr/(x+1) unbeschränkt machen. Umgekehrt beweist ein großer p_λ allein nicht die Existenz einer solchen Familie. Für die Suche sollte man den Körpermodulus, sämtliche α,β,γ-Koeffizienten, die Rahmenwahl, Brent-/FE-Prüfungen, x,g,d, Basen von K′,K″,W, die Matrizen (17)–(19) sowie deren Ränge ausgeben. Kein Kandidat und keine numerische Suche liegen vor.

## 4. Zusatzfrage δ_T: verbesserte Abschätzung ohne weitere Quellen

**übernommen (Quelle)** — In (8) meiner Vorarbeit ist D_* der Raum der Tripel (h₀,h₁,h₂)∈H_e³ mit h₀+a₁²h₁+a₂²h₂=0, u₁(h₁)|_Ω=u₂(h₂)|_Ω=0 und u_Brent(h₀,a₁h₁,a₂h₂)=0. δ_T=dim D_*. H_e=ker ψ und ψ(h)=(π(h)+b₀h)|_Ω (Q:29–39), b_E=dim im ψ. Die Injektivität von (f,g)↦c₁f+c₂g auf H×H ist der Satz `c_comb_injective` (sichtbar verwendet in Ha:514; auch die Vorarbeit benutzt ihn). Q:159–165 gibt a_iV₀⊆H, v=codim_H V₀. Für h∈H_e gilt Q:231–242: π(a_ih)+b_ih=u_i(h) auf Ω.

**hergeleitet (Prosa)** — Definiere v_i=rank(H→J/H, h↦a_ih+H)≤v, i=1,2. J/H ist zulässig, da H⊆J und a_iH⊆J (Q:80–87). Beschränke D_* auf D_*^0 durch die zwei Zusatzbedingungen a₁h₁∈H und a₂h₂∈H. Dies kostet höchstens v₁+v₂ Dimensionen, da es der Kern der entsprechenden Abbildung nach (J/H)² ist.

**hergeleitet (Prosa)** — Auf D_*^0 ergibt die Zeilenidentität Q:231–242 und das Verschwinden der u_i auf Ω

\[
\psi(a_1h_1)=-c_1h_1,\qquad\psi(a_2h_2)=-c_2h_2.
\tag{23}
\]

**hergeleitet (Prosa)** — Diese Gleichheiten sind globale Vektorgleichheiten, weil c_i auf Y verschwindet (Q:59–65) und ψ definitionsgemäß Ω-getragen ist. Die Abbildung (h₀,h₁,h₂)↦c₁h₁+c₂h₂ ist auf D_* injektiv: `c_comb_injective` erzwingt h₁=h₂=0 im Kern und danach die diagonale Relation h₀=0. Auf D_*^0 liegt ihr Bild nach (23) im selben Raum im ψ, nicht in zwei unabhängigen Kopien. Daher

\[
\boxed{\delta_T\le v_1+v_2+b_E\le2v+b_E.}
\tag{24}
\]

**hergeleitet (Prosa)** — Der letzte Brent-Kernfilter u_Brent(j)=0 in (8) wird für (24) nicht einmal benötigt. Für die gute Richtung λ liefern Q:496–513, B:409–439 und W⊆S∩U die bereits in der Vorarbeit verwendete Schranke b_E+r_E(λ)≤ε+σ≤g+3d+p_λ. Also

\[
\begin{aligned}
\delta_T&\le2v+g+3d+p_\lambda-r_E(\lambda)\\
&\le2x+p_\lambda\le3x+q_\lambda^{\rm tr}.
\end{aligned}
\tag{25}
\]

**hergeleitet (Prosa)** — Hier wird DIM1, x=v+g+2d+2e+h*, mit nichtnegativen Defekten verwendet. Damit folgt aus einer linearen Schranke für den Transport auch eine lineare Schranke für δ_T. Wenn q_λ^tr=0, ist p_λ≤g+d und sogar δ_T≤2v+2g+4d≤2x; ebenso bei p_λ≤d. Falls b_E=0, gilt unabhängig von p_λ bereits δ_T≤2v. Die Schranke (24) ist insbesondere eine Verbesserung gegenüber der bloßen Abschätzung δ_T≤2 dim H_e in der Vorarbeit, wenn v und b_E klein sind; beide Abschätzungen können als Minimum verwendet werden. Keine der neuen Abschätzungen impliziert im Allgemeinen δ_T≤3.

## 5. Folgerung für das Rückfallziel und Grenzen

**hergeleitet (Prosa)** — Die Vorarbeit (20) und (15) ergeben s≤3x+2(g+d)+2q_λ^tr≤5x+2q_λ^tr. Wenn die konstante Transportstabilität (16) mit q_λ^tr=0 nachgewiesen werden könnte, würde sogar die etwas schärfere Fassung aus (19) der Vorarbeit gelten: s≤2g+6d+2(g+d)=4g+8d≤4x. Allgemein gilt damit

\[
\boxed{s\le4x+2q_\lambda^{\rm tr}.}
\tag{26}
\]

**hergeleitet (Prosa)** — Falls q_λ^tr≤Cx+B mit festen nichtnegativen Konstanten, ergibt sich s≤(4+2C)x+2B und 3m≤(28+10C)x+10B. Bei q_λ^tr=0 wäre die bedingte Steigung (24+3/28)/5=135/28; diese liegt über Yang, aber unter 606/125. Dies ist eine rein bedingte Konsequenz, kein neuer unbedingter Rangschrankensatz. Eine absolute Konstante K≤3 für die ursprüngliche Kernungleichung ist dadurch nicht erreicht.

**offen** — Der wichtigste verbleibende Arbeitsauftrag ist nicht mehr die gesamte rationale Multiplikation b₀ auf W, sondern die positive-Defekt-Kontrolle von R_λ auf W modulo K′+ker(P∘mul(c_λ)). Die bekannte quadratische Multiplikation aus (12) kann bei diesem Versuch als zusätzlicher Filter dienen. Ohne den Satzkörper von `zero_d_omega_le_Kpp` bzw. die genaue FE-Definition zu lesen, lässt sich nicht entscheiden, ob die bisherige FE-Mechanik einen solchen Transportsatz bereits impliziert. Eine nächste gezielte Lesung dieser Grundlagen wäre sinnvoll, ist aber für diesen Auftrag ausdrücklich unterblieben. Keine neue Repo-Datei angelegt und keine formale oder numerische Prüfung ausgeführt.

## Bilanz

| Frage | Ergebnis | Offene Stelle |
|---|---|---|
| 1 — p_λ bei d≥1 | **hergeleitet (Prosa):** (12) kontrolliert P(b₀²W_λ) durch P(c_λK′); (15)–(16) isolieren einen konstanten Transport mit q_λ^tr≤p_λ≤q_λ^tr+g+d. | **offen:** uniforme Abschätzung des Transportquotienten oder von q_Ω unter FE bei positivem Defekt. Keine unbedingte lineare Schranke für p_λ. |
| 2 — Struktur einer Zerlegung mit großem p_λ | **hergeleitet (Prosa):** exakte Rangtests (17)–(19), gerade Nullketten (20)–(21), notwendige Ω-Reserve (2), und Wachstumsbedingung (22). | **offen:** tatsächliche Brent-/SC-/FE-Zerlegung mit p_λ>d oder Familie mit unbeschränktem p_λ/(x+1). Abstraktes Blockmodell ist kein solcher Kandidat. |
| 3 — δ_T | **hergeleitet (Prosa):** δ_T≤v₁+v₂+b_E≤2v+b_E≤2x+p_λ. | **offen:** absolute Konstante δ_T≤3 oder vollständige gemeinsame Kontrolle des Zusatzes in der Kernungleichung. |
| Rückfallziel | **hergeleitet (Prosa):** s≤4x+2q_λ^tr; bei Transportstabilität q_λ^tr=0 bedingte Steigung 135/28. | **offen:** Transportstabilität beziehungsweise q_λ^tr=O(x+1) aus der tatsächlichen FE-Struktur. |
