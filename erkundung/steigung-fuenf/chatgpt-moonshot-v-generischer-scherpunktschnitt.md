Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot V – generischer Scherpunktschnitt halbiert das gemeinsame Ableitungsbudget

13.12.2026. Nur lesend, keine Repo-Änderung, kein Lean, keine Suche nach Zerlegungen, kein LP-Sweep. Schwerpunkt Charakteristik ≠ 2.

## 0. Ergebnis und Prüfstatus

**Hergeleitet (neue Prosa, unabhängig gegenzulesen).** Die in Moonshot IV separat bezahlten Ableitungen beider Komponenten einer gerichteten Syzygie kosten gemeinsam höchstens ε statt 2ε, soweit sie für den Trägerschnitt tatsächlich benötigt werden. Dazu wird der konstante Scherpunkt im Unendlichen generisch gewählt. Die zweite Brent-Fehlerkomponente verschwindet auf dem bereits in IV benutzten Schnitt mit U × 0. Sie erzwingt deshalb die Mitgliedschaft der betreffenden Syzygie in einer zweiten, konstanten Auswertung der vollen Syzygienfamilie. Ein elementares Sekanten-Tangenten-Lemma für rationale Unterräume liefert die Halbierung.

Im selben, neu gewählten bewegten Rahmen folgt die neue homogene Zeile

$$\boxed{4B+3q_Y\le7y+7g+4v+4h_*},\qquad y=g+2d.\tag{N-V}$$

Mit N11, N15 und der Nichtnegativität der vorhandenen Defekte folgt

$$\boxed{48r\ge233m\quad(\operatorname{char}K\ne2),\qquad R_K(\langle3,2,m\rangle)\ge\left\lceil\frac{233m}{48}\right\rceil.}$$

Die Steigung beträgt 4,854166666666667… statt 2626/541 = 4,853974121996303… (IV) bzw. 1626/335 = 4,853731343283582… (bisheriger Lean-Eingang). Der Gewinn gegenüber IV ist genau 5/25968, gegenüber dem Lean-Eingang 7/16080. Keine Behauptung externer Priorität. Die geometrische Zeile ist charakteristikfrei, das hier verwendete abschließende N15 nicht. Keine neue Bilanz für Charakteristik 2.

**Gerechnet:** exakte symbolische Linearkombination, Brüche, Randkontrolle und elementares Gegenmodell zur Hoffnung, bereits die reine Unterraumgeometrie müsse eine noch bessere Halbierung liefern.

**Offen:** Unabhängige Gegenlesung, insbesondere die generische Wahl der konstanten linken Kontraktion, das Sekanten-Tangenten-Lemma im gemeinsamen neu parametrisierten Rahmen und der Rücktransport zur ursprünglichen Zerlegung. Keine Lean-Implementierung, kein offizieller Statuswechsel. Ein bloßes notwendiges Dimensionsprofil ist kein Verfahren. Keine Aussage, dass der Quotientenrang für beliebige vorab fixierte Scherrahmen halbiert wird, oder dass alle gerichteten Fehlerpaare die Halbierung erfüllen: benötigt und bewiesen wird sie nur für den Schnitt mit U × 0 in einem geeigneten Rahmen.

## 1. Quellen und Lesestand

Repo `Justus42/matmul-rank-n2m`, `main`, fixierter Lesestand [`17a6452607da5ddbbd0b7dea0221414554f65017`](https://github.com/Justus42/matmul-rank-n2m/tree/17a6452607da5ddbbd0b7dea0221414554f65017), Merge #1098. Keine Repo-Änderung. Gelesen: privater unmittelbarer Vorgänger `chatgpt-moonshot-iv-gerichteter-ableitungsquotient.md` vollständig (insbesondere §§2–6), die relevanten früheren Polgrad- und Trägerschnittberichte, sowie:

- `lean/YangBounds/SlopeFrame.lean`, Blob `22eee56e09f94bd3941567da84e9a5488e49722a`: `Moves`, `moving_frame_coordinates`, `exists_moving_frame`, Skalierung.
- `lean/YangBounds/SlopeBrentMoving.lean`, Blob `08329518def74955cbf2228b3f7cc8043366f3ef`: `moving_brent_range`, differenzierte erste und zweite Gleichung.
- `lean/YangBounds/SlopeHasse.lean`, Blob `c7210ec7012d3c7aba2e3ac1ea35b50af571d3bd`: Hasse-Kontext (nicht als zusätzlicher neuer Eingang benötigt).
- `erkundung/steigung-150-31/lean/paket-558-115/Slope558.lean`, Blob `4305ed0853beaf61de6edd50c8be3ab9042f3558`: die Zeilen N11, N15 und der alte ungerade Steigungssatz.
- `lean/YangBounds/SlopeDimensions.lean`, Blob `3eb9387932ffa7e7ac5c539e7d095b801b163299`: DIM1, DIM2, Nichtnegativität.
- RP: `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, Blob `10ebea5591342bb266e09d2c31850e46e205096a`, §§0,3; und `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`, Blob `f92d914d7d2d170a8b269fb5bd724aad08f8aeca`, §1: die allgemeinen RP-Identitäten, nicht auf d=1 beschränkt. `erkundung/steigung-150-31/lean/paket-558-115/SlopeBrentImage.lean`, Blob `5119ae04fa2430223ce1970a37ca9775e848d99d`, zu gerichteten Fehlern.

Die bereits bestehenden Rahmenlemmata werden übernommen. Kein neuer Lean-Lauf. Die elementaren neuen Lemmata und die ganze anschließende Rangbilanz werden unten eigenständig ausgeschrieben. Anders als in III ist kein Vergleich der Defektzahlen in drei bewegten Rahmen erforderlich. Alle Defektzahlen im Zertifikat beziehen sich auf *einen* neu konstruierten Rahmen; der Rohraum mit Parameter t dient nur zur Wahl dieses Rahmens.

## 2. Konstanter Rohkern und zwei generische Punkte

Ausgangspunkt ist ein beliebiges echtes bilineares Verfahren der Länge r, nach Entfernung von Nullsummanden und bei Bedarf Körpererweiterung. Schreibe die linken Spalten als A_t,B_t und die rechten Zeilen als p_t,q_t (t hier ausnahmsweise Termindex). Im Folgenden wird der Scherparameter mit X bezeichnet. Mit der konstanten Ausgabeabbildung Γ₀ gelten die vektorisierten Brent-Identitäten

$$\Gamma_0(Ap)=\Gamma_0(Bq)=I_{3m},\qquad \Gamma_0(Aq)=\Gamma_0(Bp)=0.$$

Aq bezeichnet die r×3m-Matrix mit Zeilen A_t ⊗ q_t usw. Definiere

$$P(X)=(A+XB)\otimes(q-Xp),\qquad \mathcal K(X)=\ker P(X)\subset k(X)^{3m}.$$

Das Produktzeichen ist zeilenweise zu verstehen. Der rohe Eingaberaum ist in drei Blöcke der Breite m zerlegt. Der konstante gemeinsame Koeffizientenkern ist \(\mathcal K_0=\ker_k(P_0,P_1,P_2)\), mit P(X)=P₀+XP₁+X²P₂. Die Matrixbilder liegen im konstanten Ausgabekern C₀=ker Γ₀.

### 2.1 Elementares Kontraktionslemma

**Hergeleitet.** Sei E⊂V³ ein Unterraum über einem Körper F. Für λ∈F³ sei C_λ:E→V die Kontraktion ∑λ_i ξ_i. Nach einer nötigen Körpererweiterung sei C=C_λ eine Kontraktion maximalen Ranges. Dann gilt für jede Kontraktion D=C_μ

$$D(\ker C)\subset\operatorname{im} C.\tag{G1}$$

Beweis: In geeigneten Basen hat C die Blockmatrix diag(I_a,0). Der rechte untere Block von D ist null, da andernfalls ein (a+1)-Minor von C+sD in der linearen Ordnung in s einen nichtverschwindenden Koeffizienten hätte. Das widerspricht der maximalen Rangwahl. Der rechte untere Block ist gerade die Abbildung ker C→V/im C, die verschwinden soll. Die Aussage ist über beliebigen Charakteristiken gültig. Insbesondere braucht D selbst nicht maximalen Rang zu besitzen.

Wähle nun die konstante linke 3×3-Basis so generisch, dass die Projektion π₂ auf den dritten neuen Eingabeblock eine maximalrangige Kontraktion von \(\mathcal K(X)\) ist. Das ist möglich: der Rohkern transformiert unter linker Basisänderung durch einen konstanten invertierbaren Wechsel in der 3-Komponente seiner Eingabekoordinaten; die dritte Koordinate im neuen Rahmen entspricht einer generischen Kontraktion im alten. Eine generische invertierbare Matrix (über einem Erweiterungskörper mit unabhängigen Konstanten) erreicht alle benötigten nichtleeren offenen Bedingungen. Die erste und zweite linke Zeile dürfen gleichzeitig generisch gewählt werden, sodass c₁ auf jeder Ω-Stelle ungleich null ist und die benötigten Skalierungen möglich sind. Die Determinante der ersten beiden Zeilen auf jedem Rang-zwei-Term ist hierfür ein nichtidentisch verschwindendes Polynom. Ein vorheriger konstanter innerer Basiswechsel kann B_t≠0 für alle nichtnulligen linken Terme sicherstellen; generische erste linke Zeile liefert dann B₀(t)≠0 für alle t. Diese Schritte erfolgen vor Einführung des zweiten Scherpunkts. Rank-Minimalität wird nicht vorausgesetzt.

Definiere in dieser festen linken Basis

$$L(X)=\pi_2\mathcal K(X),\qquad L_0=\pi_2\mathcal K_0.$$

Wir unterscheiden konsequent die Skalenerweiterung des konstanten L₀ von L(X). Sei τ eine neue, vom Scherparameter und den bisherigen Konstanten unabhängige Transzendente. Dann sind die Ränge bei X=τ genau die generischen Ränge, und L(τ)=π₂ ker P(τ) ist nach Erweiterung auf k(τ) ein konstanter Unterraum. Aus (G1) folgt:

$$\xi\in\ker P(\tau),\quad \xi_2=0\quad\Longrightarrow\quad \xi_0,\xi_1\in L(\tau).\tag{G2}$$

Auch nach weiterer Skalenerweiterung gilt diese Inklusion. Man darf (G2) nicht für eine beliebig vorab festgelegte, nichtgenerische Kontraktion voraussetzen.

### 2.2 Sekanten-Tangenten-Lemma

**Hergeleitet.** Sei L(X)⊂k(X)^m ein rationaler Unterraum der Dimension b und L₀⊂k^m ein konstanter Unterraum, dessen Skalenerweiterung in L(X) liegt. Setze ε=b−dim L₀. Die Abbildung

$$\partial_L:L(X)\to k(X)^m/L(X),\qquad x\mapsto x'\bmod L(X)$$

ist k(X)-linear und verschwindet auf L₀, daher hat sie Rang ℓ≤ε. Über k(X,τ), mit τ unabhängig, gilt

$$a:=b-\dim\big(L(X)\cap L(\tau)\big)\ge\ell.\tag{G3}$$

Beweis: Wähle eine Koordinatenkarte mit einem generisch invertierbaren b×b-Minor einer Basis von L(X). Damit ist L(X) der Graph einer rationalen Matrix M(X) über einem festen b-dimensionalen Koordinatenraum. Dieselbe Karte gilt für die unabhängige Auswertung τ. Dann ist a=rank(M(X)−M(τ)). Die Tangentenabbildung hat Rang ℓ=rank M'(X), denn die Graphenbasis hat im ersten Block I und im zweiten M. Der dividierte Differenzenquotient (M(τ)−M(X))/(τ−X) ist regulär bei τ=X über k(X) und spezialisiert dort zu M'(X). Rang kann bei Spezialisierung nur fallen. Folglich a≥ℓ. Das ist auch in positiver Charakteristik korrekt; es wird weder eine Aussage über Konstanten der Derivation noch die Separabilität einer beliebigen Kurve benötigt.

Da L₀ in beiden Auswertungen liegt, gilt a≤ε. Die Einschränkung von ∂_L auf den Schnitt hat deshalb Rang höchstens

$$\sigma_L:=\operatorname{rk}\big(\partial_L|_{L(X)\cap L(\tau)}\big)\le\min(\ell,\epsilon-a)\le\min(\ell,\epsilon-\ell).\tag{G4}$$

Die zweite Schranke folgt durch Abziehen des konstanten L₀ aus dem Schnitt. Beide Komponenten zusammen kosten höchstens 2σ_L≤ε. Das allein ist noch kein Brent-Beweis: §3 stellt sicher, dass genau die für IV benötigten Syzygien tatsächlich in diesem Schnitt liegen.

## 3. Der generische Punkt im Unendlichen ist ein zulässiger bewegter Rahmen

**Hergeleitet.** Über dem Konstantenkörper k(τ) ersetze die vier Rohfaktoren durch

$$\widetilde A=B,\quad \widetilde B=A+\tau B,\quad \widetilde p=q-\tau p,\quad \widetilde q=p.$$

Das ist ein konstanter invertierbarer Wechsel der inneren 2-Basis. Die vier Brent-Blöcke bleiben exakt gültig: Γ₀(Ãp̃)=Γ₀(Bq−τBp)=I, Γ₀(B̃q̃)=Γ₀(Ap+τBp)=I, Γ₀(Ãq̃)=0 und Γ₀(B̃p̃)=Γ₀(Aq−τAp+τBq−τ²Bp)=0. Insbesondere bleibt die Länge unverändert.

Mit neuem Scherparameter z gilt

$$\widetilde P(z)=(\widetilde A+z\widetilde B)\otimes(\widetilde q-z\widetilde p)=-z^2 P(\tau+1/z),\qquad \widetilde P_2=-P(\tau).\tag{G5}$$

Der gemeinsame Koeffizientenkern bleibt bei diesem invertierbaren Wechsel der quadratischen Koeffizienten, nach Konstantenerweiterung, derselbe K₀. Die Projektion π₂ wurde nicht gewechselt. Im neuen Rahmen ist L(z)=L(τ+1/z) (in der Notation des alten Parameters auf der rechten Seite); L∞=L(τ) ist konstant. Die Substitution liefert einen Körperisomorphismus k(X,τ)≃k(z,τ), und ∂_z X=−z⁻² ist nichtnull. Daher gelten G3 und G4 im neuen Rahmen, mit der neuen Ableitung nach z und dem konstanten Raum L∞. ℓ ist dabei der Rang der neuen Ableitung modulo L. Die Ränge werden hier nur unter Körperisomorphismus für diese Unterräume verglichen; keine Invarianz von s,n,g,d,e oder h_* aus anderen Rahmen wird benötigt.

Falls die Lean-Eingänge eine bereits konstant skalierte Ausgangszerlegung verlangen, skaliere nun jeden linken Faktor mit 1/Ã₀(t)=1/B₀(t) und den zugehörigen Ausgabefaktor invers. Diese konstanten diagonalen Skalierungen multiplizieren alle Rohkoeffizientenmatrizen auf der linken Seite mit derselben invertierbaren konstanten Diagonale; sie ändern weder die Rohkerne noch deren Projektionen, noch G1–G5 als Kernaussagen. Danach `exists_moving_frame` wie in SlopeFrame. Die generischen Nichtnullbedingungen aus §2.1 sichern die gewählte Richtung 1. Für den Rest werden die Tilden weggelassen; alle Rahmenzahlen sind im neu gewählten Rahmen definiert.

**Wichtig:** Der zweite Brent-Fehler im neuen Rahmen ist null genau dann, wenn P₂ξ=0. Nach G5 ist dies gerade die Mitgliedschaft in ker P(τ) (in der alten Parametrisierung), auch nach der konstanten Diagonalskalierung. Für eine solche Syzygie mit ξ₂=0 liefert G2 die Mitgliedschaft beider Komponenten in L∞. Dies ist der neue, nicht in IV vorhandene Einsatz der zweiten Brent-Gleichung.

## 4. Wiederholung des benötigten IV-Rahmens

Ab hier F=k(τ)(z) (ggf. zusätzliche konstante Erweiterungen in k). Rohgrößen A,B,p,q sind die neu gewählten konstanten Koeffizienten. D=diag(A₀+zB₀) invertierbar, a_i=(A_i+zB_i)/D, b_i=B_i/D, a₀=1, c_i=b_i−a_i b₀=a_i'. Alle Vektorprodukte in F^r koordinatenweise. Q=q−zp ist injektiv nach Brent; J=im Q, π_J(Qξ)=pξ. K'=D⁻¹(C₀⊗F), S=J+a₁J+a₂J, K''=K'+a₁K'+a₂K'. Ω bezeichnet die Rang-zwei-Stellen der linken Formen, Y das Komplement; U=K'∩F^Ω, u=dim U.

$$H=\{h\in J:a_1h,a_2h\in J\},\quad W=\{h\in H:a_1h,a_2h\in H\},\quad n=\dim H,\ s=\dim W,\ v=n-s.$$

Sei ρ=dim K mit K=ker_F P(z). Der bekannte Defekt h_*=ρ−3n+s gibt ρ=2n+v+h_*. Die fünf Dimensionsdefekte v,g,d,e,h_* sind nichtnegativ, g=dim K'−dim S, d=dim K''−dim K'−ρ. Setze x=5r−24m, y=g+2d. Die vorhandenen DIM-Identitäten liefern

$$y=x-v-2e-h_*,\qquad 10s=6m-x+5g-15v-5h_* .\tag{DIM'}$$

ψ(h)=(π_J(h)+b₀h)|Ω, E=ker ψ|H, B=dim ψ(H), T=dim(u₁(E)+u₂(E)), a_* Rang des geordneten gerichteten Fehlerpaares auf E (wie Slope558, d.h. der beiden ersten gerichteten Fehler). R₁=rank(u₁|E)≥0. q_Y Rang der Y-Einschränkung des vollen ersten Brent-Fehlers. Vorhandene Zeilen:

$$2s+B+a_*+2T\le6y,\tag{N11}$$
$$5s\le6B+6v+q_Y+3T\quad(\operatorname{char}K\ne2).\tag{N15}$$

RP: mit c=g+d_Ω+q_{quot} (d_Ω≤d, q_{quot}≤g+d) gilt

$$\Delta_A=r+|\Omega|-6m=u+c,\qquad u+q_Y\le c\le y+g.\tag{RP}$$

Denn d_Ω=dim(K''∩F^Ω)−u−ρ, q_{quot}=dim(F^Ω mod K'') und ℓ₀=dim{f_Y∈K'_Y:b₀f_Y∈K'_Y}=c−u (RP §3), sodass q_Y≤ℓ₀. Der volle zulässige Paarraum \(\mathscr D=\{(f,w)\in(K')^2:w_Y=b_0f_Y\}\) besitzt Dimension Δ_A (zwei freie U-Lifts plus ℓ₀), enthält alle tatsächlichen Brent-Paare und U×0. Keine Annahme der Sättigung.

### 4.1 Rohfehler und gerichtete Projektion

Die volle Syzygie ξ∈K entspricht j_i=Qξ_i mit ∑ a_i j_i=0. Für die tatsächlichen Fehler (f,w) gelten die direkten Rohidentitäten

$$Df=-P'(z)\xi,\qquad Dw=-P_2\xi.\tag{F}$$

Erste Gleichung durch Ausmultiplizieren: Df=∑ (A_i+zB_i)pξ_i−∑ B_i(q−zp)ξ_i; zweite Gleichung Dw=∑ B_i pξ_i. Somit ist der Kern des geordneten Fehlerpaares genau K₀⊗F: aus P₂ξ=0 und P'ξ=0 folgt P₁ξ=0, dann aus Pξ=0 auch P₀ξ=0. Umgekehrt offensichtlich; ohne Division durch 2.

Sei p_all=dim K−dim K₀ der volle tatsächliche Paarrang. Die gerichtete Familie

$$\mathcal L=\{(-Q^{-1}(a_1h),Q^{-1}h,0):h\in H\}\subset\mathcal K$$

hat Dimension n. Auf ihr beträgt der Paarrang p_H=B+R₁: bis auf gemeinsames Minuszeichen handelt es sich um die gerichteten Fehler (u₁,w₁), deren Diskrepanz c₁ψ(h) Rang B und Kern E hat (c₁ ist auf Ω invertierbar); auf E gilt w₁=b₀u₁, also Paarrang R₁. Das Bild sei \(\mathscr P_H\).

Definiere K_λ=K∩ker π₂, L=π₂K, L₀=π₂K₀⊗F und p_λ den Paarrang auf K_λ. Setze t_plane=dim K_λ−n≥0. Aus Rang-Nullität auf K und auf K₀:

$$\dim L=n+v+h_*-t_{\rm plane},\qquad \epsilon:=\dim L-\dim L_0=p_{\rm all}-p_\lambda.\tag{P}$$

Aus den beiden echten Syzygien (-Q⁻¹(a₂h),0,Q⁻¹h) und (0,Q⁻¹(a₂h),−Q⁻¹(a₁h)) folgt Q⁻¹(H+a₁H)⊂L. Daher liegt ℒ in L²⊕0. Setze

$$I=P(z)(L\oplus L\oplus0),\quad \kappa=\dim\ker(P(z)|_{L\oplus L\oplus0})-n\ge0.$$

Dann

$$D H\subset I,\qquad \dim I=n+2v+2h_*-2t_{\rm plane}-\kappa.\tag{I}$$

Die erste Inklusion folgt aus Q⁻¹H⊂L und P(z)(Q⁻¹h,0,0)=Dh. Die Dimensionsformel ist zweimal Rang-Nullität. Keine Konstanz von I wird behauptet.

## 5. Halbierung der Ableitungskosten auf dem wirklich benötigten Paarschnitt

**Hergeleitet (zentraler neuer Schritt).** Betrachte

$$\mathcal L_\Omega=\{\xi\in\mathcal L:(f(\xi),w(\xi))\in U\times0\},\qquad F_\Omega^{\rm err}=\operatorname{pr}_1\big(\mathscr P_H\cap(U\times0)\big)\subset U.$$

Die erste Projektion in dieser Definition ist auf dem Schnitt injektiv; F_err ist gerade ihr Bild und nicht der ganze Raum U. Für ξ∈ℒΩ sind ξ₀,ξ₁∈L, ξ₂=0 und P₂ξ=0. Aus §3 und G2 folgt zusätzlich ξ₀,ξ₁∈L∞. Somit

$$\mathcal L_\Omega\subset(L\cap L_\infty)\oplus(L\cap L_\infty)\oplus0.\tag{C}$$

Der Quotientenoperator ∂_L(x)=x' mod L ist F-linear. Nach G4 hat er auf L∩L∞ Rang höchstens min(ℓ,ε−ℓ), da L₀ konstant und in beiden Räumen enthalten ist. Ableiten beider Komponenten auf ℒΩ kostet deshalb zusammen höchstens 2min(ℓ,ε−ℓ). Für ξ∈K gilt durch Ableiten der echten Gleichung P(z)ξ=0 und (F):

$$P(z)\xi'=-P'(z)\xi=Df(\xi).$$

Die induzierte Abbildung von (F^m)^2/L² nach F^r/I ist wohldefiniert. Also ist der tatsächliche, für den Trägerschnitt benötigte Quotientenrang

$$\boxed{j_\Omega:=\dim((D F_\Omega^{\rm err}+I)/I)\le2\min(\ell,\epsilon-\ell)\le\epsilon.}\tag{Q-V}$$

Die Verschärfung betrifft nicht den ganzen ersten Fehlerraum auf ℒ, sondern genau den Schnitt, den IV §4.2 verwendet. Es wird nicht angenommen, dass w=0 für alle Syzygien ist. Die Beschränkung auf den Schnitt mit U×0 kostet keine weitere Dimension über die schon in IV verbuchte Kodimension δ_H hinaus. Der zusätzliche Defekt ζ=ε−j_Ω≥0 erfüllt sogar ζ≥|ε−2ℓ|; bei G3 mit a>ℓ kann die Schätzung noch stärker sein. Die Gleichheit j_Ω=ε verlangt sowohl ℓ=ε/2 als auch a=ℓ und vollen Rang der tatsächlich benutzten gemeinsamen Fehlerabbildung. Dies ist eine neue, überprüfbare Strukturbedingung am Rand.

## 6. Trägerbilanz und gewichtete neue Zeile

Setze δ_H=Δ_A−p_H≥0. Weil U×0⊂D_pair und P_H⊂D_pair, liefert der Dimensionssatz

$$\dim F_\Omega^{\rm err}\ge u-\delta_H.$$

Zusammen mit (Q-V) folgt dim(I∩DU)≥u−δ_H−j_Ω. Schneide mit DH⊂I; es gilt DH∩DU=D(H∩U), also

$$h_\Omega:=\dim(H\cap U)\ge u-\delta_H-j_\Omega-2v-2h_*+2t_{\rm plane}+\kappa.\tag{H-V}$$

Wie in IV gilt 2h_Ω≤u: DU ist konstant (C₀∩k^Ω, skalarerweitert), somit erhält ∇h=D⁻¹(Dh)' den Raum U. Für h∈H∩U liegen h,a₁h in U, weshalb c₁h=∇(a₁h)−a₁∇h∈U+a₁U. Die Abbildung h↦c₁h mod U ist auf H∩U injektiv: die gerichtete Syzygie j=(-a₁h,h,0) hat Θ(j)=c₁h. Mit ξ_i=Q⁻¹j_i gilt Γ₀(DΘ(j))=(ξ₀,ξ₁,ξ₂), da Γ₀(Bq)=I und Γ₀(Bp)=0. c₁h∈U⊂K' würde h=0 implizieren. Andererseits hat die Abbildung x↦a₁x mod U auf U den Kern mindestens H∩U, somit Bilddimension höchstens u−h_Ω. Daher h_Ω≤u−h_Ω. Keine F-Linearität von ∇ wird behauptet.

Seien α=Δ_A−p_all≥0 und β=p_λ−p_H≥0 wie in IV. Dann ε=δ_H−α−β. Kombiniere H-V mit 2h_Ω≤u und j_Ω=ε−ζ:

$$\boxed{u+4t_{\rm plane}+2\kappa+2\alpha+2\beta+2\zeta\le4v+4h_*+4(\Delta_A-B-R_1).}\tag{U-V}$$

Definiere F₁=4R₁+4t_plane+2κ+2α+2β+2ζ (nicht mit den Eingabefaktoren zu verwechseln). RP, insbesondere Δ_A=u+c und u≤c−q_Y, ergibt

$$4B+F_1\le3u+4c+4v+4h_*\le7c-3q_Y+4v+4h_*.$$

Schließlich c≤y+g liefert

$$\boxed{4B+3q_Y+F_1\le7y+7g+4v+4h_*}.\tag{N-V+}$$

Diese Rangzeile folgt für jedes Verfahren nach der oben beschriebenen generischen Rahmenwahl, charakteristikfrei. Sie benötigt nicht Minimalindizes, Grad-eins-Sättigung, Pappus-Bauannahmen, einen konstanten Koeffizientenraum aller Syzygien oder den Vergleich der fünf Defekte zwischen Rahmen. Die zweite Brent-Gleichung wurde tatsächlich verwendet, nicht als unabhängige zweite Abschätzung erneut bezahlt.

## 7. Neues ungerades Zertifikat – keine LP-Suche

Schreibe alle drei Zeilen als nichtnegative Schlupfe:

$$L_V=7y+7g+4v+4h_*-4B-3q_Y-F_1,$$
$$L_{11}=6y-2s-B-a_*-2T,\qquad L_{15}=6B+6v+q_Y+3T-5s.$$

Eine mechanische Wiederholung der IV-Elimination von B und q_Y wäre L_V+14 L11+3 L15. Sie gibt schon 4765r≥23130m, also r≥(4626/953)m ≈4,854144805876181m. Die Koeffizienten dieser Kombination sind alle korrekt, aber sie verschwendet die Nichtnegativität von q_Y.

Stärker ist die einfache Kombination **L_V+8 L11+2 L15**. Sie ergibt

$$55y+7g+16v+4h_*-26s-8a_*-10T-q_Y-F_1\ge0.$$

Multiplikation mit 10, Einsetzen von DIM' und Zusammenfassen ergibt

$$576x-156m\ge60g+1100e+380h_*+80a_*+100T+10q_Y+10F_1.$$

Mit x=5r−24m also

$$\boxed{2880r-13980m\ge60g+1100e+380h_*+80a_*+100T+10q_Y+40R_1+40t_{\rm plane}+20\kappa+20\alpha+20\beta+20\zeta.}\tag{V-cert}$$

Alle Defekte sind nichtnegativ; der Koeffizient von v ist null, es ist also keine Annahme v=0 erforderlich. 2880/60=48, 13980/60=233. Dies liefert die behauptete Steigung. Da der Basiswechsel, die Körpererweiterung, die konstante Skalierung und der Scherrahmen die Länge erhalten, folgt die Schranke für das ursprüngliche Verfahren. Entfernte Nullsummanden erhöhen die ursprüngliche Länge nur, m=0 ist trivial. Die minimale Länge ist ganzzahlig, daher Aufrunden. Nur N15 verwendet Charakteristik ≠2.

## 8. Kontrollen, Grenzen und nächster Angriff

### 8.1 Skalare Kontrolle

Am IV-Rand m=541,r=2626, y=146,B=256,q_Y=14,u=132, alle übrigen Defekte null, gilt Δ_A=278, p_H=p_λ=256,p_all=278, ε=22. Die neue Q-V-Abrechnung kostet höchstens 22 statt 44. N-V fordert 4·256+3·14=1066≤7·146=1022: Widerspruch der Größe 44.

Ein neues, rein skalares Grenzmodell für die drei kombinierten Zeilen ist m=432,r=2097,x=117,v=1,y=116,n=247,s=246,B=204,q_Y=0. Alle gewichteten Defekte in V-cert null. DIM' und N-V,N11,N15 sind scharf. Bei Schärfe auch der RP-Kappen ergeben sich u=c=116, Δ_A=232, p_H=p_λ=204,p_all=232, ε=28, dim L=248, dim I=249, h_Ω=58. Die neue Schätzung verlangt dann ℓ=14 und a=14. Diese Hilfszahlen sind keine Existenzbehauptung eines Verfahrens und prüfen nicht alle weiteren geometrischen Bedingungen; insbesondere können affine v-Kappen für diese konkrete Skalierung verletzt sein. Die skalierte Familie der Zahlen ist nur eine Diagnose für den homogenen Engpass. Der alte q_Y-Schlupf ist jetzt null. Eine weitere unabhängige Verschärfung muss insbesondere mit der Geometrie bei q_Y=0 und v möglicherweise positiv umgehen.

### 8.2 Grenze der elementaren Unterraumgeometrie

Die Halbierung folgt nicht aus einer Behauptung, beide Ableitungskomponenten seien identisch. Das wäre schon im abstrakten Graphenmodell falsch. Außerdem ist G4 allein nicht weiter verbesserbar, auch bei linear erzeugten Familien. Beispiel über k(X):

$$L(X)=\operatorname{span}\{(1,X,0),(0,1,X)\}\subset k(X)^3,\quad L_0=0.$$

Die Normale ist (X²,−X,1), der konstante gemeinsame Schnitt ist null (Vergleich aller Koeffizienten). Also ε=2. Die Tangentenabbildung besitzt Rang 1. Für unabhängiges τ ist der Sekantenschnitt die Gerade durch (1,X+τ,Xτ). Ihre Ableitung (0,1,τ) hat Normalenwert τ−X≠0; die eingeschränkte Tangentenabbildung hat also ebenfalls Rang 1. Somit a=ℓ=1 und 2σ_L=ε. Das ist lediglich ein Gegenmodell gegen eine weitere rein unterraumgeometrische Verkleinerung der Kappe 2σ_L, kein vollständiger Brent-Algorithmus und kein Gegenbeweis gegen eine weitere Rangschranke. Die tatsächliche gemeinsame Abbildung der gerichteten Syzygien könnte trotzdem kleineren Rang haben.

### 8.3 Nächster konkrete Ansatz

Im neuen scharfen Profil müssen die Sekanten- und Tangentenränge halb so groß wie ε sein; außerdem muss die tatsächliche, auf U×0 beschränkte gerichtete Fehlerabbildung den gesamten so möglichen Quotienten ausschöpfen. Man sollte diesen Extremtyp durch die *spezielle faktorisierte* Matrix P und die zusätzlichen Y-Bedingungen angreifen, statt aus G4 allein weitere Einsparungen zu erwarten.

Ein zusätzliches exakt verfügbares Testlemma, noch nicht in V-cert eingerechnet: Für ℒΩ liegen alle ξ im konstanten Kern C=ker(P₂,P₀|Y,P₁|Y), weil w=0, f_Y=0 und Pξ=0. Auch ξ' liegt in C. Setze M=L+span_F{l':l∈L}, L²=L⊕L und M²=M⊕M (dritte Komponente null). Der konstante Blockoperator Cmap=(P₂,P₀|Y,P₁|Y) induziert M²/L²→Cmap(M²)/Cmap(L²). Die beiden Ableitungen können nur im Kern dieser Abbildung liegen. Somit folgt unabhängig von G4

$$j_\Omega\le 2\ell-\dim(Cmap(M^2)/Cmap(L^2)).\tag{C-Y}$$

Das ist eine zusätzliche obere Schranke, nicht automatisch ein weiterer von ε abzuziehender Betrag. Zum Beweis einer weiteren Einsparung muss man die Rangverluste gemeinsam vergleichen (z.B. Cmap auf dem kleineren Tangentenbild des Sekantenschnitts), nicht C-Y und Q-V addieren. Insbesondere wurde hier keine positive proportionale Untergrenze für den zusätzlichen Cmap-Rang bewiesen.

## 9. Exakte Rechnungen (ausgeführt)

```python
import sympy as S
from fractions import Fraction
m,r,g,v,e,h,A,T,B,q,x,y,s,F = S.symbols('m r g v e h A T B q x y s F')
LV=7*y+7*g+4*v+4*h-4*B-3*q-F
L11=6*y-2*s-B-A-2*T
L15=6*B+6*v+q+3*T-5*s
expr=S.expand(LV+8*L11+2*L15)
assert expr==55*y+7*g+16*v+4*h-26*s-8*A-10*T-q-F
z=S.expand((10*expr).subs(s,(6*m-x+5*g-15*v-5*h)/10)
           .subs(y,x-v-2*e-h).subs(x,5*r-24*m))
assert S.expand(z-(2880*r-13980*m-60*g-1100*e-380*h-80*A-100*T-10*q-10*F))==0
print('certificate',z)
z2=S.expand((10*(LV+14*L11+3*L15)).subs(s,(6*m-x+5*g-15*v-5*h)/10)
            .subs(y,x-v-2*e-h).subs(x,5*r-24*m))
print('weaker certificate',z2)
for mm,rr,vv,yy,ss,BB,qq in [(541,2626,0,146,310,256,14),(432,2097,1,116,246,204,0)]:
    xx=5*rr-24*mm
    assert yy==xx-vv and 10*ss==6*mm-xx-15*vv
    ds={m:mm,r:rr,v:vv,y:yy,s:ss,B:BB,q:qq,g:0,e:0,h:0,A:0,T:0,F:0,x:xx}
    print(mm,rr,'V,11,15 slacks:',[int(f.subs(ds)) for f in (LV,L11,L15)])
a=Fraction(233,48);b=Fraction(2626,541);c=Fraction(1626,335)
print(a,float(a),'gain IV',a-b,'gain Lean',a-c)
assert a>Fraction(4626,953)>b>c
X,tau=S.symbols('X tau')
norm=S.Matrix([[X**2,-X,1]])
w=S.Matrix([1,X+tau,X*tau])
assert S.expand((norm*w)[0])==0
assert S.expand((norm.subs(X,tau)*w)[0])==0
assert S.expand((norm*w.diff(X))[0])==tau-X
print('abstract section normal derivative', (norm*w.diff(X))[0])
```

Ausgabe:

```text
certificate -80*A - 10*F - 100*T - 1100*e - 60*g - 380*h - 13980*m - 10*q + 2880*r
weaker certificate -140*A - 10*F - 190*T - 1820*e - 145*g - 655*h - 23130*m + 4765*r - 45*v
541 2626 V,11,15 slacks: [-44, 0, 0]
432 2097 V,11,15 slacks: [0, 0, 0]
233/48 4.854166666666667 gain IV 5/25968 gain Lean 7/16080
abstract section normal derivative -X + tau
```
 Der Code prüft die Koeffizienten und das elementare Unterraummodell exakt, nicht die Geometrie eines hypothetischen Rangverfahrens.

## 10. Gegenleseauftrag

1. Prüfe G1/G2 einschließlich der Existenz einer konstanten generischen linken Kontraktion, gleichzeitig mit der Nichtnullbedingung für c₁. Ist die Verwendung unabhängiger Konstanten zulässig, und bleibt das Rangziel nach der Erweiterung erhalten?
2. Prüfe G3/G4 über beliebigen Charakteristiken; insbesondere den dividierten Differenzenquotienten und den Abzug von L₀. Prüfe G5 und den Wechsel der inneren Basis einschließlich Vorzeichen, Skalierung und neuer Konstanz des alten τ.
3. Prüfe (C) und Q-V: **nur** der tatsächliche Paarschnitt U×0 wird benutzt. Trifft die P₂-Nullbedingung genau die feste Auswertung, und ist die erste Fehlerkomponente wirklich der differenzierte rohe Brent-Ausdruck? Die beiden Ableitungen werden dadurch in derselben Sekantenschnittdimension abgerechnet.
4. Prüfe H-V, die wiederholte Trägerschranke und RP, dann N-V+ und V-cert. Für eine erste Lean-Umsetzung kann F₁ vollständig weggelassen werden. V-cert ist eine Prosaverschärfung, kein neuer registrierter Satz.

**Bilanz:** Der gewünschte Faktor 2 ist tatsächlich auf 1 reduziert. Die geometrische Kernaussage ist neuer Prosa-Beweis unter den bekannten Rahmenlemmata, unabhängig gegenzulesen. Keine bloße bedingte Annahme eines zusätzlichen positiven Defekts. Der Restweg Richtung 39/8 ist erheblich; weder eine neue Bauform noch die Optimalität der Schranke ist behauptet.
