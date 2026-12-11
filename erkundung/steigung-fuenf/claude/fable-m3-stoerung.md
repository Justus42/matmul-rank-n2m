> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 22:47
> - Batch: Auftrag claude:msgbatch_018koQEa7hhCkL8aoRT5gAJJ, abgegeben 11.12.2026, 22:30, fertig 11.12.2026, 22:45
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 77.180 · Ausgabe 86.777 (davon Denken 79.837)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,04 US-$ (Eingabe 77.180 × 4 $/M, Ausgabe inkl. Denken 86.777 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Antwort: M3, erster Schritt — Operatoren und Lift-Büschel bei Δ_A > 0

Gelesen: `CLAUDE.md` und die beigefügten Dateien. Nichts ausgeführt, nichts aus dem Projektgedächtnis eingeblendet. Δ steht für Δ_A.

**Ergebnis vorweg: Quantifizierter Verlust, mit einem Störsatz auf Operatorebene als Vorstufe.**
- Die Operatoridentitäten sind stabiler als erwartet: (M1) und (M7) gelten auf ganz E² exakt für jedes Δ, (M2) gilt modulo eines festen Raums der Dimension ≤ Δ.
- Der exakte Split wird für etwas anderes gebraucht: für die Invarianz von V² und dafür, dass die Ω-Vektoren z_ω in V liegen.
- Dort entsteht der Verlust. Meine Buchführung gibt a·Δ = γ + ρ_C + ρ_q + 2ε₁ ≤ 3Δ, im günstigsten Fall a = 1.
- b bleibt offen, schon bei Δ = 0. Damit ist a + b < 2,1 mit diesem Schritt nicht in Reichweite.

## 0. Aufbau für beliebiges Δ

**übernommen (Quelle)** — Begleitdatei §2: P = LR über K^N, N = r + ℓ = 6m + Δ, Π = I − RL idempotent vom Rang Δ (mit P = I identifiziert). Normalisierung wie MI §1: A_t = (a_t, b_t), B_t = (p_t; q_t), g(a_t) = 1, auf Y b_s = β_s a_s.

**hergeleitet (Prosa)** — Ich spalte jeden Ω-Term mit zwei endlichen Etiketten β_1 ≠ β_2 auf:

- x_1 = (β_2 a − b)/(β_2 − β_1), x_2 = (b − β_1 a)/(β_2 − β_1), also A_ω = x_1·(1, β_1) + x_2·(1, β_2), mit g(x_i) ≠ 0.
- Alle N Stücke j haben dann dieselbe Gestalt: Spalte c_j = (x_j⊗q_j, x_j⊗p_j) in E², Funktional d_j(v, w) = ⟨C_j, β_j v + w⟩.
- L hat die Spalten c_j, R die Zeilen d_j. Es gilt LR = I auf E², RL = I − Π, LΠ = 0, ΠR = 0.
- β = diag(β_j), Φ_f = diag(f(x_j)/g(x_j)), also Φ_g = I.
- **𝒦 := L β R** und **𝒜_f := L Φ_f R** auf E².

Die Indizes Y und Ω bezeichnen die Teile von L und R. Weiter: V = Annihilator der C_ω, U_Y = Spann der Y-Spalten c_s in E², V⁺ = Spann der a_s⊗q_s (s ∈ Y).

## 1. Wo MI §1 den exakten Split braucht

**hergeleitet (Prosa)**

| Schritt in MI §1 | benutzt | bei Δ > 0 |
|---|---|---|
| dim V = 3m − ℓ, \|Y\| = 2·dim V | r = 6m − ℓ, C_ω unabhängig | dim V = 3m − ℓ + ρ_C, \|Y\| = 2(3m − ℓ) + Δ |
| z_s, w_s ∈ V | Π_{ΩY} = 0 | falsch; es gilt nur V² ⊆ U_Y |
| c_s Basis von V² | Unabhängigkeit und Spann = V² | δ_Y Relationen, U_Y/V² hat Dimension γ |
| d_s(c_s′) = δ | Π_{YY} = 0 | R_Y L_Y = I − Π_{YY} |
| K c_s = β_s c_s definiert K auf V² | Basis | durch 𝒦 = LβR ersetzt, siehe (E1) |
| z_ω, l_ω, n_ω ∈ V | Außerdiagonale von B_ω C_u A_ω − δ·I₂ gleich 0 | drei ℓ×ℓ-Blöcke von Π, darunter ϵ |
| [b_ω⊗q_ω] Basis von E/V | ρ_C = 0, Gram-Matrix = I | E/V hat Dimension ℓ − ρ_C |
| π_g(V) = W | q_s, p_s ∈ π_g V | Defekt ρ_q ≤ ρ_C (siehe §3) |

Die Defektgrößen:
- ρ_C = ℓ − dim span{C_ω},
- δ_Y = Zahl der Relationen unter den Y-Spalten in E²,
- γ = dim U_Y/V²,
- ϵ = (q_ω C_u a_ω)_{u,ω}, der (2,1)-Eintrag von B_ω C_u A_ω, mit ε₁ = rk ϵ,
- ρ_q = m − dim span{q_s : s ∈ Y}.

## 2. Störsatz auf Operatorebene

**hergeleitet (Prosa)** — Für jedes Δ und jede zulässige Ω-Aufspaltung gilt:

- **(D) Dilatation.** Schreibe Π = R′L′ mit L′R′ = I_Δ. Dann sind (L; L′) und (R, R′) zueinander invers auf E² ⊕ K^Δ.
  - Dort kommutieren die Fortsetzungen von 𝒦 und 𝒜_f exakt und sind gemeinsam diagonal.
  - 𝒦 und 𝒜_f sind ihre Kompressionen auf E². Der Defekt ist ein Geisterraum der Dimension genau Δ ohne W-Anteil.
- **(E1) Begleitform exakt.** Aus R(v, 0) = β·R(0, v) folgt 𝒦(0, v) = L R(v, 0) = (v, 0). Also 𝒦 = [[T, I], [−N, 0]] mit T, N auf ganz E. Das ist (M1) ohne Störung.
- **(E2) Kontraktion exakt.** Aus π_g L Φ_f = π_f L folgt (π_g⊕π_g)𝒜_f = π_f⊕π_f, und 𝒜_g = I.
- **(E3) Kommutatoren.**
  - [𝒦, 𝒜_f] = L(Φ_f Π β − β Π Φ_f)R und [𝒜_h, 𝒜_f] = L(Φ_f Π Φ_h − Φ_h Π Φ_f)R, jeweils Rang ≤ 2Δ.
  - Nach Kontraktion mit π_g fällt wegen π_g L Φ_f Π = π_f L Π = 0 je ein Summand weg.
- **(M2) mit Störung.** Sei Σ_W := (π_g⊕π_g) L β (im Π) ⊆ W², dim Σ_W ≤ Δ, unabhängig von f. Mit 𝓑 = (π_g, π_g T, −π_g N):
  - 𝓑 A_f v − (π_f v, π_f T v, −π_f N v) liegt in 0 × Σ_W,
  - 𝓑 B_f v liegt in 0 × Σ_W.
- **(E4) (M7) exakt.** (π_g⊕π_g)[𝒜_h, 𝒜_f] = 0, also π_h A_f = π_f A_h auf ganz E.
  - Für M^E_f e_ω := (A_f − f(a_ω)) z_ω folgt π_g M^E_f = 0 und π_h M^E_f = π_f M^E_h.
  - Damit gilt (M8) weiter: das Bild von 𝒮 liegt in Γ²H_∞⊗W, auch in Charakteristik 2.
- **Kanonischer Teil.** Die Ω-Aufspaltung ändert 𝒦 nur um Terme (τ_ω b_ω − ν_ω a_ω)⊗B_ω·⟨C_ω, v⟩. Diese verschwinden auf V.
  - T und N sind also auf V kanonisch, mit 𝒦(V²) ⊆ U_Y.
  - Das beantwortet Frage 2 zur Hälfte: T, N sind Operatoren V → E modulo des Störraums Σ = U_Y/V² mit dim Σ = γ ≤ Δ − 2ρ_C. Die Konstante ist 1.
- **(M4) mit Störung.** T z_ω = l_ω − [LβΠ e^a_ω]_1 und N z_ω = n_ω + [LβΠ e^a_ω]_2, mit e^a_ω = Summe der beiden Stücke von ω.
  - Daraus: 𝓑 M^E_f e_ω ≡ (0, f(c_ω)·u_ω) modulo 0 × (Σ_W + Σ_W^f).
  - Dabei ist Σ_W^f = (π_g⊕π_g) L Φ_f β (im Π), also Störrang ≤ 2Δ je f.

**Rang der Störung, zusammengefasst:**

| Identität | Störrang |
|---|---|
| Dilatation | genau Δ |
| (M1) auf E² | 0 |
| (M7) | 0 |
| (M2) | ≤ Δ |
| (M4) | ≤ 2Δ |
| rohe Kommutatoren | ≤ 2Δ |
| Invarianz von V² | γ |

## 3. Defektzerlegung

**hergeleitet (Prosa)**

- **V² ⊆ U_Y.** Für (v, w) ∈ V² ist R_Ω(v, w) = 0, also (v, w) = L_Y R_Y(v, w).
- **(Z) Δ = 2ρ_C + δ_Y + γ.** Das folgt aus dim V² = 2(3m − ℓ + ρ_C) und dim U_Y = 6m − 2ℓ + Δ − δ_Y. Insbesondere ist 2ρ_C ≤ Δ.
- **ε₁ ≤ Δ.** ϵ ist bis aufs Vorzeichen ein Block von Π.
  - Es gilt (z_ω, 0) = L_Y ξ_ω + Σ_u ϵ_{uω}·(b_u⊗q_u, b_u⊗p_u) mit ξ_ω = R_Y(z_ω, 0).
  - Die Summe Σ_ω v_ω z_ω liegt genau dann in V, wenn ϵv = 0 ist.
  - Unter der inneren Scherung ist ϵ die Konik-Quadrik y·(B_ω C_u A_ω)·w_y.
- **ρ_q ≤ ρ_C.** Sei q_s·w = 0 für alle s ∈ Y. Die duale Form von LR = I, angewandt auf (g⊗w, 0), gibt die Relation Σ_u (q_u w)·C_u = 0. Die Zuordnung w ↦ (q_u w)_u ist injektiv.
- **dim V⁺ ≤ 3m − ℓ + Δ − δ_Y − ρ_C.** V⁺ ist die erste Komponente von U_Y, und deren Kern enthält 0 ⊕ V.

## 4. Was HP bei Δ > 0 beiträgt

**hergeleitet (Prosa); der Abgleich der Bezeichnungen ist vermutet, nicht geprüft** (RP und EV liegen mir nicht vor).

- **Der Störraum als Paarraum.** Der Linkskern von R hat Dimension Δ und besteht aus den Zeilen von L′. Er ist
  {(μ, ν) : μ und ν Relationen unter allen C_t, mit ν_s = β_s μ_s auf Y}.
  - Das ist der volle Paarraum von HP, mit w_Y = b₀ f_Y.
  - 𝒟_S ist der Teil mit f ∈ S. Daraus folgt D_S ≤ Δ.
  - Die drei LP-Punkte verletzen das nicht: 12 ≤ 12, 108 ≤ 124 und 42 ≤ 48.
- **U von HP.** U = K′ ∩ F^Ω ist der Raum der Relationen unter den C_ω, also u_HP = ρ_C.
  - Dann wird (Z) zu Δ − 2u = ℓ₀ ≥ 0.
  - Das passt zu ST §4: Δ = g + u + d_Ω + q und ℓ₀ = g + d_Ω + q − u, also γ + δ_Y = ℓ₀.
- **Folge.** Der Hasse-Graph w + S = G(f) ersetzt T und N nicht. Das ist nach (E1) auch nicht nötig.
  - Er ist eine Bindung im Geisterraum: die zweite Komponente eines Paars ist modulo S durch die erste bestimmt.
  - Nutzbar wäre das, wenn es die wirksamen Störränge unter Δ drückt.
  - Kandidat ist die dritte Momentabbildung (μ, ν) ↦ Σ_j π_j β_j² C_j. Durch sie faktorisiert L′βR, und damit Σ_W.

**offen** — Ob HG oder die Zeile D̃ ≤ D_S − j_* den Rang dieser Abbildung oder ε₁ beschränkt.

## 5. Das Büschel und (M6) bei Δ > 0

**hergeleitet (Prosa)**

- **Zerlegung.** M^E_f = M⁺_f + Err_f.
  - M⁺_f e_ω = Σ_{s∈Y} (f(a_s) − f(a_ω))·β_s·⟨C_s, z_ω⟩·a_s⊗q_s liegt in V⁺ und hängt nicht von der Ω-Aufspaltung ab.
  - Err_f e_ω = Σ_u ϵ_{uω}·(b^f_u − f(a_ω) b_u)⊗q_u, mit b^f_u = Σ_i β_i·(f(x_i)/g(x_i))·x_i. Der Rang ist ≤ 2ε₁.
  - Bei Δ = 0 ist M^E = M⁺ = M aus MI.
- **Zielraum.** Das Bild von M^E(t) liegt in (V⁺ + im Err(t)) ∩ ker π_g. Mit π_g V⁺ = span{q_s} hat dieser Raum Dimension
  ≤ 2m − ℓ + (Δ − δ_Y − ρ_C + ρ_q + 2ε₁).
- **η_Δ.** Das sei die Kodimension des 𝓑-Urbilds von 0 × (U′ + Σ_W + Σ_W^f) in diesem Raum. Bei Δ = 0 ist das η.
- **(M6)_Δ:** Für h = ℓ − rk M^E(t) gilt

  **h ≥ 2(ℓ − m) + η_Δ − X, mit X = γ + ρ_C + ρ_q + 2ε₁ ≤ Δ − δ_Y + 2ε₁ ≤ 3Δ.**

Also a = X/Δ. Im schlechtesten Fall ist a = 3, bei ϵ = 0 ist a ≤ 1.

**offen**
- Ist der Term 2ε₁ echt oder ein Artefakt der Wahl z_ω = a_ω⊗q_ω? Er entsteht aus dem Kommutator von ϵ mit diag f(a_ω). Ein Ersatzvektor in V ist nicht mehr rein, und dann fehlt der Abzug f(a_ω).
- Injektivität von 𝒮 und damit „alle Minimalindizes ≥ 2“. Der Beweis in MI braucht (M4) und die θ-Basis. Beides ist jetzt um O(Δ) gestört, also sind O(Δ) kurze Blöcke möglich. Nicht ausgerechnet.

## 6. Die Konstante b und der Verlust

**hergeleitet (Prosa)**

- **b ist nicht aus Δ = 0 übertragbar.** Ein Verfahren mit Δ > 0 ist keine Rangstörung eines Verfahrens mit Δ = 0. Die Störungstheorie für Büschel aus ST greift daher erst, wenn ein Kernsatz für die Dilatation selbst vorliegt.
- **Die eine offene Aussage (KL_Δ):** h ≤ η_Δ + b·Δ. Schon der Fall Δ = 0 (h ≤ η) ist offen.
- **Folgerung.** (M6)_Δ und (KL_Δ) geben ℓ ≤ m + (X + bΔ)/2.
- **Der Geisterraum kostet eine Einheit.**
  - Im besten Fall (ϵ = 0, ρ_C = δ_Y = 0) ist X = Δ.
  - Gibt es ein Verfahren mit r = 5m, Δ > 0 und diesen Nullen, so hat es h ≥ η_Δ + Δ. Dort ist b ≥ 1 erzwungen.
  - HK entspricht dann b = 1, nicht b = 0. Nur die Summe a + b zählt.
- **Schwellen nach ST §4:**

| Ziel | nötig |
|---|---|
| Steigung 5 | a + b ≤ 2 |
| über 4,9 | a + b < 2,1 |
| über 354/73 | a + b < 83/36 ≈ 2,306 |
| über 63/13 | a + b < 7/3 |

- **Verlust beziffert.** Mit a = 3 gibt selbst b = 0 nur c = 3/2 und die Steigung 53/11 ≈ 4,818, mit b = 1 nur 101/21 ≈ 4,810. Beides liegt unter 63/13.
- Der Verlust besteht aus dem Term 2ε₁ (bis 2Δ) und daraus, dass für b kein Ansatz existiert.
- Nach der Abbruchregel höre ich hier auf.

**Billige Messungen für Claude Code** (vor jedem weiteren Prosaschritt):
1. Gibt es im Bestand HK-Verfahren mit r = 5m und Δ > 0?
2. Wenn ja: ρ_C, δ_Y, γ, ε₁, ρ_q, die Zerlegung (Z) und h für M^E ausgeben. Liegt h bei η_Δ + Δ?
3. D_S ≤ Δ und u_HP = ρ_C an denselben Daten prüfen.
4. Ist ε₁ > 0 bei kurzen Verfahren mit Δ > 0? Wenn immer ε₁ = 0, ist a = 1 das richtige Ziel.

Nachzurechnen wären vor allem (E4), die Schranke ρ_q ≤ ρ_C und die Zählung von dim V⁺.

**Schlusszeile:** a = (γ + ρ_C + ρ_q + 2ε₁)/Δ ≤ 3, bei ϵ = 0 gleich 1; b offen und in scharfen Fällen ≥ 1; a + b < 2,1 ist mit diesem Schritt nicht in Reichweite — dafür müsste der 2ε₁-Term fallen und (KL_Δ) mit b < 1,1 hergeleitet werden.
