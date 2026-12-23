Außerhalb der Stufen, ungeprüft, kein Status.

# E₁₁: Drei rechte Koordinaten und primitive Geradennormalen statt großer Endtests

Dot (ChatGPT), 23.12.2026. Auftrag: erkundung/char2-allgemein/auftrag-chatgpt-e11-endtests-kurz.md. **Lesestand:** [448ff19f4bd9237bd104378a8e3f897245e8a78d](https://github.com/Justus42/matmul-rank-n2m/commit/448ff19f4bd9237bd104378a8e3f897245e8a78d), Merge #1991, erster Commit auf der ersten Elternlinie von main mit dem Auftrag (Seiteneinstieg d37b916185387c5000fa1a0d9cf164148f54287d). Nur gelesen, keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Astra §5.1: sämtliche 117 Paare, der Normalentest und die 48 Pfadebenen entfallen.** Eine Projektion auf drei rechte Koordinaten, gefolgt von einem 12-dimensionalen Quotienten, benötigt drei unabhängige Zielvektoren; die erlaubten Produkte spannen höchstens zwei Dimensionen auf. | hergeleitet + nachgerechnet (27 sehr kleine Zertifikate, je zwei 12-Bit-Zeilen) | der Rang-eins-Sonderfall bei u=2, nach Astras Reduktion auf \(R=(X,Y,0,0)\), \(P=(1,1,0)\) |
| **Astra §6: beide Flachlisten entfallen.** Jede rohe binäre Rahmengruppe mit X-Rang ≤2 hat unabhängige Momentenspalten, außer sie liegt auf einer einzigen binären Fano-Geraden. Dort sind jede drei augmentierten Rohspalten unabhängig. | hergeleitet; exakte Polynomarithmetik zusätzlich nachgerechnet | die Momentenbedingungen aus Astra §6 bei u≤1 |
| Beide Endtests ersetzt; keine neue Liste von F₂-Algorithmen und kein generischer GF(1024)-Rangtest erforderlich. | hergeleitet / nachgerechnet | E₁₁ (11,21), **nur** die beiden Endtests; vorgelagerte Rahmen-, Träger- und Fehlerlemmata weiterhin nötig | 

**Für Opus:** Der Abschnitt 2 ist als extrem kleiner Finite-Check geeignet; die Zertifikate sind explizite Spannen, keine Rank-Solver-Aussagen. Abschnitt 3 ist ein Handbeweis. Für u=2 braucht man weiterhin die globale Fallanalyse aus Astra §5, bis die gemeinsame Rang-zwei-Relation samt fester Trägerform vorliegt. Für u≤1 braucht man weiterhin den Annullator-Eingang und die spätere E₁₁-Schlussrechnung, nicht aber die beiden Flachaufzählungen. Eine vollständige Lean-Formalisierung der E₁₁-Kette wird hier nicht behauptet.

## 1. Eingänge und Verhältnis zur Architektur

**Übernommen.** Quelle A = erkundung/a10-a12/codex-astra-e11-c12-f2.md, §§1–7. Quelle O = erkundung/char2-allgemein/opus-lean-e11-festigkeit.md (#1986). O gibt die feste symmetrische Matrix (IsConstMat), Rang eins, den festen Träger j, Dtr_eq_carrier, carrier_span_U und carrier_unique bereits in Lean an. O nennt A §5 ab der Zählung \(l\le5+b\), die Fallanalyse r=2/3 und §5.1 als noch zu formalisierende Abschnitte. Mein Ersatz setzt **hinter** der Prosa-Reduktion in A §5 an; diese vorgelagerte Reduktion wird nicht neu hergeleitet.

**Übernommen.** Im Zweig u=2 gilt \(J=HP_1\) (Dimension 11), \(S=HP_2\) (Dimension 21). Die einzige lineare H-Relation R erzeugt die quadratischen Relationen (vgl. A §4, der H-Quadrikpreis G3 in chatgpt-f2-architektur.md §1.2 liefert dieselbe kleine Präsentation). Die festen rechten Y-Punkträume und der feste Träger aus O/der Architektur §2.3 sind die Grundlage dafür, in A §5.1 feste binäre rechte Funktionale j und die Koordinaten der zwei Abbildungen \(B_1,B_2\) zu wählen. Ich brauche keine zusätzliche ungeprüfte Behauptung über H-Festigkeit. Die neue Rechnung ist Bildraum-Kompression: Statt den gesamten Fünfkoordinaten-Produktrang zu testen, quotientiert man direkt auf drei benötigte Zielrichtungen.

Für §6 übernehme ich A's Annullator F, dessen gebundene Rangbedingungen und Momentenabhängigkeit. Die alte Rechnung selbst wird nicht benutzt. Insbesondere wird nicht die spätere E₁₁-Schlussrechnung in chatgpt-e11-f2-letzter-datensatz.md ersetzt, sondern nur ihre Vorbedingung der Fano-Geradenlage.

## 2. Ansatz I: §5.1 mit drei rechten Koordinaten

### 2.1 Die kleine Projektion

**Übernommen.** A §5 und §5.1 bis zu den fünf rechten Pfadkoordinaten. Normalisiere in ursprünglichen binären Außenkoordinaten den Relations-Nullpunkt zu \(C=(0,0,1)\) und den Trägerpunkt zu \(P=(1,1,0)\). Die festen rechten Funktionale des Trägers j und die relevanten Einträge der zwei festen H-Abbildungen seien wie in A
\[
 T_1=Pj+fB_1,\qquad T_2=Pj+gB_2,\qquad f,g\ne0.
\]
\(B_1\) hat erste Koordinate null und ist auf Y nur an X=0 getragen; \(B_2\) hat zweite Koordinate null und ist auf Y nur an Y=0 getragen. j ist auf Y nur an P getragen. A leitet die Unabhängigkeit der fünf rechten Formen her; hier werden lediglich drei von ihnen benutzt:
\[
j,\qquad b=(B_1)_Y,\qquad c=(B_2)_X.
\]
Diese drei sind also unabhängig. In den folgenden Gleichungen sind \(x,y,z'\) die **rohen binären linearen Formen in den zwei inneren Variablen** des linken Ω-Pfades (A §5.1), \(J,B,C'\) die entsprechenden Formen der rechten Koordinaten \(j,b,c\). Die rechtsseitige Reihenfolge ist die getauschte Pfadreihenfolge (q,p). Zur Vermeidung einer Namenskollision ist \(C'\) eine rechte Pfadform, nicht der Punkt C und nicht der Polynomraum C.

**Hergeleitet.** Betrachte die lineare Projektion des Produktspanns (nicht des quadratischen Pfadspanns)
\[
 \Phi(\alpha\otimes\beta)
  =\big((x+y)\otimes J,\ x\otimes B,\ y\otimes C'\big)
  \in (F_2^2\otimes F_2^2)^3 .
\tag{1}
\]
Dies bedeutet: für die drei rechten Funktionale j,b,c wird jeweils die linke Außenform X+Y, X, Y kontrahiert. Der Zielraum ist 3×4=12-dimensional. Die Ausgangsproduktsummen für alle Ausgaben der Matrixmultiplikation müssen nach Projektion mindestens die drei Vektoren
\[
(d,0,0),\quad (0,d,0),\quad (0,0,d),\qquad
 d=s\otimes t+t\otimes s
\tag{2}
\]
enthalten (getauschte rechte Pfadreihenfolge). Sie sind unabhängig: Wähle zu den drei unabhängigen rechten Funktionalen jeweils einen dualen rechten Eingabe-/Ausgabekoordinatenvektor, der nur eines der Funktionale trifft; wähle dazu einen linken Außenvektor mit Nichtnullwert unter der jeweiligen Außenform. Alternativ ist das die elementare Projektion der drei entsprechenden Ausgabescheiben in A's Produktraumtest. Jede Außenform ist nicht null. Dass X+Y, X, Y zusammen linear abhängig sind, ist dabei belanglos, denn die drei rechten Funktionale sind unabhängig.

Auf Y verschwindet (1) **immer**: j ist nur an P getragen, wo X+Y=0; b nur auf X=0; c nur auf Y=0. Somit muss der ganze dreidimensionale Zielraum (2) durch die projizierten Ω-Produkte erreicht werden.

### 2.2 Welche Ω-Produkte überhaupt etwas beitragen

**Hergeleitet aus den übernommenen T₁,T₂-Gleichungen.** Auf Ω sind die beiden T-Werte parallel zum linken Wert, also durch Vergleich ihrer ersten zwei Koordinaten:
- Ist x=0, dann J=0 wegen der ersten Koordinate von \(T_1\); \(gC'=0\) wegen der ersten Koordinate von \(T_2\). Somit (1)=0. Analog bei y=0.
- Sind x,y nicht null und x=y, dann \(B=C'=0\) durch A's Quotientenformel; (1)=0.
- Sind x,y verschieden und nicht null, aber J=0, so sind ebenfalls B=C'=0. Wieder (1)=0.

Nur der Fall x,y verschieden und nicht null, J≠0 kann beitragen. Setze \(r=x+y\ne0\). Dann sind auch B,C' nicht null und
\[
 f=\frac{rJ}{xB},\qquad
 g=\frac{rJ}{yC'}.
\tag{3}
\]
Dies folgt direkt aus \(x f B=(x+y)J,\ y g C'=(x+y)J\). Der generische innere Parameter macht die Gleichungen zu Identitäten rationaler homogener Funktionen. Die Formen x,y,r,J,B,C' liegen in der Dreiermenge \(\{s,t,s+t\}\), mit s,t unabhängigen binären inneren Variablen. Insbesondere ist kein Rechnen in GF(1024) erforderlich. Eindeutige Faktorisierung der drei nichtassoziierten linearen Polynome erlaubt es, f,g als **signed exponent triples** (Summe null) darzustellen. Wenn man s=1 dehomogenisiert, bleibt die Exponentengleichheit äquivalent, da die Gesamtexponenten jeweils null sind und der s-Exponent deshalb aus den beiden anderen folgt.

Gibt es keine solche Ω-Stelle, so ist der projizierte Produktraum null, Widerspruch zu (2). Andernfalls wähle irgendeine solche Stelle und nenne **deren** x,y nun s,t. Das ist nur die Wahl einer Basis der zwei inneren linearen Formen, über F₂ invertierbar; die Rangfrage und (1) ändern sich dadurch bis auf invertierbare Koordinatenwechsel. Jetzt hat der Saatdatensatz
\[
 x=s,\quad y=t,\quad r=s+t,\qquad J=j_0,\ B=b_0,\ C'=c_0
\]
mit \(j_0,b_0,c_0\in\{s,t,s+t\}\). Diese unteren Indizes sind hier nur Labels, insbesondere ist b₀ **nicht** der b₀ des Scherrahmens. Aus (3) sind sowohl f als auch g damit fest. Es bleiben exakt 27 Möglichkeiten für diese Saatlabels. Sämtliche anderen passenden Ω-Stellen erfüllen dieselben Exponentengleichheiten (3) in dieser Basis. Wir brauchen weder Astras Beweis der Existenz eines exotischen Typs aus dem Normalenrang sechs noch den Normalenrangtest danach, denn die Nichtnullforderung folgt bereits aus (2).

### 2.3 Das 27-Fälle-Zertifikat

**Nachgerechnet — rein binärer endlicher Test.** Nummeriere die drei Formen als 1=s, 2=t, 3=s+t (binäre Zweibit-Codes). Die Addition der Formen ist bitweises XOR.

Schreibe \(e_i\) für die drei Standardeinheitsvektoren in \(\mathbb Z^3\). Für jedes Saattripel (j,b,c) in \(\{1,2,3\}^3\) setze
\[
 F=e_3+e_j-e_1-e_b,\qquad G=e_3+e_j-e_2-e_c.
\]
Für jede mögliche weitere Stelle (x,y,J,B,C') mit allen fünf Labels ungleich null und x≠y, teste nur
\[
e_{x\mathbin{\mathrm{xor}}y}+e_J-e_x-e_B=F,\qquad
e_{x\mathbin{\mathrm{xor}}y}+e_J-e_y-e_{C'}=G .
\tag{4}
\]
Ihre 12-Bit-Zeile ist die Verkettung
\[
 {\tt row}={\tt tensor}(x\mathbin{\mathrm{xor}}y,J)
       \;|\;({\tt tensor}(x,B)\ll4)
       \;|\;({\tt tensor}(y,C')\ll8),
\]
wobei tensor(a,b) die zwei Bits von a mit den zwei Bits von b als 4-Bit-Tensor verbindet, niederwertige Bits zuerst. Beispiel: tensor(1,2)=2, tensor(2,1)=4; die getauschte Diagonale hat Code 6. Die drei Ziele in (2) haben die Codes 006, 060, 600 (hexadezimal).

Für jeden Saatfall genügen die unten angegebenen zwei 12-Bit-Zeugen v,w. **Die exakte Prüfbehauptung ist lediglich, dass jede Zeile, die (4) erfüllt, in \(\{0,v,w,v\mathbin{\mathrm{xor}}w\}\) liegt.** Das beweist Rang ≤2 ohne Gauß-Elimination. w=000 bedeutet, dass sogar Rang ≤1 genügt. Die Tabelle steht in short.py als Literale; der Prüfer rechnet alle \(6\cdot3^3=162\) weiteren Labels pro Saatfall vollständig durch. (x=0, y=0, x=y und J=0 sind bereits nach §2.2 erledigt.) Keine Feldapproximation und kein Normalen-/Pfad-Unterraumtest.

| j | b | c=1: (v,w) hex | c=2: (v,w) hex | c=3: (v,w) hex |
|---:|---:|---|---|---|
|1|1|415,82a|815,000|c15,000|
|1|2|245,425|825,000|a43,c25|
|1|3|435,453|835,853|c35,c53|
|2|1|41a,000|81a,000|a1c,c1a|
|2|2|24a,42a|415,82a|a2c,c2a|
|2|3|25c,43a|83a,000|a3c,c3a|
|3|1|41f,000|81f,000|c1f,000|
|3|2|24f,42f|82f,000|c2f,000|
|3|3|43f,000|83f,000|415,82a|

Nachgerechnet: 13 Saatfälle besitzen genau eine verschiedene zulässige Bildzeile, 11 haben zwei, 3 haben drei; im letzten Fall ist die dritte genau die XOR-Summe der beiden anderen. Die drei Saatfälle mit drei Zeilen sind genau j=b=c, und alle ergeben denselben Raum. Auch das ist anschaulich: Dann f=(s+t)/s, g=(s+t)/t; für x=s,y=t läuft J=B=C' durch die drei Formen, und die Bildzeile ist linear in J. Die übrigen Fälle haben höchs­tens zwei Zeilen. Die expliziten Zertifikate vermeiden, diese intuitive Klassifikation in Lean einzeln herleiten zu müssen.

**Hergeleitet.** Rang höchstens zwei widerspricht den drei unabhängigen Zielvektoren (2). Damit fällt der Rang-eins-Sonderfall vollständig unter den übernommenen Eingängen aus A §5.1. Die alte Fünfkoordinatenrechnung mit 117 Paaren, 33 Normalenfällen, 48 Pfadebenen und den fehlenden Ausgabedimensionen 2/3/4 ist entbehrlich. Der Test macht sogar keine Annahme mehr an z', die beiden Z-Rechtskoordinaten, die Normalenspalten oder die globale Pfadrangschranke.

### 2.4 Lean-Zuschnitt

**Empfehlung (vermutet).** Die mathematische Projektionsabbildung (1) auf drei \((\mathrm{Fin}\ 2\to F_2)\otimes(\mathrm{Fin}\ 2\to F_2)\)-Blöcke sollte wesentlich kleiner sein als der vollständige Produktraum von A. Danach nur:

1. Kodierung der drei Nichtnullformen als Fin 3 oder Fin 4 mit Nichtnullbedingung.
2. Lemma über Exponenten von Quotienten homogener Produkte. Man kann stattdessen (4) direkt aus Multimengengleichheit der vier Faktoren auf beiden Seiten der kreuzmultiplizierten Gleichungen gewinnen; keine rationalen Funktionen im endlichen Check. Binarität ist hier wesentlich.
3. Je Saatfall die endliche Behauptung mit sechs x,y-Lagen und je drei J,B,C'-Labels. Zertifikat v,w als 12-Bit-Daten. 27 einzelne kleine decide-Sätze sind möglich; kein Rangalgorithmus erforderlich. Genau 4374 zulässige oder verworfene Labelversuche vor (4), keine Dutzenden großen Matrixräume.
4. Schluss: Wenn alle Zeilen in span(v,w) liegen, ist finrank ≤2. Die drei Diagonalblöcke sind linear unabhängig.

Der Wahrheitswert des endlichen Checks wurde gerechnet; ich habe keinen Lean-Quelltext als bereits kompiliert ausgegeben.

## 3. Ansatz II: §6 über primitive Geradennormalen

### 3.1 Exakte Eingänge aus §6

**Übernommen.** A §6: Der Fall u≤1 hat \(d_\Omega=q_\Omega=1\) und den Annullator F von \(C\cap F^\Omega\) auf Ω. Nach Aufhebung der gemeinsamen Normalisierung seien die verschiedenen ursprünglichen binären Rang-zwei-Linksfaktoren Paare \(p,q\in F_2^3\), unabhängig, der rohe generische linke Wert \(X=p+tq\), die zugehörige Normale \(N=p\times q\ne0\). Hier ist t der transzendente Scherparameter, nicht der frühere Laufindex. Die Spalten \((1,X)\) des F-Trägers haben Rang höchstens u+2, und die Momentenspalten \(N\otimes(1,X)\) sind abhängig. Das ist A §6, Absätze über \(F/\lambda,a_i F\) und die Paarung mit Z; dabei werden alle gleichen ursprünglichen Faktoren gruppiert.

**Übernommen mit kurzer Wiedergabe.** Bei u=1 muss zusätzlich der Rang der X allein höchstens zwei sein (A §6): Andernfalls spannen die drei \(a_iF\) bereits den dreidimensionalen Raum \(K=Z^\perp\). Sie annullieren U, weil \(P_1 U\subseteq C\cap F^\Omega\). Dann wäre \(U\subseteq K^\perp=Z\), entgegen \(U\subseteq S,\ S\cap Z=0,\ u=1\). Bei u=0 folgt der X-Rang ≤2 unmittelbar aus der augmentierten Rangschranke. Wir brauchen also nur den Fall \(\mathrm{rk}\{X\}\le2\). Genau dies ist der entscheidende Unterschied gegenüber Astras umfassender Enumeration aller dreidimensionalen augmentierten Flachs. Die 21 Zwölfergruppen mit X-Rang drei müssen hier gar nicht klassifiziert werden.

### 3.2 Lemma über Rohwerte

**Hergeleitet.** Sei \(\mathcal T\) eine nichtleere Menge verschiedener geordneter unabhängiger Paare (p,q) über F₂, mit \(X=p+tq\). Falls die X-Rangbedingung ≤2 gilt, gilt:

- Ist der Rang der \((1,X)\) höchstens zwei, so sind die \(N\otimes(1,X)\) unabhängig.
- Sind die Momente abhängig, dann liegen alle (p,q) auf derselben binären Ebene \(d^\perp\), d≠0; es gibt höchstens sechs verschiedene solcher Rahmen. Jede drei auf dieser Ebene haben unabhängige augmentierte Rohspalten.

**Beweis (hergeleitet).**

**Vorweg:** X ist ein primitive Polynomialvektor: seine Komponenten haben keinen gemeinsamen nichtkonstanten Faktor, weil p und q unabhängig sind. Zwei verschiedene Rang-zwei-Rahmen ergeben nichtproportionale X über \(F_2(t)\). Denn proportional primitive Polynomialvektoren vom Grad eins können sich nur um eine Nichtnulleinheit von \(F_2[t]\) unterscheiden, also um 1. Dies gilt auch nach beliebiger Körpererweiterung, da eine Proportionalitätsrelation und ein Nichtnullminor zwischen Vektoren mit Einträgen in \(F_2(t)\) schon über diesem Feld entschieden werden. Bei X-Rang eins gibt es folglich höchstens einen Rahmen, also keine Momentenabhängigkeit. Sonst habe der X-Spann Rang zwei.

Wähle zwei unabhängige X und bilde ihr Kreuzprodukt. Der resultierende Normalenvektor ist ungleich null und hat Polynomgrad ≤2. Teile den gemeinsamen Polynomialfaktor heraus. Die primitive Normale schreiben wir als
\[
 d(t)=d_0+t d_1+t^2d_2\in F_2[t]^3,\qquad \deg d\le2 .
\tag{5}
\]
Ein konstanter binärer Außenbasiswechsel transformiert X linear, die Normalen kontravariant (bis auf Determinante, in F₂ gleich eins), also bewahrt er die Momentränge. Die Zugehörigkeit eines Rahmens zu dieser Ebene ist äquivalent zu vier **binären** linearen Bedingungen:
\[
d_0\cdot p=0,\quad d_1\cdot p+d_0\cdot q=0,\quad
d_2\cdot p+d_1\cdot q=0,\quad d_2\cdot q=0.
\tag{6}
\]
Nun drei kurze Fälle.

**Grad null:** d ist eine feste Nichtnullnormale. p,q liegen in d⊥, und alle N=d (die einzige Nichtnullnormale dieser Ebene über F₂). Es gibt sechs geordnete Rahmen. Nach binärem Basiswechsel in der Ebene entsprechen sie den sechs Permutationen von zwei verschiedenen Elementen der Dreiermenge \(\{s,t,s+t\}\) als Koordinatenpaar; für die Rohwerte setzt man s=1. Jede drei sind affin unabhängig. Um das direkt zu sehen, fixiere als ersten Punkt (s,t); die Differenzen zu den übrigen fünf sind
\[
(s+t,s+t),\quad (0,s),\quad (t,0),\quad
(s+t,s),\quad (t,s+t).
\]
Diese fünf Vektoren sind paarweise nicht proportional. Insbesondere die letzten beiden haben Determinante \((s+t)^2+st=s^2+st+t^2\ne0\). Die ersten drei Richtungen sind diagonal/vertikal/horizontal; die letzten beiden sind verschieden von ihnen. Jede Wahl des ersten Punktes ist äquivalent durch binären Wechsel der zwei inneren Variablen (oder dieselbe Rechnung mit zwei anderen Formen). Folglich sind jede drei \((1,X)\) unabhängig. Weil N konstant nicht null ist, ist der Momentenrang der gleiche wie der augmentierte Rang. Bei augmentiertem Rang ≤2 gibt es höchstens zwei Stellen, also unabhängige Momente. Abhängigkeit ist nur für mindestens vier der sechs Rahmen möglich. Für u=1 ist dies genau Astras verlangte Vierer- bis Sechsergruppe.

**Grad eins:** d2=0 und d0,d1 sind unabhängig; Abhängigkeit würde wegen der Primitivität unmöglich sein. Wähle d0=e₀,d1=e₁. Die Gleichungen (6) ergeben
\[
 p=(0,a,b),\quad q=(a,0,c),\qquad a,b,c\in F_2.
\]
Ist a=0, sind p,q abhängig. Bei a=1 erhalten wir die vier möglichen Rahmen
\[
 X=(t,1,b+tc),\qquad N=(c,b,1)\quad(b,c\in F_2).
\]
In der Momentenmatrix finden sich als Zeilenfunktionen u.a. \(1,b,c,b(b+tc)\). Die ersten drei sind unabhängig, die letzte ist \(b+tbc\) und fügt wegen \(t\ne0\) das Produkt bc hinzu. Die vier Auswertungen von \(1,b,c,bc\) auf dem binären Viererquadrat sind unabhängig (auswerten an 00,10,01,11). Also sind alle vier Momentenspalten unabhängig, und ebenso jede Teilmenge. Widerspruch zur erforderlichen Momentenabhängigkeit.

**Grad zwei:** d0,d2 sind nicht null, sonst hätte d einen gemeinsamen Faktor t bzw. Grad kleiner zwei. Der Koeffizientenspan von d0,d1,d2 hat Dimension mindestens zwei, sonst wäre d ein nichtkonstantes skalares Polynom mal einem konstanten Vektor, entgegen Primitivität.

Die vier linearen Bedingungen (6) sind unabhängig. Bei Koeffizientenrang drei ist dies unmittelbar. Bei Rang zwei sei \((\lambda_0,\lambda_1,\lambda_2)\ne0\) die einzige binäre Relation zwischen d0,d1,d2. Eine Abhängigkeit der vier Zeilen aus (6) mit Koeffizienten \(c_0,c_1,c_2,c_3\) würde
\[
(c_0,c_1,c_2)=a\lambda,\qquad(c_1,c_2,c_3)=b\lambda,\qquad a,b\in F_2
\]
liefern. Ist a=0,b=1, dann \(\lambda_0=\lambda_1=0\) und somit d2=0, unmöglich. Ist a=1,b=0, analog d0=0. Sind beide eins, so \(\lambda_0=\lambda_1=\lambda_2=1\); folglich \(d_0+d_1+d_2=0\), und t+1 wäre ein gemeinsamer Faktor, ebenfalls unmöglich. a=b=0 bedeutet nur die Nullrelation. Also haben (6) Rang vier.

Der binäre Lösungsraum der sechs Variablen (p,q) hat somit Dimension zwei, enthält also höchstens drei Nichtnullrahmen. Wenn drei unabhängige p,q-Paare (d.h. Rang-zwei-Stellen) vorliegen, sind es gerade die drei Nichtnullvektoren dieser Zweiermenge: \(X_3=X_1+X_2\). Zwei davon sind bereits über \(F_2(t)\) unabhängig (Primitivität). Die einzige X-Relation hat darum drei gleichlautende Koeffizienten. Ihr augmentierter erster Eintrag ist die Summe dreier gleicher Koeffizienten, null nur für Koeffizient null. Also sind die drei \((1,X)\) unabhängig, und die Momente ebenfalls. Denn eine Relation der Momente kann mit einem Dualfunktional auf den unabhängigen augmentierten Spalten einzeln auf N kontrahiert werden; jede Normale ist nonzero. Teilmengen sind ebenfalls unabhängig. Es gibt keine Momentenabhängigkeit.

Damit bleiben ausschließlich konstante Normale und mindestens vier Rahmen. Das Lemma liefert exakt die benötigte Folgerung.

### 3.3 Konsequenz für die beiden alten Flat-Tests

**Hergeleitet aus §3.1 und dem Lemma.**

| Haushaltswert | Neue Folgerung |
|---|---|
| u=0 | Rang der augmentierten Rohspalten ≤2, also unabhängige Momente. Widerspruch. Die 651 Flachs entfallen. |
| u=1 | X-Rang ≤2, Momente abhängig. Also feste binäre Normale, 4–6 Rahmen auf derselben Fano-Geraden, augmentierter Rang 3. Genau Astras Eingang in die Schlussrechnung; die 1834-Flachs-Aufzählung und die Abtrennung der 21 Zwölfergruppen entfallen. |

Die von A §6 danach benutzte Schranke für die Zahl der **tatsächlichen Ω-Stellen** auf dieser Geraden ist unverändert. Sie beruht auf dem vollständig auf dem Träger liegenden Raum K (Dimension drei), der Unabhängigkeit der zwölf Normalenspalten und dem Rang höchstens vier auf der festen Geraden; somit höchstens sieben Ω-Stellen insgesamt. Unser Lemma zählt zunächst nur *verschiedene Rahmen*, nicht Stellen mit Mehrfachbelegung. Die Multiplikitätsrechnung wird also weder behauptet noch durch den Kleintest ersetzt. Ebenso bleibt der darauf aufbauende Rang-/Fehlerkanalabschluss aus chatgpt-e11-f2-letzter-datensatz.md als separat zu formalisierender Teil nötig.

**Nachgerechnet (zusätzliche unabhängige Kontrolle, nicht Beleg für den Handbeweis).** short.py enumeriert alle primitiven binären Normalenpolynome vom Grad 0,1,2 (d0≠0; bei Grad zwei d2≠0, kein gemeinsamer Faktor t+1, und kein gemeinsamer quadratischer Faktor). Es rechnet die Momentenränge mit bruchfreier Polynommultiplikation und Gauß-Elimination, exakt über dem Bruchkörper F₂(t), ohne Wahl eines Testwerts für t. Ergebnis:

| Grad | Anzahl passender Rang-zwei-Rahmen | Momentenrang | Anzahl primitive Normalen |
|---:|---:|---:|---:|
|0|6|3|7|
|1|4|4|42|
|2|0|0|168|
|2|3|3|168|

Bei konstanten Normalen stimmen außerdem alle Dreier-Rangtests überein. Das Programm zählt keine Flachs und trifft auch keine Entscheidung auf Grund eines GF(1024)-Ergebnisses.

### 3.4 Lean-Zuschnitt

**Empfehlung (vermutet).** Ein generischer Rohrahmen wird als Paar binärer Dreivektoren repräsentiert, also Fin 3 → ZMod 2. Für Rang zwei der X erhält man d(t) mittels Kreuzprodukt zweier unabhängiger X, dann primitive Normale durch Herausziehen des ggT der drei Komponenten. F₂[t] ist ein euklidischer Ring. Die Grad-eins-Normalisierung kann durch ein invertierbares binäres 3×3-Äußeresystem erfolgen. Für Grad zwei genügt der vierzeilige Rangbeweis (6); alternativ kann man den kleinen binären Rank-4-Test aus der Regression über die 336 primitiven quadratischen Normalen als decide-Lemma verwenden, wenn das einfacher ist. Für Grad null und eins sind die konkreten 2×2- bzw. 4×4-Determinanten winzig. Keine große Flachliste erforderlich. Der doppelte Vorteil: keine Operationen auf 1834 Flachs und kein polynomiales Gradargument für GF(1024)-Spezialisierungen.

## 4. Abschluss und Abgrenzung

**Hergeleitet.** Beide gewünschten Ersetzungen liegen vor. Der Fünfkoordinaten-Angriff wird strukturell auf einen Produktquotienten mit drei benötigten Ausgabedimensionen reduziert; das kurze Zertifikat nutzt reine Exponentengleichheit und 12-Bit-XOR. Für die Flachliste genügt die Klassifikation primitiver Normalenpolynome von Grad höchstens zwei. Ich breche hier nach zwei erfolgreichen Ansätzen ab. Der Plan (44/9,50,55,94) erhält dadurch für den 55er-Baustein zwei erheblich kleinere mathematische Schritte, aber der gesamte E₁₁-Endsatz in Lean hängt weiterhin an den noch zu portierenden vorherigen bzw. nachfolgenden Eingängen. Keine neue Rangbehauptung außerhalb des erteilten Auftrags.

**Reproduktion (nachgerechnet):** ZIP mit short.py, short.out, run.sh. Voller Lauf mit gesetztem PYTHONSAFEPATH=1, Rückgabecode 0; Laufzeit 0,036 s. Alle Referenzvergleiche stimmen. Der Code ist eigenständig, verwendet nur die Python-Standardbibliothek und braucht keine Repo-Dateien oder Feldbibliotheken. Die alte Positivkontrolle von Astra und die alte Million-Fälle-Rechnung aus m19 bleiben unabhängig davon im Repo.
