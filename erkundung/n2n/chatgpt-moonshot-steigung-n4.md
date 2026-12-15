Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot: Steigung über 6 für ⟨4,2,m⟩

## 0. Ergebnis zuerst

**offen — KEINE UNBEDINGTE NEUE STEIGUNGSAUSSAGE.** Es ist mir nicht gelungen, für jeden Körper eine Konstante ε > 0 mit R_K(⟨4,2,m⟩) ≥ (6+ε)m herzuleiten. Auch ein unbedingter, mit m wachsender Aufpreis in allen Profilen ist hier nicht bewiesen. Drei Ansätze; danach Abbruch. Die folgenden Resultate sind neue Beweisvorschläge, nicht unabhängig gegengelesen.

**hergeleitet — BEDINGTE STEIGUNGSAUSSAGE, über jedem Körper.** Für eine echte Zerlegung der Länge r=6m+e, m≥4, seien Ψ_z(x⊗y)=a_z(x)⊙b_z(y) der unnormierte Produktcode und ℒ_z=ker Ψ_z. Für zwei unabhängige generische Schnitte z,w setze

\[
 b_{\rm mov}=\operatorname{rk}(\Psi_w|_{\mathcal L_z}).
\]

Dann gilt, ohne Veronese-Annahme,

\[
 \boxed{2m\le 67e+72b_{\rm mov}.}\tag{ZW}
\]

Insbesondere hat jede Zerlegung, für die der Dualraum H^∨ oder D^∨ aus (DS) unter A stabil ist, die Länge

\[
 \boxed{r\ge(6+2/283)m.}\tag{STAB}
\]

Ist Δ=0 (insbesondere bei υ=0), so sogar r≥(6+2/67)m. Das sind Aussagen über diese Klassen von Zerlegungen, **keine** unteren Rangsteigungen ohne Zusatzvoraussetzung. Für die Bedingung b_mov≤Ce erhält man allgemein r≥(6+2/(67+72C))m. Bei e=o(m) muss umgekehrt b_mov≥m/36−o(m) gelten, obwohl Δ≤3e=o(m). Die gesuchte Verallgemeinerung von (ZS) ist damit ein quantitativ formulierter Engpass. In §2 wird (ZW) bewiesen.

**hergeleitet — BEDINGTER WACHSENDER AUFPREIS, jetzt charakteristikfrei.** Der höhere Abschluss (AS) aus Fable §3.3 lässt sich in kleiner positiver Charakteristik durch Abstieg auf die p-te Wurzel einer Relation reparieren (§4.1). Für δ=0 folgt daher über jedem Körper, mit J₀=min{J≥0 : C(4+J,3)>m},

\[
 \boxed{e\ge\frac{2m}{18J_0+7}=\Omega(m^{2/3}).}\tag{K1}
\]

Wenn zwei Richtungen gemeinsam D ausschneiden, ergibt sich entsprechend e≥2m/(18J₀(J₀+1)+13)=Ω(m^(1/3)). Auch diese Aussagen sind bedingt. Der allgemeine Dreirichtungszweig bleibt offen.

**hergeleitet — MODELLGRENZE.** Ein explizites Auswertungsmodell (§4.3) erfüllt die erste Familie einschließlich höherem Abschluss, die beiden gemischten Brent-Identitäten an einem Schnitt, (N), (DS), (SB), die Koszul-Budgets und die Unabhängigkeit der ursprünglichen Produktformen, bei m=C(d+3,3) und e=2C(d+3,2)=O(m^(2/3)). Es lässt sich als Paar linearer Pencils mit den richtigen Ableitungen an diesem Schnitt realisieren, verletzt jedoch nachweislich die vierte Brent-Gleichung. Daher ist es **kein** Verfahren, kein Gegenbeispiel zur Steigungsvermutung und kein Modell sämtlicher globalen Pencils-Bedingungen. Es zeigt präzise, weshalb die lokale Dualspaltbilanz einschließlich beider gemischten Gleichungen noch keine lineare Steigung erzwingt. Die beiden stabilen Voraussetzungen von (ZS) liegen im Modell nicht vor.

## 1. Lesestand, Notation und Eingänge

**übernommen (Quelle: GitHub main).** Fixierter Commit: [`b5822b51f967494abaf262a3237b5a22a1f979aa`](https://github.com/Justus42/matmul-rank-n2m/commit/b5822b51f967494abaf262a3237b5a22a1f979aa), Merge PR #1226 (Opus-Gegenlesung DS). Gelesen am 15.12.2026. Nur lesender Zugriff.

**übernommen (Quelle: Repo, jeweils am fixierten Commit).** Eingänge:

- [chatgpt-moonshot-4210.md](https://github.com/Justus42/matmul-rank-n2m/blob/b5822b51f967494abaf262a3237b5a22a1f979aa/erkundung/n2n/chatgpt-moonshot-4210.md), insbesondere §§2–4: (KW), (AK), (N), (DS), (SB), (ZS); die weiteren Folgerungen nach §4.3 und (ZS2) sind dort noch nicht vollständig gegengelesen.
- [opus-gegenlesung-ds.md](https://github.com/Justus42/matmul-rank-n2m/blob/b5822b51f967494abaf262a3237b5a22a1f979aa/erkundung/n2n/opus-gegenlesung-ds.md), §§0–3,5: Urteil trägt, für jede Länge 6m+e. Die nichtstabile Ausnahmefaser und die weiteren Folgerungen sind nicht Gegenstand dieses Urteils.
- [fable-grundfragen.md](https://github.com/Justus42/matmul-rank-n2m/blob/b5822b51f967494abaf262a3237b5a22a1f979aa/erkundung/fable-grundfragen.md), §§2,3,5: insbesondere (B3a–c), (AS)/(R_k), (B6–7), Modell §3.6 und (B9a–b).
- [chatgpt-produktvariante.md](https://github.com/Justus42/matmul-rank-n2m/blob/b5822b51f967494abaf262a3237b5a22a1f979aa/erkundung/n2n/chatgpt-produktvariante.md), §§1–3, insbesondere (11)–(17), κ≤τ und die endliche Körper-Schranke (19). Keine neue Literaturrecherche; die hier verwendeten Yang-Abschätzungen werden aus diesen Repo-Eingängen übernommen.

**übernommen (Quelle: Moonshot §3 und Gegenlesung §1).** Nach einer nötigenfalls rein transzendenten Konstantenkörpererweiterung sei k unendlich, F=k(z), X=F⁴, Y=Fᵐ. Diese Erweiterung ist für den Nachweis einer notwendigen Bedingung zulässig: Jede Zerlegung über K bleibt eine über F. In konstanten Koordinaten seien a_z=a_0+z a_1, b_z=b_0+z b_1 die ursprünglichen linearen Pencils (b_1 enthält das Vorzeichen der orthogonalen inneren Richtung). W:Fʳ→X⊗Y ist konstant, und für sämtliche x,y gilt

\[
 W(a_z(x)b_z(y))=0,\quad W(a_1(x)b_z(y))=x\otimes y,
 \quad W(a_z(x)b_1(y))=-x\otimes y,\quad W(a_1(x)b_1(y))=0.
 \tag{B4}
\]

Alle Koordinatenprodukte sind komponentenweise. Wähle eine konstante Richtung x₀ mit u=a_z(x₀) überall nichtnull; auf jeder bewegten linken Zeile soll u Grad eins haben. Das sind endlich viele nichttriviale offene Bedingungen über k. Wir betrachten eine minimale oder jedenfalls von Nullfaktoren bereinigte Zerlegung. Setze q_x=a_z(x)/u, c_x=a_1(x)/u, d_y=b_1(y), A=q_X, B=b_z(Y), K₀=ker W, K̂=u⁻¹K₀=ker Ŵ für Ŵ=W diag(u), P=AB. Normiert ist M_z=Ψ_z/u und hat denselben Kern wie Ψ_z.

**übernommen (Quelle: Fable §2.1, Produktvariante §§2.1–2.5).** D=∩_x ker F_x, F_x(y)=q_x b_z(y) mod B, s=dim D, ρ=max rk F_x, l=dim(P/B), h=Koszulrang, κ=m−s−ρ, δ=Stern-Kernbilddimension, τ=3ρ−l, λ=m+e−l, υ=3e+l−h. Schreibe E_x:D→Y für die eindeutige Rückkehr q_x b_z(y)=b_z(E_x y), G_x=E_x mod D. Die folgenden Ungleichungen werden verwendet:

\[
 \begin{gathered}
 \tau+2\delta\le6e,\quad 0\le\kappa\le\min(2\delta,\tau),\quad
 \operatorname{rk}G_x\le\tau+\kappa,\quad \tau+\kappa\le6e,\\
 3s=2m+\lambda-e-\tau-3\kappa=3m-l-\tau-3\kappa,\\
 2m\le e+\tau+3\kappa+3s\le 13e+3s.\tag{BUD}
 \end{gathered}
\]

**übernommen (Quelle: Moonshot §3, Opus §2).** D^∨=(AK̂)^⊥, H^∨=row(M_z Ŵ), Δ=dim H^∨−dim D^∨. Es gilt

\[
 D^\vee\subset AD^\vee\subset H^\vee,\quad
 \dim H^\vee=m+l,\quad
 0\le\Delta\le\upsilon=\Delta+\eta_1+\eta_2\le3e.
 \tag{DS/SB/N}
\]

Hier η₁=3l−h−dim(AP/P), η₂=4λ−dim(AK̂/AP), beide nichtnegativ. Die letzte Schranke folgt aus h−l≥τ/2+δ≥0. Bei Stabilität eines der beiden Dualräume gilt nach (ZS) b_mov≤Δ, bei Stabilität von H^∨ sogar b_mov=0. Die vierte Gleichung ist für (DS)/(SB)/(ZS) noch nicht benutzt worden.

## 2. Ansatz 1 — Zweitschnitt und ein großer konstanter Rückkehrkern

### 2.1 Von geringer Bewegung zu konstanten Relationen

**hergeleitet.** Schreibe Ψ_z=Ψ⁽⁰⁾+zΨ⁽¹⁾+z²Ψ⁽²⁾ mit konstanten Matrizen. Definiere den konstanten Raum

\[
 \mathcal L_* = \ker\Psi^{(0)}\cap\ker\Psi^{(1)}\cap\ker\Psi^{(2)}\subset k^4\otimes k^m.
\]

Alle im Folgenden verwendeten konstanten Räume werden bei Bedarf auf F erweitert. Über k(z,w,v), mit z,w,v unabhängig, ist ℒ_* genau ℒ_z∩ℒ_w∩ℒ_v: die Vandermonde-Matrix der drei verschiedenen Schnitte ist invertierbar, auch in Charakteristik zwei. Daher

\[
 \operatorname{codim}_{\mathcal L_z}\mathcal L_*\le2b_{\rm mov}.\tag{20}
\]

Hier sind die Ränge von Ψ_w auf ℒ_z und von Ψ_v auf ℒ_z gleich, durch Umbenennung der unabhängigen Transzendenten. Die Kodimension links ändert sich bei der Körpererweiterung nicht. Keine Differentialannahme, insbesondere kein Problem mit inseparabler Bewegung.

**hergeleitet.** Ergänze x₀ zu einer konstanten Basis x₀,x₁,x₂,x₃. Die Basis braucht nicht die Maximalrangbasis für ρ zu sein, da G_x für jede Richtung durch (BUD) beschränkt ist. Für y∈D gilt

\[
 \ell_i(y)=x_i\otimes y-x_0\otimes E_{x_i}y\in\mathcal L_z.
\]

Definiere D_* durch die Forderung, dass alle drei ℓ_i(y) in ℒ_* liegen. Der Raum ist über k definiert: äquivalent existieren y_i mit x_i⊗y−x₀⊗y_i∈ℒ_*; das ist ein konstantes lineares Gleichungssystem. Die y_i sind eindeutig, weil b_z injektiv und a_z(x₀) voll getragen ist. Auf D_* sind also auch die E_{x_i} über k definiert. Aus (20) folgt, mit c=s−dim D_*,

\[
 0\le c\le6b_{\rm mov}.\tag{21}
\]

### 2.2 Der konstante Kern hat keine innere Rückkehr

**hergeleitet. Lemma.** Sei D_* wie oben und D_{*,1}={y∈D_* : E_x y∈D_* für alle x∈X}. Dann D_{*,1}=0.

Beweis. Es genügt, konstante y im über k definierten Raum zu betrachten. Für jedes konstante y∈D_* und jedes konstante x ist

\[
 u_t(z)b_t(z)(E_x y)=a_t(z)(x)b_t(z)(y).
\]

Ist die linke Zeile t bewegt, sind ihre zwei konstanten Koeffizientenformen unabhängig. Daher gibt es ein konstantes x, für das a_t(z)(x) und u_t(z) teilerfremd sind. Beide b-Ausdrücke sind Polynome in z vom Grad höchstens eins, weil y und E_x y konstant sind. Es folgt u_t | b_t(z)(y). Wegen deg u_t=1 ist b_t(z)(y)=γ_t(y)u_t(z) mit γ_t(y)∈k. Dies gilt für jedes konstante y∈D_*.

Ist nun y∈D_{*,1}, so liegt auch E_x y∈D_*. Somit γ_t(E_x y)u_t=γ_t(y)a_t(z)(x). Wähle wieder das teilerfremde x. Dann γ_t(y)=0 und b_t(z)(y)=0 auf jeder bewegten linken Zeile. Auf den statischen Zeilen ist c_x−q_x c_{x₀}=0, weil dort a_t(z)(x)=u_t(z)p_t(x) mit konstantem p_t. Insgesamt gilt koordinatenweise

\[
 (c_x-q_xc_{x_0})b_z(y)=0.
\]

Ŵ anwenden und die Rückkehridentität benutzen ergibt x⊗y−x₀⊗E_x y=0 nach der ersten gemischten Brent-Gleichung. Für ein x unabhängig von x₀ folgt y=0. Damit ist der konstante Raum null, und ebenso seine Körpererweiterung. □

**hergeleitet.** Das Lemma benutzt die tatsächliche lineare Abhängigkeit beider Pencils vom Schnitt und die gemischte Gleichung, aber nicht die vierte Gleichung. Es gilt auch für allgemeines festes n≥2. Es ergänzt die Teilbarkeitsbeobachtung in Moonshot §4.3 um den entscheidenden Widerspruch bei innerer Rückkehr. Es gilt nicht für ein statisches Auswertungsmodell, in dem c_x,d_y bloß unabhängig vorgegebene Hilfsfamilien sind.

### 2.3 Quantitative Folgerung

**hergeleitet.** Für jedes i hat E_{x_i}:D_*→Y/D_* Rang höchstens rk G_{x_i}+c≤τ+κ+c, da Y/D_*→Y/D Kern D/D_* der Dimension c hat. Der Schnitt der drei Kerne hat damit Dimension mindestens s−c−3(τ+κ+c). Nach dem Lemma ist dieser Schnitt null. Also

\[
 \boxed{s\le3(\tau+\kappa)+4c\le3(\tau+\kappa)+24b_{\rm mov}.}\tag{22}
\]

Setze dies in (BUD) ein:

\[
 \begin{aligned}
 2m &\le e+\tau+3\kappa+3s\\
 &\le e+10\tau+12\kappa+72b_{\rm mov}\\
 &\le e+11(\tau+\kappa)+72b_{\rm mov}\\
 &\le67e+72b_{\rm mov}.
 \end{aligned}
\]

Im vorletzten Schritt wird κ≤τ verwendet. Damit (ZW). Mit (ZS) und Δ≤3e folgt (STAB), und bei b_mov=0 die stärkere Konstante 2/67. Insbesondere kann eine Folge mit e=o(m) nicht in einem der stabilen Dualfälle liegen. Der Schlupf υ darf dabei positiv sein; die Stabilitätsvoraussetzung ist die aus (ZS), nicht υ=0.

**hergeleitet.** Für n≥5 gilt dieselbe Argumentation mit n−1 Richtungen. Aus (20) erhält man c≤2(n−1)b_mov; da rk G_x≤m−s, folgt s≤(n−1)(m−s)+n c. Mit dem übernommenen Sternbudget m−s≤(n−1)ρ≤(n−1)²e/(n−3) liefert dies für r=(n+2)m+e

\[
 \boxed{m\le\frac{n(n-1)^2}{n-3}e+2n(n-1)b_{\rm mov}.}\tag{23}
\]

Das ist auch dort eine bedingte Steigungsroute; eine obere Schranke für b_mov fehlt ebenso. Für diese Verallgemeinerung wurde (DS) nicht für n≥5 vorausgesetzt oder als geprüft behauptet.

**offen — Abbruchpunkt Ansatz 1.** Für nichtstabile D^∨ und H^∨, selbst bei Δ=o(m), liefert die gegengelesene (ZS) keine Schranke b_mov=O(e). (ZS2) der Vorarbeit ist nicht gegengelesen und gibt selbst in seiner Ausnahmefaser nur die Schranke 2m−rk M_C*. Diese kann proportional zu m sein. Genau die fehlende Abschätzung b_mov≤Ce (oder auch b_mov=o(m) entlang jeder Folge e=o(m)) würde nach (ZW) die gesuchte Steigung liefern. Aus dem Zweitschnitt-Rang allein wird hier keine unbegründete Stabilität gefolgert.

## 3. Ansatz 2 — Vierte Brent-Gleichung auf dem unnormierten Dualpencil

### 3.1 Zwei Dualkerne sind disjunkt

**hergeleitet.** Definiere den unnormierten Dualkern

\[
 V_z=(a_z(X)K_0)^\perp
 =\{v\in F^r:a_z(x)v\in\operatorname{row}W\ \forall x\}.
\]

Aus AK̂=u⁻²a_z(X)K₀ folgt D^∨_z=u²V_z, insbesondere dim V_z=m+l−Δ. Hier ist K₀ konstant, und alle Räume werden bei mehreren Schnitten auf den gemeinsamen Körper erweitert. Das V_z ist der Kern eines linearen Matrixpencils, auch wenn D^∨_z in der normierten Fassung nicht linear von z abhängt.

**hergeleitet. Lemma.** Für unabhängige z,w gilt V_z∩V_w=0.

Beweis. Für v im Schnitt liegen v a_z(x) und v a_w(x) in row W, damit wegen w−z≠0 auch v a_1(x). Schreibe v a_1(x)=φ_x W und v a_z(x')=θ_{x'}W mit Ausgabefunktionalen φ_x,θ_{x'}. Durch die dritte und die vierte Gleichung von (B4), sowie Kommutativität,

\[
 \phi_x(x'\otimes y)=-\langle v a_1(x),a_z(x')b_1(y)\rangle
 =-\theta_{x'}W(a_1(x)b_1(y))=0.
\]

Also v a_1(x)=0 für alle x. Nun ist

\[
 \theta_{x'}(x\otimes y)=\langle v a_z(x'),a_1(x)b_z(y)\rangle=0
\]

nach der anderen gemischten Gleichung. Damit v a_z(x')=0 für alle x', insbesondere v u=0. Da u voll getragen ist, folgt v=0. □

**hergeleitet.** Hier geht die vierte Gleichung wesentlich ein. Im Gegensatz zu (ZS) betrifft diese Disjunktheit die Räume V_z im Koordinatenraum, nicht die Produktsyzygien ℒ_z im Tensorraum. Man darf aus ihr weder Disjunktheit von ℒ_z, noch Konstanz oder geringe Bewegung von ℒ_z folgern.

### 3.2 Ein konstanter Raum aus den linken Minoren

**hergeleitet.** Setze

\[
 \omega(x,x')=a_0(x)a_1(x')-a_0(x')a_1(x),\qquad
 C=\operatorname{span}_k\{\omega(x,x')b_j(y):x,x',y\text{ konstant},\ j=0,1\}.
\]

Dann V_z⊂C^⊥ für jeden generischen Schnitt. Beweis: Für v∈V_z definiere φ_x W=v a_z(x). Die dritte Brent-Gleichung gibt

\[
 \phi_x(x'\otimes y)=-\langle v,a_z(x)a_z(x')b_1(y)\rangle,
\]

also Symmetrie in x,x'. Die zweite Gleichung liefert zugleich φ_x(x'⊗y)=⟨v,a_z(x)a_1(x')b_z(y)⟩. Subtraktion der vertauschten Gleichung zeigt v⊥ω(x,x')b_z(y). Aus der vierten Gleichung, angewandt unter φ_x und φ_{x'}, folgt ebenso v⊥ω(x,x')b_1(y). Wegen b_z=b₀+zb₁ folgt die Behauptung. Das Argument ist auch in Charakteristik zwei gültig.

**hergeleitet.** Das ergibt eine neue globale Dimensionsbedingung

\[
 \boxed{2(m+l-\Delta)+\dim C\le6m+e.}\tag{24}
\]

Begründung: V_z und V_w sind disjunkt, liegen beide in der Erweiterung desselben C^⊥ und haben dieselbe Dimension. Es ist nicht bewiesen, dass drei Schnitte eine direkte Summe bilden.

### 3.3 Rückkehrunterraum in C und genauer Verlust

**hergeleitet.** Es gilt dim C≥3s. Denn für y∈D und i=1,2,3 liegen ω(x₀,x_i)b_z(y) in C_F. Nach komponentenweiser Division durch u und Anwendung von W ergeben sich die Vektoren

\[
 x_i\otimes y-x_0\otimes E_{x_i}y.
\]

Die Summenabbildung von D³ in den Ausgaberaum mit diesen drei Beiträgen ist injektiv: Projektion modulo Fx₀ im linken Faktor liest die drei y unabhängig ab. Daher hat bereits der Spann der angegebenen Koordinatenvektoren Dimension 3s.

**hergeleitet.** Die Einsetzung in (24) liefert nur

\[
 2(m+l-\Delta)+3s\le6m+e
 \quad\Longrightarrow\quad l\le m+e+\tau+3\kappa+2\Delta.
\]

Das ist schwächer als l≤m+e und kein neuer Profilfilter. Präziser: Definiere ζ_C=dim C−3s≥0. Dann

\[
 \zeta_C\le \lambda+\tau+3\kappa+2\Delta.\tag{25}
\]

Diese zusätzliche Bedingung ist charakteristikfrei, nutzt die vierte Gleichung und kann bei kleinen λ und e relevant sein. Ohne ein unteres Wachstum für ζ_C oder ein oberes Budget für λ ergibt sich daraus noch keine Steigung. Beispielsweise würde dim C≥6s allein genügen: Dann 2(m+l−Δ)+6s≤6m+e impliziert 2m≤e+2Δ+2τ+6κ≤31e, unter Verwendung von Δ≤3e und τ+3κ≤12e. Die Voraussetzung dim C≥6s ist jedoch nicht hergeleitet.

**offen — Abbruchpunkt Ansatz 2.** Der Rangverlust zwischen der ersten nachgewiesenen 3s-dimensionalen Familie in C und einem zweiten Schnitt dieser Familie ist nicht kontrolliert. V_z∩V_w=0 löst dieses Problem nicht; es handelt sich um andere Räume. Ich kann weder ζ_C≥c m mit ausreichend großem c relativ zu λ, noch die hinreichende Schranke dim C≥6s, noch b_mov≤Ce aus (24) herleiten. Insbesondere ersetzt eine Disjunktheit zweier Dualpencilkerne nicht die fehlende Kontrolle des Produktsyzygienpencils. Keine Behauptung, dass die vierte Gleichung grundsätzlich nicht ausreicht.

## 4. Ansatz 3 — Höherer Abschluss, Schichten und ein lokales Modell mit DS

### 4.1 Reparatur des höheren Abschlusses in jeder Charakteristik

**übernommen (Quelle: Fable §3.3, (R_k)).** D₀=D, D_{j+1}={y∈D_j:E_x y∈D_j für alle x}. Für y∈D_{k−1} (hier k ist ein Gradindex, nicht der Konstantenkörper) gibt es die Rückkehrabbildung ε_k:Sym^k X→Y, mit

\[
 b_z(\varepsilon_k(p))=\nu p(a_z),\qquad \nu=b_z(y)/u^k.
\]

Für k=0 setze ε₀(1)=y; in diesem Fall genügt y∈Y. Fables Ableitungsidentität lautet, für c∈Sym^{k+1}X,

\[
 W(\nu' c(a_z))=-\sum_{i=0}^3 x_i\otimes\varepsilon_k(\partial_i c).\tag{R_k}
\]

Hier x_i ist eine konstante Basis, ∂_i die formale partielle Ableitung in den zugehörigen Polynomvariablen und ν' die Ableitung nach z. Die Punkte auf a_z und b_z betreffen nur die Koeffizienten der Pencils. Zur Kontrolle: Für p vom Grad k mit konstanten Koeffizienten leite b_z(ε_k(p))=ν p(a_z) nach z ab, multipliziere mit a_z(x) und wende W an. Links bleibt −x⊗ε_k(p), denn W(a_z(x)b_z((ε_k(p))'))=0. Rechts erscheinen W(ν' (xp)(a_z)) und Σ_i x_i⊗ε_k(x∂_i p). Summiere über c=Σ_i x_i p_i und nutze die Produktregel. Beide Seiten der so gewonnenen Identität sind F-linear in c. Damit gilt (R_k) in jeder Charakteristik, ohne Division durch k+1.

**hergeleitet. Satz (AS ohne Charakteristikausnahme).** Für 0≠y∈D_{k−1} ist c↦b_z(y)c(a_z) auf Sym^{k+1}X injektiv; für k=0 genügt 0≠y∈Y. Insbesondere, wenn y∈D_k, ist ε_{k+1} injektiv.

Beweis durch Induktion über k, wobei bei einem festen y aus einer tieferen Schicht sämtliche Aussagen niedrigeren Grades ebenfalls zur Verfügung stehen. Für k=0 folgt die Aussage direkt aus W(a_z(x)b₁(y))=−x⊗y: Ist a_z(x)b_z(y)=0 und y≠0, so folgt aus (R₀) x⊗y=0. Alternativ ist das (SN). Die Anwendung von (R₀) ist wie folgt zu verstehen: ν=b_z(y), ν'=b₁(y)+b_z(y'), und der zweite Beitrag verschwindet unter W mit a_z(x). Ist c(a_z)ν=0, dann verschwindet auch c(a_z)ν' koordinatenweise (entweder ν_t=0 als rationale Funktion, also ν'_t=0, oder c(a_z)_t=0).

Im Induktionsschritt sei ν c(a_z)=0. Wie eben ist ν' c(a_z)=0. Aus (R_k) und der Injektivität von ε_k (aus der Aussage für den Grad k) folgt ∂_i c=0 für alle i. In Charakteristik null ist c=0. In Charakteristik p>0 sind alle Exponenten jedes Monoms mit nichtnull Koeffizient durch p teilbar. Wenn c≠0, ist also p ein Teiler von k+1 und über einer algebraischen Erweiterung F' von F gilt c=g^p für ein nichtnull homogenes g vom Grad (k+1)/p≤k. Auf dem Träger von b_z(y) verschwindet g(a_z), denn dort verschwindet g(a_z)^p. Dies widerspricht der Injektivität der Auswertungsabbildung für diesen niedrigeren Grad, die als Injektivität einer F-linearen Matrix unter beliebiger Körpererweiterung F'/F erhalten bleibt. Es wird keine Ableitung auf F' benötigt und insbesondere keine Fortsetzung einer Derivation auf eine inseparable Erweiterung angenommen. Widerspruch. Damit c=0. Ist y∈D_k, so liefert b_z(ε_{k+1}(c))=b_z(y)c(a_z)/u^{k+1} sofort die Injektivität von ε_{k+1}. □

**hergeleitet.** Folglich gilt für jeden Körper und jedes j≥0:

\[
 D_j\ne0\quad\Longrightarrow\quad {4+j\choose3}\le m.
 \tag{26}
\]

Dies schließt die Charakteristiklücke im entsprechenden Argument von Fable, vorbehaltlich Gegenlesung insbesondere von (R_k). Der entscheidende Zusatz ist der Abstieg auf eine Relation kleineren Grades über einer algebraischen Erweiterung; er ist kein Hasse-Ableitungstrick auf einer inseparablen Erweiterung.

### 4.2 Was der höhere Abschluss tatsächlich für den Aufpreis leistet

**übernommen (Quelle: Fable §§3.4–3.5).** Wenn eine Richtung x den gemeinsamen Kern ausschneidet, ker F_x=D, dann gilt für alle j≥0: y∈D_j und E_x y∈D_j implizieren y∈D_{j+1}. Für j=0 folgt das aus F_x E_v y=F_v E_x y. Für größere j wendet man die Induktionsannahme auf E_v y∈D_{j−1} an und benutzt E_x E_v y=E_v E_x y, soweit die Rückkehren definiert sind. Insbesondere injiziert E_x die Schicht D_j/D_{j+1} in D_{j−1}/D_j (j≥1). Bei δ=0 gilt κ=0, und eine Maximalrangrichtung schneidet D aus.

**hergeleitet.** Setze c_j=dim D_{j−1}/D_j für j≥1 und J₀=min{J≥0:C(4+J,3)>m}. Nach (26) ist D_{J₀}=0, und nach dem Einrichtungslemma sind die c_j nicht zunehmend. Mit c₁=rk G_x≤τ folgt s≤J₀τ. In (BUD) bei κ=0 eingesetzt ergibt das

\[
 2m\le e+\tau+3s\le e+(3J_0+1)\tau\le(18J_0+7)e.
\]

Das ist (K1). Da J₀∼(6m)^(1/3), ist der Aufpreis in diesem Stratum in jedem Körper mindestens von Ordnung m^(2/3). Bei n≥5 und δ=0 erhält man analog s≤J₀ρ und m=s+ρ≤(J₀+1)ρ, nun mit J₀=min{J:C(n+J,n−1)>m}. Das Sternbudget ergibt e≥(n−3)m/((n−1)(J₀+1)), ebenfalls charakteristikfrei, aber wieder nur bedingt.

**hergeleitet.** Wenn zwei Richtungen x,v D ausschneiden, gilt dasselbe Erkennungskriterium mit beiden Richtungen. Iteriere die induzierten Schichtabbildungen bis in D/D₁. Für c_{j+1} gibt es eine Injektion in die Menge der (j+1) Werte der kommutierenden Wörter E_x^a E_v^(j−a), modulo D₁, für 0≤a≤j. Dass diese Werte den Schichtvektor trennen, folgt durch j-maliges Anwenden des Erkennungskriteriums. Somit c_{j+1}≤(j+1)c₁. Weiter ist c₁≤2(τ+κ). Summation ergibt s≤(τ+κ)J₀(J₀+1); mit (BUD) folgt der zweite im Ergebnis genannte bedingte Aufpreis e≥2m/(18J₀(J₀+1)+13), nun in jeder Charakteristik.

**offen.** Im allgemeinen Fall bei n=4 müssen drei Richtungen verwendet werden. Die gleiche Argumentation liefert c_{j+1}≤C(j+2,2)c₁, c₁≤3(τ+κ). Daher s≤c₁ C(J₀+2,3). Das obere Budget ist von Ordnung e·m und erbringt nur einen konstanten Aufpreis. Die Charakteristikreparatur löst also nicht das Schichtwachstumsproblem in Fable §5. Für einen mit m wachsenden Aufpreis ohne δ-Bedingung genügte etwa die noch offene gleichmäßige Schichtschranke c_j≤C(τ+κ), oder bereits ein gegenüber j² subquadratisches Wachstum der c_j relativ zu τ+κ.

### 4.3 Explizites lokales Auswertungsmodell einschließlich DS und beider gemischter Gleichungen

**hergeleitet.** Dieses Modell zeigt, dass selbst die beiden gemischten Brent-Gleichungen am betrachteten Schnitt zusammen mit DS/SB keinen linearen Aufpreis erzwingen. Es wird exakt algebraisch konstruiert, ohne Suche nach Verfahren. Arbeite über einem beliebigen unendlichen Körper k, in jeder Charakteristik (für einen endlichen Ausgangskörper darf eine unendliche Erweiterung genommen werden). Sei d≥2 ein Grad, T=(T₁,T₂,T₃), P_j der Raum der Polynome in T vom Gesamtgrad höchstens j, und S_j der Raum der homogenen Polynome vom Grad j. Schreibe

\[
 m=\dim P_d={d+3\choose3},\quad l=\dim S_{d+1}={d+3\choose2},
 \quad p_0=m+l,\quad e=2l,\quad r=6m+2l=4m+2p_0.
\]

Wir identifizieren X=k⁴ mit P₁ und Y mit P_d. In einem größeren Polynomring seien S₀,S₁,S₂,S₃,U weitere unabhängige Variablen (S_i hier Variablen, nicht die vorigen homogenen Räume). Definiere die Derivation in T

\[
 \mathscr D=\sum_{i=1}^3 S_i\partial_{T_i}.
\]

Für x∈X sei q_x=x₀+x₁T₁+x₂T₂+x₃T₃, wobei x_i hier Skalarkomponenten in der festen Basis e_i sind. Für y∈Y bezeichne b(y)=y das Polynom selbst. Definiere

\[
 c_x=S_0q_x+\mathscr D q_x,\qquad d_y=Uy+\mathscr D y,
 \qquad J(f)=(S_0+U)f+\mathscr D f.
\]

Es gelten die formalen Identitäten q_x b(y)∈P_{d+1} und

\[
 c_x b(y)+q_x d_y=J(q_x y)\in J(P_{d+1}).\tag{27}
\]

**hergeleitet.** Im Polynomring sei K_mod=P_{d+1}⊕J(P_{d+1}). Die Summe ist direkt, weil der U-Koeffizient von J(f) genau f ist. Setze C_mod=span{c_x b(y)}. Dieser Raum hat Dimension 4m: Die Gleichung Σ_{i=0}^3 c_{e_i} y_i=0 bedeutet

\[
 S_0(y_0+\sum_{i=1}^3 T_i y_i)+\sum_{i=1}^3 S_i y_i=0,
\]

also zunächst y_i=0 für i≥1 und dann y₀=0. Ferner C_mod∩K_mod=0, denn C_mod enthält kein U, womit in einer Darstellung durch K_mod zuerst J(f)=0 sein muss, und wegen des Hilfsvariablengrads liegt C_mod∩P_{d+1}=0. Folglich hat K_mod⊕C_mod Dimension r.

**hergeleitet.** Wähle r Auswertungspunkte in k⁸ (drei T-Variablen, vier S-Variablen, eine U-Variable), so dass die Auswertung auf K_mod⊕C_mod ein Isomorphismus auf kʳ ist. Gleichzeitig verlange Injektivität auf P_{d+2} und auf K_mod⊕k·S₀U, sowie paarweise verschiedene T-Punkte. Diese Bedingungen sind gemeinsam realisierbar: Für jeden endlichen Polynomraum der Dimension höchstens r spannt die Menge aller Punktauswertungen seinen Dualraum auf (ein Polynom, das an allen k-Punkten verschwindet, ist über unendlichem k null). Also gibt es für jede der Injektivitätsforderungen einen nicht identisch verschwindenden Minor als Polynom der Punktkoordinaten. Das Produkt solcher Minoren mit geeigneten Nichtgleichheitsbedingungen (z.B. paarweise verschiedene T₁-Koordinaten) ist ein nichtnull Polynom. Es besitzt einen Nichtnullwert über k. Dabei ist dim P_{d+2}=m+l+C(d+4,2)≤r für d≥2, und dim(K_mod⊕k·S₀U)=2p₀+1≤r. Das Polynom S₀U liegt wegen seines Hilfsvariablengrads zwei nicht in K_mod. Keine numerische Suche nötig.

**hergeleitet.** Identifiziere die genannten Polynome und Räume fortan mit ihren Auswertungen. Die Ausgabematrix Ŵ:kʳ→X⊗Y sei null auf K_mod und schicke c_{e_i} y auf e_i⊗y. Dies definiert eine lineare Abbildung eindeutig, weil K_mod⊕C_mod auf den ganzen Koordinatenraum abbildet. Dann sind mit u=1, A=P₁, B=P_d, K̂=K_mod, P=P_{d+1} die drei Gleichungen

\[
 \widehat W(q_xb(y))=0,\qquad
 \widehat W(c_x b(y))=x\otimes y,\qquad
 \widehat W(q_x d_y)=-x\otimes y
 \tag{28}
\]

exakt erfüllt. Die letzte folgt aus (27). K̂ hat Dimension 2p₀=2m+e, wie gefordert. In diesem Modell spannen die erste Familie und ihre formale erste Ableitungsfamilie aus (27) bereits K̂. Die vierte Familie ist dagegen nicht notwendig in K̂ (siehe unten).

**hergeleitet.** Kontrolle der ersten Familie: Injektivität der Auswertung auf P_{d+1} und Integrität des Polynomrings liefern (SN). D=P_{d−1}, weil T_i y genau dann für alle i in P_d liegt, wenn y Grad höchstens d−1 hat; die E_x sind Multiplikation mit q_x. Die Schichten sind D_j=P_{d−1−j}, bis zum Nullraum, und der höhere Abschluss gilt in allen vorkommenden Graden, weil Multiplikation mit einem nichtnull Polynom injektiv ist. Auf U=Y/D≅S_d sind die drei F_i Multiplikation mit T_i in S_{d+1}; folglich ρ=C(d+2,2), δ=κ=0, p_*=ρ, rk G_x=C(d+1,2) für x nicht parallel e₀, und τ=3ρ−l. Insbesondere p_*/s und rk G_x/s gehen für d→∞ gegen null. Die Quotientenzählung und alle in §1 aufgelisteten Budgets sind erfüllt; für die restlichen reinen Erstfamilien-Aussagen ist dies genau Fables Polynommodell (§3.6), mit einem größeren zulässigen e. Es ist nicht erforderlich, seine nicht unabhängig gegengelesenen Aussagen über alle weiteren Projektdateien pauschal zu übernehmen.

**hergeleitet.** Kontrolle von KW, DS, SB und N: Der Koszulrang ist h=3l−C(d+4,2). Denn der Kern von S_{d+1}³→S_{d+2}, (f_i)↦Σ_i T_i f_i, wird von den elementaren Koszulrelationen T_j e_i−T_i e_j mit Koeffizienten in S_d erzeugt. Elementarer Beweis: Gruppiere nach jedem Ausgabemonom. Die Koeffiziententupel mit Summe null werden von paarweisen Differenzen erzeugt; für ein Ausgabemonom, das sowohl T_i als auch T_j enthält, ist die Differenz genau eine solche Koszulrelation mit einem Monom vom Grad d. Daher KW mit Gleichheit und η₁=0 (die Auswertung ist auf P_{d+2} injektiv). Ferner ist λ=p₀ und υ=4l+C(d+4,2)=O(d²). Der Beweis von (N) und danach von (DS)/(SB) aus der gegengelesenen Vorarbeit benutzt an diesem Punkt allein die algebraischen Identitäten (28), die Injektivität von b und die Surjektivität der Ausgabematrix. Er setzt nicht voraus, dass c,d bereits die Ableitungen eines für alle Schnitte korrekten Pencils sind. Daher gilt in diesem Modell exakt

\[
 D^\vee\subset AD^\vee\subset H^\vee,\quad
 0\le\Delta\le\upsilon,\quad
 \Delta+\eta_1+\eta_2=\upsilon,
\]

mit den real aus den Auswertungsräumen definierten D^∨,H^∨,η₁,η₂. Das ist keine bloße numerische Wahl der Defekte. Zudem haben beide Dualräume positive Dimension (für d hinreichend groß, denn dim D^∨≥m+l−υ=m−3l−C(d+4,2)). Beide sind dann nicht A-stabil: A trennt sämtliche Koordinaten durch die verschiedenen T-Punkte. Ein A-stabiler Raum wäre durch Interpolation eine direkte Summe von Koordinatenachsen; in H^∨⊂K̂^⊥ kann aber wegen 1∈K̂ keine Koordinatenachse liegen. Somit sind die stabilen Voraussetzungen von (ZS) nicht erfüllt. Es wird insbesondere kein unzulässiger Zweitschnitt-Schluss aus (DS) behauptet.

**hergeleitet.** Exakte Stelle des Fehlers der vierten Gleichung: Für x=e₀ und y=1 ist c_xd_y=S₀U. Dessen Auswertung liegt nach der Wahl der Punkte nicht in K̂, folglich

\[
 \widehat W(c_{e_0}d_1)\ne0.\tag{29}
\]

Setzt man wirklich a_z(x)=q_x+z c_x und b_z(y)=b(y)+z d_y mit konstantem W= Ŵ, so sind (28) die richtigen Identitäten an z=0. Die Form der ursprünglichen beiden linearen Pencils ist vorhanden, und die Ableitungen sind tatsächlich c_x,d_y. Die linearen Produkte der ursprünglichen zwei Koeffizientenfamilien spannen ganz kʳ (schon K_mod⊕C_mod wird aus ihnen erzeugt), d.h. auch die Unabhängigkeit der ursprünglichen Produktformen im Sinne des Minimalitätslemmas ist gegeben. Aber W(a_z(x)b_z(y))=z² W(c_xd_y); wegen (29) verschwindet dies nicht für alle z. Ebenso ändern sich die gemischten Gleichungen an anderen Schnitten. Insbesondere gilt (B9a) nicht als Gleichheit mit dem vollständigen dritten Summanden im Ausgabekern. Für dieses Modell sind DS/SB/N an z=0 bewiesen, nicht an allen generischen Schnitten dieser Pencils. Das ist eine explizite Verletzung und keine Behauptung, ein echtes Verfahren existiere.

**hergeleitet.** Asymptotik: e=2l=O(m^(2/3)), e/m→0, und der gemeinsame Kern ist groß, s=m−C(d+2,2). Damit kann jede nur auf den angegebenen lokalen Bedingungen beruhende Steigungsherleitung an diesem Modell scheitern, selbst wenn sie die beiden gemischten Gleichungen und DS/SB/N benutzt. Das Modell ist ein strengerer lokaler Prüfstein als ein statisches Modell ohne W und ohne zweite Familie. Es beweist **nicht**, dass alle bisherigen globalen Bedingungen einschließlich des Pencils-Wechsels mit e=o(m) verträglich sind. Gerade die vierte Gleichung und die Schnittkompatibilität sind nicht modelliert.

**offen — Abbruchpunkt Ansatz 3.** Die Erweiterung von (AS) kontrolliert den allgemeinen Dreirichtungszweig nicht. Die lokalen Dualbudgets lassen ein explizites Modell mit sublinearem Überschuss zu, das genau an der globalen vierten Gleichung scheitert. Ein Modell, das auch die vollständige vierte Gleichung und alle globalen Bedingungen echter Pencils erfüllt, ist nicht konstruiert; es wäre bei den angegebenen Dimensionen bereits ein Verfahren mit sublinearem Aufpreis und würde die Zielvermutung widerlegen. Ich beanspruche keinen solchen Widerspruch zur Vermutung.

## 5. Endpunkt nach drei Ansätzen und Prüfbitten

**hergeleitet.** Die beiden konkretesten neuen notwendigen Bedingungen für echte Zerlegungen sind (ZW) und (24)/(25). Insbesondere benötigt jede hypothetische Folge mit e=o(m) trotz kleinem Dualspalt einen Produktsyzygienraum mit linear wachsender Zweitschnittbewegung. Eine obere Schranke b_mov≤Ce ohne Stabilitätsannahme würde direkt genügen. Alternativ würde ein genügend großes Wachstum des konstanten Minorenraums C in §3 die vierte Gleichung quantitativ ausnutzen. Die Reparatur von (AS) ist unabhängig davon und gibt einen charakteristikfreien wachsenden Aufpreis in den bekannten Ein- und Zweirichtungsstrata.

**übernommen (Quelle: Produktvariante (19), Fable §3.2).** Für jedes feste F_q ist bereits e≥2m/(18(q²+q)−5) bewiesen vorgeschlagen. Das annihilierende Produkt benutzt q²+q+1 ursprüngliche Richtungen. Es liefert keine vom Körper unabhängige Konstante; eine Erweiterung des Koeffizientenkörpers kann die Anzahl der benötigten Richtungen vergrößern. Die neue bedingte Steigung (STAB) verwendet diese Endlichkeitsannahme nicht.

**offen.** Gegenlesepunkte: (i) (20) über drei unabhängige Schnitte und die Konstanz der E_x auf D_*; (ii) Teilbarkeit auf bewegten linken Zeilen und die Rückkehr in D_*; (iii) Rangrechnung (22), insbesondere die drei Schnitte in den Quotienten Y/D_*; (iv) in §3 die Verwendung der vierten Brent-Gleichung bei der Disjunktheit V_z∩V_w und der konstanten Minorenorthogonalität; (v) in §4.1 der Frobeniusabstieg ohne Erweiterung der Derivation und die Schichtinduktion; (vi) die gemeinsame generische Auswertung und die exakten gemischten Gleichungen im lokalen Modell. Nicht gegengelesen, nicht formalisiert, keine Prioritätsbehauptung.

**offen — Schluss und Abbruchregel.** Drei Ansätze bearbeitet. Kein unbedingter neuer Rangbeweis, weder für n=4 noch für n≥5. Die noch fehlende Bedingung ist quantitativ beschrieben, aber das stärkere, alle globalen Voraussetzungen erfüllende Gegenmodell fehlt. Keine Rechnersuche nach Verfahren, keine Einzelformat-Recherche, keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung und kein Lean-Lauf. Nur die vorliegende Markdown-Datei wurde erstellt.
