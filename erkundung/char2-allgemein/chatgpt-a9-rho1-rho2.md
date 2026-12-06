Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, u_Ω = 7: gemeinsame Nullstellen, Rangtests und Kosten der Zweige ρ = 1, 2

## 0. Lesestand und Eingänge

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, fixierter SHA [`2b085e03defb8fa782a71c18c9ec7c0a2583c69a`](https://github.com/Justus42/matmul-rank-n2m/commit/2b085e03defb8fa782a71c18c9ec7c0a2583c69a). Auftrag `erkundung/char2-allgemein/auftrag-chatgpt-a9-rho1-rho2.md`. Gelesen wurden nur die dort genannten Dateien: `chatgpt-a9-uomega7-defektgerade.md` (im Folgenden Vorarbeit, Nummern C1–C21), `gegenlesung-b10-a9-claude.md` §2 und die einschlägigen Aussagen zu §3.3, `openrouter/astra-a-familie.md` (A), (B), §1 und `chatgpt-a-familie-9-11.md` §§0,1.3,2,3 (im Folgenden Familie, insbesondere (9), (18)–(27)). Keine externen Quellen, keine Änderung des Repositories, keine Wiederholung der Fälle ρ=3.

**hergeleitet (Prosa)** — Ergebnis: Die fünf Korrekturpunkte aus Teil 0 tragen. Im Mehrfachdefekt bei ρ=1 liefert die Auswertung an den beiden gemeinsamen Parameterwerten einen neuen Rang-sieben-Test, insbesondere höchstens sieben reguläre defekte Geraden. Zusätzlich müssen die Farben der beiden Parameter an den Zweierblöcken strikte Inzidenzbedingungen erfüllen. Bei ρ=2, nichtkollinearem Träger, kostet X_K mindestens sechs Dimensionen; ein neuer Rang-sieben-Test verwendet die gemeinsame Nullstelle UND die Ableitung, wobei die Ableitung modulo F Tk zu nehmen ist. Die simultane Scherung lässt sich exakt als Matrixbüschel-Transformation schreiben; sie liefert nicht unmittelbar einen Widerspruch. Die ganzzahlige Abzählung in §4 schränkt die Restklassen ein, beseitigt aber nicht sämtliche notwendigen Hilfstupel. Die verbliebene algebraische Kopplung wird in §§2.6,3.5 konkret formuliert. Keine Suche nach Brent-Verfahren.

**übernommen (Quelle)** — A₉ in Charakteristik 2, mit voller SC/FE-Normalform. Sei F der Körper des gemeinsamen Rahmens (bei Bedarf Körpererweiterung). In der Frobenius-Basis ist

\[
 \mathcal V=\ker(\mathrm{tr}:\Gamma^2 F^3\otimes F^3\to F),\quad
 \dim\mathcal V=17,\quad
 \mathcal V=\bigoplus_P X_P,\quad
 X_P\subseteq P^2\otimes(P^{[2]})^\perp,\quad d_P=\dim X_P\in\{1,2\}.
\tag{1}
\]

**übernommen (Quelle)** — Alle Y-Punkte sind als P=(1,P₁,P₂) normiert; P² bedeutet P⊗P, [2] eintragsweises Quadrieren. Die zehn verschiedenen Ω-Geraden L haben a,b als Basis der Vektorebene, n=a×b als Normale, und nichtnullige Faktoren λ. Die zehn Normalen haben unabhängige Kubikauswertungen. Insbesondere gehen höchstens vier der Geraden durch einen Punkt, und keine drei Punktbüschel decken sämtliche zehn Geraden ab. Die Pfadkoeffizienten einer Ω-Stelle sind

\[
 z_L=\lambda a^2\otimes n^{[2]},\quad Tz_L=l_L=\lambda(a\otimes b+b\otimes a)\otimes n^{[2]},\quad
 Nz_L=\lambda b^2\otimes n^{[2]}.
\tag{2}
\]

**übernommen (Quelle)** — π_i bezeichnet die Kontraktion im ersten Faktor. A_i=Σ_P P_i pr_P, π_i=π₀ A_i; T,N,A_i sind blocktreu, A_i kommutieren mit T,N. Keine allgemeine Kommutativität zwischen T und N vorausgesetzt. Setze B=(π₀,π₀T,π₀N), V_∞=ker π₀. Aus (C4)–(C6) und u_Ω=7 folgt

\[
 \dim V_\infty=8,\quad D=\ker B=Fk\ne0,\quad \dim B(V_\infty)=7,
 \quad A_n z_L=s_Lk,
 \quad D^+=\langle k,Tk,Nk\rangle,\quad \rho=\dim D^+.
\tag{3}
\]

**übernommen (Quelle)** — K=supp_blocks(k), X_K=⊕_{P∈K}X_P, D⁺⊆X_K∩V_∞. Für defekte L (s_L≠0) gilt K∩L=∅. Die auf L liegenden Blöcke bilden X_L; m_L ist die Markierungszahl, k_L die Anzahl der dort modulo Fn^[2] beitragenden Blöcke. Nach (C9),(C10),(C13): d_L=m_L+k_L und dim(U_L∩X_L)=d_L−min(5,k_L), mit U_L=Γ²(ker n)⊗Fn^[2]. Bei regulären Geraden k_L≤5 hat man m_L=3−ρ für defekte, m_L=3 für nichtdefekte; bei außergewöhnlichen Geraden k_L>5 sind die Dimensionskosten 8−ρ bzw. 8. Jeder Zweierblock auf L ist markiert. Außerdem gilt der volle Blockrang (Familie (26)):

\[
 \operatorname{span}\{\operatorname{pr}_P z_L:L\in\Omega\}=X_P.
\tag{4}
\]

**übernommen (Quelle)** — Auf jedem Block ist die Begleitmatrix C_P=[[0,I],[−N_P,T_P]] diagonalisierbar. Der globale direkte Summenoperator ist es ebenfalls. Das ist eine notwendige Bedingung, nicht allein ein Ersatz für die Ω-Kopplung. Alle folgenden Ränge sind über F; Aussagen nach Körpererweiterung sind zulässig, weil die benutzten Injektivitäten, direkten Summen, Dimensionen und Diagonalisierbarkeit erhalten bleiben.

## 1. Teil 0: Korrekturen und Nebenbefund

### 1.1 Gemeinsame Parameter bei ρ=1

**hergeleitet (Prosa)** — Bei ρ=1 ist Tk=τk, Nk=ηk. Die Einschränkung der globalen Begleitmatrix auf Fk⊕Fk ist invariant und diagonalisierbar. Sie hat die Gestalt [[0,1],[−η,τ]]; sie ist nicht skalar. Daher besitzt sie zwei verschiedene Eigenwerte β₁,β₂∈F. In Charakteristik zwei ist die Ableitung ihres charakteristischen Polynoms x²+τx+η gleich τ. Somit gilt ausdrücklich

\[
 Tk=\tau k,\qquad \tau=\beta_1+\beta_2\ne0,\qquad
 \eta=\beta_1\beta_2,\qquad
 K_2(x,y)=(x+\beta_1y)(x+\beta_2y)k.
\tag{5}
\]

**hergeleitet (Prosa)** — (1:0) ist keine Nullstelle, da K₂(1,0)=k≠0. Die Nullstellen sind genau (β₁:1),(β₂:1). Der projektive *Parameter* (1:0) darf nicht mit einem geometrischen Fernpunkt der Geraden verwechselt werden. Bei einer regulären defekten Geraden sind beide Nullstellen markierte Y-Punkte; deshalb liegen auch die zugehörigen geometrischen Punkte in der affinen Karte. Der missverständliche Zusatz in §3.1 der Vorarbeit ist zu streichen. Ein Eigenwert null ist dagegen zulässig.

### 1.2 Schnittpunkt Q in (C18),(C19)

**hergeleitet (Prosa)** — Bei K⊂L₀ erhält man O_L⊆Q²⊗(Q^[2])^⊥ mit Q=L∩L₀. Nur für ρ=2 ist dies Gleichheit, also X_Q⊆O_L, wenn Q ein Blockpunkt wäre. Wegen Q∉K und O_L⊆X_K widerspricht dies der Direktheit. Für ρ=1 ist O_L nur eine Linie; daraus folgt lediglich, dass ein Zweierblock bei Q unmöglich ist (und dass ein Einerblock nicht mit O_L übereinstimmen darf). Ein anderer Einerblock bei Q ist möglich.

**hergeleitet (Prosa)** — (C19) ist ausdrücklich der Fall ρ=2 und kollineares K, sein Beweis benutzt Q nicht als Blockpunkt also korrekt. Die gesamte Anwendung von (C19) in §4.2 steht ebenfalls unter ρ=2. In §5.1 wird bei ρ=1 gerade umgekehrt ein Einerblock bei Q erzwungen und gesondert behandelt. §5.2 braucht (C19) nicht; dort wird nur die Kostentabelle verwendet. (C21) setzt Q nicht voraus. Ich finde somit keine spätere unzulässige Benutzung des Ausschlusses von Q bei ρ=1.

### 1.3 Mindestzahl der Trägerpunkte

**hergeleitet (Prosa)** — Schreibe k_P=P²⊗g_P mit g_P≠0 auf K. Die Gleichung π₀k=0 lautet Σ P⊗g_P=0. Bei vier Punkten, die nicht alle kollinear sind, gibt es genau eine lineare Relation der vier P-Spalten. Sind genau drei kollinear, hat die Relation an der vierten Stelle eine Null; deshalb wäre g₄=0, unzulässig für K. Sind keine drei kollinear, sind alle vier Koeffizienten nicht null. Dann müssten alle g_P Vielfache eines festen g≠0 sein, der alle P^[2] annihiliert. Drei nichtkollineare P bleiben nach Frobenius unabhängig (der entsprechende Minor wird quadriert). Also g=0, Widerspruch. Bei drei kollinearen Punkten ist der Relationsraum der P-Spalten eine Linie, und der letzte Faktor ist zwingend die quadrierte Normale n₀^[2]. Das ergibt genau (C16). In §5.1 muss es »enthielte K mindestens vier Punkte« heißen; die dortige Kapazität ≥3·3+1 benutzt bereits nur vier der Punkte und gilt erst recht für mehr.

### 1.4 Vier kollineare Zweierblöcke: exakter Rang sieben

**hergeleitet (Prosa)** — Sei L₀ eine projektive Gerade mit Normaler n₀. Der maximale lokale Block an P∈L₀ ist B_P=P²⊗(P^[2])^⊥. Projiziere den letzten Faktor modulo Fn₀^[2]. Wie in (C10) hat das Bild jedes B_P Dimension eins. Nach Wahl von Koordinaten P=(s,t,0) sind die Bilder die fünf quartischen Monome s⁴,s³t,s²t²,st³,t⁴, bis auf Umordnung und Wiederholungen. Die Auswertung an vier verschiedenen projektiven Punkten hat Rang vier (Vandermonde/Interpolation auch am Fernpunkt).

**hergeleitet (Prosa)** — Der Kern auf der Summe der vier maximalen Blöcke ist in Γ²(ker n₀)⊗Fn₀^[2] enthalten, also höchstens dreidimensional. Er enthält bereits die vier reinen Quadratrichtungen P²⊗n₀^[2], von denen drei unabhängig sind: es ist die quadratische Veronese-Auswertung an drei verschiedenen Punkten. Daher ist der Kern exakt dreidimensional. Somit

\[
 \dim\sum_{j=1}^4 B_{P_j}=4+3=7.
\tag{6}
\]

**hergeleitet (Prosa)** — Die vier maximalen Blöcke hätten als direkte Summe Dimension acht. Also können nicht alle vier kollinearen Punkte Zweierblöcke sein. Das gilt für *jede* Gerade, nicht nur eine der zehn Ω-Geraden. Allgemeiner ist die gesamte Summe aller maximalen Blöcke einer Geraden höchstens acht-dimensional (Projektionsrang≤5, Kernel≤3); bei mindestens fünf verschiedenen Punkten wird Rang acht erreicht. Kein Perfektheitsargument, keine GF(8)-Spezialität. In §4 wird sowohl die Kostenobergrenze acht als auch der Spezialfall (6) benutzt.

### 1.5 Ergänzung in Astras Kubikargument

**hergeleitet (Prosa)** — Angenommen, drei vierfach markierte Punkte P₁,P₂,P₃ liegen auf einer der zehn Rohgeraden. Ihre Büschel enthalten diese eine gemeinsame Gerade und je drei weitere. Zwischen zwei der Büschel kann keine andere Gerade gemeinsam sein (eindeutige Verbindungsgerade). Die Vereinigung enthält also 1+3·3=10 verschiedene Ω-Geraden und damit alle zehn. Für jede Normale n_ω verschwindet mindestens einer der Faktoren P_j·n_ω. Die homogene Kubik

\[
 f(X)=(P_1\cdot X)(P_2\cdot X)(P_3\cdot X)
\tag{7}
\]

**hergeleitet (Prosa)** — ist nichtnull (Polynomring über einem Körper, jeder P_j≠0) und verschwindet an allen zehn Normalen. Das widerspricht der Unabhängigkeit der zehn Kubikauswertungen. Das ist der fehlende ausdrückliche Schluss; er benötigt keine weitere Annahme an die Feldgröße. Damit bleiben auch die Folgerungen f≤5 und die Kapazität 27 im Fall von fünf vierfach markierten Punkten aus der Vorarbeit gültig.

## 2. Teil 1: ρ=1, t≥2, reguläre Defektgerade

### 2.1 Der 7-dimensionale Quotient und die zwei Nullstellen

**hergeleitet (Prosa)** — Für jede Ω-Stelle wähle i∈{1,2} mit c_i=b_i−a_i b₀≠0 und setze

\[
 v_L=c_i^{-1}(A_i-a_iI)z_L\in V_\infty.
\tag{8}
\]

**hergeleitet (Prosa)** — Nach (C4) ist Bv_L=(0,q_L,−p_L). Daher spannen die Klassen [v_L] ganz V_∞/Fk, denn die gepaarten Ω-Zeilen haben Rang sieben. Eine andere Wahl von i liefert dieselbe Klasse. Dies ist ein exakter Quotient, nicht bloß eine obere Dimensionsschranke.

**hergeleitet (Prosa)** — Schreibe M(x,y)=x²I+xyT+y²N und M_j=M(β_j,1) für j=1,2. Der gemeinsame Kern auf ganz 𝓥 ist

\[
 E_* =\ker M_1\cap\ker M_2
      =\ker(T-\tau I)\cap\ker(N-\eta I).
\tag{9}
\]

**hergeleitet (Prosa)** — Denn M₁−M₂=(β₁−β₂)(T−(β₁+β₂)I) in Charakteristik 2, und β₁−β₂=τ≠0. Einsetzen liefert dann N=ηI auf diesem Kern. E_* ist direkte Summe seiner Blockanteile E_{*,P}. Wegen (3) gilt

\[
 E_*\cap V_\infty=Fk,\qquad
 \operatorname{rk}\big[v\mapsto(M_1v,M_2v)\big]|_{V_\infty}=7.
\tag{10}
\]

**hergeleitet (Prosa)** — Die erste Gleichheit folgt, weil auf E_* die drei Komponenten von B proportionale Kontraktionen sind, also für π₀v=0 sämtlich null. Umgekehrt liegt k in E_*. Insbesondere ist der neue Rangtest exakt:

\[
 \boxed{\operatorname{rk}[(M_1v_L,M_2v_L)]_{L\in\Omega}=7.}
\tag{11}
\]

**hergeleitet (Prosa)** — Hier werden die Paare als Spalten in 𝓥⊕𝓥 aufgefasst. Die Klassenwahl ist belanglos, da M_jk=0. Die Formel nutzt τ≠0 wesentlich. Für ρ=1 steht damit eine lineare, feldunabhängige Rangprüfung des ganzen gemeinsamen Parametersystems zur Verfügung.

### 2.2 Reguläre Defektgeraden als zweifarbig markierte Kanten

**hergeleitet (Prosa)** — Auf einer regulären defekten Geraden L seien P_j(L) die beiden Markierungen, P_j=(β_j a+b)/(β_j+b₀). Der Nenner ist nichtnull, weil diese Markierungen affine Y-Punkte sind. Aus (2), Blocktreue und (8) folgt

\[
 M_jz_L=\lambda(\beta_j a+b)^2\otimes n^{[2]}\in X_{P_j},
 \qquad M_jv_L=\frac{1}{\beta_j+b_0}M_jz_L\ne0.
\tag{12}
\]

**hergeleitet (Prosa)** — Für den zweiten Ausdruck gilt auf X_{P_j} genau (P_{j,i}−a_i)/c_i=1/(β_j+b₀). Beide Komponenten des Spaltenpaars liegen daher jeweils in *einem* markierten Block. Man kann jede reguläre defekte Gerade als eine Kante zwischen einer Kopie der Punkte für Parameter β₁ und einer Kopie für β₂ behandeln. Zwei Kanten mit denselben beiden Endpunkten sind unmöglich, weil zwei verschiedene Punkte eine eindeutige Gerade bestimmen. Auch wenn ein geometrischer Punkt in beiden Kopien vorkommt, handelt es sich in dieser Rechnung um zwei verschiedene Summanden des Paars.

**hergeleitet (Prosa)** — Jede lineare Abhängigkeit zwischen solchen Spalten hat auf ihrem nichtnulligen Träger an jedem aktiven Endpunkt mindestens drei Kanten: Bei einer Kante kann kein Nichtnullvektor verschwinden, bei zwei sind die beiden quadrierten Normalenrichtungen verschieden und daher unabhängig. Der Frobenius-Schritt braucht keine Quadratwurzeln im Körper; zwei quadrierte Vektoren sind proportional nur dann, wenn die ursprünglichen Richtungen proportional sind, wie die quadrierten Zweierminoren zeigen. Der zugehörige einfache bipartite Graph einer Abhängigkeit hat also auf beiden Seiten Mindestgrad drei, folglich mindestens drei Knoten pro Seite und mindestens neun Kanten. Jede Menge von höchstens acht regulären defekten Geraden gibt unabhängige Spalten in (11). Bezeichne ihre Anzahl mit R_d. Da der Gesamtrang sieben ist, folgt

\[
 \boxed{1\le R_d\le7.}
\tag{13}
\]

**hergeleitet (Prosa)** — Dies schließt insbesondere acht oder mehr reguläre defekte Geraden unabhängig von den Kapazitäten aus. Es ist nicht die unzulässige Behauptung, dass die ursprünglichen gepaarten q,p-Zeilen allein aufgrund ihrer Normalenrichtung bei verschiedenen Punkten direkt wären. Die Direktheit wird erst nach der Auswertung M₁,M₂ in (12) und mittels (1) benutzt.

### 2.3 Lokale Spektralrestriktion an den Markierungen

**hergeleitet (Prosa)** — Ist P die β₁-Markierung einer defekten regulären Geraden, so hat auf X_P der Vektor pr_P z_L nichtnulliges M₁-Bild und M₂-Bild null (da die β₂-Markierung auf einem anderen Punkt liegt). Gibt es zwei verschiedene solche Geraden durch P, sind ihre M₁-Bilder wegen der verschiedenen Normalen unabhängig. Dann hat X_P Dimension zwei, ker M₂|X_P Dimension zwei, M₂|X_P=0, M₁|X_P invertierbar. Insbesondere kann P nicht zugleich β₂-Markierung einer anderen regulären defekten Geraden sein. Entsprechendes gilt mit den Farben vertauscht.

**hergeleitet (Prosa)** — An einem Einerblock ist höchstens eine Markierung möglich. An einem Zweierblock sind daher entweder Markierungen nur einer Farbe (höchstens vier), oder genau eine jeder Farbe möglich. Im zweiten Fall haben die beiden M_j Rang eins und verschiedene Kerne. Im ersten Fall mit mindestens zwei Markierungen gleicher Farbe gilt sogar M_other=0 und M_active invertierbar. Bei M_other=0 ist wegen (5) M_active=τ(T−τI) auf dem Block (mit Vorzeichen gemäß Charakteristik 2). Die Diagonalisierbarkeit der Begleitmatrix verlangt zusätzlich, dass T auf dem Block invertierbar ist: Für das Matrixpolynom β²I+β T+N ist die Ableitung T; bei M_other=0 wäre andernfalls die Eigenwurzel nicht semisimpel. Ein genauer allgemeiner Nachweis der Ableitungsbedingung steht in §3.2.

**hergeleitet (Prosa)** — Diese Farbregel ist ein eigener, sehr kleiner Filter für eine Inzidenzsuche. Sie ist nicht bereits in der bloßen Markierungszahl m_L=2 enthalten. Die Abzählung in §4 verwendet nur (13), nicht die gesamte Farbinzidenz, und ist deshalb bewusst eine Relaxation.

### 2.4 Träger K und Blockrang (26)

**hergeleitet (Prosa)** — Für P∈K gilt nach (C21) bei jeder defekten Geraden

\[
 \operatorname{pr}_P z_L=s_L n_L(P)^{-1}k_P,\quad
 \operatorname{pr}_P Tz_L=s_L n_L(P)^{-1}T_Pk_P,\quad
 \operatorname{pr}_P Nz_L=s_L n_L(P)^{-1}N_Pk_P.
\tag{14}
\]

**hergeleitet (Prosa)** — Also liefern die defekten Geraden auf K im z-Slot nur eine Linie. Jeder Zweierblock in K benötigt nach (4) mindestens eine nichtdefekte Gerade durch P, die eine unabhängige z-Projektion liefert. Bei einer regulären nichtdefekten Geraden ist ihre z-Projektion genau auf ihren drei Markierungen nichtnull, und jeder markierte Vektor ist ein gemeinsamer Eigenvektor von T_P,N_P (Interpolation wie §5.1 der Vorarbeit). Die drei Eigenwertpaare einer solchen Geraden sind verschieden, denn die drei Koeffizientenquadriken besitzen unterschiedliche Nullstellenpaare, und ihr Koeffizient bei (1:0) ist nichtnull durch FE. Daher kann jede reguläre nichtdefekte Gerade höchstens eine E_*-Markierung besitzen.

**hergeleitet (Prosa)** — Sei p=|K|, b_K die Anzahl seiner Zweierblöcke, b_s die Anzahl derjenigen, auf denen T_P=τI,N_P=ηI gelten. Jeder K-Einerblock liegt in E_*; jeder der übrigen b_K−b_s Zweierblöcke besitzt E_{*,P}=Fk_P und höchstens eine reguläre nichtdefekte Markierung außerhalb E_*: Zwei verschiedene solche Markierungsrichtungen plus Fk_P wären drei gemeinsame Eigenlinien und würden beide Operatoren skalar machen. Bezeichne R_n die Zahl regulärer nichtdefekter Geraden, E_n die Zahl nichtdefekter Ausnahmegeraden. Da eine solche Ausnahmegerade höchstens zwei Markierungen und zwei Zweierblöcke hat, folgen die notwendigen Zahlenbedingungen

\[
 \begin{gathered}
 d_K=p+b_K,\quad b_K\le3R_n+2E_n,\quad b_s\le R_n+2E_n,\\
 M_K\le R_n+(b_K-b_s)+2E_n,\qquad
 \dim E_*\cap X_K=p+b_s,\quad \dim E_*\le10.
 \end{gathered}
\tag{15}
\]

**hergeleitet (Prosa)** — M_K ist die Gesamtzahl aller Markierungen auf K; auf K liegen keine defekten Geraden. Die letzte Dimensionsschranke benutzt (10) und Rang π₀=9. Die Kapazität d_K+2b_K gilt daneben.

**hergeleitet (Prosa)** — Hier ist noch eine Konsequenz der Präsentation besonders nützlich. Für jede projektive Gerade G ist die Projektion

\[
 \boxed{\operatorname{pr}_{X_G}V_\infty=X_G.}
\tag{16}
\]

**hergeleitet (Prosa)** — Zum Nachweis: Wäre π₀ auf der Summe der Blöcke außerhalb G nicht surjektiv nach F⁹, gäbe es ein nichtnulliges Funktional ξ auf F⁹, das die q-Zeilen dort annihiliert. Der entsprechende Vektor j=Qξ∈J ist nichtnull. Sein Y-Teil ist auf G getragen. Für die Linearform D_G der Geraden gilt D_G(a)j∈S und sein Y-Teil ist null. Wegen U=0 also D_G(a)j=0. Das ist unmöglich: In A₉ ist J=HP₁ mit injektiver formaler linearer Auswertung; eine lineare H-Polynomspalte L für j würde D_G L in den quadratischen Kern F·(X₀²,X₁²,X₂²) bringen. Eine nichtnullige Linearform kann nicht alle drei Koordinatenquadrate teilen; somit D_G L=0 formal, L=0, j=0. Daher ist π₀ auf dem Komplement von X_G surjektiv. Jeder beliebige Vektor in X_G lässt sich durch einen Vektor im Komplement zu π₀=0 ergänzen. Das zeigt (16). Es reicht, eine Gerade durch einen gegebenen Punkt bzw. zwei Punkte zu nehmen; die entsprechende Projektion auf Teilblöcke ist ebenfalls surjektiv.

**hergeleitet (Prosa)** — Insbesondere muss jede nichtdefekte Ausnahmegerade G den Träger K treffen: Wäre K∩G=∅, so wäre die surjektive Projektion in (16) auf den sieben-dimensionalen Quotienten V_∞/Fk faktorisiert, obwohl d_G=8. Diese Inzidenzbedingung ist unabhängig von der Anzahl ihrer Markierungen. Für eine solche Ausnahmegerade ist die Projektion V_∞→X_G sogar ein Isomorphismus.

**hergeleitet (Prosa)** — Für ρ=1 ist der Paaroperator aus (10) auf einem nichtskalaren K-Zweierblock von Rang eins. Die R_d unabhängigen Spalten der regulären defekten Geraden aus (12) haben auf K beide Komponenten null. Deshalb muss für jeden auf einer Geraden liegenden Teil von K die Zahl der dortigen nichtskalaren Zweierblöcke noch zusätzlich in den Rang sieben hineinpassen. (16) gibt insbesondere

\[
 R_d+\begin{cases}
 b_K-b_s,&K\text{ kollinear},\\
 \min(2,b_K-b_s),&K\text{ nichtkollinear}
 \end{cases}\le7.
\tag{17}
\]

**hergeleitet (Prosa)** — Für nichtkollineares K darf man die zwei beliebigen ausgewählten Punkte nehmen, aber nicht pauschal Surjektivität der Projektion auf ganz K unterstellen. Für den kollinearen Fall ist (17) exakt die zusätzliche Ranguntergrenze auf X_K. Damit wird (26) nicht nur lokal, sondern in einer gemeinsamen Rangabrechnung benutzt.

### 2.5 Kollineare Träger und billige defekte Geraden

**hergeleitet (Prosa)** — Liegt K auf L₀, ist π₀ auf der Summe der maximalen Blöcke dieser Geraden von Rang höchstens sechs: In Koordinaten (s,t,0) hat der letzte Faktor modulo Fn₀^[2] die Form (t²,s²) mal einen Skalar, und P⊗(t²,s²) liefert nur die vier binären kubischen Monome. Der Anteil mit letztem Faktor n₀^[2] kostet höchstens zwei weitere Dimensionen. Weil E_*∩V_∞ exakt eine Linie ist, folgt p+b_s≤7. Die Schranke d_K≤8 stammt aus §1.4.

**hergeleitet (Prosa)** — Für p≤4 sind die g_P in k_P=P²⊗g_P sogar sämtlich proportional zu n₀^[2]. Denn modulo dieser Richtung lautet π₀k=0 gerade eine Relation der binären kubischen Auswertungen an p≤4 verschiedenen Punkten; diese sind unabhängig. Somit ist der projizierte Faktor an jedem Punkt null. Bei p=4 wären dann die vier k_P vier unabhängige Linien in E_* (Blockdirektheit), ihre π₀-Bilder hätten Rang zwei, also mindestens zwei Relationen in E_*∩V_∞, im Widerspruch zu (10). Folglich sind kollinear bei ρ=1 nur p∈{3,5,6,7} möglich.

**hergeleitet (Prosa)** — Sei insbesondere p=3 kollinear. Dann gilt (C20) für *jede* defekte Gerade, weil alle drei Komponenten die Richtung n₀^[2] haben. Für eine reguläre defekte Gerade mit k_L≤4 (also d_L≤6) liegt die nichtnullige Projektion von O_L in der gemeinsamen Projektion von X_L; aus der Unabhängigkeit von bis zu fünf quartischen Auswertungen folgt, dass Q=L∩L₀ tatsächlich ein beitragender Blockpunkt sein muss. Er ist ein Einerblock und unmarkiert: Ein Zweierblock würde O_L enthalten (unmöglich), ein markierter Einerblock hätte Projektionsbild null. Außerdem gehört X_Q zu E_*. Denn U_L⊆X_L⊕O_L, und beide Nullstellenauswertungen von U_L sind auf den beiden markierten Blöcken, nicht auf Q, getragen. Die Projektion des U_L-Pfades auf Q ist nichtnull, da andernfalls das Bild von O_L nicht aus den übrigen projizierten Blöcken kompensiert werden könnte (quartische Unabhängigkeit). Somit ist pr_Q z_L≠0: T,N erhalten X_Q und würden sonst alle drei Koeffizienten null machen. Die Gleichungen M_j pr_Q z_L=0 für beide j ergeben X_Q⊆E_*.

**hergeleitet (Prosa)** — Bezeichne solche regulären Geraden mit d_L≤6 als billig, alle übrigen defekten Geraden als teuer. Für ρ=1 kostet jede teure Gerade sieben Dimensionen, auch eine defekte Ausnahmegerade. Drei solche Geraden kosten zusammen mindestens 21−6=15; K disjunkt davon kostet mindestens drei, also mehr als 17. Höchstens zwei defekte Geraden sind teuer. Für p=3 ist jeder billige Defekt mit einem Einerblock Q auf L₀ außerhalb K verknüpft. Die Anzahl solcher Q ist beschränkt durch 8−d_K (Dimension auf L₀), 7−p−b_s (E_* auf L₀) und die Anzahl der Einerblöcke außerhalb K. Jeder Q trifft höchstens vier der zehn Geraden. Somit, mit b_out als Zahl der Zweierblöcke außerhalb K und E_d als Zahl defekter Ausnahmegeraden,

\[
 R_d+E_d\le2+4\min(8-d_K,7-p-b_s,17-d_K-2b_{out})\qquad(p=3, K\text{ kollinear}).
\tag{18}
\]

**hergeleitet (Prosa)** — Die Projektion von O_L modulo Fn^[2] ist in dieser Rechnung notwendig nichtnull, weil der letzte Faktor n₀^[2] ist und L≠L₀. Ich übertrage (18) deshalb nicht unbesehen auf kollineare K mit mindestens fünf Punkten, bei denen der letzte Faktor von O_L am Schnittpunkt auch die Richtung n^[2] annehmen könnte.

### 2.6 Was noch für einen Ausschluss fehlt

**hergeleitet (Prosa)** — (11), (13), (15)–(18) reduzieren die Kapazitäten; §4 enthält die nach diesen notwendigen Bedingungen verbleibenden ganzzahligen Gruppen. Insbesondere t=10 ist unmöglich: Bei R_d≤7 müssten mindestens drei defekte Ausnahmegeraden vorkommen, die allein mindestens 21−4=17 Dimensionen verbrauchen (oder schon 21−6=15, ausreichend zusammen mit K). Für t=9 verbleibt eine enge Gruppe mit zwei defekten Ausnahmegeraden und sieben regulären defekten Geraden. Die Abzählung ist keine Aussage, dass diese Gruppe realisiert werden kann.

**offen** — Für R_d≤7 fehlt die Unverträglichkeit der Spalten aus den regulären **nichtdefekten** und den Ausnahmegeraden mit dem bereits erzeugten Rangraum aus (12). Ein bloßes Minimum von drei Inzidenzen je aktiver Stelle einer möglichen Abhängigkeit reicht nicht: Bei nichtdefekten regulären Geraden können die beiden Nullstellenauswertungen auf mehreren der drei markierten Blöcke liegen. Das bipartite Argument aus §2.2 gilt nur für die regulären defekten Geraden. Ebenso darf bei einer Ausnahmegeraden der quartische Projektionskern nicht als Summe der einzelnen markierten Linien behandelt werden.

**hergeleitet (Prosa)** — Konkretes nächstes Matrixproblem: Wähle die zehn kubisch unabhängigen Normalen, die direkten Blöcke (1), deren Operatoren und k. Für jede reguläre nichtdefekte Gerade interpoliere die drei quadratischen Koeffizienten in ihren drei markierten Quadratrichtungen; (8) multipliziert auf jedem markierten Block mit dem nichtnulligen Faktor (P_i−a_i)/c_i. Für die regulären defekten Geraden verwende die exakten Spaltenpaare (12); für die Ausnahmegeraden die gesamte lokale Gleichung (14) mit X_L und dem quartischen Projektionskern. Verlange, dass die zusammengefügte Matrix in (11) Rang sieben hat, dass die Bildprojektionen auf K die zusätzlichen Ränge (17) besitzen, dass die Begleitmatrizen diagonalisierbar sind, und dass (4) erfüllt ist. Die fehlende Aussage wäre, dass diese gemeinsame Matrix unter der Kubikbedingung entweder Rang mindestens acht hat oder einen Blockrang bzw. Spektraltest verletzt. Die neue Formulierung hat keinen freien Defektvektor pro Gerade: Es ist derselbe k, und die Parameter β₁,β₂ sind global fest. Die Einträge sind daher exakt prüfbar, auch über Körpererweiterungen. Ein Rangwiderspruch für alle verbleibenden Konfigurationen ist hier nicht hergeleitet.

## 3. Teil 2: ρ=2, K nichtkollinear, gemeinsame Nullstelle

### 3.1 Nullstelle ohne singuläre Scherung normieren

**übernommen (Quelle)** — Vorarbeit §4: Ohne gemeinsame Nullstelle sowie bei kollinearem K tritt bereits ein Widerspruch ein. Hier also mindestens eine reguläre defekte Gerade, K nichtkollinear und |K|≥5. Die einzige gemeinsame Nullstelle von (C14) sei (β:1); der Parameter (1:0) ist wegen k≠0 ausgeschlossen. Aus der Nullstelle folgt in Charakteristik 2

\[
 Nk=\beta^2 k+\beta Tk,\qquad k,Tk\text{ unabhängig},\qquad
 K_2(x,y)=(x+\beta y)\big((x+\beta y)k+yTk\big).
\tag{19}
\]

**hergeleitet (Prosa)** — Die Unabhängigkeit ist nötig: Wäre Tk proportional zu k, wäre auch Nk proportional zu k und ρ=1. Die Nullstelle ist einfach als gemeinsame Vektornullstelle, da Tk≠0. Man kann sie ohne Änderung der a-Punkte auf (0:1) legen: Ersetze in allen lokalen Rahmen b durch b+βa und p durch p+βq, belasse a,q. Dies ist ein gemeinsamer invertierbarer innerer Koordinatenwechsel, der das Matrixmultiplikationstensorformat erhält; in Charakteristik 2 ist das Vorzeichen in der rechten Transformation dasselbe. Die drei Koeffizienten aus Familie (18) transformieren zu

\[
 z'=z,\qquad l'=l,\qquad n^{\mathrm{row}\prime}=n^{\mathrm{row}}+\beta l+\beta^2z.
\tag{20}
\]

**hergeleitet (Prosa)** — Damit T'=T, N'=N+βT+β²I. Die Begleitmatrix wird durch den Basiswechsel (v,w)↦(v,w+βv) konjugiert; ihre Eigenwerte werden um β verschoben. B' hat denselben Kern wie B, da die drei Kontraktionen durch eine invertierbare Dreiecksmatrix transformiert werden. Der Vektor k, die Blockzerlegung, K, A_i, die a-Punkte sowie die Defektkoeffizienten s_L bleiben unverändert. Auch die Ω-Normalen bleiben unverändert. Der Übergang bewahrt die FE-Bedingung, denn a bleibt und gleiche b-Daten werden durch dieselbe Addition verändert. Im Folgenden schreibe ich daher ohne Striche

\[
 \boxed{Nk=0,\qquad k,Tk\text{ unabhängig},\qquad
  k,Tk\in V_\infty,\qquad K_2(x,y)=x(xk+yTk).}
\tag{21}
\]

**hergeleitet (Prosa)** — Auf jeder regulären defekten Geraden ist der markierte Punkt P_L nun proportional zu b_L (mit b_{0,L}≠0, weil P_L ein affiner Y-Punkt ist). Das ist der gemeinsame Parameter als *zweite* Spalte, nicht als erste. Anders als bei der direkten Scherung zum ersten Spaltenparameter braucht dabei kein Y-Term aus der skalierten Karte entfernt zu werden.

### 3.2 Semisimplizität am gemeinsamen Parameter und Blockkosten

**hergeleitet (Prosa)** — Für jedes Block-Matrixpolynom M_P(x)=x²I−xT_P+N_P und jede Eigenwurzel α hat die Begleitmatrix den Eigenraum {(v,αv):M_P(α)v=0}. Ein verallgemeinerter Eigenvektor (w,u) mit (C_P−αI)(w,u)=(v,αv) existiert genau dann, wenn M_P(α)w=(T_P−2αI)v: Die erste Zeile liefert u=αw+v, die zweite diese Gleichung. Diagonalisierbarkeit schließt dies für v≠0 im Eigenraum aus. Da Kern und Kokern von M_P(α) gleichdimensioniert sind, ergibt sich in Charakteristik 2 der notwendige Isomorphismus

\[
 T_P:\ker M_P(\alpha)\longrightarrow X_P/\operatorname{im}M_P(\alpha)
 \quad\text{(nach Projektion)}.
\tag{22}
\]

**hergeleitet (Prosa)** — In der Normierung (21) heißt das insbesondere: Auf jedem P∈K gilt N_P k_P=0 und T_P k_P∉im N_P. Das gilt auch bei nichtkommutierenden T_P,N_P. Ein K-Einerblock hat N_P=0 und T_P≠0. Ein K-Zweierblock hat entweder N_P=0 und T_P invertierbar, oder rk N_P=1, ker N_P=Fk_P und T_P k_P∉im N_P. Im zweiten Fall, wenn T_P k_P nicht proportional zu k_P ist, kann eine reguläre nichtdefekte Gerade nur eine gemeinsame Eigenlinie markieren, die nicht Fk_P ist. Zwei verschiedene reguläre nichtdefekte Markierungen würden T_P,N_P simultan in diesen Eigenlinien diagonalisieren und damit ker N_P invariant machen, Widerspruch. Falls alle nichtdefekten Geraden regulär sind, ist auf einem solchen Block wegen (4) genau eine entsprechende Markierung nötig. Ein nichtdefekter Ausnahmeblock darf hier nicht durch das reguläre Interpolationsargument ersetzt werden.

**hergeleitet (Prosa)** — Eine weitere Verschärfung der Trägerkosten: Für K nichtkollinear ist

\[
 \operatorname{rk}\pi_0|_{X_K}\ge4,
 \qquad \boxed{d_K\ge6.}
\tag{23}
\]

**hergeleitet (Prosa)** — Begründung: Wähle drei nichtkollineare Punkte P₁,P₂,P₃ in K. Schreibe q_P=π₀k_P=P⊗g_P, mit g_P≠0. Ihre drei q_P sind unabhängig (P₁,P₂,P₃ als Basis im ersten Faktor). Angenommen, der Rang aller q_P wäre nur drei. Dann ist für jeden weiteren P die reine Tensorform P⊗g_P eine Linearkombination der drei q_{P_i}. Da P_i eine Basis bilden, müssen alle g_{P_i}, deren Koeffizienten in der P-Entwicklung nichtnull sind, zu g_P proportional sein. Alle drei g_{P_i} können nicht proportional sein, denn ein gemeinsamer letzter Faktor müsste die drei unabhängigen P_i^[2] annihilieren. Es kann also höchstens ein Paar unter ihnen proportional sein. Gibt es kein solches Paar, kann kein weiterer Punkt vorkommen. Gibt es genau eines, liegen alle zusätzlichen Punkte auf dessen Verbindungsgerade, und die Komponente des dritten Basisvektors q_{P_j} tritt in keinem weiteren q_P auf. Das widerspricht der Relation Σ_{P∈K}q_P=π₀k=0 mit vollem Träger. Somit haben schon die q_P Rang mindestens vier, folglich auch π₀|X_K. Da das unabhängige Paar k,Tk in dessen Kern liegt, folgt (23).

**hergeleitet (Prosa)** — Speziell d_K=6, p=5 bedeutet vier Einerblöcke und einen Zweierblock. Auf diesem muss T_P k_P nichtproportional zu k_P sein: Sonst lägen k,Tk in der fünfdimensionalen direkten Summe der Linien Fk_P, deren π₀-Kern nach dem obigen Rang-vier-Argument höchstens eindimensional ist. Dies ist ein zusätzlicher exakter Strukturtest, den die bloße Kostenzählung in §4 nicht als weitere Fallverzweigung enthält.

### 3.3 Der exakte Rang-sieben-Test mit Ableitung

**hergeleitet (Prosa)** — Verwende die Repräsentanten v_L aus (8) im normierten Rahmen. Das Verschieben b↦b+βa verändert c_i nicht und lässt v_L unverändert; die gepaarten q,p-Zeilen ändern sich nur durch einen gemeinsamen invertierbaren Spaltenoperator. Somit spannen [v_L] weiter V_∞/Fk. In der Normierung (21) ist die gemeinsame Nullstelle der Wert N, und die Ableitung in der Koordinate x bei x=0 ist T. Betrachte die lineare Abbildung

\[
 \mathcal M:V_\infty\longrightarrow\mathcal V\oplus(\mathcal V/F Tk),
 \qquad v\longmapsto(Nv,Tv+F Tk).
\tag{24}
\]

**hergeleitet (Prosa)** — Ihr Kern ist exakt Fk: Bei Nv=0 und Tv=αTk hat v−αk alle drei B-Kontraktionen null, da es in V_∞ liegt und seine T- und N-Bilder null sind. Also ist v−αk∈Fk. Wegen Tk≠0 und T(v−αk)=0 ist v−αk=0. Umgekehrt liegt k im Kern. Damit folgt der genaue gemeinsame Rangtest

\[
 \boxed{\operatorname{rk}[(Nv_L,Tv_L+F Tk)]_{L\in\Omega}=7.}
\tag{25}
\]

**hergeleitet (Prosa)** — Die Quotientenbildung im zweiten Slot ist wesentlich. Bei ρ=2 wird k durch die Ableitung nicht annihiliert; zwei Repräsentanten derselben Klasse können T-Bilder mit Differenz in F Tk haben. Deshalb ist ein Test mit dem ungequotientierten Paar und Sollrang sieben nicht zulässig. Tatsächlich hat v↦(Nv,Tv) auf V_∞ den Kern null und Rang acht: B(v)=0 würde v∈Fk liefern und Tk≠0. Dies betrifft den ganzen Definitionsraum, nicht notwendig den Rang der zehn gewählten Repräsentanten ohne k.

**hergeleitet (Prosa)** — Für eine reguläre defekte Gerade L gilt in (21) wie in (12)

\[
 Nz_L=\lambda b_L^2\otimes n_L^{[2]}\in X_{P_L},\qquad
 Nv_L=b_{0,L}^{-1}Nz_L\ne0.
\tag{26}
\]

**hergeleitet (Prosa)** — Auf K ist pr_K Nv_L=0, dagegen gilt für die Ableitung nach (14)

\[
 \operatorname{pr}_P Tv_L=
 \frac{s_L(P_i-a_i)}{c_i n_L(P)}T_P k_P\qquad(P\in K),
\tag{27}
\]

**hergeleitet (Prosa)** — wobei i die Wahl aus (8) bezeichnet. Bei Wechsel von i ändert sich das ganze T-Bild höchstens um ein Vielfaches von Tk. Die lokale Nichtinzidenz bleibt im Ableitungsslot also gerade erhalten; sie wird durch die gemeinsame Nullstelle nicht aus dem ganzen System entfernt.

**hergeleitet (Prosa)** — Sei m_P^d die Anzahl der regulären defekten Geraden, die bei P ihre einzige Markierung haben. Dann Σ_P m_P^d=R_d und m_P^d≤4, bei Einerblöcken ≤1. Wegen verschiedener Normalen hat der Rang der Spalten (26) innerhalb X_P den Wert min(d_P,m_P^d). Die Summe dieser Ränge ist der Rang der N-Bilder der regulären defekten Geraden. Ist b_r die Anzahl K-Zweierblöcke mit rk N_P=1, liefert (16) bei zwei beliebig ausgewählten solchen Punkten mindestens min(2,b_r) weitere Dimensionen im auf K projizierten N-Bild von V_∞. Die Spalten (26) liegen außerhalb K. Wegen k∈ker N gilt dim N(V_∞)≤7, daher

\[
 \boxed{\sum_P\min(d_P,m_P^d)+\min(2,b_r)\le7.}
\tag{28}
\]

**hergeleitet (Prosa)** — Wenn zwei verschiedene reguläre Defektgeraden dieselbe Markierung haben, muss N_P sogar invertierbar sein (Rang der beiden unabhängigen Markierungsrichtungen ist zwei). Bei einem Einerblock mit einer solchen Markierung ist N_P≠0. Keiner dieser Blöcke liefert also einen Eigenvektor zum gemeinsamen Parameter. (28) ist bereits ein konkreter, über jedem Körper gültiger Rangfilter; er ist schwächer als (25), weil er die gemeinsame Ableitung und die Rangkopplung zu den nichtdefekten Geraden weglässt.

**hergeleitet (Prosa)** — Auf K fordert (4) wie in Teil 1, dass jeder Zweierblock mindestens eine nichtdefekte Gerade mit einer vom k_P unabhängigen z-Projektion besitzt. Damit b_K≤3R_n+2E_n. Anders als bei ρ=1 sind die k_P nicht notwendig gemeinsame Eigenvektoren von T und N; daher darf man die gemeinsame Eigenwertpaar-Abrechnung (15) für M_K nicht übernehmen. Im Programm benutze ich für ρ=2 nur die Kapazität d_K+2b_K und M_K≤3R_n+2E_n.

### 3.4 Kontrolle der simultanen Scherung zum gemeinsamen Parameter

**hergeleitet (Prosa)** — Um den in §6 der Vorarbeit vorgeschlagenen Hebel genau zu prüfen, verwende ich hier zunächst die ursprüngliche Nullstelle (β:1), nicht die verschobene Normierung (21). Für einen formalen Parameter w sei a' = a+w b, b'=b, q'=q−wp, p'=p. In Charakteristik zwei sind die neuen Koeffizienten des homogenen Pfades

\[
 z'=M(1,w)z,\qquad l'=l,\qquad n^{\mathrm{row}\prime}=n^{\mathrm{row}},
 \quad M(1,w)=I+wT+w^2N.
\tag{29}
\]

**hergeleitet (Prosa)** — Diese Rechnung erfolgt zunächst vor der stellenweisen skalierenden Normierung. Über F(w) ist M(1,w) invertierbar (Wert bei w=0 ist I). Daher lautet die neue Blockoperator-Darstellung, mit denselben direkten Blockräumen,

\[
 T'=T M(1,w)^{-1},\quad N'=N M(1,w)^{-1}.
\tag{30}
\]

**hergeleitet (Prosa)** — Bei generischem w kann man die erste Spalte skalieren, weil ihre nullte Komponente nicht identisch null ist. Die stellenweise Normierung multipliziert die drei Pfadkoeffizienten derselben Stelle mit demselben Nichtnullskalar und ändert deshalb (30) nicht. Die Y-Punkte bleiben die Punkte P ihrer Rang-eins-Geraden; die Ω-Pfade werden durch den gemeinsamen inneren Basiswechsel umparametrisiert. Es wird keine Vertauschbarkeit von T und N gebraucht, die Reihenfolge in (30) ist die richtige.

**hergeleitet (Prosa)** — Mit B'=(π₀,π₀T',π₀N') gilt über dem generischen Körper

\[
 B'(M(1,w)v)=(\pi_0M(1,w)v,\pi_0Tv,\pi_0Nv),\qquad D'=M(1,w)D.
\tag{31}
\]

**hergeleitet (Prosa)** — Der generische Rangverlust bleibt also eine Linie, nicht automatisch null. Insbesondere ergibt (19)

\[
 M(1,w)k=(1+w\beta)\big((1+w\beta)k+wTk\big).
\tag{32}
\]

**hergeleitet (Prosa)** — Falls β≠0, ist der gemeinsame Parameter als erste Spalte die Spezialisierung w=β^{-1}; dort wird M(1,w)k=0. Entfernt man vor der Spezialisierung den gemeinsamen Linearfaktor, bleibt aber der Nichtnullvektor β^{-1}Tk übrig. Das ist eine rein algebraische Spezialisierung eines polynomialen Repräsentanten; man darf daraus nicht B' am speziellen Parameter mittels (30) definieren, denn M ist dort singulär. Bei β=0 kann man den Parameter zunächst durch eine Translation der zweiten Spalte zu einem nichtnulligen β verschieben oder den homogenen Ausdruck M(x,y) verwenden. Der Sachverhalt ist derselbe.

**hergeleitet (Prosa)** — Für jeden P∈K enthält ker M_P(β,1) mindestens Fk_P. Nach (22) gibt es dort mindestens einen Begleitmatrix-Eigenvektor zum Eigenwert β. In der rekonstruierten Y-Eigenbasis ist damit mindestens ein Y-Summand je K-Block vorhanden, dessen innere Zeilenrichtung (1,β) bei w=β^{-1} die erste α-Spalte zum Nullvektor macht. Das ist unabhängig davon, welche Eigenbasis innerhalb des Eigenraums gewählt wird; mindestens seine Dimension viele Y-Summanden besitzen diesen Eigenwert. Somit verletzt die spezialisierte Zerlegung die Voraussetzung a₀=1 auf allen Summanden. Auf einer regulären defekten Ω-Geraden trifft die erste Spalte zwar gleichzeitig die markierte Y-Richtung, aber dies geschieht in genau diesem singulären Rahmen. Die FE-Aussage der *generischen* skalierten Zerlegung verbietet diese spezialisierte Kollision nicht. Ein outer GL₃-Wechsel kann eine vollständig verschwindende erste α-Spalte nicht wieder nichtnull machen.

**offen** — Die Scherung liefert also keinen unmittelbaren Ausschluss. Der konkrete Verlust ist der singuläre Operator M und die fehlende generische SC-Voraussetzung auf den betreffenden Y-Summanden. Ein Argument, das diese Terme gesondert behandelt und trotzdem eine neue vollrangige Projektion auf 𝓥 erzwingt, wäre nötig. Die Verschiebung (20) ist für den ersten prüfbaren Schritt vorzuziehen: Sie gibt eine gemeinsame Wurzel, ohne eine singuläre inverse Matrix einzuführen, und führt direkt zu (25) und (28).

### 3.5 Das verbleibende Matrixproblem

**hergeleitet (Prosa)** — Für ρ=2 bleibt nach (23),(28) und §4 insbesondere noch der Fall ohne Ausnahmegeraden übrig. Die Rangbedingung an der gemeinsamen Nullstelle allein kann bei mehreren Markierungen auf einem Zweierblock weniger Rang als Markierungszahl liefern. Anders als bei ρ=1 gibt es nur eine markierte Nullstelle pro regulärer defekter Gerade, also keine zweite Endpunktfarbe für das bipartite Argument. Die zweite Information ist (27), die aber *modulo F Tk* gerechnet werden muss. Diese Zusatzinformation ist nicht durch eine zweite frei markierbare Gerade ersetzbar.

**offen** — Der genaue fehlende Schritt ist die Unverträglichkeit der gekoppelten Matrix (25) mit (14), den zehn Kubikauswertungen und der Blocksemisimplizität (22). Ein Rechner kann in der Normierung Nk=0 die Matrizen der Blöcke in der Größe eins oder zwei ansetzen, k mit vollem K-Träger wählen, π₀k=π₀Tk=0 und rk[k,Tk]=2 prüfen, und für jede defekte Gerade den einen markierten Punkt P_L=b_L/b_{0,L} festlegen. Danach sind die N-Spalten (26) explizit, die T-Spalten auf K durch (27) gekoppelt, und außerhalb K müssen die ganzen lokalen Pfade (2),(14) erfüllt werden. Der gemeinsame Rang sieben von (25) ist erforderlich, ebenso (4), dim ker B=1 und der volle Θ-/Kubikrang zehn. Derivate auf K sind nicht unabhängig je Gerade. Die hier verwendeten skalaren Kapazitäts- und Ranguntergrenzen ergeben keinen allgemeinen Widerspruch; ein solcher für die verbleibende Matrixkonfiguration wird nicht behauptet.

## 4. Ganzzahlige Abzählung (Teil 1 und Teil 2)

**hergeleitet (Prosa)** — Die folgende Rechnung ist eine bewusst notwendige **Relaxation**, keine Enumeration projektiver Geradenkonfigurationen oder Brent-Verfahren. Ich zähle aggregierte Tupel; die Zahlen sind weder Algorithmenzahlen noch Äquivalenzklassen der vollständigen Geometrie. Die Eingänge sind im Einzelnen:

**hergeleitet (Prosa)** — (i) Zehn Ω-Geraden; R=R_d≥1 regulär defekt, ed=E_d defekt außergewöhnlich, en=E_n nichtdefekt außergewöhnlich, nr=R_n=10−R−ed−en≥0. Bei ρ=1 außerdem t=R+ed≥2. Bei ρ=2 nur nichtkollineare K. Jeder nichtdefekte reguläre Strang verlangt drei Markierungen, jeder defekte reguläre 3−ρ. Die Ausnahmegeraden kosten 8 bzw. 8−ρ Dimensionen; ihre Markierungs- und Zweierblockzahl ist höchstens 2 bzw. 2−ρ. Jeder Zweierblock auf einer solchen Geraden ist für sie markiert. Alle defekten Geraden meiden K.

**hergeleitet (Prosa)** — (ii) Gesamtbudget 17, p=|K|, bk=b_K, dk=p+bk, out=17−dk, bo=b_out, b=bk+bo≤8. Jeder Einerblock kostet eine, jeder Zweierblock zwei Dimensionen; höchstens eine bzw. vier Markierungen. Eine Blockmenge der Dimension d trägt höchstens cap(d)=4 floor(d/2)+(d mod 2) Markierungen, bei genau b' Zweierblöcken höchstens d+2b'. Insgesamt gilt die feinere Schranke 17+b+f bei f vierfach markierten Punkten. Für f≤4 wird f≤min(b,4) eingesetzt; bei f=5 gilt Kapazität≤27 (Vorarbeit §2); f>5 ausgeschlossen. Bei ρ=2 ist f=5 wegen einer regulären defekten Gerade mit nur einer Markierung unmöglich. Die Anzahl b_s (rho1) bzw. b_r (rho2) wird im Programm als bs geführt. Die Vorstufe »before« zählt bereits diese Hilfskoordinate, ohne alle ihre zusätzlichen Schranken anzuwenden.

**hergeleitet (Prosa)** — (iii) Zwei Linien schneiden sich höchstens in einem Block der Dimension zwei. Bei ρ=2 ist eine defekte Ausnahmegerade nur aus Einerblöcken gebildet, damit ist ihr Schnittabzug höchstens eins. Drei nichtdefekte Ausnahmegeraden kosten mindestens 24−6=18; drei defekte Ausnahmegeraden kosten bei ρ=1 mindestens 21−6=15 plus mindestens drei K-Dimensionen; bei ρ=2 mindestens 18−3=15 plus mindestens fünf K-Dimensionen. Somit ed,en≤2. Allgemein ist Summe der Einzelkosten minus Summe aller paarweisen Schnittobergrenzen eine untere Kostenschranke, auch bei Konkurrenz. Für ρ=2 sind drei Ausnahmegeraden ausgeschlossen: Bei zwei defekten und einer nichtdefekten kosten sie mindestens 6+6+8−3=17; K müsste dann auf der einzigen nichtdefekten Ausnahmegeraden liegen und wäre kollinear. Eine defekte und zwei nichtdefekte kosten mindestens 6+8+8−(1+1+2)=18. Für ρ=1 ist eine defekte und zwei nichtdefekte ausgeschlossen: Bei verschiedenen Schnittpunkten kann die defekte Gerade mit höchstens einem Zweierblock insgesamt höchstens drei Dimensionen an den beiden Schnitten sparen, zusammen höchstens fünf; Kosten 7+8+8−5=18. Bei Konkurrenz beträgt der Abzug höchstens vier, also erst recht zu wenig.

**hergeleitet (Prosa)** — (iv) Sonderfall ρ=1, ed=2,en=1: Die Vereinigung der beiden defekten Ausnahmegeraden kostet 14−j mit Schnittblockdimension j∈{0,1,2}. Bei j=0 ist ihr Schnitt mit der nichtdefekten Ausnahmegeraden höchstens vier, also Gesamtbudget mindestens 18. Bei j=2 verbraucht der gemeinsame Zweierblock den jeweils einzigen Zweierblock beider Defektgeraden; die dritte Gerade kann deshalb höchstens zwei Dimensionen aus deren Vereinigung treffen, wieder mindestens 18. Also j=1; Mindestkosten 13+8−4=17, Gleichheit verlangt die beiden zweidimensionalen Schnitte mit der dritten Gerade, und alle restlichen Blöcke liegen in dieser Vereinigung. K liegt damit auf der nichtdefekten Ausnahmegeraden und ist kollinear. Außerhalb derselben gibt es nur Einerblöcke, Gesamtdimension neun. Die regulären nichtdefekten Geraden brauchen jeweils mindestens zwei Markierungen außerhalb, die regulären defekten mindestens eine. Notwendig 2nr+R≤9. Bei allgemein en=1 reichen als notwendige Bedingung 2nr+(2−ρ)R≤cap(9); bei en=2, deren Vereinigung mindestens 14 kostet, nr≤cap(3). Diese Rechnungen benutzen nur die Zahl der Schnittpunkte, keine zusätzliche geometrische Annahme.

**hergeleitet (Prosa)** — (v) Kosten der Vereinigung der defekten Ausnahmegeraden außerhalb K: Für ed=0 ist das leere System (D,bi,spent)=(0,0,0). Bei ed=1 ist D=8−ρ, 0≤bi≤2−ρ, mindestens bi Markierungen der Vereinigung sind für die defekte Ausnahmegerade verbraucht. Bei ed=2, Schnittblockdimension j, D=2(8−ρ)−j, bi≤2(2−ρ), bei j=2 genau ein gemeinsamer Zweierblock (bi=1), und mindestens bi+[j=2] Markierungen sind für die beiden Geraden verbraucht. j≤1 bei ρ=2. Die Vereinigung muss in die out-Dimension mit bo Zweierblöcken und out−2bo Einerblöcken passen, insbesondere D−2bi≤out−2bo. Es wird nur die untere Grenze für verbrauchte Markierungen gezählt, nicht vorausgesetzt, dass die Ausnahmegeraden keine anderen Markierungen haben. Dies erklärt die Existenzquantifizierung über mögliche Vereinigungsdaten im Code.

**hergeleitet (Prosa)** — (vi) K aus (C16): kollinear p≥3, nichtkollinear p≥5. Bei kollinearem K gilt dk≤8 und vier kollineare Zweierblöcke sind ausgeschlossen (§1.4). Aus (26) der Familie gilt bk≤3nr+2en, weil jeder K-Zweierblock wenigstens einen unabhängigen z-Beitrag einer nichtdefekten Gerade benötigt; eine reguläre nichtdefekte Gerade trifft hierfür nur ihre drei markierten Blöcke, eine außergewöhnliche enthält höchstens zwei Zweierblöcke. M_K≤min(dk+2bk,3nr+2en). Die Minimalzahl regulärer Markierungen Mreg=3nr+(3−ρ)R muss in das Gesamtbudget abzüglich spent passen. Alle regulären defekten Markierungen liegen außerhalb K. Das Außenbudget ist Mout=out+2bo; damit Mreg≤M_K+Mout−spent und (3−ρ)R≤Mout.

**hergeleitet (Prosa)** — (vii) Zusätzliche Filter »after«: Bei ρ=1 R≤7, p+bs≤10 bzw. ≤7 bei kollinearem K; dort p∈{3,5,6,7}. bs≤nr+2en, M_K zusätzlich ≤nr+(bk−bs)+2en. Die Rangbedingung (17) wird benutzt. Für kollineares p=3 kommt (18) hinzu. Bei ρ=2 wird dk≥6 eingesetzt; der Rangfilter (28) wird durch eine kleine dynamische Programmierung für die Zahl der möglichen Markierungen auf den Außenblöcken geprüft. Auf einem Einerblock sind 0 oder 1 reguläre defekte Markierung zulässig, auf einem Zweierblock 0 bis 4. Der jeweilige Rangpreis ist min(d_P,j) für j Markierungen. Der verfügbare Rang beträgt höchstens 7−min(2,bs). Die DP prüft, ob die R Markierungen überhaupt mit diesem Rangbudget verteilt werden können. Sie behauptet keine Existenz einer zugehörigen Inzidenzkonfiguration.

**offen** — Nicht vollständig in der Ganzzahlrechnung kodiert sind u.a. die Farbregel von §2.3, sämtliche Schnittinzidenzen einschließlich des Treffens von K durch jede nichtdefekte Ausnahmegerade (§2.4), die exakte gemeinsame Matrix (11)/(25), die zusätzlichen T/N-Bedingungen auf einzelnen K-Zweierblöcken, sowie die Kubik-Unabhängigkeit jenseits der Kapazität f≤5 und der Konkurrenzschranke vier. Deshalb sind verbleibende Tupel nur Obermengen der algebraisch möglichen Konfigurationen. »before« ist die hier definierte Ausgangsrelaxation, keine historische oder unabhängige Restliste des Repositories. »after« bedeutet ausschließlich die oben dokumentierten numerischen Filter.

**hergeleitet (Prosa)** — Vollständig ausgeführtes Python-Skript (Standardbibliothek):

```python
from itertools import product
from collections import defaultdict
from functools import lru_cache

# Necessary scalar relaxation only. A two-block has dimension 2.
def cap(d):
    return 4*(d//2)+d%2

@lru_cache(None)
def root_rank_possible(ones, twos, marks, budget):
    # rho=2: at a one-block at most one mark; at a two-block
    # 0..4 marks, with rank cost min(2,j).  Ignore incidences.
    states={(0,0)}
    for d in [1]*ones+[2]*twos:
        states={(m+j,r+min(d,j)) for m,r in states
                for j in range((1 if d==1 else 4)+1)
                if m+j<=marks and r+min(d,j)<=budget}
    return any(m==marks for m,r in states)

@lru_cache(None)
def defect_exception_union(rho, ed, out, bo):
    # dimensions, number of two-blocks, marks spent on defect exceptions
    if ed==0: return ((0,0,0),)
    d=8-rho
    if ed==1:
        raw=[(d,b,b) for b in range(3-rho)]
    elif ed==2:
        raw=[]
        for j in range(3 if rho==1 else 2):
            for b in range(2*(2-rho)+1):
                if j==2 and b!=1: continue
                raw.append((2*d-j,b,b+(j==2)))
    else: return ()
    return tuple((D,b,M) for D,b,M in raw
                 if D<=out and b<=bo and 0<=D-2*b<=out-2*bo)

# Per tuple: (rho,geometry,R,ed,en,p,bK,b,b_special)
# b_special: rho=1 scalar common-pair two-blocks;
# rho=2 two-blocks where the common-root matrix has rank one.
def enumerate_cases(rho, strengthened):
    result=[]
    for R,ed,en in product(range(1,11),range(3),range(3)):
        t=R+ed; nr=10-t-en
        if nr<0 or (rho==1 and t<2): continue
        if strengthened and rho==1 and R>7: continue
        # All pair-intersections of exception lines are <=2; a rho=2
        # defective exceptional line has only one-blocks (<=1).
        e=ed+en
        loss=0
        types=[8-rho]*ed+[8]*en
        for i in range(e):
            for j in range(i):
                loss+=1 if rho==2 and (i<ed or j<ed) else 2
        if sum(types)-loss>17: continue
        if rho==1 and ed==1 and en==2: continue
        if rho==2 and ed+en>=3: continue
        if en==1 and 2*nr+(2-rho)*R>cap(9): continue
        if en==2 and nr>cap(3): continue
        if rho==1 and ed==2 and en==1 and 2*nr+R>9: continue
        for geo in (('col','noncol') if rho==1 else ('noncol',)):
            if rho==1 and ed==2 and en==1 and geo!='col': continue
            for p in range(3 if geo=='col' else 5,18):
                for bk in range(p+1):
                    dk=p+bk; out=17-dk
                    if out<0: continue
                    if geo=='col' and dk>8: continue
                    if geo=='col' and p==4 and bk==4: continue
                    if rho==2 and strengthened and dk<6: continue
                    if rho==1 and strengthened and geo=='col' and p not in (3,5,6,7): continue
                    if rho==1 and strengthened and p>10: continue
                    if bk>3*nr+2*en: continue # (26), two-block K incidence
                    for bo in range(out//2+1):
                        b=bk+bo
                        if b>8: continue
                        unions=defect_exception_union(rho,ed,out,bo)
                        if not unions: continue
                        if rho==1 and ed==2 and en==1:
                            unions=tuple((D,x,M) for D,x,M in unions if D==13 and x==2)
                            if not unions: continue
                        for bs in range(bk+1):
                            # rho1 E_* bounds, rho2 common-root rank bound
                            if rho==1:
                                if strengthened and p+bs>(7 if geo=='col' else 10): continue
                                if strengthened and bs>nr+2*en: continue
                                if strengthened:
                                    ns=bk-bs
                                    if R+(ns if geo=='col' else min(2,ns))>7: continue
                                    if geo=='col' and p==3:
                                        # Cheap regular defective lines require a distinct
                                        # unmarked one-block at Q on K-line, in E_*.
                                        Q=max(0,min(8-dk,7-p-bs,out-2*bo))
                                        if R+ed>2+4*Q: continue
                            elif strengthened:
                                if not root_rank_possible(out-2*bo,bo,R,7-min(2,bs)): continue
                            # K only on nondefective lines. Regular nondefective
                            # marks in E_* <=nr; nonscalar two-block K <=1 other.
                            Mk=min(dk+2*bk,3*nr+2*en)
                            if rho==1 and strengthened:
                                Mk=min(Mk,nr+(bk-bs)+2*en)
                            Mreg=3*nr+(3-rho)*R
                            Mout=out+2*bo
                            if (3-rho)*R>Mout: continue
                            # Count only minimum spent exception marks; no claim
                            # that the total bound can be attained.
                            fmax=min(b,4)
                            Cglobal=17+b+fmax
                            if rho==1 and b>=5:
                                Cglobal=max(Cglobal,27)
                            if not any(Mreg+spent<=Cglobal and
                                       Mreg<=Mk+Mout-spent
                                       for D,bi,spent in unions): continue
                            result.append((rho,geo,R,ed,en,p,bk,b,bs))
    return result

for rho in (1,2):
    before=enumerate_cases(rho,False)
    after=enumerate_cases(rho,True)
    print('rho',rho,'aggregate tuples before:',len(before),'after:',len(after))
    for geo in sorted({v[1] for v in after}):
        rows=[v for v in after if v[1]==geo]
        print(' geometry',geo,'tuples',len(rows))
        grp=defaultdict(list)
        for v in rows: grp[(v[3],v[4])].append(v)
        for (ed,en),vs in sorted(grp.items()):
            print('  ed,en=',(ed,en),'R=',sorted({v[2] for v in vs}),
                  'dimK=',sorted({v[5]+v[6] for v in vs}), 'tuples=',len(vs))
    print(' t values:',sorted({v[2]+v[3] for v in after}))
    print(' representative aggregate tuples (not realizations):')
    for geo in sorted({v[1] for v in after}):
        vs=[v for v in after if v[1]==geo]
        print(' ', min(vs), max(vs))
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe:

```text
rho 1 aggregate tuples before: 9397 after: 2880
 geometry col tuples 1507
  ed,en= (0, 0) R= [2, 3, 4, 5, 6, 7] dimK= [3, 4, 5, 6, 7, 8] tuples= 175
  ed,en= (0, 1) R= [2, 3, 4, 5, 6, 7] dimK= [3, 4, 5, 6, 7, 8] tuples= 436
  ed,en= (0, 2) R= [3, 4, 5, 6, 7] dimK= [3, 4, 5, 6, 7, 8] tuples= 532
  ed,en= (1, 0) R= [1, 2, 3, 4, 5, 6, 7] dimK= [3, 4, 5, 6] tuples= 66
  ed,en= (1, 1) R= [1, 2, 3, 4, 5, 6, 7] dimK= [3, 4, 5, 6, 7, 8] tuples= 283
  ed,en= (2, 0) R= [3, 4, 5, 6, 7] dimK= [3, 4] tuples= 7
  ed,en= (2, 1) R= [5, 6, 7] dimK= [3, 4] tuples= 8
 geometry noncol tuples 1373
  ed,en= (0, 0) R= [2, 3, 4, 5, 6, 7] dimK= [5, 6, 7, 8, 9] tuples= 71
  ed,en= (0, 1) R= [2, 3, 4, 5, 6, 7] dimK= [5, 6, 7, 8, 9, 10, 11] tuples= 398
  ed,en= (0, 2) R= [3, 4, 5, 6, 7] dimK= [5, 6, 7, 8, 9, 10, 11, 12, 13] tuples= 808
  ed,en= (1, 1) R= [1, 2, 3, 4, 5, 6, 7] dimK= [5, 6, 7, 8] tuples= 96
 t values: [2, 3, 4, 5, 6, 7, 8, 9]
 representative aggregate tuples (not realizations):
  (1, 'col', 1, 1, 0, 3, 1, 5, 0) (1, 'col', 7, 2, 1, 3, 1, 3, 1)
  (1, 'noncol', 1, 1, 1, 5, 1, 3, 0) (1, 'noncol', 7, 1, 1, 6, 0, 3, 0)
rho 2 aggregate tuples before: 12204 after: 11356
 geometry noncol tuples 11356
  ed,en= (0, 0) R= [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] dimK= [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16] tuples= 3267
  ed,en= (0, 1) R= [1, 2, 3, 4, 5, 6, 7, 8, 9] dimK= [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16] tuples= 3973
  ed,en= (0, 2) R= [3, 4, 5, 6, 7, 8] dimK= [6, 7, 8, 9, 10, 11, 12, 13, 14, 15] tuples= 2771
  ed,en= (1, 0) R= [1, 2, 3, 4, 5, 6, 7, 8, 9] dimK= [6, 7, 8, 9, 10, 11] tuples= 633
  ed,en= (1, 1) R= [1, 2, 3, 4, 5, 6, 7, 8] dimK= [6, 7, 8, 9, 10, 11] tuples= 699
  ed,en= (2, 0) R= [3, 4, 5, 6, 7] dimK= [6] tuples= 13
 t values: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 representative aggregate tuples (not realizations):
  (2, 'noncol', 1, 0, 0, 5, 2, 7, 0) (2, 'noncol', 10, 0, 0, 11, 0, 3, 0)
```

**hergeleitet (Prosa)** — Interpretation: Bei ρ=1 verbleiben 2.880 aggregierte Tupel (1.507 kollinear, 1.373 nichtkollinear) statt 9.397 in der Ausgangsrelaxation; t=10 ist ausgeschlossen. Bei ρ=2 verbleiben 11.356 statt 12.204; d_K≥6 gilt in jeder Gruppe. Insbesondere sind bei zwei defekten Ausnahmegeraden die Kosten auf K exakt sechs. Diese Gruppen enthalten noch numerisch zulässige Konfigurationen, ohne dass eine entsprechende vollständige Zerlegung konstruiert wäre. Die beiden repräsentativen Tupel je geometrischer Klasse in der Ausgabe sind ausschließlich Zeugen der *ganzzahligen* Ungleichungen. Die Resttupel können durch die weiteren exakten Inzidenz- und Matrixbedingungen weiter eingeschränkt werden. Es wurde kein Gröbnerbasislauf, kein vollständiger Feldsuchlauf und kein Lean-Lauf durchgeführt.

## 5. Bilanztabelle

| Gegenstand | Befund | Marke |
|---|---|---|
| Teil 0.1: gemeinsame Parameter ρ=1 | (1:0) nie Nullstelle; τ=β₁+β₂≠0 | hergeleitet (Prosa) |
| Teil 0.2: Q kein Y-Blockpunkt | Nur bei ρ=2; (C19) und seine Anwendungen korrekt eingeschränkt | hergeleitet (Prosa) |
| Teil 0.3: vier Trägerpunkte | Beide Unterfälle explizit; »mindestens vier« | hergeleitet (Prosa) |
| Teil 0.4: vier kollineare Zweierblöcke | Exakter Rang 7 über jedem Körper der Charakteristik 2, daher nicht direkt | hergeleitet (Prosa) |
| Teil 0.5: drei vierfach markierte kollineare Punkte | Nichtnullige reduzible Kubik verschwindet an allen zehn Normalen | hergeleitet (Prosa) |
| Teil 1: ρ=1, Mehrfachdefekt | Zwei gemeinsame Parameter, exakter Rangtest (11), höchstens sieben reguläre Defektgeraden, Farbregel, zusätzliche K-Kosten | hergeleitet (Prosa) |
| Teil 1: t=10 | Unvereinbar mit Rang- und Ausnahmekosten | hergeleitet (Prosa) |
| Teil 1: vollständiger Ausschluss | 2.880 aggregierte Tupel nach Relaxation; gekoppelte Matrix (11) bleibt zu entscheiden | offen |
| Teil 2: ρ=2, K nichtkollinear | d_K≥6; gemeinsame Wurzel ohne singuläre Scherung auf (0:1); Semisimplizitätstest (22) | hergeleitet (Prosa) |
| Teil 2: gemeinsame Nullstelle und Ableitung | Exakter Rang sieben modulo F Tk, (25); zusätzliche Markierungsrangschranke (28) | hergeleitet (Prosa) |
| Teil 2: simultane Scherung | Generisch exakt (29)–(32); an der Wurzel singulär, SC nicht mehr verfügbar | hergeleitet (Prosa) |
| Teil 2: vollständiger Ausschluss | 11.356 aggregierte Tupel nach Relaxation; gemeinsame Ableitungskopplung bleibt zu entscheiden | offen |
| ρ=3 | Nicht Gegenstand dieses Auftrags | offen |
| Gesamtziel u_Ω≤6 | Noch nicht erreicht; unabhängige Gegenlesung der neuen Argumente ausstehend | offen |
