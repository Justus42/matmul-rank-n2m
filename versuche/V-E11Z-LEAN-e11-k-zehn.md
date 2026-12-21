# V-E11Z-LEAN – E₁₁ über F₂ in Lean: Fall k = 10 bis auf Astras Rang-13-Aussage, Abbruch vor den Schritten 1 bis 3

- **Ziel (offen):** `Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11` in Lean, außerhalb der Stufen. Vierter Abschnitt: Ausschluss von (k, L, u) = (10, 18, 2), Astra §3 nach dem ersten Absatz (`erkundung/a10-a12/codex-astra-e11-c12-f2.md`). Auftrag `erkundung/char2-allgemein/auftrag-opus-lean-e11-k-zehn.md`, Bericht `erkundung/char2-allgemein/opus-lean-e11-k-zehn.md`.
- **Erreicht (hergeleitet, in Lean, ohne `sorry`):** Paket `erkundung/char2-allgemein/lean/paket-e11-k-zehn/`.
  - Schritt 4 (Fehlertripel, p(h) = −bh auf Ω, Θ injektiv auf T), bedingt auf `SyzU`: `k10_excluded`.
  - ℓ₀ = 0 bei u = 2 (`ell_eq_zero`), Paare in D liegen dann in U² (`pair_mem_U`).
  - Jede a-Syzygie in S³ ist a × j (`syz_S_eq_cross`), T = a × H³ ⊆ (HP₁)³ (`Tsp_le_HP1`), a × j ∈ (HP₂)³ ⇒ j ∈ (HP₁)³ (`mem_HP1_of_cross`).
  - Damit: Astras Rang-13-Aussage `CrossY` im Fall k = 10 ⇒ nur (11, 21) (`e11_k11_of_crossY`).
  - Auf Y ist a(t) binär mit a₀ = 1 (`a_binary_on_Y`).
- **Woran es hängt:** `CrossY` selbst, also Astra §3, zweiter und dritter Absatz: Punktzerlegung D_P, lokale Rangverluste von R₁, R₂, Rang-13-Rechnung. Grund des Abbruchs: Aufwand, kein mathematisches Hindernis gefunden. Offene Frage (nicht geprüft): Im Lean-Rahmen `Moves` liegen auf Y nur die vier binären Punkte (1, x, y), weil `a0_ne_zero` die Punkte mit erster Koordinate null ausschließt. Astra rechnet mit sieben Punkten bis auf Basiswechsel. Die Zählungen von §3 sind auf vier Punkte umzustellen und neu nachzurechnen.
- **Was hilft (hergeleitet):**
  - Die Fehlertripel stehen im Hauptbaum schon als `uOnH`, `wOnH` (Richtungen (1,0), (0,1)) und als Brent-Paar von `mixSyz`. Mit δᵢ = π(aᵢh) + bᵢh sind a × δ = (m, −u₂, u₁) und b × δ = (q, −w₂, w₁), und es gilt a·(b × δ) = −b·(a × δ).
  - ℓ₀ = 0 folgt aus `ell_eq` mit g = 0, d = 1, q ≤ 1, u = 2. Ein Paar (x, y) ∈ D hat dann x_Y ∈ M_Y = 0.
  - Astras „höchstens eine Projektion modulo HP₁“ ist bei E₁₁ sogar null, weil T = a × H³ (Dimension zwölf auf beiden Seiten).
  - Der Ausschluss braucht nur `SyzU`: Alle Zwischenschritte von `SyzU` bis zum Widerspruch stehen in Lean.
- **Technisches:** In `linear_combination` mit Hypothesen der Form `0 = E` die Koeffizienten negieren. `onSet_mul` vorwärts umschreiben. `MovingFrame.cross_apply` ausschreiben. Tsp-Mitgliedschaft über `change lin K a s = 0` statt `rw [LinearMap.mem_ker]`.
- **Runde und Datum:** Auftragsnummer `opus-lean-e11-k-zehn`, 21.12.2026.
