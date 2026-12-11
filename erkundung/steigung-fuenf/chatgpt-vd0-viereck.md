Außerhalb der Stufen, ungeprüft, kein Status.

# ChatGPT: (VD₀), Vierecksfall in Charakteristik 2

**übernommen (Quelle)** — Antwort von ChatGPT im Abo auf den (VD₀)-Auftrag des Begleitchats vom 11.12.2026. Justus hat sie in den Begleitchat kopiert; sie ist unverändert. Utm-Anhänge in Links wurden entfernt.

---

# **Moonshot – (VD₀), Vierecksfall in Charakteristik 2**

**Ergebnis vorweg:** Den vollständigen Vierecksfall kann ich auch mit mehrdimensionalen Y-Blöcken und in Charakteristik zwei ausschließen. Die entscheidende Beobachtung ist, dass die Paarrelationen selbst die Eindimensionalität der *aktiven Blockanteile* erzwingen. Fables zusätzliche Annahme über diese Anteile wird damit entbehrlich.

**Lesestand:** `Justus42/matmul-rank-n2m`, `main`, Commit [`8db0712a928ba36002dfc0fc72bfb30037e8fa91`](https://github.com/Justus42/matmul-rank-n2m/commit/8db0712a928ba36002dfc0fc72bfb30037e8fa91).

Gelesen: `erkundung/steigung-fuenf/claude/fable-moonshot-lift-kernlemma.md`, insbesondere §§2.1–2.3, und `erkundung/steigung-fuenf/chatgpt-moonshot-operatorstarrheit-I.md`.

## **Teilfrage 1 – Ausschluss des Vierecks**

### **1.1 Eingänge**

**Übernommen (Quelle).** Es gelten \\(\Delta_A=0\\) und \\(d=0\\). Nach Moonshot I (M2) und Fable §2.1 ist der Rahmen blocktreu. Für die geometrische Blockzerlegung schreiben wir

\\[ V=\bigoplus_P X_P,\qquad X_P=P\otimes W_P. \\]

Die Operatoren \\(T,N\\) erhalten jeden Block.

Wir betrachten sechs verschiedene Rohgeraden mit Indexmenge \\(I\\) und einem zweidimensionalen Paarrelationsraum \\(R_I\\), der auf ganz \\(I\\) getragen ist. Die affine Karte und die gemeinsame innere Scherung seien wie in Fable (P5) generisch gewählt.

Sei \\(v_i\\) der normalisierte Lift des Ω-Paars zum Index \\(i\\). Weil \\(d=0\\), gilt für jede Paarrelation \\(\rho\in R_I\\)

\\[ \sum\_{i\in I}\rho_i v_i=0. \tag{V1} \\]

Ferner besitzen \\(v_i\\) und \\(z_i\\) denselben Blockträger auf der jeweiligen Rohgeraden: Die blockweisen Multiplikatoren im Lift sind außerhalb des ausgeschlossenen Punktes \\(a_i\\) nichtnullig.

### **1.2 Die Paarrelationen erzwingen die lokalen Richtungen**

**Hergeleitet (Prosa).** Wähle eine Basis \\(\rho,\sigma\\) von \\(R_I\\). Jedem Index \\(i\\) ordnen wir die projektive Richtung

\\[ [\rho_i:\sigma_i] \\]

zu. Diese ist definiert, da der Relationsraum auf ganz \\(I\\) getragen ist.

Keine solche Richtung kann dreimal auftreten: Sonst ließe sich eine nichtnullige Linearkombination von \\(\rho,\sigma\\) wählen, die an diesen drei Stellen verschwindet. Ihr Träger hätte höchstens drei Rohgeraden, im Widerspruch zu Fables Trägerargument (P5)–(P6).

Jede Richtung kommt also höchstens zweimal vor.

Nun betrachten wir einen aktiven Blockpunkt \\(P\\). Die beiden Relationen (V1) gelten auch nach Projektion auf \\(X_P\\).

- Treffen dort genau zwei aktive Rohgeraden zusammen, müssen ihre Relationsrichtungen gleich sein. Andernfalls würden beide Blockanteile verschwinden.
- Treffen dort genau drei aktive Rohgeraden mit verschiedenen Relationsrichtungen zusammen, besitzt die zugehörige Koeffizientenmatrix Rang zwei. Die drei Blockanteile müssen daher proportional sein.

Das gilt **unabhängig von der Dimension von&#x20;**\\(X_P\\).

### **1.3 Warum gerade das vollständige Viereck entsteht**

Jede Rohgerade benötigt nach (P5) mindestens drei aktive Blockpunkte. Jeder solche Punkt muss wegen (V1) von mindestens zwei der sechs Rohgeraden getragen werden.

Eine Rohgerade kann höchstens einen aktiven Zweifachpunkt besitzen: Zwei solche Punkte würden zwei weitere Geraden mit derselben Relationsrichtung verlangen.

Da es nur fünf andere Rohgeraden gibt, muss jede Gerade genau einen Zweifachpunkt und zwei Dreifachpunkte besitzen. Diese verbrauchen bereits alle fünf möglichen Schnittpartner.

Global entstehen somit vier Dreifachpunkte und drei Zweifachpunkte. Die Zweifachpunkte paaren die jeweils gegenüberliegenden Geraden; an jedem Dreifachpunkt treffen drei verschiedene Relationsrichtungen zusammen.

Das ist die Inzidenzstruktur des vollständigen Vierecks.

Insbesondere folgt aus §1.2:

\\[ \boxed{ \dim\operatorname{span} \\{(z_i)\_P:i\in I\\}\le1 \quad\text{für jeden aktiven Blockpunkt }P. } \tag{V2} \\]

Die Eindimensionalität betrifft ausschließlich die von den sechs Ω-Stellen tatsächlich benutzten Anteile. Über die restlichen Richtungen der Y-Blöcke wird nichts vorausgesetzt.

### **1.4 Der charakteristikfreie Kanalwiderspruch**

Bezeichne die vier Eckpunkte mit \\(P_1,\ldots,P_4\\). Die drei Diagonalpunkte entstehen als Schnitte gegenüberliegender Seiten.

Wähle für jeden der sieben aktiven Punkte einen nichtnulligen rechten Vektor \\(w_P\\), sodass die nach (V2) eindimensionale aktive Richtung

\\[ F(P\otimes w_P) \\]

ist.

Da jeder Lift \\(v_i\\) im Kern der affinen Kontraktion \\(\pi_g\\) liegt und genau drei aktive Blockpunkte besitzt, entsteht auf jeder Seite eine lineare Abhängigkeit der drei zugehörigen rechten Vektoren mit sämtlichen Koeffizienten ungleich null.

Für den Diagonalpunkt \\(D\_{12|34}\\) folgt insbesondere

\\[ 0\ne w\_{D\_{12|34}} \in \langle w\_{P_1},w\_{P_2}\rangle \cap \langle w\_{P_3},w\_{P_4}\rangle. \tag{V3} \\]

Daher können die vier rechten Eckvektoren nicht linear unabhängig sein.

Alle drei rechten Diagonalvektoren liegen ihrerseits im Spann der Eckvektoren. Der gesamte aktive rechte Kanalraum

\\[ W\_\*=\langle w_P:P\text{ aktiv}\rangle \\]

hat also Dimension höchstens drei.

Andererseits liegen die sieben aktiven Blockrichtungen in \\(A\otimes W\_\*\\) und sind wegen der direkten Y-Blockzerlegung linear unabhängig. Somit

\\[ \dim\bigl(V\cap(A\otimes W\_\*)\bigr)\ge7. \\]

Daraus folgt

\\[ \dim\operatorname{im} \bigl(A\otimes W\_\*\longrightarrow E/V\bigr) \le 9-7=2. \tag{V4} \\]

Für jeden der sechs Ω-Indizes gilt aber \\(q_i=\pi_g z_i\in W\_\*\\). Alle sechs Quotientenklassen

\\[ \theta_i=[b_i\otimes q_i] \\]

liegen folglich in diesem höchstens zweidimensionalen Quotientenbild.

Nach der exakten Ω-Quotientenbasis aus Moonshot I (M1) sind diese sechs Klassen linear unabhängig.

**Widerspruch.**

### **Ergebnis der ersten Teilfrage**

**Hergeleitet (Prosa).** Der Vierecksfall ist ausgeschlossen, auch bei mehrdimensionalen Y-Blöcken und in Charakteristik zwei.

Der Beweis benötigt weder die Nichtkollinearität der Diagonalpunkte noch eine projektive Identifikation der linken und rechten Vierecke. Die gemeinsame Kanalraumdimension genügt.

Damit entfällt genau die von Fable am Ende von §2.3 genannte Schwierigkeit für diesen kleinsten Fall.

## **Teilfrage 2 – Reichweite in Richtung (VD₀)**

Der Vierecksausschluss lässt sich noch etwas weiter verallgemeinern. Ich erhalte eine gemeinsame Dimensionsschranke für beliebige Relationsträger und damit auch den Ausschluss des nächstgrößeren Paketträgers.

### **2.1 Allgemeine Kanalbilanz**

**Hergeleitet (Prosa).** Sei \\(I\\) ein Ω-Träger mit \\(s=|I|\\) und \\(r_I=\dim R_I\\). Definiere

\\[ V_I=\bigoplus_P \operatorname{span}\\{(z_i)\_P:i\in I\\}, \qquad b_I=\dim V_I, \\]

sowie \\(W_I=\pi_g V_I\\).

Die Lifts zum Träger \\(I\\) liegen in \\(V_I\cap\ker\pi_g\\). Wegen (M4) spannen sie bei \\(d=0\\) einen Raum der Dimension \\(s-r_I\\) auf. Also gilt

\\[ \dim W_I\le b_I-s+r_I. \\]

Zugleich liegen die \\(s\\) unabhängigen Quotientenklassen \\(\theta_i\\) im Bild von \\(A\otimes W_I\\) modulo \\(V\\). Weil \\(V_I\\) im Kern dieser Quotientenabbildung liegt, folgt

\\[ s\le3\dim W_I-b_I. \\]

Zusammen ergibt dies die notwendige **globale Kanalbilanz**

\\[ \boxed{2b_I\ge4s-3r_I.} \tag{V5} \\]

Diese Abschätzung ist charakteristikfrei, berücksichtigt mehrdimensionale Blöcke und benutzt ausdrücklich die exakte Ω-Quotientenbasis.

### **2.2 Auch Paketträger der Größe sieben fallen**

**Hergeleitet (Prosa).** Wir bleiben bei verschiedenen Rohgeraden in generischer Karte, sodass auch ihre Richtungen \\(c_i\\) verschieden sind.

Angenommen, ein quadratisches Paket besitzt einen Träger aus sieben Rohgeraden. Der Teilmengen-Quotiententest aus (Q3) ergibt \\(r_I\le2\\). Der Fall \\(r_I=1\\) scheidet aus: Sämtliche Koordinaten der kubischen Relationskurve wären dann Vielfache desselben Polynoms, das sieben verschiedene lineare Faktoren besitzen müsste.

Folglich gilt \\(r_I=2\\).

Jede projektive Relationsrichtung kann höchstens dreimal auftreten. Denn die zugehörigen Koordinatenpolynome der kubischen Relationskurve sind proportional und müssen durch die jeweiligen verschiedenen Richtungslinearformen teilbar sein.

An einem aktiven Blockpunkt mit \\(j\\) beteiligten Geraden sei \\(d_P\\) die Dimension ihres gemeinsamen aktiven Blockanteils und \\(e_P\\) die Zahl der Geradenpaare mit gleicher Relationsrichtung.

Aus den lokalen Relationsgleichungen folgt

\\[ d_P\le\frac13\binom j2+\frac23e_P. \tag{V6} \\]

Für verschiedene Relationsrichtungen beruht dies auf \\(d_P\le j-2\\). Bei nur einer Relationsrichtung sind höchstens drei Geraden beteiligt, und die Abschätzung folgt aus \\(d_P\le j-1\\).

Jedes Geradenpaar kann nur an einem gemeinsamen Punkt beitragen. Die höchstmögliche Zahl gleicher Richtungspaare entsteht bei Relationsgruppen der Größen \\(3,3,1\\).

Durch Summation von (V6) folgt \\(b_I\le11\\). Andererseits verlangt (V5) bereits \\(b_I\ge11\\).

Es müsste also überall Gleichheit herrschen.

Dazu müssten sämtliche gleichgerichteten Paare aktive Zweifachpunkte bilden und sämtliche übrigen Paare durch Dreifachpunkte mit drei verschiedenen Relationsrichtungen erfasst werden.

Das ist unmöglich: Jeder dieser Dreifachpunkte müsste die einzige Gerade der dritten Relationsgruppe enthalten. Auf dieser einen Geraden stehen jedoch nicht genügend Schnittpartner zur Verfügung, um alle neun Paare zwischen den beiden Dreiergruppen abzudecken.

Widerspruch.

**Damit sind quadratische Pakete mit höchstens sieben verschiedenen Rohgeraden im Träger ausgeschlossen.**

### **2.3 Die genaue verbleibende Beweisstelle**

**Offen.** Für größere Träger reicht die Verbindung von (V5) und (V6) nicht mehr aus. Bereits bei acht Geraden und zweidimensionalem Relationsraum lassen die beiden Abschätzungen ein gemeinsames Dimensionsintervall zu.

Insbesondere fehlt weiterhin eine über sämtliche Paketkanäle summierbare Verbindung zur zusätzlichen Bilddimension \\(\eta\\).

Die benötigte Aussage bleibt

\\[ \boxed{\mathfrak h_2\le4\eta.} \\]

Die bisherigen Ausschlüsse beschränken die möglichen Träger einzelner quadratischer Pakete, kontrollieren aber noch nicht die Gesamtdimension des Paketraums.

Ein Übergang von der Mindestträgergröße acht zur gewünschten globalen Dimensionsschranke wäre ohne einen weiteren Satz nicht gerechtfertigt.

## **Abschluss**

| Aussage                                              | Ergebnis                                                                      |
| ---------------------------------------------------- | ----------------------------------------------------------------------------- |
| Vierecksfall mit mehrdimensionalen Blöcken           | Hergeleitet ausgeschlossen                                                    |
| Kollinearität der Diagonalpunkte in Charakteristik 2 | Kein Hindernis mehr                                                           |
| Allgemeine Kanalbilanz (V5)                          | Hergeleitet                                                                   |
| Quadratische Paketträger der Größe sieben            | Hergeleitet ausgeschlossen, bei verschiedenen Rohgeraden in generischer Karte |
| Allgemeines (VD₀)                                    | Offen                                                                         |

Die generische Kartenwahl übernimmt den Rahmen von Fables (P5). Sie ist keine Aussage über beliebige spezielle Karten oder mehrfache Rohgeraden. Alle neuen Herleitungen benötigen unabhängige Gegenlesung.

**Der Vierecksfall schließt.** Damit ist die erste Abbruchschwelle erfolgreich überwunden. Der gesamte Satz (VD₀) ist jedoch noch nicht bewiesen. Ich beende den Durchgang nach der zweiten Teilfrage, ohne weitere Trägerklassifikation, Programmrechnung, Lean-Lauf oder Repository-Änderung.