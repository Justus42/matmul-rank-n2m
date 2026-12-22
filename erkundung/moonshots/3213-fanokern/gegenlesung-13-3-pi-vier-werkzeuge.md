Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: die Werkzeuge für π′ = 4 in 13.3

**Autor:** Claude Code. **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-gegenlesung-13-3-pi-vier-werkzeuge.md` (Auftragsnummer `gegenlesung-13-3-pi-vier-werkzeuge`).

**Lesestand:** `main` bei `de12c9c` (Merge von Pull Request #1907).

**Gegenstand:**
- PV = `chatgpt-13-3-pi-vier.md`, §§1–3 und aus §4 nur der Anschluss an die Untergrenze 55 bei Breite elf;
- TZ = `chatgpt-13-3-pi-vier-theta-zwei.md`, §§2, 3 und 6;
- DT = `chatgpt-13-3-dambrosio-transfer.md`, §§3–5.

Die Restregister und Filter (PV §5, TZ §§4–5 und 7, DT §6) habe ich laufen lassen, aber nicht beurteilt.

**Kürzel.** Alle Pfade ohne Präfix liegen unter `erkundung/moonshots/3213-fanokern/`.
- KG = `gegenlesung-13-3-pi-drei-kern.md`.
- GP = `gegenlesung-paarzahl.md`.
- PD = `chatgpt-13-3-pi-drei.md`.
- OP = `opus-gegenlesung-produktspann.md`.

Meine Programme liegen unter `gegenlesung-13-3-pi-vier-werkzeuge/`.

**Belegarten.**
- *Hergeleitet:* von mir Schritt für Schritt nachvollzogen oder neu hergeleitet.
- *Nachgerechnet:* mit eigenem Programm belegt.
- *Übernommen:* Eingang, den der Auftrag ausnimmt. Dort beurteile ich nur den Anschluss.

**Schreibweise.**
- f ist ein binäres Funktional auf A, L = ker f eine Fano-Gerade, also eine binäre Ebene in A = F₂³.
- „Innen“ heißt: Punkt in L. „Außen“ heißt: Punkt nicht in L.
- B_innen ist der Spann der reinen Tensoren in B an inneren Punkten.
- Ein Produkt (p,q)⊗(x,y) hat die vier Blöcke p⊗x, p⊗y, q⊗x, q⊗y. Pfad: (p⊗x, q⊗y, (p+q)⊗(x+y)). τ(n⊗x) hat beide Kreuzblöcke n⊗x und null Diagonalen.

## Kurzantwort

1. **Fällt θ = 1 bei π′ = 4?** Ja, unter den übernommenen Eingängen. Außengeradensatz (PV §2) und Falltabelle (PV §3) tragen. Ein Schritt braucht eine Präzisierung (P1): Für die Zählung „30 Produkte in L²⊗K_f²“ muss die reine Basis von B eine reine Basis von B_innen enthalten. Diese Wahl ist erlaubt, weil der Paarspann nicht von der reinen Basis abhängt.
2. **Fällt der Binärzweig bei max β_c ≤ 8?** Ja, unter denselben Eingängen. Der Satz vom gemeinsamen Normalenpunkt (TZ §2) und die Schlüsselzählung (TZ §3) tragen. Meine unabhängige, großzügigere Zählung ergibt ebenfalls höchstens sechs aktive Schlüssel, gebraucht werden acht.
3. **Fallen die zwei Zeilen des Transfers?** Die tragenden Schlüsse in DT §§3–5 tragen: Acht-Slot-Quotient, Rang-acht-Bedingung und Reduktion auf 174 bzw. 198 Schlüssel. Eine Präzisierung ist nötig (P7). Elemente von V, deren Projektion verschwindet, wären zusätzliche Spalten von M. Dots Begründung („Sektion vor Projektion“) deckt sie nicht ab. Ich zeige, dass sie keinen Restwert tragen, und bei Rang acht gibt es sie gar nicht. Damit hängt der Ausschluss nur noch am Volltest in DT §6. Der ist nicht Gegenstand; ich habe ihn reproduziert, nicht beurteilt.
4. **Gefunden:** kein falscher Schritt und keine Lücke, die ein Ergebnis ändert. Es gibt mehrere nur skizzierte Schritte. Ich fülle sie in den Präzisierungen P1 bis P8 aus.

## Teil 1: Urteile

### 0. Anschluss der übernommenen Eingänge

| Eingang | Urteil | Begründung |
|---|---|---|
| Paarzahl, p = β = 21, c = 2, s = 0 (PV §1) | trägt | **Hergeleitet:** Mit π′ = 4 und (u,d_Ω,q_Ω) = (0,1,1) gibt GP §4: p = 23 − c, s + c = 2, p ≤ β = 21. Also c = 2, s = 0, p = 21. Das stimmt mit KG §2 überein (Tabelle: t = c = 2, Einzelblöcke s = 0). |
| Pakete, F_c, L_c, θ = t − dim L (PV §1, TZ §1) | trägt (Anschluss) | KG §§1–2, dort mit P2 gegengelesen. |
| ℰ, Gewichte λ, k_H = 12, σ = 0 bei θ = 1 (PV §2, TZ §1) | trägt (Anschluss) | KG §4 (PD §3.2) und KG §6 (Übertragung auf π′ = 4, θ = 1). **Nachgerechnet** (L5): Σ_c λ_c z_c = (sp+tq)⊗(sx+ty) und Σ_c 1/λ_c = 0, an 2000 Zufallsfällen über GF(2¹⁶). |
| Normalenpreis: voller Normalenspann, 3 dim N ≤ 2 dim U, volle Relation kostet 11 (PV §3, TZ §§1, 3) | trägt (Anschluss) | KG §5. |
| Lemma S, f₁ = 1 | übernommen | wie in KG §0. |
| κ₀ ≤ 8 bei π′ = 4 | übernommen | PD §6 (Restregister, nicht Gegenstand). |
| Verschiedene aktive Schlüssel bei maximalem κ₀ (TZ §1, DT §2) | trägt | **Hergeleitet:** Zwei aktive Ω mit gleicher linker Matrix und gleichem Labeltupel haben eine Differenz von linkem Rang zwei mit Pfadklasse null. Sie ist ein inaktives Ω. Ersetzt man eines der beiden durch die Differenz, bleibt die Basis eine Rang-eins-Basis, und κ₀ wächst. Das widerspricht der Maximalität. |
| B^E hat Dimension 21; die zwei Paketsummen sind davon unabhängig (TZ §1, §6) | trägt (Anschluss) | OP (K1), (K2). Die Paketsummen sind disjunkte Summen von Basisprodukten. |
| ⟨2,2,9⟩ hat binären Rang ≥ 32 (PV §2) | übernommen | Hopcroft–Kerr, ⌈7n/2⌉ für n = 9. Die Form stimmt (**hergeleitet**): τ(L⊗K_f) ist das Produkt einer 2×2-Matrix (L und innere Richtung) mit einer 2×9-Matrix (innere Richtung und K_f). |
| ⟨3,2,11⟩ hat binären Rang 55 (PV §4) | übernommen | `erkundung/a10-a12/codex-astra-a11-a12-f2.md`, Zeile 13 der Tabelle: R(⟨3,2,11⟩) = 55, unter dem Ausschluss von A₁₁ und E₁₁. |

### 1. PV §1: Paketnormalform

| Schritt | Urteil | Begründung |
|---|---|---|
| c = 2, s = 0, p = β; 21 Paare spannen B | trägt | §0. |
| Drei binäre Rohpfade je Paket summieren zu null; kein Glied rein | trägt | KG §2 (Basiswechsel innerhalb gleicher Linksmatrix; Injektivität je Nullfarbe). |
| Bildrang vier; Pakete erzeugen V/B | trägt | KG §2, L_c paarweise trivial, e_i ∉ L. |
| θ = 2 ⇒ alle L_c = 0; θ = 1 ⇒ genau ein L_c = ⟨e₁+e₂⟩, P ≠ Q | trägt | **Hergeleitet:** θ = 2 − dim L. Bei dim L = 1 ist L = ⟨e₁+e₂⟩, weil L kein e_i enthält. Paarweise Trivialität lässt nur ein L_c ≠ 0 zu. Bei P = Q wäre F_c auf T = T_P injektiv (KG, P2), also L_c = 0. |
| θ = 1: einfache Komponenten haben ungerade Klasse | trägt mit Präzisierung | Dots Satz „lässt sich mit dem Nullsummenmodell in V heben“ ist knapp. **Hergeleitet:** Für d ≠ c und a = e₁+e₂ ∈ L_c ist (F_d(a), 0, F_c(a)) = (F_d(a), 0, 0) in D realisiert. Ein einfacher Vertreter dieser Klasse läge also allein in V ∩ Kanal d und wäre rein, also F_d(a) = 0. Widerspruch. In Farbe c ist F_c(a) = 0. |

### 2. PV §2: der Außengeradensatz

| Schritt | Urteil | Begründung |
|---|---|---|
| Keilrichtung σ_i = λ_c P_i ∧ ℰ(r_{i,c}) unabhängig von c | trägt | **Hergeleitet:** Für jedes z ∈ V gilt Σ_c λ_c w(z_c) = 0 mit w(ℓ⊗r) = ℓ∧ℰ(r). Dann tötet w jedes B_c. Die realisierten Tupel (a,a,0), (a,0,a), (0,a,a) geben die Gleichheit (wie TZ §2). |
| Die reinen Rechten an äußeren Punkten spannen X (für jede Ebene L durch die Paketpunkte) | trägt mit Präzisierung (P3) | Dots Satz ist eine Skizze. Vollständig unten in P3. |
| U = (1⊗fℰ)(B^E) = ℰ(X) ⊂ A⊗M_f; dim₂ U ≤ 13; h ≥ 4 | trägt | **Hergeleitet:** Auf reinem P⊗r gilt ℰ(r) = P⊗α, also (1⊗fℰ)(P⊗r) = f(P)·ℰ(r). Innere reine Generatoren geben null, äußere geben ℰ(r). Die F-Spanne von M_f ist M, weil ℰ surjektiv ist. |
| Generische Normalenprojektion hat Rang 12; auf einem Produkt Determinantenfaktor mal (p∧q)⊗α | trägt | **Hergeleitet:** Auf τ(n⊗x) ergibt sich (μ₀t+μ₁s)·n∧ℰ(x). Auf einem Produkt ist ℰ(sx+ty) = (sp+tq)⊗α, also (μ₀p+μ₁q)∧(sp+tq)⊗α = (μ₀t+μ₁s)(p∧q)⊗α. **Nachgerechnet** (L5). |
| Unter der Annahme „alle aktiven Ω in L“: κ₀ = 8, alle acht inaktiven Ω außen | trägt | **Hergeleitet:** Y gibt null, aktive Ω liegen in Λ²L⊗M (Dimension 4). Die restlichen acht F-Dimensionen braucht man von inaktiven Ω, je eine. Mit κ₀ ≤ 8 folgt Gleichheit, und keine dieser acht Ebenen ist L. |
| Gemeinsames α am inaktiven Ω; die acht Werte (Endpunkt)⊗α sind F-unabhängig | trägt | **Hergeleitet:** ℓ₂⊗α₂ = ℓ₀⊗α₀ + ℓ₁⊗α₁ mit ℓ₀, ℓ₁ unabhängig erzwingt α₀ = α₁ = α₂. Die Kontraktion i_f: Λ²A/Λ²L → L ist ein Isomorphismus und schickt p∧q auf den inneren Endpunkt. **Nachgerechnet** (L3, alle sieben Ebenen): wohldefiniert, Kern Λ²L, Bild L. |
| „B innen ≥ 8, außen ≥ 13, Gleichheit 8+13“ | trägt mit Präzisierung (P2) | Als Summe von Spannen falsch gelesen: B_innen und der Spann der äußeren reinen Tensoren können sich schneiden (etwa N⊗r + (N+P)⊗r = P⊗r). Richtig ist die Zählung über f⊗1, siehe P2. Das Ergebnis bleibt. |
| Die acht Endpunktrechten liegen in K_f; h ∈ {4,5} | trägt | **Hergeleitet:** fℰ(ρ) = f(E)α = 0 für E ∈ L. Die acht Rechten sind binär unabhängig, weil ihre ℰ-Bilder F-unabhängig sind. Also dim K_f ≥ 8 und h ≤ 5. |
| h = 4: ℰ binär, σ = 0, alle aktiven Rechten in K_f, dim K_f = 9 | trägt | **Hergeleitet:** M_f ist eine F-Basis von M, und die äußeren Rechten spannen X, also ist ℰ(X) ⊆ A⊗M_f binär. σ_i = λ_c·(binär) für drei verschiedene λ_c, und λ₀/λ₁ = s/t ∉ F₂, also σ_i = 0. |
| h = 4: V ∩ (L⊗K_f)³ = B_innen + Paketspann, Dimension 12; Urbild in L²⊗K_f² hat Dimension 30 | trägt | **Hergeleitet:** v = b + Paketanteil mit (f⊗1)(v) = 0 gibt b ∈ ker(f⊗1) ∩ B = B_innen (P2). Paketrechte liegen bei σ = 0 in K_f. Das Urbild ist τ(L⊗K_f) (18) plus ein Lift von 12. |
| h = 4: 16 innere Paarprodukte + 6 Paket-Y + 8 aktive Ω = 30 unabhängige Produkte darin; Widerspruch zu ⟨2,2,9⟩ ≥ 32 | trägt mit Präzisierung (P1) | Die 16 Paarprodukte gibt es nur, wenn acht Basisvektoren der reinen Basis innen liegen. Das folgt nicht aus der Zählung. Es lässt sich aber durch Wahl der reinen Basis erreichen. |
| h = 5, alle γ_i = 0: Projektion auf X/K_f liefert nur Paare; τ(A⊗M_f) ⊆ τ(U), also 15 ≤ 13 | trägt | **Hergeleitet:** Aktive Rechten liegen in K_f. Ein inaktives Ω zerfällt projiziert in zwei Paarglieder (L1, L2). Eine Kombination projizierter Paarglieder mit Pfad null ist Σ_c τ(x_c) mit x_c ∈ B̄_c ⊆ U, weil die Partnerabbildungen linear sind (**nachgerechnet**, L2). |
| h = 5, ein γ_i ≠ 0: die drei γ/λ_c bilden eine binäre Ebene; alle Nicht-null-γ_i sind gleich | trägt | **Hergeleitet:** Σ_c 1/λ_c = 0. Die Ebene trägt die F-Kernrichtung von M_f⊗F → M. Zwei Ebenen mit derselben Kernrichtung schneiden sich in einer Geraden, deren Erzeuger in M auf null ginge. Das ist unmöglich, weil M_f ⊂ M. Das Verhältnis zweier γ_i permutiert drei Elemente, also r² = 1 oder r³ = 1. In F₂(z) ist 1 die einzige solche Zahl, weil F₂ in F₂(z) algebraisch abgeschlossen ist. |
| Aktives Ω: π_c ⊗ a_c mit π_c = Σ t_{c,i}P_i; projizierte Rechte (a₀,a₁) oder null; ebenso Paket-Y | trägt | **Hergeleitet:** Σ_c π_c = 0. Zwei nicht-null π_c mit dem dritten null würden zwei gleiche linke Punkte erzwingen. Paket-Y: (P,P)⊗(r₀,r₁) ↦ (a₀,a₁), (P,0)⊗(r₀, r₀+r₂) ↦ (a₀, a₀+a₂) = (a₀,a₁), entsprechend für (0,P). |
| Zusatzklasse p⊗a₁ mod U, höchstens eine Dimension, gebraucht ≥ 3h − 13 = 2 | trägt | **Hergeleitet:** Die gesamte aktive Ausgabe ist ein einziges (p,q)⊗(a₀,a₁), denn die Summe solcher Tensoren ist wieder von dieser Form. Nach dem Lift (L1) ist ihr Rest (p+q)⊗a₀ ≡ p⊗a₁ mod U. **Nachgerechnet** (L4): Für alle 67 Unterräume von L⊗⟨a₀,a₁⟩ und alle sieben Ebenen L hat das Bild höchstens Dimension eins. Das Maximum eins wird erreicht. |

**Ergebnis zu §2:** Der Außengeradensatz trägt für θ ∈ {1,2}, mit P1 bis P3.

### 3. PV §3: Ausschluss von θ = 1

| Schritt | Urteil | Begründung |
|---|---|---|
| Querbudget μ_c = max(0, 16 + β_c − 3w_c) ≤ 3t_c | trägt | **Hergeleitet:** Auf τ gibt der Kreuzblock ℓ_d⊗ρ_c (d ≠ c) ganz A⊗(X/W_c), Rang 39 − 3w_c. Beiträge: Paare der Farbe c null (ρ_c ∈ W_c); Paare der anderen zwei Farben je höchstens eins, weil ihr zweites Glied die Nullfarbe c'' ≠ c hat und dort ρ_c = 0 ist (L2); die zwei Paket-Y mit Nullfarbe c je höchstens eins; inaktive Ω null. Die übrigen Aktiven haben eine einfache c-Komponente im Bild von D_c/B_c (Dimension t_c). Die Rechten einfacher Tensoren in einem Raum der Dimension ≤ 2 spannen höchstens dessen Dimension. Also tragen sie höchstens 3t_c bei. Summe: 39 − 3w_c ≤ 21 − β_c + 2 + 3t_c. |
| β_c ≥ 5; Kollisionsfarbe β_c ≥ 8; andere Kollisionsfarbe β_c ≥ 7 | trägt | **Hergeleitet:** Gleiche Klasse an zwei Punkten P ≠ Q: P⊗x̄ = Q⊗ȳ in A⊗(X/W_c), also x̄ = ȳ = 0. **Nachgerechnet** (L6): kleinstes β bei t = 2, 1, 0 ist 5, 7, 8. |
| Kollision als Rohrelation; gemeinsames α; billig braucht einen reinen K₀-Pfad am Punkt P+Q, global eindeutig | trägt | **Hergeleitet:** Die sieben R² haben nur die Gesamtrelation. Bei α = 0 liegen alle w_R in K₀ = {0,k}. Die Punkte mit w_R = k summieren sich zu null. P und Q haben w = k, sonst wäre der Vertreter rein und die Klasse null. Weitere Punkte tragen reine K₀-Pfade. Nach f₁ = 1 gibt es höchstens einen, also genau einen am Punkt P+Q. |
| Volle Farbe ≥ 11, sonst ≥ 6; zwei volle Farben unmöglich; zwei unabhängige α in einer Farbe unmöglich (27 > 26) | trägt | Normalenpreis aus KG §5. **Nachgerechnet** (L6): 11+11+6 = 28 > 26; 12 + ⌈6/2⌉ + 6 + 6 = 27 > 26. |
| Zweite Kollision durch ein Ω außerhalb ⟨P,Q⟩ | trägt | **Hergeleitet:** Die Ebene des Ω trifft L in einem Punkt, also liegen zwei Farben außen. Genau zwei Farben sind ungerade (KG §4), also ist mindestens eine äußere Farbe ungerade. Ihre Klasse ist e₁ oder e₂ bzw. in Farbe c die eine Nicht-null-Klasse. Sie hat einen Paketvertreter an P oder Q. |
| Zeile billig / in c: 12 + 5 + 5 | trägt | **Hergeleitet:** Die zweite Relation ist voll, sonst gäbe es einen zweiten reinen K₀-Punkt (P+R ≠ P+Q). D_c = B_c + ⟨P⊗k⟩, und P⊗k geht unter 1⊗ℰ auf null. Also U_c = (1⊗ℰ)(B_c) mit dim ≤ β_c − 1, weil (P+Q)⊗k ∈ B_c auf null geht. 11 ≤ β_c − 1. |
| Zeile billig / in d: 8 + 9 + 5 | trägt | Die zweite Relation ist voll, weil der reine K₀-Pfad in Farbe c liegt. 11 ≤ β_d + 2. |
| Zeile voll / in d: 10 + 7 + 5 | trägt | Die zweite Relation ist billig. 11 ≤ β_c + 1, und d ist eine Kollisionsfarbe mit t_d ≤ 1. |
| Zeile voll / in c: 12 + 5 + 5 | trägt mit Präzisierung (P4) | Die Additivität der α trägt: Die Relationen (P,Q) und (P,R) mit demselben Vertreter an P addieren sich exakt zur Relation (Q,R). Dots Begründung für „B_c, D_c haben dasselbe Bild“ ist umständlich. Direkt: Die billige der drei Relationen hat Endpunkte mit ℰ(w) = 0. Deren Vertreter hat also sein Bild schon in (1⊗ℰ)(B_c). |
| Alle Zeilen 22 > 21 | trägt | **Nachgerechnet** (L6). |

**Ergebnis zu §3:** θ = 1 fällt bei π′ = 4.

### 4. PV §4: Anschluss an die Untergrenze 55

| Schritt | Urteil | Begründung |
|---|---|---|
| Schnitt hat Rang 64 − 11 = 53 und enthält τ in Breite elf | trägt (Anschluss) | **Hergeleitet:** Der Kern der Rechtsprojektion auf R ist R ∩ (A²⊗T²) mit dim T = 11. Er enthält τ(A⊗T), das ist ⟨3,2,11⟩. Gruppenweise Zeilenoperationen bei gleicher Linksmatrix liefern 64 − G unabhängige einfache Kernelemente. Bei G = 11 spannen sie den 53-dimensionalen Kern. Mit dem Rang-zwei-Ersatz entstehen höchstens 54 einfache Tensoren. Beides liegt unter 55. |

Ob G = 11 bzw. die Rangsumme zwölf in allen Modellen gilt, prüft `quot.cpp`. Das gehört zum Filter und ist nicht Gegenstand.

### 5. TZ §2: gemeinsamer Normalenpunkt

| Schritt | Urteil | Begründung |
|---|---|---|
| Eine lineare Abbildung σ auf T; ℓ_c ∧ σ(t_c) = 0 | trägt | Wie §2 oben. |
| Annahme σ(T) ⊆ Λ²(ker f)⊗M. Nicht-null-Keilpakete liegen in L | trägt | **Hergeleitet:** Es gilt P_i ∧ σ_i = 0. Für P_i ∉ L ist aber P_i ∧ ω ≠ 0 für jedes ω ≠ 0 in Λ²L⊗M, weil Λ²L ∧ P_i = Λ³A. Also σ_i = 0 oder P_i ∈ L. |
| Äußere Rechten (reine und Nullkeil-Pakete) spannen X | trägt | Wie P3: Unter f⊗1 verschwinden alle Nicht-null-Keilpakete und alle inneren Anteile. |
| Jedes Produkt hat seinen projizierten Kreuzblock in U; daher 3h ≤ 13, h = 4 | trägt | **Hergeleitet:** Ω mit einem Nicht-null-Keil hat zwei solche (Summe null), beide Punkte in L, also liegt die ganze Ebene in L. Kontraktion mit f gibt ℓ_c⊗fℰ(ρ_c) = i_fσ(t_c)/λ_c = 0. Ω mit überall Nullkeil ist ausgerichtet. Außen hat es eine projizierte Rechte null und zwei gleiche. Die Kreuzwerte liegen dann in U, etwa p⊗α = q⊗α + (p+q)⊗α. Y analog. Dieser Schluss braucht weder κ₀ noch die Fallunterscheidung von PV §2. |
| ℰ binär, also σ = 0 | trägt | Wie bei h = 4 in §2. |
| σ = 0 ⇒ binärer Lösungsraum, K binäre Gerade | trägt (Anschluss) | KG §4, letzte Zeile. |

**Ergebnis zu §5:** Der Satz trägt so, wie er formuliert ist. Er gilt für den **gemeinsamen** binären Normalenpunkt des ganzen Bildes σ(T). Dots Warnung, dass man die Labels nicht einzeln auf eine Gerade legen darf, ist richtig.

### 6. TZ §3: Binärzweig bei max β_c ≤ 8

| Schritt | Urteil | Begründung |
|---|---|---|
| Rohe Fano-Relation für jeden einfachen Vertreter; α ≠ 0 kostet 11 > β_c + 2; also α = 0 | trägt | **Hergeleitet:** Bei σ = 0 ist jeder einfache Vertreter ausgerichtet. Die Summe ist eine Relation in Sym²A⊗M. Der Normalenpreis braucht nur Sym²A⊗⟨α⟩ ⊆ U_c und den vollen Normalenspann. Beides gilt auch bei drei beteiligten Punkten. |
| Ein Ω außerhalb trägt eine äußere Nicht-null-Komponente | trägt | Sonst wären beide äußeren Labels null, also auch das innere, und das Ω wäre inaktiv. |
| Ein eindeutiger reiner K-Pfad am Punkt S = P(t)+R in einer Farbe c* | trägt | **Hergeleitet:** Werte an R und an den Paketpunkten von t sind k, sonst wäre eine Klasse null. Die Punktsumme muss verschwinden. Nach f₁ = 1 gibt es nur einen reinen K-Pfad. |
| Liste der erlaubten Punkte | trägt mit Präzisierung (P5) | Bei „e₁+e₂ an P₁“ kann der gesammelte Wert an P₁ verschwinden. Dann ist P₁⊗(x + r_{1,c}) ein Vertreter von e₂ an P₁. Das schließt der erste Punkt der Liste aus. Das Ergebnis bleibt. |
| K-Paketpreis | trägt | **Hergeleitet:** (P_i⊗k, P_i⊗k, 0) läge in V ∩ (A⊗⟨k⟩)³, neben dem reinen S⊗k. Das ist Rang zwei, gegen f₁ = 1. |
| Schlüsselzählung 2 + 2 + 0 + 2 = 6 < 8 | trägt | **Hergeleitet** wie bei Dot. **Nachgerechnet** (`schluessel.py`): eigene, großzügigere Regeln aus der Rohrelation, alle 42 Linksformen × 15 Labeltupel, alle c* und alle K-Tabellen unter dem K-Paketpreis. Höchstens sechs zulässige Schlüssel, davon vier außen. |
| Gleiche Paketpunkte: alle aktiven Ebenen in ⟨P,S⟩, gegen den Außengeradensatz | trägt | **Nachgerechnet** (`schluessel.py`): Bei P = 1, S = 2 gibt es keine Konfiguration mit einem zulässigen Schlüssel außerhalb ⟨P,S⟩. |

**Ergebnis zu §6:** Der Binärzweig fällt für jede Breitensignatur mit max β_c ≤ 8.

### 7. TZ §6: Rangpreis aus den inaktiven Endpunkten

| Schritt | Urteil | Begründung |
|---|---|---|
| Ψ und χ töten 21 Paardifferenzen und zwei Paketsummen; gemeinsamer Rang ≤ 16 | trägt | **Hergeleitet:** Ψ(P_i⊗Σ_c r_ic) = σ_i Σ_c 1/λ_c = 0. χ ebenso mit γ_i. Binär unabhängige Vektoren bleiben über F unabhängig. |
| w ≥ 12 − h; Ψ(A⊗K_f) = N∧W ⊕ Λ²L⊗N_W; dim N_W ≥ ⌈w/2⌉ | trägt | **Hergeleitet:** ℰ hat einen eindimensionalen F-Kern. N∧· ist auf L_F⊗M injektiv. P∧ℰ(x) und Q∧ℰ(x) geben die beiden Koeffizienten. |
| ker χ = A⊗K_f + B^E | trägt | Weil (1⊗fℰ)(B^E) = U. |
| Inaktive Ω: Rest im χ-Kern, Ψ-Wert (p∧q)⊗α; also α_ω ∈ N_W und j − 1 ≤ 3 dim N_W | trägt mit Präzisierung (P6) | Dot nennt die Schritte ohne Rechnung. Siehe P6. |
| 2h + max(⌈(12−h)/2⌉, ⌈(j−1)/3⌉) ≤ 17 | trägt | rank(Ψ,χ) = dim χ + dim Ψ(ker χ), und χ ist surjektiv auf C mit dim C ≥ 3h − 13. **Nachgerechnet** (L7): Das Modell proportional4 (h ≥ 7) fällt genau bei j ≥ 11. |

### 8. DT §3: Acht-Slot-Quotient

| Schritt | Urteil | Begründung |
|---|---|---|
| Acht rechts unabhängige Endpunkte in Farbe 1 und 2; W₂ ⊆ W₀ + W₁ | trägt | **Hergeleitet:** β_c = r_c = 8, also bilden die inaktiven Farbpfade eine Basis von B_c. W_c ist der Spann ihrer Rechten, w_c = 8, also sind diese unabhängig. x_i² = x_i⁰ + x_i¹ mit x_i⁰ ∈ W₀. |
| X = W₀ ⊕ W₁ | trägt | Mit P3 und 5 + 8 = 13. |
| In Slot i genau R_i⊗e_i, S_i⊗e_i; R_i ≠ S_i; L_i enthält nicht beide Paketpunkte | trägt | **Hergeleitet:** Ein reiner Pfad P⊗r ∈ B₁ hat in Slot i den Anteil c_iR_i, also r̄_i = 0, falls P ≠ R_i. Außer R_i, S_i trägt kein reiner Pfad zu Slot i bei. Bei L = L_i fehlte Slot i im äußeren Spann. |
| Ausgabequotient der Dimension acht, gemessen mit n_i; inaktive Ω haben Rest null | trägt | **Hergeleitet** mit L1: Der Rest des inaktiven Ω_i ist (p+q)⊗x_i⁰, projiziert null. Partnerkorrekturen geben Vielfache von R_i⊗e_i, S_i⊗e_i. |

### 9. DT §4: Relationsbudget, Rang acht

| Schritt | Urteil | Begründung |
|---|---|---|
| Drei Slotgleichungen mit gemeinsamem Schlüssel, freiem λ, μ | trägt | **Hergeleitet:** Klasse = Σ_k t_{ck}F_c(e_k), Paketwert P_k⊗r_{k,c}. B₀ projiziert auf null. B₁ und B₂ tragen in Slot i nur R_i bzw. S_i. |
| Restwert (1), unabhängig von der Rechtswahl | trägt | **Nachgerechnet** (`slots.py`): eigener Aufbau der Produkte, Abzug der Paket-Y (P_k,0) und (0,P_k) und der reinen Partner, Pfad null geprüft, Kreuzblock mit n gemessen. 299 536 bzw. 231 552 Lösungen über alle Slottypen und Schlüssel, alle gleich (1). Je Schlüssel und Slot höchstens ein Wert. Paketsummen geben m_k. |
| „Nur die Paketsummen und die acht aktiven Reste bleiben“ | trägt mit Präzisierung (P7) | Dots Begründung („Sektion vor Projektion“) erfasst nur Kombinationen mit Pfad null **vor** der Projektion. Elemente v ∈ V ∩ (A⊗W₀)³ außerhalb von B₀ liefern Kombinationen, deren Pfad erst nach der Projektion verschwindet. Sie tragen keinen Restwert, siehe P7. |
| x linear in a_i; Restspalten im Spann von m₁, m₂ und sechs Merkmalen; Rang ≤ 3 dim F₀ + 2; also dim F₀ = 2 und Merkmalsmatrix vom Rang acht | trägt | **Hergeleitet:** n(q)·x und n(P_k)a_k0 sind Kombinationen der n_j a_k0. Bei dim F₀ ≤ 1 gibt eine Relation c₁a₁₀ + c₂a₂₀ = 0 drei Relationen unter den Merkmalen. |

### 10. DT §5: Schlüsselreduktion

| Schritt | Urteil | Begründung |
|---|---|---|
| t₀kP_k ∈ ⟨p⟩; 174 bzw. 198 Schlüssel | trägt | Die rechte Seite der ersten Gleichung ist linear in a und liegt auf einem Spannsystem von F₂² in ⟨p⟩. **Nachgerechnet** (`slots.py`): 174 bzw. 198. |
| C(key) = (t₁₁P + t₀₁q, t₁₂Q + t₀₂q); acht Schlüssel müssen sechs Dimensionen spannen | trägt | **Nachgerechnet** für alle reduzierten Schlüssel, alle n und alle a. **Hergeleitet:** M = Φ·(e₁, e₂, c_j) mit Φ = (m₁, m₂, sechs Merkmale). Rang acht erzwingt, dass Φ invertierbar ist und die c_j den Merkmalsteil spannen. |
| Quotient (A/⟨P⟩) ⊕ (A/⟨Q⟩): je zwei Schlüssel mit unabhängigem q mod P bzw. q mod Q; bei P = Q vier Schlüssel mit unabhängigem t₀⊗q̄ | trägt | Direkt aus C(key). |

**Ergebnis zu §§8–10:** Die Schlüsse tragen. Ob kein Achtersatz existiert, entscheidet der Volltest in DT §6. Er ist nicht Gegenstand. Sein Lauf reproduziert die Referenzen (siehe unten). Seine Abschneideregel über den Koeffizientenrang sechs ist durch §5 gedeckt, weil nach P7 keine Zusatzspalten auftreten.

## Präzisierungen

**P1 (PV §2, Fall h = 4: Wahl der reinen Basis).** Dot zählt „16 innere Paarprodukte“. In L²⊗K_f² liegen aber nur die Paarprodukte reiner **Basis**vektoren an inneren Punkten. Das sind 2k Stück mit k ≤ 8. Die Zählung P2 erzwingt k = 8 nicht. Zum Beispiel können zwei äußere Basisvektoren N⊗r und (N+P)⊗r zusammen den inneren Pfad P⊗r ergeben. Abhilfe (**hergeleitet**):
- Die Partnerabbildungen sind linear, etwa n⊗x ↦ (n,n)⊗(x,0) (**nachgerechnet**, L2).
- Der Paarspann ist daher Σ_c (lin_c(B_c) + lin′_c(B_c)) und hängt nicht von der reinen Basis ab. Er hat Dimension 42, weil τ(B^E) Dimension 21 hat (OP K1).
- Für jede reine Basis von B bilden die 42 Partner eine Basis desselben Paarspanns. Mit den übrigen 22 Produkten (sechs Paket-Y, 16 Ω) bleibt die Menge eine Rang-eins-Basis von R. κ₀, Pakete und Schlüssel ändern sich nicht.
- B_innen wird von den acht reinen Endpunktpfaden aufgespannt. Wähle die reine Basis so, dass sie diese acht enthält. Dann liegen genau 30 Basisprodukte im 30-dimensionalen Raum, und der Schluss auf ⟨2,2,9⟩ ≤ 30 trägt.

**P2 (PV §2, die Zählung 8 + 13).** Sei f⊗1: B_c → X die Kontraktion links, farbweise.
- Ihr Kern ist B ∩ (L⊗X)³ ⊇ B_innen. Ihr Bild ⊕_c f(B_c) hat eine Summe Σ_c f(B_c) = X, weil die äußeren reinen Rechten X spannen (P3).
- dim B_innen ≥ 8: Die acht Endpunktpfade E_ω⊗ρ_ω sind unabhängig. Unter n⊗x ↦ n⊗ℰ(x) gehen sie auf E_ω²⊗α_ω. Die drei Quadrate der Punkte von L sind unabhängig, und je Punkt sind die α unabhängig.
- Also 21 = dim B ≥ 13 + 8. Gleichheit erzwingt ker(f⊗1) ∩ B = B_innen mit Dimension acht und X = ⊕_c f(B_c).

**P3 (äußerer Rechtsspann).** Für jede Ebene L durch die Paketpunkte, die auch alle Nicht-null-Keilpakete enthält:
- (f⊗1)(V) wird von den äußeren reinen Pfaden (und den äußeren Nullkeil-Paketpfaden) aufgespannt. Paketpfade und innere Pfade gehen auf null.
- Jedes Produkt mit (f(p), f(q)) ≠ 0 hat genau zwei nicht-null skalare Farben. Deren Rechten liegen im Spann W′ dieser äußeren Rechten, also auch x und y.
- Produkte mit f(p) = f(q) = 0 verschwinden. Das eingeschränkte Produktbild liegt also in F₂²⊗W′⊗F₂², enthält aber τ(X). Also W′ = X.

**P4 (PV §3, vierte Zeile).** Ist eine der drei Relationen billig, so liegen ihre Endpunktvertreter modulo B_c im Kern von 1⊗ℰ. Weil D_c/B_c eindimensional ist, folgt U_c = (1⊗ℰ)(B_c). Ihr reiner K₀-Pfad senkt die Dimension um eins.

**P5 (TZ §3, „e₁+e₂ an P₁“).** Der gesammelte Wert an P₁ ist x + r_{1,c} + Korrektur und kann null sein. Ist er k, bräuchte die Relation einen reinen K-Punkt P₁+P₂ ∈ L. Ist er null, so ist P₁⊗(x + r_{1,c}) ein einfacher Vertreter von e₂ an P₁. Das schließt der erste Punkt der Liste aus. Mein Programm lässt beide Werte zu und kommt auf dieselbe Zahl.

**P6 (TZ §6, inaktive Ω).** Für ω = (p,q)⊗(x,y) ist ω minus die drei Partner (p,p)⊗(x,0), (q,q)⊗(0,y), (p+q,0)⊗(0,x+y) gleich τ((p+q)⊗x) (**nachgerechnet**, L1).
- χ: ℰ(x) = p⊗α, also (p+q)⊗fℰ(x) = f(p)·(p+q)⊗α. Das ist null oder ℰ(x+y) ∈ U.
- Ψ: (p+q)∧p⊗α = (p∧q)⊗α.
- Weil der Rest in ker χ liegt, liegt sein Ψ-Wert in N∧W ⊕ Λ²L⊗N_W. Zerlege p∧q = a·Λ²L + N∧ℓ. Ist ℓ ≠ 0, folgt ℓ⊗α ∈ W, also α ∈ N_W. Ist ℓ = 0, folgt das direkt aus dem Λ²L-Teil.

**P7 (DT §4, Pfade mit verschwindender Projektion).** Sei v ∈ V mit v′ = 0 und D-Klasse (t₀, t₁, t₀+t₁) ≠ 0. Eine Produktkombination mit Pfad v hat projiziert Pfad null. Ihr Rest ist der Rest von sec(v) plus Reste aus M. Der Rest von sec(v) ist pro Slot Σ_k t₁k n(P_k)(a_k1 + a_k2) (nur die (0,P_k)-Paket-Y haben einen Kreuzblock außerhalb von ⟨R,S⟩). Das ist Formel (1) mit p = q = 0 („Nulllinks-Schlüssel“).
- Er liegt im Spann von Φ. Also gilt die Rangschranke 3 dim F₀ + 2 auch mit solchen Spalten, und dim F₀ = 2.
- Bei dim F₀ = 2 erzwingt die erste Gleichung t₀ = 0. Dann ist der Rest **null**: n(Σ t₁k P_k a_k1) = n(λR) = 0 und n(Σ t₁k P_k a_k2) = n(μS) = 0, also ist die Summe null. **Nachgerechnet** (`slots.py`): 1648 bzw. 1152 zulässige Nulllinks-Fälle, alle mit Rest null.
- Mehr noch: In Φ-Koordinaten hat diese Spalte den Paketteil t₁ ≠ 0. Bei invertierbarem Φ wäre sie also nicht null. Bei Rang acht gibt es solche v daher gar nicht: V ∩ (A⊗W₀)³ = B₀.

Der Volltest in DT §6 betrachtet nur die 630 echten Schlüssel und schneidet am Koeffizientenrang sechs ab. Nach P7 ist das zulässig.

**P8 (DT §3).** „Rechts unabhängige Endpunkte“ folgt aus r_c = β_c = 8 (die inaktiven Farbpfade sind eine Basis von B_c) zusammen mit w_c = 8, nicht aus r_c = 8 allein.

## Läufe

**Rechenblock 1: Dots drei Reproduktionen** (`PYTHONSAFEPATH=1 bash run.sh`, jeweils im Berichtsordner). Ich habe sie nicht beurteilt.
- `chatgpt-13-3-pi-vier/`: Exitcode 0, 286 s, „Alle Ausgaben stimmen mit den Referenzen überein.“
- `chatgpt-13-3-pi-vier-theta-zwei/`: Exitcode 0, 27 s, „Alle sechs Referenzvergleiche stimmen.“
- `chatgpt-13-3-dambrosio-transfer/`: Exitcode 0, 23 s, „Referenzen stimmen; Exitcode 0.“ Ausgaben `basepairs 14400 basegood 2080 basecand 80 witness 0` und `first 72 basegood 0 basecand 0 witness 0`, wie im Bericht.

**Rechenblock 2: eigene Stichproben** (`gegenlesung-13-3-pi-vier-werkzeuge/run.sh`, Python 3, nur Standardbibliothek, etwa 12 s). Kein Code aus Dots Ordnern.
- `lemmata.py`, L1–L7: Lift eines Produkts durch drei reine Partner, Partnerabbildungen, Kontraktion Λ²A/Λ²L ≅ L, Zusatzklasse im Fall h = 5, Gewichte und Normalenprojektion über GF(2¹⁶), Querbudget und Falltabelle, Rangpreis bei proportional4.
- `schluessel.py`: großzügige Schlüsselzählung im Binärzweig, verschiedene und gleiche Paketpunkte.
- `slots.py`: eigener Slotaufbau des Transfers, Formel (1), Wahlunabhängigkeit, Paketsummen, Nulllinks-Schlüssel, Reduktion 174/198, Koeffizientenform C(key).

Alle drei Ausgaben werden mit `ref/` verglichen.

## Teil 2: Was sich ergibt (vermutet)

1. **Eine Gleichheit als neuer Filter.** Aus P7 folgt: Wo die Acht-Slot-Bilanz Rang acht verlangt, gilt V ∩ (A⊗W₀)³ = B₀, also ist der Schnitt in W₀ rein und gleich β₀. Vermutet: Dieselbe Rechnung gibt in jeder Slotarchitektur mit verschwindendem reinem Farbblock eine Lemma-S-artige Gleichheit für den Schnitt im Kern der Projektion. Das könnte in den Zeilen (6,7,8) mit j = 13 eine Ausnahmeachse kosten. Dot schlägt diese Zeilen in DT §7 als nächsten Transfer vor.
2. **Der Außengeradensatz braucht κ₀ ≤ 8 vielleicht nur bei h = 4.** Die Fälle h ≥ 5 in PV §2 benutzen κ₀ nur, um h ≤ 5 zu erhalten. Das Zusatzklassen-Argument (höchstens eine Dimension, gebraucht 3h − 13 ≥ 2) und der Fall γ = 0 (3h ≤ 13) gelten für jedes h ≥ 5. Vermutet: Der Satz gilt dann ohne κ₀-Schranke, außer im Fall h = 4. Das wäre nützlich, falls Zeilen mit größerem κ₀ wieder auftauchen.
3. **TZ §2 als kürzerer Beweis für PV §2.** Das Kreuzblock-Argument aus TZ §2 („jedes Produkt hat seinen projizierten Kreuzblock in U“) ist kürzer als die Fallunterscheidung h = 4 / h = 5. Vermutet: Es lässt sich auf den Fall „alle aktiven Ω in L“ übertragen, sobald man zeigt, dass σ(T) in Λ²L⊗M liegt. Dann bliebe nur der ⟨2,2,9⟩-Schritt.

## Gelesenes, Offenlegung, Verbrauch

**Gelesen:**
- CLAUDE.md, der Auftrag, PROTOKOLL.md Abschnitt 5;
- die drei Berichte ganz;
- KG ganz;
- PD §§1–4;
- OP Teil 1 §§1–2;
- `chatgpt-13-3-pi-zwei-schluss.md` §3;
- in `erkundung/a10-a12/codex-astra-a11-a12-f2.md` die Zeilen zur Zahl 55;
- Dots Programme `keysearch.cpp`, `gen.py`, `reduce.py` und `run.sh` des Transfers (nur gelesen, um die Abschneideregel zu kennen; nicht beurteilt).

**Nicht gelesen:** STATUS.md, LOG.md, `pruefvermerke/`, `archiv/`, GP nur über die Zitate in KG.

**Offenlegung:** Die Berichte enthalten eigene Belegtabellen und Selbsteinschätzungen Dots. KG enthält Urteile zu den Eingängen. Beides habe ich gesehen. Aus dem Projektgedächtnis war nichts eingeblendet.

**Verbrauch:** keine Subagenten, zwei Rechenblöcke (etwa sechs Minuten und unter einer Minute), keine Fremdmodell-Anfragen. Dauer der Sitzung etwa anderthalb Stunden.
