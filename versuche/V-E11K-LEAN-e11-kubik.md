# V-E11K-LEAN – E₁₁ über F₂ in Lean: Teil (c), u ≤ 2 und Gleichheitsfall k = 10, Abbruch vor dem Rest von Astra §3

- **Ziel (offen):** `Slope.Binary.NoProfile11 (ZMod 2) Slope.Binary.profileE11` in Lean, außerhalb der Stufen. Dritter Abschnitt: Teil (c) von Astras Kubikbudget, u ≤ 2, dann §3 und §§4–6 von `erkundung/a10-a12/codex-astra-e11-c12-f2.md`. Auftrag `erkundung/char2-allgemein/auftrag-opus-lean-e11-kubik.md`, Bericht `erkundung/char2-allgemein/opus-lean-e11-kubik.md`.
- **Erreicht (hergeleitet, in Lean, ohne `sorry`):** Paket `erkundung/char2-allgemein/lean/paket-e11-kubik/`.
  - Teil (c): dim HP₂ + 12 ≤ dim HP₃ + u für binäre Koeffizienten (`part_c`).
  - u ≤ 2 (`u_le_two`).
  - Die zwei Fälle (k, L) = (11, 21) oder (k, L, u) = (10, 18, 2) (`e11_cases`, `e11_cases_F2`).
  - Astra §3, erster Absatz: im Fall (10, 18, 2) dim HP₃ = 28, HP₂ ∩ F^Ω = U, HP₃ ∩ F^Ω = λ⁻¹Z₄, (HP₂)_Y = (HP₃)_Y mit Dimension 16 (`e11_k10_sharp`).
- **Woran es hängt:** Der Rest von §3: Punktzerlegung D_P an den sieben binären Punkten, lokale Rangverluste der beiden linearen H-Relationen, die Rang-13-Rechnung über F₂, die Fehlertripel u(h), w(h). Grund des Abbruchs: Aufwand, kein mathematisches Hindernis gefunden.
- **Was hilft (hergeleitet):**
  - u ≤ 2 braucht keine neue Zählung. Im Hauptbaum stehen u ≤ d + q (`uDim_le_d_add_q`, g = 0) und q ≤ g + d (`qOm_le`); `qDim` und `qOm` sind definitorisch gleich.
  - Für (c) genügt eine Rangsatz-Zählung über die Einschränkung auf Y (`dim_add_le_of_restrict`). Der Rang zwölf der Normalenspalten folgt aus Θ injektiv auf T (`decomp_gen`) und Θ(a × h) = −Σ(a×b)ᵢhᵢ.
  - Mit `Moves` ist z(1+z)·λ⁻¹(a × b) = a × a^[2] eine Rechnung pro Stelle; kein Basiswechsel nötig.
  - Der Gleichheitsfall der Zählung (`restrict_eq_of_dim_eq`) liefert alle Gleichungen des ersten Absatzes von §3 auf einmal.
- **Technisches:**
  - `FiniteDimensional`-Instanzen für Untermoduln von `Fin 54 → RatFunc k` als Hilfssatz-Argumente führten zu einer `whnf`-Zeitüberschreitung. Abhilfe: `[FiniteDimensional K V]` für den Umgebungsraum, `K`, `V`, `W` explizit übergeben.
  - `cross_apply` ist neben `MovingFrame` auch in Mathlib (`crossProduct`) belegt; voll qualifizieren.
  - `a * b • c` ist `a * (b • c)`; Skalare klammern.
- **Runde und Datum:** Auftragsnummer `opus-lean-e11-kubik`, 21.12.2026.
