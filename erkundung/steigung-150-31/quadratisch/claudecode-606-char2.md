Außerhalb der Stufen, ungeprüft, kein Status.

# Steigung 606/125 in Charakteristik 2: Stellen mit 2 ≠ 0, Ersatz, Verlust und LP

**übernommen (Quelle)** — Auftrag: `erkundung/steigung-150-31/auftrag-claudecode-606-char2.md`. Eine Claude-Code-Sitzung außerhalb der Stufen, ohne Subagenten und ohne Fremdmodelle. Grundlage: `main` bei `b32e0c0`. Gelesen: `CLAUDE.md`, `erkundung/begleitchat-einstieg.md`, `quadratisch/chatgpt-2-606-125.md`, `uebergabe-chatgpt.md`, `lean/bauplan-606.md`, `lean/paket-8/` (`SlopeQuadraticRank.lean`, `bericht-8.md`), `lean/paket-14/bericht-14.md`, `char2-allgemein/chatgpt-restprofile-9-11.md` §0 bis §2.2, `char2-allgemein/chatgpt-e11-deltaA-eins-gram.md` §0 bis §3.1 und §6, `versuche/` (README und Dateinamen; zu Steigung oder Charakteristik 2 liegt dort nichts).

**übernommen (Quelle)** — Offenlegung einer Abweichung von der Leseliste: Um die Lean-Zeilen der Sätze mit `hTwo` zu nennen, habe ich mit `grep` nach `hTwo` und nach den Satznamen in `lean/paket-2/SlopeBrentMoving.lean`, `lean/paket-3/SlopeQuadratic.lean` und `lean/paket-4/SlopeQuadraticBound.lean` gesucht und die Zeilen 555 bis 570 von `SlopeQuadratic.lean` angesehen. Sonst habe ich diese Dateien nicht gelesen. Die Lean-Dateien von Paket 13 und 14 habe ich nicht geöffnet; was ich über sie sage, stammt aus `bericht-14.md`.

Bezeichnungen wie in den Quellen: Profil (v,g,d,e,h*,n,s), x = 5r − 24m, E = H_e = ker ψ ⊆ H mit N = dim E = n − B, B = b_e = dim ψ(H), R = r_e = rk(u_λ|E), ν = rk(u_λ|_Y auf H_λ), ε = rk(u_λ|H_λ), σ = dim w_λ(ker u_λ), EE = u₁(E) + u₂(E), W = V₀, T = W ∩ E, t = dim T, U = K′ ∩ F^Ω, Z = Θ(J³₀), C_T = c₁T + c₂T. Alles im bewegten Rahmen über RatFunc k mit einer guten Richtung λ.

## Ergebnis in Kürze

- **hergeleitet (Prosa)** — Die Kette zu 606/125 benutzt 2 ≠ 0 an genau zwei Stellen: (A) Q17/Q18, die Injektivität des quadratischen Zeugen, und (B) Q19 über L4, die Halbierung im zweiten Fehler. Alles andere (Q12, Q20, Q24, `dim EE ≤ 2R`, L3b, L5, DIM1 bis DIM3, Richtungswahl, Rangbrücke) ist charakteristikfrei; die übrigen `hTwo` in Paket 8 werden nur durchgereicht.
- **hergeleitet (Prosa)** — (B) lässt sich charakteristikfrei ersetzen: `b_E + R ≤ ε + σ ≤ (g+2d) + (g+2d−ν)`. Q19 gilt also über jedem Körper, und die Bausteine dazu nennt Bericht 14 als Lean-Sätze ohne `hTwo`.
- **hergeleitet (Prosa)** — (A) lässt sich nicht ersetzen. Ohne Division durch 2 gilt nur `dim K₂(E) ≤ q_Y + 3·dim EE + δ_T`. Dabei ist δ_T die Kerndimension des Dreieckszeugen. In Charakteristik 2 hat dieser Kern die Form „Diagonale plus Koszul-Anteil aus T“. Ich zeige `δ_T ≤ h* + v + B + min(B, t)`. Damit lautet Q21 in Charakteristik 2: `6m + 9v + 5g + 48e + 17h* + 4ν ≤ 25x + 2δ_T`.
- **hergeleitet (Prosa)** — Mit dieser Verlustschranke allein ist das LP genau bei 150/31 scharf, es gibt also keinen Gewinn. Die scharfe Ecke liegt bei R = ν = EE = 0, B = 2t und E = T.
- **hergeleitet (Prosa)** — Neu ist ein charakteristikfreies Lemma **R43**, eine robuste Fassung von Paket 14 §4.3 (`s_le_t_of_bE_eq`): `s ≤ t + 3κ + 4ν` mit `κ = dim(ψ(H) + C_T) − 2t ≤ min(B, B + dim EE − 2t)`. Es schneidet genau diese Ecke ab. Das LP gibt dann **402/83 = 4,84337…** über jedem Körper. Das ist eine Zwischenstufe über 150/31 = 4,83871… und unter 606/125 = 4,848. Die quadratische Ungleichung mit der Verlustschranke trägt dazu in Charakteristik 2 nichts bei.
- **offen** — R43 ist neue Prosa dieser Sitzung und nicht gegengelesen, nicht in Lean und nicht an echten Verfahren nachgerechnet. Die Steigung 402/83 steht und fällt mit R43.

## 1. Wo wird durch 2 geteilt?

### 1.1 Prosa

| Nr. | Schritt | Datei, Zeile | Benutzung von 2 ≠ 0 |
| --- | --- | --- | --- |
| P1 | Q2: `2Θ(j) = Σ aᵢ𝒜ᵢ(M) − u(j)|_Ω` | `quadratisch/chatgpt-2-606-125.md:35–38` | Die Identität selbst ist charakteristikfrei. Die Symmetrisierung der Relation mit Diagonale `2h_ii` steht in `lean/bauplan-606.md:59`. |
| P2 | Q17, Kernschluss `u(j) = −2Θ(j) ∈ K′ ∩ Z ⇒ Θ(j) = 0` | `chatgpt-2-606-125.md:59–80` (Gleichungen in 67 und 71), Zusammenfassung 452 | Aus `−2Θ(j) = 0` wird `Θ(j) = 0`; außerdem gibt die Diagonale `2h_ii = 0` die Diagonaleinträge zurück. |
| P3 | Q18 `dim K₂(H_e) ≤ q_Y + 3 dim E_e` | `chatgpt-2-606-125.md:90–94`, 456 | über P2 |
| P4 | L4 `w_λ(ker u_λ) ⊆ E_λ ∩ U`, Beweis über `2w_λ(h) = −u_λ(q_zξ̇)` | `uebergabe-chatgpt.md:356–393` (Division in 376 und 391, Hinweis in 412 und 686) | `w = −u(·)/2` |
| P5 | Q19 `b_e + r_e ≤ 2ε − ν ≤ 2g + 4d − ν` | `chatgpt-2-606-125.md:105–129`, 458; Hinweis in 174 („Erst die Verwendung von Q17 und Q19 benötigt wieder 2 ≠ 0“) | über L4 |
| P6 | Q21 und 606m ≤ 125r | `chatgpt-2-606-125.md:190–250`, 494 | nur über P3 und P5 |
| P7 | Q22/Q23 über die Zerlegung Q14 | `chatgpt-2-606-125.md:298–335` | Q14 steht in `chatgpt-1-339-70.md`, nicht in meiner Leseliste. **offen**, ob dort 2 ≠ 0 benutzt wird; für die Steigung wird Q23 nicht gebraucht. |
| P8 | Q26 (Astra A) | `chatgpt-2-606-125.md:381–396` | über Q17; bedingt und nicht Teil der Kette |

**hergeleitet (Prosa)** — Charakteristikfrei sind nach den Quellen und nach meiner Nachrechnung: Q12 (`chatgpt-2-606-125.md:192–194`, Quotientenränge), Q20 und Q24 (Zeilen 133–174 und 341–358; die Quelle sagt es in 174 und 494), `dim E_e ≤ 2r_e` (`uebergabe-chatgpt.md:425–427`, generische Richtung), L1 bis L3 (`uebergabe-chatgpt.md:279–352`, dort ausdrücklich „auch in Charakteristik zwei“), L5 (`uebergabe-chatgpt.md:433–441`), DIM1 bis DIM3 (`uebergabe-chatgpt.md:91–93`) sowie der Übergang Q21 ⇒ 606/125 (reine Arithmetik).

### 1.2 Lean

| Nr. | Satz | Datei, Zeile | Benutzung |
| --- | --- | --- | --- |
| L-a | Symmetrisierung `qRows` mit `(2 : K) •` auf der Diagonale | `lean/paket-3/SlopeQuadratic.lean:246–252`, Doppelung in 279 | Definition, Faktor 2 |
| L-b | T-41 `quadratic_witness_injective` | `paket-3/SlopeQuadratic.lean:357`; Schluss `brentU = −2·Theta` in 371–388, Diagonale in 417–422 | `hTwo` (P2) |
| L-c | T-42 `quadratic_kernel_bound` | `paket-3/SlopeQuadratic.lean:435` (Aufruf in 448); Bauplan `lean/bauplan-606.md:27` | über L-b |
| L-d | `moving_second_brent_range`, `moving_second_direction_range`, `moving_direction_pair_bound` (L4) | `paket-2/SlopeBrentMoving.lean:313–326` (Hilfssatz `mem_of_two_smul_mem`), 343, 514 | `hTwo` (P4) |
| L-e | T-45 `moving_joint_budget` (Q19) | `paket-3/SlopeQuadratic.lean:559`, Aufruf von `moving_direction_pair_bound … hTwo` in 563; Bauplan `bauplan-606.md:40` | über L-d |
| L-f | T-49 `quadratic_dimension_budget` | `paket-4/SlopeQuadraticBound.lean:20` (Aufruf von T-42 in 40); Bauplan `bauplan-606.md:73` | über L-c |
| L-g | `quadratic_kernel_inequality` | `paket-4/SlopeQuadraticBound.lean:52` (65) | über L-f |
| L-h | T-51 `quadratic_master` | `lean/paket-8/SlopeQuadraticRank.lean:17–26` (`hTwo` in 18, Aufruf in 24); Bauplan `bauplan-606.md:82` | durchgereicht |
| L-i | `two_ne_zero_in_ratFunc` | `paket-8/SlopeQuadraticRank.lean:28–30` | überträgt `hTwo` nach `RatFunc K` |
| L-j | T-52, T-53, T-54 | `paket-8/SlopeQuadraticRank.lean:33–51` (`hTwo` in 34, benutzt in 44–47), 54–62, 65–68; Bauplan `bauplan-606.md:91, 95, 100` | durchgereicht (L-e, L-h) |
| L-k | T-55/T-56 öffentlicher Satz | `bauplan-606.md:116–118`; Satzkopf in `paket-8/bericht-8.md:188` | Binder `hTwo` |

**übernommen (Quelle)** — Ohne `hTwo` laut Bauplan (`bauplan-606.md:19–54`): T-40 (Q12), T-43 (L5), T-44 (`directional_omega_rank`), T-46 (`rank_EE_le`), T-47 (Q20, `Y_error_bound`), T-48 (`exists_good_direction`) und T-50 (DIM3).

**hergeleitet (Prosa)** — Ergebnis von Frage 1: Echt gebraucht wird 2 ≠ 0 nur in L-a/L-b (Stelle A) und in L-d (Stelle B). Alle anderen Vorkommen hängen davon ab.

## 2. Ersatz in Charakteristik 2

### 2.1 Stelle B (L4 ⇒ Q19): ersetzt, charakteristikfrei

**übernommen (Quelle)** — Bericht 14 nennt ohne Charakteristikannahme: `rank_directional_H_eq` (T-43) mit `b_E + r_E = rk F_λ|_H`, die Paarschranke `rk F_λ|_H ≤ ε + σ` (`pair_rank_bound`, Paket 13), `ε ≤ g + 2d` (`moving_direction_bound`), (12) `ν + σ ≤ g + 2d` (`nu_add_sigma_le`, `paket-14/SlopeTwentyOne.lean:555`). Dazu kommt `W_λ ⊆ S ∩ U` für jede Richtung (`directional_second_mem`, Paket 13). Siehe `bericht-14.md:83, 102, 118, 120`.

**hergeleitet (Prosa)** — Daraus folgt Q19 ohne L4:

  b_E + R ≤ ε + σ ≤ (g + 2d) + (g + 2d − ν) = 2g + 4d − ν.

Die Halbierung in L4 (σ ≤ ε − ν) wird also nicht gebraucht. Die schwächere Aussage W_λ ⊆ S ∩ U statt W_λ ⊆ E_λ ∩ U reicht, weil (12) den Y-Anteil von im u_λ und W_λ gemeinsam im Raum X_λ der Dimension ≤ g + 2d zählt. In Lean ersetzt man T-45 durch diese vier Sätze; `quadratic_master` (T-51) braucht nur die Ungleichung `hbudget`, nicht ihren Beweis. Die Lean-Sätze habe ich nicht selbst geprüft; das ist **offen**.

### 2.2 Stelle A (Q17/Q18): nicht ersetzt, Verlust δ_T

**hergeleitet (Prosa)** — *Dreieckszeuge, charakteristikfrei.* Für x = (x₀₀,x₀₁,x₀₂,x₁₁,x₁₂,x₂₂) ∈ K₂(E) sei T_x die obere Dreiecksmatrix, j = T_x a ∈ J³₀ und G(x) = (T_x + T_xᵀ)a ∈ J³₀. Weiter sei fᵢ = (u₁((T_x)_{i1}) + u₂((T_x)_{i2}))|_Ω. Auf E gilt π(a_l t)|_Ω = u_l(t)|_Ω − b_l t (ψ = 0 und (14)). Einsetzen ergibt auf Ω

  u_B(j) = Σᵢ aᵢfᵢ − bᵀ(T_x + T_xᵀ)a = Σᵢ aᵢfᵢ − Θ(G(x)).   (8)

Das ist die Kopplung (8) von `chatgpt-restprofile-9-11.md` §2.1. Sie gilt in jeder Charakteristik; nachgerechnet in §5. Der Zeuge x ↦ (f₀, f₁, f₂, u_B(j)|_Y) hat Werte in (EE|_Ω)³ × u_B(J³₀)|_Y. Liegt x im Kern, dann liegt u_B(j) in U ⊆ K′, und mit (8) folgt Θ(G(x)) ∈ K′ ∩ Z = 0, also G(x) = 0 (Θ ist auf J³₀ injektiv). Mit δ_T := dim ker(Zeuge) gilt charakteristikfrei

  dim K₂(E) ≤ q_Y + 3·dim EE + δ_T.   (Q18′)

**übernommen (Quelle)** — Für 2 ≠ 0 ist δ_T = 0 (Q17 mit der symmetrischen Fassung).

**hergeleitet (Prosa)** — *Gestalt des Kerns bei 2 = 0.* Aus G(x) = 0 folgt zeilenweise x₀₁ = a₂y und x₀₂ = a₁y mit y := x₁₂; die Zeile 0 ist dann von selbst erfüllt. Weil x₀₁, x₀₂ ∈ E, liegt y in T_E := {y ∈ E : a₁y, a₂y ∈ E} ⊆ T. Die quadratische Relation wird zu x₀₀ + a₁²x₁₁ + a₂²x₂₂ + a₁a₂y = 0. Der Kern besteht also aus einem Koszul-Anteil y ∈ T_E und einem Diagonalanteil.

**hergeleitet (Prosa)** — *Befund zur Vorlage.* `chatgpt-restprofile-9-11.md` §0 (4) sagt: „δ_T ≤ dim D_H …, da der Restkern des Dreieckszeugen aus reinen Diagonalrelationen besteht“. Das stimmt, wenn T_E = 0 ist, zum Beispiel bei s = 0 wie in §2.1 der Vorlage. Allgemein kommt der Anteil y ∈ T_E hinzu. Ob die Vorlage δ_T in `chatgpt-restprofile-15-16.md` (nicht gelesen) anders definiert, ist **offen**.

**hergeleitet (Prosa)** — *Warum der Diagonalanteil in Charakteristik 2 unsichtbar bleibt.* Für eine Diagonalrelation e₀ + a₁²e₁ + a₂²e₂ = 0 mit eᵢ ∈ E gibt ψ angewandt auf (e₀, a₁e₁, a₂e₂) mit (14) die Gleichung

  a₁u₁(e₁) + a₂u₂(e₂) + u₁(a₁e₁) + u₂(a₂e₂) − 2(c₁a₁e₁ + c₂a₂e₂) = 0 auf Ω.

Für 2 ≠ 0 trägt der c-Term die Injektivität. Für 2 = 0 fällt er weg, und es bleibt eine reine Fehleridentität. Der Diagonalkern (n_ω^[2] auf Ω, `chatgpt-restprofile-9-11.md` §2.1, `chatgpt-e11-deltaA-eins-gram.md` §6.2) schränkt nur die punktweise Richtung ein. Bei n = 3 gibt er dim ≤ 1, allgemein nur eine Schranke der Größe N − 2 (Räume von N×3-Matrizen mit vollem Rang). Das ist zu schwach für das lineare Budget. Die Gram-Form (`chatgpt-e11-deltaA-eins-gram.md` §3) braucht kleines Δ_A; Δ_A ist keine Profilgröße des LP. Ich setze die Werkzeuge deshalb anders ein, nämlich für eine Schranke über die Koszul-Zerlegung.

**hergeleitet (Prosa)** — *Schranke für δ_T (Charakteristik 2).*

  δ_T ≤ h* + v + B + min(B, t_E),  t_E = dim T_E ≤ t.   (D)

Beweis. Sei x im Kern. Dann ist j(x) = (x₀₀, a₁x₁₁ + a₂y, a₂x₂₂) ∈ J³₀.
1. Modulo Δ(H³) kostet das höchstens dim J³₀ − dim Δ(H³) = ρ_J − (3n − s) = h*.
2. Liegt j = Δ(f,g,k) mit (f,g,k) ∈ H³, so ist k modulo W eindeutig, weil ker Δ|_{H³} = {(a₂w, a₁w, w) : w ∈ W} (bei 2 = 0). Die Abbildung x ↦ [k] ∈ H/W kostet höchstens v.
3. Ist k ∈ W, so verschiebt man nach k = 0 und erhält f′ = a₁x₁₁ + a₂y ∈ H und g′ = a₂x₂₂ ∈ H. Nach (14) und wegen f₁ = f₂ = 0 auf Ω gilt ψ(f′) = −(c₁x₁₁ + c₂y) und ψ(g′) = −c₂x₂₂.
4. Die Abbildung (h₁,h₂) ↦ c₁h₁ + c₂h₂ ist auf H² injektiv, auch modulo K′. Ihr Urbild von ψ(H) hat daher Dimension ≤ B; das ist der Raum Λ aus `finrank_Lam_le`, Bericht 14.
5. Variante 1: (x₁₁, y) und (0, x₂₂) liegen beide in Λ, zusammen ≤ 2B.
6. Variante 2: Man betrachtet ψ(f′) + ψ(g′) = −(c₁x₁₁ + c₂(y + x₂₂)) ∈ ψ(H); das kostet ≤ B. Im Kern davon gilt x₁₁ = 0 und x₂₂ = y ∈ T_E, das kostet ≤ t_E.
7. x₀₀ = a₁f′ + a₂g′ ist durch den Rest bestimmt. □

**hergeleitet (Prosa)** — *Korrigierte Hauptungleichung, Charakteristik 2.* Aus 6N ≤ dim HP₂ + dim K₂(E) mit Q12, (Q18′), Q20, `dim EE ≤ 2R` und Q19 (§2.1) folgt 5n ≤ 5v + 12g + 24d + h* − 2ν + δ_T. Mit DIM1 und DIM3 ergibt sich

  6m + 9v + 5g + 48e + 17h* + 4ν ≤ 25x + 2δ_T.   (Q21₂)

Bei δ_T = 0 ist das Q21. Der genaue Verlust gegenüber 606/125 ist also der Korrekturterm 2δ_T, beschränkt durch (D).

### 2.3 Neues Lemma R43 (charakteristikfrei)

**hergeleitet (Prosa)** — Ich übertrage §4.3 von Paket 14 (`s_le_t_of_bE_eq`: Aus R = ν = 0 und B = 2t folgt s ≤ t) in eine lineare, robuste Fassung:

  s ≤ t + 3κ + 4ν,  κ := dim(ψ(H) + C_T) − 2t ≤ min(B, B + dim EE − 2t).   (R43)

Beweis. Für x ∈ T gilt c_i x = u_i(x)|_Ω − ψ(a_i x) nach (14). Also ist C_T ⊆ ψ(H) + EE|_Ω, und dim C_T = 2t (c-Paar injektiv). Daraus folgen die Schranken für κ. Für h ∈ V₀ fordere:

| Bedingung | Inhalt | Kosten |
| --- | --- | --- |
| C1, C2, C3 | ψ(h), ψ(a₁h), ψ(a₂h) ∈ C_T | je ≤ κ |
| C4, C5 | u₁(h)|_Y = u₂(h)|_Y = 0 | je ≤ ν (gute Richtung: rk(u_i|_Y auf H) ≤ ν) |
| C6, C7 | Schreibe ψ(h) = c₁x + c₂y mit eindeutigen x, y ∈ T. Fordere u₁(y)|_Y = 0 und u₂(x)|_Y = 0. | je ≤ ν |

Sei h ∈ V₀* (alle Bedingungen) und ψ(a₁h) = c₁x′ + c₂y′.
1. (14) bei h gibt c₁(x′ − a₁x + h) + c₂(y′ − a₁y) = u₁(h)|_Ω = u₁(h) ∈ K′ (C4). Beide Klammern liegen in H. Nach `c_comb_Kprime` (Koszul-Tripel, Z ∩ K′ = 0) folgt y′ = a₁y.
2. Weil y′ ∈ T ⊆ E, ist ψ(a₁y) = 0. Nach (14) ist dann c₁y = u₁(y)|_Ω = u₁(y) ∈ K′ (C6), also y = 0.
3. Ebenso über a₂ mit C3, C5, C7: x″ = a₂x, also c₂x = u₂(x) ∈ K′ und x = 0.
4. Damit ist ψ(h) = 0, also h ∈ V₀ ∩ E = T, und s − 3κ − 4ν ≤ dim V₀* ≤ t. □

**hergeleitet (Prosa)** — R43 enthält §4.3 als Spezialfall: Bei R = ν = 0 ist EE = 0, und bei B = 2t ist κ = 0. Charakteristik und Division kommen nicht vor. Es werden nur (14), die c-Paar-Injektivität modulo K′ und die gute Richtung benutzt, wie in Paket 14.

## 3. Steigung: LP über die Profilgrößen

**hergeleitet (Prosa)** — Skript `char2_lp.py` mit Rohausgabe `char2_lp.out.txt` (Python 3.13.18, `python3 -I -B`). Das Skript rechnet exakt mit `fractions.Fraction`, Simplex mit Bland-Regel. Normierung m = 1, minimiert wird x. Jede Lösung wird durch ein duales Zertifikat exakt nachgeprüft (Primalwert gleich Dualwert, Kombination der Zeilen komponentenweise ≤ Ziel). Die Grundbedingungen sind DIM1, DIM2, n = s + v, Nichtnegativität und die Paket-14-Kette:
- s ≤ t + B
- 2t ≤ B + EE, 2t ≤ B + 2ν, 2t ≤ B + 2R
- EE ≤ d, EE ≤ 2R
- B + R ≤ ε + σ, ε ≤ g + 2d, ν + σ ≤ g + 2d, ν ≤ ε
- t ≤ s, t ≤ n − B, B ≤ n

| Fall | Bedingungen | x*/m | Steigung |
| --- | --- | --- | --- |
| S0 | 2 ≠ 0: Kette + Q21 (δ = 0) | 6/25 | 606/125 = 4,848 |
| S1 | jeder Körper: nur die Kette | 6/31 | 150/31 = 4,8387097 |
| S2 | 2 = 0: Kette + (Q18′) mit (D) | 6/31 | 150/31 |
| S3 | 2 = 0: Kette + (Q18′) mit δ_T ≤ h* + v + B (nur wenn T_E-Anteil null) | 6/29 | 702/145 = 4,8413793 |
| S4 | jeder Körper: Kette + R43 | 18/83 | **402/83 = 4,8433735** |
| S5 | 2 = 0: Kette + R43 + (Q18′) mit (D) | 18/83 | 402/83 |
| S6 | 2 ≠ 0: Kette + R43 + Q21 | 6/25 | 606/125 |
| S7 | 2 = 0: Kette + R43 + δ_T ≤ h* + v + B | 18/83 | 402/83 |

**hergeleitet (Prosa)** — S0 und S1 reproduzieren 606/125 und 150/31; das ist die Kontrolle des Modells. Ergebnis: Über jedem Körper gilt, falls R43 trägt,

  402m ≤ 83·R(⟨3,2,m⟩),  denn x ≥ 18m/83 und 5r = 24m + x.

**hergeleitet (Prosa)** — Scharfe Profile (Ecken, je m):
- **S1/S2:** (v,g,d,e,h*) = (0,0,3/31,0,0), x = 6/31, s = n = 18/31, B = 12/31, t = 6/31, ε = σ = 6/31, R = ν = EE = 0, bei S2 δ_T = 18/31. Hier ist E = T und B = 2t; genau diese Ecke ist der Fall von §4.3, nur ohne die nichtlineare Folgerung.
- **S4/S5:** (v,g,d,e,h*) = (0,0,9/83,0,0), x = 18/83, s = n = 48/83, B = 36/83, t = 12/83, ε = σ = 18/83, R = ν = EE = 0. Das duale Zertifikat benutzt R43a mit Gewicht 5/83 sowie s ≤ t + B (60/83), B + R ≤ ε + σ, ε ≤ g + 2d, ν + σ ≤ g + 2d (je 40/83), t ≤ n − B (35/83), EE ≤ 2R (15/83), DIM1 (35/83), DIM2 (6/83). Die Kette ist also an der Ecke voll ausgeschöpft, und R43 ist mit κ = B − 2t gleich.
- **S0/S6:** (0,0,3/25,0,0), x = 6/25, s = n = 72/125, B = 21/50, R = 3/50, EE = 3/25.

**hergeleitet (Prosa)** — Lesart: Ab einer Verlustschranke δ_T ≤ κ′·x an der Extremecke v = g = e = h* = 0 hilft (Q21₂) gegenüber 150/31 nur bei κ′ < 3. Die Schranke (D) gibt dort genau B + t = 3x, den Grenzfall. Deshalb ist S2 = S1. Erst wenn man den T_E-Anteil loswird, kommt (Q21₂) auf 702/145 (S3); das ist aber schwächer als R43 allein.

**offen** — Bedingte Verbesserungen als eigene Ergebnisse:
- (i) Unter der Zusatzannahme „T_E-Anteil des Dreieckskerns null“, etwa bei s = 0, und ohne R43 gilt 702/145.
- (ii) Mit R43 und einer Verlustschranke δ_T ≤ h* + v + B + B/2 oder besser wäre Q21₂ wieder bindend. Das habe ich nicht weiter verfolgt.
- (iii) Eine schärfere R43-Konstante, etwa 2κ statt 3κ, würde die Steigung weiter heben; nicht untersucht.

## 4. Was bei R43 und (D) eine Gegenlesung braucht

**offen** —
1. (14) in der Form ψ(a_i h) = a_iψ(h) + u_i(h)|_Ω − c_i h für h ∈ H; nachgerechnet in §5, nicht im Rahmen geprüft.
2. Die Eindeutigkeit und Linearität von h ↦ (x(h), y(h)) auf C1. Die Kostenrechnung von C6 und C7 als Kerne von Kompositionen mit Rang ≤ ν.
3. Dass `c_comb_Kprime` auf (x′ − a₁x + h, y′ − a₁y) anwendbar ist: Beide liegen in H, weil T ⊆ W.
4. Für (D) die Beschreibung von ker Δ|_{H³} bei 2 = 0 und die Kodimension h* = ρ_J − (3n − s) von Δ(H³) in J³₀ (`chatgpt-restprofile-9-11.md` (1)).
5. Ob alle Ungleichungen im LP im selben bewegten Rahmen mit derselben guten Richtung gelten. Paket 14 benutzt eine Richtung; R43 braucht nur die Ranggleichungen rk(u_i|_Y auf H) ≤ ν.
6. Eine numerische Gegenprobe von R43 an echten Verfahren (bewegter Rahmen über GF(2^k)(z)) fehlt.

## 5. Kontrolle über GF(2^k)

**hergeleitet (Prosa)** — Skript `gf2k_check.py` mit Rohausgabe `gf2k_check.out.txt`, Zufallsdaten mit festem Startwert. Es prüft punktweise an einer Ω-Stelle:
- (14);
- die Dreieckskopplung (8) mit π(a_l t) = u_l(t) − b_l t;
- die Gestalt von ker G bei 2 = 0 (x₀₁ = a₂x₁₂, x₀₂ = a₁x₁₂, Zeile 0 automatisch) und die vereinfachte quadratische Form;
- dass die Lösungsmenge von Σaᵢ²eᵢ = Σbᵢ²eᵢ = 0 genau F·n^[2] ist (vollständige Aufzählung über GF(4), GF(16));
- das Verschwinden des c-Terms in Charakteristik 2.

Die Prüfung läuft über GF(2²), GF(2⁴) und GF(2⁸); GF(7) dient zum Vergleich. Alle Zähler sind 0. Über GF(7) erfüllt die Charakteristik-2-Gestalt G = 0 nicht (1989 von 2000 Versuchen G ≠ 0). Das zeigt, dass der Kern dort wirklich anders aussieht.

**offen** — Diese Prüfungen sind punktweise Identitäten. Sie prüfen nicht die Unterraumargumente (D) und R43; dafür bräuchte man ein echtes Verfahren mit positiven Defekten im bewegten Rahmen.

```text
GF(2^2) lift(14) bad: 0 | triangle(8) bad: 0 | diag psi bad: 0 | kerG char2 bad: 0 | diag n^[2] bad: 0
GF(2^4) lift(14) bad: 0 | triangle(8) bad: 0 | diag psi bad: 0 | kerG char2 bad: 0 | diag n^[2] bad: 0
GF(2^8) lift(14) bad: 0 | triangle(8) bad: 0 | diag psi bad: 0 | kerG char2 bad: 0 | diag n^[2] bad: 0
GF(7) lift(14) bad: 0 | triangle(8) bad: 0 | diag psi bad: 0
GF(7): char-2 kernel shape gives G != 0 in 1989 of 2000 trials
```

Rohausgabe des LP (Auszug; vollständig in `char2_lp.out.txt`):

```text
== S1  any char: Paket-14 chain only
   x*/m = 6/31   slope = 150/31 = 4.8387097
== S2  char 2: chain + Q18 with delta<=min(h+v+2B,h+v+B+t)
   x*/m = 6/31   slope = 150/31 = 4.8387097
== S3  char 2: chain + Q18 with delta<=h+v+B (t-part assumed 0)
   x*/m = 6/29   slope = 702/145 = 4.8413793
== S4  any char: chain + R43
   x*/m = 18/83   slope = 402/83 = 4.8433735
   vertex (per m): {'d': Fraction(9, 83), 's': Fraction(48, 83), 'n': Fraction(48, 83), 'x': Fraction(18, 83), 'B': Fraction(36, 83), 'eps': Fraction(18, 83), 'sig': Fraction(18, 83), 't': Fraction(12, 83)}
== S6  2!=0: chain + R43 + Q21
   x*/m = 6/25   slope = 606/125 = 4.8480000
```

## Bilanz

| Schritt mit 2 ≠ 0 | ersetzt? | wodurch / Verlust |
| --- | --- | --- |
| L4 ⇒ Q19 (P4, P5; Lean L-d, L-e) | ja, charakteristikfrei | (12) `nu_add_sigma_le`, Paarschranke, L3b (Paket 13/14) |
| Q17/Q18 (P2, P3; Lean L-a bis L-c, L-f, L-g) | nein | Verlust 2δ_T in Q21, mit δ_T ≤ h* + v + B + min(B, t) (D) |
| T-51 bis T-55 (L-h bis L-k) | durchgereicht | entfallen, sobald die beiden oberen Stellen ersetzt sind |
| Q22/Q23 (P7) | nicht untersucht | Q14 nicht gelesen |

- **hergeleitet (Prosa)** — Erreichte Steigung über jedem Körper: **402/83 ≈ 4,84337**, unter der Bedingung, dass das neue Lemma R43 trägt. Ohne R43 bleibt es bei 150/31; (Q21₂) mit (D) ist genau an der 150/31-Ecke scharf. Bedingt (T_E-Anteil null, ohne R43): 702/145.
- **hergeleitet (Prosa)** — Befund zur Vorlage: „Restkern des Dreieckszeugen rein diagonal“ (`chatgpt-restprofile-9-11.md` §0 (4)) trägt nur bei T_E = 0; allgemein kommt ein Koszul-Anteil aus T_E dazu.
- **offen** — Gegenlesung braucht: R43 (§2.3) vollständig, die Schranke (D) (§2.2), die Zuordnung der Paket-14-Sätze zu den LP-Zeilen und die LP-Modellierung (`char2_lp.py`, Funktionen `free_chain`, `r43`, `quadratic`). Gegenlesung durch ein Nicht-Claude-Modell, wie in `begleitchat-einstieg.md` §3. Danach wäre R43 ein kleiner Lean-Baustein neben `s_le_t_of_bE_eq` (Paket 14).

**übernommen (Quelle)** — Verbrauch: eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, Rechenläufe unter einer Sekunde.
