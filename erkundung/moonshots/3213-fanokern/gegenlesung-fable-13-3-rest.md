Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Klassenraum, starre Farben und Farbquotienten-Ungleichung (Fable, Schritt S0)

**Autor:** Claude Code. **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-gegenlesung-fable-13-3-rest.md` (Auftragsnummer `gegenlesung-fable-13-3-rest`).

**Lesestand:** `main` bei `c21ebcb` (Merge von Pull Request #1912).

**Gegenstand:** `fable-13-3-rest.md` (im Folgenden „Fable“), Sätze 1 bis 4 mit Hilfssatz K, §4.3 und §5.1. Aus §5.2 nur die Zählung. §6 lese ich nicht.

**Belegarten.** *Hergeleitet:* von mir Schritt für Schritt nachvollzogen oder neu hergeleitet. *Nachgerechnet:* mit eigenem Programm aus `gegenlesung-fable-13-3-rest/` belegt. *Übernommen:* Eingang, den der Auftrag ausnimmt; dort beurteile ich nur den Anschluss. *Vermutet:* nicht belegt. Alle Pfade ohne Präfix liegen unter `erkundung/moonshots/3213-fanokern/`.

---

## Kurzantwort

1. **Gesamturteil.** Ich habe keinen falschen Schritt und keine Lücke gefunden, die ein Ergebnis von S0 ändert. Fünf Stellen sind knapp. Ich ergänze sie unten als Präzisierungen P1 bis P5. Keine davon ändert eine Aussage.
2. **Satz U gilt für jeden binären Produktspann** (hergeleitet). Gebraucht wird nur: τ(E) ⊆ R und R wird von Rang-eins-Tensoren aufgespannt. Nachgerechnet habe ich ihn an 2 204 Spannen, die Fable nicht benutzt hat, in allen sechs Farbreihenfolgen. Dazu kommen 240 eigene Spanne mit zwei Paketen. Es gab keine Verletzung. Neu ist ein scharfer Fall: Hopcroft–Kerr für m = 6 mit Schlupf null und Δ = 0 in allen sechs Reihenfolgen.
3. **Die Prüfstellen tragen.**
   - Schritt 1: Jedes Y zerfällt in zwei Hüllenpaare, der τ-Anteil der Hüllenpaare ist τ(D₀ + D₁ + D₂), siehe §1.4.
   - Schritt 4: trägt. Es kommt nicht darauf an, ob ℓ_b oder ein anderer Punkt der Geraden steht.
   - (R2) bei mehreren Basisvektoren an einem Punkt: trägt. Die Koordinatenrechnung gilt für jede Teilmenge.
   - t₂ = 0 in §5.1: trägt mit Präzisierung P3. Gebraucht wird (R4) in der Form „modulo W_{P_i}“, die aus (R4) folgt.
4. **(5, 5, 11) mit Breite 9 fällt in jeder Zeile**, unter den übernommenen Eingängen (Paketnormalform bei π′ = 4, θ = 2, Lemma H). Die Herleitung benutzt keine Zeilengröße. Die Zählung ist nachgerechnet: 164 von 3 955 Signaturen, dieselbe κ₀-Verteilung, 14 Klassen bis auf die Farbreihenfolge. Fables Ausgabedatei stimmt Zeile für Zeile mit meinem Filter überein. Keine Zeile wird leer.
5. **Teil 2, drei vermutete Punkte.**
   - Der Mechanismus aus §5.1 gilt allgemeiner: eine starre Farbe und eine rechts direkte Farbe geben t = 0 in der dritten. Zwei rechts direkte Farben geben t ≤ 1. Das teilt die Klassen 6, 7, 10, 11, 13 und 14 weiter auf.
   - Für S1 gibt Satz U einen Filter: Die Hüllen der beiden Fünferfarben schneiden sich in Dimension 1 oder 2.
   - Ohne starre Farbe gibt Satz U nur untere Schranken für Δ. S4 braucht deshalb die Kollisionen aus Hilfssatz K.

---

## Teil 1: Urteile

### 1.0 Anschluss der übernommenen Eingänge

| Eingang | wo Fable ihn braucht | Anschluss |
|---|---|---|
| Paketnormalform (`chatgpt-13-3-pi-vier.md` §1; gegengelesen in `gegenlesung-13-3-pi-vier-werkzeuge.md`, Zeilen zu „Bildrang vier“ und „θ = 2 ⇒ alle L_c = 0“) | Satz 1, D_c = B_c ⊕ ⟨P_i ⊗ r_{ic}⟩, Labels | trägt. Bei θ = 2 ist L_c = 0, also dim D_c = β_c + 2. Die drei Y eines Pakets stehen so in PV §1. Dass ihre Summe τ(P_i ⊗ s_i) ist, habe ich hergeleitet und nachgerechnet. |
| Basis aus 42 Paarprodukten, sechs Paket-Y und 16 Ω (`gegenlesung-paarzahl.md`, `gegenlesung-13-3-pi-drei-kern.md` Punkt 2: c = t, p = β) | Satz 1 (1), (3) | trägt. Mit p = β = 21 und c = 2 sind es 42 + 6 = 48 Y. |
| κ₀ ≤ 8 und „jede Gerade durch beide Paketpunkte wird von einem aktiven Ω verlassen“ (PV §2; gegengelesen, Werkzeuge-Gegenlesung Zeilen 99, 134, 139) | nicht in S0. Ich brauche es in Teil 2. | trägt (Anschluss) |
| Querbudget, β_c ≥ 5 (PV §3; gegengelesen, Werkzeuge-Gegenlesung Zeilen 95, 96) | Einordnung von Satz 2; Liste der straffen Farben | trägt. Fables t_c ist etwas feiner als Dots (P2). |
| Lemma H | Hilfssatz K | übernommen. Für m ≤ 5 nachgerechnet: Die Lösungsmenge hat Dimension 4m, und jede Gerade summiert zu x₀. |
| Lemma S, Hopcroft–Kerr | nicht in S0 | — |
| Register `chatgpt-13-3-pi-vier-rest/ref/rest-general.jsonl` | §5.2 | übernommen. Die Felder einer Signatur sind (inaktive Breiten, β, w, Maske, Modelle). w_c ist dim W_c wie in PV §1. |

### 1.1 Satz 1 (Klassenraum)

**(1) trägt.** *Hergeleitet.* Π bildet die 48 Basis-Y auf ein Erzeugendensystem von V ab: die 21 reinen Basispfade, je zweimal, und je Paket drei Pfade vom Rang zwei. Der Kern der Koeffizientenabbildung hat also Dimension 48 − 25 = 23. Er wird von den 21 Paarrelationen und den zwei Paketrelationen erzeugt. Die zugehörigen Produktsummen sind die Paardifferenzen τ(P ⊗ r) und die Paketsummen τ(P_i ⊗ s_i). Weil die 48 Y unabhängig sind, sind diese 23 Elemente unabhängig. Daraus folgen zugleich dim(B^E ⊕ S) = 23, die Direktheit von B^E und Fables übernommene Aussage „P_i ⊗ s_i unabhängig von B^E“.

**(2) trägt mit Präzisierung P1.** Ich habe die Kreuzblöcke der Paarpartner nachgerechnet. Ein Partner eines reinen Pfades P ⊗ r der Farbe d hat den Kreuzblock 0 oder P ⊗ r ∈ B_d. Der Rest N ist also q ⊗ x + Σ t_{1,i} P_i ⊗ (r_{i1} + r_{i2}) plus ein Element von **B^E**, nicht nur von B₁. Modulo E_Y ist das gleichgültig. Die Paket-Y mit Matrix (0, P_i) tragen genau P_i ⊗ (r_{i1} + r_{i2}) bei, die mit (P_i, 0) nichts. Die Umformungen zu n⁽¹⁾ und n⁽²⁾ sind richtig: n⁽¹⁾ kommt aus dem anderen Kreuzblock, n⁽²⁾ aus q ⊗ y − Σ t_{1,i} P_i ⊗ r_{i1} ∈ B₁. Dass n⁽ᶜ⁾ in A ⊗ Ŵ_c liegt, folgt aus ρ_c ∈ Ŵ_{ℓ_c, c} und r_{ic} ∈ Ŵ_c.

**(3) trägt.** τ(E)/τ(E_Y) → R/𝒴 ist injektiv nach (1), und beide Seiten haben Dimension 16.

**Bemerkung (hergeleitet).** Fable definiert 𝒴 als Spann der 48 **Basis**-Y. Fables Programm nimmt den Spann **aller** Y von R. In der Normalform ist das dasselbe, wenn y = 48 der Y-Rang ist. Für Satz 1 ist der Unterschied ohne Belang. Schritt 1 von Satz U benutzt ausdrücklich alle Y, und dort stimmt es (§1.4).

### 1.2 Satz 2 (Farbspannsatz)

**trägt.** *Hergeleitet.* Nach Satz 1 hat jede Klasse einen Vertreter in A ⊗ Ŵ_c. Die Dimensionsformel gibt dim((A ⊗ Ŵ_c) ∩ E_Y) = 3ŵ_c − 16, und B_c liegt in diesem Schnitt. Unabhängigkeit und Kodimension e_c der 16 Vertreter in (A ⊗ Ŵ_c)/B_c folgen unmittelbar.

Die Liste der straffen Paare (5, 7), (8, 8), (11, 9) ist vollständig. Grund: 5 ≤ β_c ≤ 11 nach dem Querbudget, und ŵ_c ≤ β_c + 2.

**P2 (Einordnung).** „Dasselbe wie Dots Querbudget“ stimmt nicht ganz. Dots t_c ist die Dimension des Bildes von D_c/B_c in A ⊗ (X/W_c). Fables t_c ist dim⟨r̄_{1c}, r̄_{2c}⟩ in X/W_c. Bei P₁ ≠ P₂ und r̄_{1c} = r̄_{2c} ≠ 0 ist Dots Wert 2 und Fables Wert 1. Fables e_c ≥ 0 ist also mindestens so scharf. Dot sagt selbst, dass die Rechtsdimension in diesem Fall kleiner ist. `lauf3.py` rechnet mit Fables t_c, also richtig.

### 1.3 Satz 3 und Hilfssatz K

**(R1) trägt.** e_a ≥ 0 gibt ŵ_a ≥ 7. Andererseits ist ŵ_a ≤ w_a + 2 ≤ β_a + 2 = 7, denn B_a hat eine Basis aus β_a einfachen Tensoren.

**(R2) trägt, auch bei mehreren Basisvektoren an einem Punkt (Prüfstelle).** *Hergeleitet.* D_a hat eine Basis P_k ⊗ r_k, k = 1, …, 7, mit unabhängigen r_k. Sei P ⊗ x ∈ D_a. Dann liegt x im Rechtsspann, also x = Σ ξ_k r_k. Die Abbildung A⁷ → A ⊗ X, (a_k) ↦ Σ a_k ⊗ r_k, ist injektiv. Aus Σ ξ_k P ⊗ r_k = Σ c_k P_k ⊗ r_k folgt also ξ_k P = c_k P_k für jedes k. Damit ist ξ_k = 0 oder P_k = P. Das gilt koordinatenweise, gleich wie viele P_k mit P übereinstimmen. Also wird Ŵ_{P,a} von den r_k mit P_k = P aufgespannt, und die Summe ist direkt. Das Label eines Vektors an P liegt in ⟨e_i : P_i = P⟩. **Gebraucht wird nur ŵ_a = dim D_a.** (R2) gilt also für jede rechts direkte Farbe, also jede mit ŵ_c = β_c + 2. Fable benutzt das in §5.2 für die Sechserfarbe; ich benutze es in Teil 2.

**(R3) trägt** (Satz 2 mit e_a = 0).

**(R4) trägt.** *Hergeleitet.* Der Hauptterm von n⁽ᵃ⁾ ist ℓ′ ⊗ ρ_a, mit ℓ′ = ℓ_{a+1} in Fables Formeln. Er liegt im Block A ⊗ Ŵ_{ℓ_a, a}. Die Paketkorrekturen P_i ⊗ r_{ia} liegen in P_i ⊗ Ŵ_{P_i, a}, und B_a liegt in ⊕ P ⊗ W_{P,a}. Die Projektion auf (A/P) ⊗ Ŵ_{P,a} tötet beides. Nach (R3) ist sie auf dem Spann der Vertreter surjektiv. Welcher andere Punkt der Geraden als ℓ′ steht, ist modulo P gleich. Die Aussage „auf mindestens zwei Geraden“ setzt Ŵ_{P,a} ≠ 0 voraus. Für P mit Ŵ_{P,a} = 0 ist sie leer.

**P3 (die Form von (R4), die §5.1 braucht).** *Hergeleitet.* Am Paketpunkt P_i ist Ŵ_{P_i,a} = W_{P_i,a} ⊕ ⟨r_{ka} : P_k = P_i⟩ nach (R2). Ein Basis-Ω mit ℓ_a = P_i und t_a = 0 hat ρ_a ∈ W_{P_i,a}. Projiziert man (R4) weiter auf (A/P_i) ⊗ (Ŵ_{P_i,a}/W_{P_i,a}), so verschwinden diese Ω. Dieser Raum hat Dimension 2 · #{k : P_k = P_i} ≥ 2. Die Ω mit t_a ≠ 0 an P_i spannen ihn also allein auf und liegen auf mindestens zwei Geraden. Bei P₁ = P₂ ist der Raum (A/P) ⊗ T, und die vorkommenden Labels spannen T auf. Das ist die Aussage, die §5.1 als „nach (R4)“ zitiert. Sie folgt aus (R4), steht dort aber nicht.

**Hilfssatz K trägt.** *Hergeleitet.* B_c = Σ_Q Q ⊗ W_{Q,c}, also ist R ⊗ ρ + P_i ⊗ r_{ic} + Σ_Q Q ⊗ w_Q = 0 mit w_Q ∈ W_{Q,c}. Nach Lemma H ist v_Q = x(Q) + x₀. Die Zahl der Geraden stimmt: Genau zwei Geraden meiden R und P_i, und genau zwei Geraden durch P_i meiden R. Auf einer Gerade {Q, Q′, Q″} ist v_Q + v_{Q′} + v_{Q″} = x₀. Auf einer Geraden {P_i, Q, Q′} ist v_Q + v_{Q′} = x(P_i). Beides liegt in W_c, also auch v_{P_i} und r_{ic}. Bei P₁ = P₂ gilt dasselbe für t₁ r_{1c} + t₂ r_{2c}. *Nachgerechnet* als reine lineare Algebra an zufälligen Punkträumen (1 021 Kernvektoren) und an allen 187 fremden Vertretern in meinen Paketspannen.

### 1.4 Satz U

**Voraussetzungen.** Satz U braucht nur: τ(E) ⊆ R und R wird von Rang-eins-Tensoren aufgespannt. Weder m noch θ, Pakete oder Labels gehen ein.

**P4.** Schritt 5 benutzt Ŵ_a = Σ_P Ŵ_{P,a}. Fable definiert Ŵ_c für jeden Spann so, nennt es aber für die Pakete den Rechtsspann von D_c. Im allgemeinen Fall ist beides dasselbe, und das ist zu sagen: V wird von Pfaden der Rang-eins-Produkte aufgespannt, deren Komponenten einfache Tensoren in D_c sind. Also wird D_c von einfachen Tensoren aufgespannt, und sein Rechtsspann ist Σ_P Ŵ_{P,c}.

**Schritt 1 (Prüfstelle) trägt.** *Hergeleitet*, in drei Teilen:
- *Jedes Y von R liegt im Spann H der Hüllenpaare.* Man zerlegt seine rechte Seite. Zum Beispiel ist (P, P) ⊗ (x, y) = (P, P) ⊗ (x, 0) + (P, P) ⊗ (0, y), (P, 0) ⊗ (x, y) = (P, 0) ⊗ (x, x) + (P, 0) ⊗ (0, x + y), und ebenso für (0, P). Jeder Summand ist ein Partner eines einfachen Tensors aus D_c.
- *H ∩ τ(E) = τ(D₀ + D₁ + D₂).* In Kreuzblöcken (px, py, qx, qy) bilden die Partner der Farbe 0 den Raum {(d₁ + d₂, d₁, d₂, 0) : d₁, d₂ ∈ D₀}. Für die anderen Farben gilt das entsprechend. Die drei Pfadbilder liegen in verschiedenen Farben. Ein Kernelement zerfällt also farbweise, und farbweise ist der Kern {(0, d, d, 0)} = τ(D_c).
- *Jedes Ω ist modulo H gleich τ(ℓ_b ⊗ ρ_c), für jedes b ≠ c.* Die sechs Wahlen unterscheiden sich um Elemente von D₀ + D₁ + D₂. Etwa q ⊗ x + p ⊗ y = (p + q) ⊗ (x + y) + p ⊗ x + q ⊗ y.

Mit K = ⟨ℓ_b ⊗ ρ_c⟩ ⊆ A ⊗ Ŵ_c gilt dann τ(E) ⊆ R ⊆ H + τ(K). Nach dem modularen Gesetz folgt τ(E) = (H ∩ τ(E)) + τ(K), also E = D₀ + D₁ + D₂ + K. Wegen D_c ⊆ A ⊗ Ŵ_c ist E = D_a + D_b + A ⊗ Ŵ_c. *Nachgerechnet:* alle drei Teilaussagen und 𝔊_a + 𝔊_b = A ⊗ Z_c an allen 2 204 Spannen von §1.8.

**Schritt 2 trägt.** ρ_a + ρ_b = ρ_c gilt für jede Reihenfolge.

**Schritt 3 trägt.**

**Schritt 4 (Prüfstelle) trägt.** *Hergeleitet.* Für ein Ω mit ℓ_a = P ist ρ_a ∈ Ŵ_{P,a}, also liegt ℓ_b ⊗ ρ_a in A ⊗ Ŵ_{P,a}. C_P ist ein Komplement von P ⊗ Ŵ_{P,a} + ⟨ℓ_b ⊗ ρ_a⟩ in A ⊗ Ŵ_{P,a}, und seine Dimension ist 2 dim Ŵ_{P,a} − rk_P. Nach Anwendung von id ⊗ ι und κ fallen die ℓ_b ⊗ ι(ρ_a) nach Schritt 2 weg. Ob in rk_P ℓ_b oder ℓ_{a+1} steht, ist modulo P gleich (ℓ_b ≡ ℓ_c mod ℓ_a). Fables Programm nimmt ℓ_{a+1}, meines ℓ_b.

**Schritt 5 trägt.** Der Zuwachs von κ(P_k ⊗ G_{P_k}) über κ(A ⊗ U_{k−1}) ist höchstens dim G_{P_k} − dim(G_{P_k} ∩ U_{k−1}) = dim U_k − dim U_{k−1}. *Nachgerechnet:* auch die Zwischenungleichung 3z_c − dim 𝔊_b ≤ dim κ(A ⊗ ι(Ŵ_a)) ≤ ū_a + Δ_a in allen Fällen.

**Bemerkung (Variante mit K_c) trägt.** Schritt 1 gibt dann A ⊗ (X/K_c) = 𝔊_a + 𝔊_b + 𝔊_c. Schritt 2 gilt, weil ρ_c ∈ K_c. Der Rest bleibt gleich.

### 1.5 Satz 4 und der Gleichheitsfall

**Satz 4 trägt.** Δ_a = 0 folgt aus (R4), denn die Basis-Ω gehören zu den Rang-eins-Ω, über die rk_P läuft. Dazu kommen ū_a ≤ z_c und dim 𝔊_b ≤ dim D_b = β_b + 2 (θ = 2). Die Arithmetik ist 26 − 2ŵ_c ≤ β_b + 2.

**Zusatz zur rechts direkten Sechserfarbe: trägt.** *Hergeleitet.* Bei Punktdirektheit liegt B_a ⊕ P ⊗ W_{P,a} im Kern der Projektion auf ⊕_P (A/P) ⊗ Ŵ_{P,a}. Das gilt auch für die Paketkorrekturen. Der Spann der Vertreter hat dort Kodimension höchstens e_a, also Δ_a ≤ e_a. *Nachgerechnet* an 376 punktdirekten Farben meiner Paketspanne.

**§4.3 trägt mit Präzisierung P5.** Bei Gleichheit gilt dim 𝔊_b = 2z_c = β_b + 2 und ū_a = z_c. Für den Hüllenvektor u_j am Punkt P (einziger dort, nach Annahme) spannen die ℓ_b der Ω mit ρ_a = u_j einen Raum L_j mit L_j + P = A auf. Das folgt aus rk_P = 2. Also dim L_j ≥ 2. Erst die Dimensionsgleichheit macht L_j zur Ebene und die Summe direkt. **P5:** Die Annahme „höchstens ein Hüllenvektor je Punkt“ ist eine echte Fallunterscheidung. Ohne sie gilt nur κ(A ⊗ G_P) = κ(P ⊗ G_P), keine Slotform je Vektor. Die beiden Gleichheitsklassen habe ich nachgezählt. Es sind genau (5, 8, 8) mit ŵ_c = 8 und (5, 6, 10) mit ŵ = 9 in der Zehnerfarbe. Bei b = 10, c = 6 bräuchte man ŵ₆ = 7, aber e₆ ≥ 0 erzwingt ŵ₆ = 8.

### 1.6 §5.1: β = (5, 5, 11)

**t₂ = 0 (Prüfstelle) trägt mit P3.** *Hergeleitet.*
- **P₁ ≠ P₂.** Nach P3 liegen an P_i Basis-Ω mit t₀ = e_i auf mindestens zwei Geraden durch P_i. Höchstens eine davon ist P₁P₂. Auf einer anderen liegt kein zweiter Paketpunkt. Nach (R2) für Farbe 1 ist dort t₁ = 0, also t₂ = e_i an ℓ₂ ≠ P_i. Das ist ein fremder Vertreter von e_i, und Hilfssatz K gibt r_{i2} ∈ W₂.
- **P₁ = P₂ = P.** Dort ist ℓ₁ ≠ P immer, also t₁ = 0. Nach P3 spannen die Labels t₀ dieser Ω ganz T auf. Hilfssatz K für zwei unabhängige Labels gibt r_{12}, r_{22} ∈ W₂.

In beiden Fällen ist ŵ₂ = w₂.

**w₂ ≥ 10 trägt** (Satz 4, a = 0, b = 1, c = 2).

**κ₀ ≥ 4 − 2M trägt.** Nach (R2) haben Punkte außerhalb der Paketpunkte Ŵ_{P,c} = W_{P,c}. Die Summe ihrer Dimensionen ist 5 − M_c. (R4) gibt die beiden Zählungen. Die Differenz besteht aus Basis-Ω mit t₀ = t₁ = 0.

**In jeder Zeile: trägt.** Die Herleitung benutzt keine Zeilengröße (κ₀, j, r, D_in, Maske). Gebraucht werden die Normalform bei π′ = 4, θ = 2 mit dim D_c = β_c + 2 und Lemma H. Beide gelten in allen 71 Zeilen, denn das Register ist der Rest von θ = 2.

### 1.7 §5.2, nur die Zählung

**Nachgerechnet (`register.py`, eigener Filter).**
- 71 Zeilen, 3 955 Signaturen, 70 Klassen (β, w).
- Signaturen mit β = (5, 5, 11) bis auf die Reihenfolge, nach der Breite der Elferfarbe: 164 mit w = 9, 160 mit w = 10, 109 mit w = 11. Andere Breiten kommen nicht vor; die beiden Fünferfarben haben stets w = 5.
- Gestrichen sind 164, nach κ₀ = 0, …, 6: 3, 3, 6, 16, 31, 61, 44. Es bleiben 3 791 Signaturen, 67 Klassen und 14 Klassen bis auf die Reihenfolge, genau Fables Tabelle. Keine Zeile wird leer. In den Zeilen mit κ₀ = 0 stehen 10 der 14 Klassen.
- `fable-13-3-rest/rest-nach-farbquotient.jsonl` stimmt Zeile für Zeile mit meinem Filter überein.

Fables eigene Läufe (`lauf1.py`, `lauf2.py 40`, `lauf3.py`) habe ich wiederholt. Die Ausgabe ist bis auf die Laufzeiten gleich `lauf.txt`, und das Arbeitsverzeichnis blieb unverändert.

Die Spalte t = 0 der Klassen 3 und 4 trägt nach §1.3: Die Sechserfarbe mit ŵ = 8 = β + 2 ist rechts direkt, und (R2) gilt für sie.

### 1.8 Stichproben mit eigenem Code

Ich habe einen eigenen Code geschrieben, der Fables Programme nicht benutzt (`gegenlesung-fable-13-3-rest/`). Er hat eine eigene F₂-Algebra, eigene Konventionen (Π auf Kreuzblöcken definiert, τ als Kern), eigene Lader und die Zerlegung gegen den Rang aller Produkte geprüft. Alle Zahlen sind *nachgerechnet* (`lauf.txt`).

**Satz U an Spannen, die Fable nicht benutzt hat (`pruefe_u.py`).** 2 204 Spanne, 13 224 geordnete Farbtripel:
- A: Hopcroft–Kerr m = 6 und m = 7 aus `verfahren/`.
- B: 100 direkte Summen aus zwei oder drei der Verfahren HK5 bis HK8. Jeder Summand bekommt eine eigene Farbpermutation und ein eigenes GL(A), danach kommt ein gemeinsames GL(X). Dazu der 65er plus HK5 und der 65er plus HK6. Die Spanne sind keine Bilder eines einzelnen Verfahrens.
- C: 100 nicht minimale Spanne, nämlich direkte Summe plus ein bis drei zufällige Rang-eins-Produkte. Hier ist θ bis 4, und es gibt Farben ohne Punktdirektheit.
- D: 2 000 kleine Spanne mit m = 2, 3, 4. Paare in zufälligen Farben, GL(A), GL(X) und bis zu vier zufällige Produkte.

Ergebnis: keine Verletzung von Satz U, der Zwischenungleichung, Schritt 1 oder den Hüllenpaar-Aussagen. 511 Fälle haben Schlupf 0 bei z_c > 0 und positiver linker Seite. Darunter ist **HK m = 6** mit β = w = ŵ = (4, 4, 4): In allen sechs Reihenfolgen gilt 3 · 2 − 4 = 2 + 0. Die Ungleichung ist also auch außerhalb von HK m = 8 scharf.

**Sätze 1 bis 3, K und Satz U mit zwei Paketen (`pruefe_pakete.py`).** 240 Spanne über HK6, HK7 und vier direkten Summen (m = 6 bis 12). Ich habe eigene Paketwahlen benutzt:
- zufällige Werte (74 Spanne);
- ein gepflanztes aktives Ω auf der Paketgeraden mit Labels (e₁, e₂, e₁ + e₂) (38 Spanne);
- ein gepflanztes aktives Ω außerhalb, das einen fremden Vertreter in einer zufälligen Farbreihenfolge erzeugt (128 Spanne).

In einem Viertel der Spanne ist P₁ = P₂. 13 Versuche lagen außerhalb von Fables Normalform: Die Paketprodukte waren von den Paaren abhängig. Ich habe sie verworfen und gezählt. Spanne, in denen die Y von R mehr als Paare und Pakete aufspannen, kamen nicht vor.

Geprüft habe ich für jedes Rang-eins-Ω, insgesamt 2 687, davon 187 aktiv:
- Π(𝒴) = V und E_Y = B^E ⊕ S;
- die Klassenformel in allen drei Farben;
- dass die Klassen Q erzeugen;
- Satz 2;
- Ŵ_c = W_c + ⟨r_{1c}, r_{2c}⟩;
- (R2) und Δ ≤ e in jeder punktdirekten Farbe;
- Hilfssatz K an allen fremden Vertretern, auch Linearkombinationen der Lösungen;
- Satz U.

Keine Prüfung schlug fehl. **Grenze:** Eine starre Farbe (e_a = 0, punktdirekt) kam in den künstlichen Spannen nicht vor, wie schon bei Fable. Satz 4 selbst ist nur an der Herleitung zu prüfen; das habe ich in §1.5 getan.

### 1.9 Gesamturteil

- **Gilt Satz U für jeden binären Produktspann?** Ja (hergeleitet), unter den Voraussetzungen τ(E) ⊆ R und „von Rang-eins-Tensoren aufgespannt“. Mit P4 ist der Beweis vollständig. Nachgerechnet an 2 204 neuen Spannen und 240 Paketspannen, ohne Verletzung.
- **Fällt (5, 5, 11) mit Breite 9 in jeder Zeile?** Ja (hergeleitet), relativ zu den übernommenen Eingängen: Paketnormalform bei π′ = 4 und θ = 2, Basis aus 48 Y und 16 Ω, Lemma H. Mit P3 ist der Schluss t₂ = 0 vollständig. Die Zählung von 164 Signaturen ist nachgerechnet. Keine Zeile wird dadurch leer.
- Die Sätze 1, 2 und 3 und Hilfssatz K tragen; Satz 1 (2) und (R4) mit den Präzisierungen P1 und P3. Satz 4 trägt, §4.3 mit P5.

---

## Teil 2: Was sich ergibt (vermutet, keine Beweise)

**V1 (S3 und S4: der Mechanismus aus §5.1 allgemein).** *Vermutet*, mit einer Skizze aus (R2), P3 und Hilfssatz K:
- (a) Ist a starr (β_a = 5) und b rechts direkt (ŵ_b = β_b + 2), so ist ŵ_c = w_c. Das ist derselbe Schluss wie für t₂ = 0. Fable benutzt ihn schon für die Klassen 3 und 4.
- (b) Sind a und b rechts direkt, so ist ŵ_c ≤ w_c + 1. Skizze: Nach PV §2 verlässt ein aktives Ω die Paketgerade (bei P₁ = P₂ genügt irgendein aktives Ω). Auf ihm ist nach (R2) genau eins von t_a, t_b nicht null. Dann ist t_c ein fremder Vertreter, und Hilfssatz K gibt r_{ic} ∈ W_c.
- (c) Sind alle drei Farben rechts direkt, gibt es kein aktives Ω. Das widerspricht PV §2.

*Nachgerechnet* ist nur die Folgerung (b), als Konsistenz in 29 künstlichen Fällen. Was das für die Tabelle in §5.2 hieße:
- Klasse 6 ((5,5), (7,7), (9,8)): Hätte die Siebenerfarbe t = 2, so wäre nach (a) ŵ₉ = 8 und e₉ = −1. Also bliebe nur t₇ = 1.
- Klasse 7: Aus t₇ = 2 folgt t₉ = 0.
- Klasse 10 ((5,5), (8,8), (8,8)): Hat eine Achterfarbe t = 2, so hat die andere ŵ = 8. Das ist der Gleichheitsfall von §4.3, also Schritt S2. Es bleiben (2, 0), (0, 2) und t ≤ 1 in beiden.
- Klasse 11: t₉ ≤ 1, also e₉ ∈ {2, 5}.
- Klasse 13: Aus t₇ = 2 folgt t₈ ≤ 1.
- Klasse 14 (7,7,7): Das Querbudget lässt nur t ∈ {1, 2} zu. Das Muster (2,2,2) fällt weg. Bis auf die Reihenfolge bleiben (2,2,1), (2,1,1) und (1,1,1).

**V2 (S1: ein Filter aus Satz U).** *Vermutet* als Werkzeug; die Rechnung ist eine Zeile. In den Klassen 1 und 2 seien d = dim(Ŵ₀ ∩ Ŵ₁) und k = dim(D₂ ∩ A ⊗ Ŵ₁). Satz U mit (a, b, c) = (0, 2, 1) gibt Δ₀ = 0, z₁ = 6, ū₀ = 7 − d und dim 𝔊₂ = 13 − k. Daraus folgt 18 − 13 + k ≤ 7 − d, also **d + k ≤ 2**. Außerdem ist d ≥ 1, weil Ŵ₀ + Ŵ₁ ⊆ X. Dasselbe gilt mit vertauschten Fünferfarben. Die beiden Hüllen aus je sieben Vektoren schneiden sich also in Dimension 1 oder 2. Die Elferfarbe trifft A ⊗ Ŵ₁ höchstens eindimensional. Das schränkt Fables Aufzählung in S1 vor dem Rangtest ein.

**V3 (S4: Satz U allein reicht dort nicht).** *Hergeleitet* ist nur die Arithmetik. Mit ū_a ≤ z_c und dim 𝔊_b ≤ β_b + 2 gibt Satz U **2z_c ≤ β_b + 2 + Δ_a**. Ohne starre Farbe ist das nur eine untere Schranke für Δ_a. In (7,7,7) heißt sie: Hat eine Farbe ŵ = 8, so ist Δ_a ≥ 1 für die beiden anderen. In Klasse 11 gibt sie Δ ≥ 2 für die Neunerfarbe. Für punktdirekte Farben ist Δ_a ≤ e_a mit e_a ∈ {1, 4} bei (7,7), also entsteht dort kein Widerspruch. *Vermutet:* Der Zugang für S4 läuft über die Kollisionen. Nach V1 hat jede verbliebene Signatur von (7,7,7) eine Farbe mit t = 1. Dort liegt eine Labelkombination t₁ r_{1c} + t₂ r_{2c} in W_c. Hilfssatz K und Lemma H geben dann lineare Bedingungen der Form x₀, x(P_i) ∈ W_c. Ein endlicher Test über die drei t-Muster mit diesen Bedingungen und dem Gradsatz in punktdirekten Farben (Δ ≤ e) scheint mir der nächste Schritt.

---

## Läufe, Gelesenes, Offenlegung, Verbrauch

**Läufe.** `gegenlesung-fable-13-3-rest/run.sh` schreibt `lauf.txt`. Python 3, nur Standardbibliothek, zusammen etwa 20 Sekunden.
- `gf2.py` und `tensor.py`: Algebra und Konventionen.
- `span.py`: basisfreie Daten eines Spanns, Satz U, Schritt 1.
- `bau.py`: Lader, Farbpermutationen, direkte Summen, kleine Spanne.
- `pruefe_u.py`: Satz U.
- `pruefe_pakete.py`: Sätze 1 bis 3, K und Satz U mit Paketen, Lemma H.
- `register.py`: Zählung von §5.2.

**Rechenblöcke: sechs**, jeder unter 30 Sekunden:
1. Rauchtest der Lader und Konventionen;
2. Satz U allein;
3. Gesamtlauf, abgebrochen an meiner zu strengen Normalform-Prüfung;
4. Gesamtlauf, abgebrochen an abhängigen Paketprodukten, die ich danach als außerhalb der Normalform verworfen habe;
5. Gesamtlauf, vollständig;
6. Wiederholung von Fables Läufen.

**Gelesen.** `CLAUDE.md`, der Auftrag, `fable-13-3-rest.md` ganz und `fable-13-3-rest/*.py`. Aus den Eingängen: `chatgpt-13-3-pi-drei.md` §§1–2, `chatgpt-13-3-pi-vier.md` §§1–3, dazu die Kurzantworten und die einschlägigen Tabellenzeilen von `gegenlesung-paarzahl.md`, `gegenlesung-13-3-pi-drei-kern.md` und `gegenlesung-13-3-pi-vier-werkzeuge.md`. Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/` und `versuche/V-F133-rest.md`. Ich habe keinen eigenen Ansatz begonnen, nur gegengelesen.

**Offenlegung.** Aus dem Projektgedächtnis war nichts eingeblendet. Die Präzisierungen P1 bis P5 und die Punkte V1 bis V3 sind von mir. Die Idee hinter V1 (a) steht schon bei Fable, für die Klassen 3 und 4.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau. Sechs Rechenblöcke. Die Dauer habe ich nicht gemessen, grob anderthalb Stunden.
