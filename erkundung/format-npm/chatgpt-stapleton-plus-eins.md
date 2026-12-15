# N3M / NMN – Bestandsaufnahme und Moonshot „Stapleton + 1“

**Außerhalb der Stufen, ungeprüft, kein Status.** 15. Dezember 2026.

## 0. Ergebnis und Abgrenzung

**Beweisentwurf.** Für jeden Körper K und ganze n ≥ 4, p ≥ 3, m ≥ 4 mit (p−1)m ≥ n−1 gilt

\[
 R_K(\langle n,p,m\rangle)\ge (n+p)m+n-1. \tag{S+1}
\]

Damit insbesondere für m ≥ n ≥ 4:

\[
R_K(\langle n,3,m\rangle)\ge(n+3)m+n-1,\qquad
R_K(\langle n,m,n\rangle)\ge2nm+n-1.
\]

Dies wäre eine Einheit über Stapletons angegebenem allgemeinem Satz im gemeinsamen Geltungsbereich, **nicht** notwendig eine Verbesserung der besten bekannten Untergrenze jedes Einzelformats. Für 443 ergibt (S+1) nur 31; Peng–Wu haben bereits 32 bewiesen. Kein neuer exakter Rang, kein Ausschluss der Länge 32 bei 443. Die neue Herleitung benutzt die alten 443-Rangbehauptungen nicht als Prämissen, sondern beweist die einschlägigen Werkzeuge erneut. Sie benötigt auch Stapletons Hauptsatz nicht als Prämisse. Keine unabhängige Gegenlesung, keine Lean-Formalisierung, kein Neuheitszertifikat.

## 1. Lesestand und wissenschaftliche Lage

Projekt: [Justus42/matmul-rank-n2m, Commit 752652ebeb7362cd9ef817a5c72131653e7d8a9d](https://github.com/Justus42/matmul-rank-n2m/tree/752652ebeb7362cd9ef817a5c72131653e7d8a9d), nur lesend. Maßgebliche intern gelesene Dateien (Pfade relativ zum Repo):

- `erkundung/werkzeugregister.md`
- `erkundung/format-443/chatgpt-moonshot-443.md`, `chatgpt-moonshot-443-ii.md`, `begleitchat-lesenotiz-443.md`
- `erkundung/fable-innere-dimension-drei.md`, `erkundung/chatgpt-dimension-drei-gesamtbericht.md`
- `erkundung/literatur/begleitchat-pruefung-stapleton-24732045.md`, `chatgpt-literaturwache-satz-f.md`, `dot-literaturwache-2026-12-15.md`
- Einschlägige N2M-Rückkehr-, Stern-, Dualspalt- und Produktmethoden aus dem Werkzeugregister.

Die vorherigen 443-Berichte hatten eine falsche Neuheitseinordnung. Die Korrektur des Begleitchats ist zutreffend. Im direkt gelesenen [TeX-Original Peng–Wu, All-field lower bounds for three small matrix multiplication tensors, 9.12.2026](https://github.com/zxcipo753/all-field-matmul-lower-bounds/blob/main/all-field-matmul-lower-bounds.tex), `th:main`, stehen 334 ≥ 26, 344 ≥ 32, 444 ≥ 37, jeweils über jedem Körper. Für 344 behandeln die Autoren zusätzlich bereits den maximalen ersten Konduktor bei Länge 32 (`prop:boundary`, e ≤ 5 in deren Notation), unter Verwendung unseres 244=26. Der konkret zuerst versuchte externe Commit 46e9f514059d7604095c854c061963a5dc93d13 war nicht abrufbar; gelesen wurde der erreichbare Hauptzweig. Das externe Manuskript wurde nicht vollständig mathematisch gegengelesen.

[Stapleton, Universal Arbitrary-Field Matrix Multiplication Tensor Rank Lower Bounds, 1.12.2026](https://interplane.io/drakestapleton/paper68-matmul-universal-lb), [Zenodo 24732045](https://zenodo.org/records/24732045): 33m ≥ 6m+1; npm ≥ (n+p)m+n−2 für n≥4, p≥3, n−1≤(p−1)m. Master-Ungleichung in unserer Notation a d e ≥ a h−l. Behauptete Lean-Belege; nach interner Lesenotiz konnte der vollständige Beweis nicht gebaut werden. Der Vergleich (S+1) betrifft die Satzaussage.

Einzelformate (aus den genannten Manuskripten, Literaturwachen, Katalogen; keine vollständige Prüfung aller Zerlegungen):

| Format | Allgemeine Untergrenze | F₂-Untergrenze | bekannte komplexe Obergrenze |
|---|---:|---:|---:|
| 333 | 21 (Ivanov) | 23 (exakt) | 23 |
| 334 | 26 (Peng–Wu) | 28 (Sun) | 29 |
| 344 | 32 (Peng–Wu) | 32 | 38 |
| 444 | 37 (Peng–Wu) | 39 | 48 |

Die Literatur zu großen quadratischen Formaten (Bläser, Landsberg und neuere Arbeiten) muss getrennt von Familien mit zwei festen Dimensionen betrachtet werden. Eine lineare Untergrenze in m ist für festes n,p interessant; bei n=p=m ist (S+1) nur 2n²+n−1 und wird für große n von stärkeren klassischen Schranken übertroffen. Randrang ist nicht exakter Rang. Die neueren weitreichenden Exponentenbehauptungen sind nicht Grundlage dieses Berichts. Die Literaturwache zu endlichen Körpern ist insbesondere wegen Nazarov (2023) nicht abgeschlossen.

Intern: starke Normalisierung, Rückkehrkopplung, gewichtete Quadrikeninjektivität, Stern-Koszul und Dualspalt lassen sich auf mehrere innere Richtungen ausdehnen. Der dritte Schur-Koeffizient aus dem 443-Angriff ist für einen Grenzfall wichtig. Der von Opus gegengelesene, noch nicht als Projektresultat formalisierte Satz F gibt für festes F_q in 33m die Steigung 6+3/(8L_q−11), L_q=q+1+(q³−1)(q³−q)/(q−1), speziell 2097/349 über F₂. Die körperunabhängige Steigung >6 bleibt offen; die bisherige bedingte Δ=0-Route liefert 6+7/183. Pappus-Konstruktionen sind bislang nicht auf innere Dimension drei übertragen.

## 2. Drei Angriffswege und Auswahl

A. **Stapleton + 1**: Gleichheitsfall der mehrzeiligen Hauptungleichung über jedem Körper ausschließen. Nutzt Stern, Mehrschnitt-Dualisierung, algebraische Geometrie eines Segre-Schnitts und Zweikernbarriere. Hohe Aussicht auf einen klar abgegrenzten, breit wirksamen Satz. Ausgeführt unten.

B. **Körperunabhängige Steigung für 33m**: Peng–Wus Konduktoren mit unserem Rückkehrwachstum/Mehrschnitt-Dualraum verbinden. Gesucht ist ein uniformer Preis für den nichtstabilen Dualraum, nicht erneut der schon bekannte stabile Zweig. Größte langfristige Tragweite, aber noch keine ausreichende Kontrolle der Bewegung. Eine endliche-Körper-Variante als separater Seitengewinn steht in §9.

C. **Neue Einzelformate**: Länge 32 bei 344 oder Länge 26 bei 334 angreifen. Peng–Wus bereits bewiesene Konduktorgrenzen als Eingänge benutzen, mit unserer anderen Orientierung und Dualrestbudgets koppeln. Potentiell sichtbarer neuer Kleinformatwert, aber der aktuelle 443-Filter ist auf Länge 31 zugeschnitten. Insbesondere dürfen die alten Restprofile nicht einfach auf 32 übertragen werden. Kein neuer Ausschluss in diesem Strang erzielt.

Auswahl A, weil ein überschaubarer Gleichheitsfall eine ganze Formatfamilie betrifft und nicht auf einer ungeprüften Übertragung des 443-Endergebnisses beruht.

## 3. Gemeinsame Normalform und starke Normalisierung

Setze a=p−1, d=n−1, b=am, r=(n+p)m+e. Angenommen, eine minimale Zerlegung der Länge r existiert. Nullprodukte werden weggelassen; alle drei Faktoren jedes Summanden sind nichtnull. Ausgangskörper K beliebig, F=K(z₁,…,z_a) rein transzendent. Setze X=F^n, Y=F^m, U=Y^a. Innere Zeile P₀=(1,z₁,…,z_a), innere Spalten v_i=e_i−z_i e₀ (1≤i≤a), v₀=e₀, mit P₀v_i=0 und P₀v₀=1. Hier sind e_i die Standardvektoren, indiziert ab 0.

Schreibe die Brent-Identität als

\[
 AB=\sum_{t=1}^r \alpha_t(A)\beta_t(B)O_t.
\]

Definiere rohe Koordinatenvektoren

\[
 A_x=(\alpha_t(xP_0))_t,\quad
 B_\eta=\left(\beta_t\left(\sum_{i=1}^a v_i y_i^T\right)\right)_t,\quad \eta=(y_1,\ldots,y_a),\quad
 W(c)=\sum_t c_t O_t.
\]

Produkte von Koordinatenvektoren sind Hadamard-Produkte, Produkte von Räumen deren linearer Spann. W ist surjektiv (Matrixeinheiten im Bild); B:η↦B_η ist injektiv, da jede rechte Eingabe mit allen linken Matrizen zu Null multiplizieren müsste, wenn alle β verschwänden.

**SN.** Für x≠0, η≠0 gilt A_x B_η≠0, auch nach jeder Körpererweiterung von F. Beweis: Für eine nichtnull rechte Matrix M sei S der Träger ihrer β-Auswertungen. Wähle eine innere Zeile P' mit P'M≠0. Die Formen α_t(xP') für t∈S spannen X*, denn sonst würde ein x≠0 das nichtnull Produkt x(P'M) zu Null machen. Ein maximaler Minor der Auswertungsmatrix als Polynom in P' (mit Koeffizienten in K) ist somit nicht identisch null. Er ist homogen und bleibt am generischen P₀ nach Dehomogenisierung nichtnull. Dies gilt für jeden Träger S, auch wenn M erst in einer Erweiterung von F gewählt wird. Die Einschränkung von x↦A_x auf S ist daher injektiv. Wende dies auf M=Σ_i v_i y_i^T an, das bei η≠0 nichtnull ist.

Wähle x₀ mit u=A_{x₀} koordinatenweise nichtnull (F unendlich, α_t≠0 impliziert generisch nichtnull lineare Form). Schreibe q_x=A_x/u, 𝒜=q_X, B={B_η:η∈U}, Ŵ=W diag(u), 𝒦=ker Ŵ, P=𝒜B. Damit

\[
1\in\mathcal A,\quad B\subset P\subset\mathcal K,\quad \dim B=b,\quad\dim\mathcal K=b+m+e.
\]

Setze F_x:U→P/B, η↦q_x B_η mod B, ρ=max_x rk F_x. Wähle x₁ maximalrangig und ergänze x₀,x₁ zu einer Basis x₀,…,x_d. F_i=F_{x_i}, l=dim(P/B), D_R=∩ker F_i, s=dim D_R, k=b−s. Auf U'=U/D_R seien f_i induziert, N=ker f₁, I=im f₁, δ=dim Σ_{i≥2} f_i(N), q=l−ρ≥0. (Das skalare q hier ist keine Feldordnung.) H ist die alternierende Augmentation: je Paar i<j wird ein Argument mittels (F_j,−F_i) in die Ausgabeblöcke (i,j) geschickt, alle Paare werden summiert. h=rk H. Ränge bleiben beim Quotientieren nach D_R gleich.

Da b≥d, existieren d unabhängige Koordinatenzeilen von B. Wähle x≠0, auf dem diese d linken Formen verschwinden. q_xB hat nach SN Dimension b, projiziert auf diesen Koordinaten zu Null, B projiziert surjektiv. Damit rk F_x≥d und

\[
\rho\ge d,\qquad k\le\rho+(d-1)\delta. \tag{1}
\]

Die zweite Aussage folgt aus der Injektivität von N→⊕_{i≥2}f_i(N), y↦(f_i y)_i, denn gemeinsamer Kern aller f_i ist Null und jedes Bild liegt in einem δ-Raum.

## 4. Stern und mehrzeilige Dualinklusion

### 4.1 Sternbudget

Für t lineare Abbildungen in denselben Zielraum, deren Bilder zusammen Dimension L besitzen, hat ihre alternierende Augmentation Rang ≥(t−1)L/2. Elementarer Beweis: Wähle eine Basis des Summenbildes aus Einzelbildvektoren und ordne jedem Basisvektor einen Index zu, aus dessen Bild er stammt. Für eine Ordnung der t Indizes wähle für jeden Basisvektor des Index i und jeden späteren Index j einen Paargenerator mit diesem Vektor (bis auf Vorzeichen) im j-ten Ausgabeblock und einem weiteren Vektor im i-ten Block. Die gewählten Vektoren sind linear unabhängig, wie die Betrachtung des jeweils letzten nichtleeren Ausgabeblocks und die Unabhängigkeit der Basis des Summenbildes zeigen. Mitteln der Anzahl über die Ordnungen liefert (t−1)L/2. Keine Division im Körper nötig.

In H hat der Stern (Paare (1,i)) Rang (d−1)ρ+δ: Projektion auf die letzten d−1 Blöcke liefert I^{d−1}; ihr Kern im Sternbild hat im ersten Block das Bild Σ_{i≥2}f_i(N). Modulo I auf diesen letzten Blöcken verschwindet der Stern. Die restliche Augmentation hat Summenbild q. Somit

\[
h\ge(d-1)\rho+\delta+\frac{d-2}{2}q. \tag{2}
\]

Bei d=3 lässt sich der letzte Summand durch t=rk(\bar f₂,\bar f₃) ersetzen, da die Restaugmentation nur ein Paar besitzt (gemeinsames Argument), Balken modulo I. Dann h≥2ρ+δ+t und q≤2t.

### 4.2 Multiplikationsbudget

Die Abbildung (P/B)^d→𝒜P/P, (c_i)↦Σ_i q_{x_i}\tilde c_i mod P, ist wohldefiniert (𝒜B⊂P) und surjektiv. Ihr Kern enthält im H, wegen Kommutativität. Deshalb dim(𝒜P/P)≤dl−h. Ferner erzeugt 𝒜⊗(𝒦/P) den Quotienten 𝒜𝒦/𝒜P, also

\[
\dim \mathcal A\mathcal K\le b+nl-h+n(m+e-l)=b+n(m+e)-h. \tag{3}
\]

### 4.3 Mehrschnitt-Dualinklusion (DS-a)

Sei D^∨=(𝒜𝒦)^⊥ im Koordinatenraum mit Standardpaarung, G=𝒜D^∨, j=dim G. Da 1∈𝒜, ist D^∨⊂G⊂𝒦^⊥. Mit (3) gilt

\[
j\ge\dim D^\vee\ge r-b-n(m+e)+h=m-de+h. \tag{4}
\]

Ŵ* identifiziert den Ausgabedualraum (X⊗Y)* mit 𝒦^⊥. Sei R=(Ŵ*)⁻¹G. Die Produktabbildung M:X⊗U→P sei M(x⊗η)=q_x B_η, ihr Zeilenraum (ker M)^⊥. Behauptung:

\[
 R^{\oplus a}\subseteq\operatorname{row}M\subseteq (X\otimes Y)^{*\oplus a}. \tag{5}
\]

Beweis: Für eine Relation ζ=Σ_ν x_ν⊗η_ν∈ker M schreibe ζ_i=Σ_ν x_ν⊗y_{ν i}. Definiere C_{i,v}=(α_t(v e_i^T)/u_t)_t, D_y=(β_t(v₀ y^T))_t. Aus den Brent-Gleichungen

\[
\widehat W(C_{i,v} B_\eta)=v\otimes y_i,\qquad \widehat W(q_vD_y)=v\otimes y.
\]

Für v mit überall nichtnull q_v liegen also κ_ν=C_{i,v}B_{η_ν}−q_vD_{y_{νi}} in 𝒦. Wegen Σ q_{x_ν}B_{η_ν}=0 folgt

\[
 \sum_\nu(q_{x_\nu}/q_v)\kappa_\nu=-\sum_\nu q_{x_\nu}D_{y_{\nu i}}\in\mathcal A\mathcal K/q_v,
\]

und Ŵ des rechten Ausdrucks ist −ζ_i. Da 𝒦⊂𝒜𝒦/q_v, gilt Ŵ⁻¹(π_i ker M)⊂𝒜𝒦/q_v. Orthogonalisieren liefert q_vD^∨⊂Ŵ*((π_i ker M)^⊥). Die v mit voll getragenem q_v spannen X (offene nichtleere Menge im unendlichen F). Also gilt diese Inklusion für G, für jedes i, und R annihiliert jede i-te Projektion von ker M. Das ist (5).

Definiere den Dualrest B_*=b+l−a j≥0 aus (5). (4) ergibt

\[
 a d e\ge a h-l. \tag{6}
\]

Damit ist Stapletons Master-Budget in dieser Normalform aus der Mehrschnitt-Inklusion hergeleitet.

### 4.4 Geometrisches Restbudget (allgemeine Multi-Segre-Version)

Wenn j≤n+m−2, hat der gemeinsame Nullort von R auf dem Segre-Raum P(X)×P(Y) nach algebraischem Abschluss eine nichtleere Komponente der Dimension mindestens n+m−2−j. Multipliziere diese mit P^{a−1}; ihre Bilder [x⊗(t₁ y,…,t_a y)] bilden eine projektive Teilvarietät der zerlegbaren Tensoren in P(X⊗U). Die Einbettung ist die dreifache Segre-Einbettung, also ist die Dimension mindestens n+m+a−3−j. Auf ihr verschwindet R^{⊕a}. Die B_* übrigen Gleichungen von row M dürfen darauf keinen gemeinsamen Nullpunkt haben, wegen SN. Der projektive Dimensionssatz liefert B_*≥n+m+a−2−j. Somit

\[
 j+B_*\ge m+d+a-1\qquad(j\le m+d-1). \tag{7}
\]

Dies ist eine notwendige Bedingung, keine generische Gleichheitsannahme. Umgekehrt bei j≥m+d folgt wegen B_*≥0 schon l≥ad. In (7) ist das algebraische Abschlussargument zulässig: SN gilt nach jeder Skalarerweiterung. Es wird nicht in einer algebraischen Erweiterung differenziert.

Aus (4) zugleich

\[
 j+B_*=am+l-(a-1)j\le m+l+(a-1)(de-h). \tag{8}
\]

Die Kombination (7)–(8) ist der für das allgemeine Problem entscheidende zusätzliche Preis. Für a=2 entspricht sie dem geometrischen Zweitschnittbudget in 443 II.

## 5. Zweikernbarriere für beliebige innere Dimension

Für η∈D_R existiert eindeutig E_η:X→U mit B_{E_η x}=q_x B_η=μ_η A_x, μ_η=B_η/u. E_ηx₀=η, und E_η ist für η≠0 nach SN injektiv. E ist linear in η.

### 5.1 Gewichtete Quadriken (charakteristikfrei)

Schreibe π_i:U→Y für die i-te Projektion. Differenziere die Koeffizienten der Rückkehridentität nach z_i. Für feste x,x' (zunächst aus der konstanten Basis) folgt nach Multiplikation mit A_{x'} und Anwendung von W:

\[
 W((\partial_i\mu_\eta)A_x A_{x'})=-x'\otimes\pi_i E_\eta x-x\otimes\pi_i E_\eta x'. \tag{9}
\]

Im Detail: ∂_i A_x=(α_t(xe_i^T))_t; bei B_{E_η x} ist die Ableitung B_{(∂_iE_η)x}−D_{π_iE_η x}, da ∂_i v_j=−δ_ij v₀. Der B-Term verschwindet nach Multiplikation mit A_{x'} und W. W(A_{x'}D_y)=x'⊗y, W((∂_iA_x)B_{E_η x'})=x⊗π_i E_η x'. Die Koeffizientengleichung gilt F-bilinear in x,x'.

Ist η≠0 und ein homogenes quadratisches Polynom Q auf X* im Kern der gewichteten Auswertung Q↦μ_η Q(A), so gilt auch (∂_i μ_η)Q(A)=0 koordinatenweise: entweder die Auswertung Q(A) verschwindet oder μ_η ist an dieser Koordinate das Nullelement von F. Dies ist keine Differentiation der Koeffizienten von Q. Schreibe Q=Σ_{j≤k} T_{jk}x_j x_k mit oberer Dreiecksmatrix T. (9) impliziert (T+T^T)(π_i E_η)^T=0 für jedes i. Wegen Injektivität von E_η ist die horizontale Verkettung dieser transponierten Matrizen surjektiv. Folglich T+T^T=0. In Char≠2 ist Q=0. In Char 2 bleibt nur eine Summe von Quadraten; ihre Auswertung ist additiv und skaliert quadratisch. Die aktiven linken Formen (μ_η,t≠0) spannen X*, weil die gewichtete lineare Auswertung injektiv ist. Deshalb verschwindet Q auf ganz X*, also Q=0 auch in Char 2. **Gewichtete Quadrikeninjektivität.**

### 5.2 Rückkehrbilder zweier Kernvektoren

Seien η,η' unabhängig in D_R. Angenommen E_η(X)∩E_η'(X) enthält zwei unabhängige Vektoren. Dann existieren unabhängige x₁,x₂ und unabhängige x₁',x₂' in X mit μ_η A_{x_j}=μ_{η'}A_{x_j'} (j=1,2). Kreuzmultiplizieren liefert μ_η(A_{x₁}A_{x₂'}−A_{x₂}A_{x₁'})=0. Nach gewichteter Quadrikeninjektivität gilt die formale Identität x₁x₂'−x₂x₁'=0 in der symmetrischen Algebra von X. Die beiden unabhängigen linearen Formen sind teilerfremd, somit x_j'=λx_j mit demselben λ≠0. Rückkehridentität und SN implizieren η=λη', Widerspruch. Daher Schnittdimension höchstens eins; die Summe der beiden Rückkehrbilder hat Dimension mindestens 2n−1.

Für s≥2 wähle s−2 unabhängige Koordinatenzeilen von B(D_R). Ihr gemeinsamer Kern entspricht einem zweidimensionalen D'⊂D_R. Alle Produkte 𝒜B(D') verschwinden auf diesen Koordinaten, die auf 𝒜B(D_R) wegen 1∈𝒜 frei projizierbar sind. Somit

\[
 \dim\mathcal A B(D_R)\ge s+2n-3.
\]

Da 𝒜B(D_R)⊂B, folgt

\[
 s\ge2\ \Longrightarrow\ k=b-s\ge2n-3=2d-1. \tag{10}
\]

Bei Gleichheit k=2d−1, s≥2 gilt 𝒜B(D_R)=B. Dann spannen die Rückkehrabbildungen G_i:D_R→U', η↦E_ηx_i mod D_R (1≤i≤d), gemeinsam U'. Denn E_η x₀=η und die Rückkehrbilder aller x,η erzeugen B vor dem Quotientieren. Kommutativität liefert

\[
 f_iG_j=f_jG_i. \tag{11}
\]

## 6. Ausschluss des allgemeinen Gleichheitsfalls

Angenommen r≤(n+p)m+n−2, also e≤d−1. Setze C=a(d−2)/2−1≥0. Aus (2),(6):

\[
 a d e\ge[a(d-1)-1]\rho+a\delta+Cq. \tag{12}
\]

Da ρ≥d, folgt e≥d−1−1/a. Weil e ganz und a≥2, gilt e=d−1.

Zunächst (d,a)≠(3,2). Dann a(d−1)−1>d. Schon ρ≥d+1 würde die Ungleichung (12) verletzen. Also ρ=d, und

\[
 a\delta+Cq\le d. \tag{13}
\]

Falls j≤m+d−1, liefern (2),(8)

\[
 j+B_*\le m+d+[1-(a-1)(d-2)/2]q-(a-1)\delta\le m+d,
\]

weil der q-Koeffizient in genau diesem allgemeinen Zweig nichtpositiv ist. Dies widerspricht (7) wegen a≥2. Also j≥m+d; damit l≥ad, d.h. q≥(a−1)d. (13) erzwingt C(a−1)≤1. Für ganze d≥3, a≥2 außerhalb (3,2) verbleiben genau (d,a)=(4,2) und (3,3). Beide erfüllen C(a−1)=1, sodass (13) nun δ=0, q=(a−1)d verlangt. Aus (1) folgt k=ρ=d. Da m≥4, ist s=am−d≥2 in beiden Fällen. (10) liefert k≥2d−1>d. Widerspruch.

Damit sind alle Formate außer n=4,p=3 behandelt. Die allgemeine Beweiskette benötigt die Zweikernbarriere nur für diese beiden Zahlenausnahmen.

## 7. Letzter Fall n=4,p=3

Jetzt d=3,a=2,e=2. (12) wird 3ρ+2δ≤12. Folglich entweder ρ=3,δ≤1 oder ρ=4,δ=0. (1) gibt k≤5. Wegen b=2m≥8 gilt s≥3, und (10) verlangt k≥5. Es bleibt genau

\[
 \rho=3,\quad\delta=1,\quad k=5,\qquad\mathcal A B(D_R)=B. \tag{14}
\]

Insbesondere spannen G₁,G₂,G₃ gemeinsam U' und (11) gilt.

### 7.1 Büschel-Normalform

Schreibe U'=U₀⊕N mit dim U₀=3, dim N=2; Ziel I⊕I' mit I≅U₀ mittels f₁. Für f=λ f₂+μ f₃ schreibe f in Blöcken [A_f B_f; C_f D_f]. Alle Linearkombinationen f₁+z f haben Rang ≤3 (auch über F(z), da die Minoren als Polynome über unendlichem F verschwinden). Der linke obere Block Id+z A_f ist formal invertierbar. Der Schur-Komplementausdruck muss verschwinden:

\[
 zD_f-z^2 C_f(1+zA_f)^{-1}B_f=0.
\]

Die ersten drei Koeffizienten geben D_f=0, C_fB_f=0, C_f A_fB_f=0. Kein Teilen durch 2 oder 3. Da δ=1, liegen im B₂ und im B₃ in derselben Geraden T⊂U₀. Auf N sind die beiden Abbildungen gemeinsam injektiv (gemeinsamer Kern aller f_i null). Weil dim N=2, sind ihre skalaren Zeilen unabhängig, und **jede nichtnull Kombination** B_f hat Bild T. Insbesondere C_i(T)=0.

Setze t=rk(C₂,C₃) der gemeinsamen gestapelten Abbildung von U₀. Es gilt t≤2 und q=dim(im C₂+im C₃)≤2t. Nach verstärktem Stern (2) gilt h≥7+t; Master (6) ergibt 2h≤12+l=15+q. Damit ceil(q/2)≤t≤floor((q+1)/2)=ceil(q/2). Insbesondere q≤4.

### 7.2 Geometrie schließt q≤2 aus

Ist j≥m+3, folgt l≥6, also q≥3. Andernfalls liefert (7) j+B_*≥m+4. Mit (8) und h≥7+t folgt j+B_*≤m+3+q+6−(7+t)=m+2+q−t≤m+2+q/2, also q≥4. Es bleiben q=3 oder q=4, jeweils t=2.

### 7.3 q=4

Beide C_i haben Rang zwei und disjunkte Bilder, gemeinsamer Kern auf U₀ ist T und stimmt mit beiden Einzelkernen überein. Setze M₀=T⊕N, Dimension drei. Aus (11) mit i=1 folgt modulo I, dass G₁(D_R)⊂M₀. Ferner gilt C₂G₃=C₃G₂, wobei C_i auf U' durch Null auf N fortgesetzt sind. Disjunkte Bilder erzwingen beide Null, also G₂(D_R),G₃(D_R)⊂M₀. Widerspruch dazu, dass die Rückkehrbilder gemeinsam U' (Dimension fünf) spannen.

### 7.4 q=3

Gemeinsamer Kern der C₂,C₃ auf U₀ ist wiederum T, da t=2 und T⊂ker C_i. Es gibt eine Kombination C_f vom Rang zwei: Andernfalls ist das Büschel ein Raum von Matrizen vom Rang höchstens eins. Zwei Rang-eins-Matrizen mit unabhängigen Bildvektoren und unabhängigen Zeilen haben eine Summe vom Rang zwei. Daher hat ein Rang-eins-Büschel entweder gemeinsame Bildgerade oder gemeinsame Zeile; ersteres widerspricht q=3, letzteres t=2. Die generische Kombination hat somit Rang zwei, Kern T. Aus dem dritten Schur-Koeffizienten C_f A_f B_f=0 und im B_f=T folgt A_f(T)⊂T auf einer nichtleeren offenen Menge von (λ,μ); diese lineare Bedingung gilt dann für alle (λ,μ). Somit A_i(T)⊂T.

Für M₀=T⊕N folgt f_i(M₀)⊂T⊂I für i=1,2,3 und f₁⁻¹(T)=M₀. Wieder liefert (11) modulo I zunächst G₁(D_R)⊂M₀; dann f₁G_i=f_iG₁⊂T, also G_i(D_R)⊂M₀ für alle i. Widerspruch zum gemeinsamen Spann U'.

Alle Fälle ausgeschlossen. **Ende des Beweisentwurfs von (S+1).**

## 8. Beispiele und Reichweite

| Format | Stapleton | (S+1) |
|---|---:|---:|
| 435 | 37 | 38 |
| 436 | 44 | 45 |
| 535 | 43 | 44 |
| 536 | 51 | 52 |
| 636 | 58 | 59 |
| 454 (Permutation 445) | 42 | 43 |
| 565 (Permutation 556) | 63 | 64 |
| 443 (Permutation 434) | 30 | 31 (Peng–Wu: 32, also keine Verbesserung) |

In der NMN-Familie bedeutet m≥n≥4, dass die Orientierung ⟨n,n,m⟩ zulässig ist. Der Satz behauptet weder die optimale Untergrenze für alle Orientierungen noch alle Charakteristiken dieselben exakten Ränge. Bei sehr großen quadratischen Formaten ist er nicht konkurrenzfähig gegen die bekannten stärkeren Schranken.

## 9. Separater Seitengewinn: endliche Körper und allgemeine Steigung

**Beweisentwurf, nicht unabhängig gegengelesen.** Sei K=F_Q, n≥4,p≥3. Existieren L≥2 nichtnull Richtungen x_j (in F^n), deren Diagonaloperatoren T_j=diag(q_{x_j}) ein verschwindendes Gesamtprodukt haben, so gilt b≤(L−1)ρ. Denn T_j ist auf B injektiv (SN); die Rückkehrbedingung T_j v∈B schränkt einen Teilraum von B jeweils um höchstens ρ ein, da der Rang von F_{x_j}≤ρ ist. Nach L−1 Schritten bleiben mindestens b−(L−1)ρ Dimensionen in B, auf denen das bisherige Produkt injektiv ist. Der letzte Operator ist auf B injektiv. Da das Gesamtprodukt null ist, muss der verbleibende Raum null sein. Dieses Argument benutzt keine Invertierbarkeit auf dem gesamten Koordinatenraum.

Wenn n≥p+1, genügen alle konstanten projektiven Richtungen eines festen (p+1)-dimensionalen Unterraums von F_Q^n: Für jeden Summanden hat die lineare Abbildung x↦α_t(xP) in die p-dimensionalen Koeffizienten der inneren Zeile P auf diesem Unterraum einen nichtnull Kern. Somit L=(Q^{p+1}−1)/(Q−1) und das Gesamtprodukt ist null.

Für n≤p kann man die rationalen Richtungen aus der 33m-Produktmethode verallgemeinern: die ersten beiden Koordinaten der linken Form sind affine-lineare Polynome c₁,c₂ in z₁,…,z_{p−1} mit F_Q-Koeffizienten. Für alle nichtnull Paare (c₁,c₂) dieses p-dimensionalen Polynomraums nimm (c₂,−c₁,0,…,0); Nullpaare werden von jeder solchen Richtung getroffen. Es reichen L=Q^{2p}−1 Richtungen (mit eventuellen Wiederholungen, eine feinere projektive Zählung ist möglich). Dies ist nur eine obere Schranke der nötigen Anzahl.

Aus (12) ohne den Gleichheitsfall e=d−1 folgt dann, falls b≥d,

\[
 e\ge \frac{a(d-1)-1}{ad}\rho\ge \frac{a(d-1)-1}{d(L-1)}m. \tag{F+}
\]

Insbesondere für n=4,p=3 über F₂ ist L=15 und (F+) ergibt R_F₂(⟨4,3,m⟩)≥ceil((7+1/14)m) für 2m≥3. Diese Steigung ist stärker als die additive Aussage (S+1) für m≥43. Sie ist nicht körperuniform und keine Aussage über F̄₂; eine Zerlegung über einer Erweiterung kann andere Koeffizienten benutzen. Nazarovs allgemeine endliche-Körper-Arbeit wurde nicht im Volltext geprüft; ein Neuheitsanspruch wäre verfrüht. Der Seitengewinn ist nicht Teil des Beweises von (S+1).

## 10. Prüfpflichten, Entscheidung und Abbruch

1. Unabhängige Gegenlesung der starken Normalisierung nach Erweiterung, des Sternbudgets, insbesondere der Mittelung, und der Mehrschnitt-Inklusion (5). Letztere benötigt die gemischten Brent-Identitäten für sämtliche inneren Richtungen, nicht bloß eine Dimensionsungleichung.
2. Prüfung der geometrischen Dimensionsaussage (7), der exakten Kodimension B_* und der beiden Zweige nach j; keine generische Gleichheitsannahme.
3. Prüfung der Ableitung (9) für mehrere innere Richtungen einschließlich Char 2, und der gewichteten Zweikernbarriere (10). Die Ableitungen bleiben im rein transzendenten Funktionenkörper.
4. Prüfung der ganzzahligen Reduktion und des speziellen Büschels (14), insbesondere dritter Schur-Koeffizient und Invarianz der Geraden T bei q=3. Die arithmetischen Teilschritte sind separat nachgerechnet; dies ersetzt keine Prüfung des Beweises.
5. Vor Neuheitsbehauptungen erneute gezielte Literaturwache für (S+1), nicht bloß ein Vergleich mit Stapleton. Für (F+) zusätzlich Nazarov. Keine Aussage, dass ein Nichtfund die weltweite Neuheit beweist.
6. Keine Repo-Änderung, keine Lean-Ausführung, keine vollständige externe Beweisprüfung, keine menschliche Begutachtung. Keine Behauptung eines neuen 443-Rangs. 

**Empfohlene Reihenfolge:** (S+1) unabhängig prüfen; danach versuchen, die Master- und Geometrie-Budgets für e=d (die nächste Länge) zu verschärfen. Parallel als langfristige Forschungsfrage den nichtstabilen Mehrschnitt-Dualraum bei 33m bearbeiten. 443=33 erst wieder gezielt angehen, wenn die Konduktorbedingungen von Peng–Wu und unsere Dualräume bei Länge 32 in einem gemeinsamen Modell abgeglichen sind. Abbruch dieses Angriffs mit dem vollständigen Beweisentwurf für (S+1), nicht mit einer Behauptung des exakten Rangs oder einer ungeprüften Verallgemeinerung auf n=3.
