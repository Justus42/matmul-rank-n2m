Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei 2 ≠ 0 — zwei einfache Rohgeraden durch P_*, erste Brechung des Matchings

**Ergebnis:** Die bezeichnete Doppel-Paarung ist im lokalen Modell möglich. Die beiden binären Rahmengleichungen, einschließlich der Ergänzungswerte am Basispunkt, die starren Wurzelpaare und die tatsächlichen gewichteten Z7-Gleichungen an beiden Schnittpunkten widersprechen einander nicht. Unten steht ein explizites Modell über ℚ, mit denselben Koeffizientenfunktionalen an beiden Schnittpunkten. Es erfüllt zusätzlich die lokale Direktsumme der sieben Blockrichtungen, die drei Pfadidentitäten und die Injektivität des Rahmenoperators B auf ihrem Spann. Die Fortsetzung zu einem gemeinsamen globalen Z7-Kern der Dimension zwei für elf Stellen bleibt offen. Kein vollständiger Träger, kein 49-Produkte-Verfahren, kein Ausschluss des Sondercharts.

## Hergeleitet

### 1. Die beiden binären Rahmengleichungen auf den drei Geraden

Bezeichne die gewöhnliche Stelle mit w₀ und die beiden Sonderstellen mit w₁,w₂. Schreibe h für ihre gemeinsame projektive Richtung und normiere alle drei auf denselben Vektor h≠0. Durch einen gemeinsamen Basiswechsel der beiden Ergänzungsformen kann man L₁=(X₁=0), L₂=(X₂=0), P_*=(1:0:0) wählen; die gewöhnliche Gerade L₀ hat eine Gleichung L(X)=0 mit L(P_*)≠0. Hier und unten bedeutet L auch die lineare Form. Setze

$$ A_i=F_i\cdot h\quad(i=1,2),\qquad k_h=X_2 A_1-X_1 A_2. $$

Die binären Gleichungen (U (2)) verlangen für jede der drei Geraden eine lineare Ergänzung G_j auf dem zweidimensionalen Vektorraum der Geraden:

$$ A_1|_{L_j}=X_1 G_j,\qquad A_2|_{L_j}=X_2 G_j. \tag{1} $$

Insbesondere verschwindet k_h auf allen drei Geraden. Weil K₀=0 und h≠0, ist k_h eine nichtnullige homogene Kubik. Die drei Geraden sind verschieden, also

$$ k_h=cX_1X_2 L,\qquad c\ne0. \tag{2} $$

Aus (1) auf L₁ folgt X₁|A₁, auf L₂ folgt X₂|A₂. Schreibe A₁=X₁ U₁, A₂=X₂ U₂ für Linearformen U₁,U₂. Aus (2) folgt im Polynomring

$$ U_1-U_2=cL. \tag{3} $$

Damit sind die beiden binären Bedingungen auf allen drei Geraden exakt erfüllt durch

$$ G_1=U_2|_{L_1},\quad G_2=U_1|_{L_2},\quad G_0=U_1|_{L_0}=U_2|_{L_0}. \tag{4} $$

Die Ergänzungen sind auf ihrer jeweiligen Geraden eindeutig (die nicht identisch verschwindende Ergänzungsform ist im Koordinatenring der Geraden kein Nullteiler). An P_* ergeben sich nicht zwei frei wählbare Werte, sondern

$$ \boxed{G_2(P_*)-G_1(P_*)=cL(P_*)\ne0.} \tag{5} $$

Beide Quadriken A_i verschwinden dort; die Verschwindungsordnung von k_h ist genau zwei. Die unterschiedliche Ergänzung an P_* ist also **erzwungen**, nicht verboten. Am markierten Schnittpunkt P₁=L₀∩L₁ bzw. P₂=L₀∩L₂ gilt dagegen G₀(P₁)=G₁(P₁) bzw. G₀(P₂)=G₂(P₂). Es gibt deshalb dort jeweils nur eine gemeinsame Lift-Richtung

$$ \zeta(P,h)=P\otimes(P\otimes h,G_P(h)). $$

Am unmarkierten P_* gibt es keine solche Identifikation der beiden Ergänzungswerte. Insbesondere wäre es falsch, G₁(P_*)=G₂(P_*) aus der gemeinsamen h-Klasse abzuleiten. Gleichung (5) würde genau diese zusätzliche, nicht gerechtfertigte Annahme widerlegen.

### 2. Gemeinsame Koeffizientenfunktionale und Wurzelpaare

Schreibe T₀={P₁,P₂,C} für den Dreipunktträger von w₀. Die anderen beiden Träger seien T₁={P₁,D₁,E₁} und T₂={P₂,D₂,E₂}. An jeder Stelle seien die drei Wurzelwerte verschieden. Für w₀ heißen sie an P₁,P₂,C respektive α,β,γ. Die erforderlichen Wurzelpaar-Gleichheiten der gemeinsamen Eigengruppen sind

$$ R_{0,P_1}=\{\beta,\gamma\}=R_{1,P_1},\qquad R_{0,P_2}=\{\alpha,\gamma\}=R_{2,P_2}. \tag{6} $$

Dabei müssen die beiden anderen Wurzelwerte von w₁ gleich β,γ sein und die beiden anderen von w₂ gleich α,γ. Der Wert von w₁ an P₁ bzw. w₂ an P₂ muss nur von den beiden jeweiligen anderen Werten verschieden sein. An P₁ und P₂ müssen dieselben T,N-Eigenwerte für die dort jeweils gemeinsame Richtung verwendet werden. Die Gleichungen (6) erreichen das, weil diese Eigenwerte die Summe und das Produkt der betreffenden zwei Wurzeln sind.

Aus U (7),(9) und der Ausgangsnotiz §1 folgt für den tatsächlichen globalen Kern W=ker[(q_ω,p_ω)] bei u_Ω=9, D=0 die exakte Dimension zwei. Schreibe f_j(μ)=μ_{w_j}. Die lokale Z7-Gleichung auf einer Eigengruppe ist eine Gleichung in X_P⊗W*, nicht lediglich eine Gleichung für einen jeweils neu gewählten Koeffizientenvektor.

Sind an P₁ bzw. P₂ genau die bezeichneten zwei Stellen in der betreffenden Eigengruppe aktiv, dann folgt nach Normierung auf h:

$$ c_{P_1,0} f_0+c_{P_1,1} f_1=0,\qquad c_{P_2,0} f_0+c_{P_2,2} f_2=0. \tag{7} $$

Alle c sind nichtnull und werden durch die jeweiligen tatsächlichen Pfade bestimmt. Damit ist bei f₀≠0 zwingend

$$ f_1=-\frac{c_{P_1,0}}{c_{P_1,1}}f_0,\qquad f_2=-\frac{c_{P_2,0}}{c_{P_2,2}}f_0. \tag{8} $$

Insbesondere sind alle drei Funktionale proportional. Diese Aussage benutzt keine alte Zweier-Klassengrenze. Die Einschränkung W→F³ auf die drei Koordinaten hat genau Rang eins; die zweite unabhängige Funktionalrichtung muss unter den übrigen acht Stellen auftreten. Es handelt sich um zwei Gleichungen mit gemeinsamem f₀, nicht um zwei voneinander unabhängige lokale Relationsräume. Ein Konflikt wäre beispielsweise möglich, wenn zusätzliche Gleichungen einen anderen Quotienten f₂/f₁ erzwingen würden. Aus (7) allein folgt kein solcher Konflikt.

Im Folgenden wird (6)–(8) nicht nur mit formal freien c, sondern mit den tatsächlichen Interpolationsfaktoren eines gemeinsamen binären Rahmens realisiert.

### 3. Explizites lokales Modell über ℚ

#### 3.1 Gemeinsamer Rahmen und Ergänzungen

Verwende X₀=1 als affine Karte, schreibe die affinen Koordinaten als (u,v). Die Projektivkoordinaten eines affinen Punktes sind (1,u,v). Setze

$$ L=X_0-X_1-X_2,\quad L_0=(L=0),\quad L_1=(X_1=0),\quad L_2=(X_2=0),\quad h=e_1\in\mathbb Q^3. $$

Wähle die beiden vektorwertigen Quadriken

$$ F_1=(X_1L,X_0^2,0),\qquad F_2=(0,0,X_0^2). $$

Dann ist

$$ \kappa=(X_1 X_2 L,\ X_2 X_0^2,\ -X_1 X_0^2). $$

Die drei Komponenten sind linear unabhängig als Polynome, also K₀=0. Auf der affinen Karte ist jeder Punkt außer P_* regulär (mindestens eine der letzten beiden Komponenten ist nichtnull). Auch die beiden gemischten Relationsspalten (F_i,−X_i) sind rational unabhängig: ein Zweierminor aus erster und letzter Zeile ist −X₁X₂L≠0, auch modulo X₀ nicht identisch null. Es wird hiermit nicht behauptet, die gesamte Präsentation einer 49er-Zerlegung rekonstruiert zu haben.

Die Ergänzungen für h=e₁ lauten

$$ G_0=0,\quad G_1=0,\quad G_2=L|_{L_2}. $$

Somit G₁(P_*)=0, G₂(P_*)=1, in Übereinstimmung mit (5). An P₁=(0,1) und P₂=(1,0) sind die jeweils gemeinsamen Ergänzungen null. Es gibt keinen freien Ergänzungswert, der an einem der beiden Schnittpunkte nachjustiert wird.

#### 3.2 Drei tatsächliche Ω-Pfade

Die Vektoren a_j,b_j sind in homogenen Koordinaten mit a_{j,0}=1, b_{j,0}=0 angegeben. Schreibe x_j=G_j(a_j), y_j=−G_j(b_j), also G_j(sa_j+tb_j)=sx_j−ty_j.

| Stelle | a_j | b_j | x_j | y_j |
|---|---|---|---:|---:|
| w₀ | (1,3,−2) | (0,1,−1) | 0 | 0 |
| w₁ | (1,0,4) | (0,0,1) | 0 | 0 |
| w₂ | (1,5,0) | (0,1,0) | −4 | 1 |

Die drei a_j,b_j sind je unabhängig und erzeugen die vorgesehenen Geraden. Definiere q_j=(a_j⊗h,x_j), p_j=(−b_j⊗h,y_j). Auf w₀ liegen beide Quadriken A_i bei Auswertung null; auf w₁ ist A₁=0=A₂; auf w₂ gilt X₂=0 und A₁=X₁ L. Konkret auf w₂ sind X₁=5s+t und G₂=−4s−t, also

$$ (F_1(sa_2+tb_2)\cdot h,F_2(sa_2+tb_2)\cdot h)=((5s+t)(-4s-t),0). $$

Dies stimmt mit (X₁(sx₂−ty₂),X₂(sx₂−ty₂)) überein. Damit sind die beiden Rahmengleichungen auf sämtlichen drei Geraden als Polynomidentitäten geprüft, nicht nur an den markierten Punkten.

Die sieben verschiedenen regulären Markierungen sind:

| Stelle | Punkte (u,v), in der angegebenen Reihenfolge | Wurzelwerte −s/t bei P=sa_j+tb_j |
|---|---|---|
| w₀ | P₁=(0,1), P₂=(1,0), C=(2,−1) | 1/3, 1/2, 1 |
| w₁ | P₁=(0,1), D₁=(0,2), E₁=(0,3) | 1/3, 1/2, 1 |
| w₂ | P₂=(1,0), D₂=(2,0), E₂=(4,0) | 1/4, 1/3, 1 |

Alle t≠0; keiner der a_j ist ein markierter Punkt, P_* ist nicht markiert. Es gibt genau die beiden bezeichneten gemeinsamen markierten Schnittpunkte. Die Sondergeraden treffen sich zusätzlich in P_*, aber nicht in einem markierten Punkt. Die Wurzelwerte an jeder Stelle sind verschieden.

An P₁ haben w₀,w₁ das Wurzelpaar {1/2,1}; an P₂ haben w₀,w₂ das Wurzelpaar {1/3,1}. Damit sind die gemeinsamen Eigengruppen konsistent. Die anderen fünf Punkte tragen jeweils nur eine der drei Stellen dieses Ausschnitts.

#### 3.3 Lokale Blockdirektsumme, Pfadidentitäten und B-Test

Für jeden der sieben Punkte setze im Ausschnitt X_P=ℚζ(P,h), wobei die oben festgelegten Ergänzungen am Punkt benutzt werden. An den beiden Schnittpunkten ist der Lift unabhängig von der Wahl der beteiligten Stelle. Die sieben Richtungen sind tatsächlich linear unabhängig:

- Auf jeder Rohgeraden spannen die drei markierten symmetrischen Quadrate P⊗P den dreidimensionalen binären symmetrischen Quadratraum.
- Insgesamt hat ihre Projektion auf die H-Komponente Rang sechs. Andernfalls gäbe es eine nichtnullige homogene Quadrik auf dem dreidimensionalen linken Raum, die auf allen drei Geraden verschwindet. Diese wäre durch das Produkt der drei verschiedenen Linearformen teilbar, unmöglich bei Grad zwei. Hier wird Charakteristik null verwendet.
- Die lineare Interpolation der drei markierten Lifts auf jeder der beiden Sondergeraden enthält auch den Lift P_*⊗(P_*⊗h,G_j(P_*)). Ihre Differenz ist P_*⊗(0,1)≠0, mit H-Komponente null. (Es wird kein Block am Basispunkt eingeführt.)

Der Spann V_loc der sieben Lifts hat folglich Dimension mindestens 6+1 und wegen der sieben Erzeuger genau sieben. Das ist eine echte lokale direkte Blocksumme. Sie liegt im durch die neun Koszul- und die zwei gemischten linearen Bedingungen definierten 19-dimensionalen Rahmenraum; eine Ergänzung durch zwölf weitere unabhängige Blockdimensionen wird nicht konstruiert.

Definiere T,N auf V_loc blockweise skalar durch Summe und Produkt des Wurzelpaars am jeweiligen Punkt. Die Paare an P₁,P₂ stimmen überein, also sind beide Operatoren wohldefiniert. Jede lokale Begleitmatrix hat zwei verschiedene Eigenwerte. Schreibe λ_{P,j}(s,t) für die eindeutige binäre Lagrange-Quadrik, normiert auf 1 am zugehörigen (s_P,t_P) und auf 0 an den anderen zwei Markierungen. Da P_{0}=1 für die markierten Punkte und b_{j,0}=0 gilt, ist s_P=1. Interpolation der homogenen quadratischen Lift-Identität auf jeder Geraden gibt

$$ \sum_{P\in T_j}\lambda_{P,j}(s,t)\zeta(P,h)=(sa_j+tb_j)\otimes((sa_j+tb_j)\otimes h,sx_j-ty_j). \tag{9} $$

Insbesondere z_j=a_j⊗q_j ist die Auswertung bei (1,0). Ferner ist λ_{P,j}(s,t)/λ_{P,j}(1,0)=(s+β_Q t)(s+β_R t) mit den beiden anderen Wurzelwerten. Also ist (9) exakt M(s,t)z_j, mit M=s²I+stT+t²N. Koeffizientenvergleich liefert Tz_j=b_j⊗q_j−a_j⊗p_j und Nz_j=−b_j⊗p_j, also die tatsächlichen Rahmen-Pfadidentitäten.

Optionaler lokaler Defekttest (ohne globalen Ranganspruch): π₀(V_loc) liegt im vierdimensionalen Raum der Vektoren (P⊗h,G_P(h)). Es hat Rang vier: die ersten drei Koordinaten werden durch Lifts mit G=0 (etwa P₁,P₂,D₁) aufgespannt, und D₂ hat G₂=−1≠0. Also dim ker(π₀|V_loc)=3. Die drei v_j aus U (6),(7) liegen dort und sind unabhängig, weil jeder v_j mindestens einen exklusiven markierten Punkt mit nichtnulligem Koeffizienten hat. Sie bilden folglich eine Basis dieses Kerns. Die Pfadidentitäten, π_i=π₀A_i und Blocktreue liefern Bv_j=(0,q_j,−p_j) wie in U (7). Schon die drei q_j sind unabhängig (q₀,q₁ haben verschiedene a und Ergänzung null, q₂ hat Ergänzung −4). Somit ist B auf ker π₀ injektiv; wegen der ersten B-Komponente ist B auf ganz V_loc injektiv. Dieser Test stellt sicher, dass der Ausschnitt nicht bereits am D=0-Eingang scheitert. Er ersetzt nicht den Test auf der gesamten 19-dimensionalen Summe.

Auch der Θ-Test scheitert lokal nicht: Die drei Koszulklassen sind, bis auf Nichtnullfaktoren, die Normalen (1,−1,−1),(0,1,0),(0,0,1) tensoriell mit h; die Normalen sind unabhängig. Dies belegt die Unabhängigkeit der drei betreffenden Θ-Klassen, nicht diejenige einer vollständigen Elferliste.

#### 3.4 Tatsächliche Z7-Gewichte und ein einziger zweidimensionaler Koeffizientenraum

Für b_{j,0}=0 ist τ_{P,j}=1/(−β_{P,j})=t_P. Damit ist das Z7-Gewicht nicht frei, sondern

$$ c_{P,j}=t_P\lambda_{P,j}(1,0). \tag{10} $$

Die vollständige Rechnung der Lagrange-Werte und der Koeffizienten für die drei Stellen ist klein. Benutzt werden jeweils die affinen Knoten t_P, so dass λ_{P,j}(1,0)=∏_{Q≠P}(−t_Q)/(t_P−t_Q).

| Stelle | t_P (Punkte in Reihenfolge von §3.2) | λ_{P,j}(1,0) | c_{P,j} |
|---|---|---|---|
| w₀ | −3, −2, −1 | 1, −3, 3 | −3, 6, −3 |
| w₁ | −3, −2, −1 | 1, −3, 3 | −3, 6, −3 |
| w₂ | −4, −3, −1 | 1, −2, 2 | −4, 6, −2 |

In der letzten Zeile sind die Punkte P₂,D₂,E₂. Die Summen der c je Zeile sind null, konsistent mit π₀v_j=0 (für den ganzen q-Lift gilt dies durch die lineare Interpolation).

Verwende nun **denselben** zweidimensionalen Parameterraum W_loc=ℚ² mit Koordinatenfunktionalen ξ,η. Auf den drei betrachteten Stellen setze

$$ \boxed{f_0=\xi,\qquad f_1=-\xi,\qquad f_2=\tfrac32\xi.} \tag{11} $$

Alle drei sind nichtnull. An beiden Schnittpunkten ergeben sich die gewichteten Gleichungen als Identitäten von Funktionalen:

$$ P_1:\quad (-3)\xi+(-3)(-\xi)=0, $$
$$ P_2:\quad 6\xi+(-4)(\tfrac32\xi)=0. $$

Da die Lifts an diesen Punkten übereinstimmen, sind dies die vollständigen lokalen Z7-Vektorgleichungen in den bezeichneten eindimensionalen Eigengruppen. Sie gelten für **jedes** (ξ,η), insbesondere auch für die Kerngerade ξ=0. An beiden Punkten sind genau die gewünschten zwei betrachteten Stellen aktiv; keine weiteren Stellen werden in diese beiden Eigengruppen gesetzt. Der Ausschnitt ist Rang eins auf den drei Koordinaten, wie von (8) erzwungen. Man kann den Koeffizientenraum als zweidimensionalen Unterraum des elfstelligen Koordinatenraums notieren, etwa (ξ,−ξ,3ξ/2,η,0,…,0); dies illustriert nur die gemeinsame Parametrisierung der zwei Schnittgleichungen. Die acht übrigen Koordinaten dieses Beispiels sind **keine** behaupteten globalen Relationskoeffizienten zu tatsächlichen weiteren Ω-Paaren. W_loc ist ein Kandidatenraum für die Einschränkung der lokalen Gleichungen, nicht der rekonstruierte globale Paar-Kern.

### 4. Was die lokale Rechnung für das Matching entscheidet

Der gewöhnliche w₀ hat in diesem Modell zwei Paarorte mit verschiedenen Partnerstellen und an verschiedenen Punkten. Die neue H-Klasse hat drei Stellen; ihre drei Rohgeraden sind exakt die drei Faktoren der nichtnulligen Kubik k_h. Die beiden Sonderstellen haben am unmarkierten P_* unterschiedliche Ergänzungswerte. Die Wurzelpaare am markierten P₁,P₂ und der gemeinsame funktionale Z7-Test sind damit verträglich. Der lokale Matching-Schritt aus der Ein-Sonderstellen-Notiz §2 kann also nicht auf diese zwei Sonderstellen übertragen werden.

Die Rechnung zeigt auch die konkrete Grenze der lokalen Aussage. An den fünf übrigen markierten Punkten bleiben im Ausschnitt die folgenden Z7-Restterme (vor Multiplikation mit dem jeweiligen ζ):

| Punkt | Restfunktional |
|---|---|
| C | −3 ξ |
| D₁ | −6 ξ |
| E₁ | 3 ξ |
| D₂ | 9 ξ |
| E₂ | −3 ξ |

Sie sind sämtlich nichtnull. Der Ausschnitt ist daher **kein abgeschlossener Z7-Träger**, nicht einmal für die einzelne Richtung ξ. In einem tatsächlichen globalen Modell müssten weitere Stellen an diesen Punkten passende Beiträge liefern. Keine vierte Stelle mit derselben h-Richtung ist möglich: jede müsste auf einem der drei Faktoren von k_h liegen, und die unabhängigen Θ-Klassen verbieten eine Wiederholung derselben h-Richtung auf derselben Rohgeraden. Das bedeutet für einen einzelnen noch offenen Restpunkt: eine bloße weitere aktive Richtung, die nicht proportional zu h ist, kann den Rest nicht aufheben; nötig wären dort mindestens zwei weitere geeignete aktive Richtungen in derselben zweidimensionalen Eigengruppe. Der Ausschnitt wurde nicht um solche Gruppen erweitert.

## Übernommen

**Lesestand:** `Justus42/matmul-rank-n2m`, `main`, Commit [`830f50ec7385b5ab4f6f7ff5ab95ed317d157a86`](https://github.com/Justus42/matmul-rank-n2m/commit/830f50ec7385b5ab4f6f7ff5ab95ed317d157a86) (Merge #997). Der Head von main wurde für diesen Auftrag neu abgefragt; die ergänzenden Dateien wurden auf diesen SHA festgelegt. Nur gelesen.

- Ausgangsnotiz: angehängte `chatgpt-a10-eine-rohgerade-pstern.md`, besonders Hergeleitet §§1–2 (Dreipunkt-Lift, tatsächliche Z7-Faktoren, Basispunktteilbarkeit). Der frühere globale Ausschluss wird nicht auf den neuen Chart übertragen.
- U: [`chatgpt-a10-ungerade.md`](https://github.com/Justus42/matmul-rank-n2m/blob/830f50ec7385b5ab4f6f7ff5ab95ed317d157a86/erkundung/char2-allgemein/chatgpt-a10-ungerade.md), gemischter Rahmen (2), Blockrahmen (3), Identitäten (5)–(9), Geradenträgertest (19) und Defekthaushalt. Insbesondere B=(π₀,π₀T,π₀N), dim V=19 und u_Ω=9.
- Z: [`chatgpt-a10-z7-kern.md`](https://github.com/Justus42/matmul-rank-n2m/blob/830f50ec7385b5ab4f6f7ff5ab95ed317d157a86/erkundung/char2-allgemein/chatgpt-a10-z7-kern.md), §§1.1–1.2: gemeinsamer Raum der Koeffizientenfunktionale und lokale Rangregeln. Übernommen wird insbesondere die Zweierregel (gleiche Richtung und proportionale Funktionale), **nicht** die aus der alten globalen Zweier-Klassengrenze hergeleitete allgemeine Dreier-/Matching-Regel.

Übernommener Rahmen: A₁₀, SC/FE, Charakteristik ≠2, (u_Ω,dim D)=(9,0), K₀=0, nur reguläre Dreipunktträger, P_* nicht markiert, elf Ω-Stellen und globale 19-dimensionale Blocksumme. Die lokale Rechnung arbeitet über ℚ als einem zulässigen Körper; sie beansprucht keine Realisierung in jeder ungeraden Charakteristik. Die allgemeinen Identitäten (1)–(8) gelten unabhängig von dieser Wahl. Die expliziten Daten und die lokalen Prüfungen in §3 sind neu. Keine alte Enumeration benutzt oder wiederholt.

## Offen

Die Abbruchregel ist mit dem expliziten lokalen Modell erreicht. Die erste nicht erfüllte Gleichung beim Versuch, den Ausschnitt zum globalen W zu machen, ist die Z7-Gleichung am dritten markierten Punkt C von w₀: Der bisherige Beitrag ist −3ζ(C,h)⊗ξ und es fehlen weitere Stellen, deren Beiträge ihn aufheben. Entsprechend fehlen die oben ausgewiesenen vier anderen Beiträge. Für das tatsächliche globale W wäre außerdem für alle μ∈W die Gleichung Σ_{ω∈Ω} μ_ω(q_ω,p_ω)=0 mit Paar-Rang exakt neun zu prüfen, samt der globalen Blocksumme, Θ-Basis und den restlichen Rahmenbedingungen. Die drei betrachteten Paare sind selbst unabhängig; die lokale Parametrisierung (11) ist daher nicht als Paar-Kern dieser drei Paare zu lesen. Die übrigen acht Paare, ihre Träger und die restlichen Funktionale wurden bewusst nicht konstruiert.

Insbesondere weder der Ausschluss noch die Existenz eines vollständigen A₁₀-Z7-Trägers mit zwei Sondergeraden ist entschieden. Das lokale Modell ist ein Gegenbefund gegen einen Ausschluss **allein aus den geprüften lokalen Gleichungen**, kein Gegenbeispiel zur globalen Ranguntergrenze. Kein weiterer symbolischer Ansatz, keine Gesamtaufzählung, kein Lean, keine Repo-Änderung.
