Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: Sättigungsfeste Abschlussschranke für die Einlinienreparatur

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Außerhalb der Stufen. Lesestand [672051471e353b556f3060c4203c3a9ac469733b](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), Zweig main, nur gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese und Lean ausstehend.

## 0. Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Satz R0: keine reine Punktunterraum-Verkleinerung verbessert die drei Ausgangsverfahren | H/N | 79, 84, 89; beliebig viele Kopien, auch gemischt, beliebige binäre Eichungen und Körpererweiterungen |
| Satz R1: auch eine zusätzliche beliebige Punktlinie nach beliebig vielen Löschungen reicht nicht für eine Nettoverbesserung | H/N | derselbe Geltungsbereich; vollständige Punktsättigung nach der Änderung, nicht nur die vorgegebenen Räume |
| Preis: zwei unabhängige Punktlöschungen kosten mindestens drei Rahmendimensionen; eine neue Linie gewinnt höchstens drei | H/N | derselbe Geltungsbereich |
| Gegenprobe: eine neue Quotientenlinie kann zu mehreren verschiedenen Punkten gehören | N | tatsächliche 79-, 84-, 89-Daten |
| Klassenrest c > 0 trotz farbdirekter Pfade und σ₃ = 0 möglich | N | echtes, bewusst nichtminimales 81er-Brent-Verfahren |
| Allgemeiner Satz R(⟨3,2,m⟩) ≥ 79m/16 über F₂ | V | bleibt offen; keine neue allgemeine Steigung beansprucht |

Der Fortschritt ist ein dimensionsunabhängiger Ausschluss einer vollständigen Familie von Konstruktionsangriffen. Gerade die Mehrkopienreparatur, die bisher nur in kleinen Breiten und mit Stichproben versucht wurde, ist jetzt unter der unten präzisierten Einlinienannahme entschieden. Der Rest des universellen Untergrenzenproblems fällt dadurch nicht.

## 1. Ausgang und Begriffe [Ü/H]

Anschluss: Sechzehner-Nachtbericht, insbesondere das Vervollständigungskriterium VC aus dem Fano-K4-Bericht und die tatsächlichen 79er-, 84er-, 89er-Brent-Daten. Arbeite über K der Charakteristik 2 mit den sieben festen binären Punkten P ∈ F₂³∖{0}. Schreibe X = K^m, E = K³⊗X. Produkt links (p,q), rechts (x,y) (die zweite innere Farbkonvention kann durch Umbenennung vertauscht werden). Drei Pfadbilder sind

    p⊗x, q⊗y, (p+q)⊗(x+y).

D_c ist der Spann aller Pfadbilder der Farbe c. Die gesättigten Punkträume sind G_{P,c} = {x : P⊗x∈D_c}. V₀ = Σ_c D_c. Für einen geordneten Rahmen e=(P,Q,P+Q), P≠Q, setze

    U_e = {(x,y,z)∈G_{P,0}⊕G_{Q,1}⊕G_{P+Q,2}: x+y+z=0}.
    C_e(x,y,z) = [P⊗y] ∈ E/V₀.

Das sind lineare Räume und lineare Klassenabbildungen; die 42 Rahmen umfassen alle binären Ω-Linkslabels. Null- oder rang-eins-entartete Rechtswerte stören nicht. VC fordert, dass Σ_e im C_e den ganzen Quotienten E/V₀ aufspannt. Das ist notwendig für jedes vollständige Verfahren mit diesen D_c und binären Linkslabels: Y-Stellen haben Klasse null modulo V₀, und bei einem Brent-Ziel liefern die Ω-Stellen (gegebenenfalls nach Pfadkorrektur) genau die Zielklasse. Es ist auch hinreichend für die Produktpfadarchitektur mit Länge höchstens 3m+Σdim D_c (VC, Ü). Hier wird ausschließlich die notwendige Bedingung verwendet.

Die betrachteten Ausgangsverfahren erfüllen drei exakt nachgerechnete Eigenschaften:

- (A) Alle 21 Punkt-Farb-Tensorräume P⊗G_{P,c} stehen in direkter Summe, und erzeugen V₀. Insbesondere D_c = ⊕_P P⊗G_{P,c}.
- (B) Σ_e C_e : ⊕_e U_e → E/V₀ ist ein Isomorphismus. Es gibt also keine zusätzliche zulässige Rahmenrichtung über das für die Zielklassen nötige Maß hinaus, auch nicht bei vollständiger Punktsättigung.
- (C) Für jede Box (P,c) und **jeden** daran inzidenten Rahmen e₀ spannen die Projektionen aller anderen inzidenten U_e auf G_{P,c} den ganzen Raum G_{P,c}.

Es folgen zwei Satzteile und deren endliches Zertifikat. Wir setzen voraus, dass die Ausgangsblöcke eine direkte Summe in den Rechtskoordinaten bilden. Jeder Block darf separat in den binären Linkskoordinaten geeicht sein, d.h. die Fano-Punkte durch GL(3,2), die drei Farben durch GL(2,2) permutiert. Auch beliebige invertierbare Rechtsbasiswechsel sind zulässig. Keine Einschränkung an die Zahl der Blöcke oder an die Linearität von Löschungen und Reparatur über die Blockgrenzen hinweg.

## 2. Abschlusssätze [H relativ zu (A)–(D)]

### 2.1 R0: reine Löschung

Ersetze in jeder Box G_{P,c} durch einen beliebigen Unterraum H_{P,c}⊆G_{P,c}. Bezeichne mit d die Summe der Kodimensionen dieser 21 Einschränkungen (nicht die Zahl der berührten Boxen). Wegen (A) ist die neue Farbsumme V₀⁻ von Dimension dim V₀−d. Sämtliche H_{P,c} sind schon gesättigt bezüglich der neuen D_c⁻: ein zusätzlicher Punktvektor müsste zuerst in G_{P,c} liegen, und die direkte Summe (A) erzwingt dann, dass er in H_{P,c} liegt.

Alle neuen U_e⁻ sind Unterräume der alten. Wegen (B) ist die gesamte alte Rahmendimension exakt C = 3m−dim V₀. Für d>0 braucht die neue Klassenabdeckung mindestens C+d Dimensionen, kann aber höchstens C aufbringen. Widerspruch.

### 2.2 Löschpreis (DL)

Sei l = Σ_e(dim U_e−dim U_e⁻). Eine einzige nichttriviale lineare Löschung in einer Box ist eine nichtnullige Funktion f auf G_{P,c}. Nach (C) kann f nicht auf allen bis auf einen Rahmen verschwinden. Daher verliert die Rahmensumme an wenigstens zwei Stellen je mindestens eine Dimension: l≥2.

Für d≥2 gilt sogar l≥3. Wähle zwei unabhängige gelöschte Funktionale.

1. Liegen beide in derselben Box: Falls nur zwei Rahmendimensionen verlorengingen, müssten genau zwei Rahmen je Rangverlust eins haben (ein einziger Rahmen widerspricht (C)). Das zweidimensionale Funktionalenbüschel hat auf jedem der beiden Rahmen eine höchstens eindimensionale Bildrestriction. Es gibt also eine nichtnullige Kombination, die auf einem davon verschwindet. Diese Kombination verschwindet zugleich auf allen Rahmen außerhalb der beiden, entgegen (C).
2. Liegen sie in verschiedenen Boxen: Die beiden Inzidenzlisten teilen höchstens einen Rahmen. Jedes Funktional trifft mindestens zwei Rahmen; die Vereinigung umfasst damit mindestens drei.

Weitere Löschungen können l nicht verkleinern. Dies ist ein voller Linearitätsbeleg; auch Funktionale, die beliebig viele Kopien gleichzeitig koppeln, werden erfasst.

### 2.3 Der Sättigungspreis (D) für eine neue Linie

Für jede Farbe c und Rahmen e=(P₀,P₁,P₂) bilde im **Farbquotienten E/D_c**

    J_{c,e} = (D_c + P_c ⊗ (G_{P_d,d}+G_{P_f,f}))/D_c,
    {d,f}={0,1,2}∖{c}.

Die Quotientenbildung ist wichtig: Es wäre falsch, nur die sechs inzidenten Rahmen der Box zu betrachten, wo man den neuen Punktgenerator ursprünglich einfügt. Eine echte neue Linie kann durch Sättigung mehrere Punktboxen zugleich öffnen.

Die vierte Eigenschaft der Daten ist:

- (D) Jede nichtnullige Linie im Farbquotienten liegt in höchstens drei der 42 Räume J_{c,e}. Äquivalent: jeder Schnitt von vier verschiedenen J_{c,e} ist null.

Das ist eine endliche lineare Schnitteigenschaft, nicht eine Auszählung der Linien des Körpers. Sie wird unten durch die vollständige Schnittabschlussliste zertifiziert.

Nach beliebigen Löschungen füge genau eine Punktlinie K(P⊗z) zu einem D_c⁻ hinzu. Falls P⊗z∈D_c, bleibt der neue Pfadraum in der alten Architektur; solange die Gesamtfarbdimension gesunken ist, greift das R0-Argument auch nach Sättigung.

Sonst sei δ=[P⊗z]≠0 in E/D_c. Die neue Farbfläche ist D_c⁺=D_c⁻+K(P⊗z); ihr Schnitt mit D_c ist genau D_c⁻. Für jeden Rahmen muss die neue Punktkomponente in Farbe c die Bedingung x_c=x_d+x_f erfüllen; die beiden anderen Punktkomponenten befinden sich weiterhin in ihren alten Räumen. Subtraktion zweier Lösungen mit demselben Quotientenwert in E/D_c liefert eine alte eingeschränkte Lösung. Also besitzt U_e⁺/U_e⁻ Dimension höchstens eins; diese Dimension kann nur dann positiv sein, wenn δ∈J_{c,e}. Dies umfasst zusätzliche gesättigte Punktvektoren auch an anderen Punkten derselben Farbe. Nach (D):

    Σ_e dim U_e⁺ ≤ C − l + 3.                  (RP)

### 2.4 R1: eine Linie reicht nicht

Eine Nettoverbesserung der Farbdimension erfordert bei einer tatsächlich neuen Linie d≥2. Die neue V₀-Dimension ist höchstens dim V₀−d+1 (Farbüberlappung kann sie noch weiter verringern); daher benötigt die Klassenabdeckung mindestens C+d−1≥C+1. Dagegen DL und RP:

    Σ_e dim U_e⁺ ≤ C − 3 + 3 = C.

Widerspruch. Das Argument unterscheidet sich vom kleinen Zwei-Löschungen-eine-Ergänzung-Test: Es gilt für beliebig viele Löschungen, alle linearen Unterräume und die volle Sättigung. Bei d>2 ist die Lücke noch größer.

Für einen Ausgangsblock mit m=16, r=79 ergibt sich, dass kein Verfahren innerhalb dieser Einlinienreparaturarchitektur den Sechzehnerwert verbessert, auch nicht über eine Erweiterung mit weiterhin binären Linkslabels. Für z.B. 79n+84a+89b ist entsprechend die konkrete Ausgangslänge nicht durch eine solche Reparatur zu unterbieten. Die letzteren Ausgangslängen sind nicht selbst Gleichheit im Sechzehnersatz.

## 3. Warum die Reichweite tatsächlich unbeschränkt ist [H]

Alle Summen/Schnitte der beteiligten linearen Räume sowie der Kernel x+y+z=0 vertauschen mit direkter Summe und Körpererweiterung. Daher gelten (A), (B), (C) für alle Blockzahlen und alle genannten Eichungen. Eine blockübergreifende neue Quotientenlinie δ besitzt mindestens eine nichtverschwindende Projektion δ_i auf einen alten Block-Farbquotienten. Jeder Rahmen, der δ enthält, muss δ_i in seinem entsprechenden J_{c,e} enthalten. Auf jedem Einzelblock gilt (D) bei beliebiger Eichung, deshalb gibt es auch hier höchstens drei solche Rahmen. Das ist unabhängig davon, ob die übrigen Projektionen von δ mit δ_i linear gekoppelt sind.

Ein K-Verfahren mit binären Linkslabels kann zudem bei endlicher Erweiterung K/F₂ auf F₂ absteigen, indem jede Spalte und jeder Produktterm durch den Grad der Erweiterung vervielfacht wird. Dies folgt daraus, dass die linke Linearform schon binär ist und die beiden rechten/outputseitigen skalaren Operationen K-linear sind. R1 sperrt somit auch diese spezielle Abstiegskonstruktion. **Nicht** erfasst werden neue Linkslabels über K ohne binäre Form, ein neuer gemeinsamer Rechtsquotient, zwei unabhängige neue Linien, eine nicht punktweise Einschränkung des ursprünglichen D_c oder allgemeine nicht-produkthafte Pfadtupel.

## 4. Zertifikat und Gegenproben [N]

Alle drei Quelldatensätze werden neu auf sämtlichen 6·2m Brent-Koeffizienten geprüft. Der 79er ist die frühere s0-Datei des Fano-K4-Prüfers, die 84er- und 89er-Daten sind die beiden ursprünglichen binären Konstruktionsdaten (aus dem Repo-Stand der früheren Berichte übernommen, unverändert).

| m/r | dim V₀ | Σ dim U_e | Zahl (C)-Tests | maximale Treffer je Farbe |
|---|---:|---:|---:|---|
| 16/79 |31|17|126|1,2,3|
| 17/84 |33|18|126|2,2,3|
| 18/89 |35|19|126|2,2,3|

Die 126 Tests sind je eine der 21 Boxen und einer ihrer sechs inzidenten Rahmen. Leere Boxes zählen mit, sodass keine Abdeckungsausnahme stillschweigend entfernt wird.

Für (D) generiere sämtliche nichtnulligen verschiedenen Schnittunterräume der J_{c,e}. Beginne mit den J selbst; schneide jedes neu auftretende Element mit allen J und füge es in kanonischer Basis hinzu. Mit Induktion über die Zahl der Schnittfaktoren erhält man jede beliebige nichtnullige Schnittmenge. Es gibt bei 79 je Farbe nur 36,31,33 verschiedene nichtnullige Schnittunterräume. Für jeden wird geprüft, in wie vielen J er liegt; maximale Treffer 1,2,3. Entsprechend bei 84: 34,33,28; bei 89: 37,35,33. Sämtliche Rechnungen sind bitgenaue binäre Gauß-Elimination. Ranggleichheiten bleiben nach Erweiterung erhalten, weshalb keinerlei Aufzählung über Erweiterungskörper nötig ist.

**Gegenprobe A.** Allein das Punktbild reicht nicht. Für jeden c berechne die Schnitte der sieben Quotientenräume (D_c+P⊗X)/D_c. Bei 79 sind 9,12,12 der 21 verschiedenen Punktpaare nichttrivial; bei 84: 9,9,12; bei 89: 9,12,12. Es gibt tatsächlich Quotientenlinien, welche bei der Sättigung mehrere Boxen öffnen; daher ist der Quotiententest J unverzichtbar.

**Gegenprobe B.** Für eine künstliche Breite1-Anordnung mit D₀=0 und zwei vollen Farbflächen trifft eine neue Linie sechs Rahmen. Die Zahl drei ist also nicht aus der bloßen Fano-Inzidenz ableitbar.

**Gegenprobe C.** Bei einer Breite2-Anordnung mit nur einem Rahmen und den drei rechten Werten 1,2,3 im Binärmaskensinn existiert genau ein nichtnulliger Rahmenparameter. (C) gilt dort nicht. Eine einzige Boxlöschung kann somit bloß eine Rahmendimension kosten. Diese künstlichen Kontrollen sind keine Gegenbeispiele zum Sechzehnersatz.

## 5. Klassenrest ohne ausgelassene Y-Kopplung [N]

Der Rest c = dim(Λ∩Klassenkern) darf auch bei σ₃=0 und farbdirekten Pfaden nicht einfach gestrichen werden. Ein exakter Brent-Gegenzeuge zu dieser Hilfsbehauptung liegt bei (m,r)=(16,81) vor. Er entsteht aus dem 79er durch zwei zusätzliche Y-Produkte: wähle eine nichtnullige Gruppenrelation λ im 79er mit Klassenrepräsentant N(λ) vom Matrixrang zwei. Füge zwei farbdirekte Pfadpaare hinzu, von denen je eines die beiden fehlenden Rang-eins-Summanden von N(λ) in den Zielpfadraum einbringt; die beiden jeweils anderen Pfade werden frisch und unabhängig gewählt. Die Ausgabekoeffizienten der beiden neuen Stellen sind null, bewusst nichtminimal. Der volle Datensatz ist als c_positive.json mitgeliefert; die Prüfung benutzt sämtliche Brent-Koeffizienten und die tatsächlichen Pfadränge, nicht nur formale Label.

Kontrollwerte: o=17, dim V₀=35, Σ dim D_c=35, dim V_path=33, θ=2, σ₁=4, σ₃=0, b=2, c=1; alle 81 A⊗B-Produkte unabhängig. Die Gruppenrelationen haben also ein echtes Klassenkern-Stück. Zugleich wird die Produktpfad-Sättigung (θ=0) gerade nicht erfüllt. Ein pauschaler Ausschluss über Produktunabhängigkeit, Farb-Direktheit und σ₃=0 würde diese Daten fälschlich ausschließen. Kein Gegenbeispiel zur Ranguntergrenze, welche auf minimale Verfahren zielt.

## 6. Was an der universellen Aufgabe fehlt [V]

R1 ist ein konstruktiver Starrheitsbefund, keine Schleife in der LP-Steigung. Die präzise Grenze lautet nun: Geläufige 79er-Blöcke können innerhalb des Produktpfadmodells weder durch bloßes Einschränken noch durch einen einzigen über alle Kopien frei gewählten zusätzlichen Punktgenerator unterboten werden. Schon zwei unabhängige neu hinzugefügte Linien können neue Rahmen durch gegenseitige Unterstützung erzeugen, die vorher in keinem J-Schnitt zu finden waren. Dazu sind simultane Quotientenräume nötig.

Für den allgemeinen Beweis bleibt der gemeinsame Preis von Punktdefekt ΔΩ und Klassenredundanz c in minimalen Verfahren entscheidend. Der 81er zeigt, dass reine lokale Rangaussagen, selbst bei σ₃=0, hier nicht reichen. Eine Minimalitätsaussage über das gleichzeitige Ersetzen der gekoppelten Y- und Ω-Produkte könnte die Differenz zwischen diesen bewusst nichtminimalen Beispielen und echten Gegenverfahren erfassen. Das ist der nächste Ansatz; der allgemeine 16er-Satz bleibt offen.

## 7. Prüfer

POSIX-run.sh bestimmt seinen eigenen Ordner, prüft SHA256SUMS, erzeugt die Ausgabe neu und vergleicht sie bytegenau mit reference.txt (ohne Laufzeiten). Python 3, nur Standardbibliothek; kein externer Download und kein scipy. Mit gesetztem PYTHONSAFEPATH getestet. Kein Lean-Lauf, keine unabhängige Gegenlese in dieser Lieferung.
