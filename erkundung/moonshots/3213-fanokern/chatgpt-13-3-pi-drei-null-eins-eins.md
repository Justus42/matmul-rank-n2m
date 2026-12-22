Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: das Nebentupel (0,1,1) bei π′ = 3

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **63 von 66 Zeilen fallen.** Drei Zeilen, drei Breitensignaturen bleiben. | hergeleitet, nachgerechnet | Unter den Eingängen des Ein-Paket-Berichts, nur u=0, dΩ=qΩ=1. |
| Für alle 24 Eingangsmodelle ist Σ dim D_c = dim D^E = 27. | hergeleitet, nachgerechnet | Ein Paket, ein zusätzliches Y, β=w=(8,8,6) nach der normierten Farbreihenfolge. |
| Das volle gemeinsame Fünferbild lässt 60 codierte Formen; sie sind gespalten und der volle rohe Keil hat Rang 14. | hergeleitet, nachgerechnet | d=3 oder 4; k_H=12; keine Annahme der Direktheit von projizierten Farbhüllen. |
| Exakte Klassenquotienten in allen drei Farben, gemeinsamer Schnitt nach den inaktiven Rechten. | hergeleitet, nachgerechnet | Sichtbare Farben 2(8−r_c), fehlende Y-Farbe 4+2(6−r₂) als neue aktive Ausgabeziele. |
| Nur ein lokaler Modelltyp bis auf die verwendeten Symmetrien, zwei gespaltene Bildformen. 23 normierte Quotientenkonfigurationen, 26 konkrete Quotientenabbildungen. | hergeleitet, nachgerechnet | Vollständige gemeinsame Quotientenzeugen einschließlich der drei Klassenausgaben; **keine** Faktorrealisierung in Breite 13. |

## 0. Quellen und Abgrenzung

**Übernommen.** Gelesener Stand: Zweig main von `Justus42/matmul-rank-n2m` am 22.12.2026. Relative Pfade beginnen mit `erkundung/moonshots/3213-fanokern/`.

- `auftrag-chatgpt-13-3-pi-drei-null-eins-eins.md` ganz, Blob `10fed2a80af29b16f95cc9536b1fd612ba3f9693`.
- `chatgpt-13-3-pi-drei-nebentupel.md` (N3), §§1–3 (Ein-Paket-Klassenraum, Labelmodelle, Schlüsselkapazität), §4 und §6 (Keile und Auswertungsträger), §§7–9 (Schnitt und Fünferbild für u=0).
- `chatgpt-13-3-pi-drei-eins-eins-eins.md` (E111), insbesondere §§3–5: Normalisierung der Fünferabbildung, kombinierte Norm-/Kreuzbilanz und zusätzlicher gemeinsamer Annullator mit Punktträgern; Blob `e0842121928a694ebc62e8b4c8051038c359d568`.
- `chatgpt-13-3-pi-drei.md` §§1–2, §5 (der gesamte reine Rechtsspann ist X), §6 (Bedeutung des numerischen Registers), insbesondere die Paarzahl mit `gegenlesung-paarzahl.md` §4.
- Eingabedateien des vorherigen Pakets unter `chatgpt-13-3-pi-drei-nebentupel/`: `ref/final/final-0.jsonl`, Blob `5ffd7ec6be190a05e27d2b1317ab9d821b98f4d4` (im ZIP rows.jsonl); `ref/pencilout/contract-0.jsonl`, Blob `54c6ccd0637736d34c2720153d9e55d644084a64` (models.jsonl); `ref/final/jointbudget.txt`, Blob `7304619a4680d920484e3bd1e9e77021dd8fc3e5`; `ref/jointinput.txt` (priorshapes.txt).

Nur die 66 beauftragten Zeilen und die darin genannten 149 Breitensignaturen mit 24 lokalen Modellnummern. Das Eingaberegister und seine Vollständigkeit werden übernommen. Von der Modelltabelle mit 40 Zeilen wird ausschließlich die in final-0.jsonl verwendete Teilmenge von 24 Nummern ausgewertet. Für **alle** diese Nummern werden der skalare Keilraum, die Rollen-Trägeridentitäten und die gemeinsamen Bildformen neu nachgerechnet. Kein Angriff auf (0,0,1), keine Änderung des anderen Nebentupels und keine Repo-Änderung.

## 1. Neue Rangbilanz und der Annullator aus E111

### 1.1 Klassenraum, das zusätzliche Y und die fehlende Farbe

**Übernommen (N3 §§1–2).** A=F₂³, X=F₂¹³, E=A⊗X. Der Produktspann R=Π⁻¹(V) enthält τ(E), dim V=25. Ein Ω hat die Form (p,q;x,y), sein Pfad ist (p⊗x,q⊗y,(p+q)⊗(x+y)). Die Paarbasis liefert B=⊕_c B_c, β=22. Als Räume in E summieren sich die B_c direkt; der Spann heißt B^E. In den 24 Modellen ist β_c=w_c, also haben die reinen **rechten** Basiswerte jeder Farbe keine Relation. P=1 ist der Paketpunkt; die Paket-Rechten seien r_c. Das zusätzliche Y ist (Q,Q;z₀,z₁) mit Q=2 und z₂=z₀+z₁. Die fehlende **linke** Farbe ist 2. Die Label bits (a₀,a₁,b) bedeuten a₂=a₀+a₁; b ist die zusätzliche Y-Klasse. Die 47 Basis-Y aus Paaren und Paket erzeugen Y₀; mit dem zusätzlichen Y ist Y von Dimension 48. Es gilt

    E₀=B^E ⊕ ⟨P⊗(r₀+r₁+r₂)⟩,  dim E₀=23.

**Hergeleitet.** Anders als in E111 ist die b-Klasse durch ein Y belegt. Daher gilt R/Y≅E/E₀; die **16 Ω** bilden dort eine Basis, und in Farbe 0 ist ihr korrigierter Ausgabevertreter modulo E₀

    n₀ = q⊗x + a₁ P⊗r₀ + b Q⊗z₀.                         (1)

In Farbe 1 ist es n₁ = p⊗y+a₀P⊗r₁+bQ⊗z₁. Farbe 2 hat

    n₂ = q⊗(x+y) + a₁ P⊗r₂ + b Q⊗z₂.                      (2)

Die drei Formeln stimmen modulo E₀ überein (Abziehen der Paket-Y, des zusätzlichen Y und der Paarpartner wie N3 §1). Entscheidend: Q⊗z₂ ist **kein** Generator der fehlenden Farbhülle D₂. Es tritt nur als feste b-Korrektur in (2) auf. Eine Scherung, welche b als selbständige Ausgabe-Koordinate wie in E111 behält, wäre hier falsch: b ist bereits in Y beseitigt, der Zielrang ist 16 statt 17.

**Hergeleitet.** Die sichtbaren Farbbreiten sind je 8, beide Labelrichtungen bleiben vollständig in W_c; damit ist D_c von Dimension 10 in A⊗W_c, c=0,1. Die fehlende Farbe hat W₂ von Breite 6, Ŵ₂=W₂⊕⟨r₂⟩ von Breite 7 und D₂ von Dimension 7. N3 §2 gibt hier die nur um eins schwächere Ungleichung 3(w₂+t₂)−β₂≥15, und sie ist mit 21−6=15 scharf. Sie wird unten **mit der einen b-Richtung** benutzt, nicht als alte 16er-Ungleichung.

### 1.2 Alle Farbspannen: Direktheit in E

**Übernommen (N3 §4, §6, §7).** k_H=12 (u=0, Lemma D), drei binär definierte konstante Abbildungen h_i und ein moving-Generator φ₀+zφ₁. Wegen des eindimensionalen nichtnulligen Keilraums sind die Binärkoeffizienten getrennt hebbar (wie in E111 §2). Im normierten Chart seien s,t die beiden skalaren Normalen des Pakets und des zusätzlichen Y. Ihre Keilwerte in den zwei binären Koeffizienten sind

    ε_c(s) für c=0,1,2 und ε_c(t) für c=0,1,
    ε₀(v)=(v,0), ε₁(v)=(0,v), ε₂(v)=(v,v).

Die Normalen s und t sind unabhängig. Dies wird ebenso wie die eindimensionale Normalenmenge aus den binären Labelmasken neu kontrolliert.

**Hergeleitet.** Die fünf genannten raw Keilwerte haben Rang vier: zwei unabhängige s-Werte, zwei t-Werte; die dritte s-Kopie ist ihre Summe. E₀ liegt im Kern des rohen Keils, weil die reinen Räume einzeln null liefern und die Paketsumme null liefert. Also dim D^E≥23+4=27. Andererseits ist die Summe der Farbhüllen-Dimensionen 10+10+7=27, sodass D^E direkt ist. Der Schluss gilt für jedes der 24 Modelle vor jeder Projektion.

**Nachgerechnet (Modellnummern nullbasiert).**

| Modell | dim D₀ | dim D₁ | dim D₂ | Σ dim D_c | dim D^E |
|---:|---:|---:|---:|---:|---:|
| 0 |10|10|7|27|27|
| 1 |10|10|7|27|27|
| 2 |10|10|7|27|27|
| 3 |10|10|7|27|27|
| 5 |10|10|7|27|27|
| 6 |10|10|7|27|27|
| 8 |10|10|7|27|27|
| 11 |10|10|7|27|27|
| 12 |10|10|7|27|27|
| 13 |10|10|7|27|27|
| 14 |10|10|7|27|27|
| 15 |10|10|7|27|27|
| 24 |10|10|7|27|27|
| 26 |10|10|7|27|27|
| 27 |10|10|7|27|27|
| 28 |10|10|7|27|27|
| 29 |10|10|7|27|27|
| 31 |10|10|7|27|27|
| 32 |10|10|7|27|27|
| 33 |10|10|7|27|27|
| 35 |10|10|7|27|27|
| 36 |10|10|7|27|27|
| 38 |10|10|7|27|27|
| 39 |10|10|7|27|27|

Die Direktheit dieser **vollen** Farbhüllen wird nicht auf ein rechtes Schnittbild übertragen. Bei Kerndimension k gehen höchstens 3k Dimensionen verloren.

## 2. Gemeinsames Fünferbild neu, einschließlich (1)

**Hergeleitet.** Der Konstantenrang ist neun, denn k_H=12. Im Viererkern der Konstanten ist das gemeinsame moving-Bild Z von Dimension d=3 oder4, der Stift hat generisch Rang drei. Die gemeinsamen rechten Bildwerte liegen in

    I = {(v₁,v₂,v₃, F₁(v₁)+F₂(v₂)+F₃(v₃)+z′) : z′∈Z},
    dim I = 9+d.

F_i:A→(A²)/Z können modulo den zwei Eichen p↦(p,0), p↦(0,p) verändert werden; ein GL₃-Wechsel der Konstanten mischt die drei F_i. Es genügt deshalb wieder der Spann ihrer normalisierten Abbildungen: sämtliche RREF-Basen der Dimensionen 0–3, mit Nullen zu drei Abbildungen ergänzt, wie E111 §3.

Alle im N3-Modell gespeicherten Träger (einschließlich der Summe zweier Rollen) werden mit eigenen binären Gleichungen kontrolliert: Für die Rollen (L,a) werden gerichtete Werte Lα_(L,a), für eventuelle zusätzliche Rechtsrichtungen freie drei Koordinaten und ein allgemeines ε-Bit angesetzt. Die Generator-Rohkeile liefern lineare Gleichungen. Für jedes gespeicherte Trägerwort werden die drei Komponenten seiner Identität als Zeilenspann der Gleichungen nachgerechnet. In allen 24 Modellen sind drei der Träger einzelne reine Rollenplätze und ihre moving-Bilder unabhängig. Der erzwungene gemeinsame Bildraum Z₀ hat Rang drei. Bei d=3 darf für seine drei tatsächlichen unabhängigen Träger eine Rechtsspaltung mit versteckter Kernkoordinate null gewählt werden; bei d=4 ist die gemeinsame Auswertung injektiv.

**Nachgerechnet.** prepare.py zählt alle 3- oder 4-Räume über den erzwungenen Trägern, vergleicht den vollständigen modellbezogenen Registersatz mit priorshapes.txt und prüft den generischen Stiftrang (Koeffizienten der 3×3-Determinanten). Die Codierung kann denselben Unterraum in zwei Echelonbasen behalten; diese Mehrzählung ist hier unproblematisch, weil **beide** Formen weiter geprüft werden. Keine Negativaussage stützt sich auf eine Auswahl nur eines günstigen Zeugen aus priorbudget.txt.

**Hergeleitet (die neuen gemeinsamen Tests).** Für einen Schlüssel (p,q,a₀,a₁,b), wie in N3 §3, haben die drei konstanten Koeffizienten eine gemeinsame α∈F₂³. Die moving-Werte x_m,y_m erfüllen

    p∧x_m = ε₀(a₀s+bt),
    q∧y_m = ε₁(a₁s+bt),
    (p+q)∧(x_m+y_m) = ε₂((a₀+a₁)s).

Beide rechten Werte müssen gleichzeitig im selben I liegen. Je Modell ist die Summe der lokalen Schlüsselränge eine Obergrenze für die 16−κ₀ gewählten aktiven Produkte; die tatsächliche Wahl ist am jeweiligen linken (p,q) labelunabhängig (N3 §3, Austauschargument). Bei u=0 wird nicht gefordert, dass alle erlaubten Schlüssel in der wirklichen Basis vorkommen; die Kapazität ist nur bei einigen Zeilen ausgereizt.

Für inaktive Ω gilt die volle gemeinsame Ausrichtung J(x)=p⊗η, J(y)=q⊗η. Setze A_η={p:p⊗η∈I}. Für dim A_η≥2 erzeuge im selben Bild IN (rechte Werte), IP (reine Endpunkte) und IC (reine Endpunkte plus Kreuzwerte). Die Orientierung eines ungeordneten Paars für IC genügt, weil die vertauschten Kreuzblöcke sich um die drei reinen Tensoren der Geraden unterscheiden. Wenn e=13−dim I, sind

    rank IN+e ≥ j,  rank IP+3e ≥ D_in,  rank IC+3e ≥ D_in+κ₀

notwendig. Die inaktiven Kreuzklassen sind unabhängig modulo E₀, daher ist vor dem Schnitt die Summe aus Endpunkten und Kreuzwerten tatsächlich von Rang D_in+κ₀. Im selben Bild muss die gesamte großzügige Farbhülle Rang ≥27−3e und die gesamte mögliche Kreuzspanne Rang ≥3dim I haben.

Sei Ψ der gemeinsame rohe Fünfer-Keil auf A⊗I. Nach (1) muss der Spann der korrigierten Ω-Normen den ganzen Rang Ψ erreichen. Die korrigierte Norm ist

    Ψ(q⊗J(x)) + a₁ ε₀(s) + b ε₀(t) in den moving-Koordinaten.   (3)

Ohne zusätzliche b-Ausgabekoordinate. Die Summe der Ränge des möglichen Aktivenspanns und κ₀ sowie die Summe des möglichen Inaktivenspanns und 16−κ₀ müssen ebenfalls mindestens rank Ψ sein. Alle Filter sind Obermengen der wirklichen Wahl; es gibt keine Zwangswahl eines frei ausgewählten Ω-Zeugen.

**Nachgerechnet.**

| d | codierte Normalformen | Schlüsselkapazität | gemeinsame Inaktivbudgets | Farbhüllen | volle Kreuzspanne | Norm und Anzahl |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 350 544 | 350 544 | 49 528 | 1 152 | 24 | 24 |
| 4 | 38 448 | 38 448 | 20 736 | 3 276 | 36 | 36 |

Alle 60 restlichen Formen haben F₁=F₂=F₃=0 in der angegebenen Eiche. verify_inputs.py kontrolliert generischen Rang drei aller Z und rechnet unabhängig auf dem vollen rechten Raum aus:

    rank Ψ = 14,   dim ker Ψ = 25,
    dim Spann aller ausgerichteten reinen Tensoren =25.

Für d=3 ist hier eine zusätzliche rechte Kernkoordinate aufgenommen. Fünferbild und Normspannen stehen vollständig in ref/first.txt. Das ist eine Aufzählung aller überlebenden Bilddaten, nicht nur eines Zeugen je Budget.

### 2.1 Weshalb der Annullator allein hier nicht entscheidet

**Hergeleitet.** Weil D^E Rang 27 und seine rohe Keilausgabe Rang 4 hat, gilt D^E∩ker Ψ=E₀ (Rang23). Auf dem **vollen** E ist ker Ψ aber Rang25. Also ist der Raum der Restriktionen der Funktionale mit f(D^E)=0 auf ker Ψ zweidimensional. Man braucht **zwei** unabhängige solche Funktionale modulo Ψ*, nicht nur eines wie im Rest (1,1,1). Das einzelne f steigert den notwendigen Rang 14 auf 15; erst das Paar auf 16. Hier sind die beweglichen r/z-Korrekturen bei f null, da sie in D^E liegen. Die Punktträgerbedingung ist für jedes in einer einzelnen Rolle erzwungene v_c unverändert:

    L⊗v_c ∈ B_c^E,    f(L⊗v_c)=0.

**Nachgerechnet (Negativkontrolle, keine Zeilenausscheidung).** hyper_pilot.cpp enumeriert f genau in Modell 0 für seine drei codierten Bildformen. In d=3 wird die versteckte Kernkoordinate in f aufgenommen und die drei unabhängigen tatsächlichen Punktträger werden als Lifte ohne Kernanteil benutzt. Die drei konstanten Formanteile können modulo Konstantenkeile als Quadriken geschrieben und unter GL₃ als Teilraum von Dimension ≤3 normalisiert werden. Der übrige Formanteil auf A⊗(Z⊕Kern) hat 12 Bits. Das Programm fordert die drei Punktträger, f≠0 auf ker Ψ, alle Inaktivbudgets, die konkreten Schlüsselmasken mit f null an den drei Endpunkten und Rang 15 für (Ψ,f) auf den korrigierten Ω. Es bleiben viele Formen:

| d | codierte Z | Formanzahl nach Punktträger-/Nichtnullfilter pro Z | Passzahl pro Z |
|---:|---:|---:|---:|
|3|1|1 080 288|709 336|
|4|2|1 080 288|294 828|

Je codierter Z-Basis liegt ein konkreter Formzeuge mit Budget in ref/hyper-pilot.txt. Das ist kein Gegenbeispiel zur Rangentscheidung, sondern nur eine Negativkontrolle für die Übertragung des **einzelnen** Zusatzfunktionals. Ein gemeinsames Paar für dieselben wirklichen Farbräume ist damit nicht realisiert. Den weiteren Angriff führen wir deshalb über die exakten drei Klassenquotienten.

## 3. Das skalare Inaktivenhyperplan-Bild

**Hergeleitet und nachgerechnet.** Im gespaltenen I ist für eine inaktive Ω der moving-Teil (δ₀p,δ₁p) bzw. (δ₀q,δ₁q), mit gemeinsamen δ∈F₂². Nur wenn die entsprechende äußere Punktmenge A_δ mindestens drei Nichtnullpunkte hat, sind zwei unabhängige linke Werte möglich. Die von **allen** solchen inaktiven rechten Bildwerten erzeugte moving-Teilmengen-Spanne hat in jedem der 60 Bildformen Kodimension eins in Z. Ihr Urbild im vollen X ist ein Hyperplan J_all. Sämtliche tatsächlichen inaktiven rechten Werte liegen darin, auch wenn j kleiner als 12 ist. Sei χ die binäre rechte Linearform mit Kern J_all. In jeder Form gibt es genau einen äußeren Punkt U, an dem ein reiner rechter Wert χ=1 haben kann. Auf den übrigen sechs Punkten ist χ null für alle reinen Werte.

Der Prüfer scalar.py zählt für jeden aktiven Schlüssel die zulässigen moving-Paare und damit ihre χ-Werte. Zwei mögliche Realisierungen desselben Schlüssels differieren um eine vollständig ausgerichtete Ω derselben Linksmatrix, also sind die χ-Werte gleich; der Code kontrolliert die Eindeutigkeit. Die drei Paketwerte und die beiden Rechten des zusätzlichen Y werden nicht frei zwischen den einzelnen Schlüsseln gewählt: χ auf ihren Rollen-Summen wird gemeinsam variiert, unter den festgelegten Trägeridentitäten und den rohen Keilen. In Farbe c ist g_c∈{0,1} die reine Bildflagge, also χ(W_c)≠0. Jeder aktive Endpunkt mit Label a_c,b muss nach χ die richtige Farbkomponente ergeben, modulo g_c⟨U⟩. Die Paket-Y, das zusätzliche Y, die reinen Paare und alle so zugelassenen Ω müssen rechts modulo J_all die volle τ(A) erzeugen.

**Hergeleitet.** Jede ausgerüstete Farbe mit g_c=1 benötigt mindestens einen neuen reinen rechten Wert außerhalb des Inaktivenspanns. Deshalb gilt r_c<β_c. Dieser Test wird in jeder Farbreihenfolge des Registers angewandt. Die beiden sichtbaren Farben müssen in allen nach dem skalaren und dem fehlenden Farbtest noch möglichen Konfigurationen g₀=g₁=1 haben; bei κ₀=6,7 muss auch g₂=1 sein, bei κ₀=8 ist g₂=0 oder1 möglich. Der Neunerrand mit D_in=21 benötigt sogar bei nur zwei Flaggen mindestens zwei neue reine Rechte, hat aber β−D_in=1. Er fällt vollständig.

**Nachgerechnet.** Unter der reinen skalaren Flaggen- und Kapazitätsbilanz bleiben 46 Zeilen. Der Test ist bewusst großzügig in J_all; er verwendet nicht eine angebliche Gleichheit J_in=J_all für j<12.

## 4. Die scharfen drei Klassenquotienten

### 4.1 Die Gleichheit der fehlenden Farbe

**Hergeleitet.** Bezeichne mit W_(L,c) die rechten Werte der reinen Tensoren am äußeren Punkt L in Farbe c. Weil β=w in jeder Farbe, ist

    W_c = ⊕_L W_(L,c),    B_c=⊕_L L⊗W_(L,c).

Sei W^in_(L,c)⊆W_(L,c) der Spann der inaktiven Endpunkte an diesem Punkt. Seine Dimensionssumme in Farbe c ist r_c. Setze T_(L,c)=W_(L,c)/W^in_(L,c), d_(L,c)=dim T_(L,c). Die Gesamtsumme der d_(L,c) in Farbe c ist β_c−r_c.

Aus (2) folgt E=E₀ + A⊗Ŵ₂ + ⟨Q⊗z₂⟩. Der erste Quotient der Farbhülle ist wegen der Gleichheit 3·7−6=15 höchstens 15-dimensional, der gesamte Ausgaberaum E/E₀ ist 16-dimensional. Daher **muss** E₀∩(A⊗Ŵ₂)=B₂ gelten, und Q⊗z₂ liefert modulo E₀+A⊗Ŵ₂ die fehlende Dimension. Dies ist der neue Gleichheitsschluss. Es gibt also einen exakten Klassenisomorphismus

    E/E₀ ≅ F₂ b ⊕ (A⊗Ŵ₂)/B₂.

Nach dem Quotienten nach den inaktiven Farben muss die Ausgabe der aktiven Ω surjektiv auf

    F₂ b ⊕ A⊗⟨r₂⟩ ⊕ ⊕_L (A/⟨L⟩)⊗T_(L,2)              (4)

sein. Dimension 4+2(6−r₂). Inaktive Ω werden dort alle null.

Ein aktiver Schlüssel liefert in der ersten vierdimensionalen Komponente das **feste** Wort (b,a₂q+a₁P). Sein reiner Korrekturwert kann nur im Punktsektor L=p+q liegen und trägt (q mod L)⊗v mit v∈T_(L,2) bei. Wenn g₂=1, ist χ auf diesem Punktsektor bei L=U die erste nichtnullige Koordinate; ihr Wert ist durch den skalaren rechten Endpunkt und gegebenenfalls r₂ festgelegt. Diese Quotientenausgabe ist stärker als derselbe skalare Kreuzwert in A, weil wir die a₂-r₂-Koordinate und die neuen U-Rechten getrennt halten.

Für eine ausgewählte Schlüsselbasis sei n_L die Anzahl der Wörter mit L=p+q; n_{L,ar q} sei die Anzahl je nichtnulligem q mod L. Um zwei unabhängige Kopien eines d_L-dimensionalen Rechtsraums zu erzeugen, sind notwendig

    d_L≤min(⌊n_L/2⌋, n_L−max_{ar q} n_{L,ar q}).         (5)

Die zweite Ungleichung ergibt sich durch Quotientieren der linken Ebene nach der häufigsten Richtung; dort muss noch der ganze Rechtsraum erreicht werden. Der Code zählt alle möglichen d_L und alle binären Werte v in (4) auf, mit jeweils **derselben** ausgewählten Menge unabhängiger Schlüssel. Es wird Rang 4+2(6−r₂) verlangt.

**Nachgerechnet.** Alle 16 lokalen Modelltypen mit Schlüsselkapazität sieben fallen bereits an (4) mit der skalaren Flagge. Die acht Modellnummern mit Kapazität zehn sind 0,1,2,3,24,28,32,36. Im hohen Kapazitätsmodell ist r₂=5 für g₂=1, r₂=6 für g₂=0 erzwungen; insbesondere r₂ nicht kleiner als fünf. Der Stand nach (4) ist 33 Zeilen mit 53 Signaturen.

### 4.2 Die beiden sichtbaren Farben

**Hergeleitet.** In den sichtbaren Farben gilt E=E₀+A⊗W_c und 3·8−8=16. Daher ist E₀∩(A⊗W_c)=B_c, und die vollständige Ausgabe entspricht jeweils exakt (A⊗W_c)/B_c. Nach dem Quotientieren der inaktiven Rechten ist der Zielraum

    ⊕_L (A/⟨L⟩)⊗T_(L,c),  Dimension 2(8−r_c), c=0,1.     (6)

Bei den hohen acht Modellen lässt sich die lokale Rollenstruktur besonders einfach schreiben. Nach gegebenenfalls Vertauschen der sichtbaren Farben und einem äußeren Basiswechsel mit P=1, Q=2 fest, U=4, sind die nichttrivialen Rollen:

| Farbe | Slots zusätzlich zu (L,0) an allen L und (P,1),(Q,2) |
|---|---|
| 0 | (U,3) |
| 1 | (V,1),(W,2), V=P+U=5, W=Q+U=6 |

Ein Slot (L,a) bezeichnet einen reinen Rollen-Summenwert am Punkt L; a sind die beiden Rechtsgeneratorbits. Die drei Einzelträger u∈W_(U,0), v∈W_(V,1), w∈W_(W,1) haben die festgestellten moving-Bilder ε₀(U), ε₁(V), ε₁(W) und alle Konstanten null. Ihre gemeinsamen Bildwerte sind unabhängig. Bis auf reine Additionen an den **jeweils eigenen** Punkten P und Q können deshalb die sichtbaren Generator-Rechten als

    r₀=z₀=u,    r₁=v,    z₁=w                              (7)

gewählt werden. Diese Änderungen sind ohne Verlust in allen Farbkosets, den Ausgabekorrekturen (1) und den Y-Spannen zulässig (sie addieren nur reine Paarprodukte). Sie sind keine Änderung der vollständigen tatsächlichen Zerlegung. Im Code wird die Rollenform für jedes verwendete Modell explizit geprüft.

Ein Endpunkt am Punkt R in Farbe c mit Label a_c,b kann nach (7) wie folgt geschrieben werden. Bei einem Träger v_L der Rolle A_L=(A₁,A₂) bilde

    g_L = a_c A₁ P + b A₂ Q.

Wenn R≠L, muss g_L∈⟨R,L⟩ liegen; der eindeutig bestimmte R-Koeffizient gibt an, ob v_L als Summand des Endpunkt-Rechten vorkommt. Bei R=L wird sein Koeffizient der reinen Punktkorrektur zugeschlagen. Der Rest des rechten Endpunkts ist ein freier Wert in W_(R,c). Dies folgt durch Koeffizientenvergleich in der direkten reinen Rechtsbasis, nicht durch eine zusätzliche Inzidenzannahme.

In der Ausgabe n₀ (bzw. n₁) wirkt daher der feste Beitrag des Trägers v_L in seinem eigenen Punktsektor mit dem Koeffizienten

    Kreuzlinke · (R-Koeffizient)
       + a_andere A₁ P + b A₂ Q   modulo ⟨L⟩.

Die einzige freie Korrektur eines Schlüsselwortes liegt im Sektor R und wird mit der Kreuzlinken multipliziert. Für jeden Träger v_L ist seine Klasse in T_(L,c) entweder null oder kann als erste Basisrichtung gewählt werden. Ist L=U und χ(v_L)=1, ist sie nicht null und erste χ-Koordinate. Alle anderen neuen Richtungen an U können χ-null gewählt werden. Bei R=U ist der χ-Wert der freien Korrektur genau der bereits berechnete rechte skalare Endpunktwert; alle anderen Punktbeiträge haben χ=0.

**Hergeleitet.** Die Punktbudgets (5) werden um höchstens **eine** Dimension erhöht, wenn an diesem Punkt ein nichtnulliger bekannter Träger im Quotienten vorhanden ist: Nach Quotientieren nach dieser einen Trägergeraden müssen wieder sämtliche Dimensionen durch die freien Korrekturen der dortigen aktiven Ω gefüllt werden. Dies behauptet keine Unabhängigkeit von Träger und freier Korrektur. Das Programm enumeriert d_(L,c), die Null-/Nichtnullwahl des Trägers und die damit möglichen lokalen Vektorwerte. Für ein beliebiges Teilset S der gewählten aktiven Schlüssel ist der Rang, den eine tatsächliche Wahl von einem Vektor pro Schlüssel erreichen kann, höchstens

    rank(Spann aller Möglichkeiten an S) + (#Schlüssel außerhalb S).   (8)

Alle 2^(16−κ₀) Teilsets sind möglich; der Test wird nur als notwendiger Rangtest benutzt. Wichtig: Die aktive Schlüsselmenge wird nicht je Farbe neu gewählt. Für dieselbe unabhängige Schlüsselmenge müssen (4) und beide (6) erfüllbar sein.

**Nachgerechnet.** `scalar.py`, `visible_config.py`: 17 208 codierte Kombinationen aus Schlüsselwahl, Punktdefiziten und Träger-Nullentscheidungen (hier auch Budgets, die nicht im Eingangsregister vorkommen; diese werden im folgenden Schritt entfernt). Abgleich **in jeder** im Eingangsregister enthaltenen Farbreihenfolge gibt 27 Zeilen, 39 Signaturen. Der Stand nach den drei Schritten lautet in kompakter Form:

| Filter | Zeilen | Signaturen |
|---|---:|---:|
| Eingabe |66|149|
| skalarer Inaktivenhyperplan |46|79|
| exakter Quotient der fehlenden Farbe |33|53|
| zusätzlich beide sichtbaren Quotienten |27|39|

Keiner dieser Tests voraussetzt den einzelnen zusätzlichen Annullator aus E111; in diesem Zweig liefert die Gleichheit der Klassenräume einen direkteren Hebel.

## 5. Der gemeinsame rechte Quotient nach den wirklichen inaktiven Rechten

**Hergeleitet.** Sei J_in der von den **gewählten** inaktiven Ω erzeugte rechte Raum, dim J_in=j. Anders als in §3 kann J_in kleiner als J_all sein. Wir prüfen jetzt das ganze X/J_in von Breite k=13−j. W_in,c liegt in J_in. Für jeden Quotienten T_(L,c) werden die d_(L,c) neuen Rechten als formale Basisplätze aufgeführt, einschließlich der gewählten Trägerbasis. Für r₂ wird genau ein weiterer formaler Platz ergänzt, weil r₂∉W₂. Damit hat der formale Raum F₂^s die Dimension

    s = 22−D_in+1.

Die tatsächlichen Bilder dieser formalen Rechten bestimmen eine lineare Abbildung F₂^s→X/J_in. Die reinen Rechtswerte spannen nach π-drei §5 ganz X, daher müssen die Plätze **ohne r₂** bereits den vollständigen Quotienten spannen. χ verschwindet auf J_in. Im formalen Raum ist χ für jeden U-Sektor mit gesetzter g_c-Flagge die erste Koordinate, sonst null; auf r₂ ist χ=1 in allen noch möglichen skalaren Mustern. Die formale χ-Zeile ist damit fest, nicht ein zusätzlicher freier Filter. Der Kern der formalen linearen Abbildung muss Dimension s−k besitzen und in ker χ liegen.

**Hergeleitet.** Es genügt, alle diese Kernräume in RREF aufzuzählen; zwei Surjektionen mit demselben Kern unterscheiden sich nur in der Basis des Zielraums. Jede tatsächliche rechte Realisierung im Schnitt kommt somit als einer der getesteten Quotienten vor. Die von den sichtbaren Farbrollen erzwungenen Generatorrechte werden mittels ihrer formalen Trägerplätze realisiert, r₂ durch den letzten Platz. Die drei Paket-Y und das zusätzliche Y sowie die reinen Paare sind dadurch als Produkte im Quotienten vollständig bestimmt. Änderungen an r₀,r₁,z₀,z₁ durch reine Additionen am eigenen Generatorpunkt ändern diese Y-Spanne nicht: Die Differenz ist jeweils eine reine Paarstelle. Somit darf (7) vor der Projektion benutzt werden.

Für die aktiven Schlüssel werden die drei formalen rechten Korrekturwerte an ihren eigenen Punkten gewählt. Die sichtbaren rechten Werte sind die oben beschriebenen festen Trägerbeiträge plus die jeweiligen formalen Korrekturen; der fehlende Farbwert ist a₂r₂ plus eine formale reine Punktkorrektur. Im **selben** linearen Quotienten müssen die projizierten rechten Werte x+y=z sein und die vorgegebenen χ-Bits behalten. Die inaktiven Ω sind in diesem Quotienten alle null. Also müssen projizierte Y und gewählte aktive Schlüssel dort den vollständigen Produktspann erzeugen:

    rank span(Y′, Ω′) = 3k + dim V′.

Denn die Projektion des Produktspanns enthält weiterhin den ganzen Ausgabekern und hat Pfadbild genau V′. V′ wird von den projizierten reinen Pfaden und den drei Defektgeneratoren erzeugt, also bereits von den projizierten Y-Pfaden. Diese Rangprüfung benutzt keine unbekannte untere Schranke für das kleinere Format, sondern die genaue Urbild-Dimension.

**Hergeleitet (gemeinsamer Endtest).** Erst wird die großzügige Menge sämtlicher Schlüsseloptionen pro Quotient auf Spann und (8) getestet. Dann folgt ein **exakter simultaner Test**: Für jeden gewählten Schlüssel wird eine einzige formale Dreierbelegung (x,y,z) gewählt. Sie muss gleichzeitig
- in allen drei Klassenquotienten (4),(6) die jeweiligen vollen Ränge erreichen,
- den richtigen linearen Quotienten und die χ-Werte haben, und
- gemeinsam mit Y′ den vollen projizierten Produktspann erzeugen.

Dazu werden vier Binärrangbasen in demselben Suchzustand geführt. Eine gleiche Belegung wird in allen vieren addiert. Die Suche schneidet nur ab, wenn der Rang zusammen mit allen noch möglichen Kandidaten oder der Rang plus Anzahl restlicher Schlüssel nicht mehr genügt. Für jeden positiven Quotienten wird eine konkrete simultane Belegung ausgegeben.

**Nachgerechnet.** Die acht hohen Kapazitätsmodelle bilden einen Symmetrietyp: gegebenenfalls Vertauschung c₀/c₁ mit p↔q, x↔y, a₀↔a₁; äußerer GL(A)-Wechsel fixiert P,Q und sendet jeweils U auf 4. Die ganze Punktkonfiguration einschließlich der Träger V,W, Defizitarrays, Schlüssel und χ-Bits wird transformiert. Diese Normalisierung ändert den Quotiententest nicht. `canonconf.py` bildet die Fälle je tatsächlicher Zeile und Breitensignatur auf 1 464 normierte Quotientenaufträge ab. Es bewahrt die Rückzuordnung zu **allen** ursprünglichen Signaturen. Die beiden zugrunde liegenden I-Bildformen sind nach Normalisierung Z=⟨4,24,40⟩ bei d=3 und Z=⟨4,8,16,32⟩ bei d=4; eine unabhängige Mengenrechnung prüft diese Orbitangabe auf den hohen Modellen.

**Nachgerechnet.** quotient.cpp zählt alle χ-kompatiblen Kernräume auf, bei denen die reinen Plätze den Zielraum spannen:

| Schritt | Anzahl |
|---|---:|
| Quotientenaufträge | 1 464 |
| lineare Quotienten mit reiner Surjektivität | 2 504 238 |
| Dimensionsbudget von Y′ und aktiven Stellen | 2 501 367 |
| alle gewählten Schlüssel gemeinsam möglich | 990 |
| voller großzügiger Produktspann | 26 |
| Teilset-Rangtest (8) | 26 |
| einheitliche formale Belegung mit allen drei Klassenrängen und vollem Produktspann | **26** |

Diese 26 linearen Quotienten liegen in 23 normierten Konfigurationen. Für jeden wird eine tatsächliche formale Endpunktbelegung, ihre drei Klassenvektoren, die projizierten Faktoren und der projizierte Rang ausgegeben. Ein eigener Python-Direktprüfer verify_witnesses.py rekonstruiert daraus jede der 26 gleichzeitigen Belegungen, kontrolliert die Labelkosets und χ, die drei Klassenränge sowie die vollständige τ-Ausgabe und alle projizierten Pfade. Dies sind nicht 26 Quotienten, die lediglich getrennte Farbrangtests bestehen; die **selben** projizierten Produkte bestehen die gemeinsame Prüfung. Die Quotientenaufzählung beginnt nicht mit einer ausgewählten Stichprobe der 27 Zeilen; sämtliche 1 464 Aufträge und sämtliche möglichen Kerne werden abgearbeitet.

## 6. Die drei verbleibenden Zeilen und ihre kleinste Konfiguration

**Nachgerechnet.** Rückübertragung über projectionmap.jsonl liefert:

| κ₀ | j | r sortiert | D_in | r in der normierten Farbreihenfolge | Quotientenbreite | normierte Konfigurationen / Quotienten |
|---:|---:|---|---:|---|---:|---:|
| 6 |11|(5,6,6)|17|(6,6,5)|2|3 / 6|
| 7 |12|(5,7,7)|19|(7,7,5)|1|17 / 17|
| 8 |12|(6,7,7)|20|(7,7,6)|1|3 / 3|

Jeweils eine Breitensignatur, in der ursprünglichen Reihenfolge β=w=(6,8,8). Alle acht hohen Modellnummern 0,1,2,3,24,28,32,36 kommen als derselbe Symmetrietyp noch vor. Die 16 Modelle mit Schlüsselkapazität sieben fallen. Der Neunerrand fällt. Das vollständige Endregister ist ref/rest.jsonl.

**Nachgerechnet und hergeleitet.** Nach der Normierung auf P=1, Q=2, U=4, V=5, W=6 sind die verbleibenden **neuen reinen Punktdimensionen** (Quotienten nach den inaktiven Endpunkten) sogar fest:

| κ₀ | Farbe 0 (Einzelträger u) | Farbe 1 (Doppelträger v,w) | Farbe 2 |
|---:|---|---|---|
|6|d₃=1, d₄=1|d₄=2|d₄=1|
|7|d₄=1|d₄=1|d₄=1|
|8|d₄=1|d₄=1|alle null|

Alle anderen Punktdefizite sind null. Der Einzelträger u liegt im neuen U-Sektor; beide Doppelträger v,w liegen bereits im Inaktivenspann ihrer Punkte. Bei κ₀=7,8 ist J_in genau der Inaktivenhyperplan J_all, weil j=12. Bei κ₀=6 ist J_in ein 11er-Schnitt darin. Für die formal angeordneten neuen Plätze (Farbe, Punkt, Basisnummer) plus r₂ sind die überlebenden rechten Abbildungen in der obigen F₂-Quotientenbasis:
- κ₀=6: (1,2,3,1,2,3) oder (1,2,2,1,2,3);
- κ₀=7: (1,1,1,1);
- κ₀=8: (1,1,1).

Die 26 vollständigen **Quotientenmodelle** stehen in ref/rest-models.jsonl: Schlüssel, formale rechte Dreierworte, tatsächliche projizierte Y und Ω, Klassenvektoren und Rangprüfung, einschließlich Rückzuordnung zu allen ursprünglichen Signaturen. Kein behaupteter 13-spaltiger Brent-Zeuge.

### 6.1 Hebungsprobe und genaue Hängestelle

**Nachgerechnet (zusätzlicher Pilot, kein weiterer Ausschluss).** `lift.py` nimmt je überlebender Quotientenabbildung eine konkrete simultane Belegung und hebt ihren rechten Quotienten in die beiden gespaltenen 13-dimensionalen Bildformen. Bei k=1 ist χ bereits die ganze rechte Abbildung; bei k=2 gibt es daneben eine zweite rechte Linearform. Deren drei konstanten Kovektoren werden bis auf gemeinsamen GL₃-Wechsel normalisiert, auf dem vierdimensionalen moving-/Kernblock werden alle 16 Möglichkeiten zugelassen. Der drei-dimensionalen erzwungenen Trägerspanne wird bei d=3 eine feste Kernkoordinate null gegeben. Die Projektionen der drei Punktträger und der einzelnen ausgewählten aktiven Ω müssen zusammen passen. Alle inaktiven Kandidaten werden gemeinsam mit dem realen zweidimensionalen/ eindimensionalen Schnitt gefiltert, ebenso die reinen Rechte je Farbpunkt mit ihrer formalen Bildslot-Beschränkung. Danach gemeinsame IN/IP/IC-Budgets, Farbhüllenrang 27, volle Kreuzspanne 39. Das liefert noch 352 großzügige Hebebilddaten, davon 40 mit k=1 und 312 mit k=2 (ref/lift-witnesses.jsonl). Es ist kein vollständiger Hebetest, da eine pro Quotientenabbildung ausgewählte tatsächliche Quotientenbelegung und nicht alle Alternativen benutzt werden, und die reinen Unterräume und inaktiven Basisstellen nicht gleichzeitig rekonstruiert werden. Darum wird daraus **keine** Zeile gestrichen.

**Hergeleitet.** Präzise offen ist jetzt die gemeinsame Rekonstruktion im gespaltenen Bild, nicht die Klassifikation weiterer numerischer Profile. Die exakten W_(L,c) müssen in den drei Farben zugleich gewählt werden, mit Rang β=w und direkter Summe B^E. Ihre inaktiven Teile müssen von **denselben** 6, 7 oder 8 inaktiven Ω erzeugt werden. Der gemeinsame Kreuzspann der 16 Ω muss unabhängig modulo E₀ sein, einschließlich der beiden zusätzlichen Ausgabekomponenten außerhalb des rohen Keils. Die vorliegenden Formen lassen noch alle möglichen inaktiven Produkte und zulässigen reinen Rechte einzeln zu; sie verteilen nicht eine tatsächliche gemeinsame Auswahl auf die Punktgruppen. Das ist das fehlende Werkzeug.

**Vermutet (gezielter Folgeangriff).** Statt weitere numerische Filter aufzubauen, lohnt die exakte Hebung eines der 23 Modelle, vorzugsweise κ₀=8: J_in ist fest der Hyperplan, nur die zwei reinen U-Slots bleiben neu, die fehlende Farbe ist vollständig inaktiv abgespannt, und es gibt nur drei aktive Schlüsselwahlen. Die zwei unabhängigen Funktionale aus §2.1 müssten an denselben inaktiven und aktiven Liftprodukten Rang 16 gemeinsam mit dem rohen 14er-Keil liefern. Ein endlicher Unterraumtest für die tatsächlichen reinen Punktgruppen im Hyperplan, mit den beiden fest erzwungenen inaktiven Doppelträgern, wäre ein enger Angriff. Hier nicht weiter ausgeführt.

## 7. Prüfpaket

**Nachgerechnet.** ZIP mit unveränderten Eingaben, Python 3 (Standardbibliothek), Bash und C++17-Programmen sowie vollständigen Referenzregistern. Keine Zufallsfilter, keine externen Solver, keine Repo-Zugriffe während des Laufs. Alle relativen Nachbarimporte funktionieren auch mit gesetztem PYTHONSAFEPATH. `run.sh` benutzt ein temporäres Verzeichnis, kompiliert und vergleicht die Referenzen am Schluss byteweise. Die eigentliche Ausscheidungskette endet mit verify_witnesses.py; die beiden Piloten hyper_pilot.cpp und lift.py rechnen getrennte notwendige Kontrollen, ohne Zeilen auszuschließen.

Voller Vergleichslauf: `PYTHONSAFEPATH=1 ./run.sh`, **59,975 Sekunden** Wandzeit einschließlich C++-Kompilierung, Exitcode 0; alle 18 Referenzausgaben stimmen byteweise. `check.log` enthält den vollständigen Lauf.
