Außerhalb der Stufen, ungeprüft, kein Status.

# m = 15, Profil 15.10, u = 4: gemeinsamer Paarspann und roher Signaturlift

Lesestand: 1798fcb53957312dea4b89baf9160d1bb285990f (main, erster Commit mit dem Auftrag; im Elterncommit 861ef8bb360c591a5372e5166c38aab71878b86e fehlt die Datei). Repo nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| 222 von 228 Eingangsmodellen ausgeschlossen | hergeleitet und nachgerechnet | 15.10, (dΩ,qΩ,u)=(2,2,4), dim K₀=1, Qp; unter den unten genannten Eingängen |
| Sechs Restmodelle, eine innere Symmetrieklasse | nachgerechnet | T=(32,1024,32768), B*=27, σ=0, c=3 |
| Im Rest: D₀=33, S=S_cap=16, gemeinsamer zusätzlicher Fehlerkanal von Dimension höchstens eins | hergeleitet und nachgerechnet | dieselbe Klasse |
| Vollständige Liste von 368293 verschiedenen Punktmasken in der verwendeten Normalisierung | nachgerechnet | Rest nach dem exakten Zielrangtest; nicht als Anzahl aller Isomorphieklassen zu lesen |
| Kein Ausschluss der letzten sechs Modelle aus dem begrenzten gemeinsamen Lift | nachgerechnet | Suchgrenze 1000001 Knoten; kein Schluss aus dem Abbruch |

## 1. Eingänge und Aufgabe

**Übernommen.** Auftrag erkundung/char2-allgemein/auftrag-chatgpt-m15-u-vier.md; chatgpt-m15-theta.md §§5–6; chatgpt-m15-theta-vier.md §§1–4 (Register der 228 Modelle); fable-m15-q-merkmal.md §§1–4 (B, P, P1/P2, Z, Q1–Q3 und rohe χ-Gleichungen); opus-m15-qp-farben.md §§1–2; chatgpt-m15-qp-rest.md und chatgpt-m15-u-drei.md (Notation, Rohmodell und Quotientenwerkzeuge). Die Dateien liegen unter erkundung/char2-allgemein/. Die SHA256-Werte der Eingänge stehen im Prüfer unter ref/repo-sha256.txt. Die anderen Tupel sind nicht Teil dieses Berichts. Die Unterbreitenschranken (IH15) werden gemäß dem Auftrag übernommen, nicht R₂(15).

**Nachgerechnet.** Das Eingangsregister input/models.txt ist bytegleich mit fable-m15-q-merkmal/ref/models.txt. Alle 228 Modelle werden neu geprüft; keine Ausschlusszahl aus dem u=3-Bericht wird auf u=4 übertragen. Die hier benutzten Prosaeingänge sind nicht durch diesen Lauf unabhängig gegengelesen.

**Hergeleitet.** D=4, y=58−u−D=50, B=29−dΩ−qΩ=25, ε-Überschuss 2dΩ−u−dΩ+qΩ=0 und ℓ₀=D−u=0. Es gibt 24 Ω und 25 Graphpaare. Nach Lemma P liegen die beiden Y eines Paares in derselben ε-Faser; ihre Summe ist τ(p²⊗η). P hat Dimension 25, Y Rang 50, E_Y=ε(Y) Dimension 25; die Summenabbildung Σ:E_Y→P ist ein Isomorphismus. Insbesondere

    P = ⊕_v P^(v) = ⊕_p p²⊗N_p,   N_p = ⊕_v N_p^v ⊂ L_p,
    Σ_p dim N_p=25,   ∩_p N_p=0.

Hier sind N_p die ausgewählten Punktteile, nicht notwendigerweise die maximalen reinen Fasern von P.

## 2. Gemeinsames Rohmodell

**Übernommen.** A=F₂³, V*=F₂⁶, X′=T⊥≤A⊗V* mit dim X′=15. L_p={η:p⊗η∈X′}. Das Ziel ist Z=τ(A⊗X′), dim Z=45. ε ist die Auswertung in den drei binären Frequenzen, mit Kern Z im verwendeten Rohraum. E_R=ε(R) hat Rang 29; E_R/E_Y hat Dimension vier. Σ summiert die drei ε-Blöcke. Der maximale reine Raum P*=span{p²⊗L_p} enthält P.

**Übernommen (Fables Rohgleichungen).** Für χ=0 lauten die rechten Koeffizienten b₀=b⊗η, b₁=a⊗η. Für χ=1 sind sie b₀=a⊗p²+b⊗η, b₁=a⊗(η+p¹)+b⊗p⁰, wobei p⁰,p¹,p² hier die drei W-Koeffizienten des jeweiligen Typs bezeichnen (nicht die Fanoquadrate der vorherigen Formel). Der Normalenwert ist N=a×b. Für einen festen χ=1-Typ (a,b) werden alle η∈F₂⁶ getestet; Differenzen der Vertreter sind χ=0. χN erhält man als lineare Projektion auf E_R aus W_G=χN p_G mit nichtverschwindendem p_G: die drei Auswertungen bestimmen die homogene Quadrik.

**Hergeleitet.** Für einen reinen Teilraum B⊂P* ist Ymax(B) die lineare Hülle aller Graphpaarprodukte zu B. Ihre Auswertung ist B³ und ihr Schnitt mit Z ist τ(B), also dim Ymax(B)=4 dim B. Eine feste lineare Sektion λ der drei Auswertungsblöcke kann punktweise auf den Tensoren p²⊗η gewählt werden und erhält die reinen Teilräume; im Prüfer wird dieselbe Sektion in allen Farben verwendet.

### 2.1 Der gemeinsame Preis (R4)

**Hergeleitet.** Sei O₀ ein Oberraum der Ω-Anteile, die zur Z-Dekodierung verwendet werden können, so dass Z⊂Y+O₀. Schreibe W₀=τ⁻¹(Z∩O₀), E₀=ε(O₀), S=Σ(E₀∩P³), D₀=dim(P+W₀). Der Nullraum der Auswertung auf Y+O₀ hat Dimension

    25+dim W₀−dim(Y∩O₀)+dim(E_Y∩E₀) ≤ D₀+dim(E_Y∩E₀).

Die Ungleichung benutzt τ(P∩W₀)⊂Y∩O₀. Also muss

    45 ≤ D₀+dim(E_Y∩E₀),
    r_max = D₀−20 ≥ dim(E_Y mod E₀) ≥ 25−dim S,
    D₀+dim S ≥ 45

gelten. Der letzte Schritt benutzt die Injektivität von Σ auf E_Y. Sei S₀⊃Σ(E₀∩P³). Auf E_Y induziert Σ eine surjektive Abbildung auf P modulo S₀; sie faktorisiert über E_Y modulo E₀ und ihr Kern hat Dimension höchstens D₀−45+dim(P∩S₀). Für jede erzwungene Teilmenge mit Spann C′≤E_Y gilt daher

    0 ≤ dim(C′ mod E₀)−dim(Σ C′ mod S₀) ≤ D₀−45+dim(P∩S₀).

Es ist der gemeinsame Quotient, nicht eine unabhängige Bilanz der Farben.

### 2.2 Signaturen der Ω

**Hergeleitet.** Die Signatur s eines χ=1-Typs ist (χN,ε(o) mod (P*)³). Sie hängt nicht von η ab. Sie verschwindet auf E_Y, daher hat der tatsächliche Signaturspann W Dimension höchstens vier. Der Rang seiner Normalenprojektion ist zwei bzw. drei gemäß Fables Eingang. Für jedes mögliche W wird die gesamte Menge der Typen mit s∈W zugelassen; das ist eine Oberraumrelaxation. O₀(W) entsteht aus allen χ=0-Produkten und den Kombinationen kanonischer χ=1-Vertreter mit Signatursumme null. Die Ω-Anteile jeder Zieldekodierung liegen darin. Sowohl die Zielerreichbarkeit modulo Ymax(P*)+Q_all als auch (R4) mit D_max=dim(P*+W₀) und S₀=Σε(O₀) sind notwendige Bedingungen.

**Nachgerechnet.** upper.py erzeugt sämtliche durch Typensignaturen erzeugten Unterräume von Dimension höchstens vier, prüft die Normalenprojektion und beide Bedingungen. Die erste Stufe lässt 72 Modelle mit 174 Signaturfällen übrig.

| T (Bitkodierung) | dim P* | Eingang | nach upper | nach pure | Rest |
|---|---:|---:|---:|---:|---:|
| 17,640,33824 |26|24|0|0|0|
| 25,9248,32768 |26|24|0|0|0|
| 32,8784,32768 |26|24|24|0|0|
| 585,2048,32912 |26|24|0|0|0|
| 617,2048,32912 |26|24|0|0|0|
| 1137,2048,32912 |26|24|0|0|0|
| 8800,1024,32768 |26|24|12|12|0|
| 8,5152,32768 |27|24|0|0|0|
| 32,1024,32768 |27|6|6|6|6|
| 16,512,32768 |28|24|24|24|0|
| 32,1024,65536 |28|6|6|0|0|
| Summe ||228|72|42|6|

## 3. Exakter Preis der reinen Teilräume

**Hergeleitet.** Etwaige P sind reine Kerne P=ker θ in P*, codim P=dim P*−25. (R4) erzwingt rank θ|S₀ ≤ dim S₀−(45−D_max). Ist dies kleiner als codim P, gibt es ein von null verschiedenes Skalarfunktional f auf P*, das P+S₀ annulliert. Reinheit impliziert P⊂B_f=span{p²⊗η:f(p²⊗η)=0}. Dimension <25 schließt aus; Dimension 25 bestimmt P vollständig; Dimension >25 müsste weiter untersucht werden.

**Nachgerechnet.** pure.py prüft alle f in den entsprechenden Annullatoren. Bei T=(32,8784,32768) fallen sämtliche 96 Signaturfälle der 24 Modelle; bei dim P*=28,c=4 die sechs Modelle. Für dim P*=28,c=3 ergeben pro Modell 2047 f genau 1974 mit dim B_f=24 und 73 verschiedene reine Räume der Dimension 25. Bei T=(8800,1024,32768) fallen 24 Signaturfälle, weitere 18 bleiben. Bei P*=27 ist der D_max=33,S₀=18-Fall nicht mit diesem Filter erfassbar.

**Hergeleitet.** Im verbleibenden B*=26-Fall ist I=∩L_p eindimensional. Für eine reine Hyperebene mit lokalen Einschränkungen f_p gilt die Dimensionsformel m_f−rank(f_p|I)=1, wobei m_f die Zahl nichtverschwindender Einschränkungen ist. Aus der einzigen Punktrelation folgt Σ f_p|I=0; damit m_f≤2. Die Aufzählung aller lokalen Einschränkungen mit kompatiblen Werten auf I erzeugt exakt die reinen Hyperebenen, nicht beliebige Hyperebenen.

**Nachgerechnet.** hyper1.py findet 1345 reine Hyperebenen je verbleibendem Signaturfall: sechs Fälle D_max=30,S₀=15 und zwölf Fälle D_max=31,S₀=15; S_cap=15.

## 4. Vollständiger Lift für B*=26 und B*=28

### 4.1 B*=26

**Nachgerechnet.** cases.py reduziert die 18 Signaturfälle auf drei Vertreter der inneren GL₂-Symmetrie; dabei wird die Gleichheit der vollständig transformierten rohen Produktmengen sowie der erlaubten P geprüft. Alle drei haben Signaturrang vier.

**Hergeleitet.** Ist dieser Rang vier, bleibt im vierdimensionalen Fehlerquotienten keine weitere Richtung übrig. Für die abhängigen χ=1-Typen werden daher zuerst unabhängige Vertreter gewählt; jede abhängige Kombination muss mit ihren drei Auswertungen in E_Y liegen. Die Punktrepräsentationen eines Blocks unterscheiden sich lediglich durch eine gemeinsame I-Verschiebung. Alle solche Verschiebungen werden aufgezählt. Bei der Nullkomponente ist wegen ∩N_p=0 nur die Nullrepräsentation möglich. Die ausgewählten Punkt-/Farbteile müssen direkt sein, insgesamt in einen 25er P passen und (R4) erfüllen. Für die Zieldekodierung wird außerdem der Quotient ψ modulo dem festen Ymax(P*) berücksichtigt: alle χ=0 stehen als Oberraum zur Verfügung, jeder noch nicht gewählte abhängige Vertreter liefert höchstens eine zusätzliche Richtung. Die explizite Rangprüfung mit dieser Obergrenze ist notwendig, auch wenn sie nicht hinreichend ist.

**Nachgerechnet.** lift.cpp durchsucht die drei Vertreter vollständig (keine Suchgrenze erreicht), einschließlich der möglichen gemeinsamen Hyperebenen, tatsächlichen η-Repräsentanten und Farbzuweisungen:

| Fall | Typen | freie Restkapazität | besuchte Knoten | Blätter |
|---|---:|---:|---:|---:|
| 0 |15|1|17430|0|
| 1 |17|1|100308|0|
| 2 |17|0|127160|0|

Damit entfallen die zwölf restlichen Modelle mit B*=26.

### 4.2 B*=28

**Nachgerechnet.** Die 24 Modelle werden über innere GL₂-Symmetrie (wieder mit Vergleich der rohen Mengen) auf vier Vertreter reduziert. Für jeden der 73 möglichen P werden die konstanten GL₃-Karten (168) geprüft, die T und den bewegten Teil festhalten. Das ergibt je Vertreter 13 P-Orbits, also insgesamt 52 zu prüfende feste P.

**Hergeleitet.** Für festes P kann die Signatur zu (χN,ε(o) mod P³) verschärft werden, jetzt auch für χ=0-Produkte. Sie muss Rang höchstens vier haben, da sie auf E_Y verschwindet. Alle Produkte mit einer Signatur im jeweiligen Unterraum bilden einen Oberraum der tatsächlich benutzten Ω. Modulo Ymax(P) (Dimension 100) muss der gesamte Zielrest von Dimension 20 in diesem Spann enthalten sein. Damit braucht man keine Faktorenliste des eigentlichen 74ers zu erzeugen.

**Nachgerechnet.** fixedsig.cpp prüft 6079688 Signaturunterräume über die 52 P-Vertreter; keiner enthält den Zielrest. Die 24 Modelle mit B*=28,c=3 entfallen.

## 5. B*=27: der letzte Symmetrietyp

**Nachgerechnet.** Sechs Modelle verbleiben, sämtlich T=(32,1024,32768), σ=0,c=3, normaler Rang drei. Die fi-Kodierungen samt Familien sind (30;2,3,6), (41;2,6,3), (54;3,2,6), (65;3,6,2), (125;6,2,3), (129;6,3,2). Die sechs liegen in einem inneren Symmetrietyp (Vertreter fi=125). Es gibt 17 χ=1-Typen und einen Signaturspann vom Rang drei. Der zusätzliche Fehlerkanal hat also Dimension höchstens eins. Im Oberraum gilt D_max=33, rank E₀=68, dim W₀=27, dim S₀=18.

### 5.1 Alle reinen 25er in diesem Typ

**Hergeleitet.** P ist jetzt reiner Kodimensions-zwei-Raum in P*. Der gemeinsame konstante Raum I hat Dimension drei; die zusätzlichen lokalen Dimensionen sind (2,2,1,2,1,1,0) an den sieben Punkten. Bezeichne die lokalen Ränge von θ mit r_p und m_f=Σ r_p. Reinheit gibt rank(θ_p|I)_p=m_f−2, insbesondere m_f≤5. Die beiden koordinatenweisen Relationen der lokalen Bildbasisvektoren spannen genau den Relationsraum der m_f lokalen Funktionale auf I. Der Quotient F₂^m_f durch diese zwei Relationen muss injektiv in I* liegen. Bis GL₃ auf I darf diese Einbettung normalisiert werden. Für r_p=1 werden alle drei Bildrichtungen gewählt, für r_p=2 eine feste Bildbasis; alle restlichen lokalen Werte werden aufgezählt und ihr Rang überprüft. Dies deckt jede reine Kodimension-zwei-Möglichkeit bis zur genannten Normalisierung ab; Mehrfachdarstellungen sind zulässig.

**Nachgerechnet.** Die Anzahl normalisierter geordneter Formenpaare ist 1205670. Eine unabhängige Zählung benutzt die Verlustdimension λ der Einschränkung auf I: bei e lokalen Zusatzkoordinaten ist die Zahl der Vollrangerweiterungen
    (Π_{j=0}^{λ−1}(2^e−2^j)) · 2^{(r_p−λ)e}.
Die Ränge werden sodann mit
    D₀=D_max−2+rank(θ|P*∩W₀),
    S=dim S₀−rank(θ³|E₀)+rank(θ³|ker(Σ|E₀)),
    S_cap=dim S₀−rank(θ|S₀)
berechnet. Ergebnis: 54 Formenpaare mit (D₀,S,S_cap)=(32,16,16) und 1205616 mit (33,16,16).

### 5.2 Ein exakter stärkerer Zielrangtest

**Hergeleitet.** Verwende die feste Sektion λ aus §2. Für o∈O₀, e=ε(o), schreibe o−λ(e)=τ(w), und w=w_⊥+w_P bezüglich eines festen Komplements von P* in A⊗X′ (Dimension 18). Die Abbildung

    o ↦ (w_⊥, θ(w_P), θ³e)

hat genau O₀∩Ymax(P) als Kern. Der erreichbare Zielrang im Quotienten ist folglich der Rang aller drei Koordinatengruppen minus rank(θ³e); er muss 20 sein. Dies ist ein exakter Test auf Zielerreichbarkeit im Oberraum, kein Beweis der gemeinsamen Liftbarkeit. Die 18 festen Zeilen werden vorberechnet, nur acht dynamische Zeilen hängen von θ ab.

**Nachgerechnet.** p27target.cpp liefert:

| D₀ | S | S_cap | erreichbarer Zielrang | geordnete Formenpaare |
|---:|---:|---:|---:|---:|
|32|16|16|20|54|
|33|16|16|18|15888|
|33|16|16|19|260172|
|33|16|16|20|929556|

276060 Formenpaare fallen. Eine unabhängige unmittelbare Rechnung im Rohraum bestätigt je ein Beispiel der vier Tabellenzeilen. Die 54 Paare der D₀=32-Zeile ergeben neun verschiedene Punktmasken. tightprep.py und fixedsig.cpp prüfen diese neun über die verschärften Signaturen aus §4.2 vollständig; kein Zielrang 20 ist erreichbar. Die noch möglichen D₀=33-Paare ergeben 368293 verschiedene Punktmasken in der gewählten Normalisierung; sie stehen vollständig in ref/p27-remaining.txt (sieben 64-Bit-Masken der reinen Fasern). Dies sind keine Faktorliste und keine Zahl verschiedener Isomorphietypen.

**Nachgerechnet.** Als zusätzliche Relaxation wird P25 zu einem reinen P26 erweitert. 2358 normalisierte skalare Formen, davon 2207 mit Zielerreichbarkeit bei Signaturrang höchstens vier; zusammen 471768 Signaturunterräume mit Zielerreichbarkeit. Die vollständige Kopplung dieser Auswertung mit den 368293 P25-Masken wurde nicht aufgezählt. Daraus wird kein weiterer Ausschluss abgeleitet.

### 5.3 Gemeinsamer roher Lift: genau ab hier unvollständig

**Hergeleitet.** Anders als in §4.1 sind drei Basissignaturen und eine mögliche zusätzliche Quotientenrichtung vorhanden. Beim ersten abhängigen Vertreter darf eine neue Auswertung auftreten, die nicht in E_Y liegt. Danach müssen alle abhängigen Kombinationen entweder selbst oder nach Addition genau dieser Referenz in E_Y liegen. Die Referenz muss als derselbe rohe Vertreter in sämtlichen Farben geführt werden. Für erzwungene E_Y-Kombinationen kann der Zielrang ψ modulo P* höchstens um dim P*−25=2 durch abhängige Repräsentanten verloren gehen; einschließlich der freien Referenz höchstens um drei. Ein bereits abhängiger Rohvertreter kann nicht als neue Referenz gelten.

**Hergeleitet.** Zusätzlich werden rechte Schnitte benutzt. Für U≤V*, X_U=X′∩(A⊗U), j=dim X_U, hat der Zielkern des Schnitts Dimension 3j. Über (IH15) und die 74er-Länge ist sein Auswertungsschnitt begrenzt durch 74−R₂(15−j)−3j; bei j≤12 ist dies ≤2j−1, bei j=13 höchstens 24, bei j=14 höchstens 26. Bereits festgelegte Farb-Punktteile in U sowie dort unterstützte ausgewählte Ω liefern eine notwendige Schranke; der Rang der Basissignaturen solcher Ω addiert sich zur E_Y-Dimension. Die rohe Produktzahl 2 dim(P_cut)+#Ω_cut darf die Schnittkapazität nicht überschreiten. Dies verwendet ausdrücklich die Unterbreitenschranken aus (IH15).

**Nachgerechnet.** lift27cut.cpp prüft 58 nichttriviale reine Schnitte sowie 15 weitere echte Räume, welche den bewegten Spann enthalten (aus insgesamt 2825 Label-Unterräumen). Der auf 1000000 Suchknoten begrenzte Lauf bricht bei 1000001 ab: 27652549 Direktheits-Fehlversuche, 1884215 Budget-Fehlversuche, 289954 Rang-Fehlversuche, 369230 Schnitt-Fehlversuche; maximale Tiefe 16. Kein vollständiges Blatt erreicht, aber auch kein Ausschluss des Typs. Der Abbruch ist als LIMIT in der Referenzausgabe und in allen sechs Restzeilen gespeichert. Die letzte Hängestelle ist die gleichzeitige Wahl von P, dem einen gemeinsamen Zusatzkanal und den von ihm abhängigen tatsächlichen Ω-Repräsentanten, nicht eine weitere isolierte Farbbilanz.

**Vermutet (nächster Schritt, nicht benutzt).** Bei festem P sollte die verfeinerte Signatur im bewegten Typ durch höchstens neun Bits beschrieben werden können: drei Basissignaturbits und sechs Kodimensionsbits der drei Auswertungsblöcke. Der verbleibende Rang-vier-Test kann dann den gemeinsamen Zusatzkanal direkt in dieser kleinen Signatur statt im 216-Bit-Rohraum auswählen; die Zielprojektion über die feste Sektion bleibt separat exakt. Dies wäre eine Möglichkeit, die noch ausstehende Kreuzung der beiden Register aus §5.2 praktisch durchzuführen.

## 6. Reproduzierbarkeit und Gegenproben

**Nachgerechnet.** ZIP enthält input/, src/, check/, ref/ und POSIX-run.sh. Aufruf: sh run.sh. Vollständiger Lauf mit gesetztem PYTHONSAFEPATH=1 aus /tmp, zwei CPU-Kerne, ungefähr 166 Sekunden, Rückgabecode 0. Verglichen werden SHA256-Referenzen der erzeugten Register und Ausgaben; die großen Zwischenregister werden bei jedem Lauf neu erstellt. ref/full-run.txt enthält den tatsächlichen Gesamtlauf. Der begrenzte Lauf für die letzte Klasse ist ausdrücklich nicht als erschöpfender Lauf zu lesen.

Unabhängige Kontrollen:
- rawkernel.cpp und independent.py vergleichen die aus den Rohgleichungen gebildeten Produkte für alle 228 Modelle: (χ0,χ1)=(174,120) in 168, (294,96) in 24, (438,208) in 6 und (726,144) in 30 Modellen.
- Signaturunterräume einmal durch explizite Mengen (Python) statt Zeilenbasen (C++), zwei Stichproben mit 118922 bzw. 7803 Unterräumen; jeweils kein Zieltreffer.
- Unabhängige Zählformel ergibt 1205670 Formenpaare; vier unmittelbare Zielrangkontrollen stimmen überein.

Zwei gezielt falsche Eingangstests:
1. Wird im ersten Filter Signaturrang fünf statt vier erlaubt, erscheint bei T=(585,2048,32912), fi=125 ein zusätzlicher überlebender Fall (Rang 5,D₀=30,S=16); der Test erkennt diese Lockerung mit Code 7.
2. Wird beim festen Signaturlift die Rangbegrenzung weggelassen, enthält bereits der erste enge D₀=32-Fall den Zielrest (Gruppenspann 29); der Test erkennt die Lockerung mit Code 7.

run.sh erwartet gerade beide Codes 7 an diesen absichtlich falschen Varianten und beendet danach den positiven Gesamtlauf mit Code 0.

## 7. Rest und Abbruch

**Nachgerechnet.** ref/rest.jsonl listet die sechs verbleibenden Modelle vollständig (einschließlich aller Zahlen aus §5). Keine weitere Breite, kein anderes Profil und keine Faktorliste. 222/228 Einträge werden unter den übernommenen Eingängen ausgeschlossen. Die letzten sechs stellen einen einzigen Symmetrietyp dar, dessen D₀=32-Zweig ebenfalls entfällt. Der D₀=33-Zweig mit S=16 und 368293 Punktmasken ist nach der Suchgrenze weiterhin offen. Kein Lean-Lauf. Repository unverändert.

