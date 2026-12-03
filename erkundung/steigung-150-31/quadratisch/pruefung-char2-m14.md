Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesen: ⟨3,2,14⟩ in Charakteristik 2 (Gemini) und Bauplan für m = 9 (ChatGPT)

Nachrechnung durch den Begleitchat am 03.12.2026 zu `gemini-11-char2-m14.md` und `../lean/bauplan-k52-m9.md`. Kein Lean-Lauf.

## Gemini: d = 0 ⇒ s ≤ 2·dim U ≤ 2g, ohne 2 ≠ 0

Nachgerechnet, kein Fehler gefunden:
- L1: c₁h₁ + c₂h₂ = 0 mit h_i ∈ H ⇒ h_i = 0 (Syzygie (−a₁h₁ − a₂h₂, h₁, h₂), Θ injektiv). Folgerung c_i²h = 0 ⇒ h = 0.
- Bei d = 0 verschwinden die ersten Fehler ohne 2 ≠ 0 (Faserinklusion, T-05, T-08, T-14, T-09). Mit D2* gilt dann w_i(h) = −c_i(π(h) + b₀h) und w_i(H) ⊆ U.
- L2: b_e ≤ dim U (Einschränkung auf |T| = dim U Stellen, auf denen U injektiv eingeschränkt wird).
- L3: für h ∈ V₀ gilt c_ic_kh = w_i(a_kh) − a_kw_i(h) (D2* auf a_kh, u_k(h) = 0); auf V₀ ∩ H_e also c₁²h ∈ U.
- Damit s ≤ dim(V₀ ∩ H_e) + b_e ≤ 2·dim U.
- dim U ≤ g kürzer als bei Gemini: U ⊆ D₁ ⊆ L₀ und S ∩ U ⊆ S ∩ L₀ = 0, also dim U ≤ dim K′ − dim S = g. D1 und dim U = p − g werden nicht gebraucht.

Für m = 14, r = 68 gilt s = 2 + 2g + 3d + 3e + h*. Eigene Aufzählung: Mit DIM1, DIM3, K39a, K39b und „d = 0 ⇒ s ≤ 2g“ bleibt kein Tupel; ohne K39b bleibt (2,0,1,0,0,7,5). Der Satz über invariante Räume wird nicht gebraucht (K39a erledigt v = 0).

Benötigt ohne 2 ≠ 0: K39a (Lean, ohne 2 ≠ 0), K39b (braucht K35 für Grad 2 in jeder Charakteristik), FE im bewegten Rahmen (T-64/T-65 im Bauplan), Faserinklusion (L-15, K1), T-05, T-08, T-09, T-10, T-14, DIM1, DIM3, Rangbrücke mit Yang. Zu prüfen, ob die Lean-Fassungen von T-05, T-08, T-09, T-10 und der Dimensionsidentitäten ohne 2 ≠ 0 auskommen (T-14 tut es).

Vorschlag für K35 Grad 2 in Charakteristik 2 ohne Wurzelziehen: Sind alle Ableitungen der quadratischen Relation null, hat sie die Form α + βa₁² + γa₂² auf dem Träger. K35a liefert einen nichtverschwindenden 3×3-Minor der Matrix der Zeilen (1, a₁(t), a₂(t)) auf dem Träger von h. Der Frobenius ist in Charakteristik 2 ein Ringhomomorphismus, also ist der entsprechende Minor von (1, a₁(t)², a₂(t)²) dessen Quadrat und ungleich null; damit ist α = β = γ = 0.

Für m = 20, r = 97 bleibt mit denselben Filtern (3,0,1,0,0,10,7) (d = 1); für m = 9 bleiben beide Tupel (s ≤ 2g greift nicht).

## ChatGPT: Bauplan T-60 bis T-77

Stichprobenartig gegen die genannten Lean-Bausteine abgeglichen (L-15 `R328.KOn_Om_le_Kpp`, `Fam3.k1`, `Moves`, Paket 5). Aufbau schlüssig; für eine charakteristikfreie Fassung (m = 14) sollten T-60 bis T-63 ohne `hTwo` geplant werden (siehe oben).

## ChatGPT: m = 10, Fall 2, Unterfall t_λ = 0

Nicht im Einzelnen nachgerechnet. Offen bleibt genau ein Haushalt (dim HP₂ = 16, b_e = 2, ν = q_Y = 0); gesucht ist w_i(H) ⊆ L₀ oder der Ausschluss von dim U ≥ 2.
