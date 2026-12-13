Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Fables Satz W und die drei gespeicherten Kerne

## 0. Ergebnis und Lesebasis

**hergeleitet — Urteil:** Satz W trägt mit kleinen Präzisierungen: Für gemeinsame Koordinatenräume W_τ folgt ℓ ≥ 6e aus B1 und B2 ohne Geradenunabhängigkeit und ohne Farbargument. Auch die geometrische Klassifikation p_v = 6 als Dreieck mit je einer zusätzlichen Geraden durch seine Ecken trägt; die Begründung zum Vierfachpunkt muss ergänzt werden. Die drei Transversalen dürfen konkurrieren. Die weitergehende Farb- und exakte Sichtbarkeitsbuchhaltung ist dagegen nicht Teil dieser Herleitung und ist in der angegebenen Allgemeinheit zu stark. Die Ungleichung P trägt unter ihrer eigenen Voraussetzung von höchstens drei Geraden je Ort.

**gerechnet:** F27, F40 und F108 besitzen bereits in der gespeicherten Standardbasis gemeinsame Koordinatenräume. Atomkosten sind respektive (6,7,7,7), (6,6,7,7,7,7) und 18-mal 6. Alle 21 Kosten-6-Atome sind Dreiecke mit drei nichtkonkurrierenden Ecktransversalen. P ergibt 156 ≥ 126, 228 ≥ 186 und 540 ≥ 486. Auch B1 und die direkte vollständige Sternzerlegung B2 wurden für alle drei Kerne nachgerechnet.

**hergeleitet — Umfang:** Die Abbruchregel greift nicht: Im verlangten Argument (N), (S), (E) bis zur quadratischen Ungleichung findet sich keine irreparable Lücke. Die Nachprüfung umfasst daher alle drei Kerne. Keine neue Bauplansuche; keine Lean-Arbeit, kein Push, kein PR, keine Repoänderung.

Lesestand: [`da598b0a8b875a56e39131a19e7ccf0e9de5ed05`](https://github.com/Justus42/matmul-rank-n2m/commit/da598b0a8b875a56e39131a19e7ccf0e9de5ed05), als `main` abgefragt, anschließend alle Dateien an diesem Commit gelesen. Pfadpräfix: `erkundung/steigung-fuenf/pappus/`.

- [claude/fable-jenseits-k.md](https://github.com/Justus42/matmul-rank-n2m/blob/da598b0a8b875a56e39131a19e7ccf0e9de5ed05/erkundung/steigung-fuenf/pappus/claude/fable-jenseits-k.md), §§1–4 (Blob `fb3a252dec82977c59abde57a63d19f3628e166d`).
- [chatgpt-gegenlesung-fable-umleitung.md](https://github.com/Justus42/matmul-rank-n2m/blob/da598b0a8b875a56e39131a19e7ccf0e9de5ed05/erkundung/steigung-fuenf/pappus/chatgpt-gegenlesung-fable-umleitung.md), §1.3 (Blob `8d6192cc44e296d510ca37462063135d93ff948a`).
- `begleitchat-f27-kern-gf11.json` (Blob `b2647beeefee224caf8c6d6f9871744317796de8`).
- `begleitchat-f40-kern-gf11.json` (Blob `3e15ce6e26bd99854ad85a6cc697305c11319cb4`).
- `begleitchat-f108-kern-gf11.json` (Blob `df138a120c905f8fee08d08f340546edb20e9812`).

## 1. Satz W, §2: Prüfung der drei Eingänge

**hergeleitet — Voraussetzungen:** E hat Dimension e. Die nichtnull Normale η_τ einer geometrischen Geraden wird einheitlich gewählt; ein ursprünglicher nichtnull Skalierungsfaktor kann in a_t bzw. der Termkoordinate absorbiert werden. W_τ = span{a_t : τ(t)=τ}. Jeder Term besitzt drei paarweise verschiedene geometrische Orte, und B1 gilt an jedem gefärbten Punkt c: span{a_t⊗η_t : t∋c} = V_c⊗c^⊥ mit V_c = span{a_t : t∋c}. B2: rank G = 3e und ker G = Σ_c Dep_c, wobei Dep_c = ker G ∩ K^{star(c)}. Die Direktheit aus der Gegenlesung §1.3 ist hierfür nicht nötig; Erzeugung genügt. Die dort genannten Rahmennebenbedingungen bleiben Voraussetzungen der Anwendung auf tatsächliche Blöcke.

**hergeleitet — Anfang trägt.** Sei (e_v) eine gemeinsame Koordinatenbasis und φ_v die duale Basis. P_v = {τ : e_v∈W_τ}, p_v = |P_v|. Jede Gerade benötigt mindestens dim W_τ Termspalten; somit ℓ ≥ Σ_τ dim W_τ = Σ_v p_v. Es ist keine Gleichheit und keine Spaltenunabhängigkeit erforderlich.

**hergeleitet — (N) trägt.** Das Bild von G ist Σ_τ W_τ⊗⟨η_τ⟩. Nach Koordinatenzerlegung ist das exakt ⊕_v e_v⊗span{η_τ:τ∈P_v}. Voller Rang 3e erzwingt Rang 3 in jedem Summanden. Insbesondere p_v≥3.

**hergeleitet — (S) trägt.** Für jede τ∈P_v gibt es eine Termspalte a_t auf τ mit φ_v(a_t)≠0, da sonst W_τ in ker φ_v läge. Fixiere diesen einen Term und eine seiner drei gefärbten Ecken c. Wegen a_t∈V_c ist φ_v(V_c)=K. Anwenden von φ_v⊗id auf B1 ergibt daher genau c^⊥ als Spann der Normalen der Terme durch c mit nichtnull φ_v(a). Dieser Raum hat Dimension 2. Die Normale von τ alleine reicht nicht; eine andere geometrische Gerade σ durch c muss beitragen. Aus φ_v(a_s)≠0 folgt σ∈P_v. An den drei verschiedenen Orten des fixierten Terms erhält man drei verschiedene Schnittorte der ausgewählten Geraden auf τ. Die drei Partnergeraden müssen ebenfalls verschieden sein, denn eine andere Gerade kann τ nur an einem Ort treffen. Keine Annahme über W_{τ,c} als Koordinatenraum ist nötig.

**hergeleitet — (E) trägt.** Eine beliebige Relation b=(b_τ) der Normalen von P_v lässt sich anheben: Wähle für jede τ∈P_v Termkoeffizienten μ_t mit Σ_{t∈τ} μ_t a_t=b_τ e_v; auf anderen Geraden setze μ_t=0. Dann Gμ=e_v⊗Σ b_τη_τ=0. B2 liefert μ=Σ_c ρ^c, ρ^c∈Dep_c. Definiere die lineare Projektion π_v durch (π_vρ)_τ=Σ_{t∈τ}ρ_t φ_v(a_t). Außerhalb P_v ist sie null, und π_vμ=b. Für jedes c gilt Σ_τ(π_vρ^c)_τη_τ=0, mit Träger auf den ausgewählten Geraden durch den Ort von c. Folglich wird der volle Normalenrelationsraum von den geometrisch lokalen Relationsräumen erzeugt. Eine Injektivität der Projektion auf einzelne Sterne oder Unabhängigkeit der projizierten Sternräume wird nicht benötigt. Gerade dies vermeidet die alte Träger-/Additivitätslücke der Spannregel.

## 2. Zählung bis p²−7p+9≥0

**hergeleitet — Präzisierung der Indexmenge:** Fixiere v, schreibe p=p_v. Summiert wird ausschließlich über geometrische Schnittorte y von mindestens zwei ausgewählten Geraden, mit m_y≥2. Mehrere Farben am selben Ort werden nicht mehrfach gezählt. Zwei verschiedene projektive Geraden durch y haben nichtproportionale Normalen; alle Normalen durch y liegen im zweidimensionalen Raum y^⊥. Der lokale geometrische Relationsraum besitzt daher exakt Dimension m_y−2. Das Bild jedes farbigen Sterns am Ort y liegt in diesem einen Raum.

Aus (N) und (E) folgt

    p−3 ≤ Σ_y (m_y−2).

Dies ist eine Dimensionsungleichung, keine Behauptung, dass die örtlichen Räume eine direkte Summe bilden. Aus (S) und der eindeutigen Schnittstelle zweier verschiedener Geraden folgt für jede τ∈P_v

    p−1 = Σ_{y∈τ}(m_y−1),
    # {y∈τ : m_y≥2} = p−1 − Σ_{y∈τ}(m_y−2) ≥ 3.

In einer nicht vollständigen affinen Inzidenzsicht genügt die entsprechende obere Abschätzung der ersten Summe durch p−1. Im vorliegenden projektiven Modell gilt Gleichheit. Summation über die p Geraden ergibt

    Σ_y m_y(m_y−2) ≤ p(p−4).

Für m_y≥3 gilt m_y(m_y−2)≥3(m_y−2), für m_y=2 sind beide Seiten null. Damit

    3(p−3) ≤ 3 Σ_y(m_y−2) ≤ Σ_y m_y(m_y−2) ≤ p(p−4),
    p²−7p+9 ≥ 0.

Für p=3,4,5 hat das Polynom die Werte −3,−3,−1. p≤2 scheitert bereits an (N). Also p≥6, und nach Summieren ℓ≥6e. Alle Schritte sind charakteristikunabhängig. Kein Farbschritt, keine Unabhängigkeit der Spalten je Gerade und keine Koordinatenannahme an lokalen Inzidenzräumen.

**hergeleitet — Urteil zu (a):** Im angeforderten Abschnitt bis einschließlich Polynom folgt jeder wesentliche Schritt. Die einzige redaktionelle Reparatur ist die explizite Beschränkung der Summen auf m_y≥2 und die Feststellung, dass die Relationen mehrerer Farben desselben geometrischen Ortes gemeinsam im selben lokalen Relationsraum liegen. Kein Gegenbeispiel zur Schranke.

## 3. §3: Geometrie bei p=6 und Reichweite der Farbaussagen

**hergeleitet — erste fehlende Detailbegründung:** Bei p=6 liegen zwischen den Schranken 9≤Σ_y m_y(m_y−2)≤12. Ein Fünffachpunkt kostet bereits 15 und ist unmöglich. Ein Vierfachpunkt kostet 8 und liefert nur zwei Relationendimensionen. Also muss mindestens ein weiterer Dreifachpunkt existieren. Es kann kein weiterer Vierfachpunkt existieren (Kosten 16), und zwei Dreifachpunkte wären ebenfalls zu teuer (8+6=14).

Der mögliche Dreifachpunkt kann höchstens eine der vier Geraden des Vierfachpunkts enthalten (eindeutiger Schnitt zweier Geraden). Daher muss er aus einer dieser vier und den beiden übrigen Geraden bestehen. Auf der betreffenden Vierfachpunktgeraden fallen dann die fünf Partnerschnitte in genau zwei Orte zusammen: drei Partner am Vierfachpunkt und zwei am Dreifachpunkt. Widerspruch zu (S). Damit ist der Vierfachpunkt ausgeschlossen. Fables knapper Satz hierzu ist repariert.

**hergeleitet — Klassifikation:** Es bleiben genau drei oder vier Dreifachorte (je Kosten 3). Jede Gerade enthält höchstens zwei davon: Jeder verbraucht zwei Partnerschnitte, insgesamt stehen nur fünf zur Verfügung. Wähle drei Dreifachorte a,b,c. Zwei dieser Orte müssen eine ausgewählte Gerade gemeinsam haben: Wären ihre Dreiermengen von Geraden disjunkt, würden sie die sechs Geraden ausschöpfen; ein dritter Dreifachort müsste aus einer der beiden Mengen mindestens zwei Geraden enthalten, was den eindeutigen Schnitt verletzte. Die drei gemeinsamen Geraden sind verschieden, da keine Gerade drei Dreifachorte trägt. Also bilden a,b,c ein nichtkollineares Dreieck mit Seiten ab,bc,ca. An jeder Ecke liegt genau eine weitere ausgewählte Gerade. Diese drei zusätzlichen Geraden sind paarweise verschieden und keine ist eine Dreiecksseite. Dies ist genau die beanspruchte geometrische Minimalform. Sind vier Dreifachorte vorhanden, konkurrieren die drei Transversalen im vierten Ort; sind es drei, bilden die Transversalen ein zweites Dreieck. Die Formulierung „zweites Dreieck“ gilt also nur im nichtkonkurrierenden Fall.

**hergeleitet — Abgrenzung der zusätzlichen Aussagen:** Die nach dem Polynom in §2 notierte exakte Gleichheit h_v=p_v−3 ist für den Rang des *Spanns* der lokalen Normalenrelationen richtig. Sie ist nicht als allgemeine Gleichheit der Summe der lokalen Dimensionen aus (E) verfügbar. Als Beispiel für die Unterscheidung auf reiner Inzidenzebene nehme man sechs Normalen x,y,z,x−y,x−z,y−z (Koordinatenfunktionale in GF(11)^3). Sie bilden das vollständige Viereck, mit vier Dreifachorten und je drei Schnittorten pro Gerade. Die ersten drei lokalen Relationen, welche jeweils eine Differenznormale ausdrücken, sind unabhängig und erzeugen den dreidimensionalen Relationsraum. Die vierte örtliche Relation ist abhängig. Damit gelten (N),(S),(E) geometrisch, obwohl Σ_y(m_y−2)=4>3. Das ist kein behauptetes Blockgegenbeispiel; es zeigt, warum die geometrische Summe nicht durch den Rang ersetzt werden darf. Für Satz W genügt die Ungleichung aus §2 dieses Berichts.

**hergeleitet — gefärbte Sichtbarkeit:** Auch die Zahl sichtbarer gefärbter Punkte und ihre Farb-Eindeutigkeit folgen nicht ohne zusätzliche lokale Atomannahmen aus gemeinsamer Koordinatenbasis der *gesamten* W_τ. Ein formaler Test an den Eingängen B1/B2: Nimm drei direkte Kopien desselben vorhandenen Koordinatensystems (etwa F27), mit zyklisch permutierten Farben. B1 und B2 zerfallen nach den drei E-Summanden und bleiben erhalten; die Geradenräume sind direkte Summen. Die drei Kopien der Kosten-6-Koordinate haben identischen Geradenträger. Ein invertibler Basiswechsel innerhalb dieser drei Richtungen lässt daher alle W_τ Koordinatenräume bleiben, kann aber eine duale Koordinate zur Summe der drei alten Koordinaten machen. Diese Projektion sieht an jeder ursprünglichen Relationsecke alle drei Farben und projiziert dort die jeweilige Sternrelation nichtnull. Zählt man farbige Sterne, können somit schon an den drei geometrischen Dreifachorten neun nichtnull projizierte Sternräume vorliegen statt drei. Dies ist ein Test der Logik der Eingänge, keine Suche nach einem neuen Verfahren. Er widerlegt insbesondere eine pauschale Identifikation von gefärbter Sternzahl, geometrischer Relationsdimension und Rang der Projektionen. Für die geometrische Schranke ist keine dieser Identifikationen nötig.

**offen:** Die darüber hinausgehenden Behauptungen zur eindeutigen lokalen Farbwahl, zur exakten Sichtbarkeitszahl, zum Ausschluss des vierten *aktiven* Relationsorts in beliebigen Blöcken und zu allgemeinen Flips werden hier nicht als Folgerungen von Satz W übernommen. Die spezifischen Rang-1-Kreuzpaar-Flips sind außerhalb des Auftrags. Falls solche Aussagen als Teil der Minimalform gemeint sind, ist die richtige hier abgesicherte Version die geometrische Minimalform, nicht eine allgemeine Farbklassifikation. In den drei gespeicherten Kernen wird die einfache farbige Dreiecksform zusätzlich beobachtet (siehe §5).

## 4. Ungleichung P (§4)

**hergeleitet — trägt:** Hier gilt die separate Voraussetzung, dass an jedem betrachteten geometrischen Ort höchstens drei benutzte Geraden zusammentreffen. Für die drei Dateien wurde sogar die stärkere geometrische Eigenschaft für alle paarweisen Schnitte nachgerechnet. Sei w_τ=dim W_τ und d(τ,σ)=dim(W_τ∩W_σ). Setze i_y=dim(W_τ∩W_σ∩W_σ′) an einem Dreifachort, sonst 0. Bei zwei Geraden liefert B1 für jede Spalte a auf τ durch y bereits a∈W_τ∩W_σ. Bei drei Geraden wähle η_τ,η_σ als Basis von y^⊥, η_σ′=αη_τ+βη_σ mit α,β≠0. Für die B1-Darstellung von a⊗η_σ erhält man

    0 = w'_τ + α w'_σ′,   a = w'_σ + β w'_σ′,

mit w'_λ∈W_{λ,c}⊆W_λ. Somit w'_σ′∈W_τ∩W_σ′ und w'_σ∈W_τ∩W_σ. Das zeigt a∈K_{τ,y}=(W_τ∩W_σ)+(W_τ∩W_σ′). Dessen Dimension ist d(τ,σ)+d(τ,σ′)−i_y. Eine aus Termspalten gewählte Basis von W_τ liefert mindestens 3w_τ zur Summe der lokalen Dimensionen, da jeder Basisvektor an drei verschiedenen Orten in K_{τ,y} liegt und die jeweils gezählten Basisvektoren unabhängig sind.

Komprimiere G zunächst auf ⊕_τ W_τ, dessen Abbildung in E⊗(K³)* vollen Rang 3e hat. Die Kompression ist surjektiv, und jede Relation lässt sich in ker G anheben. Aus B2 wird der komprimierte Relationsraum durch örtliche Relationsräume erzeugt. An einem Zweifachort gibt es keine solche Relation, an einem Dreifachort sind sie isomorph zum Dreifachschnitt (wegen der drei nichtnull Normalkoeffizienten). Daher Σ_y i_y ≥ Σ_τ w_τ−3e; auch hier wird nicht über Farben mehrfach gezählt.

Summiert über Geraden gilt

    3 Σ_τ w_τ ≤ 2 Σ_{τ<σ} d(τ,σ) − 3 Σ_y i_y.

Jedes Geradenpaar wird am gemeinsamen Ort höchstens einmal berücksichtigt. Zusammen folgt P:

    2 Σ_{τ<σ} dim(W_τ∩W_σ) ≥ 6 Σ_τ dim W_τ − 9e.

Keine allgemeine Koordinatenbasis nötig für P. Im Koordinatenfall ist die linke Seite Σ_v p_v(p_v−1), die rechte Σ_v(6p_v−9). Achtung: P als *summierte* Ungleichung alleine schließt einzelne p_v zwischen 3 und 5 nicht aus; positive Beiträge anderer Atome könnten negative kompensieren. Erst (N),(S),(E) je Atom liefern den individuellen Ausschluss. Fables Bemerkung in §4 ist in diesem Sinn zu lesen.

## 5. Rechnung an den gespeicherten Kernen (GF(11))

**gerechnet — Methode:** `weights` ist e×ℓ, die t-te Spalte ist a_t. Jede Normale wird aus dem Kreuzprodukt der ersten zwei Projektivpunkte bestimmt, durch ihren ersten nichtnull Eintrag normiert und am dritten Punkt geprüft. Drei verschiedene Orte und nichtnull Gewicht je Term wurden kontrolliert. Gruppierung nach der normierten Normale liefert W_τ. Ränge durch exakte modulare Gauß-Elimination; kein Fließkomma. Für jede Gerade wird der Rang mit der Zahl der nichtnull Zeilen des Gewichtsblocks verglichen. Gleichheit ist ein explizites Zeugnis, dass W_τ genau der durch diese Standardkoordinaten aufgespannte Raum ist. Schnittdimensionen werden unabhängig von dieser Basis über rank(W_τ)+rank(W_σ)−rank(W_τ+W_σ) gerechnet. Für p_v wird der Träger in der gemeinsamen Basis gezählt. Die Geometrie wird aus allen paarweisen Kreuzprodukten der Normalen bestimmt, nicht aus einer vorgegebenen Dreiecks- oder Netztabelle.

**gerechnet — B1/B2:** Für jeden gefärbten Stern werden rank(a_t⊗η_t) und 2rank(a_t) verglichen. Lokale Kerne werden per RREF explizit in K^ℓ eingebettet; der Rang ihrer vereinigten Basen wird mit ℓ−rank G und mit der Anzahl der Basisvektoren verglichen. Das prüft Erzeugung und Direktheit, nicht nur eine Dimensionsbilanz. Zusätzlich D=Σ_c rank(a_t:t∋c) und 2D−2ℓ−3e werden gerechnet. Kein neuer Tensorzertifikatsbau.

| Kern | e | ℓ | Σw | rank G | D | Sterne | B1-Verletzungen | Σ dim Dep | rank Σ Dep | 2D−2ℓ−3e |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| F27 | 4 | 27 | 27 | 12 | 33 | 12 | 0 | 15 | 15 | 0 |
| F40 | 6 | 40 | 40 | 18 | 49 | 14 | 0 | 22 | 22 | 0 |
| F108 | 18 | 108 | 108 | 54 | 135 | 36 | 0 | 54 | 54 | 0 |

**gerechnet — gemeinsame Basis und P:** Die Standardbasis genügt in allen Fällen; die Ranglisten stimmen exakt mit den Koordinatenträgergrößen überein. Jede einzelne Gerade hat sogar linear unabhängige Termspalten.

| Kern | Dimensionen W₁,…,W₉ | Atomkosten | Σ p(p−1) = linke Seite P | rechte Seite P | Differenz |
|---|---|---|---:|---:|---:|
| F27 | 2, 4, 2, 3, 3, 3, 2, 4, 4 | 6, 7, 7, 7 | 156 | 126 | 30 |
| F40 | 4, 4, 4, 4, 4, 4, 4, 6, 6 | 6, 6, 7, 7, 7, 7 | 228 | 186 | 42 |
| F108 | 12, 12, 12, 12, 12, 12, 12, 12, 12 | 18 × 6 | 540 | 486 | 54 |

Alle drei Geometrien haben maximal drei benutzte Geraden je geometrischem Schnittort. Die gemeinsame Geradennummerierung (lexikographisch nach normierter Normale) ist:

| Nr. | Normale |
|---:|---|
| 1 | (0,0,1) |
| 2 | (0,1,1) |
| 3 | (0,1,5) |
| 4 | (1,0,0) |
| 5 | (1,0,6) |
| 6 | (1,1,0) |
| 7 | (1,10,0) |
| 8 | (1,10,9) |
| 9 | (1,7,7) |

**gerechnet — jedes Atom:** In der folgenden Tabelle sind alle geometrischen Schnittorte des Atomträgers erfasst, einschließlich solcher, die im Termdatensatz des betreffenden Atoms nicht benutzt werden. n₂,n₃ zählen Doppel- und Dreifachorte, min ist die kleinste Zahl verschiedener Schnittorte auf einer ausgewählten Gerade. Für p=6 werden Seiten und Transversalen angegeben; die Seitenreihenfolge ist die Reihenfolge der Paarschnitte der drei Dreifachorte. Alle Dreiecksecken sind nichtkollinear, die drei Transversalen nichtkonkurrierend. Für jede Zeile beträgt die Zahl tatsächlich sichtbarer gefärbter Orte (nichtnull Koordinatenprojektion eines Terms) 9.

### F27

| v | p | Geradenträger | n₂ | n₃ | min | Dreieckseiten / Transversalen |
|---:|---:|---|---:|---:|---:|---|
| 1 | 6 | 1,2,3,7,8,9 | 6 | 3 | 3 | 1,3,7 / 2,8,9 |
| 2 | 7 | 2,4,5,6,7,8,9 | 9 | 4 | 4 | – |
| 3 | 7 | 1,2,4,5,6,8,9 | 9 | 4 | 4 | – |
| 4 | 7 | 2,3,4,5,6,8,9 | 9 | 4 | 4 | – |

Geometrische Dreifachorte (als Punkt und zugehörige Geradennummern), für jedes Atom:

- v=1: (1,0,0):1,2,3; (1,1,0):1,7,8; (1,1,2):3,7,9.
- v=2: (0,1,10):2,4,9; (1,10,1):2,6,8; (0,0,1):4,6,7; (1,5,9):5,8,9.
- v=3: (0,1,0):1,4,5; (0,1,10):2,4,9; (1,10,1):2,6,8; (1,5,9):5,8,9.
- v=4: (0,1,10):2,4,9; (1,10,1):2,6,8; (1,10,9):3,5,6; (1,5,9):5,8,9.

### F40

| v | p | Geradenträger | n₂ | n₃ | min | Dreieckseiten / Transversalen |
|---:|---:|---|---:|---:|---:|---|
| 1 | 6 | 1,2,3,7,8,9 | 6 | 3 | 3 | 1,3,7 / 2,8,9 |
| 2 | 6 | 2,4,6,7,8,9 | 6 | 3 | 3 | 2,4,6 / 7,8,9 |
| 3 | 7 | 1,2,4,5,6,8,9 | 9 | 4 | 4 | – |
| 4 | 7 | 1,3,4,5,7,8,9 | 9 | 4 | 4 | – |
| 5 | 7 | 2,3,4,5,6,8,9 | 9 | 4 | 4 | – |
| 6 | 7 | 1,3,5,6,7,8,9 | 9 | 4 | 4 | – |

Geometrische Dreifachorte (als Punkt und zugehörige Geradennummern), für jedes Atom:

- v=1: (1,0,0):1,2,3; (1,1,0):1,7,8; (1,1,2):3,7,9.
- v=2: (0,1,10):2,4,9; (1,10,1):2,6,8; (0,0,1):4,6,7.
- v=3: (0,1,0):1,4,5; (0,1,10):2,4,9; (1,10,1):2,6,8; (1,5,9):5,8,9.
- v=4: (0,1,0):1,4,5; (1,1,0):1,7,8; (1,1,2):3,7,9; (1,5,9):5,8,9.
- v=5: (0,1,10):2,4,9; (1,10,1):2,6,8; (1,10,9):3,5,6; (1,5,9):5,8,9.
- v=6: (1,1,0):1,7,8; (1,10,9):3,5,6; (1,1,2):3,7,9; (1,5,9):5,8,9.

### F108

| v | p | Geradenträger | n₂ | n₃ | min | Dreieckseiten / Transversalen |
|---:|---:|---|---:|---:|---:|---|
| 1 | 6 | 3,5,6,7,8,9 | 6 | 3 | 3 | 3,5,9 / 6,7,8 |
| 2 | 6 | 2,4,6,7,8,9 | 6 | 3 | 3 | 2,4,6 / 7,8,9 |
| 3 | 6 | 3,4,5,6,7,9 | 6 | 3 | 3 | 3,6,7 / 4,5,9 |
| 4 | 6 | 1,4,5,7,8,9 | 6 | 3 | 3 | 1,5,8 / 4,7,9 |
| 5 | 6 | 2,4,5,6,8,9 | 6 | 3 | 3 | 2,9,8 / 4,5,6 |
| 6 | 6 | 1,4,5,6,7,8 | 6 | 3 | 3 | 1,4,7 / 5,6,8 |
| 7 | 6 | 2,3,5,6,8,9 | 6 | 3 | 3 | 6,8,5 / 2,3,9 |
| 8 | 6 | 1,2,3,7,8,9 | 6 | 3 | 3 | 1,3,7 / 2,8,9 |
| 9 | 6 | 1,2,3,4,5,9 | 6 | 3 | 3 | 1,2,4 / 3,5,9 |
| 10 | 6 | 1,3,5,7,8,9 | 6 | 3 | 3 | 7,8,9 / 1,3,5 |
| 11 | 6 | 1,2,3,5,6,8 | 6 | 3 | 3 | 2,3,6 / 1,5,8 |
| 12 | 6 | 1,2,4,5,8,9 | 6 | 3 | 3 | 4,5,9 / 1,2,8 |
| 13 | 6 | 2,3,4,6,7,9 | 6 | 3 | 3 | 9,4,7 / 2,3,6 |
| 14 | 6 | 1,2,3,6,7,8 | 6 | 3 | 3 | 1,2,8 / 3,6,7 |
| 15 | 6 | 1,3,4,5,6,7 | 6 | 3 | 3 | 5,4,6 / 1,3,7 |
| 16 | 6 | 1,2,3,4,7,9 | 6 | 3 | 3 | 2,3,9 / 1,4,7 |
| 17 | 6 | 1,2,3,4,5,6 | 6 | 3 | 3 | 1,3,5 / 2,4,6 |
| 18 | 6 | 1,2,4,6,7,8 | 6 | 3 | 3 | 8,7,6 / 1,2,4 |

Geometrische Dreifachorte (als Punkt und zugehörige Geradennummern), für jedes Atom:

- v=1: (1,10,9):3,5,6; (1,1,2):3,7,9; (1,5,9):5,8,9.
- v=2: (0,1,10):2,4,9; (1,10,1):2,6,8; (0,0,1):4,6,7.
- v=3: (1,10,9):3,5,6; (1,1,2):3,7,9; (0,0,1):4,6,7.
- v=4: (0,1,0):1,4,5; (1,1,0):1,7,8; (1,5,9):5,8,9.
- v=5: (0,1,10):2,4,9; (1,10,1):2,6,8; (1,5,9):5,8,9.
- v=6: (0,1,0):1,4,5; (1,1,0):1,7,8; (0,0,1):4,6,7.
- v=7: (1,10,1):2,6,8; (1,10,9):3,5,6; (1,5,9):5,8,9.
- v=8: (1,0,0):1,2,3; (1,1,0):1,7,8; (1,1,2):3,7,9.
- v=9: (1,0,0):1,2,3; (0,1,0):1,4,5; (0,1,10):2,4,9.
- v=10: (1,1,0):1,7,8; (1,1,2):3,7,9; (1,5,9):5,8,9.
- v=11: (1,0,0):1,2,3; (1,10,1):2,6,8; (1,10,9):3,5,6.
- v=12: (0,1,0):1,4,5; (0,1,10):2,4,9; (1,5,9):5,8,9.
- v=13: (0,1,10):2,4,9; (1,1,2):3,7,9; (0,0,1):4,6,7.
- v=14: (1,0,0):1,2,3; (1,1,0):1,7,8; (1,10,1):2,6,8.
- v=15: (0,1,0):1,4,5; (1,10,9):3,5,6; (0,0,1):4,6,7.
- v=16: (1,0,0):1,2,3; (0,1,10):2,4,9; (1,1,2):3,7,9.
- v=17: (1,0,0):1,2,3; (0,1,0):1,4,5; (1,10,9):3,5,6.
- v=18: (1,1,0):1,7,8; (1,10,1):2,6,8; (0,0,1):4,6,7.

**gerechnet — Farbtest:** Für jedes Kosten-6-Atom wurden die eingebetteten lokalen Relationsbasen zusätzlich mit der jeweiligen dualen Koordinate auf die Geradenrelationen projiziert. Es ergeben sich in diesen Dateien genau drei gefärbte Sterne mit nichtnull Bild, je einer in Farbe A, B und C, an den drei geometrischen Dreiecksecken. Bei p=7 sind es vier solche Sterne an vier verschiedenen geometrischen Dreifachorten. Dies ist eine Beobachtung in der gespeicherten Basis, keine basisunabhängige Aussage aus Satz W. `results.json` enthält sämtliche Sternorte, Inzidenzlisten und Ränge.

## 6. Reproduktion und Schluss

**gerechnet:** `check-satz-w.js` wurde auf allen drei inhaltlich rekonstruierten JSON-Dateien ausgeführt; alle Assertions erfolgreich. Die Eingaben wurden vom GitHub-Connector am festgelegten Commit gelesen, verlustfrei als Punktwörter und Gewichtsmasken übertragen und beim Rückbau mit einem über die ursprüngliche JSON-Struktur berechneten 32-Bit-Rollchecksum verglichen. Das ist eine Transkriptionskontrolle, kein kryptographischer Nachweis; für die bytegenauen Originale kann das Skript direkt `git show` am festgelegten Commit verwenden. Das ZIP enthält den Prüfer, die Rekonstruktionsroutine, die drei inhaltlich identischen JSON-Eingaben und die vollständige Ausgabe. Die Zahlen wurden zusätzlich direkt am Connector-Datensatz mit separaten modularen Rangberechnungen erhalten.

**hergeleitet:** Die Schranke ℓ≥6e in der gemeinsamen Koordinatenklasse und die geometrische Form der Kosten-6-Atome sind tragfähig. F108 sättigt die Schranke mit ℓ=108 und e=18. Die notwendige Reparatur in §3 ist lokal und rein kombinatorisch; die zusätzlichen Buchhaltungsgleichheiten und Farbaussagen dürfen nicht ohne weitere Hypothesen mit Satz W gleichgesetzt werden.

**offen:** Die Grenze in ganz 𝔐 ohne gemeinsame Koordinatenbasis, die universelle Farbklassifikation und neue Bauweisen werden nicht untersucht. Kein Statusupdate.
