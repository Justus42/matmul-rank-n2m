Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot VI – der konstante Y-Kern und die Reduktion auf reine Rang-zwei-Verfahren

13.12.2026. Nur lesend, keine Repo-Änderung, kein Lean, keine Suche nach kürzeren Verfahren, kein LP-Sweep. Fortsetzung von `chatgpt-moonshot-v-generischer-scherpunktschnitt.md`, insbesondere §8.3. Charakteristik ≠ 2 für die abschließende Rangbilanz; die neuen Kern-, Träger- und Kompressionslemmata selbst gelten charakteristikfrei.

## 0. Ergebnis und Reichweite

**Hergeleitet (neue Prosa, unabhängig gegenzulesen).** Der tatsächlich verwendete Y-Anteil der faktorisierten Brent-Matrix liefert einen konstanten Kern \(C_Y\) im Ausgaberaum \(E_A\) der linken Rang-zwei-Terme, mit dem scharfen Defektbudget

$$0\le \dim E_A-\dim C_Y\le \alpha+2q_Y,$$

wobei \(\alpha=\Delta_A-p_{\rm all}\) genau der in Moonshot V bereits gewichtete Paarraumdefekt ist. Kein Minimalindex-Argument nötig. Daraus folgt für den rein auf Ω getragenen rechten Eingaberaum eine konstante Näherung mit Kodimension höchstens \(3\alpha+6q_Y\).

**Hergeleitet.** Eine stärkere Trägerschranke ist

$$h_\Omega+b_\Omega\le u,\quad h_\Omega=\dim(H\cap U),\quad b_\Omega=\dim(J\cap U).$$

Schreibt man \(\gamma=b_\Omega-h_\Omega\), gewinnt das Zertifikat V einen zusätzlichen Summanden \(10\gamma\). Die alten Wachstumslemmata geben \(\gamma\ge2\) bei positivem \(h_\Omega\), sogar \(\gamma\ge3\) bei \(h_\Omega\ge2\). Insbesondere ist der exakte Gleichheitsfall von V bei \(m>0\) ausgeschlossen:

$$\boxed{48R_K(\langle3,2,m\rangle)\ge233m+1\quad(m>0,\ \operatorname{char}K\ne2).}$$

Das ist eine strikte **affine**, keine neue asymptotische Steigung. Es verbessert die ganzzahlige V-Schranke um ein Produkt genau bei positiven Vielfachen von 48. Es setzt voraus, dass die noch ungeprüfte V-Kette trägt; es ist kein registrierter Satz und keine unabhängige Bestätigung von V.

**Hergeleitet (neuer konkreter Reduktionssatz).** Gäbe es eine Folge echter Verfahren mit \(m\to\infty\) und \(r/m\to233/48\), dann gäbe es eine Folge echter Verfahren für \(\langle3,2,b\rangle\), mit \(b\to\infty\), ausschließlich Rang-zwei-Linksformen, und im vererbten bewegten Rahmen

$$r'/b\to5,\qquad s'/b\to1,\qquad g'/b\to1,\qquad (v'+d'+e'+h_*')/b\to0.$$

Die Kompression erfolgt über die tatsächlichen Produktformen, nicht über willkürliche Rank-zwei-Split-Ausgaben. Dies ist eine neue notwendige Bedingung an jede nahezu extremale Familie, keine Existenzbehauptung. Ein homogener Ausschluss dieses engeren Extremtyps würde die Steigung von V weiter verbessern.

**Offen:** Kein positiver proportionaler Zusatz zu V-cert bewiesen. Insbesondere keine weitere Halbierung des Sekanten-Tangenten-Budgets und kein Beweis, dass die neue reine Ω-Teilaufgabe unmöglich ist. Die konstante Kernbilanz kann nicht einfach von Q-V zusätzlich abgezogen werden. Die beiden Kontrollverfahren sind nicht nahe am neuen Extremtyp. Keine Behauptung zur externen Priorität.

## 1. Quellen, Rahmen und Notation

Repo `Justus42/matmul-rank-n2m`, `main`, fixierter Lesestand [`17a6452607da5ddbbd0b7dea0221414554f65017`](https://github.com/Justus42/matmul-rank-n2m/tree/17a6452607da5ddbbd0b7dea0221414554f65017), Merge #1098, unverändert gegenüber V. Privater Vorgänger V vollständig gelesen; IV und die relevanten Teile II/III nachgelesen. Zusätzlich `SlopeGrowth.lean` (Blob `507e64f3cf64475f35d84edebbd277ac54a58fc7`), `SlopeGrowthTwo.lean` (Blob `91417e5908aec6ff5ad05af26525bab918be54c2`), `SlopeOmega.lean`, `SlopePairSpace.lean`, `SlopeFiberK52.lean`, `K327Fibers.lean`, `SlopeHasse.lean`, `SlopeFifteen.lean`. Die beiden DIM-Identitäten und die Zeilen N11/N15 werden wie in V aus `SlopeDimensions.lean` und `erkundung/steigung-150-31/lean/paket-558-115/Slope558.lean` übernommen; kein neuer Lean-Lauf. Die für die Wachstumsabschätzung verwendeten Satznamen sind `degree_one_growth`, `degree_two_growth`.

Wir verwenden exakt den in V konstruierten Rahmen über F=k(z) (k darf die dortigen zusätzlichen Konstanten enthalten). A_i,B_i,p,q sind konstante Rohkoeffizienten, Γ₀ die konstante Ausgabeabbildung auf k^{3m}. In der Schreibweise A_i p etc. sind die termweisen äußeren Produkte der Koeffizienten gemeint. Die vollständigen Brent-Gleichungen sind Γ₀(Ap)=Γ₀(Bq)=I, Γ₀(Aq)=Γ₀(Bp)=0; insbesondere Γ₀(B_i Qξ)=e_i⊗ξ mit Q=q−zp. D=diag(A₀+zB₀), a_i=(A_i+zB_i)/D, b_i=B_i/D, c_i=a_i', a₀=1. J=im Q; Q injektiv. K'=D⁻¹ ker Γ₀, S=J+a₁J+a₂J, U=K'∩F^Ω, u=dim U. Ω/Y sind die Rang-zwei-/Rang-eins-Stellen der linken Formen, nach Entfernen von Nullsummanden. H={h∈J:a₁h,a₂h∈J}, W={h∈H:a₁h,a₂h∈H}, n=dim H,s=dim W,v=n−s. Alle übrigen Defekte wie V.

P(z)=(A+zB)⊗(q−zp)=P₀+zP₁+z²P₂, K=ker_F P(z), ρ=dim K. Nicht K mit dem Grundkörper verwechseln. Die tatsächlichen Paare auf K heißen (f,w) und erfüllen Df=−P'ξ, Dw=−P₂ξ. Ihr Gesamtrang p_all, q_Y=rk(f|Y), α=Δ_A−p_all≥0. RP aus V: mit c=g+d_Ω+q_quot,

$$|Ω|=ρ+u+c,\quad \Delta_A=u+c,\quad u+q_Y\le c\le y+g,\quad y=g+2d.$$

Der volle erlaubte Paarraum D_pair={(f,w)∈K'²:w_Y=b₀f_Y} hat Dimension Δ_A. Der Buchstabe c ohne Index bezeichnet hier die RP-Dimensionszahl, nicht einen Multiplikator. Die alten N11/N15:

$$2s+B+a_*+2T\le6y,\qquad 5s\le6B+6v+q_Y+3T\quad(2\ne0).$$

DIM': x=5r−24m, y=x−v−2e−h_*, 10s=6m−x+5g−15v−5h_*. Die Defekte sind nichtnegativ. In V ist F₁=4R₁+4t_plane+2κ+2α+2β+2ζ mit sämtlichen Größen nichtnegativ. Insbesondere β=p_λ−p_H, p_H=B+R₁, ε=Δ_A−p_H−α−β, ζ=ε−j_Ω. Diese Notation wird beibehalten.

## 2. Neuer konstanter Y-Kern (keine Minimalindizes)

### 2.1 Die wirkliche Produktform an Y

Für jedes t∈Y schreibe A_t=λ_t x_t, B_t=μ_t x_t mit konstantem x_t∈k³\{0}. λ_t,μ_t nicht beide null. Nach der generischen Rahmenwahl ist x_{t,0}≠0 und λ_t+zμ_t≠0 in F. Definiere die konstanten Matrizen M_p,M_q mit Y-Zeilen x_t⊗p_t bzw. x_t⊗q_t. Also

$$P(z)|_Y=\operatorname{diag}(λ_t+zμ_t)(M_q-zM_p).$$

Hier und nachfolgend werden konstante Räume nach F skalarerweitert, wenn sie in einer Gleichung über F vorkommen. Setze

$$C_Y=\ker_k M_p\cap\ker_k M_q\subset k^{3m},\qquad E_A=\operatorname{im}(Γ₀|_{k^Ω}).$$

Für ξ∈K gilt M_q ξ=z M_p ξ. Bei Ableiten der *Matrix* P (nicht des rationalen Vektors ξ) verschwindet der Ableitungsterm der Diagonale auf ξ. Somit gilt auf Y

$$-P'_Y ξ=\operatorname{diag}(λ_t+zμ_t) M_p ξ,\qquad f_Y=\operatorname{diag}(x_{t,0}^{-1})M_p ξ.$$

Also exakt

$$\boxed{\dim(K\cap C_Y)=ρ-q_Y.}\tag{Y1}$$

Diese Gleichung nutzt die Rang-eins-Linksform termweise. Für eine beliebige quadratische Polynomialmatrix folgt sie nicht. Insbesondere liegen bei q_Y=0 **alle** Syzygien in einem konstanten Raum, nicht bloß ihre Fehler auf Ω.

### 2.2 Ausgaberaum und Kernbilanz

C_Y⊂E_A: Ist ξ∈C_Y, verschwindet Bq ξ auf Y. Wegen Γ₀(Bq ξ)=ξ liegt ξ im Ausgaberaum von Ω. Stärker gilt über F

$$\ker P(z)|_Y\subset E_A\otimes F,$$

wobei links der Kern der auf Y eingeschränkten Matrix P gemeint ist. Denn für M_q ξ=zM_p ξ folgt Γ_Y(Bq ξ)=zΓ_Y(Bp ξ). Modulo E_A sind dies ξ bzw. 0 durch die vollen Brent-Gleichungen. Die rechte Seite kann folglich keinen von E_A verschiedenen Anteil von ξ tragen. Ferner dim E_A=|Ω|−u=ρ+c, da ker Γ₀ auf Ω gerade DU ist.

Auf K∩C_Y liegen beide Fehler auf Ω; umgekehrt impliziert f_Y=0 nach Y1 die Mitgliedschaft in C_Y. Daher hat das tatsächliche Paarbild dieser Einschränkung Dimension p_all−q_Y und liegt in U×U. Der Rang seiner ersten Projektion beträgt mindestens p_all−q_Y−u. Für ξ in diesem Schnitt gilt ξ'∈C_Y, weil C_Y konstant ist. Die differenzierte Brent-Gleichung P(z)ξ'=Df zeigt deshalb, dass diese ersten Fehler nach Rohskalierung in P(z)(C_Y⊗F) liegen. Insgesamt

$$\begin{aligned}
\dim C_Y&=\dim(K\cap C_Y)+\operatorname{rk}(P|_{C_Y})\\
&\ge ρ-q_Y+p_{\rm all}-q_Y-u=ρ+c-α-2q_Y.
\end{aligned}$$

Keine Behauptung, dass Ableiten eine F-lineare Abbildung auf C_Y wäre. Es genügt, dass jede einzelne Ableitung in dessen Skalenerweiterung liegt. Weil P|C_Y Y-Null ist und in ker Γ₀ abbildet, ist sein Bild in DU, also Rang höchstens u. Mit δ_Y=dim E_A−dim C_Y erhält man sogar das zweiseitige Budget

$$\boxed{c-u+q_Y\le δ_Y\le α+2q_Y.}\tag{Y2}$$

Insbesondere bei α=q_Y=0: C_Y=E_A, c=u und P(C_Y)=DU. Das gesamte Ω-Ausgabebild ist dann von den beiden Y-Eingabezeilen annulliert. Das ist eine Aussage über echte Brent-Produkte, keine bloße Dimensionsrelaxation. Umgekehrt folgt daraus nicht, dass die Ω- und Y-Produkte zwei unabhängige kleinere Matrixmultiplikationen darstellen.

### 2.3 Reiner rechter Eingaberaum

Definiere konstante Räume in k^m:

$$G_0=\ker p_Y\cap\ker q_Y,\qquad G_A=\{ξ:e_i\otimes ξ\in E_A\ (i=0,1,2)\}.$$

Der bewegte Raum G(z)=ker Q_Y ist genau Q⁻¹(J∩U), da J⊂K'. Für ξ∈G(z) gilt e_i⊗ξ=Γ₀(B_iQξ)∈E_A⊗F für jedes i, denn Qξ ist auf Ω getragen. Also G₀⊗F⊂G(z)⊂G_A⊗F. Der konstante Operator

$$G_A\longrightarrow (E_A/C_Y)^3,\quad ξ\longmapsto(e_i\otimes ξ\bmod C_Y)_{i=0,1,2}$$

hat Kern genau G₀: Die drei Bedingungen (e_i⊗ξ)∈C_Y bedeuten x_{t,i}p_tξ=x_{t,i}q_tξ=0 für jedes t∈Y und jedes i. Da x_t≠0, sind sie äquivalent zu p_Yξ=q_Yξ=0. Folglich mit b=dim G₀, b_Ω=dim(J∩U), δ_G=b_Ω−b:

$$\boxed{0\le δ_G\le3δ_Y\le3α+6q_Y.}\tag{Y3}$$

Somit ist bei α=q_Y=0 der reine Ω-Eingaberaum konstant in *rohen rechten Eingabekoordinaten*. Es wird nicht behauptet, dass J∩U selbst in den bewegten Termkoordinaten konstant ist.

## 3. Stärkere Trägerbilanz

Setze H_Ω=H∩U, J_Ω=J∩U, h_Ω=dim H_Ω und γ=b_Ω−h_Ω≥0. Da a₁J⊂K' und Multiplikation keine Stützung außerhalb Ω erzeugt, gilt a₁J_Ω⊂U, nicht bloß a₁H_Ω⊂U. Betrachte die Ableitung ∇h=D⁻¹(Dh)'. Sie erhält U, weil DU konstant ist. Auf H_Ω ist h↦∇h mod J_Ω F-linear (Leibniz, h∈J_Ω). Ihr Kern ist null: Für h im Kern gilt ∇h∈J_Ω, daher a₁∇h∈U; auch a₁h∈J_Ω⊂U und somit ∇(a₁h)∈U. Aus ∇(a₁h)=a₁∇h+c₁h folgt c₁h∈U. Der alte Injektivitätssatz für Θ bzw. direkt Γ₀(Dc₁h)=(−Q⁻¹(a₁h),Q⁻¹h,0) erzwingt h=0. Dies beweist

$$\boxed{h_Ω+b_Ω=2h_Ω+γ\le u.}\tag{H-VI}$$

Im Rohbild ist dies eine echte Tangentenabbildung modulo dem **gesamten** gestützten J-Raum; die Ableitung wird nicht doppelt bezahlt. Die beiden Wachstumslemmata I und II auf H_Ω⊂H liefern zusätzlich γ≥2 für h_Ω>0, γ≥3 für h_Ω≥2, denn H_Ω+a₁H_Ω+a₂H_Ω⊂J_Ω. Dies ist ein affiner, kein proportionaler Gewinn.

### 3.1 Gewichtetes Zertifikat und strikte endliche Untergrenze

Übernehme aus V H-V:

$$h_Ω\ge u-δ_H-j_Ω-2v-2h_*+2t_{\rm plane}+κ,\quad δ_H=\Delta_A-p_H.$$

Einsetzen von H-VI statt 2h_Ω≤u in der V-Herleitung ergibt

$$u+γ+4t_{\rm plane}+2κ+2α+2β+2ζ\le4v+4h_*+4(\Delta_A-B-R_1),$$

also mit RP zunächst 4B+F₁+γ≤3u+4c+4v+4h_* und dann

$$\boxed{4B+3q_Y+F_1+γ\le7y+7g+4v+4h_*.}\tag{N-VI}$$

Seien L_VI,L11,L15 die nichtnegativen Schlupfe der drei Zeilen. Die **exakte** Identität aus der Kombination 10(L_VI+8L11+2L15) und DIM' lautet

$$\begin{aligned}
2880r-13980m={}&60g+1100e+380h_*+80a_*+100T+10q_Y\\
&+10F_1+10γ+10L_{VI}+80L_{11}+20L_{15}.
\end{aligned}\tag{VI-cert}$$

Alle Summanden rechts sind nichtnegativ. Gleichheit bei r=233m/48 impliziert unter anderem γ=F₁=q_Y=g=e=h_*=a_*=T=0 sowie alle drei Schlupfe null. Die drei scharfen Zeilen und DIM' geben eindeutig

$$x=13m/48,\quad v=m/432,\quad y=29m/108,\quad B=17m/36,\quad s=41m/72.$$

Aus der Zwischenzeile 4B+F₁+γ≤3u+4c+4v+4h_*≤7y+7g+4v+4h_*−3q_Y folgt wegen Gleichheit u=c=y. p_H=B, δ_H=2u−B=28m/432, ε=δ_H und j_Ω≤ε. H-V liefert dann

$$h_Ω\ge2B-3u-2v=29m/216>0\quad(m>0).$$

Somit γ≥2 im Widerspruch zu γ=0. Daher 48r>233m, und wegen Ganzzahligkeit 48r≥233m+1. Übertragen auf das Rangminimum und die ursprünglichen Körper wie in V. m=0 wird von der verschärften affinen Behauptung ausdrücklich ausgeschlossen. Der Gewinn gegenüber ceil(233m/48) besteht genau für 48|m, m>0. Keine neue Steigung, kein Ersatz für die unabhängige Gegenlese von V.

## 4. Neue asymptotische Reduktion: ein echter reiner Ω-Algorithmus

### 4.1 Was am hypothetischen Rand zwangsläufig gilt

Angenommen eine Folge beliebiger tatsächlicher Zerlegungen (nicht notwendig minimal, ggf. verschiedene Körper der Charakteristik ≠2) mit m→∞ und r/m→233/48. Betrachte jeweils den V-Rahmen. VI-cert impliziert, dass alle rechts mit positivem Koeffizienten vorkommenden Größen o(m) sind, einschließlich γ, α und q_Y sowie aller drei Schlupfe. Gleiches gilt für die in F₁ summierten nichtnegativen Defekte. Durch Lösung derselben linearen Identitäten wie in §3.1 nach Division durch m ergibt sich

| Größe | asymptotischer Wert geteilt durch m |
|---|---:|
| x | 117/432 |
| v | 1/432 |
| y,u,c | 116/432 |
| B | 204/432 |
| s | 246/432 |
| n | 247/432 |
| h_Ω,b_Ω,b | 58/432 |

Die letzte Zeile folgt aus H-V und H-VI (untere und obere Kappe für h_Ω fallen zusammen), γ=o(m) sowie Y3. Für u,c benutzt man die Zwischenzeile aus §3.1: der Verlust zwischen 3u+4c und 7(y+g) ist 7(y+g−c)+3(c−u), beide Summanden nichtnegativ und wegen des verschwindenden normierten Gesamtschlupfs o(m). Insbesondere b→∞. Ferner ist δ_G=o(m), E_A/C_Y hat Dimension o(m), und h_Ω/b→1. Der Rand v/m=1/432 ist **nicht** null; er darf beim nächsten Schritt nicht einfach verworfen werden.

### 4.2 Zweitlifte ohne den Verlust v

Da a_iH_Ω⊂J_Ω, sind die Bedingungen a_i h∈H_Ω auf H_Ω zwei lineare Quotientenbedingungen in J_Ω/H_Ω. Jede kostet höchstens γ. Deshalb

$$\dim(W\cap U)\ge h_Ω-2γ.\tag{WΩ}$$

Für h∈W∩U sind alle sechs Grad-≤2-Monomialmultiplikate a^νh (1,a₁,a₂,a₁²,a₁a₂,a₂²) in J_Ω. Ihre rohen Eingaben liegen in G(z). Fordere für jedes dieser sechs Multiplikate, dass seine Eingabe in G₀⊗F liegt. Jede Zusatzbedingung kostet höchstens δ_G, da G(z)/(G₀⊗F) diese Dimension hat. Der so definierte Unterraum \(\widehat W\) erfüllt

$$\dim\widehat W\ge h_Ω-2γ-6δ_G.\tag{W0}$$

Am asymptotischen Rand ist also dim \(\widehat W\)=b−o(m). Anders als bei der einfachen Kappe h_Ω−v verschwindet hier der normierte Verlust. Für H allein gilt analog mit drei Monomialen dim \(\widehat H\)≥h_Ω−3δ_G.

### 4.3 Kompression über echte Produktformen (nicht Split-Projektion)

Schränke die beiden rechten Eingabezeilen des ursprünglichen **konstanten** Algorithmus auf G₀ ein (wähle eine konstante Basis, b=dim G₀). Die Ausgabe liegt in k³⊗G₀. Alle Y-Terme verschwinden, weil p_t und q_t auf G₀ verschwinden. Man erhält daher eine echte bilineare Zerlegung für 3×2×b aus Ω-Termen, zunächst eventuell mit zu vielen Produkten. Hier ist keine neue Suche nach Verfahren gemeint, sondern eine theoretische Restriktion.

Sei F_G⊂k^Ω das lineare Bild aller Koeffizienten der eingeschränkten tatsächlichen Produkte: äquivalent der Spann der vier Typen Ap,Aq,Bp,Bq eingeschränkt auf die 3b Eingabekoeffizienten, mit Termkoordinaten nur Ω. Die volle Brent-Identität gibt Γ₀(F_G)=k³⊗G₀, Dimension 3b. Der Kern auf F_G ist in ker Γ₀∩k^Ω=DU als konstanter Raum enthalten. Also

$$r':=\dim F_G\le3b+u.\tag{COMP}$$

Wähle r' Termkoordinaten, deren Einschränkungen auf F_G eine Basis seines Dualraums bilden (Gauß-Elimination über dem Konstantenkörper). Jede andere Produktform ist eine konstante Linearkombination der ausgewählten **unveränderten rank-one Produktformen** α_t(A)β_t(B|G₀). Durch Umgewichtung allein der Ausgabefaktoren entsteht eine gültige Zerlegung mit r' Produkten. Anders als bei der früheren Split-Ausgabeelimination entsteht hier keinerlei Verdopplung. Alle ausgewählten linken Formen sind Rang zwei, da sie aus Ω stammen. Falls ein neu gewichteter Ausgabefaktor null ist, darf er für die folgende obere Schranke stehen bleiben. Null- oder abhängige Produktformen werden bei der Auswahl ohnehin nicht als Basiszeilen gewählt. Die Ausgabeabbildung kann unmittelbar mit Werten in k³⊗G₀ definiert werden, da Γ₀(F_G) dort liegt.

Der bewegte Rahmen des neuen Algorithmus benutzt dieselbe konstante linke Basis, denselben inneren Scherparameter und die alten Skalierungen auf den ausgewählten Termen. Die Werte der Q- und a_i-Multiplikationen sind genau die Koordinatenrestriktionen der alten. Q' auf den b Eingaben ist injektiv nach Brent für das neue Verfahren. Für h∈\(\widehat W\) haben alle sechs Monomialmultiplikate Eingaben in G₀. Ihre Restriktionen erfüllen somit dieselben echten ersten und zweiten Liftgleichungen im neuen Algorithmus. Durch Q'-Injektivität geht bei h kein Rang verloren. Folglich s'≥dim \(\widehat W\), und natürlich s'≤b. **Es wird weder Gleichheit der alten und neuen H/W-Räume noch die Invarianz der alten Defekte bei Kompression behauptet.**

### 4.4 Konsequenz der Dimensionsidentitäten

Für den komprimierten Algorithmus gilt DIM' in diesem vererbten Rahmen (keine maximale linke Kontraktion benötigt). Mit x'=5r'−24b und Nichtnegativität:

$$10s'=6b-x'+5g'-15v'-5h_*'\le6b+4x',$$

weil g'≤x'. Aus W0 und §4.1 folgt s'/b→1. Daher liminf x'/b≥1, während COMP und u/b→2 den limsup x'/b≤1 liefern. Also r'/b→5. Dieselbe Identität zeigt g'/b→1; DIM1 liefert v'/b,d'/b,e'/b,h_*'/b→0. Damit ist der in §0 behauptete Reduktionssatz vollständig hergeleitet.

**Wichtig:** Das komprimierte Verfahren ist nicht notwendig rangminimal. Dass die bekannte Pappus-Bauweise bereits Längen unter 5b zulässt, ist deshalb **kein Widerspruch**. Auch darf man seine r' Terme nicht ohne Weiteres aus dem ursprünglichen Algorithmus herausnehmen und durch eine kürzere Bauweise ersetzen; ihre Beiträge auf der komplementären rechten Eingabe können nicht gratis beseitigt werden. COMP liefert ein echtes Verfahren für den eingeschränkten Eingang, keine Rangsummen- oder Ersetzungsformel für den ganzen Tensor.

## 5. Exakte Kontrollen

### 5.1 Arithmetik (ausgeführt mit SymPy)

```python
import sympy as S
m,r,g,v,e,h,A,T,B,q,x,y,s,F,G=S.symbols('m r g v e h A T B q x y s F G')
LV=7*y+7*g+4*v+4*h-4*B-3*q-F-G
L11=6*y-2*s-B-A-2*T
L15=6*B+6*v+q+3*T-5*s
z=S.expand((10*(LV+8*L11+2*L15)).subs(s,(6*m-x+5*g-15*v-5*h)/10)
           .subs(y,x-v-2*e-h).subs(x,5*r-24*m))
assert S.expand(z-(2880*r-13980*m-60*g-1100*e-380*h-80*A-100*T-10*q-10*F-10*G))==0
sol=S.solve([x-S.Rational(13,48)*m,y-x+v,10*s-6*m+x+15*v,
             7*y+4*v-4*B,6*y-2*s-B,6*B+6*v-5*s],
            [x,y,s,B,v],dict=True)[0]
print(z);print(sol)
print(S.simplify(2*sol[B]-3*sol[y]-2*sol[v]))
```

Ausgabe: `-80*A - 10*F - 10*G - 100*T - 1100*e - 60*g - 380*h - 13980*m - 10*q + 2880*r`; `{B:17*m/36,s:41*m/72,v:m/432,x:13*m/48,y:29*m/108}`; `29*m/216`. Dies ist ausschließlich eine exakte Kontrolle der Linearkombination und des Dimensionsrands.

### 5.2 GF(3)-Kontrollen an echten Verfahren

Wie in Moonshot I–III: Datei `erkundung/steigung-fuenf/pappus/3x2x13-r64-gf3-new.json`, Blob `fda3a7b56f4956cb33a35d65bc7ac203eedb946e`, m=13. Zusatzkontrolle r=66: zwei identische Produktformen mit A=e₀,B=e₁,p=e₀^T,q=e₁^T, Ausgaben E₀₀ und −E₀₀. Diese heben sich exakt auf. Beide sind Ω-Terme; die Y-Matrizen ändern sich nicht. Exakte Gauß-Elimination modulo 3 auf M_p,M_q und den Ω-Ausgabespalten, inklusive Prüfung der Inklusion C_Y⊂E_A durch Stapeln der Basen:

| Größe | 64er | 66er |
|---|---:|---:|
| Anzahl Y-Terme | 50 | 50 |
| Anzahl Ω-Terme | 14 | 16 |
| dim E_A | 14 | 15 |
| dim C_Y | 14 | 14 |
| C_Y⊂E_A | ja | ja |
| δ_Y | 0 | 1 |
| dim G_A | 0 | 0 |
| dim G₀ | 0 | 0 |
| dim K₀=ker(P₀,P₁,P₂) | 14 | 12 |
| rk P(0),rk P(1),rk P(2) | 8,9,25 | 9,10,26 |
| generischer Rang P | 25 | 26 |
| p_all | 0 | 1 |
| Δ_A | 0 | 4 |
| α | 0 | 3 |
| q_Y | 0 | 0 |

Der generische Rang des 64ers ist aus der früheren exakten Polynomialrechnung 25: die gemeinsame konstante Nullität 14 liefert bereits die obere Kappe, P(2) die untere. Beim Zusatzpaar wächst die Zeilenrangzahl um höchstens eins, P(2) erreicht 26. Somit liegt auch die neue K in der alten konstanten K; insbesondere M_p|K=0 und q_Y=0. Die neue Y2-Kappe ergibt beim Original 0≤0 und beim Zusatzpaar 1≤3. Beide Kontrollen sind auf dieser neuen Dimensionenbilanz korrekt, aber **G₀=0** in beiden. Sie sind also keine positive Kontrolle des großen reinen Ω-Blocks im hypothetischen Rand. Die Rechenmethode ist reproduzierbar: für t∈Y wähle eine nichtnullige Spalte x_t der linken 3×2-Matrix; stapel die Zeilen x_t⊗p_t und x_t⊗q_t, reduziere modulo 3; für E_A stapel die transponierten Ω-Ausgabespalten; für G_A bestimme E_A^⊥ und stapel dessen drei m-Komponenten; für G₀ stapel p_Y und q_Y. Skalare Normalisierungen der Y-Zeilen ändern die Ränge nicht. Es wurde kein neuer Brent-Algorithmus gesucht.

## 6. Nächster einzelner Angriff und Abbruchregel

Der neue konkrete Extremtyp ist nicht mehr V mit 432er Profil, sondern ein reiner Ω-Algorithmus in 3×2×b mit generischem Syzygienraum von Dimension 2b−o(b), \(\dim S=b+o(b)\), W von Dimension b−o(b), Länge 5b+o(b), g=b+o(b), d,e,v,h_*=o(b). Alle linken Formen haben Rang zwei. Die reine Sättigungsform d=0 ist bei geeigneter Faserwahl bereits durch `zero_d_s_eq_zero` in `SlopeHasse.lean` ausgeschlossen. Das liefert aber **keine homogene Schranke** nahe d=0, insbesondere wenn g proportional zu b ist.

Vorschlag für eine weitere gezielte Aufgabe: Beweise (oder widerlege mit einer tatsächlichen Familie) eine Stabilitätsaussage für diesen reinen Ω-Typ, etwa dass bei r'/b→5 die normierte Zweitliftdimension nicht gegen eins gehen kann. Ausreichend wäre auch eine homogene Abschätzung, welche bei g'/b→1, d'/b→0 und s'/b→1 scheitert. Ein Ansatz ist die Rohmatrix P als Rang-eins-Zeilenraum: ihre Projektion auf die erste rechte Komponente besitzt Rang b und der Projektionskern hat Dimension dim S−b=o(b). Für eine Zeilenbasis mit b+o(b) Produktzeilen haben die übrigen Zeilen gemeinsame Relationsräume für beide linken Multiplikatoren; die Ableitung der gemeinsamen Relationen und Γ₀(BQ)=I_{3b} müssen **zusammen** abgerechnet werden. Ein bloßer Interpolations-/Faserabschluss bei exakt d=0 oder exakt dim S=b genügt nicht: eine kleine Defektdimension kann bei wiederholter Multiplikation über viele Faserstufen anwachsen. Die neue Reduktion ist gerade dazu da, diesen stabilen Schluss an einem kleineren, strukturell genau definierten Problem zu suchen.

Abbruchregel dieses Durchgangs: kein unbewiesener positiver proportionaler Defekt wird in ein Rangzertifikat eingesetzt. Der direkte C-Y-Test aus V ist präzisiert, aber seine zusätzliche Rangwirkung auf dem **tatsächlichen** Sekantenschnitt bleibt unbewiesen. Die neue VI-Zeile und die Reduktion sind unabhängig davon ausformuliert; affine Verbesserungen werden als solche bezeichnet. Kein Statuswechsel, kein Repo-Schreibzugriff.
