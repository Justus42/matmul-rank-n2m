Außerhalb der Stufen, ungeprüft, kein Status.

# Arithmetic Tensor Geometry – Relevanz für n2m

**Datum:** 12. Dezember 2026  
**Paper:** OpenAI, *Arithmetic tensor geometry*, 9. Dezember 2026, 104 Seiten.  
**Repository:** [Justus42/matmul-rank-n2m](https://github.com/Justus42/matmul-rank-n2m)  
**Gelesener Commit:** [`34229fcd06609f9e20108efdb5afa4efa20b3cb6`](https://github.com/Justus42/matmul-rank-n2m/commit/34229fcd06609f9e20108efdb5afa4efa20b3cb6), nach Merge von PR #1019.  
**Arbeitsweise:** Nur Lesezugriffe, keine Repositoryänderung.

**Ja, das Paper ist für uns relevant – allerdings aus anderen Gründen, als sein Titel zunächst vermuten lässt.** Seine zentralen neuen Sätze liefern uns nicht unmittelbar eine bessere Tensorrang-Untergrenze. Die beiden mathematischen Anhänge besitzen dagegen eine bemerkenswerte Nähe zu unserer gerade entwickelten Theorie der dichten Blöcke, Gewichtscodes, Schnittbudgets und Inzidenzmatroide.

Außerdem lässt sich aus dem Paper ein neuer möglicher Ansatz für unsere Untergrenzen ableiten, dessen unmittelbare Reichweite ich untersucht habe.

Meine Empfehlung ist, das Paper gezielt auszuwerten, aber deswegen weder die morgige Einreichung noch die laufenden Arbeiten an G2 und den unteren Steigungen zurückzustellen.

## 1. Abgleich mit unserem aktuellen Projektstand

**Übernommen (Quelle).** Der gelesene Commit `34229fcd06609f9e20108efdb5afa4efa20b3cb6` folgt auf den Merge von PR #1019 – Kollapsfilter, Starrheitstransfer und Schranke über Geradenkomponenten. Damit sind insbesondere die Entwicklungen vom Nachmittag des 12. Dezember berücksichtigt.

### Asymptotische Steigung von R(⟨3,2,m⟩)/m

| Körper / Charakteristik | Unterer Kandidat | Obere Konstruktion |
|---|---:|---:|
| Charakteristik ≠ 2 | 1626/335 ≈ 4,853731 | 64/13 ≈ 4,923077 |
| Über F₂ | 558/115 ≈ 4,852174 | 79/16 = 4,937500 |
| Hopcroft–Kerr als Vergleich | – | 5 |

Die obere Steigung 64/13 gilt nach den Erkundungszertifikaten auch für Körper der Charakteristik 2 außer F₂. Die Angaben sind Erkundungsstand, nicht gleichbedeutend mit dem offiziellen Status „geprüft“.

| Forschungsfront | Aktueller Stand |
|---|---|
| Offiziell geprüfte untere Steigung | 63/13 ≈ 4,846154 |
| Neueste untere Kandidaten | 558/115 bzw. 1626/335 |
| Obere Steigung, außer F₂ | 64/13 ≈ 4,923077 |
| Obere Steigung über F₂ | 79/16 = 4,9375 |
| Nächster kleiner Durchbruch | 59 Produkte bei m = 12 |
| Nächster dichter Block | 123 Produkte bei m = 25 |
| Strukturelle Engstelle | Eine verbleibende Q-Relation, x = 1 |
| Neuester Ausschlussfilter | GKS, Whiteley-Starrheitstransfer |

Besonders relevant für die Lektüre ist, dass unsere aktuellen Arbeiten mittlerweile nicht mehr nur auf einzelnen Rangrechnungen beruhen. Wir untersuchen die Struktur von Relationsräumen, verkürzten Codes, Matroiden, geometrischen Inzidenzkomponenten und lokalen Dimensionsverlusten. Genau dort entstehen Berührungspunkte mit dem Paper.

Repo-Quellen:

- [Aktuelle Übergabe](https://github.com/Justus42/matmul-rank-n2m/blob/34229fcd06609f9e20108efdb5afa4efa20b3cb6/erkundung/begleitchat-uebergabe.md)
- [GKS-Bericht](https://github.com/Justus42/matmul-rank-n2m/blob/34229fcd06609f9e20108efdb5afa4efa20b3cb6/erkundung/steigung-fuenf/pappus/chatgpt-whiteley-geradenkomponenten.md)
- [Astra-Untergrenze](https://github.com/Justus42/matmul-rank-n2m/blob/34229fcd06609f9e20108efdb5afa4efa20b3cb6/erkundung/steigung-150-31/astra-steigung-558-115.md)
- [Fables Relationsraum- und Schnittbudget-Analyse](https://github.com/Justus42/matmul-rank-n2m/blob/34229fcd06609f9e20108efdb5afa4efa20b3cb6/erkundung/steigung-fuenf/pappus/claude/fable-eine-relation.md)

## 2. Was OpenAI in diesem Paper entwickelt

**Übernommen (Quelle).** *Arithmetic tensor geometry*, datiert auf den 9. Dezember 2026, umfasst 104 Seiten. Es baut auf der euklidischen Geometrie des asymptotischen Tensorrangs auf, erweitert diese aber um arithmetische Approximationen.

Der Grundgedanke besteht darin, Tensorindizes an geometrischen Orten zu platzieren und die Kosten der gemeinsamen Nutzung eines Index zu messen.

```text
Ein Index zwischen zwei Punkten:        Ein Index an drei Punkten:
                                              C
                                             / \\
                                            /   \\
        A -------- B                       A-----B

        Abstand 1                         Seitenlängen 1
        Kosten: 1 Bit                     Kosten: 1,5 Bit
```

Schematische Darstellung nach Seite 1 des Papers.

Für einen gemeinsamen Index mit $d$ möglichen Werten auf einer Punktmenge $I$ beträgt der geometrische Wert

$$
H(D_I(d))=\Delta(I)\log_2 d,
$$

wobei $\Delta(I)$ in der Ebene der halbe Umfang der konvexen Hülle ist.

Die Funktionale sind so konstruiert, dass sie unter lokalen linearen Abbildungen monoton sind, sich auf Tensorprodukten addieren und nach geeigneter Exponentiation auf direkten Summen additiv werden.

Der entscheidende neue Schritt des Papers besteht darin, dass diese geometrischen Schranken auch gegenüber zwei grundsätzlich verschiedenen Fehlerarten stabil bleiben:

- einem kleinen reellen oder komplexen Normfehler;
- einem ganzzahligen, möglicherweise riesigen Fehler, der durch eine hohe Zweierpotenz teilbar ist.

Damit kann man archimedische und nichtarchimedische Informationen in einem gemeinsamen Argument verarbeiten.

**Paperbeleg:** §§1.1–1.2, S. 1–3, insbesondere Theorem 1.1.

## 3. Nachvollzug der Beweisarchitektur

Die Analyse bezieht sämtliche Hauptteile einschließlich der beiden Anhänge ein. Die zentralen Rechnungen und Beweismechanismen sind auf Ebene der Hauptaussagen und Beweisarchitektur untersucht; das ist jedoch keine lückenlose unabhängige Verifikation sämtlicher technischer Lemmata auf 104 Seiten.

| Abschnitt | Inhalt | Relevanz für n2m |
|---|---|---|
| §2 | Rangstabilität bei zwei Fehlern | Mittel |
| §§3–4 | Spektralräume und Indexkopien | Hoch |
| §5 | Modulare Tensorvergleichsrelation | Mittel |
| §§6–8 | Randfluss und robuste Untergrenzen | Hoch, theoretisch |
| §§9–15 | Existenz modularer euklidischer Räume | Gering, unmittelbar |
| §16 | Transfer zwischen Zahlkörperstellen | Mittel |
| §17 | Matrixprodukte und eingeschränkter Informationszugriff | Mittel |
| Anhang A | Abelsche Codes und Schnittfunktionen | Sehr hoch |
| Anhang B | Äußere Potenzen und Matroidoptimierung | Sehr hoch |

### 3.1 §2: Die elementare Rangschranke

**Übernommen (Quelle).** Ausgangspunkt ist eine Zerlegung

$$
Y=Z+G+E,
$$

wobei $Z$ dyadisch ist, $G$ durch $2^q$ teilbare ganzzahlige Einträge besitzt und $E$ einen kleinen relativen Frobeniusfehler hat.

Das Paper betrachtet eine geeignete Einheitsmatrix innerhalb einer Flattening-Matrix und einen nichtverschwindenden Minor der Ordnung $s$.

Wenn $R$ der Rang des approximierenden Anteils $Z$ ist, erhält man für $R\le s$ durch multilineare Entwicklung des Minors

$$
|\det D|\ge 2^{q(s-R)-bR}.
$$

Andererseits liefert die Abschätzung seiner Singulärwerte

$$
|\det D|\le\left(1+\varepsilon\sqrt{r/s}\right)^s.
$$

Der Vergleich erzwingt eine Ranguntergrenze.

**Paperbeleg:** Theorem 2.1, S. 6.

**Einordnung.** Das ist ein sauberer Mechanismus, um Teilbarkeit in eine Dimensionsschranke zu verwandeln. Für unsere exakten Brent-Gleichungen fehlt derzeit allerdings der entsprechende nichtverschwindende Minor, dessen Teilbarkeit und Größe gleichzeitig kontrolliert werden könnten.

### 3.2 §§3–8: Die eigentliche Tensorverallgemeinerung

**Übernommen (Quelle).** Eine gewöhnliche Flattening-Rangschranke reicht für das Ziel des Papers nicht aus. Insbesondere verträgt sich die Integration von logarithmischen Schnitträngen nicht ohne Weiteres mit Summen.

Das Paper löst dieses Problem mit dem asymptotischen Spektrum von Tensoren und einer neuen modularen Vergleichsrelation.

Der besonders interessante Beweismechanismus in §§6–8 ist ein Volumen-Rand-Argument:

```text
R R R R R R R     R = Rand:    O(L^(d-1))
R V V V V V R     V = Volumen: O(L^d)
R V V V V V R
R V V V V V R
R R R R R R R
```

Viele Tensorkopien werden in einem Gitter angeordnet und intern kontrahiert. Geeignete lokale Bedingungen ermöglichen es, gemeinsame Indizes aus den verbleibenden Randdaten zu rekonstruieren.

Die Fehlerpräzision wächst mit dem Volumen, die Zahl der externen Bits nur mit der Randgröße. Daraus entsteht eine robuste globale Schranke.

Das zentrale Resultat, Theorem 8.1, lautet in der Notation des Papers:

$$
\begin{aligned}
&(1-\alpha-\beta)w-P_k(Z)\\
&\quad\le\alpha K_L+\beta K_G
+\Delta(S)h(1-\alpha-\beta,\alpha,\beta).
\end{aligned}
$$

Im exakten ganzzahligen Kongruenzfall folgt insbesondere

$$
Z\equiv Y\pmod 2\quad\Longrightarrow\quad P_k(Z)\ge w(Y),
$$

wobei $Y$ ein Produkt gemeinsamer Indizes im Sinne des Satzes ist.

Das ist wesentlich stärker als eine gewöhnliche Stetigkeitsaussage.

**Paperbeleg:** Theorem 8.1 und sein Beweis, S. 27 ff.

**Einordnung.** Für unsere Arbeit ist die Grundidee interessant, lokale Information durch eine globale Rekonstruktion zu verstärken, ohne die Kosten mehrfach zu zählen. Das erinnert strukturell an unsere Schwierigkeiten mit überlappenden Teilkernen und Dimensionsabzügen. Eine unmittelbare Übertragung habe ich aber nicht gefunden.

### 3.3 §§9–15: Existenz der modularen Spektralräume

**Übernommen (Quelle).** Dieser Teil nimmt einen großen Anteil des Papers ein. Die Autoren zeigen, dass modulare Spektralräume euklidische Teilräume beliebig hoher Dimension enthalten.

Der Beweis läuft indirekt:

```text
Annahme: Es fehlt ein euklidischer (k+1)-Raum
                       |
                       v
§§9–10: Kompression von Tensornetzwerken
                       |
                       v
§§11–13: Verkürzung von Permutationen und Transportwegen
                       |
                       v
§§14–15: Iteration und Rückgewinnung der Identität
                       |
                       v
Widerspruch zur unteren Schranke aus §8
```

Dabei werden unter anderem CAT(0)-Geometrie, konvexe Potentiale, Bregman-Divergenzen, replizierte Schaltkreise und kontrollierte Permutationsoperationen eingesetzt.

Das ist technisch sehr aufwendig und sichert das Fundament der neuen Theorie.

**Paperbeleg:** Theorem 5.8, S. 16; Beweis in §§9–15.

**Einordnung.** Für n2m würde ich diesen Beweisapparat zunächst nicht weiterverfolgen. Wir benötigen keine allgemeine Theorie der Schaltkreiskompression, solange unsere wesentlich spezielleren linearen und geometrischen Strukturen noch nicht ausgeschöpft sind.

### 3.4 §16: Transfer zwischen verschiedenen Körperstellen

**Übernommen (Quelle).** Hier wird die arithmetische Erweiterung konkret.

Man betrachtet einen Tensor über einem Zahlkörper und seine verschiedenen Einbettungen. Durch geeignete Multiplikatoren und die Körperspur werden Beiträge so kombiniert, dass ein hochgradig teilbarer Tensor entsteht.

Die spektralen Schranken kontrollieren dabei diejenigen Beiträge, deren gewöhnliche Norm sehr groß sein darf.

Die zentralen Transferresultate sind Theorem 16.4 und Theorem 16.7.

Wichtig für uns: Die Sätze setzen sehr starke quantitative Voraussetzungen voraus, unter anderem hochpräzise Approximationen, kontrollierte arithmetische Höhen und uniforme polynomiale Zertifikate.

**Einordnung.** Ein einzelnes Rang-64-Verfahren über GF(7) erfüllt diese Voraussetzungen nicht automatisch. Das Paper liefert daher **keinen allgemeinen Lift von GF(p) nach ℚ und auch keine Gleichheit der Tensorränge in verschiedenen Charakteristiken.**

### 3.5 §17: Matrixprodukte mit eingeschränktem Zugriff

**Übernommen (Quelle).** Dieser Abschnitt konstruiert polynomiale Zertifikate für spezielle Matrixprodukte.

Die Matrixoperationen dürfen bestimmte Koordinaten ihres Zustandsraumes nicht unterscheiden. Dadurch muss ein Teil der Information nicht durch alle Zwischenstationen transportiert werden.

Das ergibt eine spektrale Einsparung. Besonders interessant ist, dass sogar gewisse Korrekturmatrizen kleinen relativen Ranges zugelassen werden.

Die Transportwege im Umfeld von Lemma 17.1 veranschaulichen diesen Mechanismus. Ein Teil der Information verläuft direkt zwischen Anfang und Ende, während nur die tatsächlich benötigten Informationen Umwege nehmen.

**Paperbeleg:** Lemma 17.1, S. 87 ff.

**Einordnung.** Das erinnert an unsere jüngste Arbeit über den gemeinsamen Trägerraum und die Faktorisierung des zweiten Brent-Fehlers durch den ersten. Allerdings müsste man unsere Quotientenräume zunächst in ein entsprechendes Netzwerkmodell übersetzen. Die Voraussetzungen von Lemma 17.1 sind keineswegs unmittelbar erfüllt.

## 4. Kann uns das Paper unmittelbar eine bessere untere Steigung liefern?

**Hergeleitet (Prosa).** Unser Matrixmultiplikationstensor ist

$$
T_m=\sum_{i=1}^{3}\sum_{j=1}^{2}\sum_{k=1}^{m}
a_{ij}\otimes b_{jk}\otimes c_{ki}.
$$

Er ist ein Produkt von drei gemeinsam genutzten Indizes der Dimensionen $2,3,m$.

Platziert man die drei Faktoren an den Punkten $A,B,C$, erhält man den exakten geometrischen Wert

$$
H(T_m)=d(A,B)\log_2 2+d(A,C)\log_2 3+d(B,C)\log_2 m.
$$

Eine Rang-$r$-Zerlegung liefert zugleich

$$
H(T_m)\le\Delta(A,B,C)\log_2 r.
$$

Damit kann man die Ranguntergrenze über sämtliche Dreiecksformen optimieren.

### Vergleich bei m = 32 (Beispiel aus der interaktiven Darstellung)

| Schranke | Formel für m ≥ 3 | Wert bei m = 32 |
|---|---|---:|
| Gleichseitige Tensorplatzierung | ⌈(6m²)^(2/3)⌉ | 336* |
| Optimierte Tensorplatzierung | 3m | 96 |
| Unsere geprüfte Steigung 63/13 | ⌈63m/13⌉ | 156 |
| Astra-Kandidat, Char. ≠ 2 | ⌈1626m/335⌉ | 156 |
| Hopcroft–Kerr-Obergrenze | 5m | 160 |

**Korrektur der früheren interaktiven Darstellung:** Für die gleichseitige Platzierung ist das Produkt der drei Indexdimensionen $2\cdot3\cdot m=6m$, nicht $6m^2$. Die korrekte Formel ist deshalb $\lceil(6m)^{2/3}\rceil$. Die korrigierte Schranke bei $m=32$ ist $34$. Die mit Stern markierte Zeile dokumentiert die fehlerhafte frühere Formel, nicht eine gültige Ranguntergrenze. Die folgende Optimierung und das Ergebnis $3m$ bleiben unverändert.

Das Ergebnis der Optimierung lautet für $m\ge3$:

$$
\boxed{R(T_m)\ge3m.}
$$

Denn nach Division durch den halben Dreiecksumfang haben die drei Distanzgewichte Summe zwei und sind jeweils höchstens eins. Der maximal erreichbare gewichtete Logarithmus entsteht also aus den beiden größten Dimensionen, $3$ und $m$. Die Wahl $A=B$ (bzw. der Grenzübergang dazu bei verschiedenen Punkten) erreicht dieses Optimum.

Damit ist die direkte Anwendung nicht stärker als unsere elementare Flattening-Rangschranke.

**Das ist eine klare methodische Grenze und kein bloßes Scheitern an einer ungünstigen Wahl der geometrischen Punkte.**

## 5. Ein möglicher neuer Ansatz: sechs statt drei Tensorfaktoren

**Hergeleitet (Prosa).** Unsere Algorithmen enthalten nicht nur drei abstrakte Vektoren pro Produkt. Die drei Koeffizientenvektoren lassen sich jeweils als Matrizen auffassen:

$$
A_s\in K^{3\times2},\qquad
B_s\in K^{2\times m},\qquad
C_s\in K^{m\times3}.
$$

Wir können also jeden Faktor weiter aufspalten.

```text
       A_i --- a_s --- A_j
        |               |
        3               2
        |               |
       C_i             B_j
        |               |
       c_s             b_s
        |               |
       C_k ----- m ---- B_k
```

Die äußeren gemeinsamen Indizes des Ziel-Tensors haben die Dimensionen $3,2,m$. Die jeweils internen Verbindungen eines Summanden besitzen die Matrixränge $a_s,b_s,c_s$.

Schreibt man

$$
a_s=\operatorname{rk} A_s,\qquad
b_s=\operatorname{rk} B_s,\qquad
c_s=\operatorname{rk} C_s,
$$

kann das geometrische Spektrum die Typen einzelner Summanden unterscheiden.

Aus der Summenregel des Papers leite ich die notwendige Bedingung

$$
\boxed{\sum_{s=1}^{r}a_s^{u}b_s^{v}c_s^{z}\ge3^{p}2^{q}m^{h}}
$$

ab. Die sechs Exponenten entstehen aus den jeweiligen geometrischen Abständen, normiert durch die Gesamtbreite der Punktkonfiguration. Dazu wird ein Spektralfunktional auf den sechs Punkten exponentiert; der Ziel-Tensor und jeder einzelne Summand sind jeweils Produkte von drei Zweipunkt-Tensoren.

Das liefert eine ganze Familie möglicher gewichteter Ungleichungen für die Rangtypen unserer Summanden.

**Aber auch hier gibt es eine Grenze:** Wenn ausschließlich die drei lokalen Matrixränge verwendet werden, ist ein hypothetisches Profil aus $3m$ Summanden maximalen lokalen Ranges mit allen diesen planaren geometrischen Ungleichungen vereinbar (für $m\ge3$).

Das lässt sich über die Schnitte des alternierenden Sechserzyklus erklären. Selbst wenn alle drei Zielindizes einen Schnitt überqueren, muss mindestens eine interne Verbindung ebenfalls den Schnitt überqueren. Ihr maximaler Rang reduziert die entsprechende Rangquote auf höchstens $3m$. Wenn höchstens zwei Zielindizes den Schnitt überqueren, beträgt das Produkt ihrer Dimensionen ohnehin höchstens $3m$. Die geometrische Ungleichung folgt für dieses hypothetische Profil durch Integration über die Schnitte (vgl. §2, S. 7 des Papers).

**Prüfvorbehalt zum früheren LP-Test.** Die ursprüngliche Antwort berichtete zusätzlich von einem ersten numerischen LP-Test mit gemischten Rangprofilen und Paaren geschachtelter Schnitte, der keine Verbesserung gegenüber den entsprechenden einzelnen Schnittbedingungen ergab. Da dafür hier kein Rechenskript und keine Rohausgabe vorliegen, wird dieser Befund nicht als reproduzierbar nachgewiesenes Ergebnis gewertet. Die obige analytische Barriere ist davon unabhängig.

Daraus folgt für mich: **Wir müssen zusätzliche Brent-Struktur einbringen.** Allein durch eine geometrisch geschicktere Platzierung in diesem Modell werden wir nicht von 4,85 auf 4,86 gelangen.

## 6. Anhang A: Der stärkste unmittelbare Bezug zu unseren G2-Blöcken

Das ist aus meiner Sicht der Teil, den Fable als Erstes lesen sollte.

**Übernommen (Quelle).** Für einen abelschen Gruppencode $C$ definiert das Paper den Code-Tensor

$$
T_C=\sum_{c\in C}\bigotimes_{j\in J}e_{c_j}.
$$

Theorem A.1 berechnet seinen geometrischen Spektralwert exakt aus den Rängen seiner Schnitte.

**Hergeleitet (Prosa).** Für einen linearen Code über GF(q), mit Generatormatrix $A$ von Rang $e$, vereinfacht sich die Schnittformel zu

$$
\boxed{\log_q\operatorname{rk}(T_C|_{S\mid S^c})
=\operatorname{rk}(A_S)+\operatorname{rk}(A_{S^c})-e.}
$$

Die Formel gilt für den entsprechenden Code-Tensor unabhängig von der Charakteristik des Feldes, über dem dieser Tensor ausgewertet wird: Seine Flattenings zerfallen nach Umordnung in disjunkte Einsblöcke.

**Paperbeleg:** Anhang A, Theorem A.1, S. 92; Formel (A.7), S. 96.

Das ist exakt die aus der Matroidtheorie bekannte Konnektivitätsfunktion

$$
\lambda_A(S)=r(S)+r(S^c)-r(A).
$$

### Verbindung zu unserem Gewichtscode

Wir haben bereits:

$$
M=\operatorname{rowspan}(A),\qquad A\in K^{e\times\ell}.
$$

Und für die lokalen farbigen Punkte:

$$
V_c^T=\operatorname{span}\{a_t:t\in T\cap\Omega_c\}.
$$

Unser jüngstes Schnittbudget ist (für den straffen Kern)

$$
b(T)=2\left(\sum_c\dim V_c^T-|T|\right)-3r(T).
$$

Die GKS verwendet zusätzlich die lokalen Rangverluste innerhalb geometrischer Geradenkomponenten.

Damit sind die Größen, die Anhang A verwendet, ausgesprochen eng mit den Größen verwandt, die wir heute eingeführt haben.

| OpenAI, Anhang A | Unser G2-Ansatz |
|---|---|
| Codeprojektionen | Gewichtscodes |
| Matroidränge | Lokale Fächerränge |
| Schnittkonnektivität | Schnittbudgets |
| Geometrischer Spektralwert | Schlupfformen und GKS |

Gemeinsame mathematische Struktur: lineare Codes, Submodularität und Dimensionsbilanzen.

### Was könnten wir damit tatsächlich gewinnen?

**Hergeleitet (Prosa).** Ein erster Nutzen ist eine exakte Charakterisierung von Zerlegbarkeit des Gewichtscodes. Es gilt

$$
\lambda_A(T)=0
$$

 genau dann, wenn der Gewichtscode entlang dieses Schnittes in zwei auf disjunkten Koordinaten getragene Teilcodes zerfällt.

Für unsere Suche nach dichten, tatsächlich gekoppelten G2-Blöcken ist das ein berechenbares Strukturmerkmal.

Allerdings ist die Zerlegbarkeit des Gewichtscodes nicht automatisch gleichbedeutend mit der Zerlegbarkeit des gesamten geometrischen Kerns.

**Offen.** Der wesentlich interessantere Ansatz wäre, nicht nur den Gewichtscode selbst zu untersuchen, sondern den **kombinierten Inzidenz- und Schlupfformcode**.

Dessen Schnitte könnten sichtbar machen, welche lokalen Relationen unabhängig sind, wo sie sich überlappen und wie viel Kopplungsinformation über eine Trennstelle hinweg übertragen wird.

Das wäre ein natürlicher nächster Schritt nach GKS.

### Eine wichtige Einschränkung

Anhang A kann keine zusätzliche Information liefern, wenn wir nur den bestehenden Gewichtscode einsetzen und bereits dessen vollständige Matroid-Rangfunktion kennen.

Der geometrische Spektralwert ist dann eine Funktion derselben Rangdaten.

Zwei Kandidaten mit identischer Rangfunktion werden dadurch nicht plötzlich unterscheidbar. Die neue Information müsste aus einem größeren, kombinierten Code kommen, der insbesondere die geometrischen Inzidenzbedingungen enthält. Für unendliche Körper wäre außerdem eine geeignete algebraische Übertragung nötig; der Gruppencode-Tensor des Papers verwendet endliche Codes.

## 7. Anhang B: Eine Brücke zu unseren Dimensions- und LP-Argumenten

Der zweite Anhang ist mindestens ebenso bemerkenswert.

**Übernommen (Quelle).** Gegeben ist eine Liste von Vektoren, die einen Raum aufspannt. Das Paper konstruiert aus ihren äußeren Potenzen Determinantentensoren und versieht die Vektoren mit individuellen Gewichten.

Theorem B.1 reduziert die asymptotische Auswertung dieser Tensoren auf

$$
\boxed{F=\mathbb E_Z\max_{B\text{ Basis}}\sum_{i\in B}(t_i+x_i\cdot Z).}
$$

Dabei ist $Z$ ein rotationsinvarianter Zufallsvektor mit logistischer eindimensionaler Projektion.

Das Paper liefert sogar eine endliche Fehlerabschätzung:

$$
0\le nF-M_n\le s\Delta_x\ln(n+1).
$$

**Paperbeleg:** Anhang B, Theorem B.1, S. 97.

Die Optimierung über die Basen erfolgt mittels der Greedy-Eigenschaft von Matroiden.

**Offen – mögliche Transfers.** Das betrifft mehrere unserer Forschungsprobleme:

| Unser Problem | Möglicher Bezug |
|---|---|
| Überlappende Dimensionsabzüge | Gewichtete Auswahl unabhängiger Richtungen |
| Rangprofile der Fächer | Matroid-Basen und Rangfunktionen |
| Whiteley-Starrheit | Inzidenzmatroid |
| Gemeinsamer Rückkehrkern | Gemeinsame unabhängige Teilräume |
| LP-Extrempunkte | Zusätzliche strukturelle Rangrestriktionen |

Gerade unsere jüngsten unteren Steigungen beruhen darauf, dass verschiedene Dimensionen nicht beliebig gleichzeitig ausgeschöpft werden können.

Anhang B stellt ein mathematisches Werkzeug bereit, das solche gewichteten Unabhängigkeitsbedingungen systematisch behandelt.

Aber auch hier gilt: Die Formel allein erzeugt keine neue Ungleichung für die Brent-Räume. Der erforderliche Schritt ist die Identifikation eines geeigneten Matroids, dessen Basen genau die gleichzeitig realisierbaren Richtungen repräsentieren. Ob ein solches Matroid für die betreffenden simultanen Bedingungen existiert, ist offen.

## 8. Nutzen für unsere Körper-Lifts

Die jüngsten Erfolge über

$$
\mathbb Z[1/2],\qquad \mathbb F_2(t),\qquad \mathbb F_7,\qquad \mathbb F_{11}
$$

machen §16 natürlich interessant.

Unsere bisherigen Lifts funktionieren konstruktiv: Wir finden rationale oder funktionale Parameter, für die die Brent-Gleichungen identisch erfüllt sind, und kontrollieren anschließend die Nenner.

Das Paper untersucht dagegen primär, wann bestimmte simultane Approximationen **unmöglich** sind.

Diese beiden Ansätze ergänzen sich, ersetzen sich aber nicht.

**Offen.** Insbesondere könnte die Idee uniformer polynomialer Zertifikate nützlich sein, wenn wir ganze G2-Familien statt einzelner Verfahren verstehen wollen. Für die heute bereits gelungenen Lifts ist der bisherige Ansatz wesentlich direkter.

## 9. Wo ich das größte Forschungspotenzial sehe

| Priorität | Ansatz | Ziel |
|---|---|---|
| Sehr hoch | Anhang A und die Theorie dichter Blöcke | Den kombinierten Inzidenzcode hinter unseren Schlupfformen untersuchen. Ziel wäre eine Verstärkung der GKS über mehrere Geradenkomponenten hinweg. |
| Hoch | Anhang B und strukturelle Rangrestriktionen | Prüfen, ob die Extrempunkte unserer unteren Steigungs-LPs durch Matroidbedingungen ausgeschlossen werden können. |
| Mittel | Robuste globale Dimensionsbilanzen | Die Randrekonstruktion aus §§6–8 als Inspiration für überlappende Teilkerne und die Kopplung lokaler Defekte. |
| Mittel | Arithmetischer Transfer | Relevant für die langfristige Klassifikation körperabhängiger Verfahren, aber derzeit kein unmittelbarer Vorteil. |
| Gering | Direkte spektrale Tensorrangschranke | Die unmittelbare Anwendung bleibt deutlich hinter unseren Untergrenzen zurück. |

## 10. Welchen Auftrag ich daraus konkret ableiten würde

Ich würde genau einen eng begrenzten Forschungsauftrag an Fable oder Astra geben, nachdem die laufende GKS-Gegenlesung abgeschlossen ist.

### Kopierfertiger Auftrag

> Außerhalb der Stufen, ungeprüft, kein Status.
>
> Repo: Justus42/matmul-rank-n2m.
>
> Lesebasis:
>
> - `erkundung/steigung-fuenf/pappus/chatgpt-whiteley-geradenkomponenten.md`
> - `erkundung/steigung-fuenf/pappus/claude/fable-eine-relation.md`
> - `erkundung/steigung-fuenf/pappus/claude/fable-dichte-bloecke-codes.md`
> - OpenAI, *Arithmetic tensor geometry*, 9.12.2026, Anhang A, insbesondere Theorem A.1 und Proposition A.5.
>
> **Ein Ziel:** Prüfe, ob die Konnektivitätsfunktion des kombinierten Inzidenz- und Schlupfformcodes eine echte Verstärkung der Geradenkomponenten-Schnittschranke liefert.
>
> Untersuche insbesondere Schlupfformen, die mehrere geometrische Geradenkomponenten verbinden und daher vom bisherigen lokalen GKS-Count nicht erfasst werden.
>
> Eine bloße Neuformulierung der vorhandenen Gewichts-Matroid-Ränge zählt nicht als Fortschritt.
>
> Gesucht ist eine feldverträgliche notwendige Bedingung für x = 0, die ausschließlich aus festgelegten linken Inzidenzen und Rangdaten berechnet werden kann und zusätzliche Kopplungsdefekte erkennt.
>
> Abbruchregel: Wenn keine stärkere Bedingung hergeleitet werden kann, benenne präzise, welche Information durch Anhang A gegenüber GKS nicht hinzugewonnen wird.
>
> Keine neue Geometriesuche, keine Lean-Arbeit, keine Repositoryänderung.

## 11. Ist das Paper eine Konkurrenz zu unserer geplanten Einreichung?

Nach meiner Analyse: **nein.**

Es verfolgt ein anderes mathematisches Ziel.

Wir untersuchen die exakte Anzahl bilinearer Produkte für ein festes rechteckiges Matrixformat und die asymptotische lineare Steigung bei wachsendem $m$.

OpenAI untersucht hier geometrische Spektralinvarianten, Tensorpotenzen, Approximationen und arithmetische Transferhindernisse.

Der Unterschied zwischen unseren beiden asymptotischen Fragestellungen ist insbesondere:

$$
\text{n2m:}\qquad\lim_{m\to\infty}\frac{R(\langle3,2,m\rangle)}m
$$

gegenüber

$$
\text{Tensorpotenzen:}\qquad\lim_{n\to\infty}R(T^{\otimes n})^{1/n}.
$$

Das sind verschiedene Invarianten.

Ich habe in dem Paper weder eine Vorwegnahme unserer konkreten Verfahren unter $5m$ noch eine bessere Untergrenze für unser Format gefunden. Das ersetzt keine eigenständige umfassende Prioritätsprüfung der gesamten Literatur.

## 12. Gesamturteil

Das Paper ist für unser Projekt **methodisch hochrelevant, aber nicht unmittelbar ergebnisverändernd**.

Besonders bemerkenswert finde ich, dass wir innerhalb der letzten Stunden mit Gewichtscodes, Schnittbudgets, Kollapslemmata und dem Whiteley-Transfer selbst in einem mathematischen Bereich angekommen sind, der mit den Anhängen dieses Papers eng verwandt ist.

Die beiden Anhänge würde ich deshalb in unsere weitere Forschung aufnehmen. Sie rechtfertigen aber noch keinen großen zusätzlichen Forschungszweig und keine aufwendige Lean-Formalisierung.

Meine Priorisierung für n2m bleibt:

1. Die Einreichung der bereits erzielten Ergebnisse vorbereiten.
2. Die neuen oberen und unteren Schranken absichern.
3. Die GKS und den Ausschluss kleiner dichter Blöcke weiterentwickeln.
4. Anhang A gezielt auf eine echte Verstärkung der GKS prüfen.
5. Anhang B anschließend auf unsere unteren Steigungen anwenden.

### Prüfstatus und Grenzen

Die zentralen Aussagen des Papers, die Beweisarchitektur seiner Hauptteile und die beiden Anhänge wurden in der Analyse berücksichtigt; die unmittelbaren Rangübertragungen sind in Prosa hergeleitet. Die umfangreichen Kompressions- und Routingbeweise der §§9–15 sind nicht bis zu jeder technischen Konstanten unabhängig verifiziert. Eine vollständige zeilenweise Gegenlesung aller 104 Seiten wird nicht beansprucht. Die vorgeschlagenen weiterführenden Transfers sind Forschungsansätze, keine neuen bewiesenen Resultate.

Bei der Übertragung der ursprünglichen Chatantwort in dieses Markdown-Dokument wurde die fehlerhafte gleichseitige Vergleichsformel in §4 ausdrücklich korrigiert und der fehlende Reproduzierbarkeitsnachweis des erwähnten numerischen LP-Tests in §5 kenntlich gemacht. Die interaktiven Grafiken wurden durch Tabellen und Textschemata ersetzt; ihre wesentlichen Inhalte sind erhalten. Die Belege zum Paper sind als Abschnitts-, Satz- und Seitenverweise angegeben, damit sie auch außerhalb des Chats verständlich bleiben. Es wurde keine neue Suche durchgeführt, kein Lean-Bau ausgeführt und nichts im Repository geändert.
