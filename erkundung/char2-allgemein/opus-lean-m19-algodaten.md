Außerhalb der Stufen, ungeprüft, kein Status.

# R_F₂(⟨3,2,19⟩) ≥ 94 in Lean: `BinTightY` für die Daten eines Algorithmus

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-m19-algodaten.md`, Auftragsnummer `opus-lean-m19-algodaten`.
- **Lesestand:** `02379ef` („Begleitchat: Gegenlesung und Lean-Fortschritt aufnehmen, Folgeaufträge“). Das ist der erste Commit auf `main` mit der Auftragsdatei. Gearbeitet habe ich an `d5351f2` (Merge von #2019), der `02379ef` enthält. Vor dem Bericht stand `origin/main` bei `b4c7935` (Merge von #2020). Dieser Merge ändert keine Datei unter `erkundung/char2-allgemein/lean/` und keine Datei, die ich anfasse.
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Sieben Rechenblöcke von zwölf erlaubten, jeder unter 30 Minuten:
  1. Toolchain, Mathlib-Cache und Bau des Pakets `paket-m19` (18 Module);
  2. (a) Rang 2 auf Ω, die Grundidentität `crd_mem_iff` und (b) `KQ`;
  3. (d) binärer Teil: Kubikzerlegung, Fallunterscheidung `mco_Tv` (vorher in Python gesucht);
  4. (c) binärer Teil (`locGen_of_direct`) und F-Seite (`point_rel`, `omg_direct`, `locGen_of`);
  5. (d) F-Seite: `diag_ell`, `frob_step`, `hmix_of`;
  6. Zusammenbau `binTightY_of`, `binTightY_m19`, Endsatz `rank_m19`, Aufräumen der Lint-Warnungen;
  7. nachgestellter Workflow-Lauf (`stage`, `lake build`, `sorry-check`, `gen-axioms`, `axiom-report`).
- **Belegarten:**
  - *hergeleitet*: eigener Beweis, in Lean ausgeführt; oder eigene Rechnung in Python (dann ausdrücklich „nicht in Lean“);
  - *nachgerechnet*: eine fremde Herleitung, die ich in Lean nachgebaut habe;
  - *übernommen (Fundstelle)*: ein Lean-Satz eines Erkundungspakets, des Hauptbaums `lean/` oder Mathlibs, den ich benutze und nicht neu geprüft habe.
  - Alle Aussagen unten sind behauptet. Geprüft ist nichts. Der Lauf in GitHub Actions startet mit dem Pull Request.
- **Gelesen:** `CLAUDE.md`, der Auftrag, unter `versuche/` die Einträge `V-M19B-LEAN-m19-bintight.md` und `V-M19-LEAN-m19.md`; der Vorbericht `opus-lean-m19-bintight.md` (ganz, vor allem §§2, 3, 5); in Lean `BinaryTightRank.lean`, `BinarySyzygyM19.lean`, `BinaryFanoCount.lean`, die Satzlisten von `BinaryDescentM19.lean`, `BinaryPointKernels.lean`, `BinaryFrameBeta.lean`, `BinaryFrameBridge.lean`, `BinaryLemmaF.lean`, `BinaryRelationFrobenius.lean`; der Workflow `.github/workflows/erkundung-n2n.yml`. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag liegt außerhalb der Stufen.

# Teil 1

## 0. Kurzantwort

1. **Der Endsatz steht in Lean, ohne `sorry`, mit Annahmen nur aus den Standardachsen.** Er heißt `YangBounds.Slope.Binary.rank_m19` und liegt im neuen Modul `erkundung/char2-allgemein/lean/paket-m19/BinaryTightData.lean`. Behauptet, nicht geprüft.
2. **Alle vier Felder stehen** (§1): (a) Rang 2 auf Ω, (b) `KQ`, (c) `LocGen`, (d) `hmix`. Dazu stehen `binTightY_of` (neben `binTight_of`, gleiche Daten) und `binTightY_m19`.
3. **Lean:** ein neues Modul, 963 Zeilen, 44 Sätze und 11 Definitionen, eingetragen als letzte Zeile von `paket-m19-module.txt`. Der Workflow, `lean/` auf `main`, `paket-lemma-f`, `BinaryDescentRank.lean` und alle übrigen Paketdateien sind unverändert.

## 1. Ergebnis je Feld

Bezeichnungen wie im Vorbericht: `D : FrameData M C` sind die Rahmendaten über F = F₂(s)(t), B₁, …, B₆ die binären Lösungen aus `binary_basis_H`, h_ν = `hOf (bc B_ν)` ihre Bilder in H, ℓ_j(t) = `ellV M C j t`, q(y) = `jv M (bc y)`.

**Grundidentität** (`crd_mem_iff`, hergeleitet). Für jedes y, A und s gilt: crd(A, s) = Σ_ν A_ν B_ν + s ⊗ y liegt im binären Kern V = ker(`D.bin.syz`) genau dann, wenn an jedem Index t gilt:

  Σ_ν A_ν(ℓ(t), ℓ(t)) · h_ν(t) + (s·ℓ(t)) · q(y)(t) = 0.

Belege: `mem_Vsyz`, `jv_eq_of_sys` und `syz_bin` (übernommen, `BinarySyzygyM19`, `BinaryDescentM19`), dazu `bc_crd` (hergeleitet).

### (a) Rang 2 auf Ω: steht

`om_cross` (hergeleitet): Für t ∈ Ω ist (c_t·0) × (c_t·1) ≠ 0. Wäre das Kreuzprodukt null, so wären alle 2×2-Minoren von c_t null (`cross_minor`, per `decide`). Mit `hell` und `hellb` folgt dann ℓᵇ(t) = κ·ℓ(t). Wegen det C ≠ 0 ist dann b(t) = κ·a(t), also verschwinden die Einträge c_1(t), c_2(t) des Vektors `cVec`. Das widerspricht t ∈ Ω (`ell_ne_zero`, `scaled_basics_gen`, `satzG_mem_Om`, übernommen).

### (b) `KQ`: steht

`kq_of` (hergeleitet): Liegt crd(A, 0) mit y = 0 in V, so gilt quad(A_ν) = 0 für alle ν. Nach der Grundidentität ist Σ_ν A_ν(ℓ, ℓ) h_ν = 0. Schreibt man A_ν(ℓ, ℓ) = Σ_k qco(A_ν)_k · ℓ-Monom_k (`quadF_eq`), so ist das die Auswertung `quadEvalL` des Vektors (Σ_ν qco(A_ν)_k h_ν)_k. Deren Injektivität (`quadEvalL_injective`, übernommen, `BinaryPointKernels`) und die Unabhängigkeit der h_ν geben qco(A_ν) = 0, also quad(A_ν) = 0 (`quad_eq_qco`).

### (d) `hmix`: steht

`hmix_of` (hergeleitet). Seien τ_i ∈ W mit s(τ_i) = e_i und Q_ν(U)_i = quad(A_ν(τ_i))(U). Angenommen, w ≠ 0 und w·mixL(Q)(η) = 0 für alle η.
1. Für jedes ν ist der gemischte Koeffizient der Kubik X ↦ (w × X)·Q_ν(X) null (`sum_cub`, `cub_Tw`; über F₂³ summiert die Kubik genau ihren gemischten Koeffizienten).
2. Nach `tau_rel` gilt Σ_ν A_ν^i(ℓ, ℓ) h_ν = ℓ_i q(y). Mit (w × ℓ)·ℓ = 0 (`crsF_dot`) ergibt das Σ_ν Kubik_ν(ℓ) h_ν = 0. Ohne gemischten Koeffizienten ist das eine Relation der Diagonalform Σ_j ℓ_j² z_j = 0 (`cub_decomp`). Lemma F (`diag_ell` aus `diag_injective`, übernommen, `paket-lemma-f/BinaryLemmaF.lean`) und die Unabhängigkeit der Zeilen von B geben: alle Frobenius-Koeffizienten `nco` der Kubiken sind null (`frob_step`).
3. Endliche Fallunterscheidung `mco_Tv` (hergeleitet; Tafel vorher in Python gesucht, nicht abgelegt): Zu jedem w ≠ 0 gibt es v ∈ F₂³, j₀ und j′ mit v_{j′} = 1, sodass der gemischte Koeffizient der Kubik (v·X)(v·Q_ν(X)) gleich Σ_l w_l nco(Tw)_{j₀ l} ist, also null.
4. Für diese zweite Kubik gilt Σ_ν Kubik_ν(ℓ) h_ν = (v·ℓ)² q(y) = Σ_j v_j ℓ_j² q(y) (Charakteristik 2, `beta_sq`). Lemma F wie in Schritt 2 gibt Σ_p nco(…)_{j′,p} Zeile_p = v_{j′} · y = y. Also liegt y im Zeilenspann. Das widerspricht der Wahl von y.

`frobRel_injective` aus der Skizze des Vorberichts brauche ich nicht. Lemma F in Diagonalform reicht zweimal.

### (c) `LocGen`: steht

`locGen_of` (hergeleitet), in zwei Hälften:
- **Binär** (`locGen_of_direct`): Sei ω_U: F₂³ → F₂⁶, a ↦ (ν ↦ a·(U × Q_ν(U))). Sind die Räume ω_U(F₂³) unabhängig, das heißt folgt aus Σ_U ω_U(a_U) = 0 schon ω_U(a_U) = 0 für alle U, so gilt `LocGen Q`. Weg: Dualisieren. Ein Funktional auf Π_U F₂³ faktorisiert über Σ_U ω_U (`exists_factor`). Dann zerlegt sich jedes η in Stücke η_P mit ε_U(η_P) = 0 für U ≠ P (`eps_comp`, `dot_omg`, `eps_eq_zero_of`).
- **F-Seite** (`omg_direct`): Die Unabhängigkeit der ω_U(F₂³) folgt aus der Direktheit der Punktkerne (`point_kernels_direct`, übernommen, `BinaryPointKernels`). Sei t ∉ Ω ein Y-Punkt zum Fano-Punkt P, mit ℓ(t) = μ·P und μ ≠ 0 (`ell_off_Omega`, übernommen; `FrobY` aus `frobY_of_frame`, hergeleitet mit `c_minor_Y`). Aus `tau_rel` folgt, dass jede Komponente von Σ_ν (P × Q_ν(P)) h_ν(t) verschwindet (`point_rel`). Also liegt Σ_ν ω_P(a)_ν h_ν im Punktkern H_P⁰. Die Summe über P ist null, und die Punktkerne sind direkt. Also ist jeder Summand null, und wegen der Unabhängigkeit der h_ν auch jedes ω_P(a).

Die Y-Punkte als eigene binäre Daten (c_t = P εᵀ) brauche ich nicht. Es genügt der Wert ℓ(t) = μ·P an den Y-Punkten von `BinaryPointKernels`.

### Zusammenbau

- `binTightY_of` (hergeleitet): gleiche Voraussetzungen wie `binTight_of`, dazu `FrobWitness M`, die Injektivität von `quadEvalL M C` und `Disjoint (HP2 M) (KOn (Om M))`. Die Felder von `BinTight` leitet er her wie `binTight_of` (dieselben übernommenen Sätze). Für das Tafelfeld wählt er τ mit `s_surj`, `finrank_W`, `crd_surj` und `exists_tau` (übernommen, `BinaryTightRank`).
- `binTightY_m19` (hergeleitet): wie `binTight_m19`. Die drei Zusatzannahmen kommen aus `tight_m19_AB` (HP2 = subP1 J, dim = 36, Disjunktheit; übernommen, `BinaryFrameBeta`), `quadEvalL_injective` und `frobWitness_of_moves` (übernommen, `paket-lemma-f/BinaryFrameBridge.lean`).
- `rank_m19` (hergeleitet): `rank_m19_of_tightY` (übernommen, `BinaryTightRank`) angewandt auf `binTightY_m19`.

## 2. Der Endsatz

Genaue Lean-Aussage (Modul `YangBounds.BinaryTightData`, nach `stage` aus `erkundung/char2-allgemein/lean/paket-m19/BinaryTightData.lean`):

```lean
theorem YangBounds.Slope.Binary.rank_m19 : 94 ≤ YangBounds.tensorRank (ZMod 2) 3 2 19
```

Dabei ist `tensorRank K n l m` die kleinste Länge eines bilinearen Algorithmus (`BilinearAlgorithm K n l m r`) für das Produkt einer n×l- mit einer l×m-Matrix über K (`lean/YangBounds/Basic.lean`, Hauptbaum, übernommen).

**Annahmen, die er noch trägt:**
- **Hypothesen:** keine. Der Satz hat keine Argumente.
- **Achsen:** `propext`, `Classical.choice`, `Quot.sound` (`#print axioms` und `axiom-report`, §4). Kein `sorryAx`, keine eigene Achse.
- **Ungeprüfte Grundlage:** Der Satz hängt an allen 18 übernommenen Modulen der Bauliste `paket-m19-module.txt` (`paket-lemma-f`, `paket-kopplungspreis`, `paket-m19`). Diese sind außerhalb der Stufen entstanden und ungeprüft. Er hängt außerdem an den von ihnen importierten Modulen des Hauptbaums `lean/` und an Mathlib. Lean prüft die Herleitung. Eine Prüfung nach Abschnitt 5 des Protokolls hat niemand gemacht, auch nicht der Aussage: Insbesondere ist nicht geprüft, dass `tensorRank` und `BilinearAlgorithm` in `Basic.lean` den üblichen Begriff des bilinearen Rangs treffen.

## 3. Die Sätze im Einzelnen

`BinaryTightData.lean` (Namensraum `YangBounds.Slope.Binary`, importiert `BinaryTightRank`). Alle hergeleitet, in Lean.
- Endliche Fakten, per `decide`: `cross_minor`, `row_minor`, `sum_sq_mul`, `sum_mixed`, `cross_single_sum`, `triple`, `mco_Tv`.
- (a): `om_cross`.
- Grundidentität: `quadF`, `bc_crd`, `crd_mem_iff`.
- (b): `qco`, `quadF_eq`, `quad_eq_qco`, `hOf_mem_H`, `kq_of`.
- (c), binär: `exists_factor`, `omg`, `omg_apply`, `eps_comp`, `dot_omg`, `eps_eq_zero_of`, `dotLin`, `locGen_of_direct`.
- (c), F-Seite: `frobY_of_frame`, `pv`, `pv_surj`, `sum_V3_pv`, `bval_pts`, `omg_zero`, `quadF_off`, `point_rel`, `tau_rel`, `omg_direct`, `locGen_of`.
- (d), binär: `cub`, `nco`, `mco`, `Tw`, `Tv`, `cub_decomp`, `sum_cub`, `cub_Tw`.
- (d), F-Seite: `diag_ell`, `bc_comb`, `frob_step`, `crsF`, `crsF_dot`, `cubF_Tw`, `cubF_Tv`, `beta_sq`, `hmix_of`.
- Zusammenbau: `binTightY_of`, `binTightY_m19`, **`rank_m19`**.

Übernommen (Fundstellen, alle ungeprüft):
- `paket-m19`: `BinTightY`, `rank_m19_of_tightY`, `crd`, `Wsp`, `crd_surj`, `finrank_W`, `s_surj`, `exists_tau`, `dot_single` (`BinaryTightRank`); `LocGen`, `mixL`, `mixL_apply`, `eps`, `pt8_bijective`, `forall_V3` (`BinaryFanoCount`, `BinaryFanoImageRank`); `FrameData.bin`, `sys_bin`, `syz_bin`, `G_bin`, `mem_Vsyz`, `beta_inj`, `finrank_syz`, `ltf_indep`, `kos_mem`, `eta_bin`, `rowB_indep` (`BinarySyzygyM19`); `FrameData`, `frameData_of_moves`, `binary_basis_H`, `jv_eq_of_sys`, `c_minor_Y`, `ell_ne_zero`, `pi_omega_tight`, `pi_Y_tight` (`BinaryDescentM19`); `quadEvalL`, `quadEvalL_injective`, `Ypt`, `pts`, `bval`, `HP0`, `ell_off_Omega`, `point_kernels_direct` (`BinaryPointKernels`); `tight_m19_AB` (`BinaryFrameBeta`).
- `paket-lemma-f`: `FrobWitness`, `diag_injective` (`BinaryLemmaF`); `frobWitness_of_moves` (`BinaryFrameBridge`); `two_eq_zero_ratFunc` (`BinaryZeroD`).
- `paket-kopplungspreis`: `FrobY` (`BinaryRelationFrobenius`).
- Hauptbaum und Mathlib: `tensorRank`, `tensorRank_attained`, `BilinearAlgorithm` (`Basic.lean`); `scaled_basics_gen`, `satzG_mem_Om`, `Brent.zero_d_brentU`, `Brent.zero_d_brentQ`, `HP2`, `KOn`, `Om`, `Scaled`, `S8.f0N`; aus Mathlib unter anderem `Fintype.linearIndependent_iff`, `mul_left_cancel₀`, `Submodule.sum_mem`.

## 4. Achsenliste

Lokal nachgestellter Workflow-Lauf über die ganze Bauliste `paket-m19-module.txt` (jetzt 19 Module), mit den Befehlen aus `.github/workflows/erkundung-n2n.yml`:
- `stage`: alle 19 Dateien kopiert;
- `lake build` der 19 Module: erfolgreich, ohne Fehler;
- `sorry-check`: `SORRY-COUNT|0`;
- `axiom-report`: `AXIOM-SUMMARY|theorems=845|nonstandard=0`.

Alle Sätze des neuen Moduls hängen nur an `propext`, `Classical.choice` und `Quot.sound`, darunter `om_cross`, `crd_mem_iff`, `kq_of`, `locGen_of`, `hmix_of`, `binTightY_of`, `binTightY_m19` und `rank_m19`. Das Modul baut ohne Warnungen.

## 5. Nächster Schritt

Für den Endsatz ist kein Lean-Schritt mehr offen. Offen ist die Prüfung: die Aussage von `rank_m19` gegen den üblichen Rangbegriff und die übernommenen Pakete.

# Teil 2: Was sich ergibt

1. **Vermutet:** Die Unterscheidung „Ω gegen Y-Punkte“ trägt in diesem Weg nur über den Wert ℓ(t) = μ·P. Die binären Daten c_t = P εᵀ der Y-Punkte werden nicht gebraucht. Damit dürfte sich der Weg auf andere m übertragen lassen, solange `tight_m19_AB` (Punktkerne direkt, `quadEvalL` injektiv) und die Zählung in `BinaryTightRank` gelten.
2. **Vermutet:** Lemma F in Diagonalform (`diag_injective`) ist die einzige Frobenius-Eingabe, die der gemischte Rang braucht. `frobRel_injective` ist für `hmix` entbehrlich.
3. **Vermutet:** Die Fallunterscheidung `mco_Tv` (sieben Fälle über w ∈ F₂³ \ {0}) lässt sich durch eine Aussage ohne Fälle ersetzen. Für den Endsatz ist das ohne Belang.
