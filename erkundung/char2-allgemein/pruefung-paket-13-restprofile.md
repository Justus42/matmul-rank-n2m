Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu Paket 13 (PR #517) und zu `chatgpt-restprofile.md`

**übernommen (Quelle)** — Paket 13 (Claude Code, Opus): `omega_projection_bound` (dim P(K^Ω) ≤ g + d, mit `[Infinite K]`; über jedem Körper als `omega_projection_bound_of_dir` mit Richtungsannahme), `p_lambda_bound`, `sigma_bound`, `pair_rank_bound` (ε + σ ≤ 2g + 4d), `s_bound` (s ≤ 4g + 8d) und der Hauptsatz `rank_three_two_slope_198_41`: 198m ≤ 41·R(⟨3,2,m⟩) über jedem Körper. Axiome nur `propext`, `Classical.choice`, `Quot.sound`; Probe über `ZMod 2`.

**hergeleitet (Prosa)** — Kontrolle ohne eigenen Build: Die Challenge-Aussage verlangt nur `[Field K]`; `sorry` steht nur in der Challenge-Datei; die neuen Dateien enthalten kein `hTwo`.

**übernommen (Quelle)** — ChatGPT, Restprofile: (1) u_i(E) ⊆ S ∩ L₀, also dim EE ≤ d. (2) 2·dim(V₀ ∩ E) ≤ b_E + min(d, 2R, 2ν), daraus 2s ≤ 3(ε + σ), s ≤ 3g + 6d und die Steigung 150m ≤ 31R in jeder Charakteristik. (3) Restliste für m ≥ 17, m ≡ 0, 1 (mod 5): nur m = 20, 21, 26; m = 20, 26 und ein Profil bei m = 21 fallen durch (2), die zwei übrigen Profile bei m = 21 durch eine Lift- und Frobenius-Rechnung (§4). Damit eins über Yang für alle m ≥ 17 in jeder Charakteristik. Offen bleiben m = 15, 16 (und kleinere).

**hergeleitet (Prosa)** — Vom Chat nachgerechnet: (13) aus b₀u_i(h) − w_i(h) = c_i(π(h) + b₀h), ψ(h) = 0 und c_i = 0 auf Y; (14) aus der Definition von u_i; (15) über die Injektivität von (h₁, h₂) ↦ [c₁h₁ + c₂h₂] in F^Ω/U, t ≥ s − b_E und u_i(T)|_Ω mod U vom Rang ≤ min(d, 2R, 2ν); (16) und die Arithmetik 750m ≤ 155r, also 150/31. Diese Schritte tragen ohne Division durch 2.

**offen** — §4 (Sättigung, Liftrechnung (21)–(24), Frobenius (25)–(35)) ist nicht nachgerechnet. Kein eigener Build von Paket 13.
