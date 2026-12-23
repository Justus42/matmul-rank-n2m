# V-M19D-LEAN – `BinTightY` für die Daten eines Algorithmus bei m = 19 und Endsatz 94 in Lean

- **Ziel:** Die vier Zusatzfelder von `BinTightY` (Rang 2 auf Ω, `KQ`, `LocGen`, `hmix`) F-seitig herleiten, `binTightY_of` neben `binTight_of` bauen und mit `rank_m19_of_tightY` den Endsatz `94 ≤ tensorRank (ZMod 2) 3 2 19` erreichen. Außerhalb der Stufen. Auftrag `erkundung/char2-allgemein/auftrag-opus-lean-m19-algodaten.md`, Bericht `erkundung/char2-allgemein/opus-lean-m19-algodaten.md`.
- **Erreicht (in Lean, lokal ohne `sorry`, nur Standardaxiome; der Actions-Lauf startet mit dem Pull Request):** ein neues Modul `erkundung/char2-allgemein/lean/paket-m19/BinaryTightData.lean` mit `om_cross`, `kq_of`, `locGen_of`, `hmix_of`, `binTightY_of`, `binTightY_m19` und dem Endsatz `YangBounds.Slope.Binary.rank_m19 : 94 ≤ YangBounds.tensorRank (ZMod 2) 3 2 19`. Behauptet, nicht geprüft. Kein Fehlschlag. Der Eintrag hält den Weg und die Technik fest.
- **Was hilft (hergeleitet):**
  - Eine Grundidentität für alles: crd(A, s) ∈ V genau dann, wenn Σ_ν A_ν(ℓ, ℓ) h_ν + (s·ℓ) q(y) = 0 an jedem Index (`crd_mem_iff`). Aus ihr folgen `KQ` (mit `quadEvalL_injective`), die Punktrelation an den Y-Punkten und beide Kubik-Relationen für `hmix`.
  - `LocGen` geht über die Unabhängigkeit der Räume ω_U(F₂³) mit ω_U(a)_ν = a·(U × Q_ν(U)), dann Dualisieren (`locGen_of_direct`). Die Unabhängigkeit kommt aus `point_kernels_direct`. Die Y-Punkte brauchen nur ℓ(t) = μ·P (`ell_off_Omega`), keine eigenen binären Daten.
  - `hmix` braucht nur Lemma F in Diagonalform (`diag_injective`), zweimal: einmal für die Kubiken (w × X)·Q_ν(X), deren gemischter Koeffizient null ist; dann für (v·X)(v·Q_ν(X)) mit v aus einer Fallunterscheidung über w (`mco_Tv`). `frobRel_injective` wird nicht gebraucht.
  - Die Tafel τ_i mit s(τ_i) = e_i liefern `s_surj` und `exists_tau` schon fertig; `Fano.dot a (Pi.single i 1) = a i` steht als `dot_single` in `BinaryTightRank`.
- **Technisches:**
  - Skalare aus `ZMod 2` auf F-Vektoren: `simp` macht aus `β x * v` gern `x • v`. `Algebra.smul_def` in die `simp`-Liste nehmen oder die Gleichung explizit mit `Finset.sum_apply`, `Pi.smul_apply`, `smul_eq_mul` umformen.
  - `ring` innerhalb von `first | ring | …` scheitert nicht, sondern fällt auf `ring_nf` zurück. Für Alternativen `ring1` benutzen. Reste der Form `x * 2` in `ZMod 2` mit `ring_nf; reduce_mod_char` schließen.
  - Mit `set` gebundene lokale Definitionen passen nicht auf Ziele, die später aus Lemmata mit ausgeschriebenen Termen entstehen; Hypothesen wie `hrel` dann mit den ausgeschriebenen Termen formulieren.
  - `rw [← lemma]` schreibt alle Vorkommen um. Für eine Stelle `have := …; rw […] at this` benutzen.
  - `push_neg` ist in dieser Mathlib-Fassung veraltet; `push Not` benutzen.
  - Toolchain wie in V-M19S: Archiv aus den GitHub-Releases entpacken und mit `elan toolchain link` einhängen.
- **Runde und Datum:** Auftragsnummer `opus-lean-m19-algodaten`, 23.12.2026.
