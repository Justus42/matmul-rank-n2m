Außerhalb der Stufen, ungeprüft, kein Status.

# Warum ⟨3,2,m⟩ spart: zwei Rahmen, zwei Transporterräume, und wo Ivanovs Technik endet

**Auftragsnummer:** `fable-ersparnis-und-steigung` (`erkundung/moonshots/auftrag-fable-ersparnis-und-steigung.md`). **Autor:** Claude Code (Fable), eine Sitzung, keine Subagenten, keine Fremdmodelle. **Datum:** 22./23.12.2026.

## Kurzantwort

1. Die Ersparnis k (Produkte unter 5m) lässt sich an zwei Zahlen ablesen, die ein Programm aus jedem Verfahren berechnet: **k ≤ n/3 und k ≤ T/2**.
2. Hopcroft–Kerr hat n ≤ 1 und T = 0. Alle 13 gerechneten Sparblöcke haben genau T = 2k. Die mit drittem Körperelement haben auch genau n = 3k.
3. **Warum nur (2,2) und (2,3) sparen:** Ivanovs Untergrenze braucht drei freie Zeilen oder zwei freie Zeilen mit zwei freien inneren Koordinaten. Nur diese beiden Formate haben weder das eine noch das andere.
4. **Negativ und scharf:** Ivanovs Technik gibt bei (2,3) genau Yangs 24m/5. Sein Wachstumsargument findet in den Sparblöcken nichts zum Iterieren.
5. Zählen allein trägt bis 39/8 oder 44/9, und nur unter Zusatzannahmen, die in allen gerechneten Verfahren gelten. Bis 54/11 fehlt ein geometrisches Argument.
6. **Vermutet:** Steigung 54/11 bei mindestens drei Körperelementen, 79/16 über F₂ (schwächer belegt). Beides steht in §8 als Ungleichung.
7. Der Bericht enthält keine neue Schranke. Der erste der beiden Rahmen ist der bekannte bewegte Rahmen des Projekts. Neu sind nach meinem Lesestand der Vergleich mit Ivanov und der zweite Rahmen.

---

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: mit einem Programm aus `fable-ersparnis-und-steigung/` selbst gerechnet. *übernommen (Fundstelle)*: aus der genannten Datei, nicht nachgerechnet. *vermutet*: nicht belegt. Eine Kennzeichnung gilt bis zur nächsten. Nichts hier ist gegengelesen. Kein Lean.

**Lesestand.** `main` bei `a9e4a638fa8e00df1c3f83fad9216f130894f1e3`. Ivanovs Repo github.com/AIV5/mmfield bei `ce538c8697704cb86054a7066ba667f47427b9b9`, daraus `PROOFS.md` und `notes/MMField-en.tex`, Abschnitte 6 und 7. Gelesen habe ich das Lagebild, die Ivanov-Lesenotiz, Astras Bericht `moonshots/openrouter/astra-32m-dichte-netze.md`, `moonshots/chatgpt-desargues-potential-grenze.md`, `moonshots/claude/fable-zweiter-term.md`, `a10-a12/fable-beweisarchitektur.md` §§1–3, `char2-allgemein/chatgpt-steigung-39-8.md` §1 und aus `versuche/` vor allem V-K1, V-QA1, V-N1, V-O56. Den übrigen Bestand habe ich nur über Suchen angesehen. Wo ich „nach meinem Lesestand neu“ schreibe, ist das keine Aussage über den ganzen Bestand.

**Schreibweise.** Ein Verfahren der Länge r über K ist AB = Σ_t ⟨A_t, A⟩⟨B_t, B⟩ C_t mit A_t ∈ K^{3×2}, B_t ∈ K^{2×m}, C_t ∈ K^{3×m}. Es sei k = 5m − r. Auf K^r rechne ich koordinatenweise. Γ(z) = Σ_t z_t C_t. J = [[0,1],[−1,0]].
- **Farbe** φ ∈ K²: linker Wert ℓ_φ(t) = A_t φ ∈ K³, rechter Wert ρ_φ(t) = B_tᵀJφ ∈ K^m. Das ist das Wörterbuch aus `a10-a12/fable-beweisarchitektur.md` §1, nur mit beliebiger Farbe.
- **Zeile** v ∈ K³: A_tᵀv ∈ K².
- Ω ist die Menge der Stellen mit linkem Rang zwei.
- Brent für A = vφᵀ, B = u xᵀ: Σ_t (vᵀA_tφ)⟨B_t, u xᵀ⟩ C_t = (φ·u) v xᵀ.

Alle Rahmen brauchen eine Farbe und eine Zeile in allgemeiner Lage. Über kleinen Körpern rechne ich deshalb über einer Erweiterung. Das Verfahren und sein Rang ändern sich dabei nicht, die Profile sind Größen über dem algebraischen Abschluss.

## 1. Der Rahmen und das Wörterbuch zu Ivanov

**Übernommen (Ivanov, `notes/MMField-en.tex` Abschnitt 6).** Ivanov normiert an einer Rang-eins-Matrix A₀ = v₀φ₀ᵀ, an der kein linker Faktor verschwindet, und arbeitet im Quotienten „Kern des Dekoders modulo Bild einer Eingabeabbildung“.

**Hergeleitet.** In der Schreibweise oben ist das für ⟨3,2,m⟩:
- d₀(t) = v₀ᵀA_tφ₀ ≠ 0 für alle t; a_i = (v_iᵀA_tφ₀)/d₀ für i = 1, 2 mit einer Basis v₀, v₁, v₂; ε = (v₀ᵀA_tφ₁)/d₀ für eine zweite Farbe φ₁.
- p(x) = (d₀(t)·ρ_{φ₀}(t)·x)_t für x ∈ K^m, und P = {p(x)}, Dimension m. Q = ker Γ, Dimension r − 3m. Brent gibt P + a₁P + a₂P ⊆ Q.
- Ivanovs J ist Q/P, Dimension r − 4m = m − k. Seine F_i sind x ↦ [a_i·p(x)].
- H = {h ∈ P : a₁h, a₂h ∈ P} ist der gemeinsame Kern von F₁ und F₂ (bei Ivanov N). W = {h ∈ H : a₁h, a₂h ∈ H}.

**Übernommen (`char2-allgemein/chatgpt-steigung-39-8.md` §1).** Das Projekt nennt meinen Raum P dort J, hat dieselben H, W, I und die Zahlen n = dim H, s = dim W, v = n − s, g, d, e, h\*. Ivanovs Rahmen ist also der skalierte bewegte Rahmen des Projekts. Die Identitäten DIM1 und DIM2 sind in beiden Sprachen dieselben Aussagen (§3).

## 2. Die Indexformel und warum nur (2,2) und (2,3) sparen

**Hergeleitet (Umordnung von Ivanovs Abschnitt 7 zu einer Gleichung).** Für ⟨n,2,m⟩ mit n Zeilen, Länge r und Δ = r − (n+2)m wähle den Rahmen wie oben und d Zeilen v₁,…,v_d außer v₀. Es sei π die Projektion der Ausgabe auf diese d Zeilen. Setze

  𝔅 : J^d → (K^m)^d, 𝔅(z₁,…,z_d) = πΓ(a₁z₁ + … + a_d z_d).

𝔅 ist wohldefiniert, weil πΓ(a_i p) = 0 für p ∈ P gilt. Wegen dim J = m + Δ ist

  **dim ker 𝔅 − dim coker 𝔅 = d·Δ.**

Zwei Dinge sind bekannt:
- **Koszul-Paare.** Für x und i < l liegt (a_l p(x) an Stelle i, −a_i p(x) an Stelle l) im Kern. Ihr Spann sei 𝒦.
- **Überdeckung.** Mit G(x) = [p₀(x) − ε·p(x)], wobei p₀ wie p mit u₀ statt Jφ₀ gebildet ist (φ₀·u₀ = 1, φ₁·u₀ = 0), gilt 𝔅(G(x) an Stelle i) + A(F_i x) = (x in Zeile i), mit A[z] = πΓ(εz). Also ist im 𝔅 + A(Σ I_i) alles, I_i = im F_i.

Mit ℓ = dim Σ I_i und den drei Fehlbeträgen κ₁ = dim ker 𝔅 − dim 𝒦, κ₂ = ℓ − dim coker 𝔅, κ₃ = dim J − ℓ, alle ≥ 0, folgt

  **(d+1)·Δ = dim 𝒦 − m + κ₁ + κ₂ + κ₃.**   (1)

**Hergeleitet.** Die Fälle:

| Format (Zeilen, innen) | d | dim 𝒦 | Folge aus (1) | Wahrheit |
|---|---|---|---|---|
| (2,2) | 1 | 0, es gibt kein Paar | 2Δ = −m + κ, also Δ ≥ −m/2 | scharf: ⌈7m/2⌉ (übernommen, Shitov laut Lagebild) |
| (3,2) | 2 | m − n, eine Familie (a₂p, −a₁p) | 3Δ = −n + κ, also **3k ≤ n** | 5 − Steigung zwischen 1/11 und 5/34 (B-043) |
| (n,2), n ≥ 4 | 3 | ≥ ℓ, drei Familien | 3Δ ≥ κ₁ + κ₂ ≥ 0 | Steigung n + 2 (übernommen, Ivanov) |
| (3,3) | 2 | 2m − dim H, H ⊆ (K^m)² | Δ ≥ 0 | Steigung 6 (übernommen, Ivanov) |

- Zeile (n ≥ 4): Bei drei Zeilen überdecken die Paare (1,2) und (1,3) an der ersten Stelle I₂ + I₃, und die Paare (2,3) liefern im Kern dieser Projektion mindestens dim I₂ weitere Dimensionen. Bei der Ordnung dim I₁ ≤ dim I₂ ist das zusammen mindestens ℓ (übernommen, Ivanov Abschnitt 7; die Einsetzung in (1) ist hergeleitet).
- Zeile (3,3): übernommen aus Ivanov Abschnitt 7. Dort liegen für x ∈ H beide Koordinaten in beiden Zeilen im Bild von 𝔅.
- Zeile (3,2): Die einzige Familie hat Dimension m − n, weil ihr Kern genau H ist.

**Hergeleitet (Antwort auf „was erlaubt, was verbietet“).** Ein Rahmen hat zwei Kennzahlen: d = Zeilen − 1 und die Zahl der freien inneren Koordinaten, innen − 1. Ivanovs Untergrenze Δ ≥ 0 greift, sobald das Format einen Rahmen mit d ≥ 3 hat oder einen mit d = 2 und zwei freien inneren Koordinaten. Wegen der Symmetrie des Tensors darf man Zeilen und innere Dimension tauschen (§4). Die Formate, die keinen solchen Rahmen haben, sind genau (2,2) und (3,2). Dort ist die rechte Seite von (1) nicht von selbst ≥ 0:
- bei (2,2) fehlt jede Koszul-Relation, und der volle Betrag m/2 ist erreichbar;
- bei (3,2) fehlt gegenüber m genau die Dimension von H. Jedes gesparte Produkt kostet drei Dimensionen von H.

## 3. ⟨3,2,m⟩ im ersten Rahmen: Transporter

**Hergeleitet.** Aus (1) mit d = 2 und dim 𝒦 = m − n:

  **n = 3k + κ₁ + κ₂ + κ₃.**   (2)

**Übernommen (`pruefung-chatgpt-wegekarte-steigung-fuenf.md`, Punkt 2; `char2-allgemein/chatgpt-m18-f2-fortsetzung.md`, Zeile mit n = 3k + g + d + e).** Das ist die Defizit-Brücke D = n − g − d − e = 3(5m − r) des Projekts. Es ist κ₃ = g und κ₁ + κ₂ = d + e. (2) ist also nicht neu. Neu ist nach meinem Lesestand nur die Herkunft als Index von 𝔅 und damit der Vergleich in §2.

**Hergeleitet (Transporter).** Es sei

  𝒢_φ = {G ∈ K^{3×m} : G·ρ_φ(t) ∈ K·ℓ_φ(t) für alle Stellen t}.

Dann ist H ≅ 𝒢_{φ₀} über G ↦ p(Gᵀv₀), und n = dim 𝒢_{φ₀} hängt nicht von v₀ ab.
- Begründung: h = p(x) liegt in H genau dann, wenn es x₁, x₂ gibt mit (v_i·ℓ(t))(x·ρ(t)) = (v₀·ℓ(t))(x_i·ρ(t)). Die Matrix G mit v_aᵀG = x_aᵀ (x₀ = x) erfüllt dann Gρ(t) = [(x·ρ(t))/(v₀·ℓ(t))]·ℓ(t). Umgekehrt gibt jedes G ∈ 𝒢 ein solches x. Die Abbildung ist injektiv, weil die ρ(t) den K^m aufspannen. ∎
- Ein Transporter ist also eine lineare Abbildung vom Spaltenraum in den Zeilenraum, die an jeder Stelle den rechten Wert auf ein Vielfaches des linken Werts schickt. (2) sagt: **k ≤ dim 𝒢_φ / 3 für jede Farbe in allgemeiner Lage.**
- Gilt G ∈ 𝒢_φ für alle Farben, so ist G·B_tᵀJ = t_t·A_t auf Ω. Die Substitution B = J AᵀG macht dann aus jedem Rang-zwei-Produkt ein Quadrat t_t·⟨A_t, A⟩², und die Ausgabe wird A J Aᵀ G, also die 2×2-Minoren von A. An einer Sternstelle mit linkem Faktor p c_tᵀ ist G·B_tᵀJ = p w_tᵀ, und das Produkt wird (pᵀA c_t)(pᵀA w_t). Ein Transporter ist eine Darstellung der Minoren durch Quadrate der Ω-Formen und sternlokale Formen.

**Hergeleitet (Koszul-Zählung; im Projekt DIM2).** Es sei K_φ der Raum der linearen Syzygien von P, also der Y ∈ K^{3×m} mit ℓ_φ(t)ᵀ Y ρ_φ(t) = 0 für alle t (φ = φ₀). Seine Dimension ist m + k + g. Jeder Transporter gibt drei Syzygien v⊗Gᵀv′ − v′⊗Gᵀv. Der Kern dieser Abbildung Λ²K³ ⊗ H → K_φ ist genau W (punktweise Exaktheit des Koszul-Komplexes). Also 3n − s ≤ m + k + g, und mit h\* = m + k + g − 3n + s ≥ 0 und (2):

  **m − 8k = h\* + 2g + 3(d + e) − s.**   (3)

Bei s = 0 folgt m ≥ 8k, also Steigung ≥ 39/8. Das ist die bekannte 39/8-Route (übernommen: `char2-allgemein/chatgpt-steigung-39-8.md`; über F₂ ist s = 0 dort Lemma F).

**Hergeleitet (eine Stufe tiefer).** Es sei ρ_H die Dimension der linearen Relationen h₀ + a₁h₁ + a₂h₂ = 0 mit h_i ∈ H. Wegen H + a₁H + a₂H ⊆ P ist 3n − ρ_H ≤ m, mit (2) also

  **m ≥ 9k + 3(g + d + e) − ρ_H.**   (3′)

Bei ρ_H = 0 folgt m ≥ 9k, also Steigung ≥ 44/9 ≈ 4,889. Aus W ≠ 0 folgt ρ_H > 0, die Annahme ρ_H = 0 ist also stärker als s = 0. Ob (3′) im linearen Programm des Projekts schon als Zeile steht, habe ich nicht abgeglichen; die Kettenidentitäten in V-K1 sind von dieser Art.

**Hergeleitet (kleines Lemma; im Bestand nicht gesucht).** Für jede Farbe φ und jedes h = p(x) ≠ 0 spannen die Werte ℓ_{φ′}(t) über den Träger von h den ganzen K³ auf, für jede zweite Farbe φ′.
- Begründung: Brent mit A = vφ′ᵀ und B = Jφ xᵀ gibt Σ_{t im Träger} (v·ℓ_{φ′}(t))(ρ_φ(t)·x) C_t = det(φ′,φ)·v xᵀ. Lägen die ℓ_{φ′}(t) in einer Ebene, so gäbe ein v senkrecht dazu links null und rechts nicht. ∎
- Folge: P enthält bei allgemeiner Farbe kein Element, das auf Stellen mit einem einzigen linken Punkt lebt. Ein unter a₁, a₂ invarianter Teilraum von P wäre eine Summe solcher Elemente. Also gibt es keinen invarianten Teilraum, und die Kette P ⊇ H ⊇ W ⊇ I ⊇ … endet bei null.
- Das schließt Profile mit v = 0 und n > 0 aus. Es gibt aber keine lineare Schranke für s, denn aus der Injektivität von (a₁,a₂) auf den Kettenquotienten folgt nur s − i ≤ 2v (übernommen: V-K1, Punkt 1).

## 4. ⟨3,2,m⟩ im zweiten Rahmen: transponiert

**Hergeleitet.** tr(A·B·Nᵀ) ist in den drei Faktoren zyklisch symmetrisch. Liest man ⟨3,2,m⟩ als ⟨2,3,m⟩ (erste Matrix Aᵀ, zweite Matrix N ∈ K^{3×m}, Ausgabe gegen B gepaart), so tauschen B_t und C_t die Rollen, die linken Faktoren bleiben. Der Rahmen hat jetzt eine freie Zeile und zwei freie innere Koordinaten. An die Stelle der Ebene der linken Punkte A_tφ₀ tritt die Gerade der Punkte A_tᵀv₀.
- P′ = {(⟨C_t, N⟩)_t : N verschwindet auf der Zeile v₀}, Dimension 2m. Der einzige Operator ist ε.
- H′ = {θ ∈ P′ : εθ ∈ P′}, W′ = {θ ∈ H′ : εθ ∈ H′}, I′ ebenso. n′, s′, i′ seien die Dimensionen.
- Brent gibt d₀P′ + d₀εP′ ⊆ Q_B = {z : Σ z_t B_t = 0}, Dimension r − 2m. Der Rang von θ ↦ [d₀εθ] in Q_B/d₀P′ ist 2m − n′ und höchstens m − k. Mit g′ = (m − k) − (2m − n′) ≥ 0 ist n′ = m + k + g′.
- ε ist auf H′/W′ → P′/H′ injektiv. Mit z = (2m − n′) − (n′ − s′) ≥ 0 folgt

  **s′ = 2k + 2g′ + z.**   (4)

**Hergeleitet (Lesart).** θ ∈ W′ heißt: Es gibt eine lineare Abbildung Ξ von K^{3×m} in die binären quadratischen Formen, die auf der Zeile v₀ verschwindet, mit **Ξ(C_t) ∈ K·(A_tᵀv₀)²** für alle t. Das sind Transporter zweiter Ordnung von den Ausgabefaktoren auf die v₀-Zeile der linken Faktoren. (4) sagt: **k ≤ dim W′(v₀)/2 für jede Zeile in allgemeiner Lage.** H′ sind die Transporter erster Ordnung, Θ(C_t) ∈ K·A_tᵀv₀; davon gibt es immer mindestens m + k.

**Hergeleitet (Kronecker-Gestalt).** Ein Raum mit einem Operator zerfällt in Kronecker-Blöcke. Ohne Schlupf (g′ = z = 0) und mit i′ = 0 ist

  P′ ≅ L₁^{m−3k} ⊕ L₂^{2k}.

Hopcroft–Kerr ist L₁^m. Jeder Block L₂ spart ein halbes Produkt. Aus der Konvexität der Kette (n′ − s′ ≥ s′ − i′) folgt bei i′ = 0 nur m ≥ 3k, also 14/3. Diese Zahl steht schon in der Wegekarte als Grenze der grenzrangfesten Werkzeuge (übernommen: Archiv-Übergabe bis 14.12., Abschnitt zur Wegekarte); ob es derselbe Grund ist, habe ich nicht verfolgt.

**Übernommen (Astra, `astra-32m-dichte-netze.md` (13)).** Im Kernmodell ist die Zahl der Atomgewichte T = 2k + h + 3σ. **Nachgerechnet:** In allen Blöcken ist s′ = 2k, beim 486er also 18 = Astras T. **Vermutet:** W′(v₀) ist Astras Raum der global verträglichen Sternrelationen, bis auf einen von v₀ abhängigen Faktor je Stelle. Die Gleichheit der Räume habe ich nicht hergeleitet.

## 5. Rechnungen

**Nachgerechnet** (`profile.py`, zwei Zufallsrahmen mit gleichem Ergebnis; rationale Verfahren modulo 32003, binäre über GF(2¹⁶); Brent vorher im Programm kontrolliert). Verfahren aus `verfahren/` und `erkundung/steigung-fuenf/pappus/`.

| Verfahren | m | r | k | \|Ω\| | n | s | g | d+e | h\* | n′ | s′ | i′ | g′ | z |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Schulverfahren, m = 1 | 1 | 6 | −1 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 2 |
| Hopcroft–Kerr 5 / 7 / 8 | 5 / 7 / 8 | 5m | 0 | m | 1 | 0 | 0 | 1 | 2 / 4 / 5 | m | 0 | 0 | 0 | 0 |
| Hopcroft–Kerr 6 | 6 | 30 | 0 | 6 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 0 |
| HK 5 ⊕ Schulverfahren 1 | 6 | 31 | −1 | 5 | 1 | 0 | 0 | 4 | 2 | 5 | 0 | 0 | 0 | 2 |
| 64er (zwei Dateien) | 13 | 64 | 1 | 14 | 3 | 0 | 0 | 0 | 5 | 14 | 2 | 0 | 0 | 0 |
| 69er | 14 | 69 | 1 | 15 | 3 | 0 | 0 | 0 | 6 | 15 | 2 | 0 | 0 | 0 |
| 74er | 15 | 74 | 1 | 16 | 3 | 0 | 0 | 0 | 7 | 16 | 2 | 0 | 0 | 0 |
| 79er, rational | 16 | 79 | 1 | 17 | 3 | 0 | 0 | 0 | 8 | 17 | 2 | 0 | 0 | 0 |
| 64er ⊕ HK 5 | 18 | 89 | 1 | 19 | 4 | 0 | 0 | 1 | 7 | 19 | 2 | 0 | 0 | 0 |
| **79er, binär** (zwei Dateien) | 16 | 79 | 1 | 17 | **5** | 0 | 0 | **2** | **2** | 17 | 2 | 0 | 0 | 0 |
| 84er, binär | 17 | 84 | 1 | 18 | 5 | 0 | 0 | 2 | 3 | 18 | 2 | 0 | 0 | 0 |
| 89er, binär | 18 | 89 | 1 | 19 | 5 | 0 | 0 | 2 | 4 | 19 | 2 | 0 | 0 | 0 |
| 123er | 25 | 123 | 2 | 27 | 6 | 0 | 0 | 0 | 9 | 27 | 4 | 0 | 0 | 0 |
| 133er (zwei Dateien) | 27 | 133 | 2 | 29 | 6 | 0 | 0 | 0 | 11 | 29 | 4 | 0 | 0 | 0 |
| 486er | 99 | 486 | 9 | 108 | 27 | 0 | 0 | 0 | 27 | 108 | 18 | 0 | 0 | 0 |

Beobachtungen, alle **nachgerechnet**:
- (2), (3) und (4) gehen in jeder Zeile auf, auch mit Schlupf. Die Zahlen n = 5, e = 2 der binären Verfahren und n = 3 der Pappus-Verfahren stehen schon im Bestand (übernommen: `a10-a12/fable-beweisarchitektur.md` §2 letzter Absatz; `versuche/V-QA1-pappus-quotientenabstieg.md`).
- **Zweiter Rahmen:** Jeder Sparblock hat (2m, n′, s′, i′) = (2m, m + k, 2k, 0) ohne Schlupf, auch die binären. Hopcroft–Kerr hat (2m, m, 0).
- **Erster Rahmen:** Die Blöcke mit drittem Körperelement haben (m, n, s) = (m, 3k, 0) ohne Schlupf. Die binären haben n = 5 = 3k + 2.
- Der Transporterraum hängt in allen Blöcken nicht von der Farbe ab (`colour_dependence.py`, `explore_N.py`).
- In allen Verfahren der Tabelle ist ρ_H = 0: H + a₁H + a₂H hat Dimension 3n (`profile.py`, Spalte `VH`; `transporters.py`). Ebenso ist überall s = 0.
- In den Blöcken ohne Schlupf sind alle Ungleichungen aus Ivanovs Argument scharf: ker 𝔅 besteht nur aus Koszul-Paaren, coker 𝔅 hat Dimension ℓ = dim J, und ker F₁ = ker F₂ = H (`ivanov_frame.py`).
- Beim 486er ist h\* = n = 27. Bei allen anderen Blöcken ist h\* + 3g + 4(d+e) größer als n.

## 6. Das Kriterium

**Hergeleitet.** Für ein Verfahren der Länge 5m − k gilt in jedem Rahmen allgemeiner Lage

  k = (n − g − d − e)/3 = (s′ − z − 2g′)/2.

Notwendig für Ersparnis k sind also mindestens 3k Transporter (§3) und mindestens 2k Transporter zweiter Ordnung (§4). Beides ist ein Rangtest an den Faktoren des Verfahrens (`profile.py`, unter vier Sekunden für alle Verfahren der Tabelle).

**Nachgerechnet.** In allen bekannten Blöcken ist die zweite Bedingung scharf: s′ = 2k, kein Schlupf. Die erste ist scharf genau bei den Blöcken, die ein drittes Körperelement brauchen.

**Zur Körperbedingung.** Die Profile sind Größen über dem Abschluss und sehen den Grundkörper nicht direkt. Was die Rechnung zeigt, ist nur dies: Die Blöcke mit F₂-Koeffizienten tragen im ersten Rahmen Schlupf 2 je gespartem Produkt und bezahlen ihn nach (3) mit sechs Spalten. Deshalb liegen sie bei 16 statt bei 13. Warum über F₂ kein Block ohne Schlupf existiert, erklärt dieser Bericht nicht. Die bekannte Erklärung ist geometrisch: Die Pappus-Figur hat neun Punkte, die Fano-Ebene nur sieben (übernommen: `stufe16/eintragstext-pappus.md` I.3 über das Lagebild).

## 7. Was Ivanovs Technik bei (2,3) leistet

**Hergeleitet.**
1. **Grundschranke.** Aus (1) bleibt 3k ≤ n. Die zweite Aussage seines Arguments, im 𝔅 ⊇ H ⊕ H, gibt 2n ≤ rk 𝔅 = m + k + κ₂ + κ₃. Zusammen m ≥ 5k, also r ≥ 24m/5. Das ist Yang. Mehr enthält der Rahmen ohne Zusatz nicht: Das Profil n = 3k, m = 5k verletzt keine der beiden Ungleichungen.
2. **Wachstum.** Für n + p ≥ 6 zeigt Ivanov nach Δ ≥ 0, dass rk F_i ≤ C·Δ ist (übernommen: `PROOFS.md`, „A single diagonal“). H hat dort kleine Kodimension, die Operatoren a_i vertauschen fast auf einem großen Raum, und das Wachstumslemma für vertauschende Operatoren gibt Δ ≳ m^{1−1/(np−1)}. Bei (3,2) ist die Lage umgekehrt: (2) verlangt ein H der Dimension mindestens 3k, beschränkt rk F_i = m − n aber nicht nach oben. In den Sparblöcken ist rk F_i = m − 3k, und W = 0. Kein Vektor lässt sich zweimal transportieren. Das Wachstumslemma hat nichts zu iterieren.
3. **Scharfe Fassung.** Ivanovs Technik scheitert bei (2,3) genau an der Zahl der Koszul-Familien: Mit einer Familie wiegt 𝒦 die Überdeckung nicht auf, und an die Stelle von „rk F_i ist durch Δ beschränkt“ tritt „dim H ist durch −3Δ nach unten beschränkt“. Alles Weitere bei ihm baut auf der ersten Aussage auf.

## 8. Zwischen 39/8 und 54/11

**Hergeleitet (Umformung).** Mit (2) und (3) ist für c > 5

  m ≥ c·k  ⇔  (8 − c)·v + 3h\* + (c − 2)·g + (c + 1)(d + e) ≥ (c − 5)·s.

| Ziel | Ungleichung im Profil | Stand |
|---|---|---|
| 24/5 (c = 5) | 3v + 3h\* + 3g + 6(d+e) ≥ 0 | gilt immer (DIM1) |
| 39/8 (c = 8) | s ≤ h\* + 2g + 3(d+e) | über F₂ aus s = 0 (übernommen); sonst offen |
| 44/9 (c = 9) | v + 4s ≤ 3h\* + 7g + 10(d+e) | folgt aus ρ_H = 0 nach (3′); sonst offen |
| **54/11 (c = 11)** | **v + 2s ≤ h\* + 3g + 4(d+e)** | offen |
| 79/16 (c = 16) | 8v + 11s ≤ 3h\* + 14g + 17(d+e) | offen; die binären 79er erfüllen sie mit Gleichheit |

**Hergeleitet (Zählen reicht nicht).** Das Profilpaar (m, n, s) = (9k, 3k, 0) mit g = d = e = 0, h\* = k, ρ_H = 0 im ersten und L₁^{6k} ⊕ L₂^{2k} im zweiten Rahmen erfüllt (2), (3), (3′), (4), die Konvexität der Ketten und im 𝔅 ⊇ H ⊕ H. Lässt man ρ_H = k zu, gilt dasselbe für m = 8k mit h\* = 0. Die Lücke bis 54/11 lässt sich also mit den Identitäten dieses Berichts nicht schließen.

**Übernommen und umgerechnet.** Astras Klassenschranke n_Ω ≤ 3T + 2d für Dreiecksatome (`astra-32m-dichte-netze.md` (25)) ist bei σ = h = b = 0 gleichbedeutend mit m ≥ 11k. In dieser Klasse ist Astras d = m − 4T = m − 8k, zahlengleich mit h\* bei g = d = e = s = 0. Die Klassenschranke ist dann die Ungleichung h\* ≥ v. Im zweiten Rahmen heißt sie: **vier Blöcke L₁ je Block L₂.** Der 486er erfüllt beides mit Gleichheit (nachgerechnet, §5). Dots Schranke 59/12 für das Desargues-Modell (`chatgpt-desargues-potential-grenze.md`) liegt darüber.

**Vermutet.**
- **(V1) Körper mit mindestens drei Elementen:** L_K = 54/11. Gleichbedeutend: Für jedes Verfahren gilt v + 2s ≤ h\* + 3g + 4(d + e).
- **(V2) F₂:** L = 79/16. Gleichbedeutend: 8v + 11s ≤ 3h\* + 14g + 17(d + e) für Verfahren mit F₂-Koeffizienten.

Begründung für (V1):
- Drei unabhängige Bauklassen enden bei 54/11 oder darüber (Astra, Dot, die Suchen im Lagebild §2.2; alles übernommen).
- Im Profil ist der beste bekannte Block ein Gleichheitsfall einer Ungleichung mit kleinen ganzen Koeffizienten, und zwar in beiden Rahmen (nachgerechnet).
- Alle 13 Blöcke sind im zweiten Rahmen schlupffrei. Das spricht dafür, dass dort die richtige Buchführung liegt (nachgerechnet; die Deutung ist meine).

Gegen (V1) spricht: Es gibt kein Argument außerhalb von Bauklassen. Die Untergrenze 165/34 aus B-043 entspricht c = 34/5, weit unter 11.

Begründung für (V2), schwächer: Die binären Blöcke 79, 84, 89 haben alle Schlupf 2 und h\* = m − 14, und in der Teilklasse 𝔎\* ist 79/16 scharf (übernommen: Lagebild §2.2). Über F₂ ist die beste Untergrenze 327/67 (übernommen), der Abstand zu 79/16 ist 0,057. Für Erweiterungen von F₂ gilt nach (V1) 54/11; (V2) sagt also eine echte Körperabhängigkeit der Steigung voraus, wie sie Ivanov für n + p ≥ 6 zeigt.

**Hergeleitet (ein möglicher Weg, kein Ergebnis).** Der Hebel, der in (3) noch frei ist, ist s. Für h ∈ W und Formen q vom Grad zwei sei x_q der Vektor mit p(x_q) = q(a)·h. Brent mit zweiter Farbe gibt

  Σ_t c_t · ℓ_{φ′}(t) ⊗ ℓ_φ(t)² ⊗ C_t = det(φ′,φ) · (id ⊗ ξ_h), ξ_h : q ↦ x_q.

Modulo der vollsymmetrischen Tensoren fallen links alle Stellen mit linkem Rang eins weg, weil dort ℓ_{φ′} und ℓ_φ proportional sind. Rechts bleibt für h ≠ 0 etwas übrig. Elemente von W werden also allein von Ω-Stellen getragen, über die Klassen Gerade ⊗ Punkt. Dabei ist S_{(2,1)}K³ der achtdimensionale Kern von K³ ⊗ S²K³ → S³K³. Ist die Abbildung W ⊗ S_{(2,1)}K³ → K^{3×m}, h ⊗ τ ↦ (id ⊗ ξ_h)(τ), injektiv, so folgt 8s ≤ |Ω|, weil die linke Seite im Spann der C_t mit t ∈ Ω liegt. Bei straffen Verfahren ist |Ω| = m + k (übernommen: Zählidentität, `a10-a12/fable-beweisarchitektur.md` §2), und mit (3) gäbe das m ≥ 7k ohne die Annahme s = 0. Die Injektivität habe ich nicht hergeleitet, und ich habe nicht abgeglichen, ob das Kubik-Lemma des Projekts dieselbe Aussage ist.

## 9. Was nicht geklappt hat

Einzelheiten in `versuche/V-ES-ersparnis-zwei-rahmen.md`.
- Eine „vierte Kopie“ von H im Syzygienraum, die m ≥ 11k gäbe: Der Kandidat Σ_Ω t_t C_t hängt von der Skalierung der Stellen ab.
- Kopplung der beiden Rahmen über die Orthogonalität ⟨P, 𝔸P′⟩ = 0: reine Buchführung, P′ ist das orthogonale Komplement von P + a₁P + a₂P + εP.
- Ein Körperkriterium aus den Profilen: nicht gefunden (§6).

## 10. Offen

1. Ist W′(v₀) Astras Raum D (§4)? Dann wäre (4) die rahmenfreie Fassung von T = 2k + h + 3σ für beliebige Verfahren.
2. Gilt i′ = 0 immer, oder gibt es Verfahren mit Blöcken L₃? Mit i′ = 0 und einer Schranke „vier L₁ je L₂“ wäre (V1) gezeigt.
3. Die Injektivität am Ende von §8, und ihr Verhältnis zum Kubik-Lemma.
4. Die Blöcke der Breiten 37, 96 bis 98 und 195 bis 197 habe ich nicht gerechnet. Sie liegen nur über F₃ oder F₁₁ vor, und `profile.py` kann nur Primkörper mit vielen Elementen und GF(2¹⁶).
5. Warum die Blöcke im ersten Rahmen farbunabhängige Transporter haben, weiß ich nicht.
6. Gibt es ein Verfahren mit ρ_H > 0 oder s > 0? Wenn nicht, wäre 44/9 die Schranke aus (3′).

## 11. Programme und Aufwand

Ordner `fable-ersparnis-und-steigung/`, Python mit numpy, eigene lineare Algebra modulo 32003 und über GF(2¹⁶).

| Programm | Inhalt |
|---|---|
| `modp.py`, `check_all.py` | Einlesen, Brent, \|Ω\| |
| `ivanov_frame.py` | Ivanovs Rahmen: ker 𝔅, coker 𝔅, rk F_i, ℓ, dim H, κ₁, κ₂, κ₃; Kontrolle von (1) und (2) |
| `transporters.py`, `explore_N.py`, `colour_dependence.py` | Transporterraum, Abhängigkeit von Farbe und Zeile |
| `koszul_strand.py` | K_φ, Koszul-Syzygien, Prolongation, der gescheiterte Kandidat aus §9 |
| `dual_frame.py`, `vframe_family.py`, `bigraded.py` | zweiter Rahmen, Kette, Wachstumstabellen |
| `profile.py` | Tabelle aus §5, beide Rahmen, beide Körper, mit Blocksummen als Gegenprobe |

Ausgaben und Laufzeiten liegen in `fable-ersparnis-und-steigung/ausgaben/`. Alle Läufe zusammen brauchen unter einer Minute. Ich habe elf kurze Läufe gemacht, zusammen weit unter einem Rechenblock.

Grenzen der Rechnung: Ränge modulo einer Primzahl können kleiner sein als über ℚ. Zwei Zufallsrahmen geben dieselben Zahlen, mehr habe ich nicht getan. Die 486er-Datei ist die rationale Fassung `3x2x99-r486-q-f108.json`.
