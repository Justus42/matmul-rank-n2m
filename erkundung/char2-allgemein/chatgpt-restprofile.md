Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Vierte Antwort von ChatGPT im Fenster der Kernungleichung, von Justus übergeben.

# Charakteristikfreie Restliste und Ausschluss der Profile m = 20, 21, 26

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, gelesener SHA [`cf749b47849aaabf8be35a78fcd256c8c781448d`](https://github.com/Justus42/matmul-rank-n2m/commit/cf749b47849aaabf8be35a78fcd256c8c781448d). Ausgangspunkte: `erkundung/char2-allgemein/{reserve.py,bestandsaufnahme.md,chatgpt-kernungleichung.md,chatgpt-p-lambda.md,chatgpt-omega-defekt.md}`. Die zugehörigen Quellensätze aus den Paketen 1, 2, 3, 6 und 11 sind nachstehend benannt. Aus Paket 6 wurde für die Prüfung zusätzlich `SlopeGrowthTwo.lean` eingesehen. Keine Änderung am Repo, kein Lean-Lauf, keine Wiederholung des Lean-Auftrags zu 198/41. Der Python-Lauf in Anhang A ist eine vollständige endliche Integer-Aufzählung, keine Suche nach Brent-Zerlegungen.

**hergeleitet (Prosa)** — Hauptergebnis der neuen Rechnung: Für m ≥ 17 und m ≡ 0,1 (mod 5) folgt im SC/FE-Rahmen charakteristikfrei `24m+7 ≤ 5r`. Die bisherige Restliste für diesen Bereich besteht aus fünf Profilen (m = 20: eines; m = 21: drei; m = 26: eines). Alle fünf fallen durch die nachfolgenden Argumente. Der neue gemeinsame Rangfilter allein lässt bei m ≥ 17 nur zwei Profile für m = 21 übrig; diese werden in §4 durch zusätzliche Strukturargumente ausgeschlossen. Für m = 5,6,10,11,15,16 ist die Restliste separat angegeben, ohne einen vollständigen Ausschluss zu behaupten. Die Herleitungen sind noch nicht unabhängig gegengelesen.

## 0. Rahmen und Notation

**übernommen (Quelle)** — Wie in den bisherigen Antworten: F = k(z) im bewegten, skalierten Rahmen; V = F^r, K′ = ker W_out, J = span(q_k), S = J+a₁J+a₂J, C = K″ = K′+a₁K′+a₂K′, P: V→V/C, Z = Θ(J³₀). Alle Produkte von Vektoren sind koordinatenweise. a₀=1, c_i=b_i−a_i b₀, Ω={t:(c₁(t),c₂(t))≠(0,0)}, Y=Ω^c, U=K′∩F^Ω und L₀=K′∩ker(P∘mul(b₀)). Setze A=S∩L₀. Es gelten

\[
S\subseteq K',\qquad Z\cap K'=0,\qquad Z\subseteq F^\Omega,\qquad \dim A=d,\qquad g=\dim K'-\dim S.
\tag{1}
\]

**übernommen (Quelle)** — H={h∈J:a₁h,a₂h∈J}, V₀={h∈H:a₁h,a₂h∈H}; n=dim H, s=dim V₀, v=n−s. Für eine Richtung λ sei a=λ₁a₁+λ₂a₂, b=λ₁b₁+λ₂b₂, c=λ₁c₁+λ₂c₂, H_λ=J∩a⁻¹J. Die gerichteten Fehler auf H_λ sind

\[
u_\lambda(h)=\pi(ah)-a\pi(h)+ch,\qquad
w_\lambda(h)=b_0\pi(ah)-b\pi(h),
\tag{2}
\]

\[
b_0u_\lambda(h)-w_\lambda(h)=c(\pi(h)+b_0h).
\tag{3}
\]

**übernommen (Quelle)** — (2) meint den Vektorfehler u_λ, nicht den Rang ν. Schreibe ε=rk(u_λ:H_λ→V), ν=rk(u_λ|_Y:H_λ→F^Y), W_λ=w_λ(ker u_λ), σ=dim W_λ, p=p_λ=dim P(b₀W_λ), q=q_Ω=dim P(F^Ω). Die Hasse-Inklusion liefert W_λ⊆S∩U und die erste bewegte Fehlerinklusion liefert im u_λ⊆S. Sei

\[
\psi(h)=(\pi(h)+b_0h)|_\Omega,\quad E=\ker(\psi:H\to F^\Omega),\quad
\mathcal B=\operatorname{im}\psi,\quad B=b_E=\dim\mathcal B,\quad R=r_E(\lambda)=\operatorname{rk}(u_\lambda|_E).
\tag{4}
\]

**übernommen (Quelle)** — Die Restriktionen auf Ω und Y sind jeweils als nullfortgesetzte Vektoren zu verstehen, wenn sie in V benutzt werden. EE ist im(u₁|_E)+im(u₂|_E). Für eine gute Richtung (GoodDirection) gilt c≠0 auf Ω, R≥rk(u_i|_E) und ν≥rk(u_i|_Y:H→F^Y) für i=1,2. Bei endlichem Konstantenkörper wird dieser zunächst zu einem unendlichen Körper erweitert; anschließend können gute konstante Richtungen außerhalb einer endlichen Menge gewählt werden. Insbesondere gibt es zwei verschiedene gute Richtungen (1,t). Alle betrachteten Ränge und Dimensionen sind invariant unter Körpererweiterung. Der Rang des Paarbildes auf H_λ ist ε+σ; auf H ist er B+R. Quellen: `SlopeBrentFixed.lean` (Paket 1, BF):175–183,185–266,268–294,361–424; `SlopeBrentMoving.lean` (Paket 2, BM):169–193,247–274,409–439; `SlopeQuadratic.lean` (Paket 3, Q):197–201,458–513,579–595,648–680,867–892; `SlopeHasse.lean` (Paket 11, Ha):376–387; `SlopeFiberK52.lean` (Paket 6, F52):299–320; `SlopeGrowthTwo.lean` (Paket 6, G2):80–169,444–450. Alle Paketpfade beginnen mit `erkundung/steigung-150-31/lean/`.

**übernommen (Quelle)** — Besonders wichtig ist die Injektivität aus `c_comb_injective` (F52:299–320), die über jedem Körper gilt:

\[
H\oplus H\longrightarrow Z,\qquad (h_1,h_2)\longmapsto c_1h_1+c_2h_2.
\tag{5}
\]

**hergeleitet (Prosa)** — Die Zielraumangabe Z in (5) folgt auch unmittelbar aus den gerichteten Koszul-Syzygien: Für h∈H liegt (-a₁h,h,0) in J³₀ und sein Θ-Bild ist c₁h; analog für c₂. Mit Z∩K′=0 ist (5) auch nach Quotientierung modulo U injektiv. Insbesondere ist für jedes i die Multiplikation c_i auf H injektiv; c_i² ebenso, da c_i²h=0 koordinatenweise c_ih=0 impliziert. Für jedes nichtnulles h∈H sind h,a₁h,a₂h linear unabhängig (K35a, in G2:89 verwendet). Diese drei Tatsachen genügen für den Frobenius-Schritt in §4.4; die dortige Rechnung benötigt keine Annahme eines perfekten Körpers.

## 1. Vollständige endliche Restliste

**übernommen (Quelle)** — DIM1/DIM2 und die Nichtnegativität aller fünf Defekte (`SlopeDimensionsIntegrated.lean`:55–96; `bestandsaufnahme.md` und `reserve.py`):

\[
x=5r-24m=v+g+2d+2e+h^*,\qquad
5s=3m-8x+10g+15d+15e+5h^*.
\tag{6}
\]

**übernommen (Quelle)** — K39a: s>0 ⇒ v≥2; K39b: s≥2 ⇒ v≥3; P11: bei d=0 und FE gilt s=0 und alle Brent-/Richtungsfehler verschwinden (Ha:480–488 und F52:192–215). Bei d=0 und FE ist auch q=0 (F52:119–122). Yang liefert x≥2 im interessierenden Bereich m≥3. Wegen x≡m (mod 5) sind für einen Verstoß gegen x≥7 in den beiden Restklassen nur x=5 bei m≡0 und x=6 bei m≡1 möglich. Der bisherige Satz 6m≤41x (198/41) beschränkt die Aufzählung exakt auf m≤41, ohne eine experimentelle Abschneidegrenze. Ich verwende ihn nur für diese Endlichkeit; kein Lean-Nachbau.

**übernommen (Quelle)** — Weitere Eingänge aus den bisherigen Antworten:

\[
s\le2(\epsilon+\sigma),\quad
\epsilon\le g+2d,\quad
\sigma\le d+p,\quad 0\le p\le q\le g+d,\quad
B+R\le\epsilon+\sigma,\quad R\le\epsilon.
\tag{7}
\]

**übernommen (Quelle)** — Dreieckszeugenbudget aus `chatgpt-kernungleichung.md` (8)–(9), Diagonalabschätzung aus `chatgpt-p-lambda.md` (24), dazu Q:148,587–595,648–680 und F52:218–244. In Charakteristik 2 gilt für N=n−B:

\[
\begin{aligned}
6N&\le\dim HP_2+q_Y+3\dim(EE|_\Omega)+\delta_T,\\
\dim HP_2&\le\min(n+5v,r-3m-g),\qquad q_Y\le4\nu+h^*,\\
\dim EE&\le2R,\qquad
\dim EE\le2g+3d,\\
0\le\delta_T&\le\min(2v+B,2N).
\end{aligned}
\tag{8}
\]

**hergeleitet (Prosa)** — Die Schranke dim EE≤2g+3d folgt aus EE⊆im u_Brent und `moving_brent_bound` (BM:230–245). In Charakteristik ≠2 gilt das alte quadratische Budget mit Zusatz 0 anstelle von δ_T (Q:435–456). Also ist die schwächere, durch Einsetzen der oberen Schranke für δ_T entstandene Integer-Bedingung aus (8) in jeder Charakteristik zulässig. Im Skript wird δ_T nicht als tatsächliche Nullität fingiert: Nur der maximale zulässige Wert wird eingesetzt. Die geometrischen Ausschlüsse für m≥17 unten brauchen diese schwache quadratische Zusatzbedingung in Charakteristik 2 nicht; für Charakteristik ≠2 benutzen sie im letzten Schritt das alte Budget mit Zusatz 0.

**hergeleitet (Prosa)** — Das Python-Skript in Anhang A enumeriert die fünf Defekte mit DIM1, berechnet s,n exakt über DIM2 und verlangt K39a/K39b/P11, n≤m und dim S≥m. Die Hilfsdimensionen (q,p,ε,σ,ν,B,R) werden ebenfalls vollständig als ganze Zahlen im durch (7) bestimmten Bereich aufgezählt. Es gilt ε+σ≤m, denn H_λ⊆J mit dim J=m, und B+R≤n. Aus (8) werden ausschließlich notwendige Ungleichungen getestet. `NEW False` ist der alte Schrankenfilter; `NEW True` ergänzt die neuen Sätze (12), (15), (16) aus §§2–3. Die Zählwerte `witnesses` zählen nur verträgliche Integer-Siebener, keine Verfahren oder Raumrealisierungen.

**hergeleitet (Prosa)** — Ergebnis für m≥17 (mit der festgelegten Reihenfolge (v,g,d,e,h*,n,s)):

| m | r bei Yang | Rest nach bisherigen Schranken | Rest nach neuem Rangfilter |
|---:|---:|---|---|
| 20 | 97 | (3,0,1,0,0,10,7) | keiner |
| 21 | 102 | (3,0,1,0,1,10,7); (3,1,1,0,0,11,8); (4,0,1,0,0,10,6) | die letzten beiden |
| 25 | 121 | keiner | keiner |
| 26 | 126 | (3,1,1,0,0,14,11) | keiner |
| 30,31,35,36,40,41 | je Yang | keiner | keiner |
| m>41 | — | analytisch ausgeschlossen | analytisch ausgeschlossen |

**hergeleitet (Prosa)** — Die beiden nach dem neuen Rangfilter verbleibenden Profile bei m=21 haben jeweils exakt einen zulässigen Hilfsdimensionen-Siebener:

| Profil | (q,p,ε,σ,ν,B,R) |
|---|---|
| (4,0,1,0,0,10,6) | (1,1,2,2,0,4,0) |
| (3,1,1,0,0,11,8) | (2,2,3,3,0,6,0) |

**hergeleitet (Prosa)** — Diese Sättigung folgt auch unmittelbar aus §§2–3, ohne den schwachen quadratischen Filter. In §4 werden beide Profile ausgeschlossen. Damit sind die beiden ursprünglichen positiven Restklassen für m≥17 vollständig abgearbeitet, vorbehaltlich der unabhängigen Lesung der neuen Argumente.

## 2. Gemeinsame Projektion: erster und zweiter Fehler im selben Budget

**übernommen (Quelle)** — Aus `chatgpt-omega-defekt.md` (4)–(13) und BF:185–266 folgt für a=a_λ, c=c_λ:

\[
R_a=P(aC),\quad \dim R_a\le d,\quad P(cS)\subseteq R_a,\quad
R_\Omega=P(F^\Omega),\quad \dim((R_\Omega+R_a)/R_a)\le g.
\tag{9}
\]

**hergeleitet (Prosa)** — Man kann (9) für die gemeinsame Abrechnung noch konkretisieren. Wähle einen Komplementärraum G mit K′=S⊕G, dim G=g. Setze \(\mathcal R=R_a+P(cG)\). Dann gilt nicht nur dim \(\mathcal R\)≤g+d und P(cK′)⊆\(\mathcal R\), sondern auch

\[
\boxed{R_\Omega\subseteq\mathcal R=R_a+P(cG).}
\tag{10}
\]

**hergeleitet (Prosa)** — Herleitung: Der Dualraum zu V/C ist D=C^⊥ bezüglich der Standardbilinearform. Sei y∈D, das \(\mathcal R\) annihiliert. Dann ay∈D, und für h∈S folgt ⟨cy,h⟩=⟨y,ch⟩=0 aus P(cS)⊆R_a. Ebenso annihiliert cy den Raum G nach Wahl von y. Also cy∈(K′)^⊥. Für die komplementären Brent-Klassen verwende \(T_{out}=\operatorname{span}\{a_i p_k\}_{i,k}\). Nach `FamBrent.lean`:51–60 gilt V=K′⊕T_out, denn a_i p_k≡b_i q_k mod K′ und letztere bilden eine Basis von V/K′. Weiter liegen b p_k,b₀p_k in K′. Aus y,ay∈D und a_iK′⊆C folgt

\[
\langle cy,a_i p_k\rangle
=\langle a_i y,bp_k\rangle-\langle a_i ay,b_0p_k\rangle=0.
\tag{11}
\]

**hergeleitet (Prosa)** — Damit annihiliert cy ganz V, also cy=0. Für die gute Richtung ist c auf Ω invertierbar und daher y|_Ω=0. Das bedeutet genau, dass jedes y im Annihilator von \(\mathcal R\) auch R_Ω annihiliert. Endlichdimensionale Dualität liefert (10). Bei g=0 ist G=0 und (10) ist die verlangte Fassung R_Ω⊆R_a. Gegenüber der bloßen Quotientendimension in (9) liegt jetzt auch für g>0 der gemeinsame konkrete Zielraum vor.

**übernommen (Quelle)** — `directional_projected` (Aufruf in BM:264–272) liefert P(b₀ im u_λ)⊆P(cK′)⊆\(\mathcal R\); für W_λ⊆F^Ω gilt P(b₀W_λ)⊆R_Ω⊆\(\mathcal R\).

**hergeleitet (Prosa)** — Beide Bilder liegen folglich im selben Raum

\[
\mathcal X_\lambda=\{u\in S:P(b_0u)\in\mathcal R\},\qquad
\dim\mathcal X_\lambda\le d+\dim\mathcal R\le g+2d,
\]

\[
\boxed{\operatorname{im}u_\lambda+W_\lambda\subseteq\mathcal X_\lambda,\qquad \nu+\sigma\le g+2d.}
\tag{12}
\]

**hergeleitet (Prosa)** — Die letzte Abschätzung ist Rank-Nullity der Restriktion \(\mathcal X_\lambda\to F^Y\): Ihr Kern enthält W_λ, ihr Rang ist mindestens ν. Das Budget darf nicht als ε+σ≤g+2d missverstanden werden: Ein Paarbild kann beide Koordinaten desselben Raumes unabhängig verwenden. Der tatsächlich legitime Gewinn ist ν+σ≤g+2d und die gemeinsame Rauminklusion. Setzt σ=g+2d ein, folgen ν=0, W_λ=S∩U=\(\mathcal X_\lambda\); falls auch ε=g+2d, dann im u_λ=W_λ. Denn dim(S∩U)≤d+q≤g+2d durch Rank-Nullity von P∘mul(b₀) auf S∩U. Sättigt zugleich q=g+d, gilt \(\mathcal R=R_\Omega\) in (10), unabhängig von der Wahl des Komplements G. Dies ist genau die Struktur der beiden m=21-Profile.

## 3. Neue gemeinsame Abrechnung über den Kern von ψ

**hergeleitet (Prosa)** — Setze T=V₀∩E und t=dim T. Dann gilt t≥max(0,s−B). Für h∈E folgt aus (3) w_i(h)=b₀u_i(h), da c_i auf Y null ist. Weil w_i(h)∈K′ und u_i(h)∈S, folgt unabhängig von der Charakteristik

\[
\boxed{u_i(E)\subseteq A=S\cap L_0,\qquad \dim EE\le d.}
\tag{13}
\]

**hergeleitet (Prosa)** — Dies verschärft das Dreieckszeugenbudget (8) von 3 dim EE≤6R auf 3 dim EE≤3 min(d,2R), ohne eine neue Nullitätsannahme. Wichtiger ist aber die folgende direkte Abrechnung, die den Dreieckszeugen umgeht. Für h∈V₀ liegen a_i h∈H. Aus (2) folgt auf Ω

\[
\psi(a_i h)=a_i\psi(h)+u_i(h)|_\Omega-c_i h.
\tag{14}
\]

**hergeleitet (Prosa)** — Für h∈T ist ψ(h)=0. Die beiden Bilder c₁T,c₂T sind nach (5) unabhängig und liegen in Z⊆F^Ω, auch modulo U. Bezeichne den Quotienten F^Ω/U mit Q_U. Die Abbildung T²→Q_U, (h₁,h₂)↦[c₁h₁+c₂h₂] ist injektiv. Nach (14) liegt ihr Bild in der Summe des Bildes von \(\mathcal B\) und der beiden projizierten ersten Fehlerbilder von T. Diese Fehlerbilder liegen nach (13) im projizierten EE; ihre Summe hat Rang höchstens min(d,2R). Zudem ist der Rang von u_i(T)|_Ω modulo U höchstens rk(u_i|_Y:T→F^Y)≤ν: Wenn der Y-Anteil null ist, ist u_i(h)∈K′ auf Ω getragen, also in U. Somit kostet die Summe höchstens 2ν Dimensionen. Daraus folgt

\[
\boxed{2t\le B+\min(d,2R,2\nu).}
\tag{15}
\]

**hergeleitet (Prosa)** — Insbesondere

\[
\boxed{2s\le 3B+\min(d,2R,2\nu)\le3(B+R)\le3(\epsilon+\sigma).}
\tag{16}
\]

**hergeleitet (Prosa)** — Der erste Schritt gilt auch für s≤B, dann bereits 2s≤2B. Die übrigen Schritte verwenden nur R≥0 und (7). Der neue Gewinn ist, dass zwei unabhängige c_i-Kopien von T in *einer* Kopie von \(\mathcal B\) und einer kleinen Kopie des Fehlerbudgets unterkommen müssen. Dies ersetzt den früheren Faktor 2 im s-Bound durch den Faktor 3/2. Mit (7) ergibt sich s≤3g+6d. Als unmittelbare Nebenfolge (kein Lean-Auftrag) liefert DIM2 die schärfere Steigung

\[
3m\le8x+5g+15d-15e-5h^*\le\tfrac{31}{2}x,
\qquad 150m\le31r.
\tag{17}
\]

**hergeleitet (Prosa)** — Das kritische Profil m=20 hat s=7 und g+2d=2. Aus (16) folgt 14≤3(ε+σ)≤12, Widerspruch. Dasselbe Argument schließt das erste m=21-Profil (s=7,g=0,d=1) aus. Das m=26-Profil hat s=11,g=1,d=1; (16) liefert 22≤18, Widerspruch. Dies sind rein symbolische Ausschlüsse, keine Behauptungen über ein Suchergebnis einer Brent-Zerlegung.

## 4. Die beiden verbleibenden Profile m=21

### 4.1 Sättigung aller relevanten Dimensionen

**hergeleitet (Prosa)** — Fall A: (v,g,d,e,h*,n,s)=(4,0,1,0,0,10,6). Dann liefert (16) die Gleichheitskette

\[
12=2s\le3B+2R\le3(B+R)\le3(\epsilon+\sigma)\le12.
\tag{18}
\]

**hergeleitet (Prosa)** — Daher R=0, B=4, ε=σ=2. Aus (12) folgt ν=0. Aus σ≤d+p≤d+q≤2 folgt p=q=1. Wegen (15) ist 2t≤B=4, während t≥s−B=2; also t=2. Da R=0 und λ gut, verschwinden u₁,u₂ auf E. Für beide Richtungen gilt u_i(H)⊆U wegen ν=0. Die Eigenschaften gelten für jede gute konstante Richtung.

**hergeleitet (Prosa)** — Fall B: (v,g,d,e,h*,n,s)=(3,1,1,0,0,11,8). Wenn σ≤2, dann ε+σ≤3+2=5 und (16) gäbe 16≤15. Daher σ=3. Aus (12) folgt ν=0. Mit (16) in seiner ersten Fassung gilt 16≤3B, also B≥6. Andererseits B+R≤ε+σ≤6, also B=6, R=0, ε=3. Aus σ≤d+p≤d+q≤3 folgt p=q=2. Weiter ist 2≤t≤3, da t≥s−B und (15) liefert 2t≤6. Wieder verschwinden u₁,u₂ auf E, liegen u_i(H) in U und ist für jede gute Richtung

\[
W_\lambda=W:=S\cap U=\operatorname{im}u_\lambda,
\qquad \dim W=3.
\tag{19}
\]

**hergeleitet (Prosa)** — Auch in Fall A gilt (19) mit dim W=2. Alle Folgerungen in diesem Unterabschnitt stammen aus dem direkten gemeinsamen Budget, nicht aus einer angenommenen Konstante für δ_T.

**hergeleitet (Prosa)** — In Charakteristik ≠2 sind beide Fälle unmittelbar mit dem alten exakten quadratischen Zeugen ausgeschlossen: R=ν=h*=0, also EE=q_Y=0 und δ=0 im alten Budget (8). Für Fall A ergibt sich 6(n−B)=36>n+5v=30, für Fall B 6(n−B)=30>n+5v=26. Es bleibt daher in den nächsten Unterabschnitten ausschließlich Charakteristik 2. Dort wird keine absolute Schranke für δ_T vorausgesetzt.

### 4.2 Gemeinsame Liftrechnung in Charakteristik 2

**hergeleitet (Prosa)** — Für beide Fälle gelten nun u_i(E)=0, u_i(H)⊆U, t=dim T und \(\psi(a_i x)=c_i x\) für x∈T (14, da 2=0). Setze

\[
\mathcal B_T=c_1T+c_2T\subseteq\mathcal B,\quad
\dim\mathcal B_T=2t,\quad \mathcal B_T\subseteq Z,\qquad
\mathcal M=c_1H+c_2H\subseteq Z.
\tag{20}
\]

**hergeleitet (Prosa)** — (5) identifiziert \(\mathcal M/\mathcal B_T\) mit (H/T)². Wegen Z∩U=0 injiziert dieser Raum in V/(U+\(\mathcal B_T\)). Definiere darin den gemeinsamen Rest

\[
L=\big((\mathcal B+U)/(\mathcal B_T+U)\big)
 \cap\big((\mathcal M+U)/(\mathcal B_T+U)\big),
\tag{21}
\]

**hergeleitet (Prosa)** — und identifiziere ihn über (5) mit einem Unterraum von (H/T)². Insbesondere dim L≤B−2t. Für x∈T schreibe A_i x=[a_i x]∈H/T. Die A_i sind injektiv: Falls a_i x∈T, folgt 0=ψ(a_i x)=c_i x, also x=0 nach (5). Ihre beiden Bilder sind sogar unabhängig, weil ψ(a₁x+a₂y)=c₁x+c₂y.

**hergeleitet (Prosa)** — Sei h∈V₀ mit ψ(h)=c₁x+c₂y für x,y∈T. Dann gibt es e∈E mit

\[
h=a_1x+a_2y+e.
\tag{22}
\]

**hergeleitet (Prosa)** — Setze (22) in (14) ein. In Charakteristik 2 verschwinden die beiden jeweils gleichen Diagonalterme. Man erhält, als nullfortgesetzte Gleichungen auf Ω,

\[
\begin{aligned}
\psi(a_1h)&=u_1(h)+c_1(e+a_2y)+c_2a_1y,\\
\psi(a_2h)&=u_2(h)+c_1a_2x+c_2(e+a_1x).
\end{aligned}
\tag{23}
\]

**hergeleitet (Prosa)** — Hier darf u_i(h) ohne Ω-Restriktion geschrieben werden, da u_i(H)⊆U. Alle c_i-Produkte haben ebenfalls Träger in Ω, und e,a_i x,a_i y liegen in H. Die linken Seiten gehören zu \(\mathcal B\), die u_i-Terme zu U. Quotientieren nach (21) liefert daher die zwei Vektoren im selben Raum L⊆(H/T)²:

\[
\boxed{([e]+A_2y,A_1y)\in L,\qquad (A_2x,[e]+A_1x)\in L.}
\tag{24}
\]

**hergeleitet (Prosa)** — Dies ist die entscheidende zusätzliche gemeinsame Abrechnung. Die zwei Fehler werden nicht separat abgeschätzt; beide Liftbilder müssen in demselben Quotienten L der Dimension höchstens B−2t liegen.

### 4.3 Ausschluss bei B=2t: Fall A und Fall B mit t=3

**hergeleitet (Prosa)** — In Fall A ist B=4=2t. In Fall B mit t=3 gilt ebenfalls B=6=2t. In beiden Situationen ist \(\mathcal B=\mathcal B_T\) und L=0. Für jedes h∈V₀ existieren deshalb x,y∈T wie in (22). Aus (24) folgen A₁y=A₂x=0, also x=y=0. Damit ψ(h)=0 für jedes h∈V₀. Das erzwingt V₀=T und s=t, im Widerspruch zu s=6,t=2 beziehungsweise s=8,t=3. Fall A und der t=3-Zweig von Fall B fallen ohne jede quadratische Kernschranke in Charakteristik 2.

### 4.4 Fall B mit t=2: Frobenius schließt die letzte Möglichkeit aus

**hergeleitet (Prosa)** — Nun gilt t=2, B=6, s=8, n=11. Daher rk(ψ|_{V₀})=s−t=6=B, also ψ(V₀)=\(\mathcal B\). Für *jedes* Paar (x,y)∈T² kann man folglich einen Lift h∈V₀ mit ψ(h)=c₁x+c₂y wählen. In (24) ist dim L≤B−2t=2. Variation von y zeigt, dass die zweite Koordinatenprojektion von L das zweidimensionale A₁T enthält; Variation von x zeigt dasselbe für die erste Projektion und A₂T. Also ist dim L=2 und beide Projektionen sind injektiv (und haben exakt die genannten Bilder).

**hergeleitet (Prosa)** — Wähle in (24) y=0. Dann ([e],0)∈L, also [e]=0, e∈T. Aus (22) und h,e∈V₀ folgt a₁x∈V₀. Mit x=0 und der zweiten Gleichung erhält man a₂y∈V₀. Damit

\[
\boxed{a_1T,a_2T\subseteq V_0.}
\tag{25}
\]

**hergeleitet (Prosa)** — Ferner liegt der zweidimensionale L im Bild von \(\mathcal B\) modulo U+\(\mathcal B_T\). Da dieses Bild höchstens B−2t=2 Dimensionen besitzt, hat es genau Dimension 2. Folglich \(\mathcal B\cap(U+\mathcal B_T)=\mathcal B_T\). Mit \(\mathcal B_T\cap U=0\) folgt

\[
\boxed{\mathcal B\cap U=0.}
\tag{26}
\]

**hergeleitet (Prosa)** — Wegen (25) liegen a_i²x∈H für x∈T. Mit ψ(a_i x)=c_i x ergibt (14)

\[
\psi(a_i^2x)=a_ic_i x+u_i(a_i x)-c_i a_i x=u_i(a_i x)\in U.
\]

**hergeleitet (Prosa)** — Diese Vektoren liegen zugleich in \(\mathcal B\); (26) liefert ψ(a_i²x)=u_i(a_i x)=0. Daher

\[
\boxed{T+a_1^2T+a_2^2T\subseteq E,\qquad u_i(a_ix)=0\quad(x\in T).}
\tag{27}
\]

**hergeleitet (Prosa)** — Zur gemischten Fehleridentität: Für x∈V₀ kann man u_i(a_j x) mittels (2) ausrechnen, da a_jx∈H. Wegen a_ia_jx=a_ja_ix gilt durch direkte Subtraktion

\[
u_1(a_2x)-u_2(a_1x)=a_2u_1(x)-a_1u_2(x).
\tag{28}
\]

**hergeleitet (Prosa)** — Für x∈T ist die rechte Seite null, weil u_i(E)=0. Zusammen mit (27) und Charakteristik 2 ergibt dies für jede gute konstante Richtung λ

\[
\begin{aligned}
u_\lambda(a_\lambda x)
&=\lambda_1^2u_1(a_1x)+\lambda_1\lambda_2\big(u_1(a_2x)+u_2(a_1x)\big)+\lambda_2^2u_2(a_2x)=0,\\
\psi(a_\lambda x)&=c_\lambda x,\\
w_\lambda(a_\lambda x)&=c_\lambda^2 x.
\end{aligned}
\tag{29}
\]

**hergeleitet (Prosa)** — In der letzten Gleichung wird (3) verwendet. Die Eingabe a_λx liegt nach (25) sogar in V₀ und damit sicher in H_λ. Daraus folgt c_λ²T⊆W_λ. Nach (19) ist W_λ=W derselbe dreidimensionale Raum für jede gute Richtung. Wähle zwei gute Richtungen (1,t₁),(1,t₂), t₁≠t₂. Da c_(1,t_i)²=c₁²+t_i²c₂² und t₁²≠t₂², folgt durch Lösen eines 2×2-Systems

\[
\boxed{c_1^2T+c_2^2T\subseteq W,\qquad\dim W=3.}
\tag{30}
\]

**hergeleitet (Prosa)** — Beide Summanden haben Dimension 2, weil Multiplikation mit c_i² auf H injektiv ist. Also schneiden sie sich nichttrivial. Es existieren h,h′∈T, beide nicht null, mit

\[
c_1^2h=c_2^2h'.
\tag{31}
\]

**hergeleitet (Prosa)** — Wir zeigen jetzt, dass (31) die Diagonalauswertung T³→V injektiv macht, im Widerspruch zu (27). Für h≠0 in T⊆V₀ sind h,a₁h,a₂h in H und unabhängig (K35a). Nach (5) sind die sechs Vektoren

\[
(c_2h,c_2a_1h,c_2a_2h,c_1h,c_1a_1h,c_1a_2h)
\tag{32}
\]

**hergeleitet (Prosa)** — linear unabhängig. Beschränke ihre Spaltenmatrix auf den Träger von h und dividiere jede verbleibende Zeile durch h_t. Die resultierenden sechs Spalten (c₂,c₂a₁,c₂a₂,c₁,c₁a₁,c₁a₂) besitzen weiterhin Rang sechs. Ein nichtverschwindender 6×6-Minor bleibt bei koordinatenweiser Quadrierung nichtverschwindend: Die Determinante der quadrierten Matrix ist das Quadrat der ursprünglichen Determinante. Anschließendes Multiplizieren der Zeilen mit h_t und Nullfortsetzung liefert die Unabhängigkeit von

\[
(c_2^2h,c_2^2a_1^2h,c_2^2a_2^2h,c_1^2h,c_1^2a_1^2h,c_1^2a_2^2h).
\tag{33}
\]

**hergeleitet (Prosa)** — Insbesondere sind h,h′ in (31) unabhängig: Wäre h′=αh, ergäbe (31) eine nichttriviale Relation zwischen der ersten und vierten Spalte von (33). Somit bilden h,h′ eine Basis des zweidimensionalen T. Angenommen, die Diagonalauswertung von T³ hätte einen nichtnullen Kernvektor. In dieser Basis wäre das eine Relation

\[
(f_0+f_1a_1^2+f_2a_2^2)h+(g_0+g_1a_1^2+g_2a_2^2)h'=0
\tag{34}
\]

**hergeleitet (Prosa)** — mit nicht sämtlich nullen Koeffizienten. Multiplikation mit c₂² und Einsetzen von (31) ergibt aber genau eine Relation der sechs unabhängigen Spalten (33). Alle Koeffizienten müssen null sein. Widerspruch. Damit ist die Diagonalauswertung auf T³ injektiv, also

\[
\dim(T+a_1^2T+a_2^2T)=6.
\tag{35}
\]

**hergeleitet (Prosa)** — Nach (27) liegt dieser Raum in E, während dim E=n−B=11−6=5. Das ist der abschließende Widerspruch. Der letzte Zweig von Fall B fällt. Der Frobenius-Schritt benutzt keinen Übergang zu einem perfekten Körper, keine Division durch c_i und keine zweite gewöhnliche Ableitung. Er beruht ausschließlich auf (5), K35a, der zweidimensionalen Schnittrelation (31) und der Charakteristik 2.

## 5. Kleinere m und konkrete Rechnerstruktur

**hergeleitet (Prosa)** — Die Aufzählung betrifft alle m≥3 in den beiden Restklassen, nicht nur den Bereich des Satzes m≥17. Für die kleineren m bleiben unter dem neuen Integer-Filter die folgenden Profile. Die Tabelle gibt genau den Umfang dieser Filter an, nicht den gesamten Stand der jeweiligen gesonderten kleinen Ranguntersuchung. Andere repospezifische Ausschlüsse für m=10,11,15,16 sind nicht zusätzlich eingelesen oder übernommen worden.

| m | r | Übrig nach den hier verwendeten Filtern |
|---:|---:|---|
| 5 | 25 | (0,0,0,0,5,0,0); (1,0,0,1,2,1,0); (1,0,1,0,2,1,0); (1,1,0,0,3,1,0); (2,1,0,1,0,2,0); (2,1,1,0,0,2,0); (2,2,0,0,1,2,0) |
| 6 | 30 | (0,0,0,0,6,0,0); (1,0,0,1,3,1,0); (1,0,1,0,3,1,0); (1,1,0,0,4,1,0); (2,0,0,2,0,2,0); (2,0,1,1,0,2,0); (2,0,2,0,0,2,0); (2,1,0,1,1,2,0); (2,1,1,0,1,2,0); (2,2,0,0,2,2,0); (2,2,1,0,0,3,1) |
| 10 | 49 | (3,0,0,0,2,3,0); (3,0,1,0,0,4,1); (4,1,0,0,0,4,0) |
| 11 | 54 | (3,0,0,0,3,3,0); (3,0,1,0,1,4,1); (3,1,1,0,0,5,2); (4,0,0,1,0,4,0); (4,0,1,0,0,4,0); (4,1,0,0,1,4,0) |
| 15 | 73 | (3,0,1,0,0,7,4) |
| 16 | 78 | (3,0,1,0,1,7,4); (3,1,1,0,0,8,5); (4,0,1,0,0,7,3); (6,0,0,0,0,6,0) |

**offen** — Keiner der in dieser Tabelle aufgelisteten Integer-Kandidaten ist hier als tatsächlich realisierbare Zerlegung ausgewiesen. Insbesondere ist die Forderung eins über Yang für die sehr kleinen m=5,6 kein Ziel dieses Ausschlussarguments; die Tabelle dokumentiert nur das Verhalten der Schranken. Für m=10,11,15,16 verbleibt separate Arbeit. Der positive d=1-Fall bei m=15 hat s=4 und B∈{3,4}; derselbe positive Fall bei m=16 mit v=3,g=0 ebenso. Anders als bei m=21 erzwingt der neue Rangfilter nicht überall die Sättigung σ=g+2d, ν=0 und R=0. Daher darf die Liftrechnung von §4 nicht ungeprüft auf diese Fälle angewandt werden.

**hergeleitet (Prosa)** — Ein exakter Rechner kann die verbleibenden kleinen Profile wie folgt prüfen. Eingabe: alle r Tripel (α,β,γ) über einem exakt spezifizierten Körper, mit α=(A_i,B_i)_{i=0,1,2}, β=(p_k,q_k)_{k=1,...,m}, γ∈F^{3m}. Zunächst die vollständige Tensoridentität prüfen. Scherung/Nor­mierung über k(z): C_t^{norm}=A_{0t}+zB_{0t}≠0, a_{it}=(A_{it}+zB_{it})/C_t^{norm}, b_{it}=B_{it}/C_t^{norm}; Q=q−zp, Gamma-Spalten mit C_t^{norm} multiplizieren. FE exakt als Gleichheit rationaler a-Punkte und gegebenenfalls Gleichheit der Alpha-Formen oder Rang 1 beider Formen prüfen. Keine Spezialisierung in z als Ersatz für den generischen Rang.

**hergeleitet (Prosa)** — Raumkonstruktion durch Gauß-Elimination: K′=ker W_out, C=colspan[K′,diag(a₁)K′,diag(a₂)K′], J=im Q, π(Qξ)=pξ, H=J∩a₁⁻¹J∩a₂⁻¹J, V₀=H∩a₁⁻¹H∩a₂⁻¹H. S=colspan[J,a₁J,a₂J], J³₀=ker[(j₀,j₁,j₂)↦j₀+a₁j₁+a₂j₂] auf J³, Z=Θ(J³₀), Θ(j)=Σ b_i j_i, A=S∩L₀. Ω aus c_i und U=K′∩F^Ω. Prüfe (1), (5), DIM1/DIM2 und das exakte Zielprofil. Bestimme Komplement G von S in K′ und eine Quotientenmatrix P mit Kern C.

**hergeleitet (Prosa)** — Für jede gute Richtung λ (vorzugsweise λ=(1,L) mit zusätzlicher Transzendenz L im Konstantenkörper, oder exakte konstante Wahl mit GoodDirection-Kontrolle) berechne H_λ und die Matrizen von u_λ,w_λ aus (2). Bestimme W_λ=w_λ(ker u_λ), die Hilfsgrößen (q,p,ε,σ,ν,B,R) und die Basen von E,T, \(\mathcal B\), EE. Das Skript `witnesses(m,pr,True)` im Anhang liefert sämtliche noch zulässigen Siebener; jeder konkrete Datensatz muss einen davon treffen. Prüfe die neuen Inklusionen und Rank-Differenzen direkt:

\[
\begin{gathered}
R_a=\operatorname{colspan}(P\operatorname{diag}(a)C),\quad
\mathcal R=\operatorname{colspan}[P\operatorname{diag}(a)C\mid P\operatorname{diag}(c)G],\quad
R_\Omega=\operatorname{colspan}(P I_\Omega),\\
R_\Omega\subseteq\mathcal R,\quad P(b_0\operatorname{im}u_\lambda),P(b_0W_\lambda)\subseteq\mathcal R,\quad
u_i(E)\subseteq A,\\
\operatorname{rk}[c_1T\mid c_2T\mid U]-\dim U=2t,\quad
2t\le B+\min(d,2R,2\nu).
\end{gathered}
\tag{36}
\]

**hergeleitet (Prosa)** — Die Quotientenmatrix für F^Ω/U ist gesondert zu bilden. Zusätzlich gilt als einfacher notwendiger Strukturtest

\[
\sigma\le\dim(S\cap U)\le d+q,\qquad \dim U\le g+d+q.
\tag{37}
\]

**hergeleitet (Prosa)** — Zur letzten Ungleichung: Schreibe C_Y, K′_Y für die jeweiligen Restriktionen auf Y. Aus V=C+b₀K′ folgt F^Y=C_Y+b₀K′_Y. Also |Y|≤dim C_Y+dim K′_Y. Wegen dim(C∩F^Ω)=|Ω|−q, dim K′=r−3m, dim C=dim K′+ρ+d, ρ=3m−dim S, ist die Differenz dim C_Y+dim K′_Y−|Y| exakt g+d+q−dim U. Nichtnegativität ergibt (37).

**hergeleitet (Prosa)** — Für Charakteristik 2 zusätzlich die sechs Spaltenblöcke der quadratischen Auswertung auf E berechnen und den Dreieckszeugen aus der Vorarbeit prüfen. D_* ist der Kern der gestapelten Matrix der vier Bedingungen

\[
\begin{gathered}
h_0+a_1^2h_1+a_2^2h_2=0,\quad u_1(h_1)|_\Omega=0,\quad u_2(h_2)|_\Omega=0,\\
u_{Brent}(h_0,a_1h_1,a_2h_2)=0,\qquad (h_0,h_1,h_2)\in E^3.
\end{gathered}
\tag{38}
\]

**hergeleitet (Prosa)** — Insbesondere die tatsächliche Nullität δ_T berechnen, nicht den im Integer-Skript eingesetzten oberen Wert. Für die verbliebenen kleinen positiven Profile ist ein nützlicher gezielter Filter: Falls R=0, ν=0 und B=2t eintreten, gilt der Ausschluss aus §4.3 auch dort, sofern s>t. Falls R=0, ν=0, ψ(V₀)=\(\mathcal B\) und B−2t=t=2 eintreten, erzwingt die Liftrechnung (25)–(27) a_iT⊆V₀ und a_i²T⊆E. Falls zusätzlich W_λ ein fester Raum der Dimension höchstens 3 für alle guten λ ist, folgt aus (29)–(35) dim E≥6. Diese Bedingungen sind konkret durch Basismatrizen und Ränge testbar; sie werden nicht für sämtliche kleinen Profile vorausgesetzt.

**offen** — Es wurde keine Brent-Zerlegung für die verbleibenden kleinen Profile gesucht oder gefunden. Die vollständige neue Aussage für m≥17 hängt von der unabhängigen Prüfung der gemeinsamen Projektion (10), des Rangfilters (15) und insbesondere der Lift-/Frobeniusrechnung (23)–(35) ab. Die allgemeine starke Kernungleichung mit absolutem Zusatz ≤3 sowie die stärkere Steigung 606/125 werden hier nicht beansprucht.

## Anhang A — Vollständiger Python-Lauf

**hergeleitet (Prosa)** — Python 3, ausschließlich Standardbibliothek und ganze Zahlen. `h` im Skript ist h*, `B` ist b_E, `R` ist r_E. Die Hilfsdimensionen in der Ausgabe stehen in der Reihenfolge (q,p,eps,sig,nu,B,R). Das Skript ist eigenständig ausführbar. Der zweite Durchlauf fügt ausschließlich die hier symbolisch hergeleiteten numerischen Filter hinzu; die letzten m=21-Ausschlüsse sind die zusätzlichen Prosaargumente des §4 und werden nicht als Computerrechnung ausgegeben.

```python
from itertools import product

def profiles(m):
    x=5+m%5
    r=(24*m+x)//5
    for v,g,d,e in product(range(x+1),repeat=4):
        h=x-v-g-2*d-2*e
        if h<0: continue
        z=3*m-8*x+10*g+15*d+15*e+5*h
        if z<0 or z%5: continue
        s=z//5;n=s+v
        if (s>0 and v<2) or (s>=2 and v<3): continue
        if d==0 and s!=0: continue
        if n>m or r-3*m-g<m: continue
        yield v,g,d,e,h,n,s

def witnesses(m,pr,new):
    v,g,d,e,h,n,s=pr
    x=5+m%5;r=(24*m+x)//5
    cap=g+2*d
    for q,p,eps,sig in product(range(g+d+1),range(g+d+1),range(cap+1),range(cap+1)):
        if d==0 and (q or p or eps or sig): continue
        if p>q or sig<p or sig>d+p or eps+sig>m or s>2*(eps+sig):continue
        for nu,B,R in product(range(eps+1),range(n+1),range(eps+1)):
            if B+R>min(n,eps+sig):continue
            delta=min(2*v+B,2*(n-B))
            hp=min(n+5*v,r-3*m-g)
            ee=min(2*R,2*g+3*d)
            if new:
                if nu+sig>cap:continue
                ee=min(ee,d)
                if 2*max(0,s-B)>B+min(ee,2*nu):continue
            if 6*(n-B)>hp+4*nu+h+3*ee+delta:continue
            yield q,p,eps,sig,nu,B,R

def main():
    # 6m <= 41x and x <= 6 imply m <= 41.
    # The only bad lengths are x=5 or x=6 in the two residues.
    for new in (False,True):
        print('NEW',new)
        failures=[]
        for m in range(3,42):
            if m%5 not in (0,1):continue
            out=[]
            for pr in profiles(m):
                ws=list(witnesses(m,pr,new))
                if ws:out.append((pr,ws))
            if out:failures.append(m)
            print('m=',m,'r=',(24*m+5+m%5)//5,'profiles=',len(out))
            for pr,ws in out:
                print(' ',pr,'witnesses=',len(ws))
                if m>=17 and new:print('   ',ws)
        print('remaining m:',failures)
if __name__=='__main__':main()
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe des tatsächlichen Laufs:

```text
NEW False
m= 5 r= 25 profiles= 7
  (0, 0, 0, 0, 5, 0, 0) witnesses= 1
  (1, 0, 0, 1, 2, 1, 0) witnesses= 1
  (1, 0, 1, 0, 2, 1, 0) witnesses= 100
  (1, 1, 0, 0, 3, 1, 0) witnesses= 1
  (2, 1, 0, 1, 0, 2, 0) witnesses= 1
  (2, 1, 1, 0, 0, 2, 0) witnesses= 613
  (2, 2, 0, 0, 1, 2, 0) witnesses= 1
m= 6 r= 30 profiles= 11
  (0, 0, 0, 0, 6, 0, 0) witnesses= 1
  (1, 0, 0, 1, 3, 1, 0) witnesses= 1
  (1, 0, 1, 0, 3, 1, 0) witnesses= 100
  (1, 1, 0, 0, 4, 1, 0) witnesses= 1
  (2, 0, 0, 2, 0, 2, 0) witnesses= 1
  (2, 0, 1, 1, 0, 2, 0) witnesses= 171
  (2, 0, 2, 0, 0, 2, 0) witnesses= 1363
  (2, 1, 0, 1, 1, 2, 0) witnesses= 1
  (2, 1, 1, 0, 1, 2, 0) witnesses= 637
  (2, 2, 0, 0, 2, 2, 0) witnesses= 1
  (2, 2, 1, 0, 0, 3, 1) witnesses= 2238
m= 10 r= 49 profiles= 3
  (3, 0, 0, 0, 2, 3, 0) witnesses= 1
  (3, 0, 1, 0, 0, 4, 1) witnesses= 218
  (4, 1, 0, 0, 0, 4, 0) witnesses= 1
m= 11 r= 54 profiles= 6
  (3, 0, 0, 0, 3, 3, 0) witnesses= 1
  (3, 0, 1, 0, 1, 4, 1) witnesses= 218
  (3, 1, 1, 0, 0, 5, 2) witnesses= 1136
  (4, 0, 0, 1, 0, 4, 0) witnesses= 1
  (4, 0, 1, 0, 0, 4, 0) witnesses= 220
  (4, 1, 0, 0, 1, 4, 0) witnesses= 1
m= 15 r= 73 profiles= 1
  (3, 0, 1, 0, 0, 7, 4) witnesses= 110
m= 16 r= 78 profiles= 4
  (3, 0, 1, 0, 1, 7, 4) witnesses= 126
  (3, 1, 1, 0, 0, 8, 5) witnesses= 662
  (4, 0, 1, 0, 0, 7, 3) witnesses= 169
  (6, 0, 0, 0, 0, 6, 0) witnesses= 1
m= 20 r= 97 profiles= 1
  (3, 0, 1, 0, 0, 10, 7) witnesses= 6
m= 21 r= 102 profiles= 3
  (3, 0, 1, 0, 1, 10, 7) witnesses= 8
  (3, 1, 1, 0, 0, 11, 8) witnesses= 151
  (4, 0, 1, 0, 0, 10, 6) witnesses= 35
m= 25 r= 121 profiles= 0
m= 26 r= 126 profiles= 1
  (3, 1, 1, 0, 0, 14, 11) witnesses= 5
m= 30 r= 145 profiles= 0
m= 31 r= 150 profiles= 0
m= 35 r= 169 profiles= 0
m= 36 r= 174 profiles= 0
m= 40 r= 193 profiles= 0
m= 41 r= 198 profiles= 0
remaining m: [5, 6, 10, 11, 15, 16, 20, 21, 26]
NEW True
m= 5 r= 25 profiles= 7
  (0, 0, 0, 0, 5, 0, 0) witnesses= 1
  (1, 0, 0, 1, 2, 1, 0) witnesses= 1
  (1, 0, 1, 0, 2, 1, 0) witnesses= 82
  (1, 1, 0, 0, 3, 1, 0) witnesses= 1
  (2, 1, 0, 1, 0, 2, 0) witnesses= 1
  (2, 1, 1, 0, 0, 2, 0) witnesses= 512
  (2, 2, 0, 0, 1, 2, 0) witnesses= 1
m= 6 r= 30 profiles= 11
  (0, 0, 0, 0, 6, 0, 0) witnesses= 1
  (1, 0, 0, 1, 3, 1, 0) witnesses= 1
  (1, 0, 1, 0, 3, 1, 0) witnesses= 82
  (1, 1, 0, 0, 4, 1, 0) witnesses= 1
  (2, 0, 0, 2, 0, 2, 0) witnesses= 1
  (2, 0, 1, 1, 0, 2, 0) witnesses= 136
  (2, 0, 2, 0, 0, 2, 0) witnesses= 1154
  (2, 1, 0, 1, 1, 2, 0) witnesses= 1
  (2, 1, 1, 0, 1, 2, 0) witnesses= 518
  (2, 2, 0, 0, 2, 2, 0) witnesses= 1
  (2, 2, 1, 0, 0, 3, 1) witnesses= 1226
m= 10 r= 49 profiles= 3
  (3, 0, 0, 0, 2, 3, 0) witnesses= 1
  (3, 0, 1, 0, 0, 4, 1) witnesses= 95
  (4, 1, 0, 0, 0, 4, 0) witnesses= 1
m= 11 r= 54 profiles= 6
  (3, 0, 0, 0, 3, 3, 0) witnesses= 1
  (3, 0, 1, 0, 1, 4, 1) witnesses= 95
  (3, 1, 1, 0, 0, 5, 2) witnesses= 430
  (4, 0, 0, 1, 0, 4, 0) witnesses= 1
  (4, 0, 1, 0, 0, 4, 0) witnesses= 162
  (4, 1, 0, 0, 1, 4, 0) witnesses= 1
m= 15 r= 73 profiles= 1
  (3, 0, 1, 0, 0, 7, 4) witnesses= 10
m= 16 r= 78 profiles= 4
  (3, 0, 1, 0, 1, 7, 4) witnesses= 10
  (3, 1, 1, 0, 0, 8, 5) witnesses= 68
  (4, 0, 1, 0, 0, 7, 3) witnesses= 40
  (6, 0, 0, 0, 0, 6, 0) witnesses= 1
m= 20 r= 97 profiles= 0
m= 21 r= 102 profiles= 2
  (3, 1, 1, 0, 0, 11, 8) witnesses= 1
    [(2, 2, 3, 3, 0, 6, 0)]
  (4, 0, 1, 0, 0, 10, 6) witnesses= 1
    [(1, 1, 2, 2, 0, 4, 0)]
m= 25 r= 121 profiles= 0
m= 26 r= 126 profiles= 0
m= 30 r= 145 profiles= 0
m= 31 r= 150 profiles= 0
m= 35 r= 169 profiles= 0
m= 36 r= 174 profiles= 0
m= 40 r= 193 profiles= 0
m= 41 r= 198 profiles= 0
remaining m: [5, 6, 10, 11, 15, 16, 21]
```

## Bilanz

| Frage | Ergebnis | Offene Stelle |
|---|---|---|
| (1) Alte Restliste | **hergeleitet (Prosa, Python):** im Bereich m≥17, m≡0,1 genau fünf Profile für m=20,21,26. Endlichkeit folgt analytisch aus 6m≤41x. | Keine künstliche obere Suchgrenze. Kleinere m siehe §5. |
| (2) Gemeinsame Projektion | **hergeleitet (Prosa):** R_Ω⊆R_a+P(cG), beide Fehler im selben Urbildraum; ν+σ≤g+2d. | Kein allgemeiner Schluss ε+σ≤g+2d. |
| (2) Ranggewinn | **hergeleitet (Prosa):** 2 dim(V₀∩E)≤B+min(d,2R,2ν); 2s≤3(ε+σ). m=20,26 und ein m=21-Profil fallen. Nebenfolge 150m≤31r. | Unabhängige Prüfung und gegebenenfalls spätere Formalisierung. |
| (2) Letzte m=21-Profile | **hergeleitet (Prosa):** Sättigung, gemeinsame Liftmatrix, dann Frobenius. Alle m=21-Profile fallen in jeder Charakteristik. | Besonders (23)–(35) gegenlesen. |
| (3) Kleinere Restprofile | **hergeleitet (Prosa, Python):** vollständige Liste für m=5,6,10,11,15,16; konkrete exakte Raum- und Matrixprüfungen (36)–(38). | **offen:** vollständiger Ausschluss der verbleibenden kleinen Profile, keine Brent-Suche durchgeführt. |
| Ziel für m≥17 | **hergeleitet (Prosa):** 24m+7≤5r für m≡0,1 im SC/FE-Rahmen und damit über die vorhandene Rahmen-/Rangbrücke für jeden Körper. | Unabhängige Gegenlesung; kein Lean-Lauf und kein Projektstatus. |
| Stärkere Kernungleichung | **offen:** absoluter Zusatz ≤3 und Steigung 606/125. | Weitergehende Kontrolle von δ_T bzw. weiterer gemeinsamer Ranggewinn. |
