Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Antwort von ChatGPT auf `auftrag-chatgpt-c16.md`, von Justus übergeben.

# C16: Ausschluss der letzten Fehlerzweige

**übernommen (Quelle)** — Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-c16.md`, Repository `Justus42/matmul-rank-n2m`, `main`, gelesener SHA [`bf6343a9b1b8e3a9c5ce05cb37bd01006f00495a`](https://github.com/Justus42/matmul-rank-n2m/commit/bf6343a9b1b8e3a9c5ce05cb37bd01006f00495a). Ausgangspunkt ist `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md`, insbesondere §§3–5 und die Restzweige §5.2. Gelesen wurden ferner die kurze Lesenotiz `pruefung-restprofile-15-16.md` und die einschlägigen Ausschnitte aus `erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean:275–435` und `paket-2/SlopeBrentMoving.lean:275–440`. Die früheren Quellensätze aus Paket 14 und die Dreiecksrechnung werden wie in den Vorarbeiten benutzt. Kein erneuter Lean-Bau von (10) oder (16), keine Wiederholung der unabhängigen Gegenlesung, keine Repo-Änderung.

**hergeleitet (Prosa)** — Ergebnis: Unter den notwendigen Bedingungen der Restliste §5.2 fallen **alle Zweige von C16**, in jeder Charakteristik. Der Fall B=4 fällt allgemein über einen neuen Satz zum zweidimensionalen Raum U und der gemeinsamen Projektion des gesättigten Paarbilds; er benötigt weder die primitive Normalform (24) noch die Diagonalsurjektivität (26) über die Bereitstellung der Restliste hinaus. Für w=1,B=3,R=0 fällt der Ω-Teil des gemischten Fehlers weg; der danach notwendige Rang des zweiten Fehlers ist zu groß. Für w=1,B=3,R=1 liefert die Dreieckskopplung zuerst eine Gradienten-Rangschranke von eins und in Charakteristik 2 daraus die gesamte Quadrat-Ebene im Kern von ψ; danach fallen die Liftzweige. In Charakteristik ≠2 ist der Ausschluss kürzer.

**offen** — Die neuen Herleitungen in dieser Datei benötigen unabhängige Gegenlesung. Der Schluss auf C16 benutzt die Vollständigkeit und Richtigkeit der bisherigen Restliste, insbesondere der dortigen Normalform- und Dreieckszeugenfilter; deren Prüfung ist ausdrücklich nicht Gegenstand dieses Auftrags. Kein numerischer Lauf und keine Suche nach einer Brent-Zerlegung werden behauptet. Alle neuen Argumente sind symbolisch. Die Rangfolgerung für m=16 benutzt zusätzlich die Vollständigkeit der ursprünglichen Fünfer-Restliste.

## 0. Rahmen, gemeinsame Identitäten und drei elementare Trägerlemmata

**übernommen (Quelle)** — Wir arbeiten im bewegten SC/FE-Rahmen F=k(z), bei Bedarf mit einer unendlichen Erweiterung des Konstantenkörpers k. Die Dimensionen bleiben erhalten. Für C16 gilt m=16,r=78, (v,g,d,e,h*,n,s)=(4,0,1,0,0,7,3). Wie in der Vorarbeit: V=F^r, K'=ker Γ, J=im Q, S=JP₁=K', C=K'', H={h∈J:a₁h,a₂h∈J}, W=V₀={h∈H:a₁h,a₂h∈H}, I={h∈W:a₁h,a₂h∈W}. Der Buchstabe W ist hier V₀, nicht W_λ. Es seien U=K'∩F^Ω, A=S∩L₀, E=ker ψ auf H, 𝓑=ψ(H), B=dim 𝓑, R=r_E(λ) einer guten Richtung, w=dim I. Es gelten dim A=1, dim H=7, dim W=3 und

\[
J^3_0=\Delta(H^3),\qquad Z=\Theta(J^3_0)\subseteq F^\Omega,\qquad Z\cap K'=0.
\tag{1}
\]

**übernommen (Quelle)** — Insbesondere ist für jedes h≠0 in H bzw. J die quadratische bzw. lineare Monomauswertung injektiv (K35b/K35a). Für h≠0 in I sind nach (10) der Vorarbeit die quartischen Multiplikate unabhängig, und hP₂⊆H. Es gilt die kombinierte Injektivität aus Paket 14:

\[
H^2\longrightarrow Z,\quad (x,y)\longmapsto c_1x+c_2y\quad\text{injektiv}.
\tag{2}
\]

**hergeleitet (Prosa)** — Für zwei unabhängige konstante Richtungen λ,μ gilt dasselbe mit c_λ,c_μ, da der Wechsel der beiden Eingangskomponenten invertierbar ist. Für eine gute Richtung ist c_λ(t)≠0 auf Ω. Nach Erweiterung von k können Richtungen zugleich gut sein, unabhängig gewählt werden und die endlich vielen verschiedenen a-Punkte auf Ω durch a_λ unterscheiden. Für die letzte Eigenschaft schließt jedes Paar verschiedener a-Punkte höchstens eine projektive Richtung im Konstantenkörper aus. Im Folgenden schreibe ich, wenn ein solcher Richtungswechsel vorgenommen ist, a=a_λ, a'=a_μ, c=c_λ, c'=c_μ, b=b_λ, b'=b_μ, u=u_λ, u'=u_μ, w_λ,w_μ für die zweiten Fehler. Ein Strich bezeichnet hier **keine Ableitung**. Zur Vermeidung von Verwechslungen wird die Dimensionsvariable w immer ausdrücklich als dim I bezeichnet.

**übernommen (Quelle)** — Für h∈H, auf Ω (mit Nullfortsetzung bei Bedarf), gelten

\[
\begin{aligned}
\psi_J(j)&=(\pi(j)+b_0j)|_\Omega,\qquad j\in J,\\
u_i(h)&=\pi(a_i h)-a_i\pi(h)+c_i h,\\
w_i(h)&=b_0u_i(h)-c_i(\pi(h)+b_0h),\\
\psi_J(a_i h)&=a_i\psi(h)+u_i(h)|_\Omega-c_i h.
\end{aligned}
\tag{3}
\]

**hergeleitet (Prosa)** — Die Formeln gelten ebenso für lineare Richtungen. Wenn h∈W, liegen alle Argumente a_i h in H; direkt aus der Definition von u folgt die Vertauschungsidentität

\[
 u_i(a_j h)-u_j(a_i h)=a_j u_i(h)-a_i u_j(h).
\tag{4}
\]

**hergeleitet (Prosa)** — Ein weiterer, für alle h∈H gültiger Zusammenhang ist der erste Fehler auf der gemischten Koszul-Syzygie:

\[
 u_{\rm Brent}(0,a_2h,-a_1h)=a_1u_2(h)-a_2u_1(h).
\tag{5}
\]

**hergeleitet (Prosa)** — Beide Gleichungen folgen durch Ausmultiplizieren; in (5) ist der Θ-Term b₁a₂h−b₂a₁h. Allgemein ist

\[
 u_{\rm Brent}(\Delta(f,g,k))=u_1(f)+u_2(g)+a_1u_2(k)-a_2u_1(k).
\tag{6}
\]

**hergeleitet (Prosa)** — Bei ν=0 verschwinden die Y-Teile beider u_i auf H nach der Wahl der guten Richtung; aus (3) verschwinden ebenso die Y-Teile beider w_i. Alle vier Bilder liegen in K' und daher in U. Durch (1),(6) folgt zusätzlich

\[
 u_{\rm Brent}(J^3_0)\subseteq U,\qquad
 a_\lambda u_\mu(h)-a_\mu u_\lambda(h)\in U\quad(h\in H).
\tag{7}
\]

**hergeleitet (Prosa)** — Trägerlemma L1 (Linie plus Richtungsrest): Sei 0≠h∈W. Angenommen, eine nichtnullige affine Linearform L(a₁,a₂) verschwindet auf einem Teil des Ω-Trägers von h, und auf dem übrigen Ω-Träger ist c'/c konstant gleich r₀∈F. Dann ist L(a)h∈H und

\[
(c'-r_0c)L(a)h=0.
\tag{8}
\]

**hergeleitet (Prosa)** — Außerhalb Ω ist (8) automatisch null. Nach (2) folgt L(a)h=0, nach K35a ist dies unmöglich. Falls der übrige Träger leer ist, verwendet man stattdessen cL(a)h=0. Analog gilt: Für 0≠h∈I können zwei nichtnullige affine Linearformen L₁,L₂ verwendet werden, sofern auf dem verbleibenden Träger nach Entfernen ihrer beiden Nullmengen das Verhältnis konstant ist. Denn L₁L₂h∈H und K35b schließt L₁L₂h=0 aus. Wenn der ganze Ω-Träger auf einer einzigen Ratio-Klasse liegt, genügt (2) unmittelbar auf h. L1 benutzt keine Charakteristikannahme.

**hergeleitet (Prosa)** — Trägerlemma L2 (quadratische c-Linie, nur Charakteristik 2): Für h≠0 in H und unabhängige gute Richtungen sind c²h,c'²h unabhängig. Dazu auf dem Träger von h die Matrix mit Spalten c h,c'h zeilenweise durch h teilen, einen nichtverschwindenden 2×2-Minor quadrieren und wieder mit h multiplizieren. Kein perfekter Körper nötig. Schreibe r_c=c'/c auf Ω. Für einen nichtnulligen Vektor

\[
f=(\alpha+\beta r_c^2)c^2h\in\operatorname{span}(c^2h,c'^2h)
\tag{9}
\]

**hergeleitet (Prosa)** — ist außerhalb seines Trägers, aber auf dem Ω-Träger von h, r_c konstant, falls dieser Rest nicht leer ist. Denn α+βX² hat in Charakteristik 2 höchstens eine verschiedene Nullstelle. Ist h∈W und liegt der Träger von f auf einer affinen Geraden, so widerspricht (9) bereits L1. Insbesondere kann bei dim U≤2 und f∈U\{0} nicht zugleich fP₁⊆U gelten, sofern f die Form (9) besitzt: Die drei Vektoren f,a₁f,a₂f wären linear abhängig und lieferten eine solche Gerade. Dieser Schluss gilt auch, wenn der Träger von f nur einen Punkt umfasst.

**hergeleitet (Prosa)** — Trägerlemma L3 (FE): Auf Ω sind b₀,b₁,b₂ konstant auf jeder Faser des a-Punkts, nach `FiberProp`. Wählt a_λ verschiedene a-Punkte auf Ω verschieden aus, ist insbesondere b₀ dort ein Polynom in a_λ durch endliche Interpolation. Ist ein auf Ω getragener Raum U unter a_λ invariant, so ist er auch unter b₀ invariant. Ist f≠0 und a_λf proportional zu f, so ist f auf einer einzigen a-Faser getragen; b_i f ist dann ein skalares Vielfaches von f für jedes i. Diese Aussagen verwenden die Faserdefinition und FE, nicht die bei d=1 fehlende Modulinvarianz von C.

## 1. Gemeinsame Sättigung: das Paarbild und sein Träger

**übernommen (Quelle)** — Die Restzweige mit B+R=4 haben ν=0, dim U=2, q=p=1, A⊆U, ε=σ=2 und a_b=R, wobei a_b=dim{u∈U:b₀u∈U}. Für jede gute Richtung ist das Paarbild auf H nach Paket 3, Rangidentität (T-43), vom Rang B+R=4. Wegen (7) ist es also exakt U². Es gilt (35) der Vorarbeit:

\[
 D:=U+b_0U=c_\lambda\mathcal B,\qquad
 \dim D=4-a_b=B.
\tag{10}
\]

**hergeleitet (Prosa)** — Folglich ist D unter Multiplikation mit r_c=c_μ/c_λ invariant für jede zweite unabhängige gute Richtung. Dies folgt direkt aus c_μ𝓑=D=c_λ𝓑. Für einen diagonal wirkenden Operator auf einem Raum, den er invariant lässt, darf nach seinen verschiedenen Eigenwerten zerlegt werden: Die Indikatoren der Eigenwertklassen sind Polynome im Operator (Interpolation über F). Ein D-invarianter Ratio-Operator hat deshalb auf dem Träger von D höchstens dim D verschiedene Werte, jeder belegte Wert kostet mindestens eine Dimension. Entsprechendes gilt für gemeinsame Eigenwertklassen zweier kommutierender, diagonal wirkender Operatoren auf U.

**hergeleitet (Prosa)** — Besonders wichtig ist die Trägerfolgerung, die sowohl für B=4 als auch für B=3,R=1 gilt. Mit supp bezeichnet der Träger eines Raums die Vereinigung der Träger seiner Vektoren. Da supp D=supp U und c_λ auf Ω invertierbar ist, folgt aus (10) supp 𝓑=supp U. Aus (3), für h∈W, folgt dann

\[
\boxed{\operatorname{supp}(h|_\Omega)\subseteq\operatorname{supp}U\quad(h\in W).}
\tag{11}
\]

**hergeleitet (Prosa)** — Tatsächlich sind ψ(a_λh), ψ(h) und u_λ(h)|Ω auf supp U getragen; also auch c_λh. Die Invertierbarkeit von c_λ auf Ω liefert (11). Hier braucht man gerade W⊆H mit a_λ W⊆H; es wird nicht behauptet, dass ganz H unter den a_i abgeschlossen wäre.

## 2. B=4: vollständiger Ausschluss in jeder Charakteristik

**hergeleitet (Prosa)** — Dieser Teil beantwortet Aufgabe (1) vollständig, und zugleich die B=4-Hälfte von Aufgabe (2). Er setzt w=0 nicht voraus. Wegen a_b=0 gilt

\[
D=U\oplus b_0U,\qquad \dim U=2,\qquad b_0|_U\text{ injektiv}.
\tag{12}
\]

**hergeleitet (Prosa)** — Wir unterscheiden, ob U selbst unter dem Ratio-Operator r_c=c'/c invariant ist. Falls das für ein unabhängiges gutes Richtungspaar gilt, kann dieses Paar festgehalten werden. Andernfalls gilt es für kein solches Paar; insbesondere können in der zweiten Alternative beliebig viele gute erste Richtungen gewählt werden. Tatsächlich sind die Ratio-Operatoren verschiedener Richtungspaare durch invertierbare gebrochen-lineare Transformationen verbunden, und die Invarianz unter einem würde wegen der endlichen diagonalen Spektren auch die unter den anderen implizieren. Für die Fallunterscheidung genügt bereits die Formulierung Existenz/Nichtexistenz.

### 2.1 U selbst ist ratio-invariant

**hergeleitet (Prosa)** — Wegen (12) und der Kommutativität der Diagonalmultiplikatoren ist die Darstellung von c'ψ(h) im Raum D eindeutig:

\[
\begin{aligned}
b_0u_\mu(h)-w_\mu(h)&=c'\psi(h)=r_c(b_0u_\lambda(h)-w_\lambda(h)),\\
u_\mu(h)&=r_cu_\lambda(h),\qquad w_\mu(h)=r_cw_\lambda(h).
\end{aligned}
\tag{13}
\]

**hergeleitet (Prosa)** — Setze ℓ=a'−r_c a auf Ω. Aus (7) folgt −ℓu_λ(h)∈U, und aus der Surjektivität des Paarbildes insbesondere u_λ(H)=U. Also sind r_c und ℓ beide diagonal wirkende Operatoren, unter denen U invariant ist. Wegen dim U=2 ist sein Träger in höchstens zwei gemeinsame Eigenwertklassen (r_j,ℓ_j) zerlegt. Jede dieser Klassen liegt auf der affinen Geraden

\[
 a'-r_j a=\ell_j.
\tag{14}
\]

**hergeleitet (Prosa)** — Wähle 0≠h∈W. Sein Ω-Träger liegt nach (11) in diesen Klassen. Bei nur einem Ratio-Wert folgt c'h−r_jch=0, Widerspruch zu (2). Bei zwei verschiedenen Ratio-Werten wähle L=a'−r₁a−ℓ₁, eine nichtnullige affine Linearform, da λ,μ unabhängig sind. L verschwindet auf der ersten Klasse; auf dem Rest ist das Ratio r₂ konstant. L1 liefert den Widerspruch. Dieser Zweig ist ausgeschlossen.

### 2.2 U ist nicht ratio-invariant: das Multiplikationsbüschel

**hergeleitet (Prosa)** — Für jede gute Richtung λ und eine unabhängige gute Richtung μ existiert x∈U mit r_c x∉U. Wähle mittels der Surjektivität des Paarbildes auf H ein h mit u_λ(h)=0,w_λ(h)=x. Dann gilt c_μψ(h)=−r_c x. Wäre u_μ(h)=0, wäre r_c x∈U, Widerspruch. Also ist y=u_μ(h)≠0 und aus (7) folgt a_λy∈U. Mit den linearen Abbildungen

\[
 M_i:U\longrightarrow F^\Omega/U,\qquad M_i(y)=a_i y+U
\tag{15}
\]

**hergeleitet (Prosa)** — folgt, dass M_λ einen nichtnulligen Kern hat. Da dim U=2, hat es Rang höchstens eins. Das gilt für alle guten konstanten Richtungen. Die 2×2-Minoren eines Matrixbüschels λ₁M₁+λ₂M₂ sind Polynome in den Richtungskoeffizienten; bei unendlich vielen guten projektiven Richtungen verschwinden sie identisch. Also hat das ganze Büschel über F Rang höchstens eins.

**hergeleitet (Prosa)** — Elementare Normalform eines solchen Büschels: Entweder M₁,M₂ besitzen einen gemeinsamen nichtnulligen Kernvektor oder ihre Bilder liegen in einer gemeinsamen Geraden des Zielraums. Zum Nachweis: Wenn einer null ist, ist die Aussage sofort richtig. Sonst schreibe die beiden Rang-1-Operatoren als x_i φ_i mit nichtnulligen Bildvektoren und Linearformen. Wären sowohl die x_i als auch die φ_i paarweise unabhängig, hätte M₁+M₂ Rang zwei, denn (φ₁,φ₂) ist dann auf U surjektiv und die x_i sind unabhängig. Also gilt die genannte Alternative, auch wenn beide Möglichkeiten gleichzeitig eintreten.

### 2.3 Gemeinsamer Kern

**hergeleitet (Prosa)** — Sei 0≠f∈U mit fP₁⊆U. Wähle eine gute Richtung λ, deren a=a_λ verschiedene a-Punkte auf Ω trennt. Wäre af proportional zu f, so wäre b₀f proportional zu f nach L3, im Widerspruch zu a_b=0. Also

\[
U=\operatorname{span}(f,af),\qquad \operatorname{supp}U=\operatorname{supp}f.
\tag{16}
\]

**hergeleitet (Prosa)** — Die drei Vektoren f,a₁f,a₂f sind in U abhängig. Eine nichtnullige affine Linearform L verschwindet deshalb auf supp U. Für 0≠h∈W liegt L(a)h∈H und hat nach (11) keinen Ω-Anteil. Mit (2) ist L(a)h=0; K35a widerspricht. Der gemeinsame Kern fällt.

### 2.4 Gemeinsame Bildgerade

**hergeleitet (Prosa)** — Dann gilt dim UP₁≤3. Wähle wieder eine gute trennende Richtung a=a_λ und eine unabhängige Richtung a'=a_μ. M_λ kann nicht null sein: Invarianz von U unter a würde nach L3 Invarianz unter b₀ bedeuten und (12) widersprechen. Also rk M_λ=1. Wähle 0≠f∈ker M_λ. Wie in §2.3 gilt U=span(f,af). Die drei Vektoren f,af,a²f sind unabhängig; andernfalls wäre a²f∈U und U unter a invariant. Daher

\[
UP_1=\operatorname{span}(f,af,a^2f),\qquad a'f=P(a)f,\qquad aa'f=Q(a)f,
\tag{17}
\]

**hergeleitet (Prosa)** — mit P,Q univariaten Polynomen vom Grad ≤2. Sei N die Zahl der verschiedenen a-Werte auf supp f. Ist N≤3, so liegen b₀f und b₀af in span(f,af,a²f) durch Interpolation auf diesen N Werten, denn b₀ ist auf jeder a-Faser konstant. Dann liegt D in diesem dreidimensionalen Raum, im Widerspruch zu dim D=4. Ist N≥4, so verschwindet das Polynom XP(X)−Q(X) vom Grad ≤3 an mindestens vier verschiedenen Werten, ist also null. Damit deg P≤1. Die nichtnullige affine Linearform a'−P(a) verschwindet auf supp U=supp f, und wie in §2.3 folgt der Widerspruch mit (11),(2),K35a.

**hergeleitet (Prosa)** — Damit sind beide Alternativen von §2.2 ausgeschlossen. Zusammen mit §2.1 fällt B=4 in jeder Charakteristik. Insbesondere ist für w=0 die Kombination aus U²-Sättigung und (35) schon unvereinbar mit dim U=2, a_b=0, FE und W≠0. Die beiden primitiven linearen Syzygien und Diagonalsurjektivität (24),(26) werden in diesem Ausschluss **nicht zusätzlich benötigt**. Das ist der Gewinn gegenüber dem im Auftrag vorgeschlagenen unmittelbaren Vergleich jener Normalformen.

## 3. Charakteristik ≠2: kurzer Abschluss der vier Wachstumszweige

**übernommen (Quelle)** — In §5.2 der Vorarbeit sind bei 2≠0 die vier Wachstumszweige: (w,B,R,dim HP₂)=(0,4,0,18), (1,4,0,18), (1,4,0,21), (1,3,1,21). Alle haben ν=0. Die ersten drei fallen schon nach §2. Der folgende Kurzschluss für w=1,B=4 illustriert auch das alte quadratische Budget: E hat Dimension 3, und H enthält den sechsdimensionalen Block h₀P₂. Somit dim(E∩h₀P₂)≥2. Zwei unabhängige Quadriken Q,Q' mit h₀Q,h₀Q'∈E erzeugen die nichttriviale Relation Q'(a)(h₀Q)−Q(a)(h₀Q')=0 auf E⁶. Das alte Budget in der Kernform (T-42), mit EE=q_Y=0, lässt keine solche Relation zu. Dieser Kurzschluss benötigt keine Sättigung (35).

**hergeleitet (Prosa)** — Für den verbleibenden B=3,R=1-Zweig wird nun eine Kopplung benutzt, die auch in Charakteristik 2 nützlich ist. Wir stellen sie vor dem letzten charakteristikabhängigen Schritt separat dar.

### 3.1 Gemeinsamer Gradientenrang höchstens eins

**hergeleitet (Prosa)** — Sei B=3,R=1,ν=0,w=1. Dann dim E=4, dim U=2, EE=A⊆U, dim A=1. Wähle 0≠f∈A. Aus (7) für e∈E und einer guten Richtung λ mit u_λ(e)≠0 folgt eine nichttriviale lineare Abhängigkeit der beiden Klassen a₁f+U,a₂f+U. Also

\[
 \dim((U+a_1A+a_2A)/U)\le1.
\tag{18}
\]

**hergeleitet (Prosa)** — Für x=(x₀,...,x₅)∈K₂(E) schreibe die obere Dreiecksmatrix (die Konvention aus der ersten Vorarbeit)

\[
T_x=\begin{pmatrix}x_0&x_1&x_2\\0&x_3&x_4\\0&0&x_5\end{pmatrix},\qquad
\mathbf a=(1,a_1,a_2)^T,\qquad
j=T_x\mathbf a,\quad j_\nabla=(T_x+T_x^T)\mathbf a.
\tag{19}
\]

**hergeleitet (Prosa)** — Beide Zeilentupel sind in J³₀, da E⊆H und aᵀT_xa=0. Für die Zeilenfehler e_i=u₁((T_x)_{i1})+u₂((T_x)_{i2})∈A gilt charakteristikfrei die Dreieckskopplung

\[
\boxed{\sum_{i=0}^2 a_i e_i=u_{\rm Brent}(j)+\Theta(j_\nabla).}
\tag{20}
\]

**hergeleitet (Prosa)** — Nachrechnung: Auf Ω liefert für jede Zeile v=(v₀,v₁,v₂)∈E³ die Zeilenidentität π(Σ a_i v_i)+Σ b_i v_i=u₁(v₁)+u₂(v₂), weil ψ(v_i)=0 (siehe `SlopeQuadratic.lean`, `row_error_identity`). Summiert man diese Identitäten mit a_i, erhält man Σ a_iπ(j_i)+Θ(T_x^T a)=u_Brent(j)+Θ(j)+Θ(T_x^Ta). Auf Y sind beide Seiten von (20) null: e_i∈U, u_Brent(j)∈U nach (7), Θ-Bild in F^Ω. Somit gilt die Identität global. Sie verwendet nicht die Division durch zwei und nicht die Injektivität des alten Zeugen. Anders als bei der symmetrischen Kopplung in Charakteristik 2 geht der Gradient nicht verloren.

**hergeleitet (Prosa)** — Aus (18),(20), u_Brent(j)∈U, Z∩U=0 und Injektivität von Θ auf J³₀ folgt für den linearen Gradientenmap G:K₂(E)→J³₀, x↦j_∇, die verschärfte Schranke

\[
\boxed{\operatorname{rk}G\le1.}
\tag{21}
\]

**hergeleitet (Prosa)** — Wähle 0≠h₀∈I. Dann W=h₀P₁, H=h₀P₂⊕Fh' und h₀P₂ hat Dimension sechs. Wir identifizieren h₀P₂ über seine injektive Monomauswertung mit den homogenen Quadriken in X₀,X₁,X₂, ausgewertet bei X₀=1. Der entsprechende Unterraum zu E∩h₀P₂ heiße 𝒬, dim 𝒬≥3. Für Q,Q'∈𝒬 gehört die Koszul-Relation Q'(a)(h₀Q(a))−Q(a)(h₀Q'(a))=0 zu K₂(E). Ihre Koeffizienten sind x_j=q'_j(h₀Q)−q_j(h₀Q'), wobei q_j die sechs Monomkoeffizienten von Q sind. Ihr Gradientenbild (19) ist genau

\[
 h_0\big(Q\partial_i Q'-Q'\partial_i Q\big)(a),\qquad i=0,1,2.
\tag{22}
\]

**hergeleitet (Prosa)** — Dies folgt durch Ableiten der homogenen Quadriken in den drei formalen Variablen (nicht nach z); insbesondere erscheint der Faktor 2 nur bei den Diagonalmonomen und (22) gilt auch in Charakteristik 2. Da h₀P₃ injektiv ausgewertet wird (Vorarbeit (10)), verschwindet (22) genau dann, wenn die drei kubischen Polynome Q∂_iQ'−Q'∂_iQ identisch null sind.

**hergeleitet (Prosa)** — Elementarer Gradientensatz für zwei unabhängige Quadriken: Falls alle drei Ausdrücke verschwinden, kürze den gcd von Q,Q'. Schreibe Q=DQ₀,Q'=DQ'₀ mit teilerfremden homogenen Q₀,Q'₀ gleichen Grades k≤2. Aus Q₀∂Q'₀=Q'₀∂Q₀ folgt, dass Q₀ jede eigene partielle Ableitung teilt, ebenso Q'₀. Wegen des kleineren Grades sind diese Ableitungen null. Bei 2≠0 und k≤2 erzwingt dies k=0, im Widerspruch zur Unabhängigkeit. Bei Charakteristik 2 bleibt als einzige Möglichkeit k=2, gcd konstant, und beide Quadriken gehören zum Diagonalraum

\[
\mathcal Q_{\rm sq}=\operatorname{span}(X_0^2,X_1^2,X_2^2).
\tag{23}
\]

**hergeleitet (Prosa)** — Diese Argumentation über Polynome und gcd ist auch über nichtperfekten Körpern gültig; insbesondere werden keine Wurzeln aus Koeffizienten gezogen.

**hergeleitet (Prosa)** — Für einen dreidimensionalen Unterraum L⊆𝒬 liefert (22) eine lineare Abbildung auf ∧²L von Rang höchstens eins (21). Somit hat ihr Kern Dimension mindestens zwei. Jede nichtnullige alternierende Zweiform in einem dreidimensionalen Raum ist zerlegbar, d.h. ein Keil Q∧Q' mit unabhängigen Q,Q'. Dies gilt charakteristikfrei (z.B. in einer Basis den ersten nichtnulligen der drei Keilkoeffizienten ausklammern). Bei 2≠0 verbietet der Gradientensatz auch nur einen solchen nichtnulligen Kernvektor. Der B=3,R=1-Zweig fällt damit. Zusammen mit §2 bzw. dem alten Budget sind **alle vier Wachstumszweige in Charakteristik ≠2 ausgeschlossen**.

## 4. Charakteristik 2, w=1,B=3,R=0 (beide Y-Zweige)

**übernommen (Quelle)** — Aus der Restliste §4.5 der Vorarbeit gelten für h=h₀∈I\{0}, W=hP₁, H=hP₂⊕Fh', in beiden R=0-Zweigen

\[
G_2=\operatorname{span}(h,a_1^2h,a_2^2h)\subseteq E,\quad
\dim E=4,\quad u_i(E)=0.
\tag{24}
\]

**übernommen (Quelle)** — Diese Inklusion folgt dort aus dem codim-≤ν-Argument für D_* in D_H und den drei Quadrat-Koszulrelationen. Bei ν=0 gilt dim U=2; bei ν=1 gilt dim U=1 und der Raum der ersten Fehler liegt in L=U⊕Y₀ mit dim Y₀=1, Y₀ auf Y getragen (33). Insbesondere liegt in beiden Fällen der Ω-Teil aller ersten Fehler auf H in U. Im ν=1-Zweig wird (33) hier als notwendige Bedingung übernommen. Sie ist nicht als FE-Folgerung für beliebige Verfahren zu verstehen.

**hergeleitet (Prosa)** — Wähle unabhängige gute konstante Richtungen; zur besseren Lesbarkeit werden ihre Koordinaten wieder mit 1,2 beschriftet. G₂ und hP₂ ändern sich unter diesem Wechsel nicht, weil in Charakteristik 2 die Quadrate linearer Kombinationen in der Quadrat-Ebene bleiben. Aus (3),(24) folgt

\[
\psi(a_i h)=-c_i h,\quad u_i(a_i h)|_\Omega=0,\quad
 e_i:=u_i(a_i h)\in F^Y,\qquad
 w_i(a_i h)=b_0e_i+c_i^2h.
\tag{25}
\]

**hergeleitet (Prosa)** — Die zweite Aussage ergibt sich aus ψ(a_i²h)=0 und 2=0. Bei ν=0 ist e_i=0; bei ν=1 liegt e_i in Y₀. Die gemischten Fehler sind nach (4) gleich: setze f_{12}=u₁(a₂h)=u₂(a₁h). Wende (4) auch auf a₁h,a₂h∈W an. Da u_i(a_j²h)=0, erhält man auf Ω

\[
 u_1(a_1a_2h)|_\Omega=-a_1 f_{12}|_\Omega,\qquad
 u_2(a_1a_2h)|_\Omega=-a_2 f_{12}|_\Omega.
\tag{26}
\]

**hergeleitet (Prosa)** — Insbesondere gilt für f=f_{12}|Ω: fP₁⊆U. Wir zeigen f=0.

### 4.1 ν=0

**hergeleitet (Prosa)** — Nach (25) liegen c₁²h,c₂²h∈U. Sie sind nach L2 unabhängig und dim U=2. Also U=span(c₁²h,c₂²h). Wäre f≠0, so hätte er die Form (9), und fP₁⊆U widerspräche L2. Daher f=0.

### 4.2 ν=1: die Y-Linie trägt den notwendigen Fehler nicht

**hergeleitet (Prosa)** — Sei y eine Basis von Y₀ und e₁=αy,e₂=βy. Wären beide null, enthielte das eindimensionale U nach (25) zwei unabhängige Quadrate, unmöglich. Weil w_i(a_i h)∈K', liegt die Kombination mit verschwindendem Y-Anteil in U:

\[
0\ne \beta c_1^2h-\alpha c_2^2h
=\beta w_1(a_1h)-\alpha w_2(a_2h)\in U.
\tag{27}
\]

**hergeleitet (Prosa)** — Die Nichtnullheit folgt aus L2; dieser Vektor spannt U. Also hätte jedes f≠0 in U die Form (9). Da fP₁⊆U, ergäbe sich wieder der Widerspruch nach L2. Folglich verschwindet f auch im Y-Linien-Zweig. Der Beweis setzt weder b₀Y₀⊆K' noch das Verschwinden der Y-Linie voraus.

### 4.3 Gemeinsamer Schluss

**hergeleitet (Prosa)** — Aus (24)–(26) und f=0 verschwinden die Ω-Teile von u₁,u₂ auf sämtlichen sechs Basisvektoren von hP₂: auf h und beiden Quadraten wegen E, auf a_i h durch (25), auf den jeweils anderen linearen Multiplikaten durch f=0 und auf dem gemischten Quadrat durch (26). Gleichzeitig gilt nach (3)

\[
\psi(hP_2)=\operatorname{span}(c_1h,c_2h,(a_1c_2+a_2c_1)h),\qquad \dim\psi(hP_2)=3.
\tag{28}
\]

**hergeleitet (Prosa)** — Die drei Vektoren in (28) sind unabhängig nach (2) und K35a: Eine Relation ist eine c-Kombination zweier Elemente aus span(h,a₁h,a₂h)⊆H, und die dabei entstehenden Koeffizienten müssen null sein. Auf hP₂ folgt damit für eine gute Richtung

\[
 w_\lambda|_\Omega=-c_\lambda\psi,\qquad
 \operatorname{rk}(w_\lambda|_{hP_2})\ge3.
\tag{29}
\]

**hergeleitet (Prosa)** — Dagegen liegt das zweite Fehlerbild in K'. Sein Y-Bild hat Dimension ≤ν, denn auf Y gilt w=b₀u. Der Kern seiner Restriktion auf Y liegt in U. Deshalb ist sein Rang höchstens dim U+ν=2, sowohl bei ν=0 als auch bei ν=1. Widerspruch zu (29). Beide B=3,R=0-Zweige fallen, unabhängig davon, ob dim HP₂=18 oder 21. Hier wird die Y-Linie durch den gemeinsamen Rang beider Fehlerbilder abgerechnet; ein zusätzliches Faserargument ist nicht nötig.

## 5. Charakteristik 2, w=1,B=3,R=1: der letzte Zweig

### 5.1 Die ganze Quadrat-Ebene liegt in E

**hergeleitet (Prosa)** — Die Gradientenrechnung (18)–(23) gilt auch in diesem Zweig. Sei wieder L ein dreidimensionaler Unterraum von 𝒬. Jeder nichtnullige Vektor im mindestens zweidimensionalen Kern auf ∧²L ist zerlegbar, und nach dem Gradientensatz gehören seine beiden Faktoren zum Diagonalraum 𝒬_sq. Somit liegt der ganze Kern in ∧²(L∩𝒬_sq). Wenn dim(L∩𝒬_sq)≤2, hätte dieser Keilraum Dimension höchstens eins. Also ist L⊆𝒬_sq. Da dies für jeden dreidimensionalen Unterraum von 𝒬 gilt und dim 𝒬≥3, ist 𝒬=𝒬_sq. Folglich

\[
\boxed{E\cap hP_2=G_2=\operatorname{span}(h,a_1^2h,a_2^2h),\qquad h\in E\cap W.}
\tag{30}
\]

**hergeleitet (Prosa)** — Insbesondere ist t=1 nach der Restliste. Die drei Quadrat-Koszulrelationen werden hier nicht über eine Sättigung von D_* erzwungen; (30) folgt über die Gradienten-Rangschranke und ist daher auch im Zweig R=1 verfügbar. Dies ist der neue Ersatz für das nicht anwendbare R=0-Lemma aus Paket 14.

**übernommen (Quelle)** — In diesem Zweig gelten dim U=2, dim A=1, A⊆U, a_b=1, B+R=4, ν=0. Wir benutzen also (7),(10),(11), insbesondere die Ratio-Invarianz von D, dim D=3. Schreibe f₀ für einen nichtnulligen Erzeuger von A (kein H-Vektor wird damit vorausgesetzt). Für i=1,2 ist u_i(E)⊆Ff₀.

### 5.2 Mindestens ein erster Fehler auf h ist nicht null

**hergeleitet (Prosa)** — Angenommen, u_i(h) ist nicht für beide Koordinatenrichtungen null. Für jede konstante Richtung λ gilt ψ(a_λ² h)=0 nach (30), da 2=0. Aus (3) an h und a_λh folgt deshalb

\[
 \psi(a_\lambda h)=u_\lambda(h)-c_\lambda h,\qquad
 u_\lambda(a_\lambda h)=-a_\lambda u_\lambda(h).
\tag{31}
\]

**hergeleitet (Prosa)** — Die zweite Identität gilt global, weil die ersten Fehler bei ν=0 auf Ω getragen sind. Für unendlich viele Richtungen ist u_λ(h) ein nichtnulliges Vielfaches von f₀. Da u_λ(a_λ h)∈U, liefern zwei unabhängige solche Richtungen a₁f₀,a₂f₀∈U. Also f₀P₁⊆U. Falls dieser Raum Dimension zwei hat, ist U=f₀P₁ und sein Träger liegt auf einer affinen Geraden (drei lineare Multiplikate in zwei Dimensionen). Nach (11) liegt auch der Ω-Träger von h dort, Widerspruch zu L1. Die Dimension kann daher nur eins sein. Das bedeutet, f₀ ist auf einer einzigen a-Faser in Ω getragen; auf ihr sind b_i nach FE konstant.

**hergeleitet (Prosa)** — Für jede gute Richtung ergibt (3),(31) jetzt

\[
 w_\lambda(a_\lambda h)=c_\lambda^2h-b_\lambda u_\lambda(h),
 \qquad b_\lambda u_\lambda(h)\in Ff_0\subseteq U.
\tag{32}
\]

**hergeleitet (Prosa)** — Da w_λ(a_λh)∈U, liegen c_λ²h∈U. Wähle zwei unabhängige gute Richtungen. Die beiden Quadrate sind unabhängig (L2) und bilden eine Basis von U. Der nichtnullige Vektor f₀∈U besitzt die Form (9), sein Träger liegt auf einer einzigen Faser und damit auf einer Geraden. Das widerspricht L2. Also ist die Annahme aus §5.2 unmöglich.

### 5.3 Beide ersten Fehler auf h sind null

**hergeleitet (Prosa)** — Nun u_i(h)=0 für beide Richtungen. Nach (31) gilt u_i(a_i h)=0, und w_i(a_i h)=c_i²h. Also wieder, nach Wahl unabhängiger guter Richtungen als Koordinaten,

\[
U=\operatorname{span}(c_1^2h,c_2^2h),\qquad
\psi(a_i h)=-c_i h.
\tag{33}
\]

**hergeleitet (Prosa)** — Setze f_{12}=u₁(a₂h)=u₂(a₁h)∈U. Die Gleichheit folgt aus (4). Auf a₁h,a₂h liefert (4), diesmal ohne u_i(a_j²h)=0 zu verlangen,

\[
\begin{aligned}
u_1(a_1a_2h)-u_2(a_1^2h)&=-a_1 f_{12},\\
u_2(a_1a_2h)-u_1(a_2^2h)&=-a_2 f_{12}.
\end{aligned}
\tag{34}
\]

**hergeleitet (Prosa)** — Alle vier linken Fehler liegen in U, somit f₁₂P₁⊆U. Wäre f₁₂≠0, so widerspräche dies (33) und L2. Daher f₁₂=0. Wie in (28) folgt aus ψ(G₂)=0, ψ(a_i h)=−c_i h und ψ(a₁a₂h)=−(a₁c₂+a₂c₁)h die Gleichheit

\[
\mathcal B=\psi(hP_2)=\operatorname{span}(c_1h,c_2h,(a_1c_2+a_2c_1)h).
\tag{35}
\]

**hergeleitet (Prosa)** — Die drei Erzeuger sind nach (2),K35a unabhängig, und B=3. Noch gibt es keinen Widerspruch durch den Rang des zweiten Fehlers auf hP₂, weil R=1 nicht sämtliche u_i auf den Quadraten null macht. Stattdessen wird jetzt die Ratio-Invarianz aus (10) benutzt.

### 5.4 Die höchstens drei Ratio-Gruppen

**hergeleitet (Prosa)** — Schreibe wieder r_c=c₂/c₁ auf Ω und ℓ=a₂−r_c a₁, und d_h=c₁²h. Nach (33) ist supp U=supp(d_h), da c₁ auf Ω invertierbar ist, und supp D=supp U. Nach (35),(10) liegt ℓ d_h in D (in Charakteristik 2 stimmt das Vorzeichen ohnehin überein). Weiter liegt d_h in D. Weil D unter r_c invariant ist und dim D=3, gibt es auf dem Ω-Träger von h höchstens drei verschiedene Ratio-Werte. Die Zerlegung in ihre Eigenwertklassen sei D=⊕D_j; jede belegte Klasse hat dim D_j≥1. Ist dim D_j=1, dann liegen die Restriktionen von d_h und ℓ d_h auf diese Klasse in derselben Geraden, und d_h hat auf dem gesamten betreffenden Träger keine Nullkoordinate. Daher ist ℓ auf diesem Träger konstant. Die ganze Klasse liegt also auf einer affinen Geraden a₂−r_j a₁=ℓ_j.

**hergeleitet (Prosa)** — Bei nur einem Ratio-Wert widerspricht c₂h−r₁c₁h=0 der Injektivität (2). Bei zwei Ratio-Werten hat wenigstens eine Klasse Dimension eins. Entferne ihre Gerade durch die entsprechende nichtnullige Linearform L; auf dem verbleibenden Träger liegt nur ein Ratio-Wert. L1 gibt den Widerspruch. Bei drei Ratio-Werten haben alle drei Klassen Dimension eins. Wähle die beiden nichtnulligen Linearformen L₁,L₂ der ersten zwei Geraden. Dann ist L₁L₂h∈H, da h∈I und hP₂⊆H. Sein Ω-Träger liegt höchstens in der dritten Ratio-Klasse. Nach (2) ist L₁L₂h=0, im Widerspruch zur quadratischen Unabhängigkeit K35b auf h≠0. Dies ist die Zwei-Geraden-Fassung von L1.

**hergeleitet (Prosa)** — Alle Möglichkeiten für die Ratio-Gruppen fallen. Damit ist §5.3 ausgeschlossen, ebenso §5.2, und somit der letzte Zweig w=1,B=3,R=1 in Charakteristik 2. Die Rechnung ist unabhängig von der Wahl k=12 oder 13 beziehungsweise dim HP₂=18 oder 21.

## 6. Exakte Rechnerkontrollen und Reichweite des Ergebnisses

**hergeleitet (Prosa)** — Da unter den Eingängen §5.2 der Vorarbeit kein Zweig übrig bleibt, gibt es hier keine notwendige Struktur eines überlebenden Zweigs zu spezifizieren. Zur Gegenlesung und zur Fehlersuche gebe ich dennoch konkrete Prüfmatrizen an. Sie sind Kontrollaufträge für einen Rechner, keine Meldung über einen ausgeführten Rechenlauf. Ein Rechner, der einen Kandidaten realisiert, müsste mindestens eine der nachstehenden Rang- oder Trägeraussagen verletzen; an dieser Stelle wäre die Herleitung zu prüfen.

**hergeleitet (Prosa)** — Exakte Eingabe: 78 Brent-Tripel für ⟨3,2,16⟩ über einem expliziten Körper k (beispielsweise GF(2^j) mit angegebenem irreduziblem Modulus, GF(p^j) mit p ungerade oder ℚ). Prüfe die vollständige Tensoridentität. Dann über F=k(z), gegebenenfalls nach Erweiterung von k um unabhängige Transzendente für die generische konstante Richtungswahl, die Scherung und Normierung aus der Vorarbeit §5.3 ausführen: a_i=(A_i+zB_i)/(A₀+zB₀), b_i=B_i/(A₀+zB₀), Q=q−zp, Γ mit Spaltenskalierung A₀+zB₀. FE anhand der rationalen a-Punkte und der Alpha-Matrizen exakt prüfen. Keine einzelne Spezialisierung von z genügt für die Schlussprüfung.

**hergeleitet (Prosa)** — Raumkonstruktion: J=col(Q), K'=ker Γ, C=col[K'|a₁K'|a₂K'], S=col[J|a₁J|a₂J], H=J∩a₁⁻¹J∩a₂⁻¹J, W=H∩a₁⁻¹H∩a₂⁻¹H, I=W∩a₁⁻¹W∩a₂⁻¹W, U=K'∩F^Ω, A=S∩ker(P b₀), P Quotient nach C. Alle Multiplikationen mit Vektoren bedeuten Diagonalmatrizen. Die Basismatrizen der Räume werden im Folgenden mit demselben Namen bezeichnet. Prüfe dim S=30, dim C=49, dim J³₀=18, rk Δ(H³)=18, dim H=7, dim W=3, dim A=1 und die Restliste. Für eine Richtung λ und eine H-Basis H=QX sowie a_λH=QY_λ sind die Fehlermatrizen

\[
 U_\lambda^{\rm err}=pY_\lambda-\operatorname{diag}(a_\lambda)pX+\operatorname{diag}(c_\lambda)H,
 \quad W_\lambda^{\rm err}=\operatorname{diag}(b_0)pY_\lambda-\operatorname{diag}(b_\lambda)pX,
 \quad \Psi=(pX+\operatorname{diag}(b_0)H)|_\Omega.
\tag{36}
\]

**hergeleitet (Prosa)** — Hier p ist die konstante Beta-Koeffizientenmatrix, nicht p_λ aus der Defektrechnung. B=rk Ψ; E ist H mal einer Kernbasismatrix von Ψ. Prüfe die Rangidentitäten und (4),(7), insbesondere rk[U|a₁ U_2^err−a₂ U_1^err]=dim U im ν=0-Zweig, sowie die Trägeraussage (11). Bei B+R=4 prüfe den Rang der vertikal gestapelten Paarmatrix, genau 4, und den Bildraum D=col[U|b₀U]=col[c_λ Ψ]. Berechne r_c=c_μ/c_λ auf Ω und prüfe rk[D|diag(r_c)D]=B. Für B=4 muss rk[U|b₀U]=4 gelten.

**hergeleitet (Prosa)** — Prüfmatrix zu §2: Berechne mit einem Quotientenmap P_U:F^Ω→F^Ω/U die beiden Matrizen M_i=P_U diag(a_i)U. Falls rk[U|r_c U]=2, prüfe U-Invarianz unter ℓ=a_μ−r_c a_λ, und zerlege U nach den gemeinsamen Eigenwertklassen (r_c,ℓ); bei einem belegten r-Wert oder bei zwei Geraden ist die Widerspruchsmatrix aus (8) zu bilden. Falls rk[U|r_c U]>2 für jedes gute Paar, müssen sämtliche 2×2-Minoren von M₁+T M₂ in F[T] null sein. Prüfe dann entweder den gemeinsamen Kern ker[M₁;M₂] oder die gemeinsame Bildgerade rk[M₁|M₂]≤1. Bei der zweiten Alternative ist mit dem trennenden a=a_λ und 0≠f∈ker M_λ die Matrix [f|af|a²f] vom Rang drei, a'f und aa'f liegen in ihrem Bild. Die Polynomrechnung (17) oder die Interpolation von b₀ auf ≤3 a-Werten ist exakt durchzuführen. Das sind die beiden Widerspruchszertifikate, nicht zusätzliche Annahmen.

**hergeleitet (Prosa)** — Prüfmatrix zu §3/§5.1: Bilde K₂(E) als Kern der sechs Monomblöcke [E|a₁E|a₂E|a₁²E|a₁a₂E|a₂²E]. Für jede Kernbasis x bilde T_x und j,j_∇ aus (19). Prüfe Ξ/Θ-Zugehörigkeiten über Γ und die tatsächliche Identität (20) koordinatenweise; insbesondere rk der Matrix der gestapelten Gradienten j_∇≤1. Berechne den Koeffizientenraum 𝒬 durch Schnitt von E mit der Rang-6-Matrix [h|a₁h|a₂h|a₁²h|a₁a₂h|a₂²h]. Bei B=3,R=1 ist dim 𝒬≥3. Für jede Basis eines 3D-Teilraums berechne die drei Keilgradienten (22) durch formale partielle Differentiation in den homogenen Variablen. Bei 2≠0 entsteht ein nichtnulliger Keil im Kern entgegen dem gcd-Test; bei 2=0 muss 𝒬 exakt der Diagonalraum sein. Die Korrektheit von (30) ist damit auch direkt als Schnitt-Rangtest zugänglich.

**hergeleitet (Prosa)** — Prüfmatrix zu §4/§5.2–5.4: Berechne die zwölf ersten und zwölf zweiten Fehler auf hP₂ aus (36), sowohl auf Ω als auch auf Y. Im R=0-Zweig muss rk[U|c₁²h|c₂²h]=2 bei ν=0 gelten, bzw. der nichtnullige Vektor (27) U erzeugen bei ν=1. Prüfe (26), den Träger des gemischten Ω-Fehlers f und den Rang von [f|a₁f|a₂f]. Falls f≠0, bildet eine nichtnullige Kernel-Linearform L der letzten Matrix zusammen mit dem einzigen möglichen Ratio-Wert auf dem Restträger das Zertifikat (8); falls f=0, müssen Rang ≥3 und ≤2 aus (29) gleichzeitig auftreten. Im R=1-Zweig prüfe (31),(32). Bei u_i(h)=0 für beide Richtungen prüfe (33)–(35) und zerlege D nach r_c; pro eindimensionaler Gruppe ist ℓ konstant auf dem Träger. Das jeweilige Produkt L oder L₁L₂ liefert den letzten nichtnulligen H-Vektor mit verschwindender c-Kombination. Die zugehörigen Ränge können ohne Differentiation nach z, nur durch Matrixarithmetik über F, geprüft werden.

**hergeleitet (Prosa)** — Der neue Ausschluss verbraucht für B=4 nur die Sättigung (10), den gemeinsamen Koszulfehler (7), FE, (2), K35a und W≠0. Für die anderen Zweige kommen die notwendige Quadrat-Ebene (24) bzw. der Gradientenrang (21) sowie die in der Vorarbeit hergeleitete Blockstruktur h₀P₂ hinzu. Der explizite Vergleich der ursprünglichen w=0-Normalform mit (35) ist damit entbehrlich. Der alte quadratische Kernzeuge bei 2≠0 gibt den erwähnten kurzen Zusatzweg für B=4,w=1. Für den R=1-Fall ist die Dreieckskopplung (20) in jeder Charakteristik stärker als eine bloße Zählung der drei Zeilenfehler.

**offen** — Die Restliste ist hier Eingang, nicht erneut geprüft. Bei unabhängiger Bestätigung aller neuen Schritte und der bereits laufenden Prüfungen der Vorarbeit fällt C16 über jedem Körper; zusammen mit den anderen Profilen ergibt sich dann 24·16+7≤5R_K(⟨3,2,16⟩), also R_K(⟨3,2,16⟩)≥79. Eine Gleichheit mit 80, eine weitere Verschärfung oder ein neuer Projektstatus wird nicht behauptet. Es wurde weder ein Lean-Lauf noch ein Python-Lauf noch eine Suche nach Brent-Daten ausgeführt; die angegebenen Tests sind exakte symbolische Prüfrezepte.

## Bilanz

| Restzweig aus §5.2 | Charakteristik | dim HP₂ | Ergebnis und entscheidender Schritt |
|---|---|---|---|
| w=0,B=4,R=0,ν=0 | 2 | 15,18 | **hergeleitet (Prosa):** ausgeschlossen; §2, Sättigung, Ratio-Büschel, Trägerlemma L1 |
| w=0,B=4,R=0,ν=0 | ≠2 | 18 | **hergeleitet (Prosa):** ausgeschlossen; derselbe charakteristikfreie Satz |
| w=1,B=4,R=0,ν=0 | alle | 18,21 | **hergeleitet (Prosa):** ausgeschlossen; §2, bei 2≠0 auch altes quadratisches Budget |
| w=1,B=3,R=0,ν=0 | 2 | 18,21 | **hergeleitet (Prosa):** ausgeschlossen; (26), L2, Rangwiderspruch (29) |
| w=1,B=3,R=0,ν=1 | 2 | 18,21 | **hergeleitet (Prosa):** ausgeschlossen; Y-Linie (27), L2, dim U+ν=2 |
| w=1,B=3,R=1,ν=0 | ≠2 | 21 | **hergeleitet (Prosa):** ausgeschlossen; Gradientenrang (21) und gcd-Argument |
| w=1,B=3,R=1,ν=0 | 2 | 18,21 | **hergeleitet (Prosa):** ausgeschlossen; Quadrat-Ebene (30), Lift (31)–(35), höchstens drei Ratio-Gruppen |
| C16 insgesamt | alle | — | **hergeleitet (Prosa):** kein Restzweig unter den bisherigen Eingängen; **offen:** unabhängige Prüfung und formaler Zusammenbau |
