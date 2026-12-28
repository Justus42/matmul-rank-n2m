Außerhalb der Stufen, ungeprüft, kein Status.

# B23-Kern in m=15: gemeinsamer freier Farbquotient und Ausnahmefarbenpreis

**Lesestand:** `fed08b25f9aa0a08239189084e9f7652292eac95` ([Commit](https://github.com/Justus42/matmul-rank-n2m/commit/fed08b25f9aa0a08239189084e9f7652292eac95)). Erster gelesener main-Commit mit der Auftragsdatei; derselbe Pfad am davor liegenden Commit `46105e2b4761195e431505c8c6812f4f1569623a` nicht vorhanden. Der Ablagecommit nennt die Auftragsdatei als neu. Nur lesend, keine Repoänderung, kein Lean.

## Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Gemeinsames binäres Vollbild X′ = X_C ⊕ (A⊗I), dim I=2; nur 97 Erweiterungen der 81 K₁-Zeilen nach Scherung und Labelbasiswechsel | hergeleitet/nachgerechnet, §1 | C1–C3, u=1,2, L-Kanal |
| Universeller Produktspann auf Breite 14: keine Zeile fällt | nachgerechnet, §1 | alle 97 Erweiterungen; Spurtest allein reicht nicht |
| Exakter Ausnahme-W-Preis und tatsächliche Einzel-/Dreierfarben: 7344 Markierungen, 6222 verschiedene obere Y-Spannen, 549 positive Marken, 435 sichere lokale Äquivalenzklassen | hergeleitet/nachgerechnet, §2 | ε=4−u; alle möglichen W-Basen und Farben |
| Kern-Dualtest auf demselben Ω-Register: 435 → 176 Marken, 81 → 58 Zeilen | hergeleitet/nachgerechnet, §3 | volle rohe Signaturdimension u; keine CAP |
| Gemeinsam gekoppelter freier Labelquotient: 176 → 74 Marken (41 CAP), 58 → 43 Zeilen | hergeleitet/nachgerechnet, §4 | ein gemeinsames freies Label; gleiche Ω-Faktoren, gleiche Fano-Summenrelation |
| Lokale Vollsättigung nach zulässiger Vergrößerung: 74 → 32 Marken (5 CAP), 43 → 17 Zeilen | hergeleitet/nachgerechnet, §5 | saubere Punkte, maximal zwei lokale Verluste |
| **Ausnahme-Farbpreis im selben Quotienten:** 32 → 0, darunter sämtliche 5 CAPs | hergeleitet/nachgerechnet, §6 | alle restlichen Signaturen, kein finales CAP |
| **Alle 81 Kernzeilen bei Nr.14/20 fallen. Der B23-Rand ist damit leer.** | hergeleitet relativ zu den übernommenen Eingängen, nachgerechnet, §7 | h=7, j(ℒ)=2, m′=14, B=25, B*=23; zusammen mit dem Diagonal- und Tangentenbericht; Eingangskette noch nicht insgesamt gegengelesen |

**Kernaussage (hergeleitet und nachgerechnet):** Der Engpass ist nicht ein neuer Transporterraum. Zwei freie Labelrichtungen tragen die einzige gemeinsame Fano-Summenrelation. Im rohen farbmarkierten Bild dürfen deren Verschiebungen an verschiedenen Punkten nicht unabhängig gewählt werden. Überdies darf ein außergewöhnlicher Block am Punkt p zwar seine eigenen rohen Repräsentanten verschieben, aber nicht die Kernfarbe an anderen Punkten beeinflussen. Beide Einschränkungen greifen gemeinsam. Ein vollständiger Versuch, die beiden freien Richtungen mit allen lokalen Farben auf einmal zu markieren, war wesentlich teurer; die Kopplung einer einzigen freien Labelrichtung mit dem *vollen* Ω-Bild und der neuen Ausnahme-Auswertung genügt.

## 0. Eingänge und Beleggrenze (übernommen)

Auftrag `auftrag-chatgpt-m15-b23-kern.md`: exakt die 81 Zeilen in `chatgpt-m15-h-sieben-b23/ref/core-final-rest.jsonl`. Die 56 positiven Obermodelle und 25 gekappten Zeilen werden gleich behandelt. Die gespeicherten alten Zeugen werden nicht als vollständige Wahlregister verwendet. Die beiden numerischen Eingänge (81 Zeilen und die drei Kernmodelle) sind byteidentisch mit dem Lesestand, Git-Blob-SHA1 im ZIP, numerische SHA256 vor jedem Lauf.

Notation und Eingänge:
- (IH₁₅), `chatgpt-m15-theta-drei-vier.md` §§1–2,4.3–4.4,5: Zweiverlust, maximale Fasern, gemeinsamer Schnitt I, genaue Gleichheitsbilanz B=25 und B*=23; nicht gegengelesen.
- `chatgpt-m15-h-sieben-b23.md` §§1,3–5: drei binäre Kernmodelle, gemeinsame K₁-Zeilen, primitive Relation M(z), ξ-Polynom, binäres Rohquotientenregister; nicht gegengelesen. Nichtbinärer Tangentenzweig dort separat leer.
- `chatgpt-m15-b23-diagonal.md` §§1–4: Diagonalzweig leer; nachgelaufen, nicht gegengelesen.
- `chatgpt-m15-r3h-h-sieben.md` §1.1–1.2: exakte Blockfarben, Basis des Ausnahmebildes, FC/FC′. Die bisherige Gleichheit des Rangpreises wird unten ausdrücklich auf den nichthebbaren Kern angewandt.
- `chatgpt-m15-r3h.md` §5.1, `chatgpt-defektquotient-mehrkanal.md` §§2.1–2.3, `chatgpt-f2-transporterbuedel-pole.md` §2.1, `chatgpt-m15-theta.md` §§0–2,5.1: H+, Roh- und Syzygienpreise. B (Rohrelationslift) aus bueschel-14-7 wurde laut Vorgänger gegengelesen; die weitergehenden Übertragungen auf m=15 werden nicht als gegengelesen behandelt.

Es gibt keine Verwendung von R₂(15). Alle folgenden Ausschlüsse sind bedingt auf diese Rahmeneingänge und die Vollständigkeit des übergebenen Restregisters.

## 1. Voller projizierter Transporter und der erste Test

### 1.1 Kern und zwei freie Labels (hergeleitet unter übernommenen Normalformen)

A=F₂³, X_C der Spur-null-Kern der Breite acht. Die maximalen Kernpunktfasern F_p haben Dimensionen

| Modell | sieben Masken | dim F_p |
|---|---|---|
| C1 | 1,3,153,15,165,195,105 | 0,1,2,2,2,2,2 |
| C2 | 5,3,129,15,165,195,105 | 1,1,1,2,2,2,2 |
| C3 | 5,3,153,15,129,195,105 | 1,1,2,2,1,2,2 |

Die fünf binären Transporterabbildungen V_C auf X_C sind aus dem Vorgänger übernommen, in `data/core-models.txt`. Bei g∉𝓘₃ des Zweiverlustberichts liegen alle Auswertungsdefizite im Relationsdreierkern, nicht in den beiden freien Labels. Im rationalen Normalmodell haben die vollen sieben maximalen reinen Fasern deshalb die Gestalt

    X′ = X_C ⊕ A ⊕ A,                (dim 14)
    F′_p = F_p ⊕ ⟨p⟩ ⊕ ⟨p⟩.         (dim f_p+2)

Für die drei binären Kerne sind diese sieben markierten Subräume binär. Der Übergang vom rationalen Modell zur festen binären Hülle folgt wie im Vorgänger durch Spezialisierung über eine endliche Erweiterung, Skalarrestriktion und Krull–Schmidt-Kürzung; dabei sind die Einbettungen der sieben markierten Subräume zusammen zu betrachten, nicht nur deren Dimensionen. Die ursprüngliche binäre Hülle wird als dasselbe Subraumobjekt behandelt. Dies setzt den bereits abgeleiteten Normalform-Eingang voraus, insbesondere nicht eine neue binäre Konstanzannahme an H(z).

Auf jedem freien A-Label muss ein jedes G∈V_H alle sieben Punktgeraden in sich abbilden. Eine solche binäre Abbildung ist skalar (Achsen geben eine Diagonalmatrix, ihre Paarsummen gleiche Diagonaleinträge). Umgekehrt lässt jede Abbildung aus V_C die Kernfasern bestehen. Der volle Transporter ist daher

    V_H = V_C ⊕ ⟨H_3^0,H_4^0⟩,

wobei H_3^0,H_4^0 die zwei freien A-Projektionen sind. `extend.py` rekonstruiert für alle drei Fälle die Hülle aus den linearen Erhaltungsgleichungen unabhängig: dim V_C=5, dim V_H=7, genau die sieben angegebenen Erzeuger.

### 1.2 Normalisierung aller K₁-Ergänzungen (hergeleitet/nachgerechnet)

Für die 81 Zeilen gilt immer der L-Kanal, K₀=0 und dim K₁=2. Die beiden **gemeinsamen** linearen Polynomzeilen P,Q auf V_H erfüllen

    ℓ × Gρ = T P(G) + U Q(G)            (K)

für jeden Faktor und jeden G∈V_H. Auf Ω sind T,U linear; auf Y mit ℓ=κp sind beide durch κ teilbar. Beim Vorgänger haben wir auf V_C den primitiven Relationsoperator M(z) bestimmt. Die ξ-Koeffizienten eines Ω-Produkts hängen nur von dessen Projektion auf X_C ab: Die einzige Rang-drei-Relation liegt in H_C(z), die beiden freien Labelabbildungen sind auf A⊕A unabhängig. Auf Y gilt ξ=0 (übernommene Rohrelation B). Auf Ω bei u=1 ist ξ in der primitiven Normierung konstant; bei u=2 behalten wir sämtliche polynomialen ξ.

Je freiem Label G sind (P(G),Q(G))∈F₂⁴ (vier Bits) zu wählen. Setze I_C=Bild des binären Auswertungspaars (P,Q):V_C→F₂⁴. Eine rechte Scherung

    (x_C,a,b) ↦ (x_C,a+G₁x_C,b+G₂x_C),   G₁,G₂∈V_C,

erhält alle sieben markierten Fasern (G_jx_C ∥ p an F_p). Sie ist invertierbar und fixiert den Kernquotienten. Durch sie können die beiden freien Koeffizientenpaare unabhängig um I_C verschoben werden. GL₂(F₂) auf den beiden freien Labels bleibt ebenfalls zulässig und wirkt auf deren Koeffizientenpaar. Das projizierte Brent-Ziel und die rohe Signaturpreis-Schranke sind unter diesem binären Rechtsbasiswechsel invariant. Eine tatsächliche Verlustortmarkierung wird mittransformiert. Da der nachfolgende Test diese Markierungen ohnehin nur über ihre notwendige Kapazität verwendet, geht hier keine zusätzliche Einschränkung verloren.

**Nachgerechnet:** 65 Zeilen haben dim I_C=4, also beide freien Werte null normalisierbar. 16 haben dim I_C=3, also ein eindimensionaler Restquotient: beide null oder genau ein nichtnulliger Wert auf dem zweiten freien Label. Das sind 65+2·16=97 Erweiterungen. Gegenprobe 1 erzeugt für jede Zeile aus diesen Vertretern durch die Scherungen und GL₂ alle 16²=256 unnormalisierten Koeffizientenpaare; mit absichtlich weggelassenem Nichtnullvertreter im Rang-3-Fall nur 64, erkannt.

### 1.3 Warum der Diagonalhebel hier allein versagt (nachgerechnet)

Für jeden linken Typ a∈F₂⁶\{0} und jede der 97 Erweiterungen werden die binären zulässigen rechten Koeffizienten in X′² aus (K) als linearer Kern gerechnet, mit richtiger κ-Teilbarkeit. Für Ω wird ξ mit dem primitiven M des Vorgängers ausgerechnet, bei u=1 auch die Bedingung ξ konstant durch eine weitere binäre Kerngleichung durchgesetzt. Der Test lässt alle diese Faktoren gleichzeitig beliebig oft zu; auf Y wird noch kein Farbenpreis benutzt. Sein Ziel ist der volle alternierende Brent-Raum T(X′), Dimension 3·14=42, mit ξ=0.

**Ergebnis:** alle 97 Obermodelle enthalten den gesamten Zielraum. Im Gegensatz zum Diagonalbericht ist die bloße Transporterprojektion auf den größten projizierten binären Raum nicht ausschließend. Auch die 65 Normalfälle mit zwei freien Nullkoeffizienten passieren. Datei `ref/universal-rest.jsonl`. Dies ist keine Faktorliste.

## 2. Die Ausnahmeblöcke sind gemeinsam und farbmarkiert

### 2.1 Exakter W-Rang (hergeleitet, Anschluss an h-sieben §1.1)

Im B23-Rand ist ℒ vierdimensional, U⊂ℒ hat Dimension u und enthält Q_R. Nach R3h §5.1 ist der lineare Syzygienraum von ℒ/Q_R zweidimensional. Seine beiden unabhängigen Syzygien müssen zusammen die gesamten drei Koeffizientenrichtungen von ℒ/Q_R benutzen. Sonst lägen sie auf einem höchstens zweidimensionalen F-Unterraum; ein Zweierraum in einem torsionsfreien Modul erlaubt höchstens eine lineare Syzygie (übernommener Syzygienpreis in Pol §2.1). Aufgrund h−5=j(ℒ)=2 und K₀=0 ist der Auswertungsrang K₁(v) gleich zwei; die beiden Basisvektoren liefern nach gemeinsamer Normierung diese beiden Syzygien. Ihre gesamten Koeffizientenrichtungen projiziert auf ℒ/U haben also Rang dim(ℒ/U)=4−u=ε.

Auf Y kann bei beiden K₁-Vektoren der gemeinsame Faktor κ(v) stellenweise herausgekürzt werden. Das verbleibende gestapelte W-Bild besteht aus binären 6-Bit-Vektoren w=(w₁,w₂) mit je w_i∈p^⊥. Rang über F₂(v) ist hier gleich binärem Rang. Der gesamte Rang dieses Bildes ist nach dem vorigen Absatz ε; dies ist stärker als die bloße Forderung nach zwei unabhängigen Kanalkoordinaten.

Bei einem Graphpaar verschwinden diese Werte. Bei einem geraden Dreier sind die drei rechten Formen modulo der reinen Richtung gleich: r₂−r₃=(y,0), r₁−r₃=(0,y), y=b+d in der reinen Faser. Für jeden G∈V_H gilt G(y)∥p. Deshalb ist die Auswertung von W_G/κ auf allen drei Stellen gleich, also wegen der gemeinsamen rational unabhängigen Zeilen P,Q auch w gleich. Ein Einzelblock hat nur eine solche Richtung. Die ε außergewöhnlichen Blöcke können somit genau ε W-Vektoren tragen. Deren Unabhängigkeit folgt aus dem exakten Rang ε. Insbesondere gibt es keinen zusätzlichen außergewöhnlichen Block mit w=0. Diese Argumentation verwendet keinen hebbaren Diagonaloperator und gilt für C1–C3.

### 2.2 Einzel- und Dreierfarbe (hergeleitet/nachgerechnet)

Für jedes p und κ_j∈{1,z,1+z} wird der rechte lineare Lösungskern auf den gemeinsamen w-Wert abgebildet. Der Nullkern sind die reinen Y-Richtungen, die affine Faser zu w erhält einen festen Repräsentanten. Diese Lifte werden für jede Farbe separat erzeugt. Die erreichbaren w-Mengen sind bei allen drei κ gleich (nachgerechnet). Für jedes p und w≠0 wählen wir genau eine von vier Möglichkeiten: eine der drei Einzelfarben oder einen ganzen Dreier. Beim Dreier genügt es, modulo dem ganzen reinen Produktspann am Punkt p die ersten zwei Farbprodukte festzuhalten; die Summe der drei ist rein (für alle verwendeten Repräsentanten im Prüfer nachgerechnet).

Hier ist X_ch die Liste der ausgewählten einen bzw. zwei Produktrepresentanten; Y_max des Tests besteht aus sämtlichen reinen Produkten plus X_ch. Nur global unabhängige Listen der ε W-Richtungen mit Kanalrang zwei werden erzeugt. Die Zahl der Kombinationen bleibt klein, weil w in F₂⁶ liegt. Die rohen Ausnahmerichtungen E_ch=E(X_ch) sind unabhängig modulo P*³: die W-Koeffizientenfamilie sendet die einzelnen Blöcke auf unabhängige w, dabei die zwei Farben eines Dreiers auf zwei unabhängige lineare κ-Vielfache. Der Code prüft die Unabhängigkeit außerdem für jede später verwendete Markierung direkt. Eine tatsächliche Y-Liste hat denselben W-Kanal und liegt in einem solchen Y_max.

**Nachgerechnet:** 7344 vollständige Blockmarkierungen über 97 Erweiterungen, 6222 verschiedene Y_max. Der billige universelle Quotientenschnitt verwirft 3848, der exakte gemeinsame Rohsignaturtest weitere 1939 verschiedene Y_max. 435 positive verschiedene Y_max, mit den zusätzlichen Markierungen der gleichen Hülle 549.

Bloße Gleichheit von Y_max reicht nicht zur Deduplikation der nachfolgenden Farbtests! Daher habe ich den stärkeren lokalen Schlüssel geprüft: für **jeden** außergewöhnlichen Punkt p müssen sowohl die Zahl seiner Dreier als auch der Spann der dortigen Ausnahmeprodukte modulo dem vollständigen reinen Produktspann *dieses Punktes* gleich sein. Alle 114 zusätzlichen Marken haben diesen stärkeren Schlüssel eines der 435 ersten Vertreter, siehe `dedup.py` / `ref/dedup.log`. Diese Zusammenfassung ist auch beim letzten Ausnahme-Farbtest legitim: Eine Basisänderung der Ausnahmerichtungen am gleichen Punkt und Addition dortiger reiner Produkte ändert nur den dort erlaubten linearen Lift, nicht die Auswertung an den übrigen Punkten oder den Dreierpreis.

## 3. Gemeinsame Rohsignatur und notwendige Farbmasken

### 3.1 Grobe Signatur vollständig (hergeleitet)

Für einen binären Produktvektor v=a⊗b im Rechtsraum X′² sei E(v) der dreiteilige rohe Koeffizientenvektor der quadratischen inneren Auswertung. Im Übergang zu X′ wird die bekannte gemeinsame ξ-Polynomliste augmentiert. Auf Y ist sie null, auf dem Brent-Ziel ebenfalls null. Nach dem übernommenen gemeinsamen Rohquotientenpreis hat im wirklichen Bild

    dim span(E(Ω),ξ) mod E(Y_act) ≤ u .

Damit hat auch der gröbere Quotient durch E(Y_max) Rang höchstens u. Die gröbere Signatur eines möglichen Ω-Faktors heiße σ(v). Für jeden festen linken Typ wird dessen gesamter rechter binärer Kern enumeriert; nach Abzug der Nullsignaturvektoren genügt je erreichbarerer Signatur eine affine Vertreterliste. Alle Signaturräume bis Dimension u werden aus erreichbaren Signaturen erzeugt; u=1 einzelne Richtungen, u=2 alle Einzelrichtungen und alle durch zwei unabhängige Signaturen erzeugten Ebenen. Ein nichtnulliger ξ-Kanal muss vorhanden sein. Das ist der übernommene nichttriviale Relationen-Eingang.

**Nachgerechnet:** Bei allen 435 Y_max-Klassen gibt es genau je einen gröberen Signaturraum, der den ganzen projizierten Zielraum enthalten kann. Alle haben **Dimension genau u**. Ein kleineres U′ wäre im Endtest ausdrücklich offen behalten worden; es tritt nicht auf.

Das ist wesentlich: Für eine tatsächliche Konfiguration sei A_act der augmentierte rohe Spaltenraum. Die Projektion

    A_act / E(Y_act)  →  S ⊂ (roher Raum + ξ) / E(Y_max)

ist surjektiv auf ihren tatsächlichen gröberen Signaturraum S. Nach dem Preis links ≤u und rechts genau u ist sie injektiv. Also ist für die tatsächlichen Ω das Bild modulo E(Y_act) schon eindeutig durch die gröbere gemeinsame Signatur bestimmt. Ohne diese Gleichheit wären die folgenden Farbmasken nur bei einer zusätzlichen Annahme zulässig.

Wähle jetzt beliebige lineare Auswertungsrepräsentanten für eine Basis von S. Nach deren Subtraktion liegt der rohe Rest jedes erlaubten Ω-Faktors eindeutig in E(Y_max). Zerlege ihn in reine rohe Koordinaten und unabhängige Ausnahmevektoren E_ch. Eine andere Wahl der Repräsentanten ändert nur eine gemeinsame lineare Abbildung auf S. Die tatsächliche Auswahl muss in der Menge aller Faktoren liegen, die irgendeine zulässige gemeinsame lineare Abbildung realisieren. Die Tests unten lassen sämtliche solche Abbildungen zu, in allen Farben gleichzeitig am selben Faktorregister.

### 3.2 Reine Rohkoordinaten (hergeleitet/nachgerechnet)

Für Graphpaarfarben verwenden wir die unabhängige Basis

    g₂=z,   g₃=1+z,   g₆=z+z²
    (Bitpolynome 2,3,6; tatsächliche Produkte der drei verschiedenen κ-Paare).

Die reine τ-Hülle P* hat Dimension 23. Sie ist die direkte Summe der Kernanteile p⊗F_p (Dimensionen summieren sich zu 11, keine Relation) und der beiden freien Hüllen (je sechs unabhängige Fano-Quadrate p⊗p). Die sieben Fano-Quadrate besitzen genau die Summenrelation. `pure_raw` rekonstruiert eine explizite Basis: zuerst alle elf Kernrichtungen, dann je sechs freie Richtungen. Die rohen reinen Auswertungen sind drei unabhängige Kopien P*³, Dimension 69. In der natürlichen lokalen Beschreibung auf allen sieben Punkten hat jede freie Richtung genau die Summenambiguïtät: derselbe Koeffizient darf simultan zu jedem Punkt addiert werden. Die Kernkoordinaten dagegen sind punktweise eindeutig. Gegenprobe 2 prüft für beide freien Labels die einzige Summenrelation exakt.

An einem sauberen Punkt stammen sämtliche n_p reinen τ-Richtungen aus Graphpaaren. Nach dem Zweiverlustpreis seien e_p der Rang ihrer Projektion, s_p∈{0,1} die lokalen Verluste. Dann

    n_p=e_p+s_p,   e_p≤l_p=f_p+2,   Σ_p s_p≤2.

Für jede Graphpaarfarbe c sei R_{p,c} der Spann der projizierten rechten Richtungen dieser Farbe; ihre gesamte Dimensionssumme ist ≤n_p. Da P* gesättigt ist und der Kern-Punktspann direkt, spannen die projizierten Kernrichtungen über alle Farben am sauberen Punkt den gesamten F_p. Die raue Farbe c gehört deshalb genau zu dem durch den Graphpaarspann zugelassenen Unterraum im c-Kanal, nicht zu einem freien Produkt aller drei Farben.

### 3.3 Kern-Dualtest FC′ (hergeleitet/nachgerechnet)

Für f∈F_p*\{0} (f_p≤2) wird der rohe reine Rest in den drei Graphfarben ausgewertet. Schreibe S_c für die Projektionen der R_{p,c} auf F_p. Dann gelten ΣS_c=F_p und Σ dim S_c≤f_p+2+s_p. Für jedes f darf die Differenz der σ-abhängigen tatsächlichen Liftwerte nur in den Farben liegen, deren S_c von f nicht annulliert wird. Die gemeinsame lineare Abbildung S→F₂³/C(f) wird vollständig durch ihre Werte auf einer Basis von S gewählt. Für jedes solche Bild entsteht eine Maske zugelassener **tatsächlicher Ω-Faktoren** (a,b), nicht bloß eine Liste verschiedener Produktsignaturen. Verschiedene freie Lifte bleiben unterscheidbar.

Die Maske wird nur behalten, wenn der Spann ihrer Produktvektoren im Quotienten durch Y_max noch alle 19 verbliebenen Zielrichtungen enthält. Dieser Test ist monoton unter Maskenschritten. Dann müssen die Masken gleichzeitig für alle f und über alle sauberen Punkte bestehen, mit höchstens zwei Zusatzkapazitäten. Auf außergewöhnlichen Punkten wird hier noch keine Bedingung verlangt. Die lokale Kern-Farbraumwahl darf maximal erweitert werden; dadurch wird der Test nur schwächer.

**Nachgerechnet:** 435→176 Markierungen, darunter 259 vollständige Ausschlüsse; 81→58 Kernzeilen. Keine Kappe. Für alle 176 verbleibenden Marken existiert eine positive notwendige Maskenwahl im Kerntest.

## 4. Ein gemeinsam freies Label statt sieben unabhängiger Farblifte (hergeleitet)

Die nächste Kopplung ist unabhängig von der Anzahl weiterer freier Labels. Behalte eines der beiden freien Labels in der reinen Rohkoordinatenbeschreibung; die Ω-Faktoren und der Zieltest bleiben auf dem **vollen** X′ (Breite 14) definiert. Modulo der reinen Summenrelation hat jeder rohe Faktor je Farbe einen lokal dargestellten Vektor in F_p⊕F₂. Zwei Darstellungen desselben reinen Rohvektors unterscheiden sich hierbei nur durch eine gemeinsame binäre Verschiebung t_c an *allen sieben* Punkten für jede Farbe c. Die drei freien Verschiebungsbits t_c dürfen zwischen verschiedenen Faktoren wechseln, nicht zwischen den Punkten eines Faktors.

Eine projizierte lokale Farbfläche R_c⊂F_p⊕F₂ ist vollständig beschrieben durch ihren Kernprojektionsraum S_c und eine der beiden Möglichkeiten:

- sie enthält die freie Gerade, also R_c=S_c⊕F₂;
- sie ist ein Graph einer binären Linearform φ_c auf S_c, erweitert beliebig auf F_p.

Nach Wahl der unbekannten linearen Liftabbildung auf dem gemeinsamen S erhält man die exakte notwendige Bedingung auf einen gewünschten Ω-Faktor:

    x_{p,c} mod S_c = λ_{p,c}(σ),
    falls R_c Graph: t_c = b_{p,c} + φ_c(x_{p,c}) + μ_{p,c}(σ).    (FC+)

Hier ist x_{p,c} die eindeutige Kernkoordinate des korrigierten rohen Restes, b_{p,c} die freie Koordinate in einem festen Abschnitt, λ_{p,c} und μ_{p,c} gemeinsame lineare Abbildungen. Im Fall einer enthaltenen freien Geraden gibt es keine zweite Bedingung. Die tatsächlichen Lifte der groben Signatur ergeben gerade solche Abbildungen.

Für jeden Punkt und jede der drei Farben werden S_c, Typ, φ_c und λ_{p,c} exakt erzeugt. Die freie Bildabbildung μ_{p,c} unterscheidet mögliche rechte Bits nur durch eine lineare Funktion der groben Signatur. Bei der ersten Graphbedingung jeder Farbe darf man diese Funktion auf null normieren: man ändert für alle Punkte den gemeinsamen Summenparameter t_c um dieselbe lineare Funktion von σ. Bei allen weiteren Graphbedingungen werden alle 2^u Funktionen aufgezählt. So beschränkt der Schnitt jedes Mal **denselben** Faktor auf übereinstimmende t_c-Werte. Die Wahl der Farbflächen kostet ihre Dimension; an höchstens zwei Punkten darf ein weiterer Slot hinzukommen. Das in `paired3.py` verwendete Produktraumkriterium ist stets der volle quotientierte Zielraum der Breite 14, nicht bloß einer Breite-11-Projektion.

**Nachgerechnet:** 176→74 Marken (33 positive, 41 CAP); 58→43 Zeilen. Die nur an einer Kappe liegenden 41 sind als offen gespeichert. Kappung: 120000 verschiedene Rangmaskenanfragen je Marke, außerdem die im Code ausdrücklich angegebenen lokalen bzw. DFS-Grenzen. Sie dürfen nie ein negatives Urteil erzeugen. Gegenprobe 3 gibt ein einfaches binäres Beispiel: dieselbe Faktorstelle erfüllt zwei lokale Graphbedingungen einzeln, die gemeinsame Wahl desselben freien Bits ist unmöglich.

## 5. Vollsättigung der lokalen Oberräume (hergeleitet/nachgerechnet)

An einem sauberen Punkt ist die Dimensionssumme der tatsächlichen Farbflächen höchstens e_p+s_p. Bis zur vollen lokalen Faser F′_p fehlen d_p=l_p−e_p Richtungen. Ergänze einen beliebigen Farbunterraum um eine Basis eines Komplements zu ihrem **gemeinsamen** Spann. Das kostet höchstens d_p neue Dimensionsslots. Danach haben die drei Farbflächen den gesamten Raum F′_p als gemeinsamen Spann und Dimensionssumme höchstens l_p+s_p. Die projizierten Farbflächen auf F_p⊕F₂ spannen deshalb ebenfalls diesen ganzen Raum und können weiter bis zur maximal erlaubten lokalen Dimensionssumme vergrößert werden.

Dies ist keine Behauptung, dass die wirkliche reine Faser lokal voll ist. Es ist eine zulässige Vergrößerung jedes möglichen Auswahlmodells, die bei gleichem Verlustbudget mindestens einen vollen **Oberraum** liefert. Anders als bei einer willkürlichen Vergrößerung der Kernfarben ohne Budgetprüfung verliert diese Aussage keine wirkliche Konfiguration.

`saturation.py` fordert zusätzlich diese volle lokale Spannbedingung im gemeinsamen Ein-Label-Test. Dieselbe Maskenrechnung gilt weiterhin, die lokale Vorlage ist aber straffer.

**Nachgerechnet:** 74→32 Markierungen (27 positive, 5 CAP), 43→17 Zeilen. Dabei fallen alle C1-Zeilen. Die cap-bedingten Restmarken sind ausdrücklich weitergegeben. Der höhere Lauf für u=2 (`endu2.py`) prüft zusätzlich den notwendigen Rang 19+u: die tatsächliche Ω-Auswahl muss sowohl die 19 Zielrichtungen mit Signatur null als auch die u unabhängigen gröberen Signaturrichtungen erzeugen. Dadurch kann der Rang ihres Bildes nicht kleiner sein. Mit höherer Kappungsgrenze werden die drei u=2-Restmarkierungen vollständig negativ; kein CAP. Damit fällt Nr.20 schon in dieser separaten Fortsetzung. Der folgende Abschlusstest prüft trotzdem wieder sämtliche 32 Marken.

## 6. Der fehlende Hebel: Farben gerade am außergewöhnlichen Punkt (hergeleitet/nachgerechnet)

### 6.1 Lokale Ausnahmeabhängigkeit ist bekannt, nicht beliebig

Bisher wurde an den außergewöhnlichen Punkten die ganze reine Hülle zugelassen und keine Farbbedingung verlangt. Dort existiert aber eine exakte, schwache und gemeinsame Bedingung, die keine vollständige Wiederanhebung auf Breite 15 voraussetzt.

Seien t_p die Zahl der **Dreierblöcke** am Punkt p in der gewählten W-Farbmarkierung, und J_p die Liste der rohen Ausnahmekoordinaten an p (eine pro Einzelblock, zwei pro Dreier). Ein Dreier liefert eine der n_p reinen τ-Richtungen, die damit nicht als Graphpaar zur Verfügung steht. Folglich besitzen die wirklich am Punkt p vorhandenen Graphpaare höchstens n_p−t_p unabhängige Blockrichtungen. Für die drei Kern-Farbflächen S_{p,c} gilt damit

    Σ_c dim S_{p,c} ≤ f_p+2+s_p−t_p,        (EK1)
    dim Σ_c S_{p,c} ≥ max(0,f_p−t_p).       (EK2)

(EK2) folgt aus der vollständigen Kernprojektion an p: die höchstens t_p reinen Dreier-Richtungen können höchstens t_p Dimensionen zusätzlich zu den Graphpaaren beitragen. Wie zuvor darf die Dimensionssumme bis zur rechten Seite von EK1 (höchstens 3 f_p) vergrößert werden.

Die wirklichen rohen Ausnahmevektoren unterscheiden sich von den kanonischen Repräsentanten E_ch nur durch reine Verschiebungen am **eigenen** Punkt. In dem korrigierten Rohraum haben die Ausnahmeanteile eindeutige Koordinaten j(v), weil E_ch modulo P*³ unabhängig ist. Jede tatsächliche rohe Linearkombination mit grober Signatur null ist im wirklichen Y-Rohraum (Injektivitätsargument §3.1). Nach Subtraktion ihrer Ausnahmeanteile kann eine reine Verschiebung im Kern am Punkt p nur von den eigenen Graphpaaren und den dortigen Ausnahmevektoren kommen. Ausnahmeverschiebungen an q≠p haben am eindeutigen Kernkoeffizienten von p keinen Einfluss. Für allgemeine grobe Signatur absorbiert eine unbekannte lineare Funktion auf S die Wahl der σ-Repräsentanten. Die unbekannte reine Verschiebung der Ausnahmevertreter ist linear in ihren Ausnahme-Koordinaten am Punkt p.

Daraus folgt die notwendige Bedingung **EK′** für jede Farbe c und jeden ausgewählten Ω-Faktor v:

    x_{p,c}(v) mod S_{p,c}
        = Λ_{p,c}( σ(v), j(v)|_{J_p} )             (EK′)

mit einer einzigen binären linearen Abbildung Λ_{p,c} für die gesamte Auswahl. **Wichtig:** Nicht alle Ausnahme-Koordinaten aller Punkte dürfen als Eingänge für diese Abbildung dienen! Nur die am gleichen p. An sauberen Punkten ist J_p leer und wir erhalten genau den Kernteil von FC+. Die freien Labelkomponenten am außergewöhnlichen Punkt lasse ich hier großzügig völlig unbeschränkt. Es wird nicht angenommen, dass ein reiner Dreier-Richtungsvektor selbst ein Graphpaarwert sei.

Dieser neue Schritt verwendet den vollen Raum von Ω-Faktoren und dieselbe grobe Signatur wie in §3, nicht einen neuen unabhängigen Ω-Teiltest auf den außergewöhnlichen Punkten.

### 6.2 Abschließender gemeinsamer Maskenschnitt (nachgerechnet)

Für jede der 32 Restmarken aus §5 (einschließlich der fünf CAPs) berechnet `extra.py` am außergewöhnlichen Punkt alle Kernfarbraumtripel unter EK1, EK2 und die vollständigen linearen Abbildungen aus dem kleinen Raum S⊕F₂^{J_p}. Aus EK′ wird für jeden Punkt eine Maske zulässiger Ω-Faktoren gebildet. Bei jeder Farbe dürfen die Bildwerte der eigenen Ausnahme-Koordinaten unabhängig gewählt werden: Wir verlangen also nicht einmal die vollständige geometrische Rekonstruktion des wirklichen Einzel- oder Dreierblocks. Die Masken müssen gleichwohl gleichzeitig mit den sauberen Ein-Label-Farbmasken aus §4–5 gelten, für **dieselben** Ω-Faktoren und insgesamt höchstens zwei Zusatzslots. Auch die Zuordnung eines Zusatzslots an einen außergewöhnlichen Punkt wird vollständig erlaubt.

Jeder Schnitt muss weiterhin alle Zielrichtungen modulo Y_max enthalten. Diese notwendige Bedingung erlaubt frühes, monotones Verwerfen. Im Code wird die Suchgrenze ausdrücklich behandelt (250/350-Tausender-Varianten nur in Vorstufen, Endstufe 350000 unterschiedliche Rangmaskenanfragen; weitere abgegrenzte Kartenlimits). Im tatsächlichen Endlauf erreicht keine dieser 32 Marken eine Kappungsgrenze: 15/15 im ersten und 17/17 im zweiten Teilregister vollständig negativ. Die leeren Dateien `extra-rest-0.jsonl`, `extra-rest-1.jsonl` sind genau das Ergebnisregister. Die alten CAPs wurden also nicht umetikettiert. `summary.py` prüft die Abdeckung sämtlicher 32 übergebenen Signaturmarken und die Abfolge der Register.

Eine echte Gegenprobe ist Marke 28, freie Koeffizienten (0,0), lokale Blockmarke 3 (Indexkonvention ab 0). Mit nur dem vollständigen sauberen Ein-Label-Test aus §5 bleibt ein positives notwendiges Ω-Modell. Dieselbe Markierung fällt mit EK′. Das belegt, dass nicht bereits der gesamte vorherige Test leer war. `probes.py` rechnet beide Prüfungen neu.

## 7. Restregister und Folgerung

**Nachgerechnet:** Die folgenden Zahlen sind Anzahlen der *ursprünglichen* Zeilen, die noch wenigstens eine positive oder gekappte Obermarkierung besitzen. Die Zahl der Obermarkierungen (mehrere je Zeile) steht rechts.

| Stufe | C1 u1/u2 | C2 u1/u2 | C3 u1/u2 | Zeilen | Marken/Status |
|---|---:|---:|---:|---:|---|
| Eingang |11/17|21/12|11/9|81|56 P, 25 CAP |
| Voller universeller Spann |11/17|21/12|11/9|81|97 Erweiterungen |
| Exakte Blockfarben |11/17|21/12|11/9|81|435 lokale Klassen (549 mit Duplikaten) |
| Kern-Dualtest |6/2|21/9|11/9|58|176 P |
| Gemeinsames freies Label |4/0|21/9|6/3|43|33 P, 41 CAP |
| Vollsättigung |0/0|9/0|6/2|17|27 P, 5 CAP |
| **Mit lokalen Ausnahmefarben** |**0/0**|**0/0**|**0/0**|**0**|**0, kein CAP** |

Die drei u=2-Marken der vorletzten Stufe fallen zusätzlich im separat wiederholten höheren Suchlauf mit Rangziel 19+u. Das ist eine weitere Kontrolle, aber keine Abhängigkeit des Endtests aus §6.2.

**Hergeleitet, abhängig von den Eingängen:** Alle 43 ursprünglichen Zeilen mit u=1 (Nr.14) und alle 38 mit u=2 (Nr.20) sind im B23-Kernzweig ausgeschlossen. Zusammen mit dem Nichtbinär-/Tangenten-Ausschluss in h-sieben-b23 und der Diagonal-Obstruktion im vorherigen Bericht ist der gesamte beauftragte B23-Rand bei h=7,j(ℒ)=2,m′=14 entschieden. Nr.23 war bereits durch diese beiden vorherigen Berichte leer. Der neue Bericht behauptet nicht, alle übrigen R3h-/Qm-Profile bei m=15 auszuschließen.

**Vermutet (Übertrag):** Der gemeinsame freie Farbkanal und EK′ benötigen keine bestimmte Kubikform. Sie benötigen einen direkten Punktkern, einen bekannten gemeinsamen Schnitt I mit eindeutig globaler Relation, eine volle grobe Signaturdimension und eine lokal markierte unabhängige Ausnahmehülle. Wo diese vier Eingänge bestehen, kann der gleiche Faktor-Masken-Test die langsame kombinatorische Faktorliste durch einen reinen linearen Bildraumtest ersetzen. Die Anwendung auf andere Profiltypen müsste getrennt gegengelesen werden.

## 8. Prüfer, Gegenproben und Reproduktion

Eigenes Programmpaket, keine fremden Berichte. Wiederverwendet sind die binären Grundroutinen und die primitive Kernrelation aus den eigenen Vorgängerprüfern, im neuen Paket sind alle benötigten Dateien enthalten. Neu: `extend.py`, `blocks.py`, `fullblocks.py`, `dedup.py`, `dual.py`, `paired3.py`, `saturation.py`, `extra.py`, `endu2.py`, `summary.py`, `probes.py`. Alle Rechnungen exakt über F₂, keine numerische Approximation, kein Solver.

- Gegenprobe 1: unabhängige Aufzählung aller 256 Erweiterungen pro Eingangszeile aus der Scherungsnormierung. Absichtlich verfälschter Rang-3-Fall ohne den Nichtnullvertreter deckt nur 64 ab und wird erkannt.
- Gegenprobe 2: beide freien Fano-Summenrelationen haben genau Rang sechs.
- Gegenprobe 3: die unabhängig an zwei Punkten gewählten freien Farben würden einen Faktor fälschlich zulassen, gemeinsame Festlegung schließt ihn aus.
- Gegenprobe 4: konkrete positive notwendige Markerwahl 28 (0,0) 3 im Ein-Label-Sättigungstest; mit den Ausnahme-Farbbedingungen derselben Markerwahl erneut leer.

Der POSIX-Aufruf `PYTHONSAFEPATH=1 sh run.sh` startet höchstens zwei einzelne Python-Prozesse gleichzeitig. Alle Referenzen (einschließlich des leeren Restregisters) werden byteweise verglichen. Eingänge werden per SHA256 verglichen, die Git-Blob-SHAs sind als Herkunftsbeleg beigefügt. Ein Such-CAP bleibt in jeder Zwischenstufe explizit offen und muss in einer späteren Stufe nachgeprüft werden.

**Vollständiger eigener Referenzlauf (nachgerechnet):** 477,0 Sekunden Wandzeit (7 Minuten 57 Sekunden), 13 min 0,9 s Nutzer-CPU, 6,2 s System-CPU; maximal zwei gleichzeitig laufende, je einsträngige Python-Entscheider. Ausgeführt am Stück mit PYTHONSAFEPATH=1, Rückgabecode 0. Sämtliche 26 Referenzdateien und beide Eingangsprüfsummen stimmen. Die tatsächliche Lauf- und Vergleichsausgabe liegt in `ref/full-run.txt`. Kein finales CAP, kein 74er, keine Faktorlistenbehauptung.
