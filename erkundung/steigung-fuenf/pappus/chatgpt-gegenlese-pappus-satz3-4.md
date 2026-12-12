Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlese: Pappus-Mechanismus, Satz 3 und Satz 4

*Außerhalb der Stufen, ungeprüft, kein Status.*

**Lesestand:** `main`, Commit `f7be3fff8e0f5b61cac7c4d2b9f8ef43679a4bea`

**Lesebasis:** [fable-pappus-mechanismus.md, §2, Zeilen 79–138](https://github.com/Justus42/matmul-rank-n2m/blob/f7be3fff8e0f5b61cac7c4d2b9f8ef43679a4bea/erkundung/steigung-fuenf/pappus/claude/fable-pappus-mechanismus.md#L79-L138), einschließlich der Definitionen aus §1 und der übernommenen Dreiecks-Normalform aus `fable-n3-zutat.md` sowie der Definitionen von ε und σ aus `fable-faecher.md`.

Die Gegenlese erfolgt unabhängig von den nachfolgenden Codex-Messungen. Geprüft werden ausschließlich die bestehenden Aussagen und ihre Beweise, keine Erweiterungen.

## 1. Satz 3 – Keim

### Schritt 1, Z. 89: Rang der Zeilenrelationen

**Korrekt, aber eine Begründung fehlt.**

Sei $n_c\in F$ die Summe der formalen Eckzeilen am farbigen Punkt $c$. Eine Linearkombination

$$\sum_c a_c n_c=0$$

liefert in jedem Summanden $F_t$ aufgrund der Dreipunkt-Identität

$$a_{A_i}=a_{B_j}=a_{C_{i+j}}.$$

Der Zusammenhang der Inzidenzstruktur erzwingt, dass alle neun Koeffizienten gleich sind. Damit ist der Relationsraum tatsächlich eindimensional und

$$\dim N=9-1=8,\qquad m=16-8=8.$$

Nicht unmittelbar daraus folgt jedoch die ebenfalls behauptete Aussage $N\cap F_t=0$.

**Reparatur:** Für ein Element von $N\cap F_t$ gelten die Koeffizientengleichheiten an allen Termen außer $t$. Auch nach Entfernung eines beliebigen Terms bleibt die Inzidenzstruktur zusammenhängend:

- Der bipartite Graph auf den A- und B-Punkten ist $K_{3,3}$ abzüglich zweier Kanten und bleibt zusammenhängend.
- Jeder C-Punkt besitzt ursprünglich mindestens zwei inzidente Terme und bleibt deshalb angebunden.

Somit sind wiederum sämtliche Koeffizienten gleich, und das betreffende Element ist null.

Damit ist auch die Zweidimensionalität jedes einzelnen Zeilenraums $R_t$ gesichert. Diese Reparatur ist charakteristikfrei.

### Schritt 2, Z. 90: Neun unabhängige Fächerrelationen

**Korrekt.**

Die 32 Erzeuger bestehen aus 24 Eckelementen und acht $q_t$.

Jeder der neun farbigen Punkte erzeugt eine Relation zwischen seinen Eckelementen. Im formalen Koeffizientenraum besitzen diese neun Relationen paarweise disjunkte Träger. Daher sind sie unabhängig, obwohl die zugrunde liegenden neun Zeilenrelationen nur Rang acht haben.

Bei unterschiedlich skalierten Vertretern desselben projektiven Punktes müssen die Koeffizienten der Eckelementrelation entsprechend invers skaliert werden. Dies ändert nichts an der Unabhängigkeit.

Es folgt wie behauptet:

$$\dim U\le32-9=23.$$

### Schritt 3, Z. 91: Lokale Schlupfformen

**Korrekt über jedem Körper.**

Da

$$U=\sum_t H_t\otimes R_t,$$

muss jede Schlupfform $\Lambda\in U^\perp$ die Bedingung

$$\Lambda(R_t)\subseteq H_t^\perp=K\eta_t$$

erfüllen. Die Dreipunkt-Identität erzwingt daher

$$\lambda_{t,1}+\lambda_{t,2}+\lambda_{t,3}=0.$$

An einem Punkt mit zwei verschiedenen Geraden sind deren Geradenkoordinaten linear unabhängig. Die Fächerrelation erzwingt deshalb, dass beide Koeffizienten null sind.

An einem Punkt mit drei verschiedenen Geraden liegen die drei Geradenkoordinaten im zweidimensionalen Raum $x_c^\perp$. Je zwei sind unabhängig. Ihre einzige Relation besitzt folglich drei von null verschiedene Koeffizienten.

Der Ansatz

$$\lambda_{t,c}=\tau_c\kappa_{c,t},\qquad \kappa_{c,t}\ne0$$

ist vollständig gerechtfertigt. Insbesondere wird an dieser Stelle keine Division durch zwei benötigt.

### Schritt 4, Z. 92: Sechserkreis und Eindeutigkeit

**Korrekt.** Die behauptete Kopplungsstruktur lässt sich direkt aus der Termliste kontrollieren.

| Term | Punkt mit Grad 2 | Gekoppelte Punkte |
|---|---|---|
| (0,1) | C₁ | A₀ – B₁ |
| (1,0) | C₁ | A₁ – B₀ |
| (0,2) | B₂ | A₀ – C₂ |
| (1,2) | B₂ | A₁ – C₀ |
| (2,0) | A₂ | B₀ – C₂ |
| (2,1) | A₂ | B₁ – C₀ |

Der Sechserkreis (in der Chatantwort grafisch dargestellt):

```text
C₂ —(2,0)— B₀ —(1,0)— A₁ —(1,2)— C₀
 |                                  |
(0,2)                             (2,1)
 |                                  |
A₀ ————————(0,1)———————— B₁ —————————┘
```

In zyklischer Reihenfolge: C₂ – B₀ – A₁ – C₀ – B₁ – A₀ – C₂. Jede Kante koppelt zwei Parameter durch eine Gleichung mit nicht verschwindenden Koeffizienten.

Jede dieser Gleichungen bestimmt einen Parameter eindeutig aus seinem Nachbarn. Somit bestimmt ein einziger Parameter alle sechs, und es gilt

$$\dim U^\perp\le1.$$

Die Konsistenz beim Schließen des Kreises muss hier **nicht separat bewiesen** werden: Schritt 2 erzwingt bereits die Existenz einer nichttrivialen Schlupfform.

Auch die beiden übrigen Termgleichungen können die Dimension deshalb nicht weiter reduzieren.

### Schritt 5, Z. 93: Dimension und Farbdirektheit

**Korrekt, jedoch zu knapp ausgeschrieben.**

Aus den vorangehenden Schritten folgt

$$23\le\dim U\le23.$$

Der Kern der Erzeugerabbildung aus dem 32-dimensionalen Koeffizientenraum hat folglich exakt Dimension neun. Die neun unabhängigen Fächerrelationen bilden eine Basis dieses Kerns.

Damit sind sämtliche Relationen einfarbig und betreffen ausschließlich Eckelemente. Insbesondere gibt es keine Relation mit einem nichtverschwindenden $q_t$-Koeffizienten.

Je Farbe gibt es acht Eckelemente und drei unabhängige Fächerrelationen. Also:

$$\dim P_1=\dim P_2=\dim P_3=5,\qquad \dim Q=8.$$

Die Summe $P_1\oplus P_2\oplus P_3\oplus Q$ ist direkt. Die abschließenden Invarianten ergeben sich aus

$$\begin{aligned}
\varepsilon&=8+8-15=1,\\
\sigma&=3\cdot8-15-8=1.
\end{aligned}$$

### Fehlstelle nach Schritt 5: Isomorphie der Schlupfform

**Ort:** Z. 85, letzte Behauptung des Satzes. Sie wird im eigentlichen Beweis nicht ausdrücklich abgeschlossen.

**Reparatur:** An einem Punkt $c$ vom Grad drei besitzt der Fächerraum $Y_c$ wegen der Fächersummenrelation höchstens Dimension zwei.

Nach Schritt 4 sind alle $\tau_c$ einer nichttrivialen Schlupfform von null verschieden. Die Bilder der drei Eckzeilen sind daher von null verschiedene Vielfache der drei paarweise nicht proportionalen Geradenkoordinaten.

Damit hat $\Lambda|_{Y_c}$ Rang zwei. Folglich ist

$$\Lambda|_{Y_c}:Y_c\longrightarrow x_c^\perp$$

ein Isomorphismus.

Diese Ergänzung ist insbesondere für die Anwendung von Satz 4 wesentlich.

### Explizite Einbettungsfamilie, Z. 95–114

**Korrekt. Die behauptete Nichtentartung ist überprüfbar, wird aber im Original nicht belegt.**

Die acht Kollinearitäten und sämtliche 21 lokalen Geradenpaare wurden zusätzlich symbolisch mit SymPy kontrolliert (die Rechnung wurde bei Erstellung dieser Markdown-Datei tatsächlich ausgeführt).

Bis auf nichtverschwindende Skalare ergeben sich folgende Geradenkoordinaten:

| Term | Geradenkoordinate |
|---|---|
| (0,0) | $(0,0,1)$ |
| (0,1) | $(0,-1,t)$ |
| (0,2) | $(0,-1,tv)$ |
| (1,0) | $(-1,0,0)$ |
| (1,1) | $(-t,1,0)$ |
| (1,2) | $(-1,1,0)$ |
| (2,0) | $(-1,0,v)$ |
| (2,1) | $(1,-1,t-1)$ |

Die acht Kollinearitäten gelten identisch. Die Kreuzprodukte der jeweiligen Geradenpaare an den neun Punkten verschwinden unter der Voraussetzung

$$tv(t-1)(v-1)\ne0$$

nicht. Auch die skalierten Vertreter $g,h$ der Tabelle erfüllen die geforderten Inzidenzen.

Die Entartungsbedingungen sind somit ausreichend und notwendig für diese Familie. Die Rechnungen benötigen keine Einschränkung der Charakteristik.

**Zwischenurteil zu Satz 3:** Der Satz trägt. Die festgestellten Begründungslücken lassen sich vollständig lokal schließen. Ich finde keinen mathematischen Gegenbeweis und keine verbleibende substanzielle Lücke.

## 2. Satz 4 – Kopplung

### Eingangsvoraussetzungen, Z. 120

**Präzisierungsbedarf.**

Die Bezeichnung „farbdirekte Kerne“ muss hier ausdrücklich die vierfache Direktheit einschließlich der Unabhängigkeit der $q_t$ umfassen:

$$U^{(a)}=P_1^{(a)}\oplus P_2^{(a)}\oplus P_3^{(a)}\oplus Q^{(a)},\qquad \dim Q^{(a)}=\ell_a.$$

Andernfalls würde aus $\sigma_a=1$ nicht unmittelbar folgen, dass $U^{(a)}$ Kodimension eins hat.

In der übernommenen Dreiecks-Normalform ist diese Voraussetzung vorhanden. Für die isolierte Formulierung von Satz 4 sollte sie explizit aufgenommen werden.

Für beide Pappus-Keime ist sie durch Satz 3 gesichert.

### Satz 4(a), Z. 122–124: Zeilenidentifikation

**Der Beweis trägt. Zwei notwendige Zwischenschritte fehlen im Text.**

Seien

$$V=V_1\oplus V_2,\qquad U=U^{(1)}\oplus U^{(2)}$$

und $y=(y_1,y_2)$. Die Quotientenabbildung

$$\pi:V\longrightarrow V/Ky$$

induziert die Abbildung

$$\Phi=\operatorname{id}_{K^3}\otimes\pi.$$

Ihr Kern ist der dreidimensionale Raum $K^3\otimes Ky$.

**Schritt a.1 – Schnitt mit dem Quotientenkern. Korrekt.**

Da beide ursprünglichen Kerne Kodimension eins haben, gilt

$$z\otimes y\in U$$

genau dann, wenn

$$(\Lambda_1y_1)(z)=0,\qquad (\Lambda_2y_2)(z)=0.$$

Die beiden Linearformen sind nach Voraussetzung unabhängig. Da beide zum selben Punkt $x$ gehören, ist ihr gemeinsamer Kern genau $Kx$.

Somit:

$$U\cap\ker\Phi=K(x\otimes y).$$

Dieser Raum liegt vollständig in $P_j$.

**Schritt a.2 – Dimensionsrechnung. Korrekt.**

Vor der Quotientenbildung gilt

$$\dim U=3(m_1+m_2)-2.$$

Die Einschränkung von $\Phi$ auf $U$ verliert genau eine Dimension. Folglich

$$\begin{aligned}
\dim\Phi(U)&=3(m_1+m_2)-3\\
&=3(m_1+m_2-1).
\end{aligned}$$

Das ist die volle Dimension des neuen Umgebungsraums.

**Schritt a.3 – Erhaltung der Farbdirektheit. Korrekt.**

Die einzige verlorene Dimension liegt innerhalb von $P_j$. Daher kann durch die Quotientenbildung keine neue Relation zwischen verschiedenen Farben oder zwischen einer Farbe und $Q$ entstehen.

Insbesondere bleibt $\dim Q=\ell_1+\ell_2$ erhalten.

**Schritt a.4 – Fehlende Kontrolle der einzelnen Zeilenräume.**

Der Beweis erwähnt nicht, dass die beiden Zeilen jedes ursprünglichen Terms nach der Quotientenbildung unabhängig bleiben müssen.

**Reparatur:** Wegen der vorausgesetzten Unabhängigkeit von $\Lambda_1y_1$ und $\Lambda_2y_2$ sind $y_1,y_2$ beide von null verschieden. Deshalb gilt

$$Ky\cap V_1=Ky\cap V_2=0.$$

Die Quotientenabbildung ist auf jedem ursprünglichen Summanden injektiv, insbesondere auf jedem darin enthaltenen $R_t$.

Damit behalten sämtliche Terme ihren erforderlichen Rang zwei.

**Ergebnis zu 4(a):** vollständig reparierbar und korrekt.

### Satz 4(b), Z. 126: Verbindungsterm

**Korrekt, aber der Beweis der zentralen Determinantenbehauptung fehlt.**

Hier muss ausdrücklich gelten:

$$\rho\in Y^{(1)}_{2,[h]},\qquad \sigma\in Y^{(2)}_{1,[g]}.$$

Dabei stehen $[h]$ und $[g]$ für die jeweiligen projektiven Punkte.

Die beiden ersten Eckelemente des neuen Terms liegen dann tatsächlich in den bisherigen Farbräumen:

$$g\otimes\sigma\in P_1,\qquad h\otimes\rho\in P_2.$$

Setze

$$a=(\Lambda_1\rho)(g),\qquad b=(\Lambda_2\sigma)(h).$$

Weil $\rho$ zum Punkt $h$ und $\sigma$ zum Punkt $g$ gehört, gilt außerdem

$$(\Lambda_1\rho)(h)=0,\qquad (\Lambda_2\sigma)(g)=0.$$

Der bisherige Raum $U$ hat Kodimension zwei. Seine Quotientenkoordinaten können durch $\Lambda_1,\Lambda_2$ angegeben werden.

Für das dritte Eckelement

$$w_3=(g+h)\otimes(\rho-\sigma)$$

und den neuen Erzeuger

$$q=g\otimes\rho$$

erhält man modulo $U$:

$$w_3\longmapsto(a,-b),\qquad q\longmapsto(a,0).$$

Die zugehörige Matrix ist

$$\begin{pmatrix}a&a\\-b&0\end{pmatrix},$$

mit Determinante

$$\det=ab.$$

Damit gilt die behauptete Äquivalenz exakt:

$$w_3,q\text{ unabhängig modulo }U\iff a\ne0\ \text{und}\ b\ne0.$$

Dies funktioniert unverändert in Charakteristik zwei.

**Weitere fehlende Zwischenschritte:**

- Aus $a\ne0$ und $(\Lambda_1\rho)(h)=0$ folgt die Unabhängigkeit von $g,h$.
- Aus $a,b\ne0$ folgt, dass $\rho,\sigma$ beide nicht null sind. Da sie in verschiedenen rechten Summanden liegen, sind auch sie unabhängig.
- Die dritte Farbe und $Q$ gewinnen jeweils genau eine Dimension. Ihre Direktheit bleibt wegen der unabhängigen Quotientenklassen erhalten.

Damit besitzt der neue Term auf beiden Seiten Rang zwei, und der vergrößerte Kern erfüllt alle Voraussetzungen der Dreiecks-Normalform.

**Ergebnis zu 4(b):** Die im Original nur behauptete Determinantenrechnung stimmt. Der Beweis lässt sich vollständig ergänzen.

## 3. Prüfung der Folgerung, Z. 128–133

### Kompakte Kopplung: $m=15$

Satz 3 liefert an jedem der sechs Punkte vom Grad drei einen Isomorphismus

$$Y_c\xrightarrow{\sim}x_c^\perp.$$

Für zwei identische Kopien können daher zwei Zeilen mit unabhängigen Bildern gewählt werden. Satz 4(a) ist anwendbar.

Es ergeben sich

$$m=8+8-1=15,\qquad \ell=16$$

und nach der übernommenen Ergänzung

$$R_K(\langle3,2,15\rangle)\le6\cdot15-16=\boxed{74}.$$

**Die Folgerung ist korrekt.**

### Verbindungskopplung: $m=16$

Für $g$ an einem der Punkte $A_0,A_1$ und $h$ an einem der Punkte $B_0,B_1$ gilt $g\not\parallel h$.

Die Isomorphie der Schlupfform an diesen Punkten ermöglicht die Wahl von $\rho,\sigma$ mit

$$(\Lambda_1\rho)(g)\ne0,\qquad (\Lambda_2\sigma)(h)\ne0.$$

Damit greift Satz 4(b). Es ergeben sich

$$m=16,\qquad \ell=17$$

und somit

$$R_K(\langle3,2,16\rangle)\le6\cdot16-17=\boxed{79}.$$

**Kleine Präzisierung zu Z. 131:** „mit jeder Skalierung“ gilt für nichtverschwindende Skalierungen der linken Vertreter $g,h$. Es bedeutet nicht, dass beliebige Fächerzeilen $\rho,\sigma$ gewählt werden dürfen. Diese müssen die beiden Nichtverschwindensbedingungen erfüllen.

### Körperabhängigkeit

Über jedem Körper mit mindestens drei Elementen lassen sich $t,v\notin\{0,1\}$ wählen. Sie müssen nicht verschieden sein.

Keiner der geprüften Beweisschritte setzt Charakteristik ungleich zwei voraus. Insbesondere sind auch Körper der Charakteristik zwei mit mindestens vier Elementen erfasst.

## 4. Vollständige Mängelliste

| Ort | Mangel | Bewertung |
|---|---|---|
| Z. 89 | $N\cap F_t=0$ nicht begründet | Repariert |
| Z. 90 | Skalierung der Fächerrelationen nicht erläutert | Repariert |
| Z. 93 | Farbränge und Unabhängigkeit von $Q$ nur behauptet | Repariert |
| Z. 85/93 | Isomorphie von $\Lambda|_{Y_c}$ nicht abgeschlossen | Repariert |
| Z. 101 | Nichtentartung der Parameterfamilie unbelegt | Symbolisch geprüft |
| Z. 120 | Voraussetzungen an Farbdirektheit zu knapp | Präzisiert |
| Z. 124 | Injektivität auf den einzelnen $R_t$ fehlt | Repariert |
| Z. 126 | Farbzugehörigkeit von $\rho,\sigma$ implizit | Präzisiert |
| Z. 126 | Determinantenrechnung nicht ausgeschrieben | Repariert |
| Z. 126 | Rang zwei des Verbindungsterms nicht geprüft | Repariert |
| Z. 131 | Skalierungsaussage zu knapp | Präzisiert |

## 5. Gesamturteil

- **Satz 3 – mathematisch tragfähig.**
- **Satz 4(a) – mathematisch tragfähig.**
- **Satz 4(b) – mathematisch tragfähig.**

Ich finde **keinen mathematischen Fehler und keine irreparable Beweislücke** in Satz 3 oder Satz 4. Alle identifizierten Lücken lassen sich mit den bereits vorhandenen Voraussetzungen und elementarer linearer Algebra schließen.

Das besonders überzeugende Argument ist die Kombination aus der unteren Schranke für die Schlupfdimension durch die neun Fächerrelationen und der oberen Schranke durch den Sechserkreis. Sie macht eine separate Konsistenzrechnung der geometrischen Kopplungskoeffizienten überflüssig.

**Abbruchregel:** Kein Beweisschritt musste nach zwei Versuchen als offen markiert werden.

**Prüfgrenzen:** Die konkrete F₃-Handprobe, die Codex-Zählungen und die abschließende Dreiecks-Ergänzung wurden nicht erneut unabhängig verifiziert. Letztere wurde als vorhandener Satz übernommen. Die Aussagen über F₂ aus §4 und die Optimalitätsaussagen aus Satz 5 und 6 waren nicht Gegenstand dieses Auftrags. Keine Repo-Änderung, keine neuen Ergebnisse.

**Empfehlung an Claude:** Satz 3 und Satz 4 mit den oben angegebenen Beweisergänzungen konsolidieren. Eine grundlegende Überarbeitung des mathematischen Mechanismus ist nach dieser Gegenlese nicht erforderlich.
