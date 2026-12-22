# V-E11E-LEAN – E₁₁ in Lean, Fall (11, 21) mit u = 2: Raum D und symmetrische Matrix stehen, Rang drei ist offen

- **Ziel (offen):** `Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11` in Lean, außerhalb der Stufen. Neunter Abschnitt: Fall u = 2 aus Astra §4 (`erkundung/a10-a12/codex-astra-e11-c12-f2.md`), beginnend mit Schritt 2(a) aus „Nächster Schritt“ in `opus-lean-e11-quadrik.md`. Auftrag `erkundung/char2-allgemein/auftrag-opus-lean-e11-elf.md`, Bericht `erkundung/char2-allgemein/opus-lean-e11-elf.md`.
- **Erreicht (hergeleitet, in Lean, ohne `sorry`, ungeprüft):** Paket `erkundung/char2-allgemein/lean/paket-e11-elf/`, für jeden Grundkörper k.
  - `e11_rel`: Schritt 2(a), die formalen Relationen von Grad eins bis drei auf H sind F·R, P₁R, P₂R; kein linearer Annullator auf S.
  - `finrank_D`: dim D = 5 für D = {j ∈ J³ : a × j ∈ U³}; unterwegs `five_le_finrank_D`, `zero_or_point`, `dirs_finite`, `common_dir`, `cross_smul`.
  - `exists_sym`, `sym_on_Y`: symmetrische N ≠ 0 mit Spalten in D, auf Y Vielfaches von a aᵀ.
  - `rank_ne_two`, `rank_one`, `rank_three`: Rang zwei unmöglich; Rang eins liefert f ∈ J, f ≠ 0, auf Y nur an Stellen mit a(t) ∥ c; Rang drei liefert zwei unabhängige Urbilder x, y von a·H und R(x × y) = 0.
- **Umgangen, nicht gescheitert: Schritt 2(b), feste rechte Räume W_P.** D steht koordinatenfrei als Raum von Tripeln in J³ mit (a × j)_Y = 0 (`mem_Dtr_iff`), über dem bewegten Körper F. Für alles oben reicht das. Die Festigkeit braucht erst der Rest von Rang drei.
- **Verworfen: Koordinatenwechsel mit d als erstem Basisvektor (Aufwand).** Statt seiner: j × d ∈ T(J) = a × H³, also j × d = a × g, und w = g × d ∈ T(H) mit Σ dᵢwᵢ = 0 (`zero_or_point`). Kein Basiswechsel in Lean nötig.
- **Woran es hängt:** Am Rest von Rang drei (Astra §4, Abs. 8 und 9). Nichtbinärer Nullpunkt: zuerst die algebraische Aussage aᵀB(a × a^[2]) = 0 ⇒ B skalar, dann die D_P-Summe (`E11Quadrik.sup_ker_eq`). Binärer Nullpunkt: braucht Ω-Information über D, die `Dtr` nicht trägt (Ω-Stellen, zwölf Normalenspalten aus §2). Danach Astra §5 (Rang eins) und §6. Grund des Endes: Auftragsumfang bis 2(d) erledigt (sieben von zehn Rechenblöcken), kein mathematisches Hindernis gefunden.
- **Was hilft (hergeleitet):**
  - „Drei Eigenrichtungen ⇒ skalar“ als binäre Quadrik mit drei paarweise unabhängigen Nullstellen (`quad_zero`, Adjunkte mit `linear_combination`).
  - Endliche Vereinigung echter Unterräume über unendlichem Körper: `Submodule.exists_forall_notMem_of_forall_ne_top` mit `E11Quadrik.infinite_ratFunc`.
  - Dimensionsschluss 15 > 14 über `MovingFrame.finrank_map_add_inf_ker` mit der linearen Abbildung `anti` (antisymmetrische Differenzen).
- **Technisches:** `simp only [h]` mit `h k : y k = a k * y 0` schleift; je Summand mit `Finset.sum_congr` und `rw`. Ziel `x ∈ ↑(ker f)` braucht zuerst `SetLike.mem_coe`. `finrank_eq_one_iff'` erst nach einem eigenen `have` anwenden (sonst whnf-Abbruch).
- **Runde und Datum:** Auftragsnummer `opus-lean-e11-elf`, 22.12.2026.
