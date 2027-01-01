Außerhalb der Stufen, ungeprüft, kein Status.

# astra-summenkern-vierzehn · Die zusätzliche Richtung im Summenkern

| Ergebnis für 12 ≤ m ≤ 14 unter §1 | Art | Ersatz in der Tafel von AK §6 |
|---|---|---|
| κ₀ = m−3, ρ′ = 0, eine gruppennullige Inaktivrelation, u = 0 oder 1. Die zusätzliche Richtung ist ausgeschlossen. | H/N §§2–4 | Nichtstraffer Block 13.3 und B24–B41, dort die entsprechende Teilklasse von B40/B41. In dieser Klasse entfallen weitere Register und ihre Reserve. |
| u = 2 bei allen κ₀, auch mit höheren Punktrelationen unter dem Punktpreis. | H/N §5 | Derselbe Block, Teil von B39 mit θ = 2 und der skalaren Karte. Hier entfallen die weiteren Masken- und Einbettungsläufe samt zugehöriger Reserve. |
| Kein Gesamtersatz für C₁₂, B4–B23 oder die Reserve. Insbesondere bleibt bei u = 0,1 der Fall κ₀ = m−3 ohne Inaktivrelation offen. | H §6 | Keine pauschale Einsparung von Sitzungen. |

[Ü] AK bezeichnet [astra-lean-kuerzung](astra-lean-kuerzung.md), mit den Präzisierungen der [Gegenlesung](opus-gegenlesung-astra-lean-kuerzung.md). Die Kürzel E und B folgen der [Wegdatei](../weg-siebzig.md). Stand des Ausgangszweigs c778f59. [Ü] übernommen, [H] hergeleitet, [N] nachgerechnet, [V] vermutet. Die Kennzeichnung gilt bis zur nächsten Marke im jeweiligen Abschnitt einschließlich Formeln und Tafeln. Die neuen Schlüsse haben noch keine Gegenlesung.

## 1. Genaue Eingänge

[Ü] Kleinste Gegenbeispielbreite wie AK §1, Länge 5m−1. Wir benutzen für reine Pfade auf j rechten Dimensionen die Schranke
`f(j) ≤ 2j−1−[m−j ∈ {1,2}]` für 0 < j < m. Wir setzen die Struktur aus AK §3 voraus, mit folgenden expliziten Variationen.

* A = F₂³, X = F₂ᵐ. Der reine Teil hat β = 2m−3 Dimensionen, sein Rechtsspann ist X, g = 0. Die drei reinen Räume B_c haben Dimensionen β_c mit Summe β. Ihre Rechtsspanne W_c haben Dimension β_c−d_c. Die gesättigten Gruppen sind die Räume aller x mit P⊗x in B_c, für die sieben P ≠ 0. Die Kerndimension der Summe ihrer Punkttensoren in Farbe c heißt ρ′_c, die Summe über c heißt ρ′. Bei ρ′ = 0 sind die Punkttensoren direkt. Rechtsdirektheit in Farbe c entspricht dann d_c = 0.
* D hat Dimension zwei, θ = 2, die lokalen Kerne K_c haben paarweise trivialen Schnitt. Es gilt die skalare Keilbedingung aus AK §3 mit mindestens zwei verschiedenen Nichtnullformen. Es gibt 2−u aktive Y, m+3+u Stellen Ω, davon κ₀ inaktiv. Die beiden Referenzen enthalten sämtliche Y. Es bleiben n = m+3−κ₀ aktive Ω außerhalb der Referenzen. Ihre Schlüssel (Rahmen, Label) sind verschieden, je Rahmen sind insgesamt höchstens zwei aktive Labels möglich (K6). Wir benutzen (L), Sichtbarkeit, (Q) und die Basis der korrigierten Kreuze aus AK §3. Insbesondere bilden reine Tensoren, inaktive Kreuze und die n korrigierten Kreuze zusammen einen Spann von A⊗X.
* Satz D wie in AK §3 für die gruppennulligen Relationen in den gesättigten Gruppen, einschließlich der sechs Geraden. Nur für §5 bei ρ′ > 0 brauchen wir den Punktpreis d_c ≥ 2ρ′_c. Quelle ist [OBU §§3.1–3.2](../char2-allgemein/opus-14-3-h6-budget.md), E44, Gegenlesung #2183. Bei Übertragung auf kleinere m setzen wir die dortige Ausrichtung und Kerndimension k ≤ 4 voraus, soweit der Preis daraus gewonnen wird. [H] Die Rechnung von Lemma B benutzt als Breiteninformation nur f(1) ≤ 1 und f(j) ≤ 2j−1 bis j = 4. Alternativ genügt der Preis selbst als Eingang. Aus einer beliebigen skalaren Karte allein wird er hier nicht gefolgert.

[H] Für jede Farbe schreibe P_i für den linken Punkt, l_i für das Label, Referenzen zuerst mit Labels 1,2. Bei einem Bitwort v sei a_i = P_i v_i und h(l) die durch l bezeichnete Summe von a₁ und a₂. Die Fehlerliste besteht aus allen a_i+h(l_i) und den h(l) für l in K_c. Außerhalb von W_c muss diese Liste null sein. Die Dimension t der möglichen Paare (a₁,a₂) mit Fehler null beschränkt den Zuwachs des Rechtsspanns durch die sichtbaren Referenzen. Das folgt durch Auslesen aller Koordinaten modulo W_c, wobei Nullpunkte der Y keinen Beitrag leisten. Mit j_c Nullpunkten liefert (Q), E43,

    β_c ≥ ceil((m+3−j_c−3t+3d_c)/2).                         (1)

[H] Bei d_c = 0 liegen die Fehler je Koordinate in einer einzigen Geraden ⟨r⟩ oder sind null. Für jedes sichtbare l muss in wenigstens einer solchen Koordinate h(l) außerhalb dieser Geraden liegen. Andernfalls liegt die ganze Klasse in B_c. Dies gilt auch ohne vorherige Annahme ρ′ = 0, denn d_c = 0 erzwingt direkte Rechte für eine gewählte reine Punktbasis. `local.missing` lässt alle sieben Gruppen zu. Für die Nullfehlerliste genügt h(l) ≠ 0. Ein Fehlschlag kostet mindestens eine Einheit d_c.

## 2. Die zusätzliche Richtung bei κ₀ = m−3

[H] Sei ρ′ = 0 und eine Relation vorhanden. Im äußeren Gruppenraum G der Dimension β hat die Summenabbildung nach X Kern J der Dimension m−3. Die κ₀ Tripel haben genau eine Relation M, denn zwei gäben drei Wörter vom Gesamtgewicht mindestens 27 bei höchstens 2κ₀. Ihr Spann I hat Kodimension eins in J.

[H] G_in sei die direkte Summe der je Gruppe beobachteten Inaktivrechten. Schreibe s = codim_G G_in und j für den Rechtsrang davon. Die lokalen Relationscodes L_c der κ₀ Stellen, je Farbe über die Gruppen summiert, haben zusammen Dimension

    3κ₀−(β−s) = m−6+s.

[Ü/H] Wie AK §4 fasse M durch invertierbaren Wechsel unter gleichen Rahmen zu einem einfachen Träger T zusammen. Jede der γ getroffenen Gruppen liefert ein eigenes lokales Summenwort. Die rohe K4-Rechnung gilt vor jedem weiteren Quotienten. Für γ ≤ 12 liefert AK §4 nur (γ,|T|) = (10,9), (11,10), (11,11), (11,12), mit zwei Typen bei (11,10). Der Lauf erzeugt diese Liste erneut.

[H] Zunächst ist j ≤ m−s+1, da I in G_in liegt. Bei s ≥ 5 wäre β−s > 2j−1, also s ≤ 4 und γ ≤ 12. Damit s ≥ 2 wegen γ ≥ 10. Bei j = m−s wäre β−s > f(j) schon für s = 2 und ebenso für größere s. Also j = m−s+1 und J ∩ G_in = I. Die einzige zusätzliche Richtung in J hat eine nichtverschwindende Projektion auf die s fehlenden Basisvektoren, im Folgenden Slots.

[H] Vor dieser einen zusätzlichen Gleichung, also in G/I, sind die Gruppen jeder Farbe rechts direkt. Hier sind die Details. Eine Abhängigkeit innerhalb einer Farbe entspricht einem Stellenwort im Schnitt der beiden anderen Codes, modulo M. Ohne zusätzliche lokale Wörter folgt die Behauptung aus dem Zusammenhang der Zweifarbgraphen, bei einem weiteren Wort aus dem Zusammenhang nach Löschung seines Gruppenpunkts wie AK §4. Zwei weitere Wörter sind nur bei γ = 10 möglich. Beim Neuner können sie auf den Zusätzen unabhängig gewählt werden, auch über die Farben hinweg. Denn eine weitere lokale Dimension auf dem Neuner allein gäbe bei insgesamt 10+e lokalen Dimensionen dort 17−e reine Dimensionen auf höchstens 9−e rechten Dimensionen. Die Schranke folgt durch Einsetzen der lokalen Wörter auf den 18 formalen Rechten, mit einziger Abhängigkeit M. Für e ≥ 1 verletzt das die Schnittgrenze. Gleiche nichtleere Einschränkungen zweier Gruppenwörter verschiedener Farben beträfen Zusätze desselben Rahmens. Fasse diese zu einer Stelle zusammen. Auf zehn Stellen lägen 18 reine Dimensionen auf höchstens neun rechten, ebenfalls unmöglich. Innerhalb einer Farbe genügt Elimination. Damit trägt im Schnitt wieder nur M bei. Dies ist die Rechnung aus AK §7 mit höchstens zwei Zusätzen. Die unbeobachteten Basisrichtungen sind in G/I frei.

## 3. Projektionen auf zwei Slots

[H] Ein einzelner Slot kann nicht allein ausgelesen werden. Ein solches Funktional tötet die beobachteten Rechten. Auf A müssen der eine reine Punkt und die korrigierten aktiven Kreuze vollen Rang liefern. AK §3, `slot`, lässt bei vollem Rang nur drei bzw. zwei Schlüssel für u = 0 bzw. 1 zu, gebraucht werden sechs. Daher hat die zusätzliche Gleichung auf sämtlichen Slots Bit eins. Zwei Slots derselben Gruppe ließen sich durch Basiswechsel dort auf ein einziges gesetztes Bit reduzieren. Die Slots sind also in verschiedenen Gruppen.

[H] Jedes Paar der Slots lässt sich jetzt genau gemeinsam auslesen. Für jedes Paar erlaubt `relation.py` eigene vier Referenzbits und alle passenden rechten Bitpaare der Schlüssel. Die Fehler müssen im Spann der jeweiligen Slotpunkte derselben Farbe liegen. Für den Rangtest dürfen sogar alle passenden Schlüssel gleichzeitig beitragen. Erst dann wählen wir sechs, dieselben für sämtliche Paare. Wir benutzen die Maskenvertreter von AK §3. Die Bedingung ist invariant unter dem dortigen Basiswechsel.

[H] Nach §2 kann höchstens eine Farbe d_c = 1 haben, alle anderen haben d_c = 0. Denn die drei Farbräume in G/I sind einzeln injektiv, und eine neue Abhängigkeit in Farbe c verlangt, dass die zusätzliche Richtung in ihrem Bild liegt. Ihre Slotprojektion zwingt dann **alle** Slots in diese Farbe. Neben (1) gilt β_c ≤ κ₀−3+s_c mit s_c Slots dieser Farbe, da T je Farbe mindestens drei Gruppen trifft.

[N] Gezählt werden Auswahlen je Maskenvertreter mit Slotmenge, vor der Breitenwahl und danach mit diesen Schranken. Keine Vierermenge besteht den Paartest. Im letzten Feld ist stets m = 14 und genau eine Farbe verfehlt den Test für d_c = 0.

| u | s | alle Paare möglich | nach Schranken | nach §4 |
|---|---|---:|---:|---:|
| 0 | 2 | 16136 | 282 | 0 |
| 0 | 3 | 3276 | 94 | 0 |
| 1 | 2 | 3061 | 9 | 0 |
| 1 | 3 | 430 | 3 | 0 |

## 4. Eine gemeinsame Fehlerliste für die abhängigen Gruppen

[H] Sei c die Farbe mit d_c = 1. Ihre einzige Rechtsrelation ist nach Wahl von Basen die Summe je eines Basisvektors aus den Gruppen einer Punktmenge S. Diese enthält die Slotpunkte und hat mindestens drei Elemente, denn zwei gleiche Rechte verschiedener Gruppen widersprechen f(1) ≤ 1. Wähle einen Slotpunkt b als Pivot. Ersetze seinen Vektor durch die Summe der anderen Relationsvektoren. Alle übrigen Koordinaten außerhalb der Relation sind wie in §1 zu behandeln.

[H] Auf der Relationskoordinate bei r ∈ S ohne b darf jeder Fehler in ⟨r,b⟩ liegen. Dabei ist für **jeden Eintrag** der Fehlerliste der Koeffizient von b für alle r derselbe. Er ist der Koeffizient des entfernten Basisvektors in einer Darstellung dieses Fehlers in B_c. `local.table` gruppiert die möglichen Bitwörter nach diesem ganzen Koeffizientenwort. Nur gemeinsame Wörter aller Tabellen kommen in Frage.

[H] Für h(l) speichere 0 bei Zugehörigkeit zu ⟨r⟩, 1 bei Zugehörigkeit zu b+⟨r⟩, sonst 2. Bei konstant 0 oder konstant 1 ist h(l) im Relationsblock rein, im zweiten Fall unter Hinzunahme des Pivotvektors. Sichtbarkeit im Block verlangt also 2 oder verschiedene Werte. Wir erlauben sogar verschiedene Zeilen derselben Tabelle als Zeugen verschiedener Werte und für jedes Label ein eigenes gemeinsames Koeffizientenwort. Jede sichtbare Klasse, die §1 nicht darstellen kann, muss diesen schwächeren Test bestehen.

[N] `local.possible` probiert sämtliche Obermengen der Slotpunkte. Keine besteht. Ohne den letzten Test bleiben 376 bzw. 12 Auswahlen als Gegenprobe. [H] Damit ist der Fall mit einer Inaktivrelation geschlossen. Insbesondere musste keine zusätzliche Gleichung auf dem ganzen formalen Rechtsraum geraten werden.

## 5. Zwei Ω als Referenzen

[H] Hier ist u = 2. Die Kerne haben bis auf Farbwechsel Typ (4,0,0) oder zwei verschiedene Geraden und einen Nullraum. Im zweiten Fall wähle, falls beide Kernlabels vorkommen, diese als Referenzlabels. Sonst kommt genau eines vor, da die aktiven Labels D aufspannen. Wähle es zuerst und das dritte, überall sichtbare Label als zweites. Die Wahl der Referenzen ändert die Klassenrechnung nur durch Basiswechsel. Es ergeben sich die drei Zeilen aus AK §3, bei (1,3,0) ausschließlich mit Labels 1 und 2. Die zwei verschiedenen Nichtnullformen sind unabhängig und können auf die Bitmasken 1 und 2 gebracht werden. Anders als bei Y ist kein linker Punkt vorab fixiert.

[H] Für höhere Punktrelationen liegt der äußere Gruppenraum jetzt bei Dimension β+ρ′. Der Kern seiner Rechtssumme hat Dimension m−3+ρ′. Die κ₀ Tripel haben daher mindestens 6−n−ρ′ unabhängige Relationen. Wegen Mindestgewicht neun brauchen zwei, drei bzw. vier unabhängige Relationen mindestens 14, 17 bzw. 19 Stellen (Griesmer, auch durch wiederholte Restcodebildung an einem kürzesten Wort). Daraus genügen folgende schwache Mindestwerte für ρ′.

| n | 0–2 | 3, m ≤ 13 | 3, m = 14 | 4 | ≥ 5 |
|---|---:|---:|---:|---:|---:|
| Mindestwert | 2 | 2 | 1 | 1 | 0 |

[H] Beispielsweise hätte man bei n = 2 und ρ′ ≤ 1 mindestens drei Relationen auf höchstens 15 Stellen. Bei n = 1,0 wären es mindestens vier auf höchstens 17. Für n = 3 und m = 14 lässt die Länge 14 gerade zwei Relationen zu. `two.bounds` verteilt nur den Mindestwert auf die Farben. Je Farbe wird in (1) das Maximum aus dem doppelten zugeteilten Wert und dem Sichtbarkeitspreis aus §1 eingesetzt. Jede größere Verteilung verschärft die Schranke.

[N] Bei 96 Referenzwahlen liefert K6 folgende Anzahlen. Die letzte Spalte zählt je Breite, in der Reihenfolge 12,13,14.

| n | Auswahlen | nach (1) und Sichtbarkeit |
|---|---:|---|
| 0 | 96 | 0,0,0 |
| 1 | 1272 | 0,0,0 |
| 2 | 8268 | 0,0,0 |
| 3 | 34608 | 0,0,0 |
| 4 | 103236 | 0,0,0 |
| 5 | 230664 | 0,64,64 |

[H/N] Die letzte Zeile hat stets d_c = 0, denn schon bei null ist die Summe der unteren Grenzen gleich β und jede Lücke erhöht sie. Je 32 Auswahlen liefern bei 13 die Tripel (8,7,8), (8,8,7), bei 14 entsprechend (9,7,9), (9,9,7). Keine der 1408 Erweiterungen um einen sechsten Schlüssel besteht. Dies reicht für alle größeren n, weil jede Teilwahl mit denselben Referenzen die notwendigen lokalen Bedingungen und (1) erbt. Die verwendete Kernnormalisierung bleibt bei festgehaltenen Referenzen gültig.

[H/N] Damit bleibt κ₀ = m−2 und ρ′ = 0. Wie in AK §§3–5 erzeugen die Inaktiven J mit einer Relation. Es fehlen höchstens ein Slot und bei einem Slot reicht keine Auswahl zum vollen Rang mit fünf Schlüsseln (`two.run`, `slot`). Ohne Slot gilt die exakte Präsentation aus AK §4. Für alle verbliebenen Auswahlen gibt `frame_bounds` in der Notation von AK §5 f = h = 0. Jeder Zusatz außerhalb des einfachen Trägers hätte aber mindestens ein freies Auslesefunktional, weil es bei γ ≥ 10 und m−3 ≤ 11 höchstens ein weiteres lokales Wort gibt. Man wählt das Funktional auf den zwei formalen Rechten des Zusatzes so, dass es gegebenenfalls den betroffenen Farbwert tötet. Mit der Rahmennormalen liefert es eine nichtverschwindende Form, die auf reinen und inaktiven Spalten null ist. Sie müsste auf den fünf aktiven Korrekturen eine nichtverschwindende Zeile geben. Das widerspricht f = 0.

[H/N] Bei 13 hat der einzige mögliche Trägertyp Größe neun statt elf. Bei 14 bleiben nur die 21 Bilder des Zwölfers. Deren β_c = 12 minus Punktzahl der Farbe ist nie das verlangte Tripel. Dies schließt u = 2 unter §1.

## 6. Grenze und Nachlauf

[H] Bei κ₀ = m−3, ρ′ = 0 ohne Relation ist I = J. Dann kann man zwar den Einzelslot wie oben ausschließen, doch es fehlen die Gruppenwörter von T. Die m−6 lokalen Wörter müssen keine festen Punktmengen treffen. Weder die obere Schranke aus §3 noch die Beschränkung auf eine einzige Rechtsabhängigkeit ist damit verfügbar. Für u = 0,1 bleiben außerdem höhere Punktrelationen und kleinere κ₀ außerhalb dieses Schlusses. Die Reduktion auf θ = 2 und eine Karte mit zwei verschiedenen Nichtnullformen bleibt Voraussetzung. Der Satz erfasst deshalb weder den ganzen nichtstraffen Teil noch den allgemeinen Sechzehner-Satz. Drei aufeinanderfolgende Ansätze ohne Fortschritt gab es nicht.

[N] Aus dem Repo-Stamm mit `sh erkundung/moonshots/astra-summenkern-vierzehn/run.sh`. Python ab 3.10, Standardbibliothek und POSIX-Werkzeuge, ein Prozess für die Rechnung zur Zeit. Das Skript nennt die vier importierten Dateien aus AK, liest keine weiteren Repo-Dateien außerhalb seines Ordners und vergleicht selbst mit [reference.txt](astra-summenkern-vierzehn/reference.txt). Im Abschnitt `relation` bezeichnet (s,0) den Paartest vor Breitenwahl, (s,m) die Kandidaten vor dem Pivottest. Die absichtlich geschwächte Variante lässt den Pivottest weg und muss Kandidaten liefern. Keine Fremdmodelle, keine Subagenten, kein Lean-Lauf.

[V] In Lean dürften (1), die kleine Kernnormalisierung und die Restcodegrenzen einfach sein. Für den Pivottest bietet sich zuerst eine abstrakte Aussage über den Quotienten nach einem einzigen Summenvektor an. Schwerer sind die Wahl kompatibler Gruppenbasen, der Übergang vom Träger zum Rechtsquotienten und die Vollständigkeit der Aufzählung mit Symmetrien. Die Prüflast der 230664 Auswahlen lässt sich vermutlich durch frühzeitige Auswertung von (1) auf Teilwahlen senken.
