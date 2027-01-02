Außerhalb der Stufen, ungeprüft, kein Status.

# astra-gegenbeispiel-fuenfzehn · Ein Register aktiver Produkte für 15.3

| Ergebnis | Reichweite | Art |
|---|---|---|
| 14 Zeilen für θ ≥ 2 vor der Keilunterscheidung | 15.3, einschließlich π′ = 1,3,4 | Ü/H/N §1 |
| Keine höheren Punktrelationen. Bei κ₀ = 12 keine Inaktivrelation. | 15.3, π′ = θ = 2 mit einer skalaren Karte von Normalenrang zwei oder mehr, alle u | H/N §§2–5 |
| [132 Restzeilen](astra-gegenbeispiel-fuenfzehn/rest.txt) bei m = 15, davon genau eine bei u = 2 | derselbe Zweig mit generischer Auswertung, κ₀ ∈ {10,11,12} | H/N §§6–7 |
| Bei κ₀ = m−3 ohne Inaktivrelation und u ≤ 1 bleiben für m = 12,13,14 jeweils 0,6,27 Zeilen | dieselben Strukturannahmen, für die letzte Kürzung muss die Karte aus der Auswertung kommen | H/N §§6–7 |
| Vor dem Hebungstest sechs Fenster ohne n = 5, zwölf Geradentypen für fünf Paare aus Fenster und Transporterdimension | feste Außenteile der beiden Pilotschnitte unter IH₁₅ | H/N §9 |
| Auch 0.1 ohne n = 5, maximaler Schiefrang 12 von 15 | unter denselben Annahmen, n = 5 nur noch in 2.7 und 2.9 offen | H/N §10 |
| Der Rangentscheid 74 oder 75 bleibt offen. Kein binäres Verfahren gefunden. | Insbesondere bleiben die anderen Zeilen der Karte, die Paletten und der Zweig mit fünf generischen Funktionalen | Ü/H §8 |

[Ü] Stand von main `1b40159`. [H] hergeleitet, [N] nachgerechnet, [Ü] übernommen, [V] vermutet. Die Marke gilt für den Absatz samt abgesetzter Rechnung oder Tabelle. AK = [astra-lean-kuerzung](astra-lean-kuerzung.md), mit [Gegenlesung](opus-gegenlesung-astra-lean-kuerzung.md) #2260. SV = [astra-summenkern-vierzehn](astra-summenkern-vierzehn.md) #2267, **noch ohne Gegenlesung**. Ich verwende insbesondere die Maskenwahl, den Pivottest und die Überlegungen zum Summenkern aus SV. Die neue Rechnung ist keine unabhängige Gegenlesung davon. LB = [Lagebild](../lage-fuenfundsiebzig.md) #2265. Kurznamen weiterer Berichte beziehen sich auf `erkundung/char2-allgemein/`.

## 1. Was bei Breite 15 auseinanderzuhalten ist

[Ü] Wähle wie in AK §1 die kleinste Breite mit Rang unter 5m. Für die Anwendung bei 15 ist das ein Schluss unter IH₁₅. Die Fälle darunter bleiben eigene Schritte der Induktion. Benutzt werden Länge 5m−1, die Schnittgrenze f(j) ≤ 2j−1−[m−j ∈ {1,2}] für 0 < j < m und die Profilreduktion aus LB §§1,3 samt ihren dort vermerkten Vorbehalten. Im Profil 15.3 gilt g = 0. Die Formeln für die Paarbasis und die lokalen Y-Pakete entnehme ich [x.3 IV §1](../char2-allgemein/chatgpt-f2-x-drei-vier.md), #2199. Die 18 lokalen Tupel kommen aus der [Architektur](../char2-allgemein/chatgpt-f2-architektur/architecture.json), Abgleich bei 15 in `opus-m15-f2-lage.md` §2. Für u = 0 gibt es (k_H,L) = (12,23),(12,24), bei u > 0 und (dΩ,q) = (1,1) zusätzlich (11,21).

[H] Setze π = π′, a_c = Zahl der Y mit Nullfarbe c, k_c = dim K_c für die Kerne der drei Projektionen aus D. Für die Karte genügen

    π ≤ 3+2q−u−dΩ,   π ≥ u,   t = π−1−q ≥ 0,
    Σa_c = 2π−u−dΩ−q,    t ≤ a_c ≤ k_c,
    θ = 2π−Σk_c ≥ 2,    dim D_Y = π−u.

[H] In einer Nullfarbe sind die Y-Labels unabhängig. Bei dim D_Y = 1 ist höchstens ein Y möglich, da seine Klasse die Nullfarbe festlegt. Ein Paket in dim D_Y = 2 verbraucht alle drei möglichen Labels. Zwei Pakete brauchen vier Dimensionen nach [D3 §2](3213-fanokern/chatgpt-13-3-pi-drei.md), das Argument dort benutzt nur die Nullfarben. Zum Test der Ungleichungen kann man a und k jeweils sortieren, da komponentenweise Dominanz beim Sortieren erhalten bleibt.

[N] `tree.py` liefert die folgende Karte. Jede Alternative für k ist eine eigene Zeile. Dies sind notwendige Parameter, ohne Behauptung ihrer Realisierbarkeit.

| π | (u,dΩ,q) | θ | k sortiert | nächster Fall |
|---|---|---|---|---|
| 1 | 110 | 2 | 000 | eine Klasse, kein Y, 18 Ω |
| 2 | 011,111,211 | 2 | 002 oder 011 | §§2–7 bei der dortigen Karte, sonst Keilnull oder nur gemeinsame Normale je skalarem Bild |
| 2 | 111,211 | 3 | 001 | genau ein lokaler Kern der Dimension eins |
| 2 | 211 | 4 | 000 | drei injektive Projektionen |
| 3 | 011,111 | 2 | 112 | ein Paket, eine Farbe mit zweidimensionalem Kern |
| 3 | 111 | 3 | 111 | ein Paket, drei Kerngeraden |
| 4 | 011 | 2 | 222 | zwei Pakete |

[H] In der zweiten Zeile heißen die beiden Kernformen im Programm 400 und 120 bis auf Umbenennung. Bei 011 als Dimensionsfolge könnten die beiden Geraden zunächst gleich sein. Dann faktorisieren wegen der Summenregel alle drei Keile durch dieselbe eindimensionale Quelle, und der dritte Keil ist die Summe der beiden ersten. **Für die Reduktion auf verschiedene Kerne braucht es noch ein Argument.** Bei gleichem Kern kann dessen Label an keinem Produkt vorkommen, da es höchstens eine sichtbare Farbe hätte. Die zwei übrigen Labels müssen beide vorkommen. Für beide wirken dieselben drei Formen. Sind zwei verschieden und nicht null, so sind alle drei nicht null. Das schließt jedes Y aus. Für u = 2 bleibt dieser Fall daher zunächst separat.

[H] Auch dieser Sonderfall fällt bei 15. Nach Koordinatenwechsel sind die drei Formen 1,2,3 in Bitnotation. Es passen nur die Rahmen 213,257,617,653 (erste zwei Punkte in den jeweiligen Kernen der Formen, Summe im dritten). Zweimal derselbe Rahmen ergäbe durch Addition ein Produkt mit dem verbotenen Label oder eine Abhängigkeit modulo den Paaren. Es bleiben höchstens vier aktive Ω, also n ≤ 2 in der folgenden Notation. Dann erzwingt §3 mindestens zwei Punktrelationen und Σd_c ≥ 4, während (2) unten 3Σd_c ≤ 3n gibt.

## 2. Die Rechnung mit dem Rang der Ausgabespalten

[Ü] Nun π = θ = 2, (dΩ,q) = (1,1). Annahmen wie AK §3 und SV §1, bei 15 aus der Paarbasis und dem Keilmodell, siehe [H6 §1](../char2-allgemein/chatgpt-14-3-h6.md), [ONB §§2–3](../char2-allgemein/opus-14-3-h6-nichtbinaer.md) für die Fassung bei 14 und [Satz K, KW](claude/opus-satz-k-d-allgemein.md) für die allgemeine Fassung. Es muss eine binäre skalare Komponente oder Linearkombination der gewichteten Keile mit zwei verschiedenen Nichtnullwerten geben. Das ist eine Fallbedingung. Die Summe der drei Formen ist pro Label null, jede verschwindet auf dem jeweiligen linken Punkt und auf K_c im Labelargument. Eine solche Karte reicht, weitere Komponenten dürfen existieren.

[H] A = F₂³, X = F₂ᵐ. Schreibe n ausschließlich für die Zahl der zusätzlichen aktiven Ω. Wir haben β = 2m−3 reine Dimensionen, 2−u aktive Y, m+3+u Stellen Ω, davon κ = κ₀ = m+3−n inaktiv. Die beiden ersten Stellen sind Referenzen mit Labels 1,2, darunter alle aktiven Y. Die Rahmen haben linke Werte P = (p,q,p+q) und rechte (x,y,x+y). In Farbe c ist der Punkttensor modulo B_c gleich der Labelsumme der beiden Referenztensoren (L). Die Räume B_c spannen direkt in A⊗X, mit Dimensionen β_c. Wir schreiben W_c für ihren Rechtsspann, d_c = β_c−dim W_c. Der gesamte Rechtsspann ist X wegen β > f(m−1).

[H] Nach AK §3 bildet jedes der sechs Farbkreuze aus linkem Wert einer anderen Farbe und rechtem Wert der Farbe c nach Abzug der Labelsumme auf den κ+n Stellen eine Basis modulo der reinen Summe. Denn nach Korrektur verschwinden die Pfade durch Abzug von Paaren, und auf Pfad null lesen alle sechs Kreuze die Ausgabe. Die Zahl der Klassen ist 3m−β = m+3. Die Inaktiven kommen in jedem Kreuz aus A⊗W_c.

[H] Neu ist, die n übrigen Kreuze modulo W_c gemeinsam abzurechnen. Für jede Bitkoordinate, die W_c tötet, sind a,b die beiden Referenzpunkte multipliziert mit den jeweiligen Bits. Setze h = (0,a,b,a+b). Dann h(K_c) = 0 und an jeder weiteren Stelle i gilt h(l_i) ∈ {0,P_ic}. Dies bestimmt ihr Bit eindeutig. Für jede erlaubte Wahl bilde die drei Bitzeilen der korrigierten Kreuzwerte (linke Farbe c+1 zyklisch). Bei einem Y-Nullpunkt bleibt zusätzlich sein Referenzbit frei, wofür wir die ganze entsprechende Labelzeile zulassen. Der gemeinsame Zeilenrang sei G_c. Jede tatsächliche Koordinate trägt nur solche Zeilen bei. Der Teil in A⊗W_c hat modulo B_c höchstens 3(β_c−d_c)−β_c Dimensionen. Folglich

    m+3 ≤ 2β_c−3d_c+G_c,   G_c ≤ min(n,3δ_c+j_c),              (2)

mit j_c Nullpunkten der Y. Für die zweite Schranke betrachte die lineare Menge der erlaubten (a,b), bestimmt durch die Werte auf einer Basis von D/K_c mit jeweils höchstens einem Bit je gewähltem Vertreter. Die Kreuzzeilen sind linear in diesen Bits. Bei 15 ergibt die Summe 3Σd_c ≤ ΣG_c ≤ 14.

[H/N] `masks.py` benutzt für u = 0,1 die 8 bzw. 15 Vertreter aus AK und für u = 2 die 96 Referenzwahlen aus SV §5. Die Masken hängen nicht von m ab. Zwei unabhängige Formen werden bei u = 2 auf 1,2 gebracht. Wenn beide verschiedenen Kernlabels vorkommen, wähle sie als Referenzen, andernfalls das vorkommende und das überall sichtbare. Bei vollem Kern in einer Farbe genügt jede Labelbasis aus vorhandenen Produkten. `scan.cpp` probiert jede Teilmenge des jeweiligen Pools mit maximal zwei aktiven Labels pro Rahmen (K6). Bei d_c = 0 gilt der Blocktest aus SV §1. Für feste a,b ist an jeder Stelle der Fehler entweder h(l) oder h(l)+P. Die Bitmaske `ok` schneidet die möglichen Gruppenpunkte r mit Fehler in ⟨r⟩ über alle Stellen und Kernbedingungen. Bit null ist der transversale Fall. Fehlt für ein sichtbares Label eine Koordinate mit h(l) außerhalb ⟨r⟩, setzen wir d_c ≥ 1.

## 3. Ein Punktpreis ohne Schranke für den Auswertungskern

[H] Benutze in jeder Farbe die gesättigten Gruppen W_P = {x : P⊗x ∈ B_c}. Sei ρ_c die Dimension der Relationen unter diesen Gruppen beim Einsetzen der Punkttensoren, ρ = Σρ_c. Ich leite den benötigten Preis direkt her, weil bei 15 die Voraussetzung k ≤ 4 aus OBU Lemma B nicht automatisch verfügbar ist.

[H] Wähle aus Gruppenbasen eine Basis von B_c und dazu s weitere ihrer Elemente, s ≤ ρ_c. Der äußere Raum dieser Auswahl hat Dimension β_c+s, der Rechtskern der Summenabbildung Dimension d_c+s. Der Raum R der Punktrelationen hat Dimension s. Für v ∈ R sind seine sieben Komponenten v_P in X von der Form b+JP. Denn die vier skalaren Funktionen 1 und die drei Koordinaten sind orthogonal zu den drei Punktzeilen und bilden deren ganzen Orthogonalraum. Bei v ≠ 0 ist J injektiv. Sonst hätten die Paare in Richtung eines Kernvektors gleiche Werte, die für verschiedene Punkte wegen f(1) ≤ 1 nur null sein können. Dann bliebe höchstens ein Nichtnullwert, unmöglich. Somit hat jedes Nichtnullwort höchstens eine Nullstelle.

[H] Bilde A*⊗R in den Rechtskern ab durch f⊗v ↦ (f(P)v_P)_P. Bei s ≤ 2 ist diese Abbildung injektiv. Ein Tensor als Abbildung A → R vom Rang eins würde ein Wort an vier Punkten zum Verschwinden bringen, einer vom Rang zwei jedes der drei Bildwörter an je zwei Punkten. Bei s = 3 hat der Kern höchstens Dimension eins. Zwei verschiedene nichttriviale Kernelemente wären Isomorphismen A → R. Das Urbild jedes Nichtnullworts müsste bei beiden seine einzige Nullstelle sein. Also wären sie gleich. Es folgt

    ρ_c ≥ 1 ⇒ d_c ≥ 2,    ρ_c ≥ 2 ⇒ d_c ≥ 4,    ρ_c ≥ 3 ⇒ d_c ≥ 5.

[H] Somit ρ ≤ 2 bei 15. Im äußeren gesättigten Gruppenraum hat der Summenkern Dimension 12+ρ. Die κ Inaktivtripel haben mindestens 6−n−ρ Relationen. Mit Satz D (Mindestgewicht neun, sechs Geraden wie in AK) und Griesmer bei Längen 9,14,17,19 für eine bis vier Dimensionen folgt die Mindestzahl in `scan.cpp`. Die Verteilung auf die Farben wird mit dem Blocktest durch Maximum kombiniert. Bei m < 15 wird nur n = 6, ρ = 0, u ≤ 1 untersucht.

[N] Nach (2) bleiben für ρ > 0 bei m = 15 nur u = 0 und je eine betroffene Farbe mit β_c = 12 und d_c = 2. Die Zahl der Paare aus Auswahl und betroffener Farbe ist 40,13,2 bei n = 4,5,6. Der Test in `register.relations` lässt zunächst nur den Mindestpreis zwei in der untersuchten Farbe einfließen. Schon drei würden das Budget überschreiten.

[H] Die eine Punktrelation v hat drei unabhängige Kontraktionen im Rechtskern des gesamten Gruppenraums dieser Farbe. Dieser hat Dimension d_c+ρ_c = 3. Wähle in jeder getroffenen Gruppe v_P als Basisvektor. Die übrigen Gruppenkoordinaten sind rechts frei neben dem Block der v_P. Dort gibt es bis auf Wahl der rechten Basis nur v_P = P+t mit t = 0,…,7 oder t = 8 für einen unabhängigen vierten Vektor. Außerhalb des Blocks gilt der direkte Sichtbarkeitstest. Jedes darin verfehlte Label muss folglich im Block sichtbar sein.

[N/H] Im Block werden für jeden Referenzpunkt alle einfachen Tensoren modulo dem Spann der P⊗v_P gebildet und die beiden Klassen in allen möglichen Paarungen getestet. Auch bei Weglassen der Kerngleichungen kann nur t = 0 alle fehlenden Labels sichtbar machen. Bei t = 0 haben die sieben P⊗P Rang sechs auf drei rechten Dimensionen, gegen f(3) ≤ 5. Damit entfällt ρ > 0.

## 4. Welche Inaktivrelationen bleiben können

[Ü/H] Jetzt ρ = 0. Die Inaktivtripel liegen im Summenkern J der Dimension m−3. Wie in SV §2 bezeichne s die fehlenden Gruppendimensionen, j den beobachteten Rechtsrang, I den Spann der Tripel. Wenn I = J, folgt j = m−s und s ≤ 1 durch die Schnittgrenze. Ein einzelner Slot ist bei n ≥ 4 unmöglich. Der größte Wert aus `slot` über alle 119 Masken ist drei [N]. Bei 15 kommen nach dem Scan nur n = 4,…,8 vor.

[H] Bei n = 4 hat der Code auf 14 Inaktiven genau zwei Dimensionen, I = J und s = 0. Es gibt 42−27 = 15 lokale Codedimensionen. Jedes der drei Nichtnullwörter trifft mindestens zehn Gruppen. Dafür genügt AK §4 nach Zusammenfassung gleicher Rahmen im jeweiligen Wort. Ein Wort trifft bei dieser Zusammenfassung dieselben Gruppen, und die Gewichtssumme ist höchstens 28, also hat jedes Gewicht höchstens zehn. In jeder Gruppe kostet eine Einschränkung vom Rang eins eine lokale Dimension und trifft zwei Wörter, eine vom Rang zwei zwei Dimensionen und trifft drei. Da 30 Treffer nötig sind, hätten alle benutzten Gruppen Rang eins. Dann zerfallen die Stellen nach den drei nichttrivialen Spaltentypen des Codes. Jede getroffene Gruppe sieht nur einen Typ. Folglich summiert sich jeder Typ für sich gruppenweise zu null. Alle drei Typen kommen vor, da sonst zwei disjunkte Wörter Gewicht mindestens neun hätten. Das ergäbe drei unabhängige Relationen.

[Ü/H/N] Bei n = 5 ist κ = 13, I = J, s = 0. Für u ≤ 1 benutze AK §7 mit der Präzisierung aus #2260. Für u = 2 gilt bei allen 972 Auswahlen f = h = 0 im Zeilentest von AK §5. Jeder Zusatz außerhalb des einfachen Trägers mit höchstens einer bindenden Wortfarbe gäbe eine freie Zeile. Beim Neuner mit zwei bindenden Wörtern müssten daher alle vier Zusätze beide treffen, in verschiedenen Farben. Sie hätten denselben Rahmen, und Summenlesen an zwei Stellen liefert wieder freie Zeilen. Beim Rest γ = 11 gibt es höchstens ein zusätzliches Wort und mindestens einen Zusatz. Damit entfällt auch n = 5.

## 5. κ = 12 mit einer Relation bei 15

[H] Zwei Relationen sind unmöglich. Bei einer Relation ist dim I = 11, also j ≤ 16−s und 27−s ≤ f(j) für j < 15. Daher s ≤ 4. Die 9+s lokalen Dimensionen müssen den einfachen Träger aufnehmen, also s ≥ 1. Wegen des Einzelslottests muss die zusätzliche Richtung in J/I alle Slots treffen. Sonst wäre ein Slot allein auslesbar. Zwei Slots in derselben Gruppe ließen sich durch Basiswechsel trennen. Damit j = 16−s und jedes Paar ist allein auslesbar.

[H] Für s = 1 gibt es genau den Neuner mit drei Zusätzen und kein weiteres lokales Wort. Insbesondere β_c ≤ 12−3+1 = 10. Für jeden Zusatz sind vor der zusätzlichen Gleichung beide formalen Koordinaten frei. Selbst wenn man den Slot auf null setzt, bleibt mindestens eine Linearkombination auslesbar. Sie tötet einen der drei Endpunkte. Mit der Rahmennormalen gepaart ergeben sich drei unabhängige Formen, die auf allen reinen und inaktiven Kreuzspalten verschwinden. Deren Einschränkungen auf die sechs korrigierten Spalten müssen unabhängig bleiben. `linked_rank` lässt unabhängig von Rechtsdirektheit alle Bitwörter zu, deren Fehler in jeder Farbe auf der Geraden des ausgelesenen Punktes liegen, bei getötetem Endpunkt mit Fehler null. Diese Bedingung folgt direkt durch Anwendung des Funktionals auf (L). [N] Bei den Auswahlen mit Untergrenzen ≤ 10 in allen Farben ist der gemeinsame Rang kleiner als drei.

[H/N] Bei s ≥ 2 benutzt `slots.py` pro Paar die vier Referenzbits und alle passenden rechten Bits **nur der ausgewählten Schlüssel**. Paare dürfen verschiedene Belegungen haben. Die korrigierten Kreuzwerte zusammen mit den zwei reinen Punkten müssen A erzeugen. Das ergibt 380 Paare, 78 Dreiermengen, keine Vierermenge. Erst jetzt wird γ ≤ 9+s ≤ 12 benutzt. Wie in SV §2 sind die Gruppen in G/I je Farbe rechts direkt. Das Argument bei γ = 10 mit zwei zusätzlichen Wörtern gilt auch bei drei Zusätzen. Auf dem Neuner allein wäre jede weitere Dimension gegen die Schnittgrenze. Zwei gleich eingeschränkte Wörter verschiedener Farben ließen sich auf Neuner plus eine Stelle konzentrieren, mit 18 reinen Dimensionen auf höchstens neun rechten. Demnach bleibt im Schnitt zweier Farbcodes nur das ursprüngliche Wort.

[Ü/H/N] In X kann also höchstens eine Farbe Lücke eins haben, dann enthält sie alle Slots. Für eine Farbe, die den direkten Blocktest verfehlt, benutzt `local.possible` aus SV §4 sämtliche möglichen Punktsupersets der Slots. Nach Entfernung eines Pivotpunktes muss jedes Fehlerwort auf allen übrigen beteiligten Gruppen dasselbe Pivotbit je Eintrag haben. Für jedes sichtbare Label darf sogar ein anderes Wort dienen. Es bleiben zwei Lagen, gleich bis auf Vertauschung der letzten Farben. In der Schreibweise Label, dann drei Punkte sind dies

    K = (4,0,0), Slots (1,4) und (2,4) bei Farbzählung ab null
    1:011  2:022  1:145  1:541  2:246  2:642  3:347  3:743.

[N/H] Hier ist der Rang mit getötetem Endpunkt null. Weil die Slots in verschiedenen Farben liegen, sind die Gruppen jeder Farbe rechts direkt. Bei γ = 11 gibt es kein weiteres lokales Wort, also kann kein Zusatz vorkommen. Für die 21 Bilder des Zwölfers wird der universelle Raum aus AK §5 auf acht Spalten angewandt, mit den beiden Slotpunkten in den Gruppenlisten. Dazu dient pro Gruppe eine Basis der zulässigen Bitwörter modulo den gemeinsamen Nullfehlerwörtern. Diese gemeinsamen Wörter werden je Farbe einmal hinzugenommen. Jeder Zeile entspricht ein formaler rechter Erzeuger. Quotientiert wird nach den acht rechten Summen und im Tensorraum nach den reinen Gruppentensoren. Jede tatsächliche Belegung ist ein Bild davon. 18 Bilder verlieren Sichtbarkeit, zweimal bleibt Rang drei, einmal vier, gebraucht wird sechs.

[H] Bei γ = 10 bleiben der Neuner, drei Zusätze und ein weiteres Gruppenwort. Jeder Zusatz muss darin vorkommen, da sonst eine der zwei freien Auslesungen auch die zusätzliche Gleichung tötet. Zwei gleiche Rahmen gäben durch Summenlesen dieselbe Möglichkeit. In beiden Fällen widerspricht die verbleibende Form dem Rang null. Die drei Rahmen sind also verschieden mit einem gemeinsamen Farbpunkt.

[H] Quotientiere nach dem Rechtsspann des Neuners. Sein Rang ist neun. Die zehn lokalen Wörter mit einer Abhängigkeit lassen höchstens neun Dimensionen, die 17 reinen Tensoren erfordern mindestens neun. Im sechsdimensionalen Quotienten haben die drei Zusätze nun als gemeinsame Farbwerte die rechten Koordinaten 1,2,3 in Bitnotation, in der zyklisch nächsten Farbe 4,8,16 und in der letzten die jeweiligen Summen. Denn es gibt nur die eine neue Wortgleichung, und die Slots tragen zusammen genau eine weitere Dimension bei. Die beiden Slotrechten sind 32 und 32+w für ein beliebiges 0 ≤ w < 32.

[N/H] `extras.py` prüft alle 3·7·20·32 Kombinationen. Die homogenen Gleichungen sind (L) auf den sechs Nichtreferenzen modulo dem projizierten reinen Spann je Farbe. Der volle Labelkern in Farbe null hat schon Nullreferenzpunkte. Beim Eliminieren der 8·2·6 Eingabebits werden die sechs korrigierten Kreuzbilder mitgeführt. Die bei abhängigen Spalten entstehenden Lösungen bilden eine Kernbasis. Sogar der gemeinsame Spann aller Bilder dieser Basis mit den reinen und den drei inaktiven Kreuzspalten hat höchstens Dimension 14 statt 18. Bei Anfangsrang unter zwölf dürfte schon die Addition von sechs Spalten nicht reichen. Damit entfällt die Inaktivrelation.

## 6. Ohne Inaktivrelation und der duale Test

[H] Bei n = 6 ohne Relation gilt I = J und s = 0. Das gilt auch für die betrachteten kleineren Breiten. In Farbe c gibt es ℓ_c = κ−β_c lokale Wörter. Mit L_c als deren Raum ist d_c = dim(L_i ∩ L_j) für die beiden anderen Farben. Tatsächlich entsteht eine Rechtsabhängigkeit genau aus einer Tripelsumme, deren beide anderen Komponenten verschwinden. Die drei Codes haben trivialen gemeinsamen Schnitt. Also d_i+d_j ≤ ℓ_c. Für n > 6 wird dieser Schluss nicht benutzt.

[H/N] `register.py` verteilt die möglichen d_c sowie β_c nach (2) und Σβ_c = β. Bei d_c = 1 und fehlender direkter Sichtbarkeit läuft der Pivottest über alle Träger ab Größe drei. Es genügt, den kleinsten Punkt als Pivot zu erlauben, das Programm lässt jeden zu. Die Wahl der Referenzen wird dann vergessen. Wir minimieren über GL₃ der Punkte, Farbpermutationen und GL₂ der Labels einschließlich der Wirkung auf die Kerne. Daraus entsteht [before-dual.txt](astra-gegenbeispiel-fuenfzehn/before-dual.txt) mit 234 Vertretern. Dies ist die Liste vor Verwendung des generischen Ursprungs der Karte.

### Bildraum und Zeilenrang

[Ü/H] Für den letzten Schritt sei ℰ die generische Auswertung mit den Eigenschaften aus Satz K §1 und x.3 IV §1. Insbesondere ℰ(W_{c,P}) ⊆ P⊗M, dim_F M = 4, Rang über F = F₂(z) mindestens elf. Schreibe N für den binären Spann der Koeffizienten von ℰ, U = ℰ(X) ⊆ A⊗N und D* hier für den Annullator von U in (A⊗N)*. Bei einem nichtverschwindenden Keil ist dim₂ N ≥ 5. Andernfalls wäre eine binäre Basis von N wegen des F-Ranges auch F-unabhängig, und die binär unabhängigen Gewichte 1+z, z+z², z würden jeden Keil einzeln zum Verschwinden bringen. Somit

    dim D* = 3 dim N − m + dim ker₂ ℰ ≥ 15−m.                    (3)

[H] Für η ∈ D* bilde die 3×n-Matrix, die für jede der drei Koordinatenformen f auf A die n korrigierten Kreuzspalten unter

    Z_{η,f}(q⊗z) = η(q⊗(f⊗id)ℰ(z))

auswertet. Hier bezeichnet z in der Formel eine rechte Farbkoordinate. Alle reinen und inaktiven Spalten haben Wert null. Bei Inaktiven ergibt sich aus der rechten Summengleichung und zwei unabhängigen linken Punkten für alle drei Endpunkte derselbe Koeffizient α, also q⊗α ∈ U. Die Matrix bestimmt η eindeutig. Verschwindet sie, verschwindet Z auf der ganzen Basis, also η auf A⊗N.

[H] Bei n = 6 kann eine solche Matrix keinen Rang eins haben. Denn zwei unabhängige f im linken Kern ergäben für jede Komponente ξ von η die Gleichungen (f⊗ξ)U = 0. Wähle ξ ≠ 0. Die Projektion von U durch ξ hätte Dimension höchstens eins. Da die Inaktivrechten X aufspannen, müsste mindestens ein α mit ξ(α) = 1 vorkommen. Dieses liefert aber die ganze Ebene seines Rahmens.

### Berechnung ohne Wahl von ℰ

[H] Bei d_c = 0 für alle c benutzt `dual.py` wieder die formalen Bitzeilen aus §5, jetzt mit allen sieben Gruppen je Farbe. Ein Gruppenerzeuger bei P erhält als Bild P⊗a mit einem formalen Koeffizienten a, ein freier Erzeuger drei verschiedene formale Koeffizienten. Setze die drei Komponenten jeder rechten Summengleichung im Koeffizientenraum ein. Der Spann W der so entstandenen Bilder geht bei jeder tatsächlichen Auswertung nach U. Auf den durch W reduzierten 3n Ausgabespalten liefert der Zeilenraum deshalb eine Obermenge aller Matrizen aus D*. Bei n = 6 erzeuge von null aus alle Unterräume dieses Zeilenraums, die keine Rang-eins-Matrix enthalten, durch Hinzufügen jeweils einer ganzen Nebenklasse. Die maximale Dimension ist eine obere Grenze für (3). Bei n > 6 genügt die volle Dimension.

[H] Bei Gleichheit der Obergrenze mit 15−m ist ℰ injektiv. Jede formale Nullsumme von Bildern der Gruppenerzeuger an **demselben** Punkt P muss dann in der tatsächlichen Belegung farbweise verschwinden. Denn nach Injektivität verschwindet die Summe der Rechten, und nach Tensorieren mit P greift g = 0. `separate` setzt die farbweisen Teilsummen der Koeffizienten als weitere Relationen ein, bis keine mehr hinzukommt. Ist nun ein sichtbares Label in der Auswertung bereits rein, war es wegen Injektivität selbst rein. Der Test darf diese Zeile streichen.

[N] Damit fallen 16 Zeilen bei 13 und 24 bei 14 an (3), bei 15 weitere 29 an der Sichtbarkeit. Bei u = 2 fallen die beiden Vorvertreter auf einen. Das Programm setzt nirgends den Wert 75 voraus.

## 7. Restliste und exakte Anschlussaufgabe

[N] [rest.txt](astra-gegenbeispiel-fuenfzehn/rest.txt) zählt nach den beschriebenen Tests. Jede Zeile benennt eine notwendige aktive Konfiguration mit Farbbudget. Eine Zeile ist kein Existenzzeugnis für passende Inaktive.

| m | κ | u = 0 | u = 1 | u = 2 |
|---|---:|---:|---:|---:|
| 12 | 9 | 0 | 0 | nicht Teil des kleineren Laufs |
| 13 | 10 | 5 | 1 | ebenso |
| 14 | 11 | 25 | 2 | ebenso |
| 15 | 12 | 91 | 17 | 1 |
| 15 | 11 | 19 | 1 | 0 |
| 15 | 10 | 3 | 0 | 0 |

[H] Die Spalten `beta gap K` sind die geordneten Tripel β_c, d_c und Kerne (0 Nullraum, 4 voller Raum, sonst Geradenerzeuger). `active` gibt Label und drei linke Punkte in Bitnotation, ein Nullpunkt kennzeichnet ein Y. Farben, Punkte und Labels gelten gemeinsam für die ganze Zeile. Wähle alle Y und ergänze zu zwei unabhängigen Referenzen aus der Zeile. `codim_max` beschränkt dim D* aus §6. Ein Strich bedeutet, dass der Test bei positiver Rechtslücke ausgelassen wurde.

[N/H] Der einzige Rest für u = 2 ist

    15 2 6 9,9,9 0,0,0 0,0,4 1:123,1:132,1:231,2:145,2:154,2:451,3:167,3:176 1

Also dim N = 5, dim U = 14 oder 15. Bei 14 ist der binäre Kern eine Gerade. Hier hat jede Farbe drei lokale Codedimensionen. Die drei Codes sind paarweise schnittfrei.

[H] Eine endliche Anschlussaufgabe für **jede** Zeile mit n = 6 ist die folgende. Wähle κ geordnete Rahmen aus den 42 Möglichkeiten mit Wiederholung bis auf Stellenpermutation. Wähle je Farbe einen Code L_c der Dimension κ−β_c auf diesen Stellen als direkte Summe von Codes auf den gleichen Farbpunkten. Die paarweisen Schnittdimensionen sind d der jeweils dritten Farbe, der Dreifachschnitt ist null. Bilde

    X = F₂^(2κ) / ((L₀,0)+(0,L₁)+diag L₂).

Die Quotientendimension ist m. Die Bilder der formalen Endpunkte ergeben alle reinen Gruppen. Fordere deren richtige Dimensionen, g = 0 und Rang β+κ der reinen und inaktiven Kreuzspalten zusammen. Für die aufgelisteten aktiven Produkte löse (L), Kern- und Summengleichungen in diesem X und verlange bei **einer gemeinsamen Lösung** Rang n der korrigierten Kreuze modulo den vorigen Spalten. Ein Treffer liefert durch je zwei Paarpartner zu einer reinen Basis und die angegebenen Produkte den ganzen Ausgaberaum. Denn jede korrigierte Klasse kann durch Abzug reiner Pfade tatsächlich auf Pfad null gebracht werden. Für den Ausschluss genügen notwendige Tests. Für einen Treffer wäre zusätzlich die konkrete Brent-Rechnung zu liefern. Die Vollständigkeit des Quotienten folgt aus I = J und s = 0. Bei n = 7,8 darf man dies nicht voraussetzen. Dort kann man stattdessen in X = F₂¹⁵ die Gruppenbasen mit den angegebenen Dimensionen direkt wählen, die Inaktivendpunkte darin suchen und denselben Rangtest verwenden.

[V] Für den Einzelrest würde ich mit den drei Codedimensionen je Farbe anfangen. Der Test mit getötetem Endpunkt aus §5 erlaubt es, vor jeder rechten Hebung auf die Stellen zu schauen, die an höchstens einer lokalen Gleichung beteiligt sind. Bei einem solchen Endpunkt bleibt eine auslesbare Richtung. Die verschiedenen Richtungen müssen auf den sechs Ausgabespalten unabhängig sein.

## 8. Was für 75 noch fehlt

[H] Das Register ist nur der Teil π = θ = 2 mit der genannten Karte. Für den übrigen Teil dieser Zeile kann man die skalaren Bilder präzise trennen. Sind alle null, liegt Ausrichtung vor. Haben alle nichtverschwindenden Bilder Rang eins als Matrizen mit drei Zeilen und den sechs Formwerten als Spalten, dann haben sie entweder dieselbe Bildgerade oder denselben Zeilenraum. Denn bei verschiedenen Bildgeraden und verschiedenen Zeilenräumen hätte die Summe Rang zwei. Im zweiten Fall mit zwei unabhängigen Normalen müssen an jeder markierten Stelle die linken Punkte in beiden Kernen liegen. Eine Ω mit nichtverschwindendem Keil wäre unmöglich, weil mindestens zwei verschiedene Punkte betroffen sind. Für u = 2 bleibt daher außerhalb des Registers nur Ausrichtung oder eine gemeinsame Normale. Für u ≤ 1 ist auch der Fall mit nur an Y sichtbarem Keil zu beachten. Keine dieser Alternativen wird vom Register als leer beansprucht.

[Ü/H] Für alle übrigen Zeilen von §1 bleiben die dort angegebenen Kerndimensionen und Pakete. Die Dimensionsform von (2) überträgt sich über die Klassenrechnung aus H6 §1, mit |Ω|−u statt m+3 und einer Basis aus π−u Y und u Ω. Dabei sind die weiteren Y im Ausgaberaum der Y schon berücksichtigt. Der am Farbkreuz verwendete Quotient tötet mindestens B_c. Man muss dann Fehlerlisten für π Referenzen bilden. Die Zählung mit zwei Referenzen gilt dort nicht.

[Ü] Für θ = 1 bleiben nach LB §2 die **273 ausgerichteten** und **484 verdrehten** Paletten. Die erste Zahl hängt auch an der noch nicht gegengelesenen Prosa von `chatgpt-m15-kernkosets.md`. Benötigt werden die gemeinsamen rechten Summen und der Normalenrang bzw. die gleichzeitige Realisierung beider physischen Relationsräume. (3) allein trifft die ausgerichteten Paletten nicht. Bei den verdrehten mit dim N = 5 und binärem Kern null ist U schon voll, der duale Test hat dort keine nichttriviale Matrix zu fordern.

[Ü] Bei {15.9,15.10} bleibt die genaue Aufteilung aus [LB §2](../lage-fuenfundsiebzig.md#2-offene-zweige), mit den dortigen Vorbehalten für reine Rechen- und Prosaberichte. Die 34 offenen Nummern sind R3h 11,13,14,19,20,23,24, Qp 41,42,47,48,50, Q1c 2,3,25,27 und Qm 4,7,26,28–32,34,36–40,43,45,46,49. [H] Der Punktpreis aus §3 ist bei f(1) ≤ 1 unabhängig vom Profil. Für die 34 Zeilen fehlt jedoch die Reduktion auf die hier eingesetzte Paar- und Defektbasis mit ihren Zahlen. Insbesondere wäre die Untergrenze fünf für die binäre Koeffizientendimension bei fünf generischen Funktionalen keine Verschärfung. Kein Abzug von dieser Liste.

## 9. Die neun offenen Fenster eines 74ers

[Ü] Ausgangspunkt sind ausschließlich die neun Fenster aus LB §5, mit den Nummern aus [Fenstertest](3215-binaer/chatgpt-3215-fenster.md) und den Eingaben aus [Frobenius-Koszul](../char2-allgemein/chatgpt-m15-frobenius-koszul/). Die festen Produkte außerhalb bleiben unverändert. Im Fenster wird eine kürzere Zerlegung seines Teiltensors gesucht. Die linken Faktoren dürfen ins Fenster projiziert werden. Wie in §1 benutze ich IH₁₅ und die Profilreduktion. **In §§9–10** ist n die Dimension des generischen Transporterraums M über K = F₂(s). Nach [Verdrehung §§1–2](astra-verdrehung.md) hat jedes Nichtnullelement von M Rang drei. Die gemeinsamen Zeilen haben Rang mindestens 3n−1. Nach LB kommen n = 4,5 in Betracht.

[H] Sei B₀ der Spann der festen Pfade. Auf einem Produkt lautet die Transporterbedingung

    (p+s q) × G(x+s y) = 0.

Sie ist für festes G linear im Pfad, denn der gemischte Term ist die Summe der drei Farbterme. Ein reiner Pfad an P mit rechtem Wert z verlangt in jeder der drei Farben Gz ∈ KP. Die Faktoren der drei Farbterme sind 1+s, s²+s, s. Spannen die reinen Pfade B₀, so folgt M ⊂ T_K für den binären Lösungsraum T dieser Punktbedingungen.

[N] `frozen.py` stellt beide 75er über die vorhandenen Routinen wieder her, einschließlich Brent-Test. Die erste linke Spalte geht mit der hohen rechten Hälfte in den Pfad, da die Ausgabe die beiden gekreuzten Blöcke gleichsetzt. Für jeden Punkt und jede Farbe bestimme ich den Urbildraum von B₀ unter Einsetzen in diesen reinen Block. Die erzeugten Pfade haben überall Rang b = dim B₀. Die Tabelle gibt t = dim T, k = gemeinsamen Zeilenrang von T und h = Zahl seiner Rang-eins-Matrizen an. Sie haben die Form Pᵢ⊗ξᵢ mit unabhängigen ξᵢ und verschiedenen Pᵢ. Nach Wahl der ersten Farbe lautet das Fenster f(p) = 0 und stets gilt f(Pᵢ) = 1.

| Fenster | b | t | k | h | n höchstens |
|---|---:|---:|---:|---:|---:|
| 0.1 | 19 | 7 | 15 | 3 | 5 |
| 0.5 | 24 | 6 | 14 | 2 | 4 |
| 0.6 | 22 | 7 | 13 | 4 | 4 |
| 0.9 | 24 | 6 | 14 | 2 | 4 |
| 2.1 | 22 | 6 | 14 | 2 | 4 |
| 2.2 | 23 | 7 | 13 | 4 | 4 |
| 2.7 | 22 | 8 | 14 | 4 | 5 |
| 2.9 | 22 | 8 | 14 | 4 | 5 |
| 2.10 | 22 | 6 | 14 | 2 | 4 |

[H] Je zwei dieser Matrizen spannen auch über K nur Matrizen von Rang höchstens zwei. Also n ≤ t−2 und 3n−1 ≤ k. **In sechs Fenstern entfallen damit 15.9 und 15.10.** Für alle neun bleibt 15.3 zu untersuchen.

### 9.1 Eine erzwungene Gerade

[H] Sei C der Spann der h Rang-eins-Matrizen. In den Fällen (0.1,5), (0.6,4), (2.2,4), (2.7,5), (2.9,5) gilt n+h−t = 1. Damit enthält M ∩ C_K ein nichttriviales G = Σ λᵢ Pᵢ⊗ξᵢ. Ich erhalte für diesen Schnitt genau eine Dimension und folgende notwendige Liste. Bei h = 3 gelten nur die ersten zwei Typen, wobei die Null die ergänzte vierte Koordinate bezeichnet. Eine Ziffer kodiert ein Polynom in s mit dem konstanten Bit unten, etwa 6 = s+s².

| Vertreter | Anzahl | Vertreter | Anzahl |
|---|---:|---|---:|
| 0111 | 4 | 0131 | 24 |
| 1111 | 1 | 1121 | 8 |
| 1131 | 8 | 3373 | 4 |
| 3343 | 4 | 1231 | 24 |
| 3613 | 24 | 1331 | 6 |
| 3513 | 12 | 2351 | 48 |

[H] Projiziere X durch die ξᵢ auf h Bits. Die projizierten Produkte müssen den gesamten gekreuzten Ausgaberaum τ(A⊗F₂ʰ) enthalten, wegen der Surjektivität. Wähle f als erstes Bit und die Punkte in Bitnotation 1,3,5,7. Für jedes projizierte Produkt mit rechten Bits xᵢ,yᵢ bilde den Gleichungsblock in λ

    Σ λᵢ (xᵢ+s yᵢ) ((p+s q) × Pᵢ) = 0.

Bei f(p) = 1 ist nur der Nullblock erlaubt, da die festen Produkte alle Elemente von C zulassen. Bei h = 3 ergänze eine vierte Koordinate und setze λ₄ = 0. Die Zusatzrichtung kann alle Ausgaben tragen. Für linke Punkte in ker f verwende die beiden gekreuzten Einzelprodukte mit rechter Zusatzrichtung, für P₄ ebenfalls, da dort beide Blöcke null sind. Die erste Wahl erzwingt λ₄ = 0 auch als Gleichung. Das erhält die Dimension des Lösungskerns.

[H/N] `projected.py` bildet alle Blöcke. Für die Ränge genügen Rechnungen modulo s⁹+s+1. Das Programm findet für jedes Nichtnullelement ein Inverses. Jeder Minor hat Grad höchstens acht, also bleiben auch alle Inklusionen von Zeilenräumen erhalten. Die Produkte je Block werden als 48-Bit-Vektoren aufbewahrt. Der Nullblock allein spannt 16 Dimensionen. Es gibt 82 verschiedene Zeilenräume von Rang eins und 2317 von Rang zwei.

[H/N] `lines.cpp` betrachtet die Summe der Gleichungsräume einer möglichen Auswahl. Für Rang bis zwei genügt der Nullraum, ein einzelner Block oder ein Paar einzelner Zeilen. Zu jedem solchen Raum kommen alle darin enthaltenen Blöcke hinzu. Bei einem Paar, das auch als Zweierblock vorkommt, wird der vollständige Test beim Zweierblock durchgeführt. Der Schnitt des Produktspanns mit τ hat höchstens Dimension zehn. Also muss die Gleichungssumme Rang drei haben, was die Behauptung über die Schnittdimension liefert.

[H/N] Eine Summe von Rang drei mit einem Zweierblock entsteht schon aus diesem und einem weiteren Block. Andernfalls genügen drei einzelne Zeilen. Für jede so erhaltene Gerade sammle alle beteiligten Produkte und zusätzlich alle passenden Einzelzeilen und den Nullblock. Jeder passende Zweierblock kommt dabei vor, weil er sich innerhalb der Summe ergänzen lässt. Zwei Nullkoordinaten sind wegen Rang drei von G unmöglich. Von 50 833 Geraden erreichen 167 den Schnittwert zwölf. Die [vollständige Ausgabe](astra-gegenbeispiel-fuenfzehn/projection.txt) normiert den letzten Nichtnullwert auf eins.

[H/N] Die vier affinen Punkte lassen sich beliebig permutieren, denn je drei bilden eine Basis und die Summe aller vier ist null. Der Wechsel (p,q) ↦ (p,p+q) und entsprechend rechts erhält das Fenster und entspricht s ↦ s/(1+s). Der Nachlauf erzeugt die disjunkten Bahnen der Tabelle mit diesen Operationen. Die Vertreter gelten schon über K. Nach Multiplikation mit (1+s)² bleiben die transformierten Koordinaten vom Grad höchstens zwei. Jede Blockgleichung daran hat Grad höchstens vier, ihr Verschwinden im endlichen Körper gilt daher identisch. Bei festem vierten Nullplatz bleiben sieben Geraden.

## 10. Fenster 0.1 bei Transporterdimension fünf

[H/N] **Unter den Eingängen von §9 entfällt n = 5 auch in 0.1.** Beide Geradentypen scheitern am selben Test. Die Schiefanteile der gekreuzten Ausgaben müssten 15 Dimensionen erzeugen. Selbst nach Erweiterung der zulässigen Produktmenge entstehen höchstens zwölf. Damit bleiben in den neun Fenstern für n = 5 nur 2.7 und 2.9. Für 0.1 ist n = 4 weiterhin offen.

### 10.1 Koordinaten und Spezialisierung

[N] [lift.py](astra-gegenbeispiel-fuenfzehn/lift.py) rekonstruiert die 19 festen Produkte aus den Eingaben von §9. In den ursprünglichen Koordinaten ist f das höchste Bit. Alle festen Produkte haben x = 0. B₀ liegt in den letzten beiden Farben und hat an den Punkten 4,5,6,7 dort die Gruppenmaße (2,3), (3,2), (3,2), (2,2). Die drei Achsen Pᵢ der Rang-eins-Matrizen in T sind 4,5,6. Ergänze diese Matrizen in T um Z₁,…,Z₄. Die drei ξᵢ und die zwölf Zeilen der Z bilden eine Basis von X*. In der folgenden Rechnung sind die Pᵢ die drei Koordinatenvektoren, f ist also die Bitsumme. Ein Punkt heißt außen bei f = 1. Der vierte äußere Punkt ist die Summe der drei Achsen.

[H] Schreibe ξ für die Abbildung mit den Zeilen ξᵢ. Nach §9.1 hat M eine Basis aus G = diag(λ)ξ und vier Hebungen

    Hⱼ = Zⱼ + diag(aⱼ,bⱼ,0)ξ.

Denn M trifft C in einer Geraden und bildet auf T/C ab. Die letzte Diagonalkoordinate lässt sich durch Addition eines Vielfachen von G beseitigen. Nach Umordnung und gegebenenfalls Farbwechsel ist λ = (1,1,1) oder (1,1,1+s). Beim zweiten Typ sind alle drei Wahlen der Sonderachse zu rechnen. Der Farbwechsel ersetzt (p,q,x,y) durch (p,p+q,x,x+y). Er erhält f(p) und vertauscht die beiden letzten festen Farben, was wir auch bei den Gruppentests berücksichtigen.

[H] Bei p ≠ 0 gilt ξx ∈ ⟨p⟩ durch Einsetzen von s = 0 in die Kreuzgleichung für G. Bei p = 0 gilt ξx ∈ ⟨q⟩ nach Kürzen von s. Für einen Ausgabetensor N einer Pfadrelation gilt nach [AZ §1](astra-sechzehner-zwei.md) N = Σ q⊗x. Die N durchlaufen A⊗X. Schicke nun q⊗x auf

    f(q) ξx + f(ξx) q  ∈ ker f.

Das Bild ist ganz ker f, denn ξ ist surjektiv. Beiträge kommen ausschließlich aus dem Fenster mit p ≠ 0, q außen und ξx = p. Es müssen mindestens zwei verschiedene solche p auftreten.

[H] Für jede Hebung wähle zwei solche Produkte mit verschiedenen p. Nimm jeweils die Kreuzgleichung zu den zwei gesetzten Bits von p. Ihre Koeffizientenzeile für a,b bei null ist je nach p eine der drei verschiedenen Zeilen (1,0),(0,1),(1,1). Die Determinante hat konstanten Term eins. Somit sind alle Hebungen bei null regulär. Die fünf Abbildungen bei null ergeben zusammen eine Isomorphie F von X nach A⊗H mit H = F₂⁵, da nur Vielfache der ξ-Zeilen zu den Z-Zeilen hinzukommen. Das Argument benötigt keine allgemeine Rangannahme über Spezialisierungen.

### 10.2 Warum die beiden Seiten für jedes p denselben Pfadraum liefern

[H] Für p ≠ 0 gilt jetzt Fx = p⊗α mit α ∈ H. Für p = 0 liegt Fx in q⊗H. Der Schiefanteil von N, also das Bild unter q⊗x ↦ q∧Fx, muss ganz ∧²A⊗H erzeugen. Kontraktion mit f liefert ganz ker f ⊗ H. Wie oben tragen dazu nur Fensterprodukte mit p ≠ 0 und q außen bei, jedes mit p⊗α. Wir nennen sie im Folgenden die äußeren Produkte bei p. Die inneren haben dasselbe p und f(q) = 0.

[H] Die erste Pfadfarbe ist nach F gleich p⊗p⊗α. Die drei Quadrate der Nichtnullpunkte in ker f sind unabhängig, wie in einer Ebenenbasis an den beiden Diagonalen und dem gemischten Eintrag sichtbar. Der Rang der ersten Farbe ist daher die Summe der drei α-Spanndimensionen. Er ist höchstens 29−19 = 10, da B₀ in ihrem Kern liegt. Die äußeren Produkte allein brauchen wegen der Kontraktion schon zehn. Für jede Pfadrelation ist die Summe der äußeren α bei jedem p gleich der Summe der inneren α bei diesem p. Die inneren müssen also ebenfalls zehn Dimensionen liefern. Damit stimmt bei jedem p der innere α-Spann mit dem äußeren überein. Außerdem ist der Kern der ersten Farbe auf V genau B₀.

[H] Folglich liegt jeder äußere Pfad im Spann der inneren desselben p plus B₀ und umgekehrt. Bei p = 0 liegt der Pfad in B₀. Diese Aussagen bleiben unter jeder gemeinsamen rechten Projektion gültig. Entscheidend ist hier die Gleichheit der Spannen. Sie verlangt keine Gleichheit einzelner Produkte.

### 10.3 Endliche Liste der Hebungen

[H/N] Für eine einzelne Hebung projiziere rechts auf (ξ,Zⱼ). `candidates` nimmt alle Möglichkeiten der beiden in §10.1 benutzten Zeilen. Die rechte Seite jeder Gleichung hat Grad höchstens zwei, also acht Möglichkeiten. Die beiden Unbekannten haben nach Cramer Zähler und gemeinsamen Nenner von Grad höchstens vier. Modulo s⁹+s+1 aus §9.1 bleiben die Werte unterscheidbar, da die Kreuzmultiplikation Grad höchstens acht hat. Eine weitere Produktgleichung hat nach Nennerbeseitigung Grad höchstens sechs. Die Werte bei null werden separat durch das binäre Zweiersystem ermittelt. Es entstehen 448 bzw. 176 Paare (a,b).

[H/N] `lifts` bildet je Paar alle projizierten Fensterprodukte, die G und diese Hebung erfüllen. In `narrow` wird B₀ in den letzten zwei Farben erweitert. Auf ξ sind die drei Achsenquadrate frei, auf Zⱼ alle vier äußeren Quadrate. Die festen Gruppen erfüllen diese Bedingungen nach Definition von T. Entferne bis zum Stillstand jeden Pfad, der den wechselseitigen Spanntest aus §10.2 verfehlt. Verlange auch die neun gekreuzten Ziele auf ξ, wobei für die festen Produkte an jeder Achse alle vier Kombinationen der beiden linken und rechten Positionen erlaubt werden. Das reicht als Erweiterung, weil x = 0 und bei festem ξy ≠ 0 sowohl p als auch p+q, sofern nicht null, auf dieser Achse liegen müssen. Prüfe erneut die zwei verschiedenen p aus §10.1.

[N] Es bleiben 28 bzw. 16 Möglichkeiten pro Hebung. In jeder Liste gilt für innere Produkte bei q ∉ {0,p}, dass beide projizierten rechten Werte null sind. Das Programm prüft diese Aussage ausdrücklich. Da die vier Projektionen zusammen injektiv sind, bleiben innen nur q = 0 oder q = p für nichtverschwindende Produkte. Insbesondere liefern alle inneren Produkte Schiefanteil null. Ihre letzten beiden Pfadfarben liegen jeweils in p⊗X.

### 10.4 Rückkehr zu den festen Gruppen

[H] Für jedes äußere Produkt müssen die beiden Matrizen q⊗y und (p+q)⊗(x+y) modulo p⊗X in den entsprechenden festen Gruppen liegen. Benutze hier die ursprünglichen fünf Komponenten ξ,Z₁,…,Z₄ und erst beim Schiefanteil F. Je Komponente sind die vier äußeren Quadrate auch modulo p⊗A unabhängig. Denn eine symmetrische Matrix in p⊗A ist ein Vielfaches von p⊗p, und unter den sieben binären Quadraten ist die einzige Relation die Gesamtsumme. Die drei Einheitsquadrate und die drei Quadrate der Paarsummen sind eine Basis. Damit sind die vier nötigen Bits pro Farbe eindeutig, sofern sie existieren.

[H/N] `decompose` probiert alle 16 Bitmuster. Pro äußerem Produkt speichert `mask` die acht Gruppenbits und das Bit von α bei null. [lift.cpp](astra-gegenbeispiel-fuenfzehn/lift.cpp) kombiniert vier Hebungen bei gleichem p,q und gleicher ξ-Maske. Die acht Spalten mit je fünf Bits müssen in den tatsächlichen acht Gruppen liegen. Deren Koeffizienten stehen in `fixed_groups` direkt aus den reinen Rechten, ausgelesen am ursprünglichen höchsten Punktbit. Ein gemeinsames ξ-Urbild bei gleicher Maske wird nicht zusätzlich verlangt. Das erweitert den Test allenfalls. Für jeden Vierer zähle den Rang aller verbliebenen (q∧p)⊗α, zusätzlich durch Elimination der transponierten Matrix.

[N] Die [Referenz](astra-gegenbeispiel-fuenfzehn/lift.txt) enthält die vollständigen Häufigkeiten. Die Punktnummern der Sonderachse beziehen sich wieder auf die Eingabe.

| λ-Typ | Sonderachse | feste Farben | Vierer | Maximalrang | Anzahl am Maximum |
|---|---|---|---:|---:|---:|
| 111 | – | original | 614656 | 12 | 11 |
| 113 | 6,5,4 | original | je 65536 | 12 | 2,4,1 |
| 113 | 6,5,4 | vertauscht | je 65536 | 12 | 3,2,2 |

[H] Damit verfehlen alle 1 007 872 Vierer die nötigen 15 Dimensionen. Das schließt die beiden Typen in diesem Fenster bei n = 5 unter den genannten Voraussetzungen aus. Bei n = 4 erzwingt die Dimensionsrechnung keine Gerade in C. Auch ein freier 74er ohne den festen Außenteil unterliegt diesem Ausschluss nicht.

## 11. Nachlauf

[N] Der zusätzliche Teil [windows.sh](astra-gegenbeispiel-fuenfzehn/windows.sh) läuft auch separat und vergleicht `frozen.txt`, `projection.txt` und `lift.txt`. Die Prüfsummen umfassen außerdem die vier Python-Module und sechs Eingabedateien aus Frobenius-Koszul.

[N] [run.sh](astra-gegenbeispiel-fuenfzehn/run.sh) mit absolutem Pfad von `/` und `PYTHONSAFEPATH=1`, hier rund zwei Minuten, ein Rechenprozess zur Zeit. Python 3.10 oder neuer, g++ mit C++17, sha256sum, mktemp und diff. Keine Netzabfragen. [SHA256SUMS](astra-gegenbeispiel-fuenfzehn/SHA256SUMS) nennt neben den Fenstereingaben die vier AK-Module, zwei SV-Module und die Architektur-JSON. Das Skript vergleicht beide Listen und die [Referenz](astra-gegenbeispiel-fuenfzehn/reference.txt). Die Nullverschiebung in §3 zeigt als Gegenprobe, was ohne die Schnittgrenze f(3) übrig bliebe. Keine Subagenten, keine Fremdmodelle, kein Lean-Lauf.
