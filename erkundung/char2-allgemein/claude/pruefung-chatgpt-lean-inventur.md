Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-lean-inventur.md` und `chatgpt-a9-wegdatei-rho3-v2.md`

Beide ChatGPT, Lesestand `a6cf014`, unverändert abgelegt.

**übernommen (Quelle), Wegdatei v2** — Sie führt die Fable-, Neon- und Lean-Befunde und R1–R3 der Kettenprüfung zusammen. Weiter offen sind 13 Tripel. Als schwächste Brücken nennt sie die Herkunft der Defektgleichung A_n z = s k, die Grundidentitäten der Restprofile und den Abgleich von Lean und Prosa.

**übernommen (Quelle), Lean-Inventur** —
- **Lean deckt den Rahmen bis zum Profil:** SC, FE und ihre Herstellung, die Brent-Paare (T8), U = 0 (`usp_le_g`), S = K′ mit dim 17, |Ω| = 10 als Zahlenspezialisierung, K39a/b, P11, die Kernschranke (`kernel_count_K2`), u = w = 0 bei d = 0 und die Diagonalisierung in Charakteristik 2 (`diagEval`, `witness_kernel_diag`).
- **Zentraler Fund:** `erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean` enthält zwei Sätze:
  - `nine_short_profile_any`: Jeder kurze Algorithmus für ⟨3,2,9⟩ der Länge 44 hat im bewegten Rahmen das Profil A₉.
  - `rank_3_2_9_of_noCaseA`: Aus NoCaseA folgt R(⟨3,2,9⟩) ≥ 45.
- **Lücke:** Lean hat keinen Satz für den Übergang vom formalen Profil zum geometrischen A₉-Rahmen der Prosa: die zehn kubisch unisolventen Normalen, die Blockkapazität, die Markierungen, die Defektgleichung, die Rohpfade, DQ und FL/EI. Ab dort und für alle späteren Lemmata gibt es nichts.
- **Namensfallen:** Das lokale ρ = 3 ist nicht `SlopeDimensions.ρ` (= 10). Das lokale D ist nicht `R328.Dsp`. V ist in Lean oft Fʳ, nicht der 17-dimensionale Raum.
- Lean-Sätze in Charakteristik 2, die die Prosa nicht benutzt: `triangle_witness`, `ret0`/`ret_v`, `omega_projection_bound`, `liftSys_hasse`, `D0_Y_eqs`/`D0_omega_eq`.

**hergeleitet (Prosa)** —
- Damit ist das Ziel der ganzen A₉-Arbeit in Lean-Form klar: **NoCaseA**. Die Prosa unter `char2-allgemein/` arbeitet daran, NoCaseA in Charakteristik 2 zu zeigen.
- Lean bringt den Rahmen sauber bis zum Profil. Die schwächste Stelle der gesamten Kette ist der **Übergang vom Lean-Profil zum geometrischen Rahmen der Prosa**, also DQ §1–§2 und die Defektgleichung, nicht mehr FE.
- Nächster Schritt: ein Wörterbuch Lean ↔ Prosa mit Herleitung dieses Übergangs (`auftrag-chatgpt-a9-lean-bruecke.md`).

**offen** — Übergang Profil → Geometrie; Herkunft der Defektgleichung; ob die ungenutzten Lean-Sätze in Charakteristik 2 Prosa-Schritte ersetzen können.
