Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: die Registerregeln von D3 §§5–6 und Fables Lemma D

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-opus-gegenlesung-register-und-lemma-d.md`.

**Lesestand:** `main` bei `21d7892` (Merge von Pull Request #1951), dem ersten Stand mit dem Auftrag.

**Kürzel.** Pfade ohne Präfix liegen unter `erkundung/moonshots/3213-fanokern/`.
- D3 = `chatgpt-13-3-pi-drei.md` mit den Programmen in `chatgpt-13-3-pi-drei/`.
- GK = `gegenlesung-13-3-pi-drei-kern.md` (D3 bis §4.1).
- GP = `gegenlesung-paarzahl.md`.
- SK = `chatgpt-straffe-kette-13-3.md`.
- B2 = `chatgpt-13-3-pi-zwei.md`, G2 = `gegenlesung-13-3-pi-zwei.md`.
- FA = `erkundung/a10-a12/fable-beweisarchitektur.md`.
- OF = `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` (Lemma F).
- RP = `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`.

Meine Programme und Ausgaben liegen in `opus-gegenlesung-register-und-lemma-d/`.

**Belegarten.**
- *Hergeleitet:* von mir Schritt für Schritt nachvollzogen oder neu hergeleitet.
- *Nachgerechnet:* mit eigenem Programm belegt.
- *Übernommen:* Eingang, den ich nicht nachprüfe. Ich beurteile nur den Anschluss.
- *Gelesen:* Programm gelesen und laufen gelassen, aber nicht neu geschrieben.

## Kurzantwort

1. **D3 §§5–6 tragen, ohne Korrektur.** Die Regeln folgen aus den Eingängen. Die Erzeugung lässt keine zulässige Zeile aus. Die Programme setzen die Regeln um. Dazu kommen vier Präzisierungen (P1–P4).
2. **`run.sh` läuft bei mir durch:** „Alle acht Referenzausgaben stimmen.“, Rückgabecode 0, 146 s.
3. **Nachbau einer ausschließenden Regel.** Ich habe den Breite-eins-Ausschluss (`one.py`) mit einem anderen Verfahren neu gebaut: Ich laufe über Unterräume des Produktraums, die τ(E) enthalten, nicht über Dualbasen. Ergebnis wie bei Dot: 339 Pfadräume, keiner enthält ein Y-Dreierpaket. Diese Regel schließt bei π′ = 3 alle Zeilen mit j = 12 und D_in = 22 aus. Sie trägt auch den Satz, dass B rechts ganz X spannt.
4. **Welche Regeln bei π′ = 3 Zeilen tragen** (nachgerechnet, eigene Zählung mit abschaltbaren Regeln):
   - die Budgets aus SK §2.2;
   - die b = 1-Regeln aus B2 §4;
   - die dichten Schnitte j = 10, 11, 12;
   - der markierte Neuner (eine Zeile).

   Die Breitenregeln und die Regel j + β − D_in ≥ 13 schließen bei π′ = 3 keine Zeile aus, die nicht schon anders fällt.
5. **Lemma D trägt.** Die Quelle ist FA §8 („Frobenius-Dreh“). Die Aussage lautet u = dim(S ∩ F^Ω) ≥ 3n − k_H, bei 13.3 also k_H ≥ 12 − u.
   - Der Beweis braucht nur Brent, binäre linke Faktoren, Charakteristik 2, λ₀,t ≠ 0 und κ ≠ 0 im bewegten Rahmen.
   - Er braucht **weder die 55 noch die 60, weder die Punktdirektheit noch C₁₂**, auch nicht Lemma S.
   - Er trägt an jeder Stelle, an der die 13.3-Kette ihn benutzt (π′ = 1 bis 5, u ∈ {0, 1}).
   - Nachgerechnet an sechs binären Verfahren in je elf Rahmen.

## Teil 1: Urteile

### 1. D3 §§5–6: Folgen die Regeln aus den gegengelesenen Eingängen?

Das Register entsteht in `budget.py` aus diesen Regeln. Ich nenne sie R1 bis R9.

| Regel | Inhalt | Quelle | Urteil | Begründung |
|---|---|---|---|---|
| R1 | κ₀ ≤ 11; bei κ₀ ≥ 11 ist j ≥ κ₀ | SK §2.2 | trägt (Anschluss) | **Übernommen:** κ₀ ≥ 12 bleibt nur bei π′ = 1. **Nachgerechnet:** Ohne R1 kommt bei π′ = 3 und π′ = 4 keine Zeile hinzu. Die Budgets allein schließen κ₀ ≥ 11 schon aus. |
| R2 | ⌈κ₀/2⌉ ≤ r_c ≤ κ₀, e = 0, D_in = Σ r_c | SK §2.2; D3 §1 | trägt | **Hergeleitet:** κ₀ ≤ 3w_c − r_c und w_c ≤ r_c geben κ₀ ≤ 2r_c. Jede inaktive Stelle hat einen Endpunkt je Farbe, also r_c ≤ κ₀. Zu e = 0 siehe die nächste Tabelle. |
| R3 | D_in ≤ min(3j − κ₀, β, f_j) | SK §2.2, Lemma S | trägt (Anschluss) | **Hergeleitet:** Die κ₀ Kreuzklassen sind in A ⊗ X′ unabhängig modulo dem Endpunktspann, also κ₀ ≤ 3j − D_in. Die Endpunkte sind reine Pfade, also D_in ≤ β. f_j stammt aus Lemma S (übernommen). |
| R4 | b ≥ κ₀ − D_in + j, 7b ≤ 3κ₀ − D_in, 6b ≤ 2κ₀ − j | SK §2.2 | trägt (Anschluss) | **Hergeleitet** für die erste Ungleichung, wie Fables R1: Bei e = 0 bildet φ die κ₀ Stellen in den Kern der Summation ab, und dieser hat Dimension D_in − j. Die beiden anderen Ungleichungen sind übernommen. b ≤ 1 folgt dann von selbst. |
| R5 | b = 1 nur bei κ₀ ≥ 9 und r_c ≤ κ₀ − 3; κ₀ = 9 nur mit j = 9, D_in ≥ 17; κ₀ = 10 nur mit j ∈ {10, 11}, D_in ≥ 19 bzw. 20 | B2 §4, G2 | trägt (Anschluss) | **Hergeleitet:** Eine markierte Relation braucht N ≥ 9 Stellen (Satz 2, FA §5). Bei κ₀ = 9 ist N = κ₀, also ist j die markierte Breite 9. Bei κ₀ = 10 und N = 9 fügt die eine weitere Stelle höchstens zwei rechte Richtungen hinzu, also ist j ≤ 11. Die Breiten (9, 17) und (10, 19) stammen aus `marked10` (B2 §4, übernommen). G2 hat `marked10` nur gelesen und laufen gelassen. Diese Regel schließt bei π′ = 3 36 Zeilen aus. |
| R6 | Kein reiner saturierter Schnitt bei j = 10, 11, 12 | D3 §5, Programme `one.py`, `two.cpp` | trägt mit Präzisierung (P1) | Siehe Abschnitt 3. |
| R7 | j + β − D_in ≥ 13 | D3 §§5–6 | trägt | **Hergeleitet:** Die D_in Endpunktpfade liegen über X′, und jeder weitere reine Basispfad fügt höchstens eine rechte Richtung hinzu. Dass B rechts ganz X spannt, folgt bei π′ = 3 aus β = 22 > f_11 und dem Breite-eins-Ausschluss. **Nachgerechnet:** Bei π′ = 3 ist die Regel redundant. Sie fällt immer mit R6 zusammen. |
| R8 | Markierter Neuner: π′ = 3, κ₀ = 9, j = 9, D_in = 17 fällt; π′ = 4 bei κ₀ ≤ 10 | D3 §5, `pi3marked.cpp`, `pi4marked.cpp` | trägt (gelesen) | Siehe Abschnitt 3. Bei π′ = 3 schließt R8 genau eine Zeile aus: (9, 9, (5,6,6), b = 1, 17). |
| R9 | Breiten: ⌈(κ₀ + r_c)/3⌉ ≤ w_c ≤ min(r_c, j), w_c + w_c′ ≥ j, ganze Breiten mit Summe ≥ 13 | SK §2.2; Astra über FA §4 | trägt | **Hergeleitet:** Die drei rechten Werte einer Ω-Stelle summieren sich zu null. Deshalb spannen je zwei Farben die inaktive Breite. Die ganze reine Breite ist 13, also ist Σ W_c ≥ 13. **Nachgerechnet:** Bei π′ = 3 und π′ = 4 schließt R9 keine Zeile aus. Die Regel formt nur die Signaturen. |

**Seitentupel (`sides`).** Hier steht das Ergebnis von D3 §§2–4.1, das GK gegengelesen hat. **Hergeleitet:** Die Fallunterscheidung in `sides()` stimmt Tupel für Tupel mit D3 §2 (t = 2 ⇒ Paketrang vier), §3 (π′ = 5), §4 und §4.1 überein. Bei π′ = 3 bleiben (0,0,1), (0,1,1), (1,1,1), bei π′ = 4 bleibt (0,1,1), bei π′ = 5 bleibt nichts.

**Der Filter e_c = 0 (D3 §1, Eingang von R2).**

| Schritt | Urteil | Begründung |
|---|---|---|
| Übertrag des Auswertungsfilters von π′ = 1 auf π′ ≥ 3 | trägt | **Hergeleitet:** Der Schluss aus SK §2.2 (gegengelesen für π′ = 1 und, als B2 §5, für π′ = 2 in G2) braucht nur dim ker ℰ ≤ 2, Lemma H, triviale Punktschnitte (f₁ = 1), f₅ = 9 und mindestens drei Rang-eins-Punktgruppen. dim ker ℰ ≤ 2 folgt aus Lemma D bei u ≤ 1, und u ≤ 1 gilt nach GK bei π′ ≥ 3. Die Zahl der Rang-eins-Gruppen ist mindestens 14 − D_c⁺ ≥ 14 − κ₀ ≥ 3 bei κ₀ ≤ 11. Nichts hängt von π′ ab. GP nannte diesen Übertrag noch vermutet. Für π′ ≥ 3 ist er damit hergeleitet. |

**Urteil zu „Folgen die Regeln aus den Eingängen“: trägt.** Übernommen bleiben die Budgets aus SK §2.2, Satz 2 (FA §5) und die markierten Breiten aus `marked10` (B2 §4).

### 2. Ist die Erzeugung vollständig?

**Nachgerechnet** (`regeln.py`): Ich habe das Register aus dem Text von D3 §6 neu aufgezählt, ohne `budget.py` zu benutzen. Das Ergebnis ist gleich:
- π′ = 3: 111 Zeilen, 388 925 Signaturen;
- π′ = 4: 88 Zeilen, 247 443 Signaturen;
- π′ = 5: keine Zeile.

Die Zeilenmengen sind gleich, nicht nur die Anzahlen.

**Hergeleitet (keine zulässige Zeile ausgelassen).** Ich habe die Schleifengrenzen von `base()` einzeln mit den Regeln verglichen:
- κ₀ läuft von 0 bis 11, j von 0 bis 13 (j = 0 nur bei κ₀ = 0).
- r_c läuft von ⌈κ₀/2⌉ bis κ₀, ungeordnet; die Regeln sind farbsymmetrisch.
- b läuft über das ganze Intervall aus R4.

Jede Streichung in `budget.py` ist eine der Regeln R1–R9. Keine Zeile wird von Hand gestrichen.

**Nachgerechnet (Last der Regeln, π′ = 3).** Wenn ich genau eine Regel abschalte, kommen so viele Zeilen hinzu:

| abgeschaltet | zusätzliche Zeilen | κ₀ der neuen Zeilen |
|---|---:|---|
| R1 | 0 | – |
| R4 (b-Budgets) | 183 | 2–11 |
| R5 (b = 1, markiert) | 36 | 6–10 |
| R6 (dichte Schnitte) | 22 | 7–10, alle mit j = 10 oder 11 |
| R7 | 0 | – |
| R8 | 1 | 9 |
| R9 | 0 | – |
| R6 und R7 zusammen | 36 | 7–11, dazu j = 12 mit D_in = 22 |

Die Grenze κ₀ ≤ 9 bei π′ = 3 (D3 §6) kommt also aus drei Regeln: R4, R5 und R6. Die Zeilen mit κ₀ = 10 und 11 fallen an R4, R5 und R6; bei j = 12 fällt R6 mit R7 zusammen. Bei π′ = 4 trägt R7 dagegen neun Zeilen (j = 12, D_in = 21). Dort stützt sich R7 auf das Zweipaketargument in D3 §5. Das habe ich nur mitgelesen.

**Urteil: trägt.** Die Erzeugung ist vollständig relativ zu den Regeln.

### 3. Setzen die Programme genau die Regeln um?

| Programm | Rolle im Register | Urteil | Begründung |
|---|---|---|---|
| `budget.py` | erzeugt die Zeilen | trägt | **Nachgerechnet:** stimmt mit meiner Aufzählung überein (Abschnitt 2). **Hergeleitet:** Die vier Zusatzfelder (`width12_cut_sides`, `theta`, `cut_loss`, `width_signatures`) streichen keine Zeile. |
| `one.py` | R6 bei j = 12, R7 bei π′ = 3 | trägt | **Nachgerechnet, unabhängig nachgebaut** (`breite_eins.py`, Abschnitt 4). |
| `two.cpp` | R6 bei j = 11 | trägt mit Präzisierung (P2), gelesen | **Hergeleitet:** Die fünf Paketmuster 111, 011, 012, 112, 123 sind genau die Bahnen der Tripel (t₀, t₁, t₂) ∈ (F₂²)³ mit höchstens einem t_i = 0 unter GL₂ × S₃. Die kanonische Wahl a < b < c durchläuft jeden dreidimensionalen Raum über K mindestens einmal, weil das Tripel (kleinstes Element, kleinstes außerhalb ⟨a⟩, kleinstes außerhalb ⟨a,b⟩) alle drei Abfragen besteht. Der Rangtest verlangt Rang genau 11. Das ist notwendig, weil jedes Rang-eins-Produkt mit Pfad in V′ in Π⁻¹(V′) liegt und Π⁻¹(V′) Dimension 11 hat. Der Vorfilter (mindestens zehn Produkte, mindestens vier Ω) ist bei κ₀ ≤ 10 und π′ = 3 erfüllt: Es gibt 20 − κ₀ ≥ 10 aktive Produkte und |Ω| − κ₀ ≥ 5 aktive Ω. |
| j = 10 (Prosa) | R6 bei j = 10 | trägt mit Präzisierung (P1) | **Hergeleitet**, siehe P1. |
| `pi3marked.cpp` | R8 bei π′ = 3 | trägt (gelesen) | **Hergeleitet:** Die Normierungen (vier Koordinatenpfade, fünfter reiner Pfad mit Träger 1–4, vier linke Formen des dritten Erzeugers) decken alle Fälle ab. Der Koeffizient des fünften Pfads ist über alle Koordinaten gemeinsam, die Vielfachen der Koordinatenpfade sind frei. Das entspricht B′. Der Vorfilter (mindestens sechs Paare aus Ω-Matrix und Klasse) folgt aus |Ω| − 9 ≥ 6 und der Eindeutigkeit der Paare (D3 §5, erster Absatz). Zur Faser siehe P3. |
| `onewide.cpp` | kein Zeilenausschluss, aber Seitentupel bei j = 12, D_in = 21 | trägt (gelesen) | **Hergeleitet:** Die Bedingungen „O ≥ 6 + u + d_Ω“, „dim D_Y = 3 − u“, Injektivität je Nullfarbe, ein Paket und Rang genau 7 sind notwendig. Rob ∪ {gewählte Y} liegt in Π⁻¹(V′), und die echten aktiven Produkte liegen in Rob ∪ {gewählte Y}. Bei O ≥ 6 + u + d_Ω ist κ₀ = 9 benutzt. Das Feld wird nur in κ₀ = 9-Zeilen gesetzt. Die Kappung min(1, ·) je Nullfarbe stützt sich auf D3 §4.1 (verschiedene Nullfarben der Zusatz-Y). Sie wirkt nur in (0,0,1), und dieses Tupel bleibt ohnehin stehen. |
| `pi4marked.cpp`, `pi4thin.cpp` | π′ = 4 | gelesen | Mitgelesen, nicht beurteilt. π′ = 4 gehört nicht zum Anlass. |

**Präzisierungen.**
- **P1 (Schnitt j = 10).** D3 sagt das nur knapp. Ausgeschrieben: Bei einem reinen saturierten Schnitt S mit dim S = 10 ist dim B′ = β − 19 ≥ 2. Nimm einen reinen Pfad P ⊗ x in B mit x ∉ S und setze S₁ = S + ⟨x⟩. Dann enthält V ∩ (A ⊗ S₁)³ die 19 reinen Pfade und P ⊗ x, hat also Dimension mindestens 20 = f₁₁ und damit genau 20. Dieser Raum ist rein, S₁ ist also ein reiner saturierter Schnitt der Breite 11. Die aktiven Produkte bleiben dieselben, also greift `two.cpp`.
- **P2 (`two.cpp`, Gültigkeitsbereich).** Der Vorfilter gilt nur bei κ₀ ≤ 10. R6 bei j = 11 streicht aber unabhängig von κ₀. **Hergeleitet:** Bei κ₀ = 11 und j = 11 gibt es keine Zeile, denn R4 verlangt b ≥ 2 und 7b ≤ 13. Die Streichung ist also nirgends zu weit.
- **P3 (Fasern in `pi3marked.cpp`, `pi4marked.cpp`, `pi4thin.cpp`).** Die Programme merken sich je Koordinate nur zwei Lösungen y (`rb`, `r2`). „Ein Punkt plus eine Basis ihrer Differenzen“ ist nur richtig, wenn die Faser höchstens Dimension eins hat. **Hergeleitet:** Für eine linke Matrix a = (p, q) ≠ 0 liegt path(a, ·) auf F₂² nie ganz in {0, reiner Vektor}: Bei p = 0 hat path(a, (0,1)) = (0, q, q) zwei Farben, bei q = 0 hat path(a, (1,0)) = (p, 0, p) zwei Farben, sonst hat path(a, (1,1)) = (p, q, 0) zwei Farben. Die Faser hat also höchstens zwei Elemente, und die Programme verlieren nichts.
- **P4 (Sprache in D3 §6).** „Der Zehnerrand und die k = 11-Zeilen fallen aus den dimensionellen Rahmenbedingungen und den reinen Schnitten“: genauer fallen κ₀ = 10 und 11 an den Budgets R4 und R5 und an den dichten Schnitten R6 (Abschnitt 2). Die Regel j + β − D_in ≥ 13 und die Breiten tragen bei π′ = 3 keine Streichung.

**Urteil: trägt mit den Präzisierungen P1–P3.** `two.cpp`, `pi3marked.cpp` und `onewide.cpp` habe ich gelesen und laufen gelassen, aber nicht neu geschrieben.

### 4. `run.sh` und der unabhängige Nachbau

**Nachgerechnet.** `PYTHONSAFEPATH=1 ./run.sh` in `chatgpt-13-3-pi-drei/` gab mit g++ 13.3 und Python 3.13 nach 146 s „Alle acht Referenzausgaben stimmen.“ und Rückgabecode 0 (`opus-gegenlesung-register-und-lemma-d/lauf-d3-run.txt`).

**Nachgerechnet, unabhängig nachgebaut** (`breite_eins.py`, 33 s). Gegenstand ist die ausschließende Regel „kein optimaler Pfadraum der Restbreite eins enthält ein Y-Dreierpaket“. Sie trägt R6 bei j = 12 und R7 bei π′ = 3.

- **Verfahren.** `one.py` läuft über Basen aus sechs einfachen Tensoren in B ⊗ C mit der dualen linken Basis. Ich laufe stattdessen über den Produktraum A ⊗ B = F₂¹².
  - τ(E) ist der Kern von Π (FA W1). Sechs unabhängige Rang-eins-Produkte bilden genau dann ein Verfahren, wenn ihr Spann R den Raum τ(E) enthält.
  - Ich durchlaufe alle dreidimensionalen Räume Q im Quotienten nach τ(E), die von Bildern von Rang-eins-Produkten erzeugt sind (206 209 Stück).
  - Ich behalte R = Urbild von Q, wenn die Rang-eins-Produkte in R ganz R spannen, und setze V = Π(R).
  - Π ist aus Fables Definitionen neu geschrieben (ℓ_c = A v_c, ρ_c = Bᵀ J v_c, J die Vertauschung).
- **Ergebnis.**
  - 339 Produktspanne, 339 verschiedene Pfadräume, wie bei `one.py`;
  - jeder Pfadraum ist ganz von reinen Pfaden erzeugt (reiner Rang 3), wie die Zeile „3 0 0 339“ bei `one.py`;
  - **kein** Raum enthält ein Dreierpaket (a,b,0), (a,0,c), (0,b,c) mit a, b, c = P·x, P·y, P·z, alle drei Pfade nichtnull;
  - kein Raum enthält auch nur zwei der drei kanonischen Y-Pfade an einem Punkt;
  - Positivkontrolle: Ein künstlicher Raum mit Paket wird erkannt.
- **Hergeleitet (Anschluss).** Ein Paket bleibt im Quotienten ein Paket mit nichtnullen Pfaden. Ein Y-Pfad, der im Quotienten null wird, läge in V ∩ (A ⊗ S)³ ⊆ B, wäre also nicht aktiv. `one.py` und mein Test prüfen alle Muster (x, y, z) ∈ F₂³. Damit sind auch Pakete erfasst, deren Komponenten im Quotienten teilweise verschwinden.

### 5. Lemma D: Quelle, Aussage, Beweis

**Quelle.** FA §8, „Lemma D (Frobenius-Dreh)“, von Fable. Die Texte der 13.3-Kette verweisen alle auf diese Stelle: SK §2.2, B2 §5, D3 §1, die Nebentupel-Berichte und GP §5. In FA §9.2 steht es als Kettenglied K14. Eine weitere Fassung habe ich nicht gefunden.

**Aussage (übernommen, Wortlaut FA §8).** Im bewegten Rahmen eines binären Verfahrens sei a^bin_k = λ^bin_k/λ₀ die linke Auswertung in der binären Außenbasis. Für eine lineare H-Relation Σ_k a^bin_k h_k = 0 mit h_k ∈ H sei U₀(h) = Σ_k (a^bin_k)² h_k. Dann gilt:
- U₀(h) ∈ S;
- U₀(h) verschwindet auf Y;
- h ↦ U₀(h) ist injektiv.

Also ist **u = dim(S ∩ F^Ω) ≥ dim K₁(H) = 3n − k_H.**

**Beweis.**

| Schritt | Urteil | Begründung |
|---|---|---|
| a^bin_k ist eine Linearkombination von a₀ = 1, a₁, a₂ mit konstanten Koeffizienten | trägt (Präzisierung P5) | **Hergeleitet:** λ_i = α_t(x_i vᵀ) mit x_i = S₀e_i, also λ^bin_k = Σ_i (S₀⁻¹)_{ik} λ_i. Die Koeffizienten liegen im Konstantenkörper. Darum gilt a^bin_k H ⊆ J (H = J ∩ a₁⁻¹J ∩ a₂⁻¹J), und der Relationsraum hat in beiden Basen dieselbe Dimension 3n − k_H. FA sagt nur „Linearkombinationen“. |
| U₀(h) ∈ S = JP₁ | trägt | **Hergeleitet:** (a^bin_k)² h_k = a^bin_k · (a^bin_k h_k) ∈ a^bin_k J ⊆ JP₁. Dazu braucht man weder die Relation noch Brent. |
| U₀(h) verschwindet auf Y | trägt | **Hergeleitet:** Auf einer Y-Stelle ist A_t = P ⊗ μ binär, also a^bin_{k,t} = c_t P_k. Wegen P_k ∈ F₂ ist P_k² = P_k. Dann ist Σ_k (a^bin_{k,t})² h_{k,t} = c_t · Σ_k a^bin_{k,t} h_{k,t} = 0. |
| Injektivität | trägt (Präzisierung P6) | **Hergeleitet:** FA beruft sich auf Lemma F (OF §1.1). Direkt geht es so: Multipliziere mit λ₀,t² ≠ 0. Weil α_t und e_k binär sind, ist (λ^bin_{k,t})² = α_t(e_k (v^{[2]})ᵀ). Summiert man Brent über t, erhält man κ · Σ_k e_k y_kᵀ = 0 mit h_k = J(y_k). Aus κ ≠ 0 folgt y_k = 0. Die Abbildung ist sogar auf ganz J³ injektiv, nicht nur auf dem Relationsraum. |
| u ≥ 3n − k_H | trägt | Folgt aus den drei Zeilen davor. |

**Nachgerechnet** (`lemma_d.py`, eigener Code über GF(2¹⁶)).
- Verfahren: sechs binäre Verfahren (Hopcroft–Kerr m = 5 bis 8, der 65er und der 69er für m = 13).
- Rahmen: je drei zufällige generische Rahmen und je acht Rahmen über den Teilkörpern GF(16) und GF(256), jeweils mit λ₀,t ≠ 0 und κ ≠ 0.
- Ergebnis in allen 66 Läufen:
  - U₀ ist injektiv auf J³ (Rang 3m);
  - an jeder Y-Stelle gilt (a^bin_k)² = c_t a^bin_k mit einem gemeinsamen c_t, an keiner Ω-Stelle;
  - a^bin_k H ⊆ J.
- Grenze: In allen Läufen ist K₁(H) = 0 (k_H = 3n). Die Ungleichung selbst ist dort also leer erfüllt. Für den Fall K₁(H) ≠ 0 steht nur die Herleitung. Ein binäres Verfahren mit k_H < 3n kenne ich nicht.

**Urteil: trägt, mit den Präzisierungen P5 und P6.**

### 6. Lemma D: Welche Eingänge braucht es?

| Eingang | gebraucht? | Begründung |
|---|---|---|
| Brent über dem Erweiterungskörper | ja | Injektivität. |
| linke Faktoren α_t binär, Charakteristik 2 | ja | Quadrieren der λ, P_k² = P_k. Die rechten Faktoren und C_t dürfen beliebig sein. |
| λ₀,t ≠ 0 für alle t | ja | Definition von a. Im bewegten Rahmen gilt das nach Lean `Moves.a0_ne_zero` (übernommen, OF §2.2). |
| κ = (v^{[2]})ᵀw ≠ 0 | ja | Im bewegten Rahmen automatisch (OF §2.2, hergeleitet dort). Ich habe den Schluss nachgelesen: κ ∝ v₁v₂(v₁ + v₂), jeder Faktor ist ein Polynom vom Grad ≤ 1 in z und verschwindet nicht identisch, weil die beiden Zeilen von T₀ unabhängig sind. |
| Definitionen H, S = JP₁, Ω/Y nach linkem Rang | ja | RP §0. SKs u ist dasselbe u (dieselbe Definition; GP §2: u = dim(K′ ∩ F^Ω), also rahmenunabhängig). |
| n = 4 bei 13.3 | nur für die Zahl 12 | Profil (4,0,1,0,2,4,0) aus der Lean-Profilliste (übernommen über `fable-beweisarchitektur-m13.md` §1). |
| R_F₂(⟨3,2,11⟩) = 55 | **nein** | Kein Einsetzen, kein Rang kleinerer Formate. |
| R_F₂(⟨3,2,12⟩) = 60 | **nein** | ebenso |
| Punktdirektheit | **nein** | Keine Punkt- oder Farbzerlegung der rechten Werte. |
| C₁₂ | **nein** | Lemma D ist ein Satz über ein einzelnes binäres Verfahren im eigenen Rahmen. FA §8 wendet es auf C₁₂ an, braucht C₁₂ aber nicht. |
| Lemma S, Lemma H, f_j | nein | – |
| Genericität des Rahmens | nein | Die Aussage gilt in jedem Rahmen mit λ₀,t ≠ 0 und κ ≠ 0. Generisch muss der Rahmen nur sein, damit n und k_H die Profilwerte sind. |

**Urteil:** Lemma D braucht weder die 55 noch die 60, weder die Punktdirektheit noch C₁₂ (hergeleitet).

### 7. Lemma D: Trägt es an allen Stellen, an denen es benutzt wird?

Jede Stelle benutzt k_H ≥ 12 − u in der Rang-eins-Basis, in der auch u abgelesen wird. Lemma D gilt für jedes binäre Verfahren in seinem eigenen bewegten Rahmen, also auch für diese Basis. u = dim(K′ ∩ F^Ω) hängt nicht vom Rahmen ab (GP §2). Dazu kommt k_H ≤ 3n = 12.

| Stelle | π′ | u | benutzt | Urteil |
|---|---|---|---|---|
| SK §2.2 (Auswertungsfilter) | 1 | ≤ 1 | k_H ≥ 11, Kern von ℰ ≤ 2 | trägt |
| B2 §5, G2 §5 | 2 | ≤ 1; bei u = 2 eigener Zweig | k_H ≥ 11; e > 0 verlangt u = 2 | trägt. Bei u = 2 gibt Lemma D nur k_H ≥ 10, B2 benutzt dort Lemma D nicht. |
| `chatgpt-13-3-pi-zwei-schluss.md` §1, G2 Teil 2 | 2 | 0–2 | dim ker ℰ ≤ 13 − (12 − u) = 1 + u | trägt |
| D3 §1, §3.2, §4, §4.1 | 3, 4, 5 | ≤ 1 (GK) | k_H ≥ 11, k_H = 12 bei u = 0, ℰ surjektiv | trägt |
| GP §5, GK §0 | ≥ 3 | ≤ 1 | k_H ≥ 11 | trägt |
| N011 (`chatgpt-13-3-pi-drei-null-eins-eins.md`), Zweig (0,1,1) | 3 | 0 | k_H = 12 | trägt |
| E111 (`chatgpt-13-3-pi-drei-eins-eins-eins.md`) | 3 | 1 | k_H ≥ 11 | trägt |

**Hergeleitet (Abgrenzung).** Rang ℰ = k_H ist nicht Lemma D. Diese Identifikation stammt aus SK §2.2 und OP Teil 1 („die drei rechten Urbilder zu (h, a₁h, a₂h) sind genau die Zeilen“). GK und G2 haben sie als Anschluss gelesen. Ich habe sie nicht geprüft.

**Urteil: trägt für alle π′ und u, an denen es benutzt wird.**

### 8. Gesamturteil

- **D3 §§5–6: trägt** unter den übernommenen Eingängen, ohne Korrektur, mit den Präzisierungen P1–P4.
  - Die Regeln folgen aus SK §2.2, B2 §4 und D3 bis §4.1.
  - Die Erzeugung ist vollständig.
  - `budget.py` setzt die Regeln genau um.
  - `one.py` ist unabhängig bestätigt.
  - `two.cpp`, `pi3marked.cpp` und `onewide.cpp` habe ich gelesen, laufen gelassen und auf ihre Abdeckung geprüft, aber nicht neu geschrieben.
  - Damit ist Opus' Vorbehalt V1 erledigt, bis auf diese drei Programme.
- **Lemma D: trägt.** Es ist ein kurzer, vollständiger Beweis aus Lemma F und den Definitionen. Es braucht keine der Zahlen 55 und 60, keine Punktdirektheit und kein C₁₂. Es trägt an allen Einsatzstellen der 13.3-Kette.
- **Was offen bleibt** (keines davon ändert ein Urteil):
  - `two.cpp` ist von niemandem neu gebaut. Diese Regel allein streicht bei π′ = 3 22 Zeilen (j = 10 über P1 und j = 11).
  - Ebenso sind `pi3marked.cpp` (eine Zeile) und `onewide.cpp` (Seitentupel bei j = 12, Verlust 21) nicht neu gebaut.
  - `marked10` (B2 §4) ist nach G2 nicht neu gebaut. Es trägt R5 bei κ₀ = 9 und 10.

## Teil 2: Was sich ergibt (vermutet)

1. **Vermutet: Acht Registerzeilen fallen schon mit `pi3marked`.** Bei π′ = 3 stehen acht Zeilen mit j = 9, D_in = 17 und κ₀ = 6, 7, 8 im Register. Ihr Schnitt der Breite neun ist saturiert (17 = f₉). Der Viererquotient hat dieselben Daten wie beim markierten Neuner. Es bleiben mindestens 15 − κ₀ ≥ 7 aktive Ω, und der Vorfilter von `pi3marked` verlangt nur sechs. Das Programm hängt nicht von κ₀ ab. Ich erwarte, dass diese Zeilen ohne neue Rechnung fallen. Am Ergebnis von π′ = 3 ändert das nichts, die Folgeberichte würden aber kürzer.
2. **Vermutet: Lemma D in der günstigsten Basis.** u, d_Ω und q_Ω hängen von der Rang-eins-Basis ab (GP §2). k_H ist dagegen über H_v aus dem Pfadraum gebildet und hängt vermutlich nicht von ihr ab. Dann gilt k_H ≥ 12 − min u, das Minimum über alle Rang-eins-Basen desselben 64ers. Hat ein 64er mit π′ = 3 irgendeine Basis mit u = 0, so ist k_H = 12 in jeder Basis. Der Zweig (1,1,1) hätte dann dieselbe surjektive Auswertung wie (0,0,1) und (0,1,1).
3. **Vermutet: Der Zweierschnitt lässt sich mit dem Spannverfahren nachbauen.** Das Verfahren aus `breite_eins.py` überträgt sich auf Restbreite zwei: dreidimensionale Räume über der Paketebene, Urbild unter Π, Rang 11. Mit einem Vorfilter auf die Zahl der Produkte sollte das in C++ in weniger als 30 Minuten Laufzeit gehen. Das wäre der einfachste Weg, die letzte nicht neu gebaute Regel zu schließen, die allein Zeilen trägt.

## Läufe, Gelesenes, Offenlegung, Verbrauch

**Läufe.** `opus-gegenlesung-register-und-lemma-d/run.sh` ruft drei eigene Programme auf und vergleicht mit den abgelegten Ausgaben (27 s). Nur Python 3 mit Standardbibliothek. Die Programme lesen Daten aus den Nachbarordnern und importieren nichts von dort.
- `regeln.py`: eigene Aufzählung des Registers, Vergleich mit `refs/rest.jsonl`, Abschaltprobe je Regel.
- `breite_eins.py`: Nachbau des Breite-eins-Ausschlusses.
- `lemma_d.py`: Lemma F und Lemma D an sechs Verfahren über GF(2¹⁶).
- `lauf-d3-run.txt`: mein Lauf von D3s `run.sh`.

**Gelesen.**
- Ganz: `CLAUDE.md`, der Auftrag, D3, die Programme in `chatgpt-13-3-pi-drei/`, FA (ganz, Schwerpunkt §§3–5 und 8).
- In Teilen:
  - SK §§2.1–2.3, B2 §§4–5, GK (Kopf, §0, Teile von §1), GP (Kopf, §§1–3, 5);
  - G2 (Urteilszeilen zu §§1, 4, 5);
  - `opus-gegenlesung-13-3-pi-drei.md` (Z2, V1);
  - OF §§1–2, RP §0, `chatgpt-3213-profil-13-3-13-7.md` §1, `fable-beweisarchitektur-m13.md` §§0–1;
  - die letzten Einträge von `begleitchat-lesenotiz.md`;
  - `versuche/V-BA-beweisarchitektur.md` (Treffer zu Lemma D).
- `STATUS.md` und `LOG.md` habe ich nur angesehen (Kopf und Länge). `PROTOKOLL.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen. Der Auftrag liegt außerhalb der Stufen.

**Offenlegung.**
- Die Lesenotiz und die gelesenen Gegenlesungen enthalten Urteile anderer Modelle zu den Eingängen. Ich habe sie als Wegweiser benutzt. Meine Urteile stützen sich auf die eigenen Herleitungen und Rechnungen oben.
- Aus dem Projektgedächtnis war nichts eingeblendet.
- `lemma_d.py` hatte im ersten Lauf zwei Fehler: ein nicht primitives Feldpolynom und eine vertauschte Matrix beim Linksnullraum. Beide sind behoben, bevor die abgelegten Ausgaben entstanden.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke:
- D3s `run.sh`: 2,5 min;
- eigene Läufe: jeweils unter einer Minute;
- ein abgebrochener Lauf mit einer Rahmenschleife ohne Ende: 10 min.

Zusammen etwa drei Stunden.
