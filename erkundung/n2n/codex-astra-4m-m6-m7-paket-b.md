Außerhalb der Stufen, ungeprüft, kein Status.

# Astra 4m, Paket B – Scheibenzustände bei m = 6 und 7

- **Hergeleitet, relativ zu den Eingängen.** Je 24 der 29 Zustände fallen. Die zehn übrigen stehen am Schluss.
- **Hergeleitet (§3).** Bei einer Kerndimension lässt sich die reparierte Wurzelzählung durch Auswertung am Annullator des gemeinsamen Dreiraums verschärfen.
- **Hergeleitet (§5).** Auch die Hyperebene bei m = 7 und l = 8 lässt sich bis auf einen Zustand behandeln. Die lineare Faser darf sich mit z bewegen.
- **Offen.** Insbesondere bleibt bei l = 9 der Zweig t = 3. Es liegt keine Zerlegung vor.

## 1. Geltungsbereich

**Übernommen (Git).** Erster Commit der ersten Elternlinie von main mit dem Auftrag und Basis dieses Zweigs ist `ebfd77d1dc667b065d3607f30b0732baaf0480ea`. Umfang nach `opus-vorsortierung-4m-m6-m7.md` §5 samt Programm (O). Regeln 3, 5–7, 9, 11, 15 aus CLAUDE.md und Versuchsverzeichnis, insbesondere V-R4M*. Die Markierung gilt jeweils auch für nachfolgende Formeln und Tabellen im Absatz.

**Übernommen.** Notation aus O §1, `codex-astra-rest-4m.md` (A) §1 und `chatgpt-4m-paket-a8-2.md` (A8) §3, analog A9. Über algebraisch abgeschlossenem k und F = k(z) gilt Δ = 1, dim X = 4, dim Y = m. Die Originalzeilen sind (Aᵢ+zCᵢ)⊗(Bᵢ+zJᵢ). SN gibt volle Auswertung an jedem Nichtnullvektor, B4 insbesondere W(CB) = I. Für den Zeilenraum R_z der Dimension m+l heißen konstanter Teil und konstante Hülle Rᶜ und R⁺, e = dim R⁺ − m − l ≥ 1. CS gibt für eine konstante Ebene Z in S^⊥ mit U = Z^⊥, G = R_z ∩ (U⊗Y*), g = l−q

    R_z = Rᶜ + G,   dim G = g,   dim J₀ = 2q−m.

**Übernommen (A8 §3, A9 §§3–4, `chatgpt-4210-schlupf-eins.md` §3.1, kurz E1).** Bei γ = 0 ergänzt eine Originalzeile Rᶜ, also e ≤ 2 und bei dim S = 1 sogar e ≤ 1. Bei γ = 1 ergänzt der Funktionalraum R_I des Ausnahmeblocks, dim R_I ≥ 2, R_I ⊆ S⊗Y*. Bei dim S = 2 liegen auch die Originalprodukte des Blocks in G und ihre linken Faktoren spannen S. RP gibt konstanten rechten Träger von G. Bei q = ρ gilt G ⊆ U⊗J₀ (VZ). Ein konstanter Behälter der Dimension c in U⊗Y* für G gibt e ≤ c−g (CT, `opus-rest-4m-m9.md` §2.3). Tatsächlich ist R⁺ die Summe von Rᶜ und der Hülle von G, deren Schnitt mit Rᶜ genau G ∩ Rᶜ ist.

**Hergeleitet (Kontrollumfang).** O setzt bei γ = 1 und dim S = 2 pauschal e ≤ 1 ein. Die zitierte Rechnung in `opus-rest-4m-runde3.md` §3 betrifft m = 9, g = 5 und einen Behälter der Dimension 6 (siehe `antigravity-neon-gegenlesung-opus-rest-4m.md`, Prüfpunkt 6). Ich verwende diese Verallgemeinerung nicht. Bei denselben 58 Zuständen kommen je zwölf Tripel (q,t,dim S) zurück. Die übrigen Vorfilter bleiben Eingänge. Zwei Argumente je nach Gruppe sind die Scheibenstruktur (§2) und die Wurzelzählung samt Wahl des Einschränkungsraums (§§3–5).

## 2. Scheibenstruktur

**Hergeleitet (CS, FR, Return).** g = 0 oder bei γ = 1 schon g < 2 widerspricht §1. Für s = 2 und dim S = 1 hat die konstante Dreierscheibe S^⊥ einen konstanten Rückkehrkern der Dimension mindestens zwei und höchstens ⌊m/3⌋ = 2 (E1 §2.1, FR-V). Also ist der volle Kern am Scheibenanker derselbe, seine Rückkehr konstant nach DC, und FR verlangt 8 ≤ m. Bei dim S = 2 und γ = 1 gilt dasselbe direkt durch RP und DC. Bei γ = 0 bleibt q = m−3. Wie in A §3 liegt D(v) für 0 ≠ v ∈ Z im konstanten T = Dᶜ(v) ⊆ N_v, dim N_v = 3, und entsteht durch eine Gleichung β auf T. Ein konstanter Zweikern ist unmöglich (FR). Also T = N_v, dim D(v) = 2 und die Koeffizienten von β sind unabhängig. Der Minorenschritt aus A §3 gibt am Anker mindestens q+1 = m−2, zugleich die Obergrenze ρ. A §2.1 verlangt 12−m ≤ 2, während 12−m = 6 bzw. 5.

**Hergeleitet (SPEC).** Bei q = ρ und l−ρ = 2t > 0 gilt G = U⊗B mit dim B = t nach `antigravity-rest-4m-m8.md` Lemma 1. Hier ist (t,g) = (1,2) oder (2,4). Wie dort Nr. 8–9 gibt bei γ = 0 die konstante Teildimension 2t−1 > 2(t−1) konstanten Träger, bei γ = 1 und dim S = 2 gilt RP, sonst liefert Kontraktion an S^⊥ außerhalb Z den ganzen Träger aus G ∩ Rᶜ. Damit wäre G konstant.

**Hergeleitet (V).** Bei γ = 1, dim S = 1 sei V = S^⊥, L = dim R_z|_{V⊗Y} − m ≤ l−2. Wie in `opus-rest-4m-m9.md` §5.1 gilt für den generischen Paarrang a in V und die Rückkehrdimension b dort

    2m−L < 2(2a−m+b) ≤ 2a ≤ 2ρ.

Bei m = 6, ρ = 4, l ≤ 6 ist links mindestens 8. Bei m = 7, ρ = 5, l = 8 ist links mindestens 8, also a = 5, b = 2. VAR ohne Schlupf und Scheibentransport wie ebendort zwingen den rechten Träger des Restriktionskerns in den Annullator eines 3b = 6 dimensionalen Raums. Der Kern hat dann Dimension höchstens 7−6 = 1, gegen mindestens zwei.

**Hergeleitet (GL).** Bei γ = 0, dim S = 1 und q = ρ = m−2 ist e ≤ 1. GL aus `opus-rest-4m-m9.md` §3 ergibt ρ⁺ ≤ ρ+e−1 ≤ m−2. HH (A8 §5.1) verlangt dagegen mindestens 5 bzw. 6.

### Kleine Ausnahmeblöcke

**Hergeleitet (Diagonal).** Bei γ = 1, dim S = 2 ist g = 2 unmöglich, und für g = 3 gilt e ≤ 2. Sei D der rechte Spann der Originalprodukte des Blocks, r seine Dimension, M ihr Produktspann. Dann r ≤ dim M ≤ g und R_I ⊆ S⊗D nach RP. Bei r = 1 füllt R_I bereits S⊗D, konstant nach RP für den Block (R_I ⊆ S⊗Dᶜ, A9 §4.2). Das widerspricht der Bewegung.

**Hergeleitet.** Ist dim M = r, so wähle Produkte mit rechten Basisvektoren. Jedes weitere Produkt benutzt nur Basisvektoren mit derselben linken projektiven Richtung, durch Koeffizientenvergleich. Damit zerfällt D direkt nach linken Punktklassen. Für h = φŴ auf dem Block, φ ∈ R_I, gilt h ⟂ P aus E1 §3.1. Die Summe der mit h gewichteten normierten Produkte verschwindet also getrennt je Klasse. In der ersten Paarung (F) dort trägt jede bewegte Klasse null bei, weil die proportionalen bewegten linken linearen Pencils konstante Vielfache sind und damit auch Cᵢ/aᵢ(v) klassenkonstant ist. Statische Klassen tragen nur im Spann ihrer Originalprodukte bei. Sind alle Klassen statisch, so liegt R_I in Rᶜ durch denselben Zweitschnitt wie in E1 §3.1 (die gemischte Auswertung auf jeder Syzygie verschwindet auf allen diesen Zeilen). Andernfalls liegt R_I im Spann von höchstens r−1 statischen Basisprodukten. Für r = 2 widerspricht das dim R_I ≥ 2. Für r = 3 müssen zwei solche Produkte R_I aufspannen. Jedes hat feste linke Richtung und linearen rechten Pencil, also wächst die Dimension beim Übergang zur Hülle um höchstens zwei insgesamt.

**Hergeleitet.** Es bleibt dim M > r ≥ 2, also g = 3, dim M = 3, r = 2. Dann G = M hat konstanten rechten Träger D nach RP und CT gibt e ≤ 4−3 = 1. Diese Rechnung verwendet keine Division durch zwei.

## 3. Zählung auf einer rechten Einschränkung

**Übernommen (A §§4–5, mit `opus-gegenlesung-astra-rest-4m.md` §4.3 und `antigravity-neon-gegenlesung-astra-rest-4m.md` Prüfpunkt 4).** Sei H ⊆ Y konstant, n = dim H, P = R⁺|_{X⊗H}, dim P = n+L. Für generisches konstantes v hat P_v (Kern der Auswertung) Dimension L. Die gemischten Klassen spannen modulo P nach B4, ihr Rang ist u = 3n−L. Für die nichtverschwindenden Klassen liefert die Nullstelle zᵢ des linken Pencils an v die Produkte pᵢ⊗dᵢ ∈ P_v mit pᵢ = aᵢ(zᵢ), dᵢ = bᵢ(zᵢ)|_H. Die Klasse ist Cᵢ⊗dᵢ modulo P. Sei d der rechte Rang und d+k die Dimension des Produktspanns, also k die Kerndimension bei zweiter generischer Auswertung. Dann

    d ≤ n,   d+k ≤ L,   u ≤ 3d−k,   k = 0 ⇒ u ≤ d.

Die dritte Schranke zieht die d+k Produkte im Raum der Dimension 4d ab.

**Hergeleitet (Verschärfung).** Bei k = 1 gilt

    u ≤ d + max(1, ⌊(L−1)/2⌋−1).

Im Fall I der Reparatur von Opus gilt schon u ≤ d+1. Im Fall II liegen b rechte Basisindizes auf der dortigen Geraden, außerhalb tragen die Klassen höchstens d−b bei. Auf der Geraden haben die Produkte Rang b+1, denn alle zusätzlichen Beiträge zum Kern liegen dort und benutzen nur diese b Basisrichtungen. Bei höchstens zwei verschiedenen Punkten auf der Geraden sind ihre Produktgruppen direkt, also tragen sie höchstens b+1 bei (ein Beitrag pro rechter Dimension am Punkt). Sonst liegen alle beteiligten Pencilebenen nach A §4.1 in einem festen Dreiraum U′. Die Klassen tragen darin höchstens 3b−(b+1) bei. Zusätzlich hat P ∩ (U′⊗H*) Dimension L nach SN am Annullator von U′. Darin liegen die b+1 Produkte im Kern an v. Die Auswertung an v hat aber auch Rang mindestens b. Denn für jeden beteiligten Index liegen alle Koeffizienten des eingeschränkten Originalprodukts in diesem Schnitt. Ihre Auswertungen spannen die rechten Koeffizienten, da Multiplikation mit dem nichtverschwindenden skalaren Polynom aᵢ(v) injektiv ist (dual durch Test an Vektoren aus H). Damit gehören alle dᵢ der Gruppe zum Bild. Es folgt 2b+1 ≤ L und die Behauptung.

**Hergeleitet.** Bei d+k = L ist P_v der Produktspann. Sein rechter Annullator der Dimension n−d ist der Rückkehrkern für P, denn die Auswertung an v ist surjektiv. Jede dieser Rückkehrrelationen gilt auch für R_z auf X⊗Y. Also n−d ≤ s. Die folgenden Grenzen erhält man durch Einsetzen, vollständig aufgezählt in roots.py. Ein Strich lässt diese letzte Bedingung weg.

| n | L höchstens | s höchstens | mögliche (L,d,k) |
|---|---|---|---|
|6|6|1|keine|
|6|7|0|keine|
|6|7|1|(7,5,2)|
|5|6|0|keine|
|4|5|0|keine|
|5|5|–|keine|
|4|4|–|keine|
|3|4|–|keine|

**Hergeleitet (Rand 7,5,2).** In dieser Zeile kann P keinen Block U⊗B mit beiden Dimensionen zwei enthalten. Es gibt nämlich einen konstanten Rückkehrvektor y ≠ 0 mit konstanter Rückkehr E:X → H. Auf allen Originalzeilen gilt bᵢ(E x) = aᵢ(x)bᵢ(y)/aᵢ(v) bei generischem v. Daher ist das Bild von P auf X⊗E(X) nach Rückzug symmetrisch. Es hat Dimension zehn nach Q10 aus `chatgpt-4m-paket-a8-1.md` §4. Genau genommen wendet man den dortigen Beweis auf den konstanten Quotienten mit Dualraum P an. Die Relation ist konstant, die Zeilenidentität gilt wie dort, und B4 auf X⊗H liefert nach einer konstanten Projektion Y → H wieder die Identität. FR gibt injektives E. Jede Form in B muss E(X) annullieren, da ihr Rückzug gleichzeitig proportional zu zwei unabhängigen linken Formen sein müsste. Der Block hätte Dimension vier im Kern der Dimension 6+7−10 = 3. Auch Q10 benutzt hier die Charakteristik-zwei-Fassung der Quelle.

## 4. Kleine Ränge und volle Produktblöcke

**Hergeleitet (Roots).** Bei m = 6, ρ = 4, l = 4 bleibt nur γ = 0, q = 3 nach CS. Hier L ≤ 6 für H = Y. Bei l = 5, γ = 0 gilt L ≤ 7, bei dim S = 1 sogar L ≤ 6. Damit greifen die ersten drei Zeilen aus §3. Bei γ = 1 greifen V, CS oder Diagonal.

**Hergeleitet (Container).** Bei m = 6, ρ = 4, q = 3, l = 6 ist g = 3. A8 §6.1 gilt mit dim N_v = 3 statt 4, denn Y = N_v ⊕ N_w, ρ−q = 1 und g > 2. Der rechte Träger ist konstant von Dimension zwei. CT gibt e ≤ 4−3 = 1, also e = 1 und die Hülle von G füllt den ganzen Viererblock. §3 mit L = 7 schließt dies aus.

**Hergeleitet (Container bei g = 2).** Bei l = 5, q = 3 bleibt γ = 0, e = 2. G enthält eine konstante Nichtnullform und die Zusatzzeile a⊗b. Für generisches v ∈ Z hat die konstante Form auf N_v nichtverschwindende Auswertung an generischem x, weil zwei solche N_v ganz Y spannen. Rang-eins-VAR (A8 §6.1) zwingt b|_{N_v} auf diese konstante Gerade. Daher haben die beiden konstanten Koeffizienten von b auf N_v zusammen Rang höchstens eins. Sie spannen global eine Ebene B wegen e = 2. Auf zwei generischen komplementären N_v,N_w liegt B also in der direkten Summe zweier Geraden und füllt sie aus. Die konstante Form hat alle rechten Werte in derselben Summe, wieder durch VAR an generischem x und Linearität. Somit ist G ⊆ U⊗B, und g+e = 4 widerspricht §3. VAR selbst ist der Minorschritt aus A §3 mit höchstens einer möglichen Rangsteigerung.

**Hergeleitet (Block).** Für l = 7, q < ρ, δ ≥ 1 gilt t = 1 und l−ρ = 2. Nach SJ (`opus-rest-4m-runde2.md` §3) liegt für generische Ebenen W′ ein W′⊗K in R_z, K eine Gerade in J₀. Bei m = 7 ist dim J₀ = 1, bei m = 6 ist sie zwei. Im zweiten Fall ist K unabhängig von W′ über F. Denn ein nichtnull Funktional auf X*⊗J₀, das den Schnitt mit R_z annulliert, existiert nach PR (4 > 2). Als Abbildung X* → J₀* hat es auf generischen Ebenen Rang höchstens eins, somit global Rang eins. Sein Bild bestimmt K (BT aus `opus-rest-4m-runde3.md` §3.1). Also X*⊗K ⊆ R_z.

**Hergeleitet.** Bei konstantem K enthält G zwei konstante Dimensionen von drei, also ergänzt höchstens eine Originalzeile Rᶜ und e ≤ 2. Für H = K^⊥ gilt n = m−1, L = 7+e−3 ≤ 6. §3 greift bei n = 6 und bei n = 5, s = 0.

**Hergeleitet (bewegtes K bei m = 6).** Setze H = J₀^⊥, n = 4. Die Einschränkung von G hat Dimension höchstens eins. Wähle einen konstanten linearen Lift von Z*⊗J₀ in Rᶜ (SJ Schritt d und CS). Seine Einschränkung auf X⊗H gibt eine Abbildung D nach U⊗H*. Auf Z*⊗K liegt ihr Bild in G|_H, denn der Lift unterscheidet sich von einem Element von X*⊗K nur um G. Falls D ≠ 0, ist dieses Bild nicht null, da K die konstante Hülle J₀ hat. Es spannt dann G|_H und hat Hüllendimension höchstens zwei, indem man einen festen linken Basisvektor mit nichtverschwindendem Bild nimmt und rechts beide Basisvektoren von J₀ einsetzt. Der Einschränkungskern in R_z hat Dimension mindestens 4+2−1 = 5 (vier Liftkoordinaten, höchstens eine Bilddimension und zwei Dimensionen in G). Somit dim P ≤ 13−5+1 = 9. Ist D = 0, verliert man mindestens 4+2 = 6 Dimensionen. Das eingeschränkte R_z ist modulo dem eingeschränkten Rᶜ höchstens eindimensional, also ergänzt höchstens ein Originalprodukt vom Grad zwei, und dim P ≤ 13−6+2 = 9. In beiden Fällen folgt L ≤ 5, gegen §3 bei s = 0.

## 5. Hyperebene bei m = 7, l = 8 (Fibre)

**Hergeleitet (e ≤ 2).** γ = 0 ist klar, bei γ = 1 entfällt dim S = 1 nach V. Bei q = 5 ist g = 3 und §2 greift. Bei q = 4 ist g = 4 und dim J₀ = 1. Im Ausnahmeblock existiert ein Originalprodukt a⊗b mit b außerhalb J₀, sonst läge R_I nach RP in S⊗J₀ und würde diesen konstanten Zweiraum ausfüllen. Für generisches v in Z ist b|_{N_v} ≠ 0. VAR mit ρ−q = 1 zwingt für generisches x alle Auswertungen von G auf N_v in dessen Gerade, damit für alle x. Zwei generische N_v,N_w spannen Y₀, also hat der rechte Träger Dimension höchstens 2+1 = 3. Er ist konstant nach RP, CT liefert e ≤ 6−4 = 2.

**Hergeleitet (Faser).** Über dem algebraischen Abschluss von F ist der generische Schnitt von R_z mit W′⊗Y* eine Hyperebene in W′⊗K mit dim W′ = dim K = 2 (SPEC-t, l−ρ = 3). Die generische Faserrechnung aus A §5 bis einschließlich der Dimensionsformel gilt unverändert über diesem Grundkörper. Sie benutzt nur lineare Gleichungen und die Einschränkung auf eine generische projektive Gerade. Es gibt also einen vollen Block X*⊗K₁ für eine Gerade K₁ oder einen Raum

    P_T = span{p⊗Tp},   Rang T = r ≥ 2,   dim P_T = 4r−r(r−1)/2.

Für die zweite Alternative genügt ein solches T über k mit P_T ⊆ R⁺. Tatsächlich sind Inklusion in R⁺ und Rang r durch Polynomgleichungen über k und einen nichtverschwindenden Minor beschrieben (Basisvektoren und Summen liefern die Kreuzterme auch in Charakteristik zwei). Die über der Erweiterung nichtleere Menge hat nach dem Nullstellensatz einen k-Punkt. Auf H = (im T)^⊥ gehen mindestens dim P_T Dimensionen verloren. Für r = 2,3,4 sind das 7,9,10, also bei dim R⁺ ≤ 17 die Paare (n,L höchstens) = (5,5),(4,4),(3,4). Alle fallen nach §3.

**Hergeleitet (Gerade).** Der Raum aller β mit X*⊗β ⊆ R_z ist nach PR höchstens eindimensional, also ist K₁ über F definiert, nach SJ Schritt d in J₀. Hat sie konstante Hülle von Dimension mindestens zwei, so enthält R⁺ einen vollen Block mit zwei rechten Dimensionen. Nach dessen Abzug gilt n = 5, L ≤ 17−8−5 = 4. Sonst liefert H = K₁^⊥ die Zahlen n = 6, L ≤ 7. Nur s = 1, e = 2 kann bleiben.

**Hergeleitet (q = 4).** Hier ist K₁ = J₀. Auf H = Y₀ hat G Bilddimension zwei, seine Hülle dort Dimension vier, da U⊗J₀ bereits in G liegt. Bei γ = 0 enthält das Bild eine konstante Nichtnullform (dim Gᶜ = 3) und die projizierte Zusatzzeile. Der Beweis von §4 für g = 2 greift auf Y₀ = N_v ⊕ N_w unverändert. Bei γ = 1 ist der rechte Träger des Bildes nach der ersten Rechnung in §5 konstant von Dimension höchstens zwei. Beide Male enthält P einen Viererblock, gegen §3.

**Hergeleitet (q = 5, γ = 1).** G enthält U⊗K₁ mit Kodimension eins. Nach Projektion rechts modulo K₁ ist das Bild eine Gerade. Mindestens ein Originalprodukt des Ausnahmeblocks hat dort nichtnull Bild, sonst projiziert auch R_I nach RP auf null und G wäre konstant. Alle derart überlebenden Blockprodukte haben dieselbe linke Richtung. Ist diese bewegt, so sind die betreffenden linken Pencils konstante Vielfache voneinander. Die erste Paarung (F) wie in §2 ergibt nach Projektion null für ganz R_I, da h die normierten Produkte annulliert und die übrigen Blockzeilen rechts verschwinden. Dann wäre wieder G konstant, denn G = Gᶜ + R_I und der Projektionskern in G ist vollständig konstant. Ist die Richtung statisch, wächst die Bildgerade beim Hüllenübergang um höchstens eins (linearer rechter Pencil), gegen e = 2.

**Offen.** Bei q = 5, γ = 0 fehlt im letzten Schritt die Paarung auf dem Ausnahmeblock. Ein beidseitig bewegtes Produkt kann modulo K₁ drei Koeffizienten liefern.

## 6. Reproduktion und Grenzen

**Hergeleitet.** Aufruf im Ordner `codex-astra-4m-m6-m7-paket-b/` mit Python 3, je Lauf unter einer Minute.

```bash
python3 -I branches.py > ausgabe.txt
python3 -I roots.py >> ausgabe.txt
```

**Hergeleitet.** branches.py liest das Programm von O, ersetzt für den zweiten Durchgang nur dessen e-Schranke durch diejenige ohne Sonderregel für dim S = 2 und ordnet die obigen Argumente zu. Ein Plus bezeichnet zurückgenommene Streichungen. roots.py zählt die ganzzahligen Bedingungen aus §3 unabhängig aus. Die Programme kontrollieren die Buchführung. Die geometrischen Schlüsse bedürfen der Gegenlesung, insbesondere Diagonal, die Verschärfung in §3 und der bewegte Lift in §4.

**Offen.** Beim ersten Rest fehlt ein Ausschluss von (L,d,k) = (7,5,2) ohne vollen Viererblock. Bei l = 6 bzw. 9 mit t = 2 bzw. 3 fehlen zwei Dimensionen zur Produktausfüllung, sodass eine generische linke Faser leer sein kann. Bei m = 6, l = 8 ist die Faserrechnung numerisch zu schwach (Versuchsdatei). Bei m = 7, l = 8 gilt der Rest aus §5. Die Tabelle nennt nur noch offene Zweige, Δ = 1, ε = 0, beide Werte einer Mengenangabe jeweils einzeln.

| m | (ρ,l,h,δ,s) | γ | q | t | dim S | Zahl |
|---|---|---|---|---|---|---|
|6|(4,5,10,1,1)|0|4|1|2|1|
|6|(4,6,11,1,{0,1})|0|4|2|2|2|
|6|(5,8,13,1,0)|0,1|3,4,5|2|1,2|2|
|7|(5,8,13,1,1)|0|5|2|2|1|
|7|(5,9,14,1,{0,1})|0|4,5|3|bei q = 4 beide, bei q = 5 nur 2|2|
|7|(5,9,14,1,{0,1})|1|4,5|3|1,2|2|
