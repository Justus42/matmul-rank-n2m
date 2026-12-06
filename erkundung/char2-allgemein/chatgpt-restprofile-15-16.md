Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Fünfte Antwort von ChatGPT im Fenster der Restprofile, von Justus übergeben.

# Folgeuntersuchung zu den fünf Restprofilen m = 15, 16

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, main, gelesener SHA `2b076f12bde90a1f32b99a10ed5c56d8254f98af`. Ausgangspunkt: `erkundung/char2-allgemein/chatgpt-restprofile.md`, die bisherigen eigenen Untersuchungen zur Kernungleichung und zum Ω-Defekt, sowie `erkundung/steigung-150-31/lean/paket-14/bericht-14.md`. Aus Paket 14 wurden insbesondere `SlopeRestProfiles.lean:125–199`, `SlopeTwentyOne.lean:150–373` herangezogen; ferner die bereits benutzten Definitionen in `lean/YangBounds/FamDefs.lean:42–65`, `paket-6/SlopeGrowthTwo.lean:80–169,249–339,400–450` und `paket-3/SlopeQuadratic.lean:148–190`. Die Paketpfade sind relativ zu `erkundung/steigung-150-31/lean/`. Laut Bericht trägt die frühere §4.3 charakteristikfrei; in §4.4 sind zwei Richtungen für den Ausschluss nicht nötig. Kein erneuter Lean-Lauf, keine Repo-Änderung, keine Suche nach konkreten Brent-Zerlegungen.

**hergeleitet (Prosa)** — Vier Profile fallen charakteristikfrei: beide mit (n,s)=(7,4), das mit (8,5) und der Null-Defekt-Fall (6,0). Der verbleibende Fall ist C16=(4,0,1,0,0,7,3). Der Ausschluss der ersten drei benutzt kubische Unabhängigkeit und eine zweite Innenraumstufe; der Ausschluss des Null-Defekt-Falls benutzt eine neue Koszul-Abrechnung. Für C16 ergeben sich weitere notwendige Strukturen, nicht ein vollständiger Ausschluss. Der Anhang enthält die vollständige ausgeführte Python-Aufzählung; sie zählt kompatible Hilfsdimensionen, nicht tatsächliche Verfahren.

## 0. Notation und vorhandene Eingänge

**übernommen (Quelle)** — Profile in Reihenfolge (v,g,d,e,h*,n,s). Im bewegten Rahmen F=k(z) sei V=F^r, a=(1,a₁,a₂), c_i=b_i−a_i b₀; alle Vektorprodukte sind koordinatenweise. Ω ist der Rang-2-Träger, Y sein Komplement. K′=ker W_out, C=K″, P:V→V/C, J=im Q, S=JP₁, H={h∈J:a₁h,a₂h∈J}, V₀={h∈H:a₁h,a₂h∈H}. Es seien U=K′∩F^Ω, L₀=K′∩ker(P∘mul(b₀)), A=S∩L₀. Dabei bezeichnet WP_j (für einen Raum W) den Raum aller Polynom-Multiplikate bis Grad j in a₁,a₂; äquivalent homogen vom Grad j in X₀,X₁,X₂ mit X₀=1. Das Quotientenmap P ohne Index ist davon verschieden. Es gelten

\[
\begin{gathered}
n=\dim H,\quad s=\dim V_0,\quad v=n-s,\quad \dim A=d,\quad \dim K'-\dim S=g,\\
\rho=\dim J^3_0=3m-\dim S,\quad Z=\Theta(J^3_0)\subseteq F^\Omega,\quad Z\cap K'=0,\\
\dim C=\dim K'+\rho+d,\quad Z_H=c_1H+c_2H\subseteq Z.
\end{gathered}
\tag{1}
\]

**übernommen (Quelle)** — Die Abbildung (h₁,h₂)↦c₁h₁+c₂h₂ auf H² ist injektiv und bleibt es modulo U bzw. K′ (`c_comb_Kprime` in Paket 14). Für h≠0 in J sind h,a₁h,a₂h unabhängig (K35a); für h≠0 in H sind die sechs quadratischen Multiplikate unabhängig (K35b, `degree_two_independent`). Für jeden W⊆H mit dim W≥2 gilt (`degree_two_growth`)

\[
\dim WP_1\ge\dim W+3.
\tag{2}
\]

**übernommen (Quelle)** — Die gerichteten Fehler auf H_λ=J∩a_λ⁻¹J und die Defektabbildung auf H sind

\[
\begin{aligned}
a_\lambda&=\lambda_1a_1+\lambda_2a_2,\quad c_\lambda=\lambda_1c_1+\lambda_2c_2,\\
u_\lambda(h)&=\pi(a_\lambda h)-a_\lambda\pi(h)+c_\lambda h,\\
w_\lambda(h)&=b_0\pi(a_\lambda h)-b_\lambda\pi(h),\\
b_0u_\lambda(h)-w_\lambda(h)&=c_\lambda(\pi(h)+b_0h),\\
\psi(h)&=(\pi(h)+b_0h)|_\Omega,\quad E=\ker(\psi|_H),\quad \mathcal B=\psi(H),\quad B=b_E=\dim\mathcal B,\\
T&=V_0\cap E,\quad t=\dim T,\quad R=r_E(\lambda)=\operatorname{rk}(u_\lambda|_E).
\end{aligned}
\tag{3}
\]

**übernommen (Quelle)** — Für eine gute Richtung λ: c_λ ist überall auf Ω ungleich null, R und ν dominieren die entsprechenden Ränge der Koordinatenrichtungen (auf E bzw. H). Es seien ε=rk(u_λ), ν=rk(u_λ|_Y), W_λ=w_λ(ker u_λ), σ=dim W_λ, p=dim P(b₀W_λ), q=dim P(F^Ω), EE=u₁(E)+u₂(E). Einschränkungen auf Ω oder Y werden bei Bedarf nullfortgesetzt. Die ersten Fehler liegen in S, W_λ⊆S∩U. Das Paarbild auf H hat Rang B+R, auf H_λ Rang ε+σ. Paket 14 liefert insbesondere

\[
\begin{gathered}
s\le t+B,\quad 2t\le B+\min(d,2R,2\nu),\quad EE\subseteq A,\\
B+R\le\epsilon+\sigma,\quad \epsilon\le g+2d,\quad \sigma\le d+p,\quad p\le q\le g+d,\quad \nu+\sigma\le g+2d. 
\end{gathered}
\tag{4}
\]

**übernommen (Quelle)** — Bei R=ν=0 und B=2t folgt nach Paket 14 s≤t. Bei d=0 und FE verschwinden die Brent-/Richtungsfehler, q=0, s=0 und B=0 (P11 und Rangidentität). In Charakteristik ≠2 gilt ferner σ≤ε−ν. Das bisherige quadratische Budget, mit N=n−B, lautet

\[
6N\le\dim HP_2+q_Y+3\dim(EE|_\Omega)+\delta_T,
\quad q_Y\le4\nu+h^*,\quad \dim HP_2\le\min(n+5v,r-3m-g).
\tag{5}
\]

**übernommen (Quelle)** — In (5) ist δ_T=0 in Charakteristik ≠2 (altes Budget); in Charakteristik 2 ist δ_T die Nullität des früheren Dreieckszeugen (eigene Vorarbeit (8)) und höchstens min(2v+B,2N). Die Dreieckszeugenabschätzung ist hier eine Prosa-Voraussetzung aus der Vorarbeit, nicht als zusätzlicher Lean-Befund von Paket 14 ausgegeben. DIM1/DIM2 gelten in jeder Charakteristik.

## 1. Neue Wachstumsstufe: die drei Profile mit v=3

### 1.1 Zweiter Innenraum und exakte Koszul-Dimension

**hergeleitet (Prosa)** — Setze I={h∈V₀:a₁h,a₂h∈V₀}, w=dim I. (w ist eine Dimension, nicht der zweite gerichtete Fehler.) Die Koszul-Abbildung ist

\[
\Delta(f,g,k)=(a_1f+a_2g,-f+a_2k,-g-a_1k).
\tag{6}
\]

**hergeleitet (Prosa)** — Auf V₀³ liegt das Bild in H³ und im Kern der Summenabbildung H³→HP₁, (j₀,j₁,j₂)↦j₀+a₁j₁+a₂j₂. Der Kern von Δ auf V₀³ besteht exakt aus (a₂h,−a₁h,h) mit h∈I. Daher

\[
\dim HP_1\le 3n-(3s-w)=3v+w,\qquad w\ge n+3-3v\quad(n\ge2).
\tag{7}
\]

**hergeleitet (Prosa)** — Ferner gilt w≥2 ⇒ s≥w+3 nach (2) auf I; w=1 ⇒ s≥3 nach K35a. Die drei quadratischen Multiplikatoren kosten beim Übergang HP₁→HP₂ jeweils höchstens v, denn a_i a_j V₀⊆HP₁. Also dim HP₂≤6v+w. Bei h*=0 ist sogar J³₀=Δ(H³), denn dim Δ(H³)=3n−s=ρ. Dieses Bild liegt in (HP₁)³. Somit ist der Kern der Summenabbildung (HP₁)³→HP₂ exakt J³₀ und

\[
\boxed{\dim HP_2=3\dim HP_1-\rho\quad(h^*=0).}
\tag{8}
\]

### 1.2 Kubische und quartische Unabhängigkeit

**hergeleitet (Prosa)** — Für jedes h≠0 in V₀ sind die zehn kubischen Multiplikate unabhängig. Für jedes h≠0 in I sind die fünfzehn quartischen Multiplikate unabhängig. Die Begründung erweitert K35b, ohne eine Charakteristik auszuschließen. Sei f homogen vom Grad j=3 bzw. j=4 mit f(a)h=0. Im ersten Fall hP₂⊆J, hP₃⊆S; im zweiten hP₃⊆J, hP₄⊆S. Differentiation am bewegten Parameter auf dem Träger von h gibt, da a_i′=c_i und a₀′=0,

\[
 j_i=(\partial_i f)(a)h\in J,\qquad \sum_i a_i j_i=j f(a)h=0,\qquad
 \Theta(j)=\sum_i c_i j_i=-\dot f(a)h\in K'.
\tag{9}
\]

**hergeleitet (Prosa)** — Hier ist j im mittleren Ausdruck auch die Gradzahl; dot f differenziert ausschließlich die Koeffizienten von f. Die Termidentität bleibt außerhalb des Trägers von h null. Weil Θ injektiv auf J³₀ ist und Z∩K′=0, verschwinden alle j_i. Für Grad 3 macht K35b sämtliche partiellen Polynome null, für Grad 4 die gerade erhaltene kubische Unabhängigkeit. Ist die Charakteristik nicht Teiler des Grades, folgt f=0. In Charakteristik 3 bei Grad 3 bleiben nur reine Kuben der Variablen; in Charakteristik 2 bei Grad 4 nur Monome mit geraden Exponenten. Die linearen bzw. quadratischen Evaluationsmatrizen auf dem Träger von h (nach Division jeder Zeile durch h_t) besitzen volle Spaltenränge. Ein nichtverschwindender Minor bleibt unter koordinatenweiser dritter bzw. zweiter Potenz nichtverschwindend: seine Determinante wird kubiert bzw. quadriert. Damit folgt auch in diesen Fällen f=0, ohne Perfektheitsannahme.

\[
\boxed{\dim hP_3=10\ (0\ne h\in V_0),\qquad \dim hP_4=15\ (0\ne h\in I).}
\tag{10}
\]

### 1.3 Ausschluss A15 und A16: (n,s,v)=(7,4,3)

**hergeleitet (Prosa)** — Nach (7) ist w≥1. Wähle 0≠h∈I. Dann hP₁⊆V₀, dim hP₁=3, und hP₂⊆H, dim hP₂=6. Wähle h′∈V₀\hP₁. Angenommen, der Schnitt h′P₁∩hP₂ hätte Dimension ≥2. Dann gibt es unabhängige lineare Formen l₁,l₂ und quadratische Q₁,Q₂ mit l_i(a)h′=Q_i(a)h. Kreuzmultiplikation und (10) ergeben die Polynomidentität l₂Q₁=l₁Q₂. Da die unabhängigen linearen Formen teilerfremd sind, gilt Q_i=l_i L für eine lineare Form L. Somit l₁(a)(h′−L(a)h)=0. Die K35a-Unabhängigkeit für h′−L(a)h∈J erzwingt h′=L(a)h, im Widerspruch zur Wahl von h′. Folglich

\[
\dim H\ge\dim(hP_2+h'P_1)\ge 6+3-1=8>7.
\tag{11}
\]

**hergeleitet (Prosa)** — Beide Profile fallen, unabhängig von d, g, h* oder einer Sättigung in (4).

### 1.4 Ausschluss B16: (n,s,v)=(8,5,3)

**hergeleitet (Prosa)** — Nach (7) ist w≥2. Wähle unabhängige h,h′∈I. Ihre linearen Multiplikaträume liegen beide in V₀, also schneiden sie sich mindestens eindimensional (3+3−5=1). Es existieren nichtnullige lineare Formen l,l′ mit l(a)h=l′(a)h′. Sie sind nicht proportional (K35a auf einer Linearkombination von h,h′). Für jede quadratische Schnittrelation Q(a)h=Q′(a)h′ folgt durch Kreuzmultiplikation (10): l′Q=lQ′. Also Q=lL, Q′=l′L, L linear. Der Schnitt hP₂∩h′P₂ hat damit Dimension höchstens 3. Beide sechsdimensionalen Räume liegen in H. Folglich

\[
\dim H\ge6+6-3=9>8.
\tag{12}
\]

**hergeleitet (Prosa)** — Auch dieses Profil fällt charakteristikfrei ohne die früheren Fehlerbudgets. Insbesondere muss bei diesen drei Profilen keine fehlende Sättigung ersetzt werden; die entscheidende zusätzliche Struktur ist der durch (7) erzwungene Innenraum I.

## 2. Neue gemeinsame Kernabrechnung und Ausschluss D16

### 2.1 Koszul-Repräsentanten der quadratischen Relationen

**hergeleitet (Prosa)** — Erweitere ψ auf ganz J durch ψ_J(j)=(π(j)+b₀j)|Ω. Für h∈H gilt als Identität in F^Ω

\[
\psi_J(a_i h)=a_i\psi(h)+u_i(h)|_\Omega-c_i h.
\tag{13}
\]

**hergeleitet (Prosa)** — Setze K₂(E)=ker[(x₀,...,x₅)∈E⁶↦x₀+a₁x₁+a₂x₂+a₁²x₃+a₁a₂x₄+a₂²x₅]. Zu einer solchen Relation gehört die Syzygie

\[
 j(x)=(x_0+a_1x_1+a_2x_2,\ a_1x_3+a_2x_4,\ a_2x_5)\in J^3_0.
\tag{14}
\]

**hergeleitet (Prosa)** — Die Bedingung j(x)∈Δ(H³) kostet höchstens h* Dimensionen. Auf dem dadurch eingeschränkten K₂(E) betrachten wir den linearen Raum M aller (x,f,g,k) mit Δ(f,g,k)=j(x), f,g,k∈H. Die Fasern haben Dimension s, denn ker(Δ|H³)≅V₀. Somit dim M≥dim K₂(E)−h*+s. Die Abbildung (x,f,g,k)↦(ψ(f),ψ(g),ψ(k)) hat Rang höchstens 3B. Auf ihrem Kern liegen f,g,k∈E. Anwenden von ψ_J auf die drei Zeilen von (14) und (6) ergibt dort exakt

\[
\begin{aligned}
c_1(x_1-f)+c_2(x_2-g)&=(u_1(x_1)+u_2(x_2)-u_1(f)-u_2(g))|_\Omega,\\
c_1x_3+c_2(x_4-k)&=(u_1(x_3)+u_2(x_4)-u_2(k))|_\Omega,\\
c_1k+c_2x_5&=(u_2(x_5)+u_1(k))|_\Omega.
\end{aligned}
\tag{15}
\]

**hergeleitet (Prosa)** — Jede rechte Seite liegt in EE|Ω und wegen ihrer linken Seite in Z_H. Definiere η=dim((EE|Ω)∩Z_H). Die Abbildung des Kerns nach ((EE|Ω)∩Z_H)³ über die drei rechten Seiten ist injektiv. Denn bei drei Nullen liefert die kombinierte c-Injektivität erst k=x₅=0, dann x₃=x₄=0, dann x₁=f und x₂=g. Die beiden letzten Zeilen von Δ(f,g,0)=j(x) liefern f=g=0, die erste liefert x₀=0. Damit

\[
\boxed{\dim K_2(E)\le h^*+3B+3\eta-s,\qquad
6(n-B)\le\dim HP_2+h^*+3B+3\eta-s.}
\tag{16}
\]

**hergeleitet (Prosa)** — Das zweite Resultat folgt aus Rang-Nullität der Evaluation auf E⁶. Diese Abrechnung ist charakteristikfrei und benutzt keinen Dreieckszeugen. Insbesondere wenn EE⊆U, gilt η=0 (Z∩K′=0). Die negative Größe −s entsteht aus der vollständigen Mitrechnung des Koszul-Kerns und darf nicht weggelassen werden, wenn kleine Profile geprüft werden.

### 2.2 Null-Defekt-Profil D16=(6,0,0,0,0,6,0)

**hergeleitet (Prosa)** — Für d=0 mit FE gilt B=0 und EE=0 nach den vorhandenen Sätzen. Hier h*=s=0, also (16) gibt K₂(H)=0. Die quadratische Auswertung H⁶ ist injektiv. Da HP₂⊆S, folgt

\[
36=6n\le\dim HP_2\le r-3m-g=78-48=30,
\tag{17}
\]

**hergeleitet (Prosa)** — ein Widerspruch in jeder Charakteristik. Der Null-Defekt-Fall fällt auch in Charakteristik 2; dies ist eine andere Abrechnung als die alte quadratische Kernungleichung. Allgemeiner gibt (16) bei d=0 mit FE die Schranke 6n≤dim HP₂+h*, da dann B=s=η=0. Das schließt nicht automatisch andere Null-Defekt-Profile mit positivem h* aus.

### 2.3 Ergänzende Diagonalschranke in Charakteristik 2

**hergeleitet (Prosa)** — Für das frühere D_* seien (h₀,h₁,h₂)∈E³ mit Diagonalrelation h₀+a₁²h₁+a₂²h₂=0, u_i(h_i)|Ω=0 und verschwindendem ersten Brent-Fehler der Zeilensyzygie. Mappe j=(h₀,a₁h₁,a₂h₂) nach J³₀/Δ(H³), Kosten höchstens h*. Auf dem Kern wähle einen Repräsentanten Δ(f,g,k)=j. Die Klasse k+V₀ ist eindeutig, Kosten höchstens v. Auf dem nächsten Kern kann durch Subtraktion eines Elements von ker Δ der Repräsentant mit k=0 gewählt werden. Dann a_i h_i∈H, und (13) gibt ψ(a_i h_i)=−c_i h_i. Also liegt c₁h₁+c₂h₂ in B-Bildraum Bcal=\mathcal B. Diese Abbildung ist injektiv auf den verbleibenden Tripeln, wegen c-Kombination und der Diagonalrelation. Damit

\[
\boxed{\delta_T\le h^*+v+B.}
\tag{18}
\]

**hergeleitet (Prosa)** — Das ist eine Ergänzung zur bisherigen Abschätzung δ_T≤2v+B. Für die vier Ausschlüsse in §§1–2.2 ist (18) nicht erforderlich.

## 3. Verbleibender Fall C16: genaue Raumstruktur

**hergeleitet (Prosa)** — Fortan C16=(4,0,1,0,0,7,3), m=16,r=78. Schreibe W=V₀ (nicht W_λ). Die exakten Dimensionen sind

\[
\dim J=16,\quad \dim S=\dim K'=30,\quad \rho=18,\quad \dim C=49,\quad \dim A=1,
\quad J^3_0=\Delta(H^3).
\tag{19}
\]

**hergeleitet (Prosa)** — Hier C=SP₁=JP₂ (g=0); die Summenabbildung S³→C hat Kern der Dimension 90−49=41. Das Bild Δ(J³) ist darin enthalten, und sein Kern auf J³ ist isomorph H, also hat das Bild Rang 48−7=41. Daher gilt auch ker(S³→C)=Δ(J³). In I ist w=0 oder 1 nach (2) und s=3.

### 3.1 Gemeinsames Ω- und Y-Budget

**hergeleitet (Prosa)** — Schreibe u=dim U, a_U=dim(A∩U), a_b=dim{f∈U:b₀f∈U}. (u ist hier eine Dimension, u_i ein Vektorfehler.) Die globale Brent-Summe V=C+b₀K′ liefert nach Restriktion F^Y=C_Y+b₀K′_Y, wobei die Indizes Restriktionsbilder meinen. Also hat

\[
 M_Y=\{f\in K'_Y:b_0 f\in C_Y\},\qquad
 \ell:=\dim M_Y=g+d+q-u=1+q-u.
\tag{20}
\]

**hergeleitet (Prosa)** — Rechnung: dim K′_Y=dim K′−u und dim C_Y=dim C−(|Ω|−q); der Quotientenrang von mul(b₀):K′_Y→F^Y/C_Y ist |Y|−dim C_Y. Jeder erste Brent-Fehler auf Y liegt in M_Y, denn auf Y stimmen b₀u und w überein, w∈K′. A_Y liegt ebenfalls in M_Y. Somit

\[
\begin{gathered}
q_Y\le\min(\ell,4\nu+h^*),\qquad \nu\le\ell,\qquad d-a_U\le\ell,\\
u\le d+q,\quad u-a_U=\dim P(b_0U)\le q,\quad a_b\le a_U,\\
\epsilon-\nu\le u,\quad \sigma\le u,\quad
\max(0,\sigma+a_U-u)\le\sigma-p\le a_U,\quad p\le u-a_U.
\end{gathered}
\tag{21}
\]

**hergeleitet (Prosa)** — In (21) ist die vorletzte untere Schranke Grassmann auf W_λ und A∩U. Bei ν=0 liegen die beiden gerichteten Fehler im Raum U, und für h∈E gilt w=b₀u. Die Identität (3) liefert

\[
 B\le\dim(U+b_0U)\le2u-a_b,\qquad R\le a_b.
\tag{22}
\]

**hergeleitet (Prosa)** — Die zweite Ungleichung in (22) ist auch bei möglichem Kern von mul(b₀) korrekt: dim(U+b₀U)=2u−a_b, denn der Kern von U→V/U, f↦b₀f+U, hat Dimension a_b. Bei R=1 ist EE=A (gute Richtung, d=1). Ist a_U=1, dann EE|Ω=A⊆U und η=0. Ist a_U=0 und R=1, so muss ν≥1 gelten. Mit e_Ω=dim EE|Ω gilt η≤e_Ω≤R für d=1. Ein präziserer Rangfilter folgt aus (13) und c-Injektivität modulo U:

\[
2t\le B-\dim(\mathcal B\cap U)+\dim((EE|_\Omega+U)/U).
\tag{23}
\]

**hergeleitet (Prosa)** — Das Bild von c₁T+c₂T modulo U hat Rang 2t und liegt nach (13) im Quotientenbild von Bcal+EE|Ω. (23) ist insbesondere bei EE⊆U stärker als (15) ohne den Schnittterm. Das Skript benutzt nur die daraus folgenden notwendigen Rangbedingungen, nicht eine angenommene Gleichheit.

### 3.2 Innenraum I=0: zwei lineare Syzygien und Diagonalauswertung

**hergeleitet (Prosa)** — Für w=0 folgt 6≤dim WP₁≤7=dim H. Wir zeigen, dass dim WP₁=6 unmöglich ist. Wähle Basis (w₀,w₁,w₂) von W, und fasse die drei dann vorhandenen unabhängigen linearen Polynomsyzygien als Spalten einer 3×3-Matrix L(X) auf. Ihre Determinante annihiliert jeden w_i bei Evaluation (Adjugierte), also ist sie nach (10) das Nullpolynom. Der Rang über F(X₀,X₁,X₂) ist nicht ≤1: Bei Rang 1 wären die Spalten polynomiale Vielfache eines primitiven homogenen gemeinsamen Vektors vom Grad 0 oder 1. Bei Grad 1 wären sie konstant proportional. Bei Grad 0 würde eine nichtnullige konstante Linearkombination der w_i von einer nichtnulligen Linearform annihiliert, im Widerspruch zu K35a. Also Rang 2.

**hergeleitet (Prosa)** — Die Adjunkte hat dann die Form q r^T f mit primitiven homogenen linken und rechten Kernvektoren (q links von L, r rechts), und homogenem Skalarpolynom f. Dies folgt durch Ausklammern der gcd der Komponenten eines nichtnulligen Adjunkten-Spaltenvektors und anschließend aus dem Rang 1 der Adjunkten über dem Bruchkörper; der primitive Vektor teilt jede Spalte polynomial. Die Summe der beiden Kerngrade ist ≤2. Der rechte Kern hat keinen konstanten Vektor, da die drei linearen Syzygien unabhängig sind. Der linke Kern kann nicht konstant sein: Das Kreuzprodukt zweier unabhängiger Spalten ist ein nichtnulliges quadratisches Polynom mal dem konstanten Vektor q, und die evaluierten Gleichungen implizieren f(a)(q_i w_j−q_j w_i)=0. K35b auf W⊆H erzwingt q_i w_j=q_j w_i, Widerspruch zur Basis. Somit haben beide Kerne Grad 1. Dasselbe Kreuzprodukt-Argument mit linearem statt quadratischem Skalarfaktor liefert q_i(a)w_j=q_j(a)w_i, nun mittels K35a auf H (die linearen Multiplikate von W liegen in H). Die drei Linearformen q_i sind unabhängig, denn sonst annihiliert eine nichtnullige Linearform eine nichtnullige Linearkombination der w_i. Nach konstantem Basiswechsel ist q=(X₀,X₁,X₂). Dann W=hP₁ für ein nichtnulliges h∈I, Widerspruch.

**hergeleitet (Prosa)** — Also WP₁=H und es gibt exakt zwei unabhängige lineare Syzygien L₁,L₂. Ihr Rang über dem Bruchkörper ist 2 (gleicher Ausschluss von Rang 1); das Kreuzprodukt ist ein primitiver Vektor aus drei unabhängigen Quadriken: ein gemeinsamer Faktor würde den primitiven Kernvektor auf Grad ≤1 reduzieren und mit dem eben benutzten K35a/b-Argument w>0 oder dim W<3 erzwingen. Eine konstante Relation zwischen den drei Quadriken würde ebenfalls über die Kreuzprodukt-Identitäten eine nichtnullige konstante Linearkombination der w_i von einer nichtnulligen Quadrik annihilieren (K35b). Schreibe

\[
 L_a(X)=\sum_{i=0}^2 X_i d_i^a,\quad a=1,2,\quad d_i^a\in W,
\qquad \sum_i a_i d_i^a=0.
\tag{24}
\]

**hergeleitet (Prosa)** — Die d_i^a spannen W, sonst hätte L₁,L₂ einen konstanten linken Kern. Multiplikation der beiden unabhängigen Syzygien mit je sechs quadratischen Formen liefert 12 unabhängige kubische Syzygien (Bruchkörperunabhängigkeit). Daraus und (8) folgt für k=dim HP₁

\[
\dim HP_2=\dim WP_3\le30-12=18,
\quad 10\le k\le12,\quad \dim HP_2=3k-18\in\{12,15,18\}.
\tag{25}
\]

**hergeleitet (Prosa)** — Die untere Schranke k≥10 ist (2) auf H. Sei D_H=ker[H³→V,(x₀,x₁,x₂)↦x₀+a₁²x₁+a₂²x₂]. Die Diagonalabbildung auf H³ ist surjektiv auf HP₂: Wegen H=WP₁ fehlen unter den Grad-3-Monomen zunächst nur X₀X₁X₂. Multipliziert man (24) mit X_jX_l, wobei {i,j,l}={0,1,2}, erhält man modulo der Diagonalauswertung das fehlende Monom mal d_i^a. Diese Koeffizienten spannen W. Deshalb

\[
\boxed{\dim D_H=21-\dim HP_2,\qquad \delta_T\le21-\dim HP_2\quad(w=0).}
\tag{26}
\]

**hergeleitet (Prosa)** — Die letzte Abschätzung ist für den Dreieckszeugen in Charakteristik 2 relevant. Die Surjektivität der Diagonalauswertung selbst braucht diese Charakteristik nicht.

### 3.3 Innenraum I≠0: ein Polynomblock

**hergeleitet (Prosa)** — Bei w=1 wähle 0≠h₀∈I. Dann W=h₀P₁, H=h₀P₂⊕Fh′ für ein h′∈H\h₀P₂. Es gilt dim h₀P₃=10, dim h₀P₄=15. Der Schnitt h′P₁∩h₀P₃ hat Dimension ≤1: Zwei unabhängige Schnittrelationen l_i h′=Q_i h₀ (Q_i kubisch) würden über quartische Unabhängigkeit Q_i=l_i L mit L quadratisch ergeben; K35a auf h′−Lh₀∈J widerspricht der Wahl von h′. Damit

\[
k=\dim HP_1\in\{12,13\},\qquad \dim HP_2=3k-18\in\{18,21\}.
\tag{27}
\]

**hergeleitet (Prosa)** — Alle Grad-4-Monome in drei Variablen haben einen Quadratfaktor. Die Diagonalauswertung auf H³ enthält also h₀P₄; aus dem zusätzlichen h′-Block fehlen höchstens die drei gemischten Monome. Es folgt

\[
\dim D_H\le \min(6,24-\dim HP_2),\qquad \delta_T\le\dim D_H.
\tag{28}
\]

## 4. Abrechnung der Fehlerdimensionen und weitere Ausschlüsse für C16

### 4.1 Zwangsbedingungen für alle Zweige

**hergeleitet (Prosa)** — Aus s≤t+B und 2t≤B+1 folgt B≥2; aus B+R≤ε+σ≤4 folgt B≤4. (25)/(27) liefern HP₂≤21. Ist B=2, so verlangt (16) wegen η≤1, s=3, h*=0 die unmögliche Ungleichung 30≤21+6+3−3=27. Somit B∈{3,4}. Weil ε≤2 und ε+σ≥3, ist σ≥1 und u≥1.

**hergeleitet (Prosa)** — Wenn ν>0, erzwingen (20)–(21) u=q=ν=1, ℓ=1. Aus (4) folgen σ=1,ε=2,B=3,R=0. Wenn ν=0, liegen beide Fehler in U; ihr Paarbild hat Rang ≥3 und damit u≥2. Wegen u≤1+q≤2 ergibt sich u=2,q=1,a_U=1,ℓ=0. Bei R=1 muss B=3 und ε=σ=2 gelten; (22) liefert a_b=1. Bei B=4 ist R=0, ε=σ=2 und a_b=0. Für ν=0 folgt q_Y=0 aus (5). Für ν=1 gilt q_Y=1, weil das gerichtete Fehlerbild auf Y Rang 1 besitzt und durch den Brent-Fehler faktorisiert, und (21) q_Y≤1 liefert. In beiden Fällen q_Y=ν.

**hergeleitet (Prosa)** — Für B=3 erzwingt (4) t≤1: bei R=0 oder ν=0 gilt 2t≤B, und R=1,ν>0 ist bereits ausgeschlossen. Bei B=4 gilt R=ν=0 und t≤2; t=2 würde B=2t und damit s≤t nach Paket 14 liefern. Also in allen Restzweigen t≤1. Gerade deshalb wird die m=21-Lift-Sättigung nicht automatisch erreicht.

### 4.2 w=0 und B=3

**hergeleitet (Prosa)** — Bei R=0 liefern (5) und (26) selbst in Charakteristik 2 die Ungleichung 24≤HP₂+q_Y+δ_T≤21+1=22. Bei R=1 gilt ν=0, EE=A⊆U, e_Ω=1. In Charakteristik ≠2 widerspricht 24≤HP₂+3≤21. In Charakteristik 2 bleibt zunächst nur vollständige Diagonalsättigung:

\[
24\le\dim HP_2+3+\delta_T\le24,
\qquad D_*=D_H\subseteq E^3,
\qquad\dim E=4.
\tag{29}
\]

**hergeleitet (Prosa)** — Der folgende lineare Normalformschritt schließt auch (29) aus. Er ist eine zusätzliche Prosa-Herleitung, nicht Teil des bisherigen Paket-14-Lifts.

### 4.3 Normalformlemma in Charakteristik 2

**hergeleitet (Prosa)** — Unter den Bedingungen aus §3.2 hat der Raum der Koeffizienten aller Tripel in D_H Dimension mindestens 5. Um dies zu sehen, sei M_a:F³→W die Koeffizientenmatrix von L_a in (24). Für r=(r¹,r²)∈ker[M₁|M₂] (dreidimensional) multipliziere L_a mit Q_a=Σ_i r_i^a X_jX_l, {i,j,l}={0,1,2}. Die Koeffizienten des Monoms X₀X₁X₂ in Σ_a Q_aL_a verschwinden. Übrig bleiben Diagonalrelationen, deren Koeffizienten vor X_i² lauten

\[
 H_i(r)=\sum_{a=1}^2\sum_{j\ne i} r_{k(i,j)}^a a_j d_i^a,\qquad
 \{i,j,k(i,j)\}=\{0,1,2\}.
\tag{30}
\]

**hergeleitet (Prosa)** — Hier a₀=1. Jedes Tripel (H₀,H₁,H₂) liegt in D_H. Es genügt, fünf unabhängige unter diesen Koeffizienten zu finden. Für die Normalformen darf man den Körper algebraisch abschließen (alle linearen Ränge bleiben gleich). Konstanten Basiswechsel in W und im Raum der homogenen Variablen sowie Wechsel der zwei Syzygiengeneratoren ändern die behauptete Dimension nicht: in Charakteristik 2 transformieren die Quadrate durch die koordinatenweise quadrierte, weiterhin invertierbare Basiswechselmatrix; H=WP₁ bleibt derselbe Raum.

**hergeleitet (Prosa)** — Regulärer Matrixbüschel: Ist eine Linearkombination von M₁,M₂ invertierbar, normiere M₁=I, M₂=T₀. T₀ muss zyklisch sein. Andernfalls hat sein Minimalpolynom Grad ≤2. Über dem algebraisch abgeschlossenen Körper wäre T₀ skalar, hätte eine zweidimensionale Eigenebene und eine komplementäre Eigenlinie, oder hätte die Form Skalar plus N mit N²=0 und Rang N≤1. In den letzten beiden Fällen besitzt X×T₀X einen gemeinsamen Linearformfaktor (Koordinate auf der Eigenlinie bzw. Linearform des Rang-1-Operators). Im skalaren Fall ist das Kreuzprodukt null. Alle drei Möglichkeiten widersprechen dem primitiven Kreuzprodukt aus §3.2. Wähle daher eine zyklische Basis w₀,w₁,w₂, mit T₀w₀=w₁, T₀w₁=w₂, T₀w₂=αw₀+βw₁+γw₂. In Charakteristik 2 lautet die Bedingung auf r: r¹=T₀r². Setze nacheinander r²=e₀,e₁,e₂ in (30). Unter den entstehenden Koeffizienten sind die folgenden fünf (hier symbolische Darstellung vor Evaluation):

\[
 X_2w_0,\quad X_2w_2,\quad X_1w_0+X_2w_1,\quad X_0w_1,
 \quad \gamma X_1w_0+X_1w_1+\beta X_2w_0.
\tag{31}
\]

**hergeleitet (Prosa)** — Diese sind unabhängig im freien Raum W⊗P₁. Sie bleiben unabhängig modulo L₁,L₂: L₁ enthält X₀w₀, L₂ enthält X₁w₂, beide Monome fehlen in allen fünf Vektoren; damit muss bei einer Linearkombination der beiden Syzygien erst der L₁- und dann der L₂-Koeffizient null sein. Da ker(W⊗P₁→H) genau der von L₁,L₂ erzeugte Raum ist, bleiben (31) nach Evaluation unabhängig.

**hergeleitet (Prosa)** — Singulärer Matrixbüschel: Da [M₁|M₂] Rang 3 besitzt, gibt es einen Büscheloperator vom Rang 2 (sonst hätten die beiden Generatoren je Rang ≤1). Normiere M₁=diag(1,1,0), M₂ in Blockform (B,b;c^T,d). Die identisch verschwindende Determinante liefert d=0,c^Tb=c^TBb=0. Es gilt c≠0 wegen der gemeinsamen Erzeugung von W. Wäre b≠0, so kann in den ersten beiden Koordinaten b=e₀ und c=(0,1) gewählt werden. B b∈ker c, also ist B obere Dreiecksmatrix. Dann lauten die beiden Spalten L₁=(X₀,X₁,0)^T, L₂=(αX₀+βX₁+X₂,γX₁,X₁)^T; alle Kreuzproduktkomponenten sind durch X₁ teilbar. Das widerspricht der Primitivität. Somit b=0, es besteht ein gemeinsamer rechter Kern und die beiden Syzygien hängen nur von X₀,X₁ ab. Das primitive Kreuzprodukt besteht aus drei unabhängigen binären Quadriken, also einer Basis der binären Quadriken. Nach Basiswechsel in W ist es (X₁²,X₀X₁,X₀²)^T. Der Raum seiner binär-linearen Syzygien hat Dimension 2 (sechs Koeffizienten, vier unabhängige kubische Monome). Als Generatoren können daher L₁=(X₀,X₁,0)^T und L₂=(0,X₀,X₁)^T genommen werden.

**hergeleitet (Prosa)** — Für diese Normalform setze in (30) r¹=e₂,r²=0; dann r¹=0,r²=e₂; schließlich r¹=e₁,r²=e₀. Die Koeffizienten umfassen X₁w₀,X₀w₁,X₁w₁,X₀w₂,X₂w₀,X₂w₂. Sie sind sechs unabhängige Vektoren modulo L₁,L₂, da X₀w₀ und X₁w₂ in ihrer Spanne fehlen. Damit ist in beiden Büschelfällen die behauptete Koeffizientendimension ≥5 erhalten. Nach (29) müssten sämtliche Koeffizienten in E liegen, das Dimension 4 besitzt. Widerspruch.

**hergeleitet (Prosa)** — Somit sind alle Fälle mit w=0,B=3 ausgeschlossen. Das Normalformlemma soll unabhängig gegengelesen werden; seine Eingänge sind lediglich die zwei linearen Syzygien, die Primitivität des Kreuzprodukts und Charakteristik 2.

### 4.4 w=0 und B=4

**hergeleitet (Prosa)** — Hier E hat Dimension 3, R=ν=0. Bei k=10 ist HP₂=12. In Charakteristik ≠2 widerspricht dies (5). In Charakteristik 2 wäre δ_T≥6. Damit hätte die Diagonalauswertung auf E³ Rang höchstens 9−6=3; da sie E enthält, wäre E invariant unter beiden Multiplikationen mit a_i². Jede Multiplikation mit a_i ist ein Polynom in der Multiplikation mit a_i²: Die endlich vielen verschiedenen Koordinatenwerte von a_i haben in Charakteristik 2 verschiedene Quadrate, sodass Polynominterpolation möglich ist. Also a_i E⊆E, folglich E⊆V₀ und t=3. Das widerspricht t≤1. Übrig sind k=11 oder 12 in Charakteristik 2; in Charakteristik ≠2 nur k=12. Die Fehlerstruktur ist B+R=4, Paarbild U² (vgl. §5.1).

### 4.5 w=1 und B=3, R=0: begrenzter Frobenius-Lift

**hergeleitet (Prosa)** — In Charakteristik ≠2 scheitert (5), da 24≤21+1 unmöglich ist. In Charakteristik 2 ist nach (5),(28) codim(D_*⊆D_H)≤q_Y≤1, denn dim D_H≤24−dim HP₂ und δ_T≥24−dim HP₂−q_Y. D_H enthält die drei unabhängigen reinen Quadrat-Koszulrelationen auf dem Raum G₂=span(h₀,a₁²h₀,a₂²h₀) der Dimension 3. Ihr Koeffizientenraum ist die Menge der alternierenden 3×3-Matrizen (in Charakteristik 2: symmetrisch mit verschwindender Diagonale) bezüglich dieser Basis. Mindestens zwei unabhängige dieser Relationen liegen in D_*. Ihre Koeffizienten spannen zusammen ganz G₂: Läge ihr gemeinsamer Koeffizientenraum in einer Ebene, könnte man diese durch Kongruenz auf die ersten zwei Koordinaten bringen. Dann wäre der Raum der alternierenden Matrizen mit Bild in dieser Ebene höchstens eindimensional. Folglich

\[
G_2\subseteq E,\qquad h_0\in T,\qquad t=1.
\tag{32}
\]

**hergeleitet (Prosa)** — Aus ψ(h₀)=0, u_i(E)=0, (13) und Charakteristik 2 erhält man ψ(a_i h₀)=−c_i h₀ und ψ(a_i²h₀)=u_i(a_i h₀)|Ω. Nach (32) verschwindet also der Ω-Teil dieses Fehlers. Bei ν=0 ist der ganze Fehler null; (3) gibt w_i(a_i h₀)=c_i²h₀ in U. Die beiden Vektoren c_i²h₀ sind unabhängig (Frobenius-Minor aus der Unabhängigkeit von c₁h₀,c₂h₀, nach Division durch h₀ auf seinem Träger). Somit U=span(c₁²h₀,c₂²h₀), weil u=2.

**hergeleitet (Prosa)** — Bei ν=1 ist u=1,ℓ=1. Der Raum L={f∈K′:f|Y∈M_Y} hat Dimension 2 und enthält sämtliche ersten Brent-/Richtungsfehler, auch für die Koordinatenrichtungen. Wäre L∩F^Y=0, würden die beiden eben berechneten nur auf Y getragenen Fehler u_i(a_i h₀) verschwinden. Dann lägen wiederum beide unabhängigen Quadrate c_i²h₀ in U, diesmal dim U=1, Widerspruch. Daher gilt zwingend

\[
 L=U\oplus Y_0,\quad Y_0=L\cap F^Y,\quad \dim Y_0=1\quad(\nu=1).
\tag{33}
\]

**hergeleitet (Prosa)** — In beiden Zweigen liegt der Ω-Teil jedes ersten Fehlers in U. Modulo U liefert (13) für ψ(h₀P₂) die drei unabhängigen Bilder c₁h₀,c₂h₀,ω₁₂h₀ mit ω₁₂=a₁b₂−a₂b₁ (für das gemischte Monom benutzt man ψ(a₁a₂h₀)=a₁ψ(a₂h₀)+u₁(a₂h₀)|Ω−c₁a₂h₀). Die Unabhängigkeit modulo U folgt aus der Θ-Abbildung auf Δ(Fh₀³): Eine Linearkombination in K′ wäre nach Z∩K′=0 null und die entsprechende Koszulsyzygie null; K35a auf h₀ schließt eine nichtnullige konstante Relation aus. Wegen B=3 folgt

\[
\mathcal B=\psi(h_0P_2),\quad \mathcal B\cap U=0,\quad E\cap h_0P_2=G_2.
\tag{34}
\]

**offen** — Der Unterschied zum m=21-Argument ist wesentlich: ψ(V₀) hat Dimension s−t=2, kleiner als B=3. Zudem ist T eindimensional. Der Frobenius-Lift liefert zwei unabhängige Quadrate, aber bei ν=0 ist U gerade zweidimensional. Eine Schnittrelation der beiden Quadraträume ist also nicht erzwungen. Bei ν=1 wird der mögliche Widerspruch exakt durch die Y-Linie (33) vermieden. Es fehlt eine Abrechnung, die entweder diese Linie oder das exakte U aus (32) mit der übrigen Brent-Struktur unvereinbar macht.

## 5. Verbleibende Zweige und prüfbare Bedingungen

### 5.1 Gesättigtes Paarbild ohne gesättigten Lift

**hergeleitet (Prosa)** — Die noch zulässigen Fälle B=4,R=0 (beide w) und B=3,R=1 (nur w=1) haben ν=0 und B+R=4. Für eine gute Richtung ist das Paarbild auf H daher exakt U². Insbesondere im u_λ=W_λ=U, ε=σ=2, p=q=1, a_U=1. Die Abbildung G(u,w)=b₀u−w auf U² hat Bild U+b₀U; (3) zeigt

\[
 c_\lambda\mathcal B=U+b_0U,
 \quad \dim(U+b_0U)=4-a_b=B,
 \quad a_b=R.
\tag{35}
\]

**hergeleitet (Prosa)** — Für zwei unabhängige gute konstante Richtungen λ,μ ist daher U+b₀U invariant unter Multiplikation mit c_μ/c_λ (auf Ω); entsprechend ist auch Bcal invariant. Die Ratio ist im bewegten Rahmen konstant in z, weil c_i aus den konstanten Minoren dividiert durch die gemeinsame quadratische Normierung besteht. Die zwei Richtungen werden hier nur für einen zusätzlichen Strukturtest verwendet, nicht als notwendiger Schritt des früheren Frobenius-Beweises. Rangtest: Ist D eine Basismatrix von U+b₀U, dann rk[D|diag(c_μ/c_λ)D]=B. Für B=4 gilt U∩b₀U=0 und mul(b₀)|U ist injektiv; für B=3,R=1 ist der Kern von U→V/U via b₀ eindimensional (a_b=1).

**hergeleitet (Prosa)** — Bei w=1,B=3,R=1 ist in Charakteristik ≠2 nach (5) HP₂=21,k=13 und EP₂ hat Rang mindestens 21, also genau 21; folglich dim K₂(E)=24−21=3. In Charakteristik 2 bleiben k=12,13 und der tatsächliche Dreieckskern muss die Differenz in (5) decken. Bei B=4 ist in Charakteristik ≠2 EP₂ vom Rang 18 (E³ bzw. E⁶ sind zu unterscheiden: dim E=3, dim E⁶=18); der quadratische Kern auf E ist null. Bei w=0,k=11 in Charakteristik 2 ist δ_T≥3 zwingend; bei k=12 ist diese Untergrenze null. Allgemein muss δ_T≥6(7−B)−(3k−18)−ν−3e_Ω gelten, falls die rechte Seite positiv ist.

**offen** — In (35) ist zwar das Paarbild gesättigt, nicht aber der Lift: t≤1, und bei B=4 ist B>2t. Für B=3,R=1 verschwindet der erste Fehler auf E gerade nicht, sodass das alte Liftlemma ebenfalls nicht greift. Ein neuer Ansatz müsste die Invarianz aus (35) und die eindimensionale L₀-Linie mit den Syzygien aus (24) bzw. dem Block h₀P₂ unvereinbar machen. Diese Inkompatibilität ist hier nicht hergeleitet.

### 5.2 Übersicht der verbleibenden notwendigen Zweige

**hergeleitet (Prosa)** — Die Tabelle beschreibt notwendige Bedingungen nach den neuen Ausschlüssen, keine existierenden Verfahren. Die genaue ganzzahlige Aufzählung mit allen Hilfsrängen folgt im Anhang. t∈{0,1}, sofern nicht t=1 angegeben. Die Fälle ν=0 haben u=2,q=1,a_U=1; der ν=1-Fall hat u=1,q=1.

| w | B | R | ν | Charakteristik | k=dim HP₁ / dim HP₂ | zusätzlich |
|---:|---:|---:|---:|---|---|---|
| 0 | 4 | 0 | 0 | 2 | 11/15, 12/18 | zwei lineare Syzygien, Diagonalsurjektivität, (35) |
| 0 | 4 | 0 | 0 | ≠2 | 12/18 | (35), EP₂-Rang 18 |
| 1 | 3 | 0 | 0 | 2 | 12/18, 13/21 | t=1, (32),(34), U=span(c_i²h₀) |
| 1 | 3 | 0 | 1 | 2 | 12/18, 13/21 | t=1, (32)–(34), zusätzliche Y-Linie |
| 1 | 3 | 1 | 0 | 2 | 12/18, 13/21 | (35), a_b=1 |
| 1 | 3 | 1 | 0 | ≠2 | 13/21 | (35), EP₂-Rang 21 |
| 1 | 4 | 0 | 0 | alle | 12/18, 13/21 | (35), a_b=0 |

### 5.3 Konkreter Rechnerauftrag für C16

**hergeleitet (Prosa)** — Eingabe: 78 Brent-Tripel für ⟨3,2,16⟩ über einem exakt spezifizierten Körper, mit α=(A_i,B_i)_{i=0,1,2}, β=(p_j,q_j)_{j=1,...,16}, γ∈F^{48}. Prüfe sämtliche Brent-Gleichungen. Scherung und Normierung über k(z): C_t^norm=A_{0t}+zB_{0t}≠0, a_{it}=(A_{it}+zB_{it})/C_t^norm, b_{it}=B_{it}/C_t^norm; Q=q−zp, γ_t↦C_t^normγ_t. FE anhand rationaler a-Punkte und gegebenenfalls Gleichheit der Alpha-Formen oder Rang 1 prüfen. Eine numerische Spezialisierung in z kann zur Suche dienen, ersetzt aber nicht die exakte generische Prüfung.

**hergeleitet (Prosa)** — Berechne mittels Gauß-Elimination: K′=ker Γ, J=im Q, π(Qξ)=pξ, H=J∩a₁⁻¹J∩a₂⁻¹J, W=V₀=H∩a₁⁻¹H∩a₂⁻¹H, I=W∩a₁⁻¹W∩a₂⁻¹W, S=JP₁, C=K′P₁, A=S∩ker(Pb₀), U=K′∩F^Ω. Prüfe (19), beide exakten Koszul-Bilder aus §3, und den Zieldefekt. Wegen Z⊂F^Ω und dim(C/(K′⊕Z))=1 hat

\[
 d_\Omega=\dim(C\cap F^\Omega)-18-u\in\{0,1\},\qquad
 |\Omega|=18+u+d_\Omega+q=19+u+d_\Omega.
\tag{36}
\]

**hergeleitet (Prosa)** — Also |Ω|∈{20,21} bei u=1, bzw. {21,22} bei u=2. Das ergibt vor der Berechnung der Fehler einen einfachen Trägerfilter. Berechne ℓ aus (20) und vergleiche mit dem tatsächlichen Rang der Quotientenmultiplikation auf K′_Y. Prüfe die exakten Fehlerbilder auf Y, A∩U, die Multiplikationskerne a_b und das Budget (21). Für w=0 bilde die Matrix [W|a₁W|a₂W] (Rang 7), ihre beiden Syzygien, deren 3×2-Polynommatrix, die drei Kreuzproduktquadriken und ihren gcd. Prüfe Primitivität und Unabhängigkeit, Koeffizientenrang 3, sowie Diagonalsurjektivität (26). Für w=1 verwende einen Erzeuger h₀ von I: W=h₀P₁,H=h₀P₂⊕Fh′; prüfe die Polynomränge 3,6,10,15 und (27). In beiden Fällen berechne k, HP₂ und vergleiche mit (8).

**hergeleitet (Prosa)** — Wähle gute λ über einem unendlichen Konstantenkörper (bei Bedarf erst Körpererweiterung) und berechne u_λ,w_λ auf H_λ und H, E,T,Bcal, EE, η und die Ränge aus (3),(4). Prüfe (16) mit dem tatsächlichen η. Berechne in Charakteristik 2 K₂(E) durch die sechs Monomblöcke und D_* als Kern der gestapelten Matrix der vier Bedingungen

\[
 h_0+a_1^2h_1+a_2^2h_2=0,\quad u_1(h_1)|_\Omega=0,\quad
 u_2(h_2)|_\Omega=0,\quad u_{\rm Brent}(h_0,a_1h_1,a_2h_2)=0,
 \quad(h_0,h_1,h_2)\in E^3.
\tag{37}
\]

**hergeleitet (Prosa)** — Dabei sind die h_i in (37) variable Diagonalkoeffizienten, nicht der fest gewählte Erzeuger von I. Prüfe (18),(26)/(28) und das tatsächliche Budget (5), nicht nur seine oberen Grenzen. Bei w=1,B=3,R=0: teste (32),(34), je nach ν zusätzlich U=span(c_i²h₀) oder die direkte Zerlegung (33). Bei B+R=4: teste das Paarbild U², (35), und die Invarianz mit einem zweiten guten Parameter λ. Jeder Test ist eine Kern-, Schnitt- oder Spaltenraumrechnung (die Primitivität ein Polynom-gcd-Test). Die Integer-Zeugen im Anhang geben zusätzliche notwendige Rangkombinationen; eine Übereinstimmung ist keine hinreichende Bedingung für eine Brent-Zerlegung.

**offen** — Die verbleibende Arbeit betrifft genau die Wechselwirkung zwischen dem Paarbild und der Polynom-/Koszul-Struktur, nicht einen größeren rein numerischen Bereich. Für den w=0-Zweig ist der konkrete Ansatz die Prüfung, ob eine U²-Sättigung und (35) mit den beiden primitiven linearen Syzygien verträglich sind. Für den w=1-Zweig ist zuerst zu testen, ob der sechsdimensionale Polynomblock h₀P₂ die in (32)–(35) geforderten Fehlerbilder realisieren kann. Ein tatsächlicher Datensatz mit C16 wurde nicht konstruiert.

## Anhang A — Ausgeführtes Python-Skript und Rohausgabe

**hergeleitet (Prosa)** — Der erste Filter `base` benutzt die vorhandenen Rangbedingungen, die beiden charakteristikabhängigen Fassungen des quadratischen Budgets und den Sättigungsausschluss von Paket 14. `inner_dims` verwendet §1. `final_g0` ergänzt die notwendigen Bedingungen aus §§2–4 für die verbleibenden g=0-Fälle. `char=0` bezeichnet im Skript alle Charakteristiken ≠2, nicht nur Charakteristik 0. Die zusätzlichen Strukturtests aus §5 sind nicht sämtlich im Integer-Skript codiert. Die Zählwerte `base` und `final` zählen verschieden lange Hilfstupel (8 bzw. 16 Einträge); sie sind deshalb nicht direkt vergleichbare Anzahlen. Die Ausgabe gruppiert die zulässigen Tupel in zwei Projektionen, nicht als Behauptung, dass deren kartesisches Produkt zulässig ist. Der Lauf ist eine vollständige endliche Enumeration der angegebenen Integer-Filter, keine experimentelle Tensorzerlegungssuche.

```python
from itertools import product

# name, m, r, (v,g,d,e,h*,n,s)
profiles = [
    ('A15',15,73,(3,0,1,0,0,7,4)),
    ('A16',16,78,(3,0,1,0,1,7,4)),
    ('B16',16,78,(3,1,1,0,0,8,5)),
    ('C16',16,78,(4,0,1,0,0,7,3)),
    ('D16',16,78,(6,0,0,0,0,6,0)),
]

# char=2: characteristic 2; char=0: all characteristics with 2 != 0.
# q,p,eps,sigma,nu,B,R,t are auxiliary dimensions, NOT decompositions.
def base(m,r,pr,char):
    v,g,d,e,h,n,s=pr
    x=5*r-24*m; cap=g+2*d
    assert x==v+g+2*d+2*e+h
    assert 5*s==3*m-8*x+10*g+15*d+15*e+5*h
    assert n==s+v
    hp=min(n+5*v,r-3*m-g)
    for q,p,eps,sig in product(range(g+d+1),range(g+d+1),range(cap+1),range(cap+1)):
        if d==0 and (q or p or eps or sig): continue
        if p>min(q,sig) or sig>d+p or eps+sig>m or s>2*(eps+sig): continue
        for nu,B,R,t in product(range(eps+1),range(n+1),range(min(eps,d)+1),range(s+1)):
            if B+R>min(n,eps+sig) or nu+sig>cap: continue
            if s>t+B or t>n-B: continue
            ee=min(d,2*R)
            if 2*t>B+min(ee,2*nu): continue
            if char!=2 and sig>eps-nu: continue
            delta=min(2*v+B,2*(n-B)) if char==2 else 0
            if 6*(n-B)>hp+4*nu+h+3*ee+delta: continue
            # common Y bound, and Package 14 saturated b_E=2t case
            if nu+sig>g+d+q: continue
            if R==nu==0 and B==2*t and s>t: continue
            yield q,p,eps,sig,nu,B,R,t

# Inner space I: dim I=w; I<=V0 and I P1<=V0.
def inner_dims(pr):
    v,g,d,e,h,n,s=pr
    if n<2: raise ValueError('only the five given profiles')
    for w in range(s+1):
        if n+3>3*v+w: continue       # Koszul on V0^3, growth on H
        if w==1 and s<3: continue    # K35a
        if w>=2 and s<w+3: continue  # growth II on I
        if w>=1 and s>=4 and n<=7: continue # cubic argument (G1)
        if w>=2 and s<=5 and n<=8: continue # cubic argument (G2)
        yield w

def hp_upper(pr,w,m,r):
    v,g,d,e,h,n,s=pr
    hp=min(n+5*v,r-3*m-g,6*v+w)
    if w>=1:
        hp=min(hp,15+6*(n-6))  # hP2 (dimension six) in H
    return hp

# For g=0 only: exact U, A and Y budgets, with conservative allowances.
# u=dim U, aU=dim(A cap U), ab=dim{u in U:b0*u in U}.
# eo=dim EE|Omega, eta=dim((EE|Omega) cap (c1 H+c2 H)).
def final_g0(m,r,pr,char):
    v,g,d,e,h,n,s=pr
    assert g==0
    for w in inner_dims(pr):
        hp0=hp_upper(pr,w,m,r)
        if m==16 and s==3 and n==7:
            if w==0:
                # H=V0 P1, two independent linear syzygies;
                # h*=0 gives HP2=3 HP1-18 exactly.
                growth=[(k,3*k-18) for k in range(10,13)]
            else:
                # V0=h0 P1 and H=h0 P2 + F h1.
                growth=[(12,18),(13,21)] # h*=0: HP2=3 HP1-18
        else:
            # only D16 can reach this branch; upper-bound placeholder k=-1.
            growth=[(-1,hp0)]
        for k,hp in growth:
            if hp>hp0: continue
            for q,p,eps,sig,nu,B,R,t in base(m,r,pr,char):
                for u,aU,ab,eo,eta in product(range(d+q+1),range(d+1),range(d+1),range(d+1),range(d+1)):
                    ell=d+q-u
                    if ell<0 or aU>min(d,u) or ab>aU: continue
                    if d-aU>ell or u-aU>q: continue
                    if nu>ell or sig>u or eps-nu>u: continue
                    i=sig-p
                    if not max(0,sig+aU-u)<=i<=aU: continue
                    if p>u-aU: continue
                    if eo>R or eta>eo: continue
                    if R==1 and aU==1 and eo!=1: continue
                    if aU==d and eta!=0: continue
                    if R==1 and aU==0 and nu==0: continue
                    if nu==0 and (B>2*u-ab or R>ab): continue
                    errmod=0 if aU==d else eo
                    if 2*t>B+min(errmod,2*nu): continue
                    if 6*(n-B)>hp+h+3*B+3*eta-s: continue
                    qy=min(ell,4*nu+h)
                    delta=min(2*v+B,2*(n-B),h+v+B) if char==2 else 0
                    if s==3 and n==7 and char==2:
                        if w==0: delta=min(delta,21-hp) # diagonal onto HP2
                        else: delta=min(delta,6,24-hp) # h0 P4 in diagonal image
                    if 6*(n-B)>hp+qy+3*eo+delta: continue
                    if s==3 and n==7 and w==0:
                        # Saturation and normal forms: B=3,R=1 impossible (char2).
                        if char==2 and B==3 and R==1: continue
                        # B=4,k=10: diagonal image on E is E itself,
                        # hence E is invariant under a1^2,a2^2 (char2).
                        if B==4 and k==10: continue
                    # w=1, B=3, R=0 in char2: two independent square
                    # Koszul relations force h0 in E, hence t=1.
                    if s==3 and n==7 and w==1 and char==2 and B==3 and R==0 and t!=1: continue
                    yield w,q,p,eps,sig,nu,B,R,t,u,aU,ab,eo,eta,k,hp


def main():
    for name,m,r,pr in profiles:
        print(name,m,r,pr,'inner_dims',list(inner_dims(pr)))
        for char in (2,0):
            old=list(base(m,r,pr,char))
            print(' char=',char,'base=',len(old),end='')
            if not list(inner_dims(pr)):
                print(' final=0 (growth)'); continue
            assert pr[1]==0
            out=list(final_g0(m,r,pr,char))
            print(' final=',len(out))
            # Two projections for each group, not a Cartesian-product assertion.
            groups={}
            for w,q,p,eps,sig,nu,B,R,t,u,aU,ab,eo,eta,k,hp in out:
                err,gr=groups.setdefault((w,B,R,t,nu),(set(),set()))
                err.add((q,p,eps,sig,u,aU,ab,eo,eta))
                gr.add((k,hp))
            for key,(err,gr) in sorted(groups.items()):
                print('  ',key,'errors=',sorted(err),'growth=',sorted(gr))
if __name__=='__main__':main()

```

**hergeleitet (Prosa)** — Vollständige Rohausgabe des ausgeführten Laufs:

```text
A15 15 73 (3, 0, 1, 0, 0, 7, 4) inner_dims []
 char= 2 base= 10 final=0 (growth)
 char= 0 base= 5 final=0 (growth)
A16 16 78 (3, 0, 1, 0, 1, 7, 4) inner_dims []
 char= 2 base= 10 final=0 (growth)
 char= 0 base= 5 final=0 (growth)
B16 16 78 (3, 1, 1, 0, 0, 8, 5) inner_dims []
 char= 2 base= 105 final=0 (growth)
 char= 0 base= 77 final=0 (growth)
C16 16 78 (4, 0, 1, 0, 0, 7, 3) inner_dims [0, 1]
 char= 2 base= 32 final= 34
   (0, 4, 0, 0, 0) errors= [(1, 1, 2, 2, 2, 1, 0, 0, 0)] growth= [(11, 15), (12, 18)]
   (0, 4, 0, 1, 0) errors= [(1, 1, 2, 2, 2, 1, 0, 0, 0)] growth= [(11, 15), (12, 18)]
   (1, 3, 0, 1, 0) errors= [(1, 0, 2, 1, 2, 1, 0, 0, 0), (1, 0, 2, 1, 2, 1, 1, 0, 0), (1, 1, 1, 2, 2, 1, 0, 0, 0), (1, 1, 1, 2, 2, 1, 1, 0, 0), (1, 1, 2, 1, 2, 1, 0, 0, 0), (1, 1, 2, 1, 2, 1, 1, 0, 0), (1, 1, 2, 2, 2, 1, 0, 0, 0), (1, 1, 2, 2, 2, 1, 1, 0, 0)] growth= [(12, 18), (13, 21)]
   (1, 3, 0, 1, 1) errors= [(1, 0, 2, 1, 1, 1, 0, 0, 0), (1, 0, 2, 1, 1, 1, 1, 0, 0), (1, 1, 2, 1, 1, 0, 0, 0, 0)] growth= [(12, 18), (13, 21)]
   (1, 3, 1, 0, 0) errors= [(1, 1, 2, 2, 2, 1, 1, 1, 0)] growth= [(12, 18), (13, 21)]
   (1, 3, 1, 1, 0) errors= [(1, 1, 2, 2, 2, 1, 1, 1, 0)] growth= [(12, 18), (13, 21)]
   (1, 4, 0, 0, 0) errors= [(1, 1, 2, 2, 2, 1, 0, 0, 0)] growth= [(12, 18), (13, 21)]
   (1, 4, 0, 1, 0) errors= [(1, 1, 2, 2, 2, 1, 0, 0, 0)] growth= [(12, 18), (13, 21)]
 char= 0 base= 27 final= 8
   (0, 4, 0, 0, 0) errors= [(1, 1, 2, 2, 2, 1, 0, 0, 0)] growth= [(12, 18)]
   (0, 4, 0, 1, 0) errors= [(1, 1, 2, 2, 2, 1, 0, 0, 0)] growth= [(12, 18)]
   (1, 3, 1, 0, 0) errors= [(1, 1, 2, 2, 2, 1, 1, 1, 0)] growth= [(13, 21)]
   (1, 3, 1, 1, 0) errors= [(1, 1, 2, 2, 2, 1, 1, 1, 0)] growth= [(13, 21)]
   (1, 4, 0, 0, 0) errors= [(1, 1, 2, 2, 2, 1, 0, 0, 0)] growth= [(12, 18), (13, 21)]
   (1, 4, 0, 1, 0) errors= [(1, 1, 2, 2, 2, 1, 0, 0, 0)] growth= [(12, 18), (13, 21)]
D16 16 78 (6, 0, 0, 0, 0, 6, 0) inner_dims [0]
 char= 2 base= 1 final= 0
 char= 0 base= 0 final= 0
```

**offen** — Die neuen Prosa-Argumente, insbesondere (9)–(12), (15)–(16) und das Normalformlemma §4.3, sind noch unabhängig gegenzulesen. Keine neue Lean-Umsetzung wird behauptet. Die vier Ausschlüsse stützen sich nicht auf den neuen Normalformschritt; dieser wird nur zur Verfeinerung von C16 benutzt. Die Folgerung 24m+7≤5R für m=15 setzt voraus, dass die vorgegebene Liste für diese Länge vollständig ist.

## Bilanz

| m | Profil (v,g,d,e,h*,n,s) | Ergebnis | Entscheidender Schritt bzw. fehlende Struktur |
|---:|---|---|---|
| 15 | (3,0,1,0,0,7,4) | **hergeleitet (Prosa): ausgeschlossen, alle Charakteristiken** | I≠0, kubische Unabhängigkeit, (11) |
| 16 | (3,0,1,0,1,7,4) | **hergeleitet (Prosa): ausgeschlossen, alle Charakteristiken** | derselbe Wachstumsschluss (11) |
| 16 | (3,1,1,0,0,8,5) | **hergeleitet (Prosa): ausgeschlossen, alle Charakteristiken** | dim I≥2, kubische Schnittrelation, (12) |
| 16 | (4,0,1,0,0,7,3) | **offen:** präzise Restzweige | B=3 oder 4; w=0 nur B=4; (32)–(35), exakte Rechnerprüfungen §5 |
| 16 | (6,0,0,0,0,6,0) | **hergeleitet (Prosa): ausgeschlossen, alle Charakteristiken** | neue Koszul-Kernabrechnung (16), Widerspruch 36≤30 |
| allgemein | neue Hilfswerkzeuge | **hergeleitet (Prosa)** | höhere Monomunabhängigkeit, Innenraumfilter (7), Kernbudget (16), Diagonalschranke (18); unabhängige Gegenlesung ausstehend |
