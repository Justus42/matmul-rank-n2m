Außerhalb der Stufen, ungeprüft, kein Status.

# 13.3, π′ = 4: Klasse 13 über den Zweierschnitt vollständig ausschließen

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Die drei ursprünglichen Farbhüllen D₆,D₇,D₈ bilden auch in E=A⊗X eine direkte Summe, Rang 27. Nach Abtrennen von S hat ihr Bildspann Rang mindestens 21. | hergeleitet | alle 20 Eingangsmodelle von Klasse 13 |
| Für zwölf Modelle (gemeinsamer äußerer Träger U der beiden Richtungen u,v) induziert der lineare H-Generator einen Zweizeilenstift auf dem Elf-Spalten-Quotienten. Neben drei unabhängigen gewöhnlichen Auswertungen existiert darin eine Auswertung auf A/⟨U⟩, welche den gemeinsamen zweidimensionalen Restkern bijektiv trifft. | hergeleitet | I=e_i mit R=U+P_i, oder I=e₁+e₂ mit R=P₁+P₂ |
| Eine zweite solche Auswertung kann nicht vom ersten und den drei gewöhnlichen Auswertungen unabhängig sein. Unter allen 262.143 von null verschiedenen normierten Formen haben nur 5.463 einen möglichen Pfadspann von Rang≥21; selbst deren großzügig erlaubter gesamter Ausgabespann hat Rang höchstens 31 statt 33. | hergeleitet, vollständige Rechnung | derselbe Elf-Spalten-Quotient, keine Klassifikation aller 55er vorausgesetzt |
| Abhängigkeit führt zu einer nichtnulligen binären Koeffizientenabbildung mit Bild ⟨U⟩. Die aktiven Ω-Klassen haben dann in A/⟨U⟩ sämtlich Bild null, obwohl sie dort einen Zweierraum aufspannen müssen. | hergeleitet, nachgerechnet | die zwölf gemeinsamen-Träger-Modelle |
| Die acht übrigen Modelle erlauben nur κ₀=8,j=12. Im eindimensionalen Inaktivenschnitt ist bei keiner der 120 vorgegebenen Schlüsselauswahlen auch nur jeder aktive Schlüssel realisierbar. | hergeleitet, nachgerechnet | I=e_i mit R=U |
| **Klasse 13 ist damit leer.** Alle 74 Signaturen in 20 Zeilen entfallen, darunter sieben ganze Registerzeilen. | hergeleitet unter den angegebenen Eingängen, nachgerechnet | genau dieser Auftrag; kein Schluss zu anderen Klassen oder π′=3 |

Der wesentliche neue Schritt ist eine Rangobstruktion auf einem **kanonischen Elf-Spalten-Quotienten**, nicht die nicht verfügbare vollständige Klassifikation aller 55er. Die frühere Untergrenze 55 wird für den Ausschluss selbst nicht benötigt: Es genügt, dass die beiden Trägerrichtungen unabhängig sind, der Quotient die ganze Ausgabe enthält und die Farbhüllen im ursprünglichen Raum direkt sind.

## 0. Eingänge, Reichweite, Konventionen

**Übernommen.** `auftrag-chatgpt-13-3-klasse-dreizehn-schnitt.md` auf main, Blob c7a11788efd3e0d491f5db6d819c9b04d5b20fb7; vollständig gelesen. Alle relativen Berichtspfade ohne anderes Präfix liegen unter `erkundung/moonshots/3213-fanokern/`.

- `chatgpt-13-3-klassen-elf-bis-dreizehn.md`, insbesondere §§3–5 (Blob b5faa4e33686c593202eadfbec088b7e0222d8f7): die 20 Punkt-/Label-/Normalenmodelle, gemeinsame Trägerform, tatsächliche Schlüsselteilmengen und der Schnitt S. Die vorherige Herleitung ist noch nicht gegengelesen; die hier benutzten Modellannahmen und Trägerformen werden als Eingänge kenntlich gemacht.
- `fable-13-3-rest.md` §§0–2 und `gegenlesung-fable-13-3-rest.md` §1.1–1.2: Klassenraum E/E_Y, Formeln der drei Vertreter und Direktheit von B^E⊕S_Paket.
- `chatgpt-13-3-pi-drei.md` §3.2, `chatgpt-13-3-pi-vier.md` §§1–2, `chatgpt-13-3-pi-vier-theta-zwei.md` §§1–3 und Gegenlesungen `gegenlesung-13-3-pi-drei-kern.md`, `gegenlesung-13-3-pi-vier-werkzeuge.md`: Paketnormalform, generischer H_v-Raum der Dimension vier, gemeinsame Keilabbildung und voller Rang zwölf der generischen Rechtsauswertung (u des ursprünglichen Nebenprofils ist null). Ferner σ≠0 bei β_max≤8.
- Die binäre Koeffizientendarstellung in `chatgpt-13-3-stationaritaet.md` §3.2 wird in §2 unten für die vorliegenden Modelle direkt aus der gemeinsamen Keilabbildung hergeleitet, ohne die Hasse-Stationarität oder eine Einschränkung j=13.
- Zum Kontext des 55ers: `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md`, Ergebnistabelle und §1, nennt zusammen mit `codex-astra-a11-a12-f2.md` den binären Ausschluss der Länge 54 für m=11 und die Hopcroft–Kerr-Obergrenze 55. Die dortige Profilkette gilt für alle binären Verfahren der Länge 54, also auch für farbgetrennte; sie **klassifiziert keine** optimalen Verfahren der Länge 55. Für die Gleichheit dim V_S=3 im vorigen Bericht wird ihre Untergrenze über Fable, `erkundung/a10-a12/fable-beweisarchitektur.md` §3, Lemma S, gebraucht. Der Ausschluss in dieser Notiz benötigt die Gleichheit nicht; daher entsteht hier keine neue Abhängigkeit von einer 55er-Klassifikation oder der Untergrenze 55.

**Übernommen, Notation.** A=F₂³, X=F₂¹³, E=A⊗X. Produkt (p,q)⊗(x,y) hat Pfad (p⊗x,q⊗y,(p+q)⊗(x+y)), Kern τ(E). V hat Rang25 und in R=Π⁻¹(V) gibt es eine Basis aus 48 Y und 16 Ω. Der Reihenfolge der Farbränge (6,7,8) entsprechen hier die Indizes c=0,1,2. Der Defektraum der Pakete ist T=F₂². Die ursprünglichen Farbhüllen D_c haben Dimensionen (8,9,10), die reinen B_c Dimensionen (6,7,8). E_Y=B^E⊕S_Paket hat Dimension23, wobei B^E=Σ_c B_c direkt ist und S_Paket von den beiden Paketsummen P_i⊗(r_{i0}+r_{i1}+r_{i2}) erzeugt wird. Die Ω-Klassen bilden eine Basis von E/E_Y.

Die beiden Paketpunkte sind verschieden, normiert P₁=1,P₂=2. Ein gemeinsamer äußerer Punkt U (binär einer von 4,5,6,7) trägt die 8erfarbe: Nach reinen Korrekturen sind deren Paketrechte beide u, mit U⊗u∈B₂. Die gemeinsame Keilabbildung hat
```
σ(e_i) = (P_i∧U)⊗γ, γ ≠ 0,       F = F₂(z), γ ∈ H_v*.
```
In der Siebenerfarbe (c=1) ist t₇=1. Das eindeutige Relationslabel ist I. Für I=e_i (i=1,2) liegt nach reiner Korrektur der betreffende Paketrechtsträger v an P_i, und D⊗v ist rein, D=P_i+R, R der Fremdpunkt der Siebenerfarbe. Für I=e₁+e₂ kann man beide Paketrechte in der Siebenerfarbe auf denselben v normieren. Bei I=e_i ist v≠0, im zweiten Fall ist v nicht in W₇ (wegen t₇=1). Die 16−κ₀ aktiven Ω haben die Eingabeschlüssel (p,q,a,b) aus den tatsächlich ausgewählten Schlüsselteilmengen. Der Prüfer übernimmt exakt diese Modelle und Zeilen; es findet keine neue Suche an anderen Klassen statt.

## 1. Die ursprünglichen Farbhüllen sind gemeinsam unabhängig

**Hergeleitet.** Aus der generischen Keilgleichung auf V und dem Nullsummen-Labelmodell folgt für jedes d_c∈D_c mit Label t_c∈T:
```
λ_c · (äußerer Keil der Auswertung von d_c) = σ(t_c).
```
Der generische innere Parameter kann so gewählt werden, dass die inversen Gewichte, gemeinsam skaliert, (1,z,1+z) lauten (TZ §4). Die beiden Normalen P₁∧U und P₂∧U sind unabhängig, weil P₁,P₂,U eine Basis von A bilden. Daher ist σ als Abbildung T_F→Λ²A_F⊗H_v* injektiv.

Angenommen d₀+d₁+d₂=0 in E. Wende den äußeren Keil der gemeinsamen generischen Auswertung an. Nach Multiplikation mit dem ersten Gewicht ergibt sich
```
σ(t₀) + z σ(t₁) + (1+z) σ(t₂) = 0.
```
Die Injektivität über F und der Koeffizientenvergleich der **binären** Labeltupel liefern t₀=t₁=t₂=t. Die Summe der drei d_c ist dann ein Element von B^E plus die durch t markierten Paketsummen. Weil B^E und die beiden Paketsummen in E_Y unabhängig sind, folgt t=0 und danach d₀=d₁=d₂=0 (Direktheit von B^E). Also
```
D^E := D₀ + D₁ + D₂ = D₀ ⊕ D₁ ⊕ D₂,  dim D^E = 27.       (1)
```
Diese stärkere Direktheit der Farbhüllen folgt aus dem **gemeinsamen nichtverschwindenden Keil mit zwei unabhängigen Normalen**; sie ist nicht die bloße Farbtrennung von V.

Nach Projektion auf X/S mit dim S=2 hat A⊗S Dimension sechs. Das Bild D′^E der Summe D^E besitzt deshalb sicher Rang
```
dim D′^E ≥ 27−6 = 21.                                      (2)
```
Das ist die für den neuen Test nötige Schranke. Unter der früheren Sättigung hat der projizierte Produktspann Rang55, V′ Rang22, und D′₀,D′₁,D′₂ Dimensionen (8,7,7), sein Farbkanalprodukt also Rang22. Aus (1)–(2) folgt für dessen Summe in A⊗(X/S) Rang 21 oder22. Die Direktheit der ursprünglichen Farbhüllen beseitigt die zuvor unklare Ranguntergrenze der Farbsumme im Quotienten; wir brauchen keine Annahme der Direktheit dort.

## 2. Drei konstante Auswertungen und genau ein beweglicher Generator

**Hergeleitet.** Schreibe die generische Auswertung als ℰ:X_F→A_F⊗M, M=H_v*, dim M=4. Für h∈H_v entspricht deren h-Koordinate einer Abbildung h:X_F→A_F. Für jedes Produkt ist h(zx+y) parallel zu zp+q. Äquivalent ist
```
λ₀ (p∧h(x)) + λ₁(q∧h(y)) + λ₂((p+q)∧h(x+y)) = 0.
```
Diese Gleichung sieht man durch Ausmultiplizieren von (zp+q)∧h(zx+y) (λ=(z(z+1),z+1,z)). Da die Pfade V erzeugen, beschreibt sie genau die generischen linearen Bedingungen, die hier benutzt werden.

Der Annullator des nichtnulligen γ in H_v ist dreidimensional. Er besteht genau aus den h, welche die puren Werte sowie alle sechs Paketwerte farbweise ausrichten (Keile null). Diese Bedingungen sind binär. Wähle eine binäre Basis h₁,h₂,h₃ dieses Raums. Der gemeinsame Auswertungsrang neun dieser drei Abbildungen folgt aus dem übernommenen vollen Rang zwölf: die Projektion einer surjektiven Abbildung A_F⊗H_v* auf drei unabhängige Koordinaten ist surjektiv und der binäre Rang ändert sich bei Erweiterung zu F nicht.

Mit N_i=P_i∧U wähle einen generischen h mit γ(h)=λ₀. Die rohen Paketkeile lauten nun für beide i:
```
N_i, z N_i, (1+z) N_i.
```
Die lineare Abbildung auf die sechs rohen Paketkeile, gemeinsam mit den reinen Ausrichtungsbedingungen, ist über F₂ definiert. Weil ihre rechte Seite Grad eins hat, liegen beide Koeffizientenvektoren der rechten Seite im binären Bild (Gauß-Elimination über F₂ oder Koeffizientenvergleich nach Nennerbeseitigung). Wähle binäre Urbilder φ₀,φ₁. Ihre rohen Paketkeilwerte sind
```
φ₀: (1,0,1)·N_i;     φ₁: (0,1,1)·N_i.
```
Die reinen Keile sind null. Damit erfüllt φ₀+zφ₁ die gewichteten Gleichungen auf V und hat γ-Wert λ₀. Somit bildet h₁,h₂,h₃,φ₀+zφ₁ eine F-Basis von H_v. Dieser Schluss folgt unmittelbar aus der gegebenen Keilrichtung; keine Übertragung eines Stationaritätssatzes erforderlich.

Insbesondere ist jede nichttriviale binäre Kombination der zwei beweglichen Koeffizienten, beliebig korrigiert durch h₁,h₂,h₃, in den drei Farben mit einem der drei Bittripel (1,0,1),(0,1,1),(1,1,0) versehen. Das Tripel wird im Folgenden ε genannt.

## 3. Zwölf gemeinsame-Träger-Modelle: Auswertungen auf dem 55er

### 3.1 Zwei Richtungen im Schnitt mit demselben äußeren Punkt

**Hergeleitet.** Es gibt zwei Fälle mit gemeinsamem Träger U:

- I=e_i, R=U+P_i. Dann ist D=P_i+R=U, also U⊗v rein in Farbe 1 und P_i⊗v Paketvertreter.
- I=e₁+e₂, R=P₁+P₂. Dann sind P₁⊗v und P₂⊗v beide Paketvertreter in Farbe 1.

Aus der rohen Keilform des vorigen Abschnitts und den ausgerichteten reinen Tensoren bzw. den beiden unabhängigen Paketpunkten erhält man **exakt**
```
              u       v
h_j (j≤3)     0       0
φ₀            U       0
φ₁            U       U.
```
Bei u benutzen wir U⊗u rein und beide Paketkeile in Farbe 2. Bei v im ersten Fall benutzen wir U⊗v rein und den Keil an P_i, im zweiten Fall die zwei unabhängigen Keile an P₁,P₂. Folglich sind u,v binär unabhängig. Die drei Konstanten verschwinden auf S=⟨u,v⟩. Beide beweglichen Koeffizienten haben auf S Bild in der Geraden ⟨U⟩.

Setze Z=X/S (Dimension elf) und B=A/⟨U⟩ (Dimension zwei). Die drei Konstanten induzieren
```
h' : Z → A⊗F₂³       Rang 9, Kern K′ der Dimension 2.
```
Modulo U induzieren φ₀ und φ₁ ferner binäre Abbildungen ψ₀,ψ₁: Z→B. Aus dem vollen generischen Rang zwölf folgt: Auf dem gemeinsamen Kern der drei Konstanten in X hat φ₀+zφ₁ generisch Rang drei; modulo U also Rang zwei. Da beide modulo U auf S verschwinden, hat ψ₀+zψ₁ auf K′ generisch Rang zwei. Sein homogenes 2×2-Determinantenpolynom ist vom Grad zwei und nicht null. Ein solches Polynom über F₂ kann nicht an allen drei Projektivpunkten (1,0),(0,1),(1,1) verschwinden (die beiden Quadratkoeffizienten und dann der Mischkoeffizient wären null). Also existiert unter ψ₀,ψ₁,ψ₀+ψ₁ eine Abbildung ψ, welche K′ bijektiv auf B abbildet. Wähle als zweiten Koeffizienten η eine unabhängige **formale** binäre Kombination der beiden φ-Koeffizienten, modulo U und S gelesen. Weder ψ,η als tatsächliche Abbildungen noch ihre Klassen modulo den drei projizierten Konstanten müssen vorab unabhängig sein; diese Fallunterscheidung ist wesentlich.

**Hergeleitet – genaue Ausrichtungsaussage.** Für jeden projizierten einfachen Farbgenerator P⊗r′ gilt h′(r′)∈P⊗F₂³ und ψ(r′),η(r′)∈⟨P mod U⟩. Bei den reinen Generatoren folgt dies aus Ausrichtung, bei den Paketrepräsentanten P_i aus P_i≠U und dem Paketkeil als Vielfaches von P_i∧U: seine Projektion in Λ²B verschwindet. Bei P=U müssen die beiden B-Werte **null** sein. Das folgt für die reinen Generatoren direkt; Paketrepräsentanten der gewählten Basis liegen nicht an U.

Dasselbe gilt für die Endpunkte **aller tatsächlich projizierten Ω**. Denn bei P≠U reicht die Keilgleichung modulo U. Bei P=U reicht diese Gleichung allein gerade nicht! Wir benutzen hier zusätzlich, dass in den zwölf gemeinsamen-Träger-Modellen am Punkt U in allen drei Farben nur das Nulllabel erlaubt ist. Der Prüfer kontrolliert das direkt aus den Punkt-/Labelmengen. Für inaktive Ω gilt es ohnehin. Dann ist der Rohwert an U rein, und beide modulo U gelesenen Koeffizienten verschwinden. Ohne diesen Zusatz wäre die folgende Normalform für Ω nicht gerechtfertigt.

Damit existieren in Z drei gewöhnliche Auswertungen und eine zusätzliche B-Auswertung mit diesen tatsächlich gemeinsamen Eigenschaften. Die gesamte kombinierte Abbildung
```
Z → (A⊗F₂³) ⊕ B,  r' ↦ (h'(r'),ψ(r'))
```
ist ein Isomorphismus (Rang neun plus Isomorphie auf K′). Wir benutzen diese Koordinaten; U lässt sich durch einen GL(A)-Wechsel auf 4 normieren, mit B in den ersten zwei Koordinaten.

### 3.2 Die Abhängigkeitsalternative ist eine skalare Abbildung im Original

**Hergeleitet.** Sind η und ψ modulo der drei auf B projizierten konstanten h_j abhängig, so gibt es eine nichttriviale Kombination der beiden beweglichen Koeffizienten plus einer Kombination der h_j, deren Bild in A in ⟨U⟩ liegt. Denn nach Projektion auf B verschwindet sie auf Z und schon auf S. Diese binäre Abbildung sei φ=U·χ mit einem Nichtnullfunktional χ auf X. Sie ist nicht null: Die zwei beweglichen Koeffizienten haben unabhängige Bitsequenzen der Paketkeile, und h_j haben Nullkeile. Für φ erhalten wir eines der drei Nichtnulltripel ε aus §2. Da P₁,P₂≠U, erzwingt die Keilform
```
χ(r_ic) = ε_c  (beide Pakete).
```
Auf reinen Rechten r mit Punkt P≠U ist χ(r)=0. Auf den beiden Paketsummen ist χ des rechten Summenwerts null, weil ε₀+ε₁+ε₂=0. Also liegt das gesamte Bild von E_Y unter id_A⊗χ in ⟨U⟩. Da χ nicht null ist, induziert
```
E/E_Y → A/⟨U⟩
```
eine surjektive lineare Abbildung. Inaktive Ω haben hier Bild null: ihre drei reinen Endpunkte nutzen verschiedene Fano-Punkte, und eine nichtnullige skalare rechte Zweierbelegung hat zwei nichtnullige Farbwerte. Beide müssten gleichzeitig am einzigen Punkt U liegen, unmöglich.

Für einen aktiven Schlüssel (p,q,a,b) setze A_a=a₁P₁+a₂P₂, A_b=b₁P₁+b₂P₂, x_s=χ(x), y_s=χ(y). Die notwendigen rohen Keilgleichungen lauten
```
p∧U x_s       = ε₀ A_a∧U,
q∧U y_s       = ε₁ A_b∧U,
(p+q)∧U(x_s+y_s) = ε₂(A_a+A_b)∧U .
```
Nach Fables Satz 1 hat dieselbe korrigierte Klasse in den drei Vertreterformeln nach Anwendung von χ genau
```
q x_s + ε₀ A_b,
p y_s + ε₁ A_a,
q(x_s+y_s)+ε₂ A_b.                                         (3)
```
Alle diese Bilder liegen modulo U bei jedem zulässigen Schlüssel in null. Von Hand: Wenn die drei Farbpunkte modulo U alle nichtnull sind, sind die ersten beiden unabhängig. Dann ergeben die drei rohen Gleichungen (und dass genau eines der ε_c null ist) unmittelbar ̄q x_s=ε₀ ̄A_b, ̄p y_s=ε₁ ̄A_a und ̄q(x_s+y_s)=ε₂ ̄A_b. Wenn eine Farbe den Punkt U hat, ist ihr Label null; die anderen zwei Labels sind gleich und die beiden projizierten Punkte gleich. Die beiden nichttrivialen Gleichungen plus ε₀+ε₁+ε₂=0 geben dieselben drei Identitäten. Somit ist (3) null modulo U. Diese Argumentation betrifft rohe Keilgleichungen, nicht nur den Rang eines isolierten σ-Koeffizienten.

**Nachgerechnet (kürzerer exakter Kontrolltest).** Der Prüfer zählt für jedes der zwölf Modelle und alle drei ε die vier möglichen skalaren Rechtsbelegungen für sämtliche neun erlaubten Schlüssel und berechnet die drei Ränge nach (3) modulo U. In allen 36 Kombinationen ist das Rangtripel (0,0,0). Der **ganze großzügige Schlüsselvorrat** liefert bereits kein Bild; eine Achter-/Neunerauswahl kann das nicht verbessern. Dies bestätigt die obige Herleitung.

**Hergeleitet.** Das widerspricht der Surjektivität der Ausgabeklassen auf A/⟨U⟩. Die Abhängigkeitsalternative ist daher ausgeschlossen. Dieser Schluss verwendet die ursprünglichen E_Y-Klassen, nicht nur den Rang eines eindimensionalen unverfeinerten Schnitts.

## 4. Die unabhängige Alternative: endliches Normalformproblem auf elf Spalten

### 4.1 Beschreibung aller möglichen reinen Werte

**Hergeleitet.** Es verbleibt, dass η von ψ und den drei auf B projizierten Konstanten unabhängig ist. Im eben gewonnenen Isomorphismus
```
Z = (A⊗M₀) ⊕ B,    M₀=F₂³,  B=A/⟨U⟩, U=4
```
muss jeder einfache Farbgenerator des Quotienten die Gestalt P⊗R(P,h) haben mit
```
h=(α,d) ∈ F₂³⊕F₂,
R(P,h)=(P⊗α, P̄ d).
```
Das folgt aus der Ausrichtung von h′ und ψ. Bei P=U ist d unsichtbar. Jede weitere lineare Abbildung nach B hat die Form
```
η(P⊗α,b) = Σ_{i=1}^3 F_i(P) α_i + T b
```
mit F_i:A→B und T:B→B binären Matrizen. Die Zusatzbedingung für einen reinen Vektor ist
```
Σ_i F_i(P) α_i + T P̄ d ∈ <P̄>.                          (4)
```
Bei P=U bedeutet dies beide Komponenten null.

Wir können zu η beliebige Linearkombinationen der drei über A→B projizierten Konstanten und von ψ addieren, ohne die Bedingung (4) auf den tatsächlichen Generatoren zu ändern. Normiere das Matrixbit (erste Ausgabe, erste Eingabe) jedes F_i und von T auf null, indem gegebenenfalls die Projektionsmatrix A→B bzw. I_B addiert wird. Die Abbildung η ist unabhängig, also bleibt mindestens ein Bit nichtnull. Exakt 3·5+3=18 freie binäre Bits, somit 262.143 Nichtnullformen. Hier wird weder Punktsymmetrie noch Farbreihenfolge benutzt, um Kandidaten wegzulassen.

### 4.2 Rang der erlaubten reinen Hülle, exakter Vorfilter

**Hergeleitet.** Ohne (4) ist die Hülle aller P⊗R(P,h) von Rang 23. Formal gibt es je außenliegendem P vier Parameter, am P=U drei, zusammen 27. Die ersten drei Parameter tragen je die sieben P⊗P in A⊗A; deren Rang ist sechs und einzige Relation die Summe über alle sieben Punkte. Der letzte Parameter trägt die sechs P⊗P̄, P≠U; deren Rang ist fünf, einzige Relation die Summe aller sechs (Projektion der sieben symmetrischen Werte). Damit besteht der Kern des 27-dimensionalen formalen Punktraums genau aus vier gemeinsamen Parameterkoordinaten, die auf allen Punkten gleich sind (d nur außerhalb U).

Für jedes der sechs P≠U entspricht (4) genau einer skalaren Zeile über den vier Parametern; sie kann null sein. Sei h die Anzahl nichtnulliger solcher Zeilen. Am U erhält man zwei Zeilen über den drei α-Koordinaten, deren gemeinsamer Rang r sei. Auf dem vierdimensionalen **Kern** des ursprünglichen Punktraums müssen die vier gemeinsamen Parameter alle diese Zeilen erfüllen; deren gestapelter Rang sei g. Die erlaubte Hülle L_η hat folglich
```
dim L_η = (27−h−r)−(4−g) = 23−h−r+g.                  (5)
```
Dieses ist eine exakte Rangformel, kein bloßer erwarteter Rang. Das Programm kontrolliert die freie Hülle Rang23 direkt und zählt alle normierten Nichtnullformen mittels (5).

Nach (2) muss dim L_η≥21 gelten. Es genügt also, nur diese Nichtnullformen im zweiten Vollspanntest zu behalten.

### 4.3 Gemeinsamer voller Ausgabetest

**Hergeleitet.** Für ein projiziertes Ω mit linker Matrix (p,q) haben die drei rechten Werte nach h′-Auswertung und ihrer Summenrelation denselben α: Weil p,q unabhängig sind, folgt aus p⊗α₀+q⊗α₁=(p+q)⊗α₂ zunächst α₀=α₁=α₂. Unter ψ folgt dasselbe für d, wenn p̄,q̄ unabhängig sind. Liegt U auf der linken Geraden, ist an U der B-Wert null und die zwei anderen sind gleich; wiederum lässt sich ein gemeinsames d wählen (an U ist es unsichtbar). Damit haben die drei rechten Werte die Form R(p,h), R(q,h), R(p+q,h) für **dasselbe** h. Jedes der drei Paare muss (4) erfüllen.

Für jedes P liste alle h mit (4), und für alle 42 geordneten unabhängigen p,q die Schnittmenge der zulässigen h der drei Punkte. Die Kreuzblockausgaben der projizierten Ω liegen im Spann der daraus gebildeten q⊗R(p,h). Die projizierten Y-Kreuzblöcke liegen in der reinen Hülle: bei p=0 ist der Kreuzblock q⊗x die Summe der zwei sichtbaren reinen Farbwerte (q⊗y und q⊗(x+y)), bei q=0 null, bei p=q bereits ein sichtbarer Farbwert. Weil der projizierte Produktspann τ(A⊗Z) vollständig enthält, müssen die Kreuzblöcke aller projizierten Produkte zusammen **ganz A⊗Z**, also Rang 33, erreichen. Es genügt zu zeigen, dass sogar die großzügige gemeinsame Hülle aus
```
L_η  +  < q⊗R(p,h) : h zulässig an p,q,p+q >
```
kleineren Rang hat. Das Programm verwendet alle möglichen Werte h, ohne tatsächliche Farbzugehörigkeiten oder Schlüsselteilmengen als zusätzliche Filter anzunehmen. Ein negativer Befund ist damit universell für alle tatsächlichen Verfahren mit diesem H-Datensatz.

**Nachgerechnet.** Vollständiger Lauf aller 262.143 normierten Nichtnullformen:

| Rang der reinen Hülle | Anzahl |
|---:|---:|
| 17 | 336 |
| 18 | 28.995 |
| 19 | 150.108 |
| 20 | 77.241 |
| 21 | 5.418 |
| 22 | 45 |

Für jede der 5.463 Formen mit Rang≥21 wurde zusätzlich (5) durch **direkten Aufbau aller binären einfachen Tensoren** unabhängig nachgerechnet; danach die gemeinsame Kreuzblockhülle explizit erzeugt und ihr Rang bestimmt.

| reiner Rang | Rang der gemeinsamen Hülle | Modelle |
|---:|---:|---:|
| 21 | 29 | 1.890 |
| 21 | 30 | 3.528 |
| 22 | 31 | 45 |
| beliebig ≥21 | 33 | **0** |

Als Positivkontrolle liefert η=0 reinen Rang23 und gemeinsame Hülle Rang33. Es wird also nicht einfach der gesamte normalisierte Auswertungsraum versehentlich als unzulässig verworfen. Die 5.463 direkten Rechnungen benutzen keine zufällige Auswahl. Die Formel (5) ermöglicht lediglich das exakte Aussieben der zu kleinen reinen Hüllen; die zweite Rangrechnung wird an allen verbleibenden Kandidaten durchgeführt.

**Hergeleitet.** Damit ist die unabhängige Alternative ausgeschlossen. §3.2 schließt die abhängige Alternative aus. Also fallen **alle zwölf** Modelle mit gemeinsamem Träger U, und damit alle 1.328 vorgegebenen (Signatur,Modell,Schlüsselteilmenge)-Einträge dieser Form. Der Schluss gilt unabhängig von j und κ₀. Es wird keine unbelegte Eigenschaft der optimalen binären Verfahren in Breite elf vorausgesetzt: Das neue Normalformlemma schließt ausschließlich die zusätzliche Auswertungsform aus, die ein Heben dieses Zweierschnitts erzwingen würde.

## 5. Die acht anderen Modelle: gemeinsamer Schlüsseltest im Einerquotienten

**Hergeleitet / übernommen.** In den anderen Modellen ist I=e_i, R=U, also D=P_i+U≠U. Dann können φ₀,φ₁ modulo U nicht beide auf X/S gelesen werden; der vorangehende Beweis wird ausdrücklich nicht auf diese Form übertragen. Im Eingangsregister kommen diese Modelle nur bei κ₀=8,j=12,D_in=20 vor (120 Einträge mit tatsächlich ausgewählter Achtermenge). Sei J der rechte Inaktivenspann, X/J ist eindimensional.

Die gesamten inaktiven reinen Pfade spannen D_in=20 Dimensionen von B (Rang21). Deshalb hat B nach Projektion auf X/J Rang höchstens eins. Der gesamte reine Rechtsspann ist X (PV §2, ausreichend der Außengeradensatz); das projizierte B ist nicht null. Also genau **ein einziger reiner Tensor** in einer Farbe c*, an einem Punkt P*. Seine Farbe ist die einzige Farbe mit Platz außerhalb des Inaktivenspanns (β_c−r_c=1); die übrigen Inaktivbreiten sind gleich ihren reinen Farbrängen, weil β_c=w_c und e_c=0. Der Prüfer prüft diese Gleichungen aus jeder geordneten Breitensignatur, nicht aus einem sortierten r allein. Der Punkt P* muss außerhalb <P₁,P₂> liegen: Sonst hätten alle projizierten Pfade ihre linken Punkte in dieser Ebene. Über Rechtsbreite eins besitzt jede nichtnullige rechte Faktorbelegung zwei nichtnullige Farben; deren linke Werte liegen dann in der genannten Ebene, und damit die ganze linke Matrix. Dies könnte keine volle Ausgabe in A⊗F₂ liefern. (Dieser Schluss ist auch der bekannte Einerquotient-Hebel von PV §4.)

Sämtliche inaktiven Ω projizieren zu null. Ein projiziertes aktives Produkt hat rechte Bits x,y und die drei Werte x,y,x+y. Die gemeinsame Labelgleichung in jedem Farbkanal lautet
```
ℓ_c ρ_c + Σ_i t_{c,i} P_i rbar_ic ∈ Bbar_c.                 (6)
```
Die Paketwerte rbar_ic sind Bits, gemeinsam in allen Schlüsseln gewählt. Zusätzlich gelten die Trägerbedingungen aus §0:
- die beiden Werte in Farbe 2 sind gleich rbar_u; dieser Bitwert darf nur dann eins sein, wenn c*=2 und P*=U (weil U⊗u rein ist);
- der Wert des Pakets i in Farbe 1 ist rbar_v; er darf nur dann eins sein, wenn c*=1 und P*=D (weil D⊗v rein ist);
- der andere Paketwert in Farbe 1 und die zwei Werte in Farbe 0 dürfen zunächst frei sein.

Diese Bedingungen benutzen die gewählten Paketvertreter nach den reinen Korrekturen; solche Änderungen liefern eine neue Y-Basis desselben Raums, lassen die Ω-Labels, Inaktiven und ihre Schlüssel unverändert.

**Hergeleitet / nachgerechnet.** Für jeden der 120 Einträge werden die vier möglichen äußeren Punkte P*, alle 2⁶ Paketbitbelegungen und die tatsächlichen acht Schlüssel behandelt. Aus den projizierten reinen Partnern und den sechs Paket-Y wird der projizierte Pfadraum Vbar berechnet. Das projizierte Produktspann-Urbild enthält τ(A) und hat Dimension 3+dim Vbar; es muss mindestens Rang sechs haben (die Breite eins hat vollen linken Flatteningrang sechs). Für jeden aktiven Schlüssel werden alle vier rechten Bitpaare in (6) eingesetzt. Der **erste gemeinsame Schlüsseltest** reicht bereits:

| Rechenschritt | Zahl Fälle |
|---|---:|
| P*- und Paketbitbelegungen insgesamt (120×4×64) | 30.720 |
| Trägerbits kompatibel | 4.608 |
| projizierte Dimension ≥6 | 2.640 |
| alle acht Schlüssel gleichzeitig mit mindestens einem erlaubten Bitpaar | **0** |

Der Prüfer enthält zusätzlich den vollen Produktspanntest und die tatsächliche Bitpaarwahl, aber kein Fall erreicht diese Stufen. Das ist kein Test auf einen zu niedrigen maximalen Rang einzelner Schlüssel: **in jeder** noch erlaubten gemeinsamen Bitbelegung ist wenigstens einer der benötigten acht Schlüssel unmöglich. Die acht nicht-gemeinsamen-Träger-Modelle sind damit ebenfalls in allen vorliegenden Signaturen ausgeschlossen.

## 6. Register, genaue Zahlen und Anschluss

**Nachgerechnet.** Eingabedateien stammen aus `chatgpt-13-3-klassen-elf-bis-dreizehn/ref/`; ihre Git-Blobs werden im Lauf verglichen:
- `models.jsonl`: c184eccfc031851bff8e83934edaab9a4ee8381f;
- `surviving-signatures.jsonl`: 7fd89efcc448885ce2aa87d87b3d85dcdf215601;
- `rest.jsonl`: db0a90a43a9d5bcbb56ceea211830ad536124dcf.

Die 74 Signaturen enthalten 1.448 Modell-/Schlüsselteileinträge. Davon 1.328 gemeinsame-Träger-Einträge aus §§1–4 und 120 andere Einträge aus §5. Beide Mengen fallen ganz; es bleibt kein Modell, keine Schlüsselmenge und keine Signatur dieser Klasse. Das restliche Eingangsregister (andere Klassen) wird nicht neu behandelt.

| | Eingang | entfernt | verbleibend |
|---|---:|---:|---:|
| Klasse 13, Signaturen | 74 | 74 | 0 |
| Klasse 13, betroffene Zeilen | 20 | 20 | 0 |
| gesamtes Register: Signaturen | 2.805 | 74 | 2.731 |
| gesamtes Register: Zeilen | 67 | 7 | 60 |

Genau die folgenden sieben ganzen Zeilen werden leer (e=(0,0,0),b=0):

| κ₀ | j | r | D_in |
|---:|---:|---|---:|
| 8 | 13 | (6,7,8) | 21 |
| 8 | 12 | (6,6,8) | 20 |
| 8 | 12 | (6,7,7) | 20 |
| 7 | 13 | (6,7,7) | 20 |
| 7 | 12 | (6,6,7) | 19 |
| 7 | 12 | (6,7,7) | 20 |
| 7 | 11 | (6,6,6) | 18 |

Diese Zählung bezieht sich nur auf den angegebenen Eingangsstand. Sie ersetzt nicht die parallele Rechnung der anderen Klassen. Das Programm matched jede Signatur mit ihrer geordneten Registerzeile und entfernt genau die 74, keine weiteren. Die Modellrestdatei ist leer. Kein 64er gefunden.

**Fazit (hergeleitet).** Der frühere offene Schritt war, einen 55er-Quotienten strukturell von seiner Hebbarkeit zu unterscheiden. Wesentlich ist (1), die Direktheit aller drei ursprünglichen Farbhüllen: Sie liefert die Mindestdimension 21 im Quotienten. Die beiden beweglichen Koeffizienten erzwingen dort entweder eine unmögliche skalare Auswertung oder eine zweite unabhängige B-Auswertung. Letztere ist in der gemeinsamen, nur 18 Bit großen Normalform bereits mit der vollen Ausgabe unvereinbar. Das ist eine konkret weiterverwendbare Auswertungsobstruktion für farbgetrennte Elf-Spalten-Spannen dieser Form. Sie erfordert keine Aussage darüber, dass alle optimalen 55er Hopcroft–Kerr oder eine bestimmte Konstruktion seien.

## 7. Reproduktion

**Nachgerechnet.** Ein eigener Python-Prüfer, Standardbibliothek, keine Zufallselemente. Der volle Lauf bei gesetztem PYTHONSAFEPATH endet mit Fehlercode 0; alle sechs Referenzdateien stimmen bytegenau. Gemessene volle Wandzeit **5,007 Sekunden**.

```sh
unzip chatgpt-13-3-klasse-dreizehn-schnitt.zip
cd chatgpt-13-3-klasse-dreizehn-schnitt
PYTHONSAFEPATH=1 ./run.sh
```

- `models.jsonl`, `surviving-signatures.jsonl`, `rest.jsonl`: unveränderte Originalsnapshots der drei Eingänge.
- `pruefer.py`, `run.sh`: vollständige skalare Prüfung, Normalformaufzählung, direkter Kreuzblockrangtest, Einerquotienttest und Registerfilter.
- `ref/lauf.txt`: vollständige Referenzausgabe einschließlich sämtlicher Ranghistogramme.
- `ref/removed-signatures.jsonl`: alle 74 entfernten Signatur-/Modelldatensätze; `ref/model-rest.jsonl`: leer.
- `ref/removed-rows.jsonl`, `ref/rest-new.jsonl`, `ref/emptyrows.jsonl`: die entfernten Signaturen, das neue gesamte Restregister und die sieben vollständig leeren Zeilen.

Kein Lean-Lauf, keine Fremdmodell-Anfrage, keine Subagenten, kein Repo-Eingriff.
