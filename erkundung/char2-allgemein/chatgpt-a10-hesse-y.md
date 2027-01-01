Außerhalb der Stufen, ungeprüft, kein Status.
(Hinweis des Begleitchats, 01.01.2027: Wörter wie „geprüft“ bezeichnen in diesem Bericht Rechen- oder Kernelprüfungen, keinen Status nach Abschnitt 5.)

# A₁₀: Hesse-Rest — Rang der ausgelassenen Pfade, Trägerdreieck und Defektpreis

Dot, 1. Januar 2027, nur lesend. Lesestand [`3efaceab19939019855daf8027ba594facd2da76`](https://github.com/Justus42/matmul-rank-n2m/commit/3efaceab19939019855daf8027ba594facd2da76), main, Merge #2250. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Alle neuen Herleitungen außerhalb der Stufen und ohne unabhängige Gegenlese.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz O (Auslassungsrang):** Die Hesse-Pfade, deren Geraden einen beliebigen Punkt P **nicht** enthalten, spannen nach Abzug der K₀-Richtung bereits den ganzen 13-dimensionalen Quotienten. | H/N, einheitliche Ganzzahlminoren mit Ausnahmeprüfung in F₄ | Hesse mit markiertem Basispunkt; alle char ≠ 3, auch char 2 und 0 |
| **Satz T (Trägerdreieck):** Genau drei unabhängige K₀-Normalen liefern drei nichtkonkurrente Geraden. Außerhalb ihres Dreiecks liegt der Y-Träger im gemeinsamen Operatordefekt. An jedem nichtdefekten Punkt auf genau einer Dreiecksseite gilt d_P ≤ 1. | H | volle Θ-Basis, AF-Blockmodell, dim D ≤ 1 |
| **Satz I:** Hesse fällt bei durchgehender Geradenlage (insbesondere D=0); ebenso bei beliebig vielen Defektpunkten, wenn sämtliche Blockanteile k, Tk, Nk in H/K₀ verschwinden. | H, N Geometriekontrolle | U9 und C18-9 ganz; U8/C18-8 in diesen Teilzweigen |
| **Satz D3:** Der gesamte Hesse-Zweig mit genau drei Defektpunkten fällt, auch bei Sonder-/Mehrfachlagen, Mischungen, nicht diagonalisierbarem T,N einzeln. | H, N | U8/C18-8, dim D=1; alle char ≠3. Keine Zusatzannahme über Wurzeln oder Reinheit |
| **Satz C:** Kollinearer größerer Rest, sofern keine Dreiecksseite eine echte Hesse-Gerade ist: \(\lvert K\rvert\) ≤ 7, bzw. ≤ 8 falls Defektgerade selbst eine echte Gerade ist. | H | auch nichtreine und nichtinvariante Defekte |
| **Satz Q4:** Sind vier Defektpunkte ein Bogen, so hat der Rang-zwei-Defekt nur 30 mögliche Träger (Viererkappen auf den acht Hesse-Basispunkten). Bei Rang eins außerhalb der vier Büschelrichtungen muss das Trägerdreieck mindestens zwei Hesse-Basispunkte aus K treffen. | H/N | unter den genannten K4-Voraussetzungen; kein vollständiger Ausschluss von K4 |
| Lokales u=8-Modell; neuer punktweiser Defekttest und ein Polynomzertifikat. | N/H | F₁₃-Abschluss des **konkreten** Modells; keine Verallgemeinerung des Zertifikats auf freie Ω-Rahmen |
| R(⟨3,2,10⟩)=50 über jedem Körper bleibt offen. | Ü/H | K₀=0, L=17, B₁₀ und der größere nichtreine Hesse-Defekt sind nicht erledigt. |

**Urteil.** Der vormals feste Hesse-Rest ist ohne Nichtinzidenz vollständig ausgeschlossen, und der kleinste Nichtinzidenzdefekt ist ebenfalls ausgeschlossen. Die Rechnung ist keine Enumeration von Y-Blockzerlegungen. Das tragende neue Werkzeug ist eine lokale Auslassungsrang-Schranke mit anschließendem globalen Trägerpreis. Der einzige weiter offene K₀≠0-Zweig (L=18, relativ zu den Eingängen) hat eindimensionalen Operatordefekt, mindestens vier Trägerpunkte und nichtverschwindende H/H-Kern-Projektion. Kein neuer exakter Tensor-Rang.

## 0. Eingänge und Gegenlesestatus [Ü]

Gelesen bzw. gezielt nachgelesen im genannten Commit:
- AF = `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`, (2), (10)–(15), (18)–(27), §§1.3, 4.1.
- BH = `chatgpt-a10-basisstellen-hermite.md`, §§1, 5–7; Gegenlesung `opus-gegenlesung-a10-basisstellen.md` (#2248): alle Hauptschritte tragen mit den dort präzisierten Zwischenschritten. Insbesondere Hesse als einzige geometrische Normalform für K₀≠0 in char ≠3; char 3 fällt bereits in BH.
- U = `chatgpt-a10-ungerade.md`, §§2.1–2.5, 3.1; AL = `chatgpt-a-profile-allgemein.md`, §1.4; `chatgpt-a10-defekttraeger.md`, §§3.1–3.2; `chatgpt-a10-chart-landkarte.md`, §§1–3 (Charakteristik-Transfer als konditionaler Eingang).
- BHs `check.py`, `hesse.py`, `hesse.ref`; diese Dateien liegen als übernommene Hilfsprogramme im Prüfer. Blob-IDs: SOURCES.txt. Die ursprüngliche Profilreduktion und AFs gesamter Rahmen sind hier nicht neuerlich unabhängig gegengelesen. In char 2 ist der Schluss ausdrücklich relativ zum gleichen Block-/Defekteingang (C18-8/9); es wird nicht behauptet, die gesamte frühere Transferkette selbst nochmals geprüft zu haben.

### Notation

[Ü] A₁₀ L=18 hat H-Dimension 3, Erweiterungskanal G₀ von Dimension 1. Die elf Ω-Stellen sind von der Form

\[
 q=(a\otimes h,x),\quad p=(-b\otimes h,y),\quad a,b\text{ unabhängig},\qquad
 F_i(sa+tb)h=\ell_i(sa+tb)(sx-ty).
\]

Die neun Normalenspalten plus zwei gemischte Spalten bilden Θ vom Rang 11. Die 19-dimensionale V (= AFs 𝒱) ist in Y-Punktblöcke direkt zerlegt: \(V=\bigoplus_P X_P\), \(X_P\subseteq\{P\otimes(P\otimes h,x):F_i(P)h=\ell_i(P)x\}\). Normiere mittels einer gemeinsamen affinen Karte alle tatsächlichen a und P auf erste Koordinate 1. T,N sind blocktreu, und für Ω gilt

\[
 z=a\otimes q,\quad l=b\otimes q-a\otimes p=Tz,\quad n^{row}=-b\otimes p=Nz .
\]

Sei \(C_\omega=\langle z,l,n^{row}\rangle\) der dreidimensionale Pfadraum. \(L_\omega\) ist seine Rohgerade, \(n_\omega\) eine Normale dieser Geraden. Für i=1,2 seien A_i die blockskalaren Operatoren mit Eigenwert P_i, A₀=I. \(\pi_0(P\otimes r)=r\); \(B=(\pi_0,\pi_0T,\pi_0N)\), \(D=\ker B\). Aus U (9),(15),(19),(20) erhalten wir dim D=0 oder 1, und \(A_{n_\omega}z\in D\). Der Nachweis der letzten Inklusion: \(\pi_i=\pi_0A_i\); Kontraktion der drei Ω-Pfadkoeffizienten mit n ergibt 0; A_i kommutieren mit T,N. Keine Division durch 2.

[H] Daraus folgt bei D=Fk (k≠0) mit \(K=\{P:k_P\ne0\}\), \(k_P=\mathrm{pr}_P k\):

\[
(n_\omega P)\,z_{\omega,P}=s_\omega k_P,
\quad(n_\omega P)\,l_{\omega,P}=s_\omega T_P k_P,
\quad(n_\omega P)\,n^{row}_{\omega,P}=s_\omega N_P k_P.                 \tag{1}
\]

Insbesondere vermeidet jede Rohgerade mit s≠0 sämtliche Punkte K. Außerhalb K liegt jeder Pfad auf der eigenen Rohgeraden, und bei s=0 gilt dies ohne Einschränkung. (1) gilt nach gemeinsamer homogener Koordinatenänderung mit entsprechender neuer affine Normierung; nur die Skalare ändern sich. Hesse-Rechnungen unten verwenden eine kanonische homogene Karte, nicht die Behauptung, alle tatsächlichen Punkte seien dort normiert.

[Ü/H] Für K₀=ker(h↦κ·h) gilt dim K₀=1. Nach der gemeinsamen Eichung aus BH sind \(F_i(h_0)=0\) für einen Erzeuger h₀. Der Teilraum
\[
 V_0=\operatorname{Sym}^{2}(A)\otimes Kh_0\subset V
\]
hat Dimension 6 (G₀-Anteil null). Sym² bezeichnet hier den **symmetrischen Tensorunterraum** in A⊗A, nicht einen Quotienten; in char 2 ist der Kreuztensor a⊗b+b⊗a ein eigener Basisvektor. Abbildung \(\bar v\) durch Weglassen des h₀-Anteils, aber Behalten des Erweiterungskanals, hat Kern exakt V₀ und Bild \(\bar V\) von Dimension 13. Dies folgt direkt aus den neun alternierenden Bedingungen und zwei gemischten Relationen: nach Weglassen der übrigen H-Richtungen und G₀ sind die zwei gemischten Bedingungen null, der H₀-Anteil ist symmetrisch. Für geometrische Richtungen verwenden wir außerdem \(\rho:V\to\operatorname{Sym}^2(A)\otimes(H/K_0)\), d.h. auch G₀ wird weggelassen. Für einen Y-Punkt hat \(\rho(X_P)\) stets die Form \(P\otimes P\otimes H'_P\) mit \(H'_P\subset H/K_0\).

## 1. Die feste Geometrie und Satz O [H/N]

[Ü] BH, Satz H: Über dem algebraischen Abschluss, char≠3, darf man das Kubikbüschel auf
\[
 f=x^3+y^3+z^3,\quad g=xyz,\quad P_*=(0:1:-1)
\]
bringen. Mit μ₃={1,w,w²}, w²+w+1=0, sind die acht gewöhnlichen echten Geraden:
- y=0 und z=0, beide mit H/H₀-Richtung (0:1);
- x+u y+v z=0 für u,v∈μ₃, u≠v, mit Richtung (1:-3uv), denn auf dieser Geraden verschwindet f−3uv g.

Die vier Richtungen (die Achsenrichtung und die drei anderen) sind verschieden; je zwei gewöhnliche Geraden tragen dieselbe. Die vier zugehörigen speziellen Geraden durch P_* sind x=0 und die drei x+uy+uz=0. Daraus folgen acht Basis-Dreifachstellen (jede mit drei verschiedenen Richtungen) und vier Zweifachstellen, letztere genau die Schnittpunkte der Paare gleicher Richtung. Jede gewöhnliche Gerade enthält drei der acht Basisstellen. Verschiedene Büschelklassen treffen sich nur in Basisstellen. Die spezielle Gerade einer Klasse enthält P_* und zwei andere Basisstellen; an letzteren hängen jeweils drei gewöhnliche Geraden der **anderen** Klassen. Beide Dreiergruppen sind disjunkt.

[H] Ein echter Pfad modulo V₀ hängt nur von gewöhnlicher Gerade L und projektiver Richtung h′ ab, nicht von h₀-Zusatz oder Ω-Rahmen. Grund: Q(P)=(P⊗h,G(P)) auf dem zweidimensionalen Richtungsraum der Geraden; G ist eindeutig linear aus den beiden binären Relationen. Der Pfadraum ist das Bild der drei Quadrattensoren a², a⊗b+b⊗a, b² unter der linearen Fortsetzung P²↦P⊗Q(P). Nach Weglassen h₀ ist er fest und dreidimensional. Bezeichne ihn \(\bar C_i\) für die acht Geraden. BH erzwingt alle acht in den tatsächlichen Ω-Daten. Ersetzung des Rahmens ändert nur die Basis dieser Pfadräume.

**Satz O.** Für jeden geometrischen Punkt P gilt
\[
 \sum_{i:P\notin L_i}\bar C_i=\bar V.                              \tag{O}
\]

[N] Nachweis als kleiner körperuniformer Rangtest, keine Vermutung über große Primzahlen: Setze (x,y,z)=(X₁,X₀,X₂−X₀), ℓ₁=X₁,ℓ₂=X₂ und n=(u₀,u₁,u₂) die jeweilige Normale. Dann u₀≠0. Eine unverlierbare Basis der Geraden ist a=(−u₁,u₀,0), b=(−u₂,0,u₀). Die zwei gemischten Relationen in dieser Koordinate haben
\[
 F_1=(3X_0^2-3X_0X_2+X_2^2,0),\quad
 F_2=(-X_1^2,X_0^2-X_0X_2).
\]
Die H′-Richtung wird mit u₀ multipliziert, x=F₁(a)h′, y=−F₂(b)h′ mit der **unmultiplizierten** Richtung. Dadurch haben alle Pfadkoeffizienten über Z[w] ganzzahlige Einträge. `uniform.py` überprüft alle sechs binären Koeffizientengleichungen, erzeugt die drei 21-Koordinatenzeilen pro Gerade und für die zwölf maximalen Auslassungsmasken einen nichtnulligen 13×13-Minor. Normen sämtlicher ausgewählter Determinanten haben ausschließlich Primfaktoren 2 und 3; beispielsweise für die beiden Achsengeraden ist der Minor `(20334926626632,-20334926626632)` in der Basis 1,w. Die zwölf Minoren und Normfaktoren stehen in `uniform.ref`. Die Inzidenzmasken sind in jeder char≠3 dieselben, denn alle nichtnulligen Dreierdeterminanten der Geraden haben Norm eine Potenz von 3. Die Ausnahme char 2 wird bei allen zwölf Masken in F₄ direkt mit Rang 13 geprüft (w primitive dritte Einheitswurzel). Ein Minor mit Norm ungleich null modulo p bleibt unter jeder Einbettung nichtnull; die F₄-Prüfung deckt auch jede Erweiterung ab. Damit ist (O) für char≠3 vollständig. Jede kleinere Maske ist Teil einer maximalen Schnittmaske, also ist ihr Off-Spann mindestens so groß. Die Obergrenze 13 ergibt sich aus der Dimension des Quotienten.

[N] Unabhängige Kontrolle `points.py`: arbeitet in ursprünglichen Hesse-Koordinaten, erzeugt die Pfadräume aus sämtlichen tatsächlichen punktweisen Quadrattensoren, verwendet eigene Feldarithmetik und eigenes Gauß-Verfahren. Für F₄, F₇, F₁₃, F₂₅ sämtliche Inzidenzmasken Rang 13. Zwei frühe Gegenproben: Von allen 56 beliebigen ausgelassenen Dreiergruppen geben **48 nur Rang 12**. Auch wenn man bei einer echten Schnittmaske eine weitere vorgeschriebene Gerade verliert, kann Rang 12 entstehen. Der Schluss ist deshalb nicht ein unzulässiger allgemeiner Sechs-Geraden-Rangsatz.

## 2. Satz T — das reine Trägerdreieck [H]

Die elf unabhängigen Θ-Zeilen haben nach Quotientierung der drei Spalten des Kernanteils genau acht unabhängige Richtungen aus den acht echten Geraden. Auf einer festen Geraden ist die Θ-Zeile linear in h nach Festlegung einer Geradenbasis; ein Rahmenwechsel skaliert wie in BH die ganze Klasse. Eine echte Geradengruppe hat höchstens zwei unabhängige Stellen, eine reine Gruppe höchstens eine. Es gibt genau drei zusätzliche unabhängige Kernrichtungen. Sie stammen entweder aus reinen Ω-Stellen oder aus Doppelbelegung einer echten Geraden mit zwei unabhängigen h-Richtungen. Im letzteren Fall ist der volle reine Pfadraum auf dieser Geraden im Spann beider Pfadräume enthalten: identischer Geradenraum, lineare Abhängigkeit der projizierten h, eindeutige binäre G-Funktion, somit jede der drei reinen Quadratrichtungen durch dieselbe Linearkombination. Die drei Zusatz-Θ-Zeilen sind unabhängige reine Normalen n⊗h₀. Daher gibt es genau drei ausgezeichnete Geraden E₁,E₂,E₃ mit linear unabhängigen Normalen, also ein **nichtkonkurrentes Dreieck**. Für jede liegt
\[
 C^0_{E_i}=\operatorname{Sym}^2(E_i)\otimes Kh_0
\]
im Spann der Ω-Pfade auf dieser Geraden. Diese drei reinen Pfadräume (Dimension je 3) spannen V₀: normiert man E_i zu den Koordinatenachsen-Geraden, enthalten sie zusammen alle sechs symmetrischen Quadratrichtungen. Zwei spannen Dimension 5, schneiden sich in der Quadratlinie des Schnittpunkts. Keine neue Annahme „genau 8 echte Stellen, genau 3 reine Stellen“: Doppelbelegung ist erlaubt und gerade mit erfasst.

Für einen Y-Punkt P nenne O_P den Spann der tatsächlichen Pfadräume auf Geraden, die P nicht enthalten. Die Off-P-Pfadräume aus Satz O projizieren auf ganz \(\bar V\). Aus den reinen Pfadräumen der nicht durch P laufenden Dreiecksseiten folgt daher
\[
 \dim O_P\ge\begin{cases}19,& P\notin E_1\cup E_2\cup E_3,\\18,&P\text{ auf genau einer Seite},\\16,&P\text{ Ecke.}\end{cases}       \tag{2}
\]
Setze \(D_P^+=\langle k_P,T_Pk_P,N_Pk_P\rangle\) (0 im defektfreien Fall). (1) liefert \(\mathrm{pr}_P O_P\subseteq D_P^+\). Die Projektion auf X_P ist surjektiv; folglich
\[
 \dim(X_P/D_P^+)\le 0,1,3\quad\text{in den drei jeweiligen Lagen}.      \tag{T}
\]
Insbesondere \(X_P=D_P^+\) außerhalb des Dreiecks. **Sämtliche Y-Punkte liegen auf Dreieck oder K.** Für P∉K ist die volle Blockdimension auf einer einzelnen Dreiecksseite höchstens 1. Selbst bei Nichtinzidenz gilt (T), nicht nur für reine Dreipunktpfade. Diese Anwendung von (O) nutzt alle drei reinen Normalkanäle; bloßes Paar-Rang-Zählen erreicht sie nicht.

## 3. Satz I — vollständiger Ausschluss der Geradenlage und des reinen Defekts [H]

Seien alle Pfade auf ihren Geraden getragen, oder allgemeiner \(\rho(k_P)=\rho(T_Pk_P)=\rho(N_Pk_P)=0\) für alle P. Im ersten Fall kann man in der folgenden Herleitung D_P^+ durch null ersetzen. Im zweiten Fall annulliert \(\rho\mathrm{pr}_P\) den Raum O_P, also folgt (2) für die Dimension des projizierten Blocks H/H₀: außerhalb des Dreiecks null, auf genau einer Seite höchstens 1. Jeder projizierte H′-Pfad ist auf seiner eigenen Geraden getragen, auch wenn seine reinen Komponenten nichtinzident sind. Der Erweiterungskanal braucht hierbei nicht rein zu sein.

Betrachte eine echte Gerade L, die keine Dreiecksseite ist. Ihre Projektion im H′-Quadratteil ist der dreidimensionale Raum Sym²(L)⊗h′. Daher benötigt sie drei **verschiedene** Dreiecksschnittpunkte mit nichtnulligen H′-Anteilen. Alle drei Schnittpunkte sind somit vorhanden, insbesondere läuft L nicht durch eine Dreiecksecke. Ihre drei Quadrattensoren sind unabhängig (Vandermonde im binären Quadratikraum, auch char 2). Für jede dieser drei Punktprojektionen muss die H′-Richtung genau h′ sein: in der eindeutigen Expansion eines beliebigen h′-wertigen binären Quadrattensors in dieser Basis haben alle Koeffizienten Richtung h′. Das umfasst auch singuläre Y-Punkte, weil nur der tatsächliche projizierte Block zählt.

**Keine Koinzidenz.** Angenommen eine echte Gerade L ist Dreiecksseite. An jeder ihrer drei Basisstellen treffen genau zwei weitere echte Geraden verschiedener anderer Richtungen. Wenn beide nicht Dreiecksseite sind, müssen beide an dieser Stelle beitragen. Ist sie eine Dreiecksecke, verletzen beide die Drei-Schnitt-Bedingung. Sonst wäre dort der H′-Block eindimensional, obwohl zwei verschiedene Richtungen gebraucht werden. Für jede der drei Basisstellen muss also mindestens eine andere der zwei Dreiecksseiten mit einer echten Geraden dort zusammenfallen. Eine andere Gerade kann nur eine der drei Stellen treffen. Zwei andere Seiten genügen nicht. Widerspruch. Alternativ: an einer Basisstelle sind 1 oder 2 koinzidente echte Geraden unmöglich, und 3 würden die Dreiecksseiten konkurrieren lassen.

Nun benötigen alle acht echten Geraden je drei verschiedene Nicht-Ecken-Stellen: 24 Inzidenzen. Zwei mit verschiedener Richtung können bei einem 1-dimensionalen projizierten Block nicht teilen. Nur die vier gleichen Richtungspaare können je einmal einen Punkt teilen, insgesamt höchstens vier Einsparungen. Mindestens 20 verschiedene nichtnullige H′-Blöcke, also \(\sum d_P\ge20>19\). Dies ist der vollständige Widerspruch in diesem Zweig. Er gebraucht weder T,N-Spektralprofile noch Reinheit sämtlicher Punktbeiträge im ursprünglichen H, noch die Annahme, dass sämtliche Y-Punkte regulär sind.

## 4. Satz D3 — der ganze kollineare Dreierdefekt [H]

### 4.1 Reduktion seiner H′-Richtungen

Bei \(D=Fk\), |K|=3, gilt für jedes \(k'\in\{k,Tk,Nk\}\) die Gleichung \(\pi_0 k'=0\). Die Blockanteile liegen in K. In der Notation \(k'_P=P\otimes(P\otimes h_P,x_P)\) ergibt sich \(\sum P\otimes h_P=0,\ \sum x_P=0\). Sind die drei Punktvektoren unabhängig, so alle h_P=0; dann ist x_P nur bei P_* möglich und die zweite Summe macht auch dies null. Widerspruch zu k≠0. Daher liegen sie kollinear auf einer Geraden C. Für drei verschiedene normalisierte Punkte auf C gibt es eine eindeutige lineare Relation λ (alle drei λ_P≠0); h_P=λ_P h(k′), x_P=λ_P G_{k'}(P) mit einer Linearform G auf C. Die beiden binären Relationen folgen auf allen C aus der Auswertung an den drei Punkten (Grad 2). Dies ist die Herleitung des früheren Defektträgerlemmas, hier erneut in dieser Lage ausgeführt.

Ist jede projizierte H′-Richtung null, greift Satz I. Sonst muss C eine der acht gewöhnlichen echten Geraden sein: \(\kappa h(k')\) hat C als Linearfaktor, an einer speziellen Gerade durch P_* wäre die Richtung nach BH rein. Alle nichtnulligen H′-Richtungen von k,Tk,Nk sind dieselbe Richtung h_c der Klasse von C (Primitivität des Kubikbüschels). An jedem der drei Punkte K ist mindestens ein H′-Anteil ungleich null (ein nichtnulliges h′ wirkt mit allen λ_P≠0). Bezeichne die andere gewöhnliche Gerade dieser Klasse mit L′. Unterscheide die **sechs übrigen** echten Geraden als Fremdgeraden. Diese haben jeweils h_i′≠h_c. Nichtinzidenz auf einer dieser Geraden ist zugelassen.

### 4.2 Reinheit außerhalb C nach Projektion

[H] Für jede Fremdgerade L, die keine Dreiecksseite ist, projiziere weiter von H′ auf H′/Kh_c. Die Pfade außerhalb L verschwinden in diesem Quotienten (off-line Beiträge sind in K und Richtung h_c). Außerhalb des Dreiecks verschwinden dort alle Y-Blöcke nach (T), weil sie in D_P^+ liegen. Der projizierte Pfad füllt Sym²(L) vollständig. Also muss L drei verschiedene Schnittpunkte P₁,P₂,P₃ mit dem Dreieck haben, alle mit Nichtnullprojektion; insbesondere keine Ecke und keiner der drei Beiträge darf fehlen. Die drei Koeffizienten c_j in dieser Quadratbasis variieren unabhängig, wenn v den Pfadraum durchläuft.

An jedem P_j **außerhalb C** gilt d_P≤1 (T, P∉K). Normiert man die H′-Richtung h_i′ relativ zum Quotienten, hat der Beitrag dort notwendig die Form \(c_j(v) P_j^2\otimes(h_i'+a_j h_c)\) mit festem a_j. Alle übrigen h_c-Korrekturen, auch von einem etwaigen P_j auf C, tragen Quadrattensoren in Sym²(C). Da der gesamte ursprüngliche Pfad H′-Anteil Richtung h_i′ besitzt, folgt
\[
 \sum_{j:P_j\notin C} a_j c_j(v) P_j^2\in\operatorname{Sym}^2(C).
\]
Wähle die drei c_j unabhängig (eine Einheitskoordinate). Für P_j∉C liegt P_j² nicht in Sym²(C) — Kontraktion mit einer Linearform, die C annulliert, aber P_j nicht. Also a_j=0. Damit ist jede Fremdgerade an ihren drei Schnittpunkten **außerhalb C** in der projizierten H′-Richtung rein. An einer ihrer Schnittstellen in K gilt zusätzlich Reinheit: weil die Rohgerade K trifft, ist s=0, und neben den drei Dreieckspunkten kann sie auf C keinen weiteren Punkt tragen. In der eindeutigen Quadratbasis gilt auch dort h_i′. An einem Schnittpunkt auf C, der nicht in K liegt, wird Reinheit dagegen nicht unterstellt.

### 4.3 Koinzidenz-Ausschluss

Die spezielle Gerade der Klasse von C enthält P_* und zwei andere Basisstellen **außerhalb C** (C,L′ und spezielle Gerade teilen keine Basisstellen). An jeder dieser beiden Stellen treffen drei Fremdgeraden verschiedener Richtungen, insgesamt die sechs Fremdgeraden, je einmal. Wenn genau eine davon Dreiecksseite ist, müssen die zwei anderen an der Stelle beitragen und nach §4.2 verschiedene H′-Richtungen liefern; dort ist d≤1, es sei denn Ecke (aber dann verletzen beide die Bedingung dreier verschiedener Schnitte). Sind zwei Seiten, so ist ihre Schnittstelle eine Ecke auf der dritten Fremdgeraden, ebenfalls unmöglich. Sind alle drei Seiten, so konkurrieren die Dreiecksseiten. Daher keine Fremdgerade als Dreiecksseite.

Auch L′ kann keine Dreiecksseite sein: jede ihrer drei Basisstellen liegt außerhalb C und hat zwei weitere echte Fremdgeraden. Beide sind jetzt nicht koinzident und leiden dort genau unter der obigen 1D-/Ecken-Unverträglichkeit. Einzig C selbst darf Dreiecksseite sein.

### 4.4 Zwei weitere Richtungen auf L′

Da L′ keine Dreiecksseite ist, hat sie höchstens drei Dreiecksschnittpunkte. Ihr gesamter Pfad H′-Anteil hat Richtung h_c. Außerhalb L′ stammen alle Beiträge aus K und in dieser Richtung. Auf L′ außerhalb des Dreiecks liefert (T) ebenfalls nur diese Richtung. Die Beiträge modulo h_c an den höchstens drei Dreiecksschnittpunkten müssen sich im symmetrischen Quadratikraum von L′ zu null summieren. Deren Punktquadrate sind unabhängig; folglich ist an allen diesen Schnittpunkten auch der L′-Pfad projiziert rein. Kontrahiere mit einem H′-Funktional, das h_c auf 1 schickt. Der ganze Pfad spannt 3 Dimensionen Sym²(L′). Die Beiträge auf C liegen (nach Abzug aller übrigen, auf L′ lokalisierten Beiträge) in Sym²(C)∩Sym²(L′), höchstens einer Dimension. Also sind mindestens zwei weitere Punkte **außerhalb C** auf L′ erforderlich, mit Richtung h_c. Sie können nicht mit Fremdgeraden außerhalb C an einem 1D-Block geteilt werden; eine Ecke ist für die Fremdgeraden ohnehin ausgeschlossen. Damit sind mindestens zwei zusätzliche projizierte Dimensionen erforderlich.

### 4.5 Reine Ecken und endgültiger Preis

An einer Dreiecksecke R außerhalb C existiert der reine Quadrattensor R²⊗h₀ im Schnitt der beiden reinen Seitenräume. Seine Blockprojektionen außerhalb K müssen dort auf der gemeinsamen Geradenlage beider Räume liegen, also ausschließlich an R. Weil R² nicht in Sym²(C) liegt, muss diese Projektion nichtnull sein. Ihr H′-Anteil ist null: andernfalls könnte die Summe der H′-Anteile auf K⊂C ihn nicht annullieren. Also liefert jede solche Ecke eine eigene, von projizierten H′-Dimensionen unabhängige reine Dimension. Ist C selbst Seite, liegt ferner der ganze reine Seitenraum C^0_C (dim3) in der direkten Summe auf C, weil K⊂C; sein H′-Bild ist null. Hier zählen wir 3 weitere reine Dimensionen **auf C**, nicht drei hypothetisch zusätzliche Punkte.

Sei b die Anzahl der drei Basisstellen auf C, die das Dreieck trifft. Jede solche Stelle ist ein Schnittpunkt zweier Fremdgeraden (der dritten gewöhnlichen Gerade C) und ist keine Dreiecksecke, weil Fremdgeraden drei verschiedene Schnittpunkte benötigen. Damit genau 2b der 18 Fremdgeraden-Inzidenzen auf C. Außerhalb C können nur gleiche Richtungen zusammenfallen, max. s≤3 Paar-Schnittpunkte; alle verschiedenen Richtungen sind an den nicht-Ecken-Blöcken unverträglich. Somit mindestens 18−2b−s projizierte Dimensionen außerhalb C. Von den b benutzten Basisstellen seien b_K in K. Dort sind die beiden Fremdgeraden nach §4.2 rein und verschieden, also dim H′_P≥2; an den übrigen mindestens 1. Auf C kommt ein weiterer K_Anteil von 3−b_K Punkten hinzu, jeder mit nichtnulligem H′-Anteil. Zusammen auf C mindestens b+b_K+3−b_K=b+3. Hinzu ≥2 auf L′ außerhalb C. Die beiden Beiträge auf C werden nicht ein zweites Mal gezählt.

- Falls C keine Dreiecksseite ist, sei c die Anzahl der Ecken auf C (0 oder 1; zwei würden eine Seite festlegen). Die 3−c reinen Eckdimensionen außerhalb C sind zusätzlich. Falls c=1, schneiden zwei Dreiecksseiten C im selben Punkt, und dieser Punkt darf keine der b Basisstellen sein. Also ist dann b≤1. Insgesamt b+c≤3. Damit
\[
 \dim V\ge(18-2b-s)+(b+3)+2+(3-c)=26-b-s-c\ge20.
\]
- Falls C Dreiecksseite ist, gibt es genau eine Ecke außerhalb C und den 3D-reinen Seitenraum auf C. Also
\[
 \dim V\ge(18-2b-s)+(b+3)+2+4=27-b-s\ge21.
\]

Beides widerspricht 19. Es wird keine Austauschbarkeit des Defekts benötigt; insbesondere ist ein gemeinsames T,N-invariantes Komplement oder eine gemeinsame Eigenlinie **keine** Annahme. Satz D3 deckt den ganzen 3-Punkt-Defekt ab. Er gilt auch für größere K auf C, wenn alle projizierten Defektanteile die Klasse h_c dieser gewöhnlichen Geraden haben und mindestens drei Punkte nichtnulligen H′-Anteil tragen (der Beweis von §4.2–4.5 bleibt unverändert, indem man drei durch eine untere Schranke ersetzt).

[N] Der unabhängige geometrische Test in `points.py` zählt in F₄ und F₇ sämtliche Dreiecke (alle nichtkonkurrenten Tripel von Geraden), alle acht möglichen C, und überprüft die nötigen Nichtkoinzidenz-, Ecken- und Richtungsbedingungen. In F₄: 8960 Dreier-C-Lagen, keine bis zur Preisrechnung. In F₇: 208544 Dreier-C-Lagen; 240 erreichen die Preisrechnung, Mindestpreis 21; 144 fallen schon am Gegengeraden-Kapazitätstest. Diese Enumeration ist nur Kontrolle, kein Eingang des allgemeinen Satzes. Lässt man im Preis die drei dimensionsbeitragenden Defektpunkte weg, überlebt die numerische Relaxation bei diesen 240 Lagen (Gegenprobe).

## 5. Weitere Eingrenzung des größeren Defekts [H]

### 5.1 Satz C: kollinear, aber nicht notwendigerweise eine H′-Richtung

Sei K auf C kollinear, keine Dreiecksseite koinzident mit einer echten Hesse-Geraden. Keine gemeinsame H′-Richtung des Defekts vorausgesetzt. Für eine echte L≠C (n=8 bzw. 7 solcher Geraden) betrachte den H′-Anteil modulo Sym²(C)⊗H′. Alle Beiträge außerhalb L und alle außerhalb des Dreiecks verschwinden nach (1),(T). Der verbleibende Quadratquotient von L hat Dimension 2, sein Kern entspricht genau dem Quadrat von L∩C. Für jede L müssen mindestens zwei Punkte auf L∩Dreieck außerhalb C projiziert Richtung h_i′ tragen. Hier die Begründung auch wenn die ursprünglichen Punktbeiträge nicht rein sind:

Sind nur zwei solche Schnittpunkte, bilden deren Quadratklassen eine Basis im 2D-Quotienten; die gewünschte 2D-Pfadprojektion mit h_i′ verlangt an beiden genau diese Richtung im jeweiligen Block. Gibt es drei Schnittpunkte außerhalb C, so ist keiner eine Ecke, und alle Blöcke sind höchstens eindimensional. Beliebige zwei der drei Quadratklassen sind unabhängig (zusammen mit dem Quadrat des Schnittpunkts L∩C drei verschiedene binäre Punkte). Projizieren wir weiter modulo h_i′, so haben ein bzw. zwei nichtproportionale H′-Punktlinien unabhängige Bilder, ihr Beitrag zu einem reinen Pfad muss null sein. Wären alle drei nichtproportional, hätte ihr projizierter Spann modulo h_i′ Rang 2, also Schnittdimension mit dem reinen 2D-Pfadanteil höchstens 1; Widerspruch. Damit in jedem Fall mindestens zwei gewünschte Richtungen. Blöcke mit H′-Bild null tragen nichts dazu bei.

Markiere zwei solcher Punkt-Richtungs-Paare je L. Außerhalb C können gleiche Richtungen höchstens einmal je gleicher Hesse-Klasse zusammenfallen (max. 4, bzw. 3 wenn die Klasse von C eine Gerade verliert). An einem Hesse-Basispunkt können drei verschiedene markierte Richtungen Rang 2 haben; das ist nur an einer Dreiecksecke möglich (sonst d≤1), und die reine Eckrichtung aus §4.5 kompensiert diesen einen Verlust. Deren Nachweis benötigt lediglich K⊂C, nicht eine gemeinsame h_c-Richtung. Folglich ist die **volle Blockdimension außerhalb C** mindestens 2n−4=12 (n=8), bzw. 2n−3=11 (n=7). Auf C sind zusätzlich mindestens |K| Dimensionen (jeder tatsächliche Defektpunkt benötigt einen Block). Insgesamt |K|≤7 bzw.≤8. Das ist eine uniform abgeleitete endliche Schranke, keine Entscheidung des Restes. Wenn eine echte Gerade selbst Dreiecksseite ist, greifen die höchstens drei Schnittpunkte für diese nicht; diese Lagen bleiben hier offen.

### 5.2 Satz Q4: vier nichtkollineare Punkte ohne Dreiergerade

Sei K ein Viererbogen, also vier Punkte mit je drei unabhängig. Dann ist ihre lineare Relationslinie eindeutig und jeder Koeffizient λ_P ungleich null. Für k,Tk,Nk folgt wie in §4.1 jeweils h_P=λ_P h(k′). Nenne R_H den Spann der drei Richtungen modulo K₀, etwa r_H=dim R_H. Bei r_H=0 gilt Satz I. Bei r_H=2 müssen **alle vier** Punkte reguläre h′-Einschränkungen verlieren: sie sind gemeinsame Basisstellen der beiden Hesse-Kubiken, nicht P_* (dort ist h′=0). Es bleiben nur Viererkappen aus den acht Basisstellen. Das sind 30, unabhängig von char≠3 (die Hesse-Inzidenz ist starr); `points.py` zählt sie in F₄,F₇,F₁₃,F₂₅ und prüft zusätzlich ihren quadratischen Abschluss.

Bei r_H=1, Richtung h_c, und h_c verschieden von allen vier Büschelrichtungen gilt eine weitere notwendige Bedingung. Die K-Punkte liegen auf κ·h_c=0. Da zwei verschiedene Büschelmitglieder sich nur an den neun Basisstellen treffen, sind die K-Punkte auf den acht echten Geraden ausschließlich Basisstellen (P_* liegt ohnehin nicht auf echten Geraden). Der Quadratspann S_K enthält **keinen** weiteren Punktquadrat: die Produkte der Geraden P₁P₂·P₃P₄ und P₁P₃·P₂P₄ sind zwei auf S_K verschwindende lineare Quadrattestformen; ihre gemeinsamen Nullstellen sind genau die vier Punkte, weil keine drei kollinear sind. Deshalb gehen die Reinheitsschritte §4.2 für alle acht echten Geraden, mit S_K statt Sym²(C): modulo h_c benötigt jede nichtkoinzidente Gerade drei Dreiecksschnittpunkte; die h_c-Korrekturen an den Nicht-K-Punkten müssen in S_K liegen; wegen unabhängiger Koeffizienten und P²∉S_K verschwinden sie dort. Jede koinzidente echte Gerade hat eine ihrer drei Basisstellen außerhalb K (Viererbogen), an dieser führt genau eine oder zwei Koinzidenzen zur 1D-/Ecken-Unverträglichkeit der anderen, alle drei zur Konkurrenz. Also keine Koinzidenz.

Sei b die Zahl der K-Basisstellen auf dem Dreieck. Mindestens 24−3b Inzidenzen der acht Geraden liegen außerhalb K, dort können höchstens vier gleiche Richtungen zusammenfallen. Auf K sind zusätzlich vier H′-Blockdimensionen vorhanden, da alle λ_P≠0 und die Defektrichtung nichtrein ist. Somit \(\dim V\ge24-3b\). Für b≤1 ist dies bereits ≥21. Also muss das Dreieck **mindestens zwei K-Basisstellen treffen**. Bei r_H=1 in einer der vier Büschelrichtungen, oder bei r_H=1 und b≥2, ist in diesem Angriff kein vollständiges Ende erreicht. Ebenso bleibt die Viererform mit drei kollinearen Punkten gesondert (das S_K-Argument wäre dort falsch). Gegenprobe im Prüfer: bei drei collinearen Punkten spannt deren Quadrat bereits die ganze Geradenquadratik, insbesondere den vierten Punkt der Geraden.

## 6. Neue punktweise Rechnung für ein echtes lokales u=8-Modell [H/N]

Die frühere positive Hesse-Kontrolle in BH besitzt u=9 und kann nach Satz I nicht Y-vervollständigt werden. Für die noch offene u=8-Lage konstruiert `u8.py` ein neues **lokales**, nicht als vollständiges Verfahren behauptetes Modell über F₁₃. Die acht echten Geraden werden mit h₀-Anteil null genommen. Wähle eine Koeffizientenreihe t_i und zwei Vektoren im gemeinsamen Kern der rechten 16 Randvektoren, einmal mit Gewicht 1, einmal mit Gewicht t_i. Ihre zwei Koeffizienten an jeder Gerade müssen unabhängig sein. Das ergibt zwei gemeinsame Relationen im projizierten Paarraum. Ergänze drei reine Stellen mit einer Paarrelation und unabhängigen Normalen. Fester Seed, Versuch 5. Alle sechs binären Koeffizientengleichungen, elf verschiedene projektive a-Punkte und die exakten Ränge sind geprüft:
\[
 (u_\Omega,\operatorname{rk}\mathcal N,\operatorname{rk}\Theta,\operatorname{rk}Z,\operatorname{rk}[Z|L|N])=(8,9,11,11,11).
\]
Die homogenen Rahmen stehen in u8.ref (wie bei BH nicht alle a₀=1; gemeinsame generische Umnormierung bei Körpererweiterung möglich). Kein Y-Lift, keine Ausgabekoeffizienten und keine Behauptung, sämtliche FE-Bedingungen erfüllt zu haben. Der lokale Rangtest allein kann u=8 also nicht streichen.

**Neuer punktweiser Defekttest R.** Für einen möglichen P∈K sei J die Liste der Ω-Geraden nicht durch P. Wähle ein lineares Funktional ψ auf X_P mit ψ(k_P)=1, setze τ=ψ(T_Pk_P), ν=ψ(N_Pk_P). Dann liefern die drei Koeffizienten jeder J-Geraden nach (1), unter ψ angewandt,
\[
 u_\omega(1,\tau,\nu),\qquad u_\omega=s_\omega/(n_\omega P).
\]
Jede Relation r unter den 3|J| tatsächlichen Pfadkoeffizienten liefert damit die lineare Gleichung
\[
 \sum_{\omega\in J}(r_{\omega,0}+\tau r_{\omega,1}+\nu r_{\omega,2})u_\omega=0.     \tag{R}
\]
Das ist ein notwendiger Rang-eins-Test in der **ganzen** Relationsebene, keine Wahl getrennter lokaler Relationen. Die nichtinzidenten s müssen global dieselben sein; alle auf P laufenden Geraden haben s=0. Der Test gilt über jedem Körper mit (1). Für festes Ω ist die Gleichungsmatrix pro Inzidenzmaske unabhängig von P (außer der Reskalierung u=s/n(P)). Der kleinste noch fehlende Test ist somit ein gemeinsamer s-Vektor und dessen gleichzeitige Zulässigkeit an den mindestens vier Defektpunkten.

[N] `point_test.py` wertet am neuen Modell R auf F₁₃ für alle 44 Inzidenzmasken und alle (τ,ν)∈F₁₃² aus; alle Masken lassen irgendeinen Kernvektor zu (u in den reinen Kanälen ist der Haken). Präziser streicht `point_cert.py` alle nichtnulligen echten u für die Maske, bei der keine der acht echten Geraden durch P geht, **auch über dem algebraischen Abschluss**: die 11×8-Matrix aus den Relationen der acht echten Pfade hat immer Spaltenrang 8. Das Programm interpoliert 20 Acht-Minoren (Grad höchstens 8) exakt über F₁₃. Mit 51 expliziten monomialen Vielfachen bis Gesamtgrad 9 wird 1 als Linearkombination der Minoren erhalten und direkt durch Polynommultiplikation überprüft; Ausgabe point_cert.ref. Keine Behauptung aus bloßer F₁₃-Punktauswertung, die Minoren werden als Polynome interpoliert. Die Entscheidung ist nur für diese festen Daten.

[H] Bei dem getrennten, zweidimensional gehobenen H′-Teil des Modells spannen die Off-P-echten Pfade bereits denselben 13D-Unterraum (O, h₀-Anteile null). Wären alle acht echt inzident, würden deshalb alle Blockprojektionen dieses Unterraums verschwinden, Widerspruch. Für dieses Modell müsste also mindestens ein echter s≠0 vorkommen; nach dem Zertifikat liegen deshalb sämtliche K-Punkte auf mindestens einer der acht echten Rohgeraden, und sie vermeiden die nichtinzidenten Rohgeraden. Eine gleichzeitige Entscheidung der übrigen Masken über dem Abschluss sowie die freie Rahmenvariation sind nicht ausgeführt. Gerade ein beliebiges positives Rationalpunkt-Gitter wäre als Ausschluss über Körpererweiterungen unzureichend.

## 7. Rest und nächster Hebel

[H] Neue Resttafel, relativ zu AF/U/AL und der gegengelesenen BH-Normalform:

| Zweig L=18, K₀≠0 | Ergebnis |
|---|---|
| char 3 | fällt schon nach BH (Ü) |
| Hesse, D=0, auch C18-9 | fällt nach O/T/I |
| Hesse, D=1, alle s=0 | fällt nach I |
| Hesse, D=1, H′-reine Defektprojektionen | fällt nach I |
| Hesse, D=1, \(\lvert K\rvert\le2\) | schon ausgeschlossen durch lineare Kontraktion |
| Hesse, D=1, \(\lvert K\rvert=3\) | fällt nach D3 |
| Hesse, kollinearer größerer Defekt ohne Koinzidenz | nur Größen ≤7 bzw.≤8 (C), übrige Bedingungen offen |
| Viererbogen-Defekt mit r_H=2 | 30 Geometrien (Q4), keine Entscheidung der Rahmen |
| Viererbogen-Defekt mit r_H=1 außerhalb 4 Büschelrichtungen | mindestens zwei K-Basisstellen auf Dreieck (Q4); Rest offen |
| Andere nichtkollineare bzw. größere/koinzidente Defekte | offen |

[V] Der sinnvollste Anschluss ist aus meiner Sicht nicht eine allgemeine Y-Punktliste, sondern R mit der gemeinsamen s-Zeile und dem **Quadratspann S_K**. Für |K|=4 mit drei kollinearen Punkten und eine zusätzliche Stelle liefert die Kontraktion einen reinen zusätzlichen H-Anteil, aber am P_* kann der Erweiterungskanal stören. Bei vier Punkten ohne Dreiergerade bleibt eine kleine geometrische Liste im Rang-zwei-Fall; im Rang-eins-Fall müssen die K-Punkte zusätzliche Inzidenz-/Koinzidenzbedingungen erfüllen. Bei nichtkollinearem K mit größerem Quadratspann kann Sym²(K) bereits alle sechs linken Quadratrichtungen tragen. Der Quotient nach Abzug des Defekts hat dann nicht mehr den 2- oder 3-dimensionalen Linienpreis. Das ist die genaue Grenze der hier verwendeten Methode; für solche K wird eine andere gemeinsame Rang-/Spektralkopplung benötigt. Das punktweise Zertifikat für das u=8-Modell zeigt als Muster, wie man dies ohne Enumerieren aller Y-Rahmen prüfen kann, aber es schließt keine freien Ω-Daten aus.

[V] Allgemeiner Transport auf A₁₁: In jedem A-Profil, in dem die Off-P-Pfade einen festen Quotienten spannen und die verbleibenden reinen Richtungen wenige Geraden liefern, gilt die Beweisform T unmittelbar mit den entsprechenden Dimensionen. Das ist eine lineare Rangfassung, nicht auf Hesse oder char 2 angewiesen. Für A₁₁ ist weder derselbe 13D-Auslassungsrang noch ein entsprechendes Dreieck etabliert; hier kein A₁₁-Teilausschluss behauptet.

**Abgrenzung.** H: O als Rangsatz mit exaktem Zertifikat, T, I, D3, C, Q4 und R neu hergeleitet. N: kleine Minoren/Charakteristikausnahme, unabhängige Punkt-Rangkontrolle, Dreiecks- und Viererkappenprobe sowie u8-Modell und Polynomidentität ausgeführt. Ü: AF/AL/U/BH und Gegenlese #2248 als Eingänge; keine neue vollständige Gegenlese der Profilreduktion. V: nächster Angriff. Kein Lean-Lauf, keine Änderung am Repo, kein vollständiger A₁₀- oder A₁₁-Abschluss. Der ZIP-Prüfer arbeitet mit Python-Standardbibliothek und POSIX-run.sh; Referenzen ohne Zeiten, SHA256SUMS, ausdrückliche Ablationen. Quellen und abgelesene Blob-IDs in SOURCES.txt.

[N] Schlusslauf im Lieferordner: `PYTHONSAFEPATH=1 sh run.sh` – Rückgabecode 0. Alle fünf Referenzdateien bytegleich, alle 15 SHA-256-Einträge OK. Kein Lauf mit Lean. Git-Checkout unverändert (nur Lesestand).
