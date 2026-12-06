Außerhalb der Stufen, ungeprüft, kein Status.

# A₉: Gegenlesung von (A), (B) und Markierungsrechnung bei eindimensionalem Nichtinzidenzraum

## 0. Rahmen, Lesestand und Ergebnis

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main` bei `cdecc732fddfeb8eb2b7325e7187972a659cb2bc`. Gelesen: `erkundung/char2-allgemein/openrouter/astra-a-familie.md`, insbesondere der Rangtest (A), (B) und §1; `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §3, außerdem die in derselben Datei benötigten Definitionen und Eingänge in §§0, 1.3, 2. Keine weiteren Repo-Dateien oder externen Arbeiten konsultiert. Die SC/FE- und Präsentationseingänge werden als Voraussetzungen der Untersuchung verwendet.

**hergeleitet (Prosa)** — (A) und (B) stimmen, ebenso der Ausschluss der vollständigen Inzidenz aus Astras §1. Für den verlangten nächsten Zweig setze ich `u_Ω=7`, `D=Fk≠0` und unterscheide die neue Hilfsdimension

\[
\rho=\dim\langle k,Tk,Nk\rangle\in\{1,2,3\}.
\tag{C1}
\]

**hergeleitet (Prosa)** — Bei ρ=1 fällt der Fall genau einer Defektgeraden; außerdem fällt der Fall, dass alle Defektgeraden Ausnahmegeraden sind. Bei ρ=2 fällt der Fall ohne gemeinsame projektive Nullstelle der binären Vektorquadrik \(s^2k+stTk+t^2Nk\); ferner fällt der gesamte Fall eines kollinearen Trägers von k, auch mit gemeinsamer Nullstelle. Bei ρ=3 ist ein kollinearer Träger unmittelbar unmöglich. Die Anzahl gewöhnlicher Markierungen und die Dimensionskosten der Ausnahmegeraden lassen sich für jeden der drei Ränge exakt angeben.

**offen** — Der vollständige Ausschluss von u_Ω=7 ist nicht erreicht. Insbesondere fehlen die Mehrfach-Defektfälle bei ρ=1, der nichtkollineare Fall bei ρ=2 mit gemeinsamer Nullstelle und der nichtkollineare Fall bei ρ=3. Die Schranke u_Ω≤6 wird nicht behauptet. Alle Rechnungen unten sind symbolische lineare Algebra und ganzzahlige Ungleichungen in Prosa; kein Skript, keine Computersuche, kein Lean-Lauf, keine Änderung am Repo. Die neuen Teilausschlüsse benötigen unabhängige Gegenlesung.

## 1. Unabhängige Kontrolle von (A) und (B)

**übernommen (Quelle)** — `chatgpt-a-familie-9-11.md` (18)–(24): \(\mathcal V\) hat Dimension \(2m-1\), zerfällt direkt in die Blöcke \(X_P\subseteq P\otimes F^m\), \(P_0=1\), und T,N erhalten jeden Block. Für alle Stellen gelten

\[
z=a\otimes q,\qquad Tz=l=b\otimes q-a\otimes p,\qquad Nz=n^{\rm row}=-b\otimes p.
\tag{C2}
\]

**hergeleitet (Prosa)** — Sei \(\pi_i\) die Kontraktion im ersten Faktor, \(A_i=\sum_P P_i\operatorname{pr}_P\). Auf jedem Block gilt \(\pi_i=P_i\pi_0\), also auf ganz 𝓥

\[
A_0=I,\quad \pi_i=\pi_0A_i,\quad [A_i,T]=[A_i,N]=0.
\tag{C3}
\]

**hergeleitet (Prosa)** — Insbesondere ist mit \(Bv=(\pi_0v,\pi_0Tv,\pi_0Nv)\)

\[
BA_i z=(a_iq,\ b_iq-a_ip,\ -b_ip),\qquad
Bz=(q,\ b_0q-p,\ -b_0p).
\]

**hergeleitet (Prosa)** — Subtraktion ergibt genau (kein Vorzeichenverlust in beliebiger Charakteristik)

\[
B(A_i-a_iI)z=(0,c_iq,-c_ip),\quad c_i=b_i-a_i b_0.
\tag{C4}
\]

**hergeleitet (Prosa)** — Der Vektor \((A_i-a_iI)z\) liegt in \(\ker\pi_0\). Auf Ω ist mindestens eines von c₁,c₂ ungleich null. Daher liegt der Raum der gepaarten Ω-Zeilen, mit einer zusätzlichen Nullkomponente, im Bild \(B(\ker\pi_0)\). Die q-Zeilen aller Stellen spannen \(F^m\): Sonst wäre ein nichtnulliger Vektor der zweiten rechten Eingabezeile für sämtliche Summanden unsichtbar, was mit den Brent-Gleichungen unvereinbar ist. Weil \(q_t=\pi_0z_t\), folgt \(\operatorname{rk}\pi_0=m\).

\[
\dim\ker\pi_0=m-1,\qquad
u_\Omega\le\dim B(\ker\pi_0)=m-1-\dim D,
\quad D=\ker B\subseteq\ker\pi_0.
\tag{C5}
\]

**hergeleitet (Prosa)** — Das ist (A) einschließlich der ersten Hälfte von (B). Für \(n=a\times b\) gilt \(n(a)=n(b)=0\). Mit \(A_n=\sum n_iA_i\) ergibt sich aus (C2), (C3)

\[
BA_nz=(\pi_nz,\pi_nl,\pi_nn^{\rm row})=(0,0,0).
\tag{C6}
\]

**hergeleitet (Prosa)** — Also \(A_nz\in D\), die zweite Hälfte von (B). In Blockkoordinaten ist das \(\operatorname{pr}_P A_nz=n(P)\operatorname{pr}_Pz\). Bei D=0 ist dies die vollständige Inzidenz von z; die Inzidenz von Tz,Nz folgt aus der Blockinvarianz. Dieser Rangtest benutzt die vollständige Blockstruktur samt Brent-Eingang (oder die hinreichende Rekonstruktion aus §3.3), nicht bloß beliebige lokale Ω-Zeilen. Der Buchstabe D bezeichnet hier ausschließlich Astras Nichtinzidenzraum, nicht einen früheren Ergänzungskern.

## 2. Kontrolle der Markierungsrechnung bei D=0

**übernommen (Quelle)** — `astra-a-familie.md` §1 und `chatgpt-a-familie-9-11.md` (10), (13)–(15), (21): Ab jetzt A₉, Charakteristik 2. Im reinen Frobeniusfall ist

\[
\mathcal V=\ker(\mathrm{tr}:\Gamma^2F^3\otimes F^3\to F),\qquad
\dim\mathcal V=17,
\quad X_P\subseteq P^2\otimes(P^{[2]})^\perp.
\tag{C7}
\]

**hergeleitet (Prosa)** — Hier bezeichnet Γ² den Raum der symmetrischen invarianten Tensoren (dividierte Konvention), P²=P⊗P, P^[2] das koordinatenweise Quadrat und tr die Diagonalkontraktion. Jeder Block hat Dimension 1 oder 2. Auf einer Ω-Stelle mit Rohgerade \(L=\mathbb P\langle a,b\rangle\) und Normaler n gilt mit λ≠0

\[
(z,l,n^{\rm row})=\lambda\bigl(a^2,(a\otimes b+b\otimes a),b^2\bigr)\otimes n^{[2]}.
\]

**hergeleitet (Prosa)** — Die drei Vektoren sind unabhängig. Sie spannen den Raum

\[
U_L=\Gamma^2(\ker n)\otimes Fn^{[2]},\qquad \dim U_L=3.
\tag{C8}
\]

**übernommen (Quelle)** — Die zehn Normalen haben unabhängige Auswertungen auf allen ternären Kubiken. Insbesondere sind die zehn Rohgeraden verschieden; höchstens vier gehen durch einen Punkt, da fünf Auswertungen auf einer dualen Geraden auf binären Kubiken abhängig wären.

**hergeleitet (Prosa)** — Für jede Rohgerade setze \(X_L=\bigoplus_{P\in L}X_P\), \(d_L=\dim X_L\). Ein Punkt P∈L heißt für L markiert, wenn \(P^2\otimes n^{[2]}\in X_P\); ihre Anzahl sei m_L. Mit k_L bezeichne ich die Anzahl der Blöcke auf L mit nichtverschwindendem Bild bei Projektion des letzten Faktors modulo Fn^[2]. Ein Zweierblock ist stets markiert UND hat ein nichtverschwindendes Projektionsbild. Daher

\[
d_L=m_L+k_L.
\tag{C9}
\]

**hergeleitet (Prosa)** — In Koordinaten L: P=(s,t,0) ist die projizierte letzte Faktorrichtung proportional zu (t²,s²). Die projizierten Tensoren haben als Koordinaten die fünf Monome s⁴,s³t,s²t²,st³,t⁴ (mit Wiederholungen und Umordnung). Für bis zu fünf verschiedene Punkte von ℙ¹ sind diese Auswertungsvektoren unabhängig: Zu jedem gewählten Punkt nimmt man das Produkt der an den anderen Punkten verschwindenden Linearformen und ergänzt bei Bedarf auf Grad vier durch eine dort nichtverschwindende Linearform. Das Argument gilt auch am Fernpunkt und über jedem Körper. Folglich

\[
\dim(U_L\cap X_L)=d_L-\min(5,k_L).
\tag{C10}
\]

**hergeleitet (Prosa)** — Denn X_L liegt in Γ²(ker n)⊗F³; der Kern der Projektion des letzten Faktors dort ist genau U_L. Bei vollständiger Inzidenz ist die linke Seite 3. Für k_L≤5 (reguläre Gerade) folgt m_L=3. Für k_L>5 (Ausnahmegerade) folgt d_L=8. Diese Begriffe werden unten auch im Defektfall beibehalten.

**hergeleitet (Prosa)** — Nachrechnung von Astras Zählung: Drei Ausnahmegeraden kosten mindestens 24−6=18 Dimensionen. Zwei kosten mindestens 14; außerhalb ihrer Vereinigung verbleiben höchstens drei Dimensionen, also höchstens fünf Markierungen, während die übrigen acht regulären Geraden jeweils mindestens eine dort benötigen. Eine Ausnahmegerade kostet acht, außerhalb verbleiben neun Dimensionen mit Kapazität höchstens 17, während neun reguläre Geraden jeweils mindestens zwei Markierungen außerhalb brauchen. Damit dürfen keine Ausnahmegeraden vorkommen.

**hergeleitet (Prosa)** — Sei b die Anzahl der Zweierblöcke und f die Anzahl der vierfach markierten Punkte. Ein Einerblock trägt höchstens eine Markierung, ein Zweierblock höchstens vier; für einen nicht vierfach markierten Zweierblock ist die Kapazität drei. Also beträgt die Gesamtzahl höchstens

\[
17+b+f,\quad b\le8.
\tag{C11}
\]

**hergeleitet (Prosa)** — Zwei vierfach markierte Punkte müssen durch eine der zehn Rohgeraden verbunden sein; andernfalls würden ihre acht Geraden und die beiden übrigen (durch deren Schnittpunkt) durch drei Punktbüschel abgedeckt. Im Dualraum wäre das eine Kubik, die alle zehn Normalen annihiliert. Drei vierfach markierte Punkte können nicht auf einer der zehn Geraden liegen: Ihre Büschel würden dann sämtliche zehn Geraden abdecken, mit demselben Kubikwiderspruch. Von einem vierfach markierten Punkt aus gibt es deshalb höchstens vier weitere solche Punkte, also f≤5. Bei f=5 sind die zehn Rohgeraden genau die zehn Verbindungslinien der fünf Punkte. Jeder andere Punkt liegt auf höchstens zwei dieser Geraden (deren Endpunktpaare müssen disjunkt sein). In diesem Fall ist die Kapazität höchstens 27. Für f≤4 ergibt (C11) höchstens 29. Die 30 benötigten Markierungen sind unmöglich. Somit hält Astras (C): D≠0, u_Ω≤7.

**hergeleitet (Prosa)** — Zwei kleine Folgerungen für die spätere Zählung, unabhängig von D: (i) Vier vierfach markierte Punkte haben keine drei auf einer Rohgeraden, alle sechs Verbindungslinien kommen vor und ihre vier Büschel enthalten genau 16−6=10 verschiedene Geraden. Jede Rohgerade geht also durch mindestens einen der vier Punkte. (ii) Wenn auch nur eine Rohgerade höchstens eine Markierung hat, ist f=5 unmöglich, weil bei f=5 jede Rohgerade beide Endpunkte als Markierungen besitzt. Eine überhaupt unmarkierte Rohgerade erzwingt sogar f≤3 durch (i).

## 3. Der eindimensionale Defekt: exakte lokale Abrechnung

**hergeleitet (Prosa)** — Nehme nun u_Ω=7 an. (C5) und §2 geben D=Fk mit k≠0. Schreibe \(A_{n_\omega}z_\omega=s_\omega k\). Eine Gerade heißt *defekt*, wenn s_ω≠0; t sei deren Anzahl. Es gibt mindestens eine, sonst würde §2 greifen. Setze

\[
K=\{P:\operatorname{pr}_P k\ne0\},\qquad
X_K=\bigoplus_{P\in K}X_P,
\qquad D^+=\langle k,Tk,Nk\rangle.
\tag{C12}
\]

**hergeleitet (Prosa)** — K bezeichnet eine Menge von Y-Blockpunkten, nicht den Körper. Wegen der Blockinvarianz gilt D⁺⊆X_K. Da k∈ker B, gilt außerdem D⁺⊆ker π₀. Für jede defekte Gerade L folgt aus der Blockgleichung

\[
K\cap L=\varnothing,\qquad
A_n(U_L)=D^+,\qquad
\dim(U_L\cap X_L)=3-\rho,\quad \rho=\dim D^+.
\tag{C13}
\]

**hergeleitet (Prosa)** — Die mittlere Gleichung folgt aus den drei Pfadkoeffizienten: \(A_n z=s_\omega k, A_nl=s_\omega Tk, A_nn^{\rm row}=s_\omega Nk\). Der Kern von A_n auf ganz 𝓥 ist X_L; daher die letzte Gleichung. Für eine nichtdefekte Gerade ist die entsprechende Dimension 3. Mit (C9), (C10) erhält man die exakte Tabelle:

| Art der Geraden | Regulär k_L≤5 | Ausnahme k_L>5 |
|---|---|---|
| nichtdefekt | m_L=3, d_L=m_L+k_L | d_L=8, m_L≤2 |
| defekt, ρ=1 | m_L=2 | d_L=7, m_L≤1 |
| defekt, ρ=2 | m_L=1 | d_L=6, m_L=0 |
| defekt, ρ=3 | m_L=0 | unmöglich |

**hergeleitet (Prosa)** — Bei ρ=1 hat eine defekte Ausnahmegerade also höchstens einen Zweierblock; bei ρ=2 hat sie ausschließlich Einerblöcke. Bei ρ=3 kann eine defekte Gerade ausschließlich Einerblöcke tragen, mit d_L≤5, ohne bisherige positive untere Schranke für d_L. Die Tabelle ersetzt nicht die Kopplung der Nichtinzidenzen; sie ist eine notwendige Folgerung davon.

### 3.1 Gemeinsame Parameter-Nullstellen

**hergeleitet (Prosa)** — Setze für formale binäre Parameter x,y

\[
K_2(x,y)=x^2 k+xyTk+y^2Nk.
\tag{C14}
\]

**hergeleitet (Prosa)** — Der Name K₂ in (C14) bezeichnet hier nur die Vektorquadrik, nicht den früheren quadratischen Relationskern. Ist P∈L eine Markierung einer defekten Geraden und P∝xa+yb, dann gilt

\[
A_n(x^2z+xyl+y^2n^{\rm row})=s_\omega K_2(x,y)=0.
\tag{C15}
\]

**hergeleitet (Prosa)** — Also stammt jede solche Markierung aus einer gemeinsamen projektiven Nullstelle der drei Vektorkoeffizienten. Umgekehrt bedeutet eine gemeinsame Nullstelle, dass der zugehörige pure Tensor in U_L∩X_L liegt; bei einer Ausnahmegeraden muss er nicht selbst ein einzelner Block sein. Bei einer regulären Geraden ist U_L∩X_L gerade die direkte Summe der markierten Linien. Eine pure Quadratrichtung im Spann von zwei verschiedenen markierten Quadraten ist eine der beiden: In deren Basis erzeugt ein Punkt mit beiden Koeffizienten ungleich null einen nichtverschwindenden gemischten Tensor. Somit:

- **hergeleitet (Prosa)** — ρ=1: Tk=τk, Nk=ηk. Die Begleitmatrix auf Fk⊕Fk ist die Einschränkung der diagonalisierbaren globalen Begleitmatrix und selbst diagonalisierbar. Ihre zwei Eigenwerte sind verschieden, denn die skalare 2×2-Begleitmatrix ist nicht skalar. Die Vektorquadrik hat deshalb zwei verschiedene projektive Nullstellen (auch in Charakteristik 2, einschließlich eines möglichen Fernpunkts). Auf jeder regulären defekten Geraden sind dies genau die beiden markierten Parameterwerte, dieselben für sämtliche Geraden.
- **hergeleitet (Prosa)** — ρ=2: Der Koeffizientenraum der binären Vektorquadrik hat einen eindimensionalen Kern in F³. Daher höchstens eine projektive Nullstelle (Injektivität der Veronese-Abbildung); wenn es eine reguläre defekte Gerade gibt, existiert genau eine. Auf jeder solchen Geraden ist der markierte Punkt derjenige zu diesem gemeinsamen Parameterwert.
- **hergeleitet (Prosa)** — ρ=3: keine gemeinsame Nullstelle, keine Markierung einer defekten Geraden.

### 3.2 Trägergröße und der kollineare Fall

**hergeleitet (Prosa)** — Schreibe k_P=P²⊗g_P, g_P≠0 für P∈K. Aus π₀k=0 folgt \(\sum_{P\in K}P\otimes g_P=0\). Bei höchstens zwei verschiedenen Punkten ist das unmöglich. Bei drei nichtkollinearen Punkten ebenso. Bei drei kollinearen Punkten haben die P-Spalten eine eindimensionale Relationsmenge. Deshalb sind alle g_P proportional zu einem gemeinsamen g; aus \(g_P\perp P^{[2]}\) folgt, dass g die quadrierte Normale der Trägergeraden ist (bis auf Skalar). Für alle Vektoren in \(X_K\cap\ker\pi_0\) gilt dieselbe Beschreibung, also ist dieser Schnitt höchstens eindimensional. Bei vier nichtkollinearen Punkten hat die P-Matrix Rang drei, wieder müsste es einen gemeinsamen g geben, der diesmal alle vier quadrierten P annihiliert. Das ist unmöglich, da diese Rang drei haben. Somit

\[
|K|\ge3;\quad \rho\ge2\Rightarrow |K|\ge4;\quad
|K|\le4\Rightarrow K\text{ kollinear}.
\tag{C16}
\]

**hergeleitet (Prosa)** — Für eine defekte Gerade L ist A_n auf X_K invertierbar, da K∩L=∅. Die Nichtinzidenzkomponente des gesamten U_L ist exakt

\[
O_L=(A_n|_{X_K})^{-1}D^+,\qquad
U_L\subseteq X_L\oplus O_L,\qquad \dim O_L=\rho.
\tag{C17}
\]

**hergeleitet (Prosa)** — Für v∈O_L gilt \(\pi_nv=\pi_0A_nv=0\), da D⁺⊆ker π₀. Wegen der Symmetrie der ersten beiden Faktoren folgt \(v\in\Gamma^2(\ker n)\otimes F^3\). Das folgt etwa in einer Basis mit n als letzter Koordinate: Beide Indizes in n-Richtung verschwinden. Angenommen, K liegt auf einer Geraden L₀. Dann liegen die ersten beiden Faktoren von O_L auch auf L₀. L≠L₀ wegen K∩L=∅. Mit Q=L∩L₀ folgt deshalb

\[
O_L\subseteq Q^2\otimes(Q^{[2]})^\perp.
\tag{C18}
\]

**hergeleitet (Prosa)** — Die letzte Orthogonalität ist die Diagonalrelation in 𝓥. Der Raum rechts hat Dimension zwei; ρ=3 mit kollinearem Träger ist damit ausgeschlossen. Ist ρ=2, gilt Gleichheit in (C18). Q kann kein Y-Blockpunkt sein: Wäre ein X_Q≠0 vorhanden, läge X_Q⊆O_L⊆X_K, entgegen der direkten Blockzerlegung und Q∉K. Die Aussage gilt auch für einen Schnitt im Unendlichen, der ohnehin kein affiner Y-Punkt ist.

**hergeleitet (Prosa)** — Für ρ=2 und kollinearen Träger liefert (C18) noch mehr. Die Projektion von O_L modulo Fn^[2] ist die nichtnullige quartische Auswertungsrichtung am Punkt Q. Andererseits liegt ihr Bild im projizierten Bild von X_L: Der Raum X_L⊕O_L hat unter dieser Projektion Kern genau U_L (er enthält U_L und liegt in Γ²(ker n)⊗F³), folglich Bilddimension d_L+2−3=d_L−1. Nach (C10), (C13) hat bereits X_L dieselbe Bilddimension. Weil Q kein Blockpunkt ist, verlangt die Unabhängigkeit von bis zu fünf quartischen Auswertungen mindestens fünf projektiv verschiedene beitragende Blockpunkte auf L. Zusammen mit §3 ergibt dies

\[
\boxed{\rho=2,\ K\text{ kollinear}\ \Longrightarrow\ d_L=6\text{ für jede defekte Gerade},\quad
\text{höchstens ein Zweierblock auf ihr}.}
\tag{C19}
\]

**hergeleitet (Prosa)** — Dies gilt für reguläre Geraden (k_L=5,m_L=1) und für Ausnahmegeraden (k_L=6,m_L=0). Der entscheidende Nutzen ist die Kostenuntergrenze auch im regulären Fall, die aus (C13) allein nicht folgt.

## 4. Rang zwei: zwei Teilausschlüsse durch die Dimensionskosten

**hergeleitet (Prosa)** — Für jede Menge von Blöcken mit Gesamtdimension d und b' Zweierblöcken ist ihre Markierungskapazität höchstens d+2b'. Bei vorgegebener Dimension d ist dies höchstens 4⌊d/2⌋+(d mod 2). Wenn mindestens p verschiedene Blockpunkte darin liegen, gilt zusätzlich b'≤d−p. Diese elementaren Schranken werden unten auch für Teilmengen von Blöcken verwendet.

### 4.1 ρ=2 und keine gemeinsame Nullstelle

**hergeleitet (Prosa)** — Stärker: Angenommen, keine defekte Gerade hat eine Markierung. Nach §3 ist jede defekte Gerade dann eine Ausnahmegerade der Kosten d_L=6, ausschließlich mit Einerblöcken. Der Fall ohne gemeinsame Nullstelle aus (C14) fällt unter diese Voraussetzung. Drei solche Geraden kosten zusammen mindestens 18−3=15, weil ihre paarweisen Schnitte höchstens je einen Einerblock haben. Da K außerhalb sämtlicher defekter Geraden liegt und mindestens vier Punkte enthält, wäre die Gesamtdimension größer als 17. Also t∈{1,2}.

**hergeleitet (Prosa)** — t=2. Die Vereinigung der beiden defekten Geraden kostet d∈{11,12}, ausschließlich Einerblöcke. Ohne nichtdefekte Ausnahmegerade benötigen die acht nichtdefekten regulären Geraden 24 Markierungen. Innerhalb der Vereinigung ist die Kapazität d, außerhalb höchstens 2(17−d). Die Summe ist höchstens 34−11=23. Falls eine nichtdefekte Ausnahmegerade E vorkommt, kostet sie acht und schneidet die Vereinigung in höchstens zwei Dimensionen. Die drei Geraden kosten also mindestens 11+8−2=17, und Gleichheit ist erzwungen. Keine weitere Ausnahmegerade kann hinzukommen: Bei erschöpftem Budget könnte sie nur die Schnittpunkte mit diesen drei Geraden tragen, höchstens 1+1+2=4 Dimensionen statt acht. Die sieben verbleibenden regulären Geraden brauchen jeweils mindestens zwei Markierungen außerhalb E, also mindestens 14 auf der Vereinigung der beiden defekten Geraden. Deren Kapazität ist höchstens zwölf. Widerspruch.

**hergeleitet (Prosa)** — t=1. Ohne nichtdefekte Ausnahmegerade sind 27 Markierungen nötig. Die defekte Gerade kostet sechs Einerblöcke, also b≤⌊11/2⌋=5. Da sie unmarkiert ist, gilt f≤3 nach §2. Somit ist die Kapazität höchstens 17+5+3=25. Selbst die schwächere Schranke f≤4 wäre ausreichend. Bei einer nichtdefekten Ausnahmegeraden E bleibt außerhalb der Vereinigung höchstens 17−(6+8−1)=4 Dimensionen. Acht nichtdefekte reguläre Geraden brauchen mindestens 16 Markierungen außerhalb E, aber die Kapazität dort ist höchstens 6+8=14 (defekte Gerade und übrige Blöcke). Zwei nichtdefekte Ausnahmegeraden zusammen mit der defekten kosten mindestens 6+8+8−(1+1+2)=18. Auch dieser Fall ist unmöglich.

**hergeleitet (Prosa)** — Folglich muss bei ρ=2 mindestens eine defekte Gerade regulär sein. Insbesondere muss (C14) eine gemeinsame projektive Nullstelle besitzen. Dieser Ausschluss benutzt keine Annahme an die Kollinearität von K.

### 4.2 ρ=2 und K kollinear (auch mit gemeinsamer Nullstelle)

**hergeleitet (Prosa)** — Jetzt gilt (C19). Jede defekte Gerade kostet sechs Dimensionen und hat höchstens einen Zweierblock. K hat mindestens vier verschiedene Punkte und liegt vollständig außerhalb aller defekten Geraden. Drei defekte Geraden kosten mindestens 14 Dimensionen: Bei verschiedenen paarweisen Schnittpunkten können unter den drei Schnittblöcken höchstens einer zweidimensional sein, da jede Gerade höchstens einen Zweierblock trägt; der Gesamtabzug ist höchstens 2+1+1=4. Bei Konkurrenz aller drei Geraden ist der Gesamtabzug höchstens zweimal zwei. Zusammen mit mindestens vier Trägerpunkten ergibt das mehr als 17. Also t=1 oder 2.

**hergeleitet (Prosa)** — t=2, keine nichtdefekte Ausnahmegerade. Sei j∈{0,1,2} die Dimension des gemeinsamen Schnittblocks (null bei keinem gemeinsamen Block). Die Vereinigung kostet d=12−j. Ein Zweierblock auf ihr muss für mindestens eine der beiden defekten Geraden markiert sein. Solche Markierungen sind nicht für die 24 Markierungen der acht nichtdefekten regulären Geraden verfügbar. Außerhalb der Vereinigung sind mindestens vier verschiedene Punkte von K vorhanden, also b_out≤17−d−4. Die folgenden Obergrenzen ergeben sich unmittelbar:

| j | d | Kapazität innerhalb für nichtdefekte Geraden | Kapazität außerhalb | Summe |
|---:|---:|---:|---:|---:|
| 2 | 10 | 10+2−2=10 | 7+2·3=13 | 23 |
| 1 | 11 | ≤11+2·2−2=13 | 6+2·2=10 | 23 |
| 0 | 12 | ≤12+2·2−2=14 | 5+2·1=7 | 21 |

**hergeleitet (Prosa)** — Bei j=2 ist der einzige Zweierblock der Vereinigung der gemeinsame, und beide defekten Geraden verbrauchen dort eine Markierung. In den anderen Zeilen gilt allgemein Kapazität ≤d+b_inside, weil mindestens eine Markierung je Zweierblock verbraucht wird; die Tabellenschranken sind auch bei weniger Zweierblöcken gültig. Keine Summe erreicht 24.

**hergeleitet (Prosa)** — t=2, mit nichtdefekter Ausnahmegerade E. Falls E=L₀ (Trägergerade von K), ist E von den beiden defekten Geraden auf Blockebene disjunkt: (C18) hat deren Schnittpunkte mit L₀ als Y-Blockpunkte ausgeschlossen. Die Kosten sind mindestens 10+8=18. Falls E≠L₀, liegen mindestens drei Punkte von K außerhalb der drei betrachteten Geraden. Für j=2 kann E die Vereinigung der beiden defekten Geraden in höchstens zwei Dimensionen schneiden: Es trifft entweder den gemeinsamen Zweierblock oder höchstens je einen Einerblock. Daher kosten die drei Geraden mindestens 10+8−2=16. Bei j=1,0 sind die Kosten mindestens 11+8−4=15 bzw. 12+8−4=16. In allen Fällen erhöhen die drei äußeren Trägerpunkte die Kosten über 17.

**hergeleitet (Prosa)** — t=1, keine nichtdefekte Ausnahmegerade. Die neun nichtdefekten Geraden brauchen 27 Markierungen. Ist die defekte Gerade unmarkiert, gilt b≤5 und f≤3, also reicht die Kapazität nicht. Hat sie eine Markierung, gilt b≤1+5=6 und f≤4 (denn f=5 würde auf jeder Geraden zwei Markierungen erzwingen). Damit ist die Gesamtkapazität höchstens 27, während jetzt einschließlich der defekten Geraden 28 Markierungen nötig sind.

**hergeleitet (Prosa)** — t=1, genau eine nichtdefekte Ausnahmegerade E. Die acht anderen nichtdefekten regulären Geraden brauchen mindestens 16 Markierungen außerhalb E. Falls E=L₀, ist die Vereinigung disjunkt und kostet 14; außerhalb verbleiben drei Dimensionen. Die Kapazität außerhalb E ist höchstens 8+5=13. Falls E≠L₀, schreibe j∈{0,1,2} für die Schnittblockdimension von E mit der defekten Geraden. Außerhalb beider Geraden verbleiben 3+j Dimensionen mit mindestens drei verschiedenen Trägerpunkten; folglich höchstens j Zweierblöcke. Die Kapazität dort ist höchstens 3+3j. Auf der defekten Geraden außerhalb E beträgt die Kapazität bei j=0 höchstens 8, bei j=1 höchstens 7, bei j=2 höchstens 4 (der einzige mögliche Zweierblock ist dann der Schnittblock). Die jeweiligen Summen 11,13,13 sind sämtlich kleiner als 16.

**hergeleitet (Prosa)** — t=1, mindestens zwei nichtdefekte Ausnahmegeraden. Wähle zwei, E₁,E₂. Ist eine L₀, ergibt die Blockdisjunktheit mit der defekten Geraden Kosten von mindestens 6+8+8−(0+2+2)=18. Sind beide verschieden von L₀, kosten die drei Geraden mindestens 17: Bei verschiedenen Schnittpunkten ist der Abzug an der defekten Geraden höchstens drei (nur ein Zweierblock möglich), zwischen E₁,E₂ höchstens zwei; bei Konkurrenz ist der Abzug höchstens vier. Mindestens zwei der vier Trägerpunkte liegen außerhalb der drei Geraden. Das erhöht die Kosten über 17.

**hergeleitet (Prosa)** — Damit ist ρ=2 mit kollinearem K ausgeschlossen. Zusammen mit (C16) folgt: Ein verbleibender ρ=2-Zweig braucht mindestens fünf Trägerpunkte, die nicht alle kollinear sind, und eine gemeinsame projektive Nullstelle von (C14). Der Fall ρ=3 braucht ebenfalls mindestens fünf nichtkollineare Trägerpunkte, hat aber keine solche Nullstelle.

## 5. Rang eins: Einzeldefekt und rein außergewöhnliche Defektgeraden

### 5.1 Genau eine defekte Gerade

**hergeleitet (Prosa)** — Sei ρ=1,t=1. Ist die defekte Gerade eine Ausnahmegerade, kostet sie sieben Dimensionen, trägt höchstens eine Markierung und höchstens einen Zweierblock. Ohne nichtdefekte Ausnahmegerade sind 27+m_L Markierungen nötig. Bei m_L=0 gilt b≤5 und f≤3, Kapazität höchstens 25. Bei m_L=1 gilt b≤6 und f≤4, Kapazität höchstens 27 statt 28. Bei genau einer nichtdefekten Ausnahmegeraden E benötigen acht nichtdefekte reguläre Geraden mindestens 16 Markierungen außerhalb E. Sei j die Schnittblockdimension der defekten Geraden mit E. Für j=0,1,2 bleiben außerhalb beider Geraden 2+j Dimensionen mit Kapazität höchstens 4,5,8. Auf der defekten Geraden außerhalb E ist die Kapazität höchstens 9,8,5 (bei j=2 ist der einzige mögliche Zweierblock im Schnitt). Die Summen sind 13,13,13. Zwei nichtdefekte Ausnahmegeraden zusammen mit der defekten kosten mindestens 7+8+8−5=18; bei Konkurrenz ist der Abzug sogar höchstens vier. Alle Fälle sind unmöglich.

**hergeleitet (Prosa)** — Sei nun die einzige defekte Gerade L regulär. Sie trägt genau zwei Markierungen. Bei zwei nichtdefekten Ausnahmegeraden verbleiben außerhalb deren Vereinigung höchstens drei Dimensionen mit Kapazität fünf. Schon die sieben weiteren nichtdefekten regulären Geraden brauchen mindestens je eine Markierung außerhalb, also sieben. Drei nichtdefekte Ausnahmegeraden sind wie in §2 unmöglich. Bei genau einer nichtdefekten Ausnahmegeraden E benötigen acht nichtdefekte reguläre Geraden mindestens 16 Markierungen außerhalb E, die defekte mindestens eine, insgesamt 17. Außerhalb E gibt es neun Dimensionen mit Kapazität höchstens 17; Gleichheit erfordert vier dortige Zweierblöcke mit je vier Markierungen und einen Einerblock. Aber vier vierfach markierte Punkte decken durch ihre Büschel alle zehn Geraden ab (§2). E geht durch keinen dieser vier Punkte. Widerspruch.

**hergeleitet (Prosa)** — Es bleibt t=1 mit ausschließlich regulären Geraden. Die Markierungszahl ist 29. Nach §2 sind f=5 (Kapazität 27) und f≤3 (Kapazität höchstens 28) ausgeschlossen. Somit f=4,b=8 und die Kapazität (C11) ist vollständig ausgeschöpft. Es gibt acht Zweierblöcke, davon vier vierfach und vier dreifach markiert, sowie einen einfach markierten Einerblock.

**hergeleitet (Prosa)** — Jetzt kommt die Operatorinformation zu k hinzu. Bei einer nichtdefekten regulären Geraden L' besteht U_L' aus der direkten Summe ihrer drei markierten Linien. Der Pfad (19) wird in diesen drei Quadratrichtungen interpoliert. Die Koeffizientenquadrik einer Markierung P hat als ihre zwei verschiedenen projektiven Nullstellen die Parameterwerte der anderen beiden Markierungen. Ihr Wert bei (1:0) ist nicht null: Das a_ω der Ω-Stelle ist nach FE kein Y-Punkt, insbesondere keine der anderen Markierungen. Daher ist der markierte Vektor in X_P ein gemeinsamer Eigenvektor von T_P,N_P, und seine Eigenwerte sind die beiden nichtkonstanten Koeffizienten der bei (1:0) auf eins normierten Quadrik. Verschiedene Markierungen derselben nichtdefekten regulären Geraden haben verschiedene solche Koeffizientenpaare, weil ihre Nullstellenpaare verschieden sind. Diese Feststellung braucht keine Kommutativität von T,N auf einem beliebigen Block.

**hergeleitet (Prosa)** — Alle Blöcke in K liegen außerhalb L, also sind ihre sämtlichen Markierungen nichtdefekt. Auf einem Zweierblock in K gibt es mindestens drei verschiedene markierte Linien; T_P und N_P erhalten diese drei verschiedenen eindimensionalen Unterräume. Ein Endomorphismus eines zweidimensionalen Raums mit drei verschiedenen Eigenlinien ist skalar (wähle zwei als Basis, die dritte hat beide Koeffizienten ungleich null). Also sind beide Operatoren auf solchen Blöcken skalar, und auf dem Einerblock ohnehin. Wegen ρ=1 und k_P≠0 haben alle Blöcke in K dieselben skalaren Paare (τ,η). Keine nichtdefekte Gerade kann zwei Markierungen aus K tragen, nach dem vorherigen Absatz. Die Markierungszahlen der K-Punkte summieren sich deshalb zu höchstens neun (die neun nichtdefekten Geraden).

**hergeleitet (Prosa)** — K enthält mindestens drei Punkte. Enthielte K vier, wären mindestens drei Zweierblöcke darunter, insgesamt also mindestens 3·3+1=10 Markierungen, Widerspruch. Somit hat K genau drei Punkte, kollinear auf einer Trägergeraden L₀. Nach (C16) haben die drei k-Komponenten als letzten Faktor dieselbe Richtung, die quadrierte Normale n₀^[2] von L₀. Der außerhalb L liegende Pfadanteil O_L in (C17) ist daher eine nichtnullige Linie

\[
O_L=F(Q^2\otimes n_0^{[2]}),\qquad Q=L\cap L_0.
\tag{C20}
\]

**hergeleitet (Prosa)** — Da L≠L₀, ist die Projektion von O_L modulo Fn^[2] nicht null, und entspricht der quartischen Auswertungsrichtung bei Q. Diese Richtung liegt im projizierten Bild von X_L: Wie in §3.2 enthält X_L⊕O_L den ganzen U_L und hat nach (C10), (C13) dieselbe Projektionsrangzahl wie X_L. L hat zwei Markierungen, also höchstens zwei Zweierblöcke; daneben gibt es im ganzen System nur einen Einerblock. Folglich k_L≤3. Unabhängigkeit von bis zu fünf quartischen Auswertungen erzwingt, dass Q tatsächlich ein beitragender Blockpunkt auf L ist. Er kann kein Zweierblock sein, da ein solcher den ganzen Raum Q²⊗(Q^[2])^⊥ enthielte, insbesondere O_L, entgegen der direkten Blockzerlegung und Q∉K. Somit ist Q der einzige Einerblock und liegt außerhalb K. Sein Projektionsbild modulo Fn^[2] ist nicht null, also ist er auf L nicht markiert.

**hergeleitet (Prosa)** — Daher bestehen die drei K-Punkte aus Zweierblöcken. Jeder hat mindestens drei Markierungen und keine nichtdefekte Gerade kann zwei davon tragen. Mit höchstens neun nichtdefekten Geraden folgt: Jeder hat genau drei Markierungen, und die neun nichtdefekten Geraden werden genau von ihren drei Büscheln abgedeckt. Jeder der vier vierfach markierten Punkte liegt außerhalb K. Er kann auf höchstens drei dieser neun Geraden liegen, da durch ihn und jeden der drei K-Punkte höchstens eine Gerade geht. Seine vierte Markierung muss daher auf L liegen. Das verlangt vier Markierungen auf L, die aber genau zwei besitzt. Widerspruch.

**hergeleitet (Prosa)** — Damit ist bei ρ=1 genau eine defekte Gerade ausgeschlossen. Neben der reinen Markierungskapazität war für den scharfen Fall b=8,f=4 die Gleichheit der skalaren Operatorpaare auf K und die Interpolation der drei markierten Quadratrichtungen notwendig.

### 5.2 Alle defekten Geraden sind Ausnahmegeraden

**hergeleitet (Prosa)** — Sei weiterhin ρ=1. Angenommen, alle defekten Geraden sind Ausnahmegeraden, also je Kosten sieben und höchstens ein Zweierblock. Drei solche Geraden kosten mindestens 21−4=17 (dieselbe Schnittrechnung wie in §4.2); der mindestens dreipunktige Träger K liegt außerhalb, Widerspruch. Der Fall t=1 wurde gerade ausgeschlossen. Für t=2 sei j die Schnittblockdimension, d=14−j. Ohne nichtdefekte Ausnahmegerade benötigen acht nichtdefekte reguläre Geraden 24 Markierungen. Wie in §4.2 muss mindestens eine Markierung pro Zweierblock der Vereinigung für die defekten Geraden abgezogen werden; bei gemeinsamem Zweierblock sogar zwei. Außerhalb liegen mindestens drei K-Punkte. Damit ergeben sich die Obergrenzen:

| j | d | innen für nichtdefekte Geraden | außen | Summe |
|---:|---:|---:|---:|---:|
| 2 | 12 | ≤12+2−2=12 | ≤5+2·2=9 | 21 |
| 1 | 13 | ≤13+2=15 | ≤4+2·1=6 | 21 |
| 0 | 14 | ≤14+2=16 | ≤3 | 19 |

**hergeleitet (Prosa)** — Bei einer nichtdefekten Ausnahmegeraden E (Kosten acht) ist j=2 unmöglich: Schnitt mit der Vereinigung höchstens zwei, Kosten mindestens 12+8−2=18. Bei j=0 kosten die drei Geraden mindestens 14+8−4=18. Bei j=1 kosten sie mindestens 13+8−4=17, Gleichheit verlangt zwei zweidimensionale Schnittblöcke mit E, die einzigen möglichen Zweierblöcke der beiden defekten Geraden. Das Budget ist verbraucht; außerhalb E liegen nur Einerblöcke, Gesamtdimension neun. Keine weitere Ausnahmegerade kann hinzukommen, da sie die Vereinigung der drei Geraden höchstens in 2+2+2=6 Dimensionen schneidet, aber acht (nichtdefekt) benötigt. Sieben nichtdefekte reguläre Geraden verlangen jeweils mindestens zwei Markierungen außerhalb E, also 14 statt höchstens neun. Widerspruch.

**hergeleitet (Prosa)** — Bei ρ=1 ist somit t≥2 notwendig, und mindestens eine defekte Gerade ist regulär. Die beiden gemeinsamen Parameterwerte aus (C14) müssen auf jeder solchen regulären Geraden als deren zwei Markierungen vorkommen.

## 6. Was an der vollständigen Zählung noch fehlt

**hergeleitet (Prosa)** — Die obigen Ausschlüsse geben die folgenden Restklassen für u_Ω=7. Bei ρ=1 sind mehrere defekte Geraden möglich, darunter reguläre Geraden mit genau zwei gemeinsamen markierten Parameterwerten. Bei ρ=2 muss K nichtkollinear sein (mindestens fünf Punkte), und mindestens eine defekte Gerade ist regulär; alle regulären defekten Geraden haben genau eine Markierung, zum selben gemeinsamen Parameterwert. Bei ρ=3 muss K ebenfalls mindestens fünf nichtkollineare Punkte enthalten; alle defekten Geraden sind regulär und haben keine Markierung. In diesem letzten Fall darf ihr Blockaufwand d_L nach den bisher erhaltenen lokalen Zahlen sogar null sein. Das ist der wesentliche Verlust gegenüber Astras vollständiger Inzidenz.

**offen** — Die bloße Ersetzung von 30 durch 30−ρt in der Kapazität (C11) für den Fall ohne Ausnahmegeraden schließt diese Klassen nicht aus. Beispielsweise verlangt die skalare Markierungsrechnung bei ρ=3,t=10 keine Markierung; die Zahlengleichungen (C9), (C10), (C13) lassen formal d_L=k_L=0 für alle diese Geraden zu. Das ist *keine* Realisierung der Tensoren oder des Operatorensystems. Es zeigt nur, weshalb die lokale Zählung ohne weitere Kopplung nicht denselben Widerspruch wie bei D=0 liefert. Insbesondere darf man D⁺ nicht durch D ersetzen: Aus k∈ker B folgen π₀Tk=π₀Nk=0, nicht aber ohne Weiteres Tk,Nk∈ker B.

**hergeleitet (Prosa)** — Ein zusätzlicher notwendiger globaler Test für eine nächste Rechnung: Für jede defekte Gerade muss mit denselben drei Vektoren k,Tk,Nk gelten

\[
\operatorname{pr}_{K}(x^2 z_\omega+xy l_\omega+y^2 n_\omega^{\rm row})
=s_\omega(A_{n_\omega}|_{X_K})^{-1}K_2(x,y).
\tag{C21}
\]

**hergeleitet (Prosa)** — Auf jedem Block P∈K sind die projizierten drei Pfadkoeffizienten aller defekten Geraden damit proportional zu demselben Tripel (k_P,T_Pk_P,N_Pk_P), mit *demselben* Skalierungsfaktor s_ω/n_ω(P) für alle drei. Insbesondere hat bei ρ=2 die einzige gemeinsame Parameter-Nullstelle auf allen regulären defekten Geraden denselben Wert in ihren jeweiligen Rohrahmen. Eine neue Kontrolle sollte (C21) und die Eigenbasis von (23) zusammen mit den quartischen Projektionen aus (C10) benutzen, nicht nur die Markierungszahlen. Die zusätzliche Rangbedingung (26) der Hauptgrundlage ist auch für A₉ verfügbar, da die rationale Unabhängigkeit in §1.3 dort gilt: Die z_ω-Projektionen müssen jeden einzelnen X_P aufspannen. Insbesondere ist ein Block außerhalb aller Rohgeraden, sofern vorhanden, notwendigerweise ein Einerblock in K (alle z_ω-Projektionen sind dort proportional zu k_P). Diese Bedingung wurde in den bisherigen Ausschlüssen nicht benötigt.

**offen** — Ein möglicher nächster Hebel ist die gemeinsame Nullstelle aus (C14): Im Rang-eins-Zweig gibt es zwei, im verbleibenden Rang-zwei-Zweig eine. Eine globale Scherung zu einem solchen Parameter trifft auf allen regulären defekten Geraden gleichzeitig eine markierte Y-Richtung. Die Auswirkungen dieser simultanen Spezialisierung auf Brent, die Eigenbasis und den affinen Rahmen müssen aber noch abgerechnet werden. Eine bloße Kollision von Ω- und Y-Punkten bei einem speziellen Parameter ist kein Widerspruch zur generischen FE-Voraussetzung.

## 7. Bilanz

| Gegenstand | Befund | Marke |
|---|---|---|
| (A) u_Ω≤m−1 | Stimmt; (C4)–(C5), jedes gepaarte Ω-Element liegt in B(ker π₀) | hergeleitet (Prosa) |
| (B) dim D≤m−1−u_Ω und A_n z∈D | Stimmt; (C5)–(C6) | hergeleitet (Prosa) |
| Astra §1, vollständige Inzidenz | Markierungsrang und Kapazitätsrechnung stimmen; u_Ω≤7 | hergeleitet (Prosa) |
| u_Ω=7, dim D=1 | Exakte lokale Defektabrechnung (C13) und gemeinsame Vektorquadrik (C14) | hergeleitet (Prosa) |
| ρ=1, genau eine defekte Gerade | Widerspruch, auch im scharfen Kapazitätsfall 29 | hergeleitet (Prosa) |
| ρ=1, alle defekten Geraden außergewöhnlich | Widerspruch durch Dimensions- und Markierungskosten | hergeleitet (Prosa) |
| ρ=1, t≥2, mindestens eine reguläre Defektgerade | Nicht ausgeschlossen | offen |
| ρ=2, keine gemeinsame Nullstelle oder keine reguläre Defektgerade | Widerspruch (§4.1) | hergeleitet (Prosa) |
| ρ=2, K kollinear | Widerspruch (§4.2), auch mit gemeinsamer Nullstelle | hergeleitet (Prosa) |
| ρ=2, K nichtkollinear, gemeinsame Nullstelle | Nicht ausgeschlossen | offen |
| ρ=3, K kollinear | Widerspruch zu (C18) | hergeleitet (Prosa) |
| ρ=3, K nichtkollinear | Nicht ausgeschlossen | offen |
| Ziel u_Ω≤6 | Kein vollständiger Ausschluss von u_Ω=7 | offen |
