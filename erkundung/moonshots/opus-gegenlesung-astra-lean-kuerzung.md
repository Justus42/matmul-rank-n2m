Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Astras Bericht „astra-lean-kuerzung“

Autor: Claude Code (Opus). Auftrag: [auftrag-opus-gegenlesung-astra-lean-kuerzung](auftrag-opus-gegenlesung-astra-lean-kuerzung.md). Gegenstand: [astra-lean-kuerzung.md](astra-lean-kuerzung.md) mit Ordner `astra-lean-kuerzung/`. Lesestand: `main` bei `c7d47f82d08d9aaa49f4d2cb6754178cc259dcd0`. Bezug: [Wegdatei](../weg-siebzig.md) §§1–4, [Restliste](../char2-allgemein/antigravity-restliste-siebzig.md).

Marken: [H] hergeleitet, [N] nachgerechnet, [Ü] übernommen, [V] vermutet. Alle Urteile gelten relativ zu den Eingängen, die Astra selbst als übernommen nennt. Diese Eingänge habe ich hier nicht neu gegengelesen, außer wo ausdrücklich gesagt.

## Teil 1: Urteil

| Nr. | Gegenstand | Urteil | Begründung in einem Satz |
|---|---|---|---|
| 1 | §1, J9 mit zwei Auswertungen: 7n ≤ 2R über F₄, Folgerungen 11, 32, 35, Transposition | **trägt mit Präzisierung** | Jeder Schritt lässt sich nachrechnen. Präzisiert werden die Lage der Blöcke in der Lean-Form, der Umfang von [N] und der kürzere Weg zur Transposition über ein vorhandenes Lemma. |
| 2 | §1, gemeinsame Reduktion und starke Induktion mit `lemmaS` | **trägt mit Präzisierung** | Die Schnittgrenze f(U) ≤ 2j−1−[m−j ∈ {1,2}] folgt aus `lemmaS`, R₂(1) = 6, J9 und der Minimalität. Die Eingänge E4–E6 fallen aber nur als *Hypothesen* weg, denn die Fälle m = 12 und 13 müssen im selben Beweis vollständig geführt werden. |
| 3 | §§3–5, fünf einfache Träger und vier Referenzbits für B40/B41 | **trägt mit Präzisierung** | Die Zählungen, die Maskentafel, die Trägerliste und die Rangtests lassen sich nachvollziehen, und der Lauf stimmt mit der Referenz überein. Ersetzt werden E51 (s = 1, u = 0), E47 (s = 0, u = 1) und die OHS-Endläufe aber nur in der gesättigten Lage κ₀ = 12, ρ′ = 0 und nur mit skalarer Keilkarte. Ob die Reduktion dorthin (E54 vor VIII, E41/E46) ohne die Läufe auskommt, habe ich nicht nachgelesen. |
| 4 | §2, Grad 1 für Annullatoren, Grad 2 für Gegenrichtungen (φ-Räume), τ-Test | **trägt mit Präzisierung** | Das Zertifikat ist beidseitig schlüssig, und der τ-Test entscheidet alle 2823 Räume positiv in genau eine Richtung. Die Vollständigkeit der φ-Liste und die Gleichsetzung mit K₀/K₁ in LÜ bleiben Eingänge. |
| 5 | §7, Teilsatz bei m = 15 (nur Teil 1) | **trägt mit Präzisierung** | Die Zählungen 17−d > 17−2d und 18 > 17 sowie die Rechtsdirektheit mit zwei Zusatzwörtern stimmen. Der Fall, in dem beide Zusatzwörter dieselbe Farbe haben, fällt unter die h-Schranke, steht so aber nicht im Text. Über den Sechzehner-Satz urteile ich nicht. |
| 6 | §6, Schätzung | **trägt** | Die Summen 83 und 167 stimmen, ebenso 72–142 ohne Reserve. Jeder Hebel hat ein Paket, und C₁₂ sowie 13.3 stehen als Arbeit weiter in der Tafel. |

### Lauf von `run.sh`

**[N]** Aufruf aus dem Repo mit `sh erkundung/moonshots/astra-lean-kuerzung/run.sh`, Python 3.13.18. Rückgabecode 0, Laufzeit 8,1 s Wandzeit (7,98 s Nutzerzeit). `diff -u reference.txt` ist leer, die Ausgabe stimmt also zeichengleich mit `reference.txt`. Beide Mutanten schlagen an („unsquared mutant rejected“, „mutant: three keys admit a full-rank slot“).

### Zu 1: J9

**[H]** Ich habe das Argument in der Lean-Form aus `lean/YangBounds/Basic.lean` nachgerechnet. Dort gilt `A * B = Σ (alpha k A * beta k B) • coeff k` mit A vom Format 2×2 und B vom Format 2×n. Ein Produkt hat Linksdaten (p,q) ∈ (F₂²)² für die beiden Spalten von A und Rechtsdaten (x,y) ∈ (F₂ⁿ)² für die beiden Zeilen von B. Die Strukturabbildung des Ausgaberaums E = F₂² ⊗ F₂ⁿ (dim 2n) landet in den Blöcken p⊗x und q⊗y. Astra schreibt τ(v) = (0,v,v,0), also in den Blöcken p⊗y und q⊗x. Das ist nur die Vertauschung x ↔ y. In der Lean-Form nimmt man deshalb (p+sq) ⊗ (y+sx) statt (p+sq) ⊗ (x+sy). Sonst ändert sich nichts.

Die Schritte im Einzelnen, mit s² + s = 1 in F₄:

1. φ = L ⊗ R mit L(p,q) = p+sq und R(x,y) = x+sy ist linear. Auf τ(v) liefern die beiden Blöcke s·v + s·v = 0. Also ist dim_F₄ φ(Spann) ≤ r − 2n, und der Annullator T ⊂ E*_F₄ hat Dimension mindestens 4n − r. **trägt**
2. Kernpaar von T² → X*_F₄, (t,t′) ↦ t₂ + t′₁: wegen Charakteristik 2 gilt t′₁ = t₂. Das Paar hat also die Zeilen (a,b), (b,c). Aus Pa+Qb = 0 und Pb+Qc = 0 folgt durch Multiplikation mit P bzw. Q und Addition P²a + Q²c = 0. Das ist eine Ringidentität. Nur dafür ist der Test auf 4⁵ Tupeln in `binary.py` ein Beleg. **trägt**
3. Frobenius: (p₁+sq₁)² = p₁ + s²q₁, weil p₁, q₁ ∈ F₂. Hier wird gebraucht, dass die Linksfaktoren binär sind. Das gilt über `ZMod 2` und nach Skalarerweiterung. Die Rechtsfaktoren müssen nicht binär sein. **trägt**
4. ψ = L′ ⊗ R mit L′(p,q) = p + s²q wirkt auf τ(v) als (s + s²)v = v. Also enthält ψ(Spann) ganz E_F₄. Daraus folgt (a,c) = 0, und mit P²b = 0 auch b = 0. **trägt**
5. Damit ist 2(4n−r) ≤ 2 dim T ≤ n, also 7n ≤ 2r. Für n = 3, 9, 10 ergibt das r ≥ 11, 32, 35 (⌈21/2⌉, ⌈63/2⌉, 35). Die Kette braucht ⟨2,2,9⟩ ≥ 31, und 32 reicht dafür. **trägt**

**[N]** `binary.py` prüft für J9 nur die Ringidentität aus Schritt 2 und verwirft deren unquadrierte Variante. Die Zeile „J9 ranks“ gibt nur ⌈7n/2⌉ aus und berechnet keinen Rang. Die Marke [H/N] in §1 ist deshalb für J9 im Wesentlichen [H].

**[Ü/H]** Transposition: ⟨3,2,2⟩ und ⟨2,2,3⟩ hängen schon durch gewöhnliche Transposition zusammen, (AB)ᵀ = BᵀAᵀ. Dabei bleibt die Ausgabe die Ausgabe, und der Weg über die Spurform und zyklische Permutation ist nicht nötig. In der Erkundung liegt dafür bereits `tensorRank_transpose : tensorRank K n p m = tensorRank K m p n` in `erkundung/format-npm/lean/paket-stapleton/PlusOneConsequences.lean`, Zeile 58. Mit p = 2 gibt es tensorRank K 3 2 2 = tensorRank K 2 2 3. Dort ist es Lean in der Erkundung, nicht im Hauptbaum. Das senkt das Übersetzungsrisiko, das Astra nennt („Faktorumordnung“). Es bleibt nur die Skalarerweiterung nach F₄, oder Astras Paarmodell über F₂.

**[H]** R₂(1) = 6: Abflachung an der Linkseingabe, deren sechs Einträge unabhängig sind. **trägt**

### Zu 2: Reduktion und Induktion

**[H]** `lemmaS` (`paket-k5-k7/K5Restrict.lean`, Zeile 415) gibt dim(V ∩ W3(ker L)) + 3j + R₂(m−j) ≤ r. Mit r ≤ 5m−1 und R₂(m−j) ≥ 5(m−j) folgt f(U) ≤ 2j−1. Für m−j = 1, 2 gilt R₂ = 6 bzw. 11 = 5(m−j) + 1, das gibt den Zusatzterm. Für die Schnittgrenze reicht r ≤ 5m−1. B-040 (geprüft, 24m+7 ≤ 5R) braucht man erst für die Gleichheit r = 5m−1 in der DIM-Rechnung. Für m = 12 bis 16 gibt B-040 tatsächlich r ≥ 5m−1.

**[Ü]** Vorhanden in der Erkundung sind `five_mul_le_rank` (k ≤ 9), `ten_rank_ge_50` und `eleven_rank : 55 ≤ tensorRank (ZMod 2) 3 2 11`, letzteres ohne Hypothese und ohne `sorry` im Paket `paket-e11-rang-drei` (Textsuche). Gebaut habe ich nichts. Damit ist m ≥ 12 für ein kleinstes Gegenbeispiel richtig.

**[H] Präzisierung.** Die Wegdatei nennt als Gebrauch von E4, E5, E6 in B24–B41 genau f₃ ≤ 5, f₂ ≤ 3 und f₁ ≤ 1, also die Schnittgrenze bei j = 3, 2, 1. Dieser Gebrauch wird durch die Induktionshypothese ersetzt. Die Induktion *entfernt* die 60 und die 65 aber nicht. Ein kleinstes Gegenbeispiel bei m = 12 oder 13 muss im selben Beweis ausgeschlossen werden, mit den Profilen aus DIM 12 und DIM 13 (C₁₂, 13.3 einschließlich π′ = 4 über ⟨2,2,9⟩). Das sagt Astra selbst („C₁₂ und die nichtstraffen Fälle bei 13 bleiben Arbeit“). Die Kopfzeile „55 als vorhandener Lean-Satz“ trifft nur auf die 55 zu. Eingespart werden die Umwege (Erben von n, Ersatzannahmen, Sonderabstieg zum 64er), nicht der Inhalt der 60 und der 65.

**[N]** Die DIM-Parametrisierung m−8 = 2g+3t+h*, n = 3+g+t stimmt laut Lauf für 10 ≤ m ≤ 15 mit den beiden DIM-Gleichungen überein. Die Folgerungen g = 0 bis 15, d > 0 bei t = 2 bis 15 und d = 0 bei t = 1 erst ab 13 rechne ich aus 6n ≤ 2m−1−g nach. **trägt**

### Zu 3: §§3–5

Einzelpunkte, alle [H], soweit nicht anders markiert:

- **Dimensionen.** 3κ−β = m−3 lokale Dimensionen. Der Quotient hat Dimension 2κ − (m−4) = m und passt damit zu X. Es gilt γ ≤ m−3, weil jede getroffene Gruppe ein eigenes lokales Wort liefert. **trägt**
- **Eine Relation.** Für zwei unabhängige Relationen gilt |M₁|+|M₂|+|M₁+M₂| ≤ 2|M₁ ∪ M₂| ≤ 2κ₀ ≤ 26 < 27. Das trägt, solange Satz D (Gewicht ≥ 9) gilt, und der ist übernommen. **trägt**
- **s ≤ 1.** Mit j = m−s ist β−s > 2j−1 genau bei s ≥ 3. Bei s = 2 ist β−2 = 2m−5 > 2m−6, und dafür wird [m−j ∈ {1,2}] gebraucht, also R₂(2) = 11 aus J9. Diese Abhängigkeit von J9 steht im Bericht erst in §7 ausdrücklich. **trägt mit Präzisierung**
- **Maskentafel.** Die drei Zeilen für K ergeben sich aus den Bedingungen K₀ ∋ 1, Kerne paarweise schneidungsfrei und Dimensionssumme zwei. Bei (1,3,0) liegt das Label 2 in keinem Kern, daher gibt es dort nur u = 1. Die Werte von w folgen aus w_c(K_c) = 0 und Σw_c = 0. `masks` setzt genau das um: a ∈ {2,4,6} verschwindet am Punkt 1, und a ≠ b. **trägt**
- **Trägertypen (§4).** Jede Farbe trifft mindestens drei Punkte, denn durch zwei Punkte gehen höchstens 3+3−1 = 5 Geraden. Höchstens sechs Punkte je Farbe ergeben sich aus γ ≤ 12. Die Farbsymmetrie in `support.py` ist zulässig, denn p⊗y + q⊗x ist modulo der reinen Pfadtensoren null, die Kreuzklasse hängt also nicht von der Farbwahl ab. Der rohe K4-Test ist eine notwendige Bedingung, denn „abhängig bleibt abhängig“. Die Liste der fünf Typen ist danach vollständig, relativ zu Satz D (sechs Geraden) und zur Reduktion auf eine Menge T. Diese Reduktion ist ein Basiswechsel unter gleichem Linksrahmen und trägt. **trägt**
- **Zusätze (§5).** Ein freier Zusatz gibt zwei unabhängige Zeilen in (F), also f ≥ 2. Drei einfach gebundene geben h ≥ 3, weil unabhängige Funktionale im Annullator unabhängige Zeilen auf den fünf Spalten liefern (die Kreuzklassen bilden eine Basis von E/Bᵉ). Daraus folgt: bei m = 12 nichts, bei m = 13 nichts, bei m = 14 nur der Zwölfer ohne Zusatz. Die Fallliste in `check.py` (nur `orbits[12]` bei m = 14) passt dazu. **trägt**
- **[N] Zahlen.** 28/8 und 288/15 Masken, die Schlüsselzahlen 3 bzw. 2 < 5, 1883 und 84 Kombinationen, 1768 und 60 unsichtbar, Rang ≤ 3 bzw. 0: alles wie in `reference.txt`.

**Präzisierung zur Reichweite.** Der Ersatz gilt nur unter den Hypothesen 1–4 des Satzes in §3, insbesondere κ₀ = m−2 = 12, ρ′ = 0, g = 0, θ = 2 und eine skalare Keilkarte mit zwei verschiedenen Nichtnullnormalen. Das passt zu den Einträgen der Wegdatei: E51 gilt bei κ₀ = 12, ρ′ = 0, s_* = 1 (B40, u = 0), E47 bei κ₀ = 12, ρ′ = 0, u = 1, s_* = 0 (B41). Ob die Stellen, an denen E51 (x.3 VIII §2.3) und E47 benutzt werden, die Keilkarte ohne die Schranke κ₀ ≤ 11 aus denselben Läufen erreichen, hängt an E54 vor VIII und an E41/E46. Diese Stellen habe ich nicht gelesen. Die ungesättigten Teile von B40/B41, die 74 Restkarten aus XIII, J14, die 1020 Karten und die 28 Bäume bleiben, wie Astra schreibt.

### Zu 4: §2

- **Schlüssigkeit [H].** Jede Lösung von Pw = … muss w·h = 0 für jedes rechte Annullatorpolynom h erfüllen. Mit nur einem Teil der Annullatoren (Grad ≤ 1) erhält man also einen Oberraum. Der Nachweis Σf_iP_i = gw mit g ≠ 0 gibt den Unterraum. Stimmen beide überein, ist der Raum bestimmt. Die Kodierung mit Verschiebung (`signatures + [v << 1 …]`, Schrittweite degree+2) gibt die Gleichungen für w = w₀ + zw₁ richtig wieder. **trägt**
- **„Immer K₀ = 0“ [N].** Das ist im Programm Abbruchbedingung und kein eigener Befund: bei Grad 1 wird nur abgebrochen, wenn K₀ = 0. Die eigentliche Aussage ist, dass der Lauf für alle 1890 Räume ohne `AssertionError` bei Grad 1 endet und kein Raum schon bei Grad 0 endet. **trägt mit Präzisierung**
- **τ-Test [H/N].** Die Zahl der echten nichttrivialen Unterräume von F₂⁶ ist 63+651+1395+651+63 = 2823 = 868+1955. Die Zusicherung `dependent != full` heißt: jeder Raum hat genau einen positiven Zeugen, entweder eine linke Relation bis Grad 2 oder den Durchgriff auf alle drei Einheitsvektoren. Das ist eine vollständige Entscheidung ohne Gradlücke. Die Filter auf 189 habe ich nicht mit E31 abgeglichen. Die Zahl 189 stimmt mit der Zahl in der Wegdatei (E31, LÜ §2.3) überein. **trägt**
- **Grenze.** Die Vollständigkeit von `phi-spaces.txt` und die Gleichsetzung der Größen (dim K₁, Überlappung) mit den Bedingungen in LÜ §§1–4 sind Eingänge und nicht Teil dieser Rechnung. Das sagt Astra selbst.

### Zu 5: §7, Teilsatz bei m = 15

**[H]** Nachgerechnet habe ich:

- 12 = m−3 lokale Dimensionen. Bei γ = 10 ergibt das den Neuner mit vier Zusätzen und zwei weiteren Wörtern.
- 27−10−d = 17−d reine Pfade gegen einen Rechtsrang von höchstens 18−(9+d) = 9−d. Der Widerspruch 17−d > 17−2d gilt für d ≥ 1.
- Nach der Zusammenfassung 30−12 = 18 reine Pfade gegen höchstens 9. Der Widerspruch ist 18 > 17.
- Das Summenlesen zweier doppelt getroffener Zusätze mit gleichem Rahmen tötet beide Wörter, weil jedes Wort an beiden Stellen den Koeffizienten 1 hat. Die zwei Formen (x und y) haben dieselbe Normale, also gilt f ≥ 2.

**Präzisierung.** Der Text behandelt nicht ausdrücklich den Fall, dass beide Zusatzwörter in derselben Farbe liegen. Dort ist jeder Zusatz nur in einer Farbe gebunden, und vier Zusätze geben vier unabhängige Zeilen mit getöteter Farbe, gegen h ≤ 2. Dieser Fall ist also schon durch den Satz „sonst liefern mindestens drei Zusätze …“ erfasst, sollte aber genannt werden.

**[Ü]** Die Gleichheit β_c = 13 − n_c − [Wortfarbe] in `extensions` und die 16 Fälle in `exact.py` habe ich nur über den Lauf nachvollzogen. Die Herleitung dieser Gleichheit habe ich nicht unabhängig geführt. Der Teilsatz steht unter den ausdrücklichen Hypothesen aus §3 (θ, Gruppen, skalare Karte). Er sagt nichts über κ₀ = m−3, u = 2 oder die allgemeine Verdrehung.

### Zu 6: Schätzung

**[N]** 2+6+13+15+11+22+3+11 = 83 und 4+12+23+27+23+47+6+25 = 167. Ohne Reserve ergibt das 72–142. Die Pakete passen zu den Hebeln: J9 in der ersten Zeile, §2 in B4–B23, §§3–5 in 13.3/B24–B41 (4–9), die Induktion im Zusammenbau. C₁₂ und 13.3 bleiben als eigene Arbeit stehen. Das stimmt mit der Präzisierung zu Punkt 2 überein.

### Schlusszeile

**Entfällt R1?** Ja, relativ zu dieser Gegenlesung: J9 gibt ⟨2,2,10⟩ ≥ 35, ⟨2,2,9⟩ ≥ 32 und über `tensorRank_transpose` R₂(2) ≥ 11 ohne die Lesart Hopcroft–Kerr. Einen Status setzt diese Datei nicht. **Kürzer fassen lassen sich danach:** B24, B30, B31 (J9 direkt); alle B24–B41 bei der Schnittgrenze (Induktionshypothese statt E4–E6 als Hypothese); B40 und B41 im gesättigten Teil mit skalarer Keilkarte (§§3–5 statt E51, E47 und OHS-Endläufe); B12, B19, B21, B22 bei den φ- und τ-Tests (§2).

## Teil 2: Was sich ergibt (vermutet)

1. **[V]** J9 lässt sich in Lean ohne F₄ fassen. Man schreibt dafür die Paare (Re, Im) als F₂-Koordinaten und die Frobenius-Zeile als lineare Identität auf F₂². Zusammen mit `tensorRank_transpose` wären das eher 1–3 als 2–4 Sitzungen.
2. **[V]** Der Satz in §3 ist in m parametrisiert (12 ≤ m ≤ 15). Die gesättigte H6-Lage könnte deshalb in der Induktion als *ein* Lean-Satz für alle Breiten stehen statt als Einzelfall bei 14. Die Breiten 12 und 13 fallen dort schon durch die Zählung γ ≤ m−3.
3. **[V]** Der beidseitige F₂(z)-Rangtest aus §2 ist als Dichotomie formuliert (Relation oder Durchgriff). Er könnte die Auswertungen in GF(128) bei B12/B19/B21 als allgemeines Lemma ersetzen, ohne Hermite-Interpolation.

## Gelesen, Verbrauch

Gelesen: `CLAUDE.md`, die Gliederung von `PROTOKOLL.md` (Überschriften), Astras Bericht ganz, alle sieben Dateien im Ordner `astra-lean-kuerzung/`, aus der Wegdatei §1, §2.1, die Zeilen zu E31, E41–E54, B19–B22, B39–B41 und §§4.3–4.4 samt Schlusszeile, aus der Restliste die Stellen zu R1, aus `STATUS.md` nur die Zeile zu B-040 (per Textsuche), außerdem die Aussagen von `lemmaS`, `five_mul_le_rank`, `ten_rank_ge_50`, `eleven_rank`, `binary_moving_frame`, `BilinearAlgorithm` (`lean/YangBounds/Basic.lean`) und `tensorRank_transpose`. Nicht gelesen habe ich die Berichte hinter E41, E46, E47, E51, E54, LÜ, OHS und FA. `LOG.md` habe ich nicht gelesen. In `versuche/` liegt zu J9 und zu diesem Gegenstand nichts.

Verbrauch: ein Rechenblock (`run.sh`, 8 s), keine Subagenten, kein Fremdmodell, kein Lean-Lauf. Ins Projektgedächtnis habe ich nichts geschrieben.
