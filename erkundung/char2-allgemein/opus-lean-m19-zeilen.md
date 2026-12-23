Außerhalb der Stufen, ungeprüft, kein Status.

# R_F₂(⟨3,2,19⟩) ≥ 94 in Lean: Syzygienraum binär, Koszul-Teil, binäre Form der straffen Lage

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-m19-zeilen.md`, Auftragsnummer `opus-lean-m19-zeilen`.
- **Lesestand:** `15fea31` (`15fea315976a26dc33b8339c2df3c0e78c534261`). Das ist der erste Commit auf `main` mit der Auftragsdatei. Gearbeitet habe ich an `8423b78` (Merge von #2011), der `15fea31` enthält. Vor dem Bericht stand `origin/main` weiter bei `8423b78`.
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Fünf Rechenblöcke von zwölf erlaubten, jeder unter 30 Minuten:
  1. Toolchain, Mathlib-Cache und Bau des vorhandenen Pakets `paket-m19`;
  2. Syzygienraum über F: Formidentitäten, Matrix `syzMat`, J³₀ als binärer Kern, `ltf_indep`;
  3. binäre Seite und Koszul-Vektoren (`kos_mem`);
  4. `rowB_indep`, `eta_bin`, `kos_row`, die binäre Form `BinTight`, `binTight_m19`, der bedingte Endsatz;
  5. `kos_indep` und der nachgestellte Workflow-Lauf.
- **Belegarten:**
  - *hergeleitet*: eigener Beweis, in Lean ausgeführt, oder eigene Rechnung in Prosa (dann ausdrücklich „nicht in Lean“);
  - *nachgerechnet*: eine fremde Herleitung, die ich in Lean nachgebaut habe;
  - *übernommen (Fundstelle)*: ein Lean-Satz des Hauptbaums oder eines Erkundungspakets, den ich benutze und nicht neu geprüft habe.
  - Alle Aussagen unten sind behauptet. Geprüft ist nichts. Der Lauf in GitHub Actions startet mit dem Pull Request.
- **Gelesen:**
  - `CLAUDE.md`, der Auftrag, unter `versuche/` die Einträge `V-M19-LEAN-m19.md`, `V-M19S-LEAN-m19-straff.md` und `V-M19A-LEAN-m19-abstieg.md`. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag liegt außerhalb der Stufen.
  - Prosa: `opus-lean-m19-abstieg.md` (ganz, §4), `opus-lean-m19-straff.md`, `opus-lean-m19.md` §6, `moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md` §§2–3, `chatgpt-m19-f2-kopplungspreis-abschluss.md`, `opus-gegenlesung-binaerer-abstieg.md`, `opus-gegenlesung-m19-abschluss.md` bis §1.4.
  - Lean: das Paket `paket-m19` (vor allem `BinaryDescentM19`, `BinaryDescentRank`, `BinaryFanoImageRank`, `BinaryFrameBeta`, `BinaryPointKernels`, `BinaryTightM19`), `paket-kopplungspreis/BinaryRelationFrobenius.lean`, dazu aus dem Hauptbaum `Fam3K3`, `SlopeBrentFixed` (`brentU`, `brentQ`), `SlopeFiberK52` (`zero_d_brentU`), `SlopeHasse` (`zero_d_brentQ`), `BinaryCouplingPlus` (`piSyzygy_eq`).

# Teil 1

## 0. Kurzantwort

1. **Der Endsatz `94 ≤ tensorRank (ZMod 2) 3 2 19` steht nicht.** Es steht ein bedingter Endsatz `rank_m19_of_binary`: Gibt es keine binären Daten `X : BinData 93 19` mit `BinTight X`, so gilt `94 ≤ tensorRank (ZMod 2) 3 2 19`. `BinTight` ist eine reine Aussage über F₂-lineare Algebra. Ob die Bedingung gilt, zeigt dieser Auftrag nicht (§4).
2. **Schritt 1 steht, in umformulierter Form.** Statt des τ-Systems (1) mit Unbekannten (y, Q_ν) ist der ganze Syzygienraum J³₀ der Kern einer binären Matrix. Darin liegen die 18 Koszul-Vektoren, unabhängig. Die Dimension des binären Kerns ist 21. Drei weitere binäre Vektoren außerhalb des Koszul-Teils gibt es daher; als eigenen Lean-Satz habe ich das nicht ausgeführt.
3. **Schritt 2 steht nicht.** Der binäre Teil der Punktkerne K_P und `LocalImage` sind nicht begonnen. Gebaut ist nur der Ω-Teil: `eta_bin` (G_t(B_ν) = η·c_t mit vertauschten inneren Richtungen).
4. **Schritt 3 steht zum Teil.** Die 21 Ω-Zeilen sind binäre Funktionale. Sie sind auf dem binären Kern unabhängig (`ltf_indep`, Rang 21 über F₂). Die Koszul-Zeile ist η·(a × b) (`kos_row`). Es fehlt die obere Schranke 20: Bildreduktion „+3(6 − j)“ und `image_rank_six`.
5. **Lean:** ein neues Modul `erkundung/char2-allgemein/lean/paket-m19/BinarySyzygyM19.lean`, 960 Zeilen, 53 Sätze, ohne `sorry`, nur die Standardaxiome. `BinaryDescentRank.lean`, der Workflow, `lean/` und `paket-lemma-f` sind unverändert.

## 1. Die Umformulierung von Schritt 1

**Hergeleitet (in Lean).** Mit den Rahmendaten aus `FrameData` (ℓ = λ c u, ℓᵇ = λ c w, q δ = e₀u₁ + e₁u₀, π δ = e₀w₁ + e₁w₀, δ = u₀w₁ + u₁w₀) schreibe ich ein Tripel aus J in ℓ-Koordinaten als z′_j = q(Y_j) mit Y ∈ (F^m)³. An jedem Index t sei

  M_t(Y)_{bb′} = Σ_j c_t(j,b) · G_t(Y)_{j, swp b′},  G_t(Y)_{jb} = Σ_k e_t(b,k) Y_{jk}.

Das ist eine binäre 2×2-Matrix in Y. Dann gilt, jeweils mal δ:
- Syzygie Σ_j ℓ_j q(Y_j) = λ · uᵀMu (`sum_ell_jv`);
- Θ = Σ_j ℓᵇ_j q(Y_j) = λ · wᵀMu (`sum_ellb_jv`);
- erster Brent-Fehler Σ ℓ_j π(Y_j) − Σ ℓᵇ_j q(Y_j) = λ · (uᵀMw − wᵀMu) (`sum_ell_piv`);
- zweiter Brent-Fehler Σ ℓᵇ_j π(Y_j) = λ · wᵀMw (`sum_ellb_piv`).

Beide Brent-Fehler verschwinden auf J³₀ bei Defekt null. Das ist übernommen: `zero_d_brentU` (Hauptbaum, `SlopeFiberK52`) und `zero_d_brentQ` (Hauptbaum, `SlopeHasse`). Weil u, w eine Basis von F² ist, sagen die drei Bedingungen genau: M_t(Y) ist alternierend (`alt_of_syz`, `alt_of_forms`). Umgekehrt gibt ein alternierendes M_t(Y) die Syzygie (`syz_of_alt`). Damit:

- `syzMat D` ist eine Matrix über `ZMod 2` mit den Zeilen (t,0): M₀₀, (t,1): M₁₁, (t,2): M₀₁ + M₁₀;
- `mem_Vsyz`: Y liegt im F-Kern von `syzMat D` genau dann, wenn z(Y) eine Syzygie ist;
- `zOf_mem_J30`, `exists_zOf`, `zOf_eq_zero`: Y ↦ z(Y) ist ein Isomorphismus vom F-Kern auf J³₀;
- `finrank_syz`: dim_{F₂} ker(syzMat D) = dim_F J³₀;
- `theta_zOf`, `Mt01_bc`: Θ(z(Y))(t) = λ_t · M_t(Y)₀₁, und M_t(·)₀₁ ist das binäre Funktional `ltf D t` (y ↦ c_t(y₁,0) e_t(0,y₂)).

Den Rang unter Körpererweiterung (`Descent.finrank_ker_map`, `Descent.ker_map_eq_span`) habe ich aus `BinaryDescentRank` übernommen.

**Abgleich mit Schritt 1 des Plans (hergeleitet, Prosa, nicht in Lean).** Der Plan sucht einen binären Vertreter τ außerhalb der Eichung. Hier ist die Eichung der Koszul-Teil: Für h ∈ H und j ist das Tripel ℓ × (e_j h) eine Syzygie. In Y-Koordinaten ist es `kos B j` (Zeile j+1 ist Zeile j+2 von B, Zeile j+2 ist Zeile j+1 von B). Die 18 Koszul-Vektoren zu sechs binären B_ν spannen einen 18-dimensionalen Teil. Der Kern hat Dimension 21. Die drei fehlenden Richtungen sind die τ-Richtungen, und sie sind binär wählbar. Die Wertetabellen Q_ν^τ des Plans habe ich nicht gebildet. Die Zeile eines τ-Vektors bei t ∈ Ω ist schlicht M_t(τ)₀₁.

## 2. Die Sätze im Einzelnen

Alle in `BinarySyzygyM19.lean`, Namensraum `YangBounds.Slope.Binary`. Belegart jeweils hergeleitet, außer wo anders genannt.

| Satz | Aussage |
|---|---|
| `syzMat_iff` | F-Kern von `syzMat D` ⇔ M_t(Y) alternierend für alle t |
| `syzMat_bin_iff` | dasselbe über F₂ |
| `mem_Vsyz` | F-Kern ⇔ Σ_j ℓ_j q(Y_j) = 0 (braucht beide Brent-Fehler = 0) |
| `finrank_syz` | dim_{F₂} ker(syzMat D) = dim_F J³₀ |
| `theta_zOf` | Θ(z(Y))(t) = λ_t M_t(Y)₀₁ bei alternierendem M_t(Y) |
| `ltf_indep` | aus Θ(J³₀) = F^Ω folgt: die Funktionale `ltf D t`, t ∈ Ω, sind auf dem binären Kern unabhängig |
| `kos_mem` | für eine binäre Lösung B von 𝓜 liegt `kos B j` im binären Kern |
| `rowB_indep` | für eine binäre Basis h(B_ν) von H sind die 3n Zeilen (ν,l) ↦ B_ν(l,·) in F₂^m unabhängig |
| `kos_indep` | sind diese Zeilen unabhängig, so auch die 3n Koszul-Vektoren |
| `eta_bin` | auf Ω: G_t(B) = η · c_t(·, swp ·) mit binärem η |
| `kos_row` | auf Ω: M_t(kos B j)₀₁ = η · (a × b)_j mit a = c_t(·,0), b = c_t(·,1) |
| `binTight_of` | Rahmendaten der straffen Lage ⇒ `BinTight D.bin` |
| `binTight_m19` | jeder binäre Algorithmus für ⟨3,2,19⟩ der Länge ≤ 93 gibt `X : BinData 93 19` mit `BinTight X` |
| `rank_m19_of_binary` | (∀ X, ¬ BinTight X) ⇒ 94 ≤ tensorRank (ZMod 2) 3 2 19 |

`rowB_indep` braucht die Injektivität der linearen Auswertung x ↦ x₀ + a₁x₁ + a₂x₂ auf H³. Ich lege sie als Prädikat `LinInj M` ab und gewinne sie bei m = 19 aus `Function.Injective linEval` in `tight_m19_AB` (übernommen, `paket-m19/BinaryFrameBeta.lean`) mit `linEval_apply` (übernommen, `BinaryTightM19.lean`).

`BinTight X` für `X = ⟨c, e, Ω⟩` besteht aus:
- |Ω| = 21;
- dim_{F₂} ker(syz X) = 21;
- die Funktionale `X.lt t`, t ∈ Ω, sind auf ker(syz X) unabhängig;
- es gibt sechs B_ν mit `X.sys B_ν = 0`, deren 18 Zeilen unabhängig sind, deren Koszul-Vektoren in ker(syz X) liegen und für die auf Ω G_t(B_ν) = η · c_t(·, swp ·) gilt.

`X.sys` ist `sysMat` mit Ω als `Finset` (`sys_bin`), `X.syz`, `X.lt` und `X.G` stimmen definitorisch mit `syzMat`, `ltf` und `G2` überein.

Übernommen für `binTight_m19`: `tight_m19_AB` (paket-m19), `frameData_of_moves`, `binary_basis_H`, `pi_omega_tight`, `pi_Y_tight`, `jv_eq_of_sys`, `mem_H_of_ell`, `sys_om` (alle `BinaryDescentM19`), `zero_d_brentU`, `zero_d_brentQ` (Hauptbaum), `tensorRank_attained` (Hauptbaum).

## 3. Build und Achsen

**Lokal, Lean 4.36.0, Mathlib wie `lean/lake-manifest.json`.** Die Workflow-Schritte habe ich mit `.github/scripts/erkundung_pakete.py` in einer frischen Kopie nachgestellt; die Bauprodukte der 16 Paketmodule habe ich vorher gelöscht:
- `stage` mit `paket-m19-module.txt`: 16 Module kopiert, alle `COPIED`;
- `lake build` der 16 Module: `Build completed successfully (18421 jobs)`;
- `sorry-check`: `SORRY-COUNT|0`;
- `gen-axioms` und `axiom-report`: `AXIOM-SUMMARY|theorems=589|nonstandard=0`, davon 85 Zeilen aus `BinarySyzygyM19` (einschließlich der von Lean erzeugten Hilfssätze).

**Achsenliste.** Die Hauptsätze des neuen Moduls, laut `#print axioms` am Ende der Datei:

| Satz | Achsen |
|---|---|
| `syzMat_iff` | `propext`, `Classical.choice`, `Quot.sound` |
| `ltf_indep` | `propext`, `Classical.choice`, `Quot.sound` |
| `kos_mem` | `propext`, `Classical.choice`, `Quot.sound` |
| `rowB_indep` | `propext`, `Classical.choice`, `Quot.sound` |
| `kos_indep` | `propext`, `Classical.choice`, `Quot.sound` |
| `binTight_of` | `propext`, `Classical.choice`, `Quot.sound` |
| `binTight_m19` | `propext`, `Classical.choice`, `Quot.sound` |
| `rank_m19_of_binary` | `propext`, `Classical.choice`, `Quot.sound` |

**Dateien.**
- `erkundung/char2-allgemein/lean/paket-m19/BinarySyzygyM19.lean`, sha256 `7543b2a9198a92a1d49d5b81e761eb6d086568489fa9a1e204704e8d058a789c`;
- `erkundung/char2-allgemein/lean/paket-m19-module.txt`: eine neue Zeile am Ende und zwei Kommentarzeilen, sha256 `efec69b1de00f9b2d76a5625f9985eb96a04eb7bcf24347fb4bc0acb7b4d9c7f`.

## 4. Was fehlt, und der nächste Schritt genau

Der bedingte Endsatz verschiebt die Lücke auf die Aussage `∀ X : BinData 93 19, ¬ BinTight X`. Ich halte es für möglich, dass diese Aussage in der jetzigen Form nicht gilt: `BinTight` enthält über die Punkte außerhalb Ω nur das, was in `X.sys` steht. Das Argument aus 13.5 §3 braucht dort mehr, nämlich die Punktkerne K_P mit Direktheit und die Kubik-Teile von `hmix`. Der nächste Schritt hat deshalb zwei Teile.

**Schritt A: `BinTight` um die Y-Daten erweitern (Schritt 2 des Plans).**
- Für t ∉ Ω: c_t = P_t ε_tᵀ mit einem Fano-Punkt P_t, und G_t(B_ν) = P_t ρ_{t,ν}ᵀ. Das zweite folgt aus den Y-Zeilen von `sysMat` (`sys_Y`); das erste braucht `ell_off_Omega` (`BinaryPointKernels`) mit `FrobY`.
- K_P binär als Kern von `sysMat` mit den Zeilen ρ_t = 0, t ∈ Y_P. K_P ⊗ F ⊆ `HP0 P` mit `descent_iff` und `pi_Y_tight`, dann Direktheit mit `point_kernels_direct`. Den Rang überträgt `Descent.finrank_ker_map`.
- Für die τ-Richtungen: an t ∈ Y_P erzwingt die alternierende Bedingung Σ_ν Q_{ν,i}(P) ρ_ν = P_i R. Das ist die Bedingung `loc` von `LocalImage` (hergeleitet, Prosa, nicht in Lean).
- Diese Aussagen als weitere Felder in `BinTight` aufnehmen und in `binTight_of` beweisen.

**Schritt B: Rang ≤ 20 (Schritt 3 des Plans).**
- Aus `BinTight` eine Basis von ker(syz X) aus den 18 Koszul-Vektoren und drei τ wählen. Die Ω-Zeilen sind dann (η_t ⊗ (a_t × b_t) ; M_t(τ_i)₀₁) nach `kos_row`.
- Mit der Bildreduktion „+3(6 − j)“ und `image_rank_six` (`BinaryFanoImageRank`) Rang ≤ 20 zeigen. `image_rank_le` benutzt `hmix` in `four_active`; dafür braucht es das Kubik-Kern-Argument (Lemma F, `frobRel_injective` in `paket-kopplungspreis`, ψ×X-Teilbarkeit, τ ∉ HP₁).
- Mit `ltf_indep` (Rang 21) folgt der Widerspruch, also `∀ X, ¬ BinTight X` für die erweiterte Fassung, und mit `rank_m19_of_binary` der Endsatz.

Nach meiner Schätzung ist Schritt A etwa so groß wie dieser Auftrag, Schritt B größer.

# Teil 2: Was sich ergibt

Alle drei Punkte sind **vermutet**.

1. **Die ganze Restfrage ist lineare Algebra über F₂.** `ltf_indep` sagt: Die Einschränkung V₂ → F₂^Ω, Y ↦ (M_t(Y)₀₁)_{t∈Ω}, ist ein Isomorphismus. Der Widerspruch ist gleichwertig damit, ein κ ≠ 0 auf Ω zu finden, für das Σ_t κ_t · ltf_t im Zeilenraum von `syzMat` liegt. Ich vermute, dass dafür die Y-Daten aus Schritt A genügen und kein weiterer Körperwechsel nötig ist.
2. **Die Umformulierung über alternierende M_t trägt auch den Y-Teil.** An t ∉ Ω mit c_t = P εᵀ ist die alternierende Bedingung eine Bedingung an die P-Komponente von G_t. Ich vermute, dass `loc` und `parity` von `LocalImage` direkt aus `syzMat_bin_iff` an den Y-Punkten folgen, ohne die quadratischen Wertetabellen Q_ν eigens zu bilden.
3. **`BinTight` in der jetzigen Fassung ist zu schwach.** Ich vermute, dass es binäre Daten gibt, die `BinTight` erfüllen, aber von keinem Algorithmus stammen. Dann trägt der bedingte Endsatz erst mit den Feldern aus Schritt A.
