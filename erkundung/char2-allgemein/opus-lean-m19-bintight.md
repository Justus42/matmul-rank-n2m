Außerhalb der Stufen, ungeprüft, kein Status.

# R_F₂(⟨3,2,19⟩) ≥ 94 in Lean: erweiterte binäre Form `BinTightY` und ihr Widerspruch

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-m19-bintight.md`, Auftragsnummer `opus-lean-m19-bintight`.
- **Lesestand:** `c330773` („Begleitchat: Lean-Fortschritt und Dot-Bericht aufnehmen, Folgeaufträge“). Das ist der erste Commit auf `main` mit der Auftragsdatei. Gearbeitet habe ich an `d9f8dd9` (Merge von #2015), der `c330773` enthält. Vor dem Bericht stand `origin/main` weiter bei `d9f8dd9`.
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Sechs Rechenblöcke von zwölf erlaubten, jeder unter 30 Minuten:
  1. Toolchain, Mathlib-Cache und Bau des Pakets `paket-m19`;
  2. Erkundung in Python (Frühprüfung, Rolle von `hmix`, Zählung) und Beginn des Fano-Moduls;
  3. `BinaryFanoCount.lean` (basisfreie Fano-Zählung);
  4. `BinaryTightRank.lean`, Teil 1 und 2: endliche Fakten, Bilinearformen, Koordinaten, Surjektivität, Quadriktafeln;
  5. `BinaryTightRank.lean`, Teil 3 und 4: Zeilenlemma an Ω, Funktionale Φ_N und α_k, Zählabbildung, `not_binTightY`, bedingter Endsatz;
  6. nachgestellter Workflow-Lauf (`stage`, `lake build`, `sorry-check`, `gen-axioms`, `axiom-report`).
- **Belegarten:**
  - *hergeleitet*: eigener Beweis, in Lean ausgeführt, oder eigene Rechnung in Prosa beziehungsweise in Python (dann ausdrücklich „nicht in Lean“);
  - *nachgerechnet*: eine fremde Herleitung, die ich in Lean nachgebaut habe;
  - *übernommen (Fundstelle)*: ein Lean-Satz eines Erkundungspakets oder Mathlibs, den ich benutze und nicht neu geprüft habe.
  - Alle Aussagen unten sind behauptet. Geprüft ist nichts. Der Lauf in GitHub Actions startet mit dem Pull Request.
- **Gelesen:**
  - `CLAUDE.md`, der Auftrag, unter `versuche/` die Einträge `V-M19-LEAN-m19.md`, `V-M19S-LEAN-m19-straff.md`, `V-M19A-LEAN-m19-abstieg.md` und `V-M19Z-LEAN-m19-zeilen.md`. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag liegt außerhalb der Stufen.
  - Prosa: `opus-lean-m19-zeilen.md` (ganz, vor allem §4), `moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md`, `chatgpt-m19-f2-kopplungspreis-abschluss.md`, `chatgpt-m19-bildrang-kurzbeweis.md`, aus `opus-gegenlesung-m19-abschluss.md` die Stellen zu `hmix`.
  - Lean: `paket-m19` (vor allem `BinarySyzygyM19`, `BinaryFanoImageRank`, die Satzlisten von `BinaryDescentM19`, `BinaryPointKernels`, `BinaryTightM19`), `paket-lemma-f/BinaryLemmaF.lean` (`diag_injective`), `paket-kopplungspreis/BinaryRelationFrobenius.lean` (`frobRel_injective`).

# Teil 1

## 0. Kurzantwort

1. **Der Endsatz `94 ≤ tensorRank (ZMod 2) 3 2 19` steht nicht.** Es steht die binäre Hälfte: `not_binTightY : ∀ X : BinData r 19, ¬ BinTightY X`. Dazu der bedingte Endsatz `rank_m19_of_tightY`: Liefert jeder binäre Algorithmus der Länge ≤ 93 für ⟨3,2,19⟩ binäre Daten `X : BinData 93 19` mit `BinTightY X`, so gilt `94 ≤ tensorRank (ZMod 2) 3 2 19`.
2. **`BinTightY` erweitert `BinTight`** (`BinTightY.binTight : BinTightY X → BinTight X`) um vier Felder: Rang 2 von c_t auf Ω, `KQ`, lokale Erzeugung `LocGen` und gemischten Rang `hmix` der Quadriktafeln. Dass diese Felder für die Daten eines Algorithmus gelten, also das Gegenstück zu `binTight_of`, ist **nicht** in Lean ausgeführt. Damit ist offen, ob die Erweiterung die Bedingung des Auftrags („`binTight_of` gilt weiter“) erfüllt. Der nächste Schritt steht in §5.
3. **Schritt A steht nicht in der Form des Plans.** Y-Daten und binäre K_P sind nicht als Lean-Objekte gebaut. `loc` ist durch das basisfreie Feld `LocGen` ersetzt. Die Frühprüfung ist beantwortet (§2).
4. **Schritt B steht, basisfrei.** Statt `image_rank_six` steht eine basisfreie Fano-Zählung `sum_finrank_E_le`. Damit liegen die 21 Funktionale Θ_t, t ∈ Ω, in einem Raum der Dimension ≤ 20 (`finrank_range_Tm`). Ihre Unabhängigkeit aus `BinTight` gibt den Widerspruch.
5. **Lean:** zwei neue Module unter `erkundung/char2-allgemein/lean/paket-m19/`, beide in `paket-m19-module.txt` eingetragen. `BinaryFanoCount.lean` hat 515 Zeilen und 27 Sätze, `BinaryTightRank.lean` 938 Zeilen und 61 Sätze. Beide sind ohne `sorry` und hängen nur an den Standardachsen. Der Workflow, `lean/` auf `main`, `paket-lemma-f`, `BinaryDescentRank.lean` und alle übrigen Paketdateien sind unverändert.

## 1. Der Beweisweg von `not_binTightY`

Alles über F₂. V = ker(`X.syz`) ist der binäre Kern, dim V = 21. B₁, …, B₆ sind die binären Lösungen aus `BinTight` mit unabhängigen Zeilen.

1. **Koordinaten** (`crd`, `crd_surj`, `exists_y`, hergeleitet). Bei m = 19 gibt es ein y außerhalb des Spanns der 18 Zeilen. Dann ist jedes Y gleich crd(A, s) = Σ_ν A_ν B_ν + s ⊗ y, mit A_ν ∈ F₂^{3×3} und s ∈ F₂³. Mit W = {(A, s) | crd(A, s) ∈ V} gilt dim W ≥ 21 (`finrank_W`).
2. **Gleichungen von V** (`syz_eqs`, `lt_dot`, hergeleitet). Für Y ∈ V ist M_t(Y) alternierend: M₀₀ = M₁₁ = 0 und M₀₁ = M₁₀. Außerdem gilt Θ_t·Y = M_t(Y)₀₁.
3. **An Ω in Koordinaten** (`G_crd`, `Mt_Om`, hergeleitet). Mit G_t(B_ν) = η_ν c_t σ gilt M_t(crd(A, s))_{bb′} = bil(A^η)(c_b, c_{b′}) + (c_b·s) r_t(swp b′). Dabei ist A^η = Σ η_ν A_ν und r_t(b) = e_t(b)·y.
4. **s-Projektion auf W ist surjektiv** (`s_surj`, hergeleitet). Nach `KQ` hat (A, 0) ∈ W alternierende A_ν. Also bettet der Kern der s-Projektion über die Einträge oberhalb der Diagonale in F₂^{18} ein (`mat_zero`). Wegen dim W ≥ 21 ist die s-Projektion surjektiv.
5. **Quadriktafeln** (`exists_tau`, hergeleitet). Es gibt τ_i ∈ W mit s(τ_i) = e_i. Mit Q_ν(U)_i := quad(A_ν(τ_i))(U) gilt auf ganz W: quad(A_ν)(U) = Q_ν(U)·s. Die Tafeln sind bei 0 null und haben Summe null (`Qt_zero`, `Qt_parity`, aus `quad_parity`).
6. **Zeile an t ∈ Ω** (`row_Om`, hergeleitet). Seien a, b die Spalten von c_t und N = a × b ≠ 0. Wähle λ mit λ·a = r_t(1) und λ·b = r_t(0) (`exists_lam`). Dann gilt:
   - Die Form A^η + sλᵀ ist auf der Ebene ⟨a, b⟩ alternierend.
   - (η_t, λ) liegt in A_N = {(η, λ) | Q^η(U) = (λ·U) U auf N^⊥}.
   - Auf W ist Θ_t = Φ_N(η_t, λ), mit Φ_N(η, λ)(A, s) = bil(A^η + sλᵀ)(a_N, b_N) für eine feste Basis (a_N, b_N) von N^⊥ (`ba`, `bb`).

   Dass die Basiswahl gleichgültig ist, steht in `basis_change`.
7. **Eichung** (`Phi_gauge`, `Phi_zeroN`, hergeleitet). Für (η, ℓ) ∈ G = `gaugeSp Q` und (A, s) ∈ W ist A^η + sℓᵀ global alternierend. Also gilt Φ_N = Σ_k N_k α_k mit α_k = (A^η + sℓᵀ)_{k+1,k+2} (`alt_bil`). Außerdem ist Φ_N(0, N) = 0.
8. **Zählung** (`Tm`, `iota`, `finrank_range_Tm`, hergeleitet). T: G³ × Π_N A_N → W* bildet (g, x) auf Σ_k α_k(g_k) + Σ_N Φ_N(x_N) ab. Der Kern von T enthält das injektive Bild von Π_N (G × F₂) mit der Dimension 7(g + 1) (`Tm_iota`, `iota_injective`). Mit dim A_N ≤ dim E_N + 1 (`finrank_Asp_le`) und der Fano-Schranke Σ_N dim E_N + 4 ≤ 24 + 3g folgt dim Bild T ≤ Σ_N dim E_N − 4g ≤ 20 − g ≤ 20 (so im Beweis von `finrank_range_Tm`; der Satz selbst nennt nur ≤ 20).
9. **Widerspruch** (`not_binTightY`). Alle 21 Θ_t liegen im Bild von T. Nach dem Unabhängigkeitsfeld von `BinTight` sind sie auf V unabhängig, über `crd` also auch auf W. Das ergibt 21 ≤ 20.

## 2. Frühprüfung: Folgen `loc` und `parity` direkt aus `syzMat_bin_iff` an den Y-Punkten?

- **`parity`: ja, sogar ohne Y-Punkte.** Jede Quadrik U ↦ quad(M)(U) hat über F₂³ die Summe null (`quad_parity`, hergeleitet, in Lean). Damit haben auch die Tafeln Q_ν die Summe null (`Qt_parity`). Der Nullwert folgt ebenso (`Qt_zero`).
- **`loc`: nur zum Teil.** Ist t ∉ Ω mit c_t = P εᵀ und ε ≠ 0, so folgt aus „M_t(Y) alternierend“ (`syzMat_bin_iff`, hier `syz_eqs`) direkt Σ_j P_j G_t(Y)_{j,b} = 0 für b = 0, 1 und jedes Y ∈ V (hergeleitet, Prosa, nicht in Lean). Den Schritt von dieser Y-Relation zur lokalen Erzeugung geben weder `syzMat_bin_iff` noch die Felder von `BinTight` her: Dazu braucht es die Direktheit der Punktkerne K_P und eine Dualisierung (Plan in §5 c). Das ist die F-seitige Eingabe.
- **`indep` und `wall_unique`** aus `LocalImage` brauchen eine an die K_P angepasste Basis. Ich habe sie umgangen: `BinaryFanoCount` zählt basisfrei über die Räume Z_S und E_N. Statt `LocalImage` wird dort nur `LocGen` verlangt (jedes η ist Summe von η_P, deren Q^{η_P} außerhalb von P parallel ist).

## 3. Zu `hmix`

- Die Fano-Schranke braucht `hmix` (∀ w ≠ 0 ∃ η: w·Σ_U U × Q^η(U) ≠ 0). Ohne `hmix` liefert die einfache Zählung im Fall „keine Wand, g = 0, sechs lokale Koordinaten, drei aktive Normalen“ nur Σ_N dim E_N = 21.
- In einer eigenen Rechnung (Python, Zufallstafeln mit lokaler Erzeugung; hergeleitet, nicht in Lean, Skript nicht abgelegt) gibt es solche Lagen: sieben Konfigurationen mit S = {N₁, N₂, N₁ + N₂} an sechs verschiedenen Punkten. Dort gilt Σ_N dim E_N = 21, `hmix` scheitert, und das Bild hat tatsächlich nur Rang 18.
- Die Rangschranke 20 selbst scheint also auch ohne `hmix` zu gelten. Das deckt sich mit der Opus-Gegenlesung. Der Zählbeweis braucht `hmix` aber. Ich habe `hmix` deshalb als Feld behalten.
- F-seitig ist `hmix` nach meiner Prosa-Skizze eine Folge von Lemma F (`diag_injective`, `frobRel_injective`). Verschwindet der gemischte Koeffizient von (w × X)·Q, so ist die zugehörige Kubik null. Dann gilt X₂q₁ = X₁q₂, also e₁ ⊗ y″ ∈ V. Mit LF1 folgt y″ = 0 und damit y ∈ span, ein Widerspruch. Das ist hergeleitet, Prosa, nicht in Lean.

## 4. Die Sätze im Einzelnen

### 4.1 `BinaryFanoCount.lean` (Namensraum `YangBounds.Slope.Binary.Fano`, importiert `BinaryFanoImageRank`)

Alle hergeleitet, in Lean.
- Endliche Fakten über F₂³: `pt8`, `sum_V3`, `parallel_parity` (eine Tafel mit Wert ∥ U und Summe 0 ist (c + ℓ·U)U), `card_dot_zero`, `mem_line`, `line_sum_affine`.
- Lineare Objekte zu einer Tafel v: `qvL`, `eps` (= U × Q^η(U)), `Zs` (Z_S), `LocGen`, `lsum`, `ActiveZ`, `gaugeSp` (G), `mixL`.
- `finrank_Z_add`: dim Z_S + Σ_{P∈S} rk ε_P = n unter `LocGen`.
- `finrank_E_add_Z`, `lsum_E`, `E_le_Z`: E_N ⊆ Z_{N⊥} ∩ ker σ_N.
- `four_activeZ`: unter `hmix` mindestens vier aktive Normalen. `Z_univ_wall`: Wandfall, dim Z_univ ≤ g + 1.
- **`sum_finrank_E_le`**: Σ_{N≠0} dim E_N + 4 ≤ 4n + 3 dim G, unter Nullwert, Parität, `LocGen` und `hmix`.

Übernommen: `V3`, `dot`, `cross`, `pick`, `line`, `E`, `nz`, `card_nonzero`, `pair_lemma` und die `dot`-/`cross`-Rechenregeln aus `BinaryFanoImageRank` (Paket `paket-m19`).

### 4.2 `BinaryTightRank.lean` (Namensraum `YangBounds.Slope.Binary`, importiert `BinarySyzygyM19` und `BinaryFanoCount`)

Alle hergeleitet, in Lean.
- Endliche Fakten, per `decide`: `line_cases`, `exists_lam`, `exists_pair`, `exists_dot_one`, `lam_zero` und weitere.
- Bilinearformen: `bilL`, `bil`, `quad`, `outer`, `quad_parity`, `alt_bil`, `mat_zero`, `basis_change`.
- Koordinaten: `Vk`, `crd`, `crdL`, `MtB`, `syz_eqs`, `lt_dot`, `G_crd`, `Am`, `Mt_Om`, `Wsp`, `crd_surj`, `exists_y`, `finrank_W`, `offd`, `s_surj`, `exists_tau`.
- Funktionale: `Phi`, `alpha`, `Qt`, `Asp`, `Phi_gauge`, `Phi_zeroN`, `ba`, `bb`, `cross_bp`, `row_Om`.
- Zählung: `NZ`, `Dom`, `Tm`, `iota`, `Tm_iota`, `single_zero`, `iota_injective`, `finrank_Asp_le`, `finrank_range_Tm`.
- Ergebnis: `BinTightY`, `BinTightY.binTight`, `ltL`, `ltW`, **`not_binTightY`**, **`rank_m19_of_tightY`**.

Übernommen: `BinData`, `BinTight`, `rowB`, `kos`, `swp`, `swp_swp`, `tensorRank_attained` (über `BinarySyzygyM19` und dessen Importe); aus Mathlib unter anderem `LinearIndependent.option`, `span_eq_top_of_card_eq_finrank'`, `finrank_range_add_finrank_ker`, `finrank_le_finrank_of_injective`, `finrank_span_eq_card`.

### 4.3 Die vier neuen Felder von `BinTightY`

Wörtlich im Modul. In Worten:
1. Für t ∈ Ω ist (c_t·0) × (c_t·1) ≠ 0.
2. `KQ`: Liegt Σ_ν A_ν B_ν in V, so ist quad(A_ν) = 0 für alle ν.
3. und 4. Für jedes y außerhalb des Zeilenspanns und jede Tafel Q mit quad(A_ν)(U) = Q_ν(U)·s auf {(A, s) | crd_y(A, s) ∈ V} gelten `LocGen Q` und `hmix`.

Die Felder 3 und 4 verlangen die Eigenschaften für **jede** solche Tafel. Die Tafel ist durch die Relation eindeutig bestimmt, weil die s-Projektion surjektiv ist. Ihre Existenz beweist das Modul selbst (`exists_tau`).

### 4.4 Achsenliste

Lokal nachgestellter Workflow-Lauf über die ganze Bauliste `paket-m19-module.txt` (18 Module):
- `lake build`: erfolgreich;
- `sorry-check`: `SORRY-COUNT|0`;
- `axiom-report`: `AXIOM-SUMMARY|theorems=777|nonstandard=0`.

Alle Sätze der beiden neuen Module, darunter `sum_finrank_E_le`, `finrank_range_Tm`, `row_Om`, `not_binTightY` und `rank_m19_of_tightY`, hängen nur an `propext`, `Classical.choice` und `Quot.sound`.

## 5. Nächster Schritt (genau)

Zu beweisen ist ein Satz `binTightY_m19 : ∀ r ≤ 93, ∀ alg : BilinearAlgorithm (ZMod 2) 3 2 19 r, ∃ X : BinData 93 19, BinTightY X`. Mit `rank_m19_of_tightY` gibt er den Endsatz. Am natürlichsten geht er als `binTightY_of` neben `binTight_of`, mit denselben Daten (`D : FrameData M C`, `B` aus `binary_basis_H`) und vier neuen F-seitigen Lemmata:

- **(a) Rang 2 auf Ω.** Ω = `Om M` ist die Menge der t mit Rang von `coeffMat (alpha t)` gleich 2. Mit `hell`, `hellb` und δ ≠ 0 (`FrameData`) ist das der Rang der binären Matrix c_t. Für 3×2-Matrizen über F₂ ist Rang 2 gleichwertig mit a × b ≠ 0. Vermutlich der kleinste der vier Schritte.
- **(b) `KQ`.** Liegt Y = Σ A_ν B_ν in V, so ist z(Y) ∈ J³₀ (`mem_Vsyz`). Die Syzygie Σ_j ℓ_j z_j = 0 schreibt sich als Σ_ν quad(A_ν)(ℓ)·h_ν = 0. Die Injektivität von `quadraticEval` (Feld von `tight_m19_AB`) gibt quad(A_ν) = 0.
- **(c) `LocGen`.** Aus der Y-Relation (§2) folgt: die Vektoren ν ↦ (P × Q_ν(P))_k liegen im Punktkern K_P. Mit der Direktheit der K_P (F-seitig aus `BinaryPointKernels`) und `LinearMap.dualMap_surjective_of_injective` auf der Summenabbildung Π K_P → F₂⁶ zerlegt sich jedes η in η_P mit ε_U(η_P) = 0 für U ≠ P. Das ist der größte Schritt. Er braucht außerdem die Y-Punkte als binäre Daten: c_t = P εᵀ für t ∉ Ω.
- **(d) `hmix`.** Nach der Skizze in §3 über `diag_injective` und `frobRel_injective`.

# Teil 2: Was sich ergibt

1. **Vermutet:** Die vier Zusatzfelder gelten für die binären Daten jedes Algorithmus der Länge ≤ 93. Dann folgt der Endsatz mit `rank_m19_of_tightY` ohne weitere binäre Arbeit; die binäre Hälfte steht in Lean. Der Aufwand liegt vermutlich vor allem bei (c).
2. **Vermutet:** Die Schranke dim ⟨Θ_t⟩ ≤ 20 gilt auch ohne `hmix`. Die Lagen mit Σ_N dim E_N = 21 haben in der Erkundung Bildrang 18. Ein Beweis ohne `hmix` müsste sie aber anders zählen als `sum_finrank_E_le`. Solange (d) F-seitig billig ist, lohnt der Umweg nicht.
