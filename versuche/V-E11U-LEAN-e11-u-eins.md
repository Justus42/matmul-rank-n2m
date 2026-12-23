# V-E11U-LEAN: E₁₁ in Lean, u ≥ 1 gebaut, Satz 55 auf u = 1 zurückgeführt; u = 1 offen

- **Ziel (offen):** R_F₂(⟨3,2,11⟩) ≥ 55 in Lean ohne die Annahme `NoProfile11`, außerhalb der Stufen, über `NoProfile11AB (ZMod 2) profileE11` und `eleven_rank_of_noE11AB`.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-lean-e11-u-eins.md`. Bericht: `erkundung/char2-allgemein/opus-lean-e11-u-eins.md`.
- **Erreicht (hergeleitet, in Lean, ohne `sorry`, ungeprüft):** Modul `E11UEins.lean` in `erkundung/char2-allgemein/lean/paket-e11-rang-drei/`.
  - `u_pos`: Im Profil E₁₁ mit k_H = 11 gilt für einen Rahmen in Charakteristik zwei u ≥ 1. Das ist Dots Quadrik 𝒬 = R(𝐗^[2]) aus §2, in Rahmenkoordinaten.
  - `u_eq_one_noProfile`, `eleven_rank_of_noU1`: 55 ≤ R_F₂(⟨3,2,11⟩) folgt aus `NoE11U1`, dem Ausschluss des einzigen Restfalls (k_H, L, u) = (11, 21, 1).
  - Daten für u = 1: `ell_eq_one` (ℓ = q_Ω = 1), `first_syzygy` (D(a)U₀ + E(a)f = 0 mit unabhängigen D, E), `card_Y_le`, `CY_le_u1`, `local_kernels_u1`, `binary_zero`.
  - `first_syzygy_line`: Dot §3 Abs. 1. Die Relation hat Rang zwei, ihr Kern ist ein binärer Punkt u_q, und E ist parallel zu einer binären Geraden durch u_q (`rank_three_false`, `rank_two_line`).
- **Woran es hängt:** Dot §3 ab „Jetzt ist 𝒬 = YR + X(X+Y)e₁“, Dot §4 (drei binäre Rechtsformen, K35a) und Dot §5 (Projektion auf ⟨2,2,3⟩, 216 Tripel). Davor fehlt noch die Lokalisierung von ℒ_Y an einem Y-Punkt P₀ aus Dot §3 Abs. 1.
- **Was hilft (hergeleitet):**
  - Astra §6 (Annullator F, K = Z^⊥, Paarung mit Z) ist auf Dots Weg nicht nötig. u = 0 fällt direkt mit der Quadrik. Für u = 1 reichen `SyzU` und das Annullatorverbot `E11Elf.no_annihilator`.
  - Die Fallunterscheidung nach k_H ohne `hbin` stand schon: `E11Quadrik.e11_k11_noProfile` (über `BinaryFrame`, `crossY_frame`).
  - Ebene Geometrie über `RatFunc k`: Mit `Module.Dual.exists_forall_mem_ne_zero_of_forall_exists` findet man y ∈ ker ε mit δ·y ≠ 0 und weiteren Nichtnullbedingungen (`avoid`).
- **Gescheitert:** nichts Mathematisches. Nach drei von zwölf Blöcken angehalten und den gebauten Stand abgeliefert.
- **Technisches:**
  - Lean-Ausgabe in eine Datei schreiben, nicht an `head` leiten: Der Prozess blieb einmal hängen.
  - `simp [..., -mul_eq_zero]`, damit Produkte nicht in Disjunktionen zerfallen.
  - Kopien unter `lean/YangBounds/` vor dem Commit löschen.
- **Runde und Datum:** Auftragsnummer `opus-lean-e11-u-eins`, 23.12.2026.
