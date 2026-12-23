# V-M19Z-LEAN – Syzygienraum J³₀ bei m = 19 binär in Lean; Koszul-Teil; binäre Form der straffen Lage; K_P und Rangschranke 20 nicht begonnen

- **Ziel:** Endsatz `94 ≤ tensorRank (ZMod 2) 3 2 19` ohne `sorry`, über `no_tight_m19`, nach den Schritten 1 bis 3 in `opus-lean-m19-abstieg.md` §4. Außerhalb der Stufen. Auftrag `erkundung/char2-allgemein/auftrag-opus-lean-m19-zeilen.md`, Bericht `erkundung/char2-allgemein/opus-lean-m19-zeilen.md`.
- **Erreicht (in Lean, lokal ohne `sorry`, nur Standardaxiome; der Actions-Lauf startet mit dem Pull Request):** ein neues Modul `erkundung/char2-allgemein/lean/paket-m19/BinarySyzygyM19.lean`.
  - J³₀ ≅ Kern einer binären Matrix `syzMat D` (`mem_Vsyz`, `finrank_syz`), über „M_t(Y) alternierend an jedem t“;
  - Θ wird auf Ω zum binären Funktional M_t(·)₀₁; diese 21 Funktionale sind auf dem binären Kern unabhängig (`ltf_indep`);
  - die 18 Koszul-Vektoren liegen im binären Kern und sind unabhängig (`kos_mem`, `rowB_indep`, `kos_indep`); Koszul-Zeile = η (a × b) (`eta_bin`, `kos_row`);
  - binäre Form `BinTight` und `binTight_m19`; bedingter Endsatz `rank_m19_of_binary`: (∀ X, ¬ BinTight X) ⇒ 94 ≤ tensorRank.
- **Nicht erreicht:** der Endsatz. Grund: Umfang. Schritt 2 (binärer Teil von K_P, `LocalImage`) ist nicht begonnen, von Schritt 3 fehlt die obere Schranke 20 (Bildreduktion, `image_rank_six`, `hmix`). Ein mathematisches Hindernis habe ich nicht gesehen. `BinTight` in der jetzigen Fassung enthält die Y-Daten noch nicht; ohne sie trägt der bedingte Endsatz vermutlich nicht. Der nächste Schritt steht im Bericht, §4.
- **Was hilft (hergeleitet):**
  - Statt des τ-Systems (1) mit (y, Q_ν): z′_j = q(Y_j) und M_t(Y)_{bb′} = Σ_j c_t(j,b) G_t(Y)_{j,swp b′}. Syzygie, Θ und beide Brent-Fehler sind uᵀMu, wᵀMu, uᵀMw − wᵀMu und wᵀMw (mal λ/δ). Bei Defekt null verschwinden beide Brent-Fehler (`zero_d_brentU`, `zero_d_brentQ`), also ist J³₀ genau „M_t alternierend“, und das ist binär.
  - Die Eichung des Plans ist hier der Koszul-Teil ℓ × (e_j h); ihre Unabhängigkeit folgt aus der Unabhängigkeit der 18 Zeilen der B_ν, und die aus der Injektivität von `linEval`.
  - Das Ziel als reine F₂-Aussage (`BinData`, `BinTight`) zu formulieren trennt den Körperwechsel vollständig vom Rest.
- **Technisches:**
  - `linEval` ist nur über `RatFunc k` definiert. Für allgemeines F die Injektivität als Prädikat (`LinInj`) ablegen und bei m = 19 mit `linEval_apply` übersetzen.
  - `sysMat` benutzt `open Classical`; für die `Finset`-Fassung `by_cases`, `simp only [h, ↓reduceIte]` und `split_ifs <;> rfl`.
  - `fin_cases` scheitert an einer mit `set` oder `let` gebundenen Variablen; eine eigene Definition (`kosY`) hilft.
  - Bei `Descent.bc` den Zielkörper angeben (`(Descent.bc B : _ → F)`), sonst bleibt `OfNat` hängen.
  - Toolchain wie in V-M19S: Archiv aus den GitHub-Releases entpacken und mit `elan toolchain link` einhängen.
- **Runde und Datum:** Auftragsnummer `opus-lean-m19-zeilen`, 23.12.2026.
