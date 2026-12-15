Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „n4“, Etappe 4: Zweig m ≥ 10, Lemma 1, Ausschluss von δ = 0 und δ = 1, Endsatz

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-lean-n4-etappe4.md`. Die mathematische Vorlage ist `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md`, im Folgenden „die Prosa“, §§1–5. Daneben liegt die Gegenlesung `erkundung/n2n/gegenlesung-n4-alle-m.md`, im Folgenden „die Gegenlesung“.

**Lesestand.** `main` auf Commit `3d71c1b`, darauf habe ich aufgesetzt. Gelesen habe ich:
- `CLAUDE.md` und den Auftrag;
- `bericht-etappe-1.md` §1.4 und §§2–3, `bericht-etappe-2.md` §§1–8, `bericht-etappe-3.md` ganz;
- die Lean-Dateien `N4Quotient.lean`, `N4Coupling.lean` und `N4Defect.lean` ganz, von `N4Basis.lean` die Abschnitte zu `starMap` und `exists_completion`, von `N4Pencil.lean` die Aussagen;
- aus dem Rechteckpaket `RectEnd.lean` als Vorlage für den Endschritt;
- die Prosa ganz und die Gegenlesung ganz.

`versuche/` habe ich per Stichwortsuche („4,2,m“, „Bildgerade“, „Richtungsvariation“, „Moonshot“) durchgesehen. Die Treffer gehören zu früheren Stufen und betreffen keine Lean-Arbeit zum Zweig m ≥ 10. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Alle Punkte des Auftrags sind formalisiert, ohne `sorry` und nur mit Standardaxiomen. Die Abbruchregel greift nicht: Einen Fehler in der Prosa habe ich nicht gefunden.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `N4Relation.lean` | 529 | abstrakt: Lemma 1, (SSk) mit (S_t) und (1), die Schranke für eine Richtung, (Line), (Inv), Ausschluss von δ = 1 |
| `N4Large.lean` | 256 | ⟨4,2,m⟩: Schranke für jede Richtung, Ausschluss von δ = 0 über die Richtungsvariation, Ausschluss von δ = 1, s ≥ 2 für m ≥ 10, Endsatz |

Die Bauliste `erkundung/n2n/lean/paket-n4-module.txt` hat zwei neue Zeilen. Der Workflow bleibt unverändert. Die Etappe kam auf 785 Zeilen, geschätzt hatte ich in §1.4 von Etappe 1 700 bis 1 000.

Der Endsatz:

```lean
theorem n4_rank_ge (K : Type u) [Field K] (m : ℕ) (hm : 10 ≤ m) :
    6 * m + 2 ≤ tensorRank K 4 2 m

theorem n4_bound_algorithm (alg : BilinearAlgorithm K 4 2 m r) (hm : 10 ≤ m) :
    6 * m + 2 ≤ r

theorem n4_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 10 ≤ m) :
    (4 + 2) * m + (4 - 3) + 1 ≤ tensorRank K 4 2 m
```

`tensorRank` ist `YangBounds.tensorRank` aus `lean/YangBounds/Basic.lean`, dasselbe Objekt wie in `yang_theorem_two`. `n4_yang_plus_one` schreibt die Schranke in der Form (n + 2)m + (n − 3) + 1 mit n = 4. Der Satz gilt für jeden Körper K.

Der Kern des Widerspruchs ist:

```lean
theorem n4_no_decomposition [Infinite K] (alg : BilinearAlgorithm K 4 2 m r) (h1 : SN1 alg)
    (hr : r ≤ 6 * m + 1) (hm : 10 ≤ m)
    (hP5 : 2 ≤ finrank K (commonKer alg) → 5 ≤ finrank K (Ustar alg h1)) : False
```

Er setzt (P5) als Voraussetzung. Am generischen Punkt liefert `n4_P5` aus Etappe 2 diese Voraussetzung, und `removeZeroAlpha` entfernt die Terme mit α_t = 0, wie im Rechteckpaket.

## 1. Bezeichnungen

Wie in Etappe 3. Für eine Familie f₁, f₂, f₃ : U → Q (Lean: `f 0`, `f 1`, `f 2`) ist:
- I = im f₁, N = ker f₁, ρ = dim I, k = dim U, j = dim N;
- f̄_i die Abbildung f_i modulo I (`quotF f (i − 2)`);
- M = ker f̄₂ ∩ ker f̄₃ (`mSpace f`), t = `tRank f` = k − dim M, q = `qRank f`;
- S = f₂(N) + f₃(N) ⊆ I (neu: `sSpace f`), δ = dim S = `sCore f`;
- l = rk L, h = rk H, wie in den Etappen 2 und 3;
- G₁, G₂, G₃ : D → U mit (C) f_i G_j = f_j G_i, U_* = ∑_j G_j(D), p_* = dim U_*.

Für ⟨4,2,m⟩ ist f_j = `fX alg (w j)` und G_j = `Gmap alg h1 (w j)` für eine Ergänzung (x₀, w₁, w₂, w₃). U_* ist `Ustar alg h1`; `iSup_range_Gmap_completion` aus Etappe 2 gibt U_* = ∑_j G_{w_j}(D) für jede Ergänzung.

## 2. Lemma 1, (SSk) und (SSj) (Prosa §2)

| Lean | Aussage | Prosa |
|---|---|---|
| `range_G_zero_le_mSpace` | G₁(D) ⊆ M aus (C) | §2, Beweis von Lemma 1: „g₁ = 0“ |
| `coupling_bound` | p_* + 2q ≤ 3t + k | Lemma 1, erste Ungleichung |
| `coupling_bound_star` | p_* + 2ρ + 2δ ≤ t + k + 6 und ρ + δ + t ≤ q + 3, wenn h ≤ l + 3 | Lemma 1, zweite Ungleichung, und (Qlo) |
| `rank_G_zero_bound` | rk G₁ + p_* + 2ρ ≤ 2k + 6, wenn h ≤ l + 3 | §3, zweiter Schritt, (Var) für eine Richtung |

**Beweis von Lemma 1 ohne V = U/M.** Die Prosa geht in den Quotienten V = U/M und betrachtet dort 𝓡 = {(v, w) ∈ V² : c₃v = c₂w}. Lean bleibt in U:
1. R = {(v, w) ∈ U² : f̄₃v = f̄₂w} ist der Kern von (v, w) ↦ f̄₃v − f̄₂w. Das Bild dieser Abbildung ist im f̄₂ + im f̄₃, also gilt dim R + q = 2k.
2. P₁ und P₂ seien die beiden Koordinatenprojektionen von R. R enthält 0 × M und M × 0. Daraus folgen dim P₁ + dim M ≤ dim R, dim P₂ + dim M ≤ dim R und M ⊆ P₁ ∩ P₂.
3. Die Dimensionsformel für P₁ + P₂ gibt dim(P₁ + P₂) + 3 dim M ≤ 2 dim R.
4. Es gilt G₁(D) ⊆ M ⊆ P₁, und für y ∈ D liegt (G₂y, G₃y) in R. Also ist U_* ⊆ P₁ + P₂.

Zusammen ergibt das p_* ≤ 2(2k − q) − 3(k − t) = k + 3t − 2q. Das ist die Ungleichung der Prosa, ohne Subtraktion in ℕ geschrieben. Wie in der Prosa wird weder U_* = U noch eine Schranke für ein einzelnes G_i(D) benutzt.

**(SSk) und (SSj)** stehen nicht als eigene Sätze da. `coupling_bound_star` ist (SSk) mit offenem p_*. Mit p_* ≥ 5 und k = ρ + j ist das (SSj); die beiden Zweige setzen das jeweils in `omega` ein.

## 3. Zweig δ = 0 (Prosa §3)

| Lean | Aussage | Prosa |
|---|---|---|
| `tail_ne_zero_of_rank_pos` | aus rk F_x > 0 folgt x ∉ K x₀ | — |
| `n4_h_le_l_add_three_U` | h ≤ l + 3 auf U für jede Ergänzung | (1), über die Invarianz aus Etappe 2 |
| `n4_rank_Gmap_le` | rk G_x + dim U_* + 2 rk F_x ≤ 2 dim U + 6 für jedes x ∉ K x₀ | §3, zweiter Schritt |
| `exists_smul_rank_ge` | über unendlichem K gibt es c ≠ 0 mit rk(T + cS) ≥ rk T | §3, dritter Schritt |
| `n4_delta_zero_false` | δ = 0 und dim U_* ≥ 5 widersprechen sich | Satz 3.1 |

**Beweisgang**, wie in der Prosa:
1. Aus δ = 0 folgt dim N_U ≤ 2δ = 0 (`n4_count`), also k = ρ.
2. `n4_rank_Gmap_le` ergänzt x mit `exists_completion` aus Etappe 2 zu einer Basis (x₀, x, …) und wendet `rank_G_zero_bound` auf diese Ergänzung an. h ≤ l + 3 gilt in jeder Ergänzung. Für jede Richtung x mit rk F_x ≥ ρ folgt rk G_x + 5 + 2ρ ≤ 2ρ + 6, also rk G_x ≤ 1. Das ist (Var).
3. Die drei Richtungen sind x₁′ = w₁, x₂′ = w₁ + c₂w₂ und x₃′ = w₁ + c₃w₃ mit c₂, c₃ ≠ 0 und rk F_{x_i′} ≥ ρ. Solche c_i gibt es nach `finite_finrank_range_lt` aus Etappe 3: Der Rang von F_{w₁} + cF_{w_j} fällt nur für endlich viele c.
4. Wegen G_{w_j} = c_j⁻¹(G_{x_j′} − G_{w₁}) liegt U_* = ∑_j G_{w_j}(D) in G_{x₁′}(D) + G_{x₂′}(D) + G_{x₃′}(D). Diese Summe hat Dimension ≤ 3, im Widerspruch zu (P5).

## 4. Zweig δ = 1 (Prosa §4)

| Lean | Aussage | Prosa |
|---|---|---|
| `sSpace`, `sSpace_eq` | S = f₂(N) + f₃(N) | T = im B₂ + im B₃ |
| `comap_le_mSpace_of_sCore_eq_one` | δ = 1 ⟹ f₁⁻¹(S) ⊆ M, für jedes j | Lemma 2 (Line) |
| `finrank_ker_le_sSpace` | verschwindet a f₂ + b f₃ mit (a, b) ≠ 0 auf N, so ist dim N ≤ dim S | „(B₂, B₃) : N_U → T² injektiv“ |
| `mkQ_comb` | (a f₂ + b f₃) mod I = a f̄₂ + b f̄₃ | — |
| `map_mSpace_le` | aus M = f₁⁻¹(S), dim N ≥ 2, (a, b) ≠ 0 und k ≤ rk(a f̄₂ + b f̄₃) + dim M folgt (a f₂ + b f₃)(M) ⊆ f₁(M) | §4.3, (Inv) |
| `delta_one_false` | δ = 1, maximales rk f₁, gemeinsamer Kern 0, h ≤ l + 3, (C): dann dim U_* ≤ 3, also kein p_* ≥ 5 | §4 |
| `n4_delta_one_false` | dasselbe für ⟨4,2,m⟩ | §4 |

**Übersetzung der Blöcke.** Wie in Etappe 3 werden keine Komplemente gewählt:
- T ⊆ P entspricht S ⊆ I;
- K_C = ker C₂ ∩ ker C₃ entspricht f₁(M) ⊆ I, denn M = N_U ⊕ K_C wird zu N ⊆ M, dim M = j + dim f₁(M);
- (Line) T ⊆ K_C wird zu f₁⁻¹(S) ⊆ M, und K_C = T wird zu M = f₁⁻¹(S);
- A_i(T) ⊆ T zusammen mit f_i(M) ⊆ f₁(T) wird zu f_i(M) ⊆ f₁(M).

**Beweisgang von `delta_one_false`:**
1. **(Line).** Ist f₂(N) = 0, so ist S = f₃(N). Für f₁p = f₃n gibt C₃B₃ = 0 f₃p ∈ I, und (MPmix) mit p₂ = 0, p₃ = p gibt f₂p ∈ I. Der Fall f₃(N) = 0 ist symmetrisch. Sind beide ≠ 0, so ist jedes gleich S, weil dim S = 1 ist, und C_iB_i = 0 gibt beide Bedingungen.
2. **Zählung, (Sat).** dim f₁⁻¹(S) = j + 1 ≤ dim M, also t ≤ ρ − 1. Mit `coupling_bound_star`, p_* ≥ 5 und j ≤ 2δ = 2 (`finrank_ker_le` aus Etappe 2 mit gemeinsamem Kern 0) folgen j = 2, dim M = 3 und M = f₁⁻¹(S). Außerdem gilt q + 3 ≥ 2ρ.
3. **Ein f̄_i hat vollen Restrang.** Es gilt rk f̄_i + dim M ≤ k, weil M ⊆ ker f̄_i. Zusammen mit q ≤ rk f̄₂ + rk f̄₃ und Lemma 1 erreicht eines der beiden die Schranke k − dim M = ρ − 1.
4. **Basiswechsel.** Ist es f̄₂, so wähle c ≠ 0 mit rk(f̄₂ + c f̄₃) ≥ rk f̄₂ (`exists_smul_rank_ge`). Dann haben g₁ = f₂ und g₂ = f₂ + c f₃ beide Restrang k − dim M. Ist es f̄₃, so nimm g₁ = f₃ und g₂ = c f₂ + f₃.
5. **(Inv)** für g = a f₂ + b f₃ (`map_mSpace_le`):
   - Aus dem Restrang folgt ker ḡ = M.
   - g(N) ⊆ S, und g(N) ≠ 0: Sonst wäre eines der f_i auf N injektiv mit Bild in S, also 2 = dim N ≤ dim S = 1. Also ist g(N) = S.
   - Für x ∈ M = f₁⁻¹(S) ist f₁x = g n mit n ∈ N. C_gB_g = 0 gibt g x = f₁p′, und C_gA_gB_g = 0 gibt g p′ ∈ I, also p′ ∈ ker ḡ = M.
   - Damit ist g(M) ⊆ f₁(M).
6. Weil f₂ und f₃ Kombinationen von g₁ und g₂ sind, gilt f_i(M) ⊆ f₁(M) für i = 2, 3.
7. **U_* ⊆ M.** G₁(D) ⊆ M. Für i = 2, 3 gilt f₁G_i y = f_iG₁ y ∈ f₁(M), also G_i y ∈ M + N = M. Damit ist dim U_* ≤ 3, im Widerspruch zu p_* ≥ 5.

## 5. Zusammenbau und Endsatz (Prosa §§1, 5)

| Lean | Aussage | Prosa |
|---|---|---|
| `n4_no_decomposition` | m ≥ 10, r ≤ 6m + 1 und (P5) führen zum Widerspruch | §5 |
| `n4_bound_of_alpha_ne_zero` | ohne Nullformen α_t: Länge ≥ 6m + 2 für m ≥ 10 | §5 |
| `n4_bound_algorithm` | jede Zerlegung: Länge ≥ 6m + 2 für m ≥ 10 | §5 |
| `n4_rank_ge`, `n4_yang_plus_one` | 6m + 2 ≤ R_K(⟨4,2,m⟩) für m ≥ 10 | §5, Kasten |

**Beweisgang von `n4_no_decomposition`:**
1. `exists_maxRank_completion` gibt eine Ergänzung mit maximalem rk F_{w₁}.
2. `n4_delta_le_one` (Etappe 3) gibt δ ≤ 1.
3. Aus `n4_count` (Etappe 2), also 3ρ + 2δ ≤ l + 6, l ≤ m + 1 und m ≤ s + ρ + 2δ, folgt mit δ ≤ 1 und m ≥ 10 die Ungleichung s ≥ 2. Das ist §1, letzter Absatz.
4. (P5) gibt dim U_* ≥ 5.
5. δ = 0 widerlegt `n4_delta_zero_false`, δ = 1 widerlegt `n4_delta_one_false`.

## 6. Abweichungen von der Prosa

1. **Lemma 1 im Raum U² statt im Quotienten V = U/M** (Abschnitt 2). Die Zählung ist dieselbe, nur um dim M verschoben. Die Aussage steht als p_* + 2q ≤ 3t + k in ℕ.
2. **Die Schranke für eine Richtung braucht weder δ_x = 0 noch Maximalrang** (`n4_rank_Gmap_le`). Sie gilt für jedes x ∉ K x₀, und rk F_x geht nur als untere Schranke ein. Das bestätigt die Bemerkungen 2 und 3 in Abschnitt 10 der Gegenlesung. Die Prosa verlangt für die neue Richtung δ = 0 und Maximalrang.
3. **Die drei Richtungen ohne Minoren und ohne Basisnachweis.** Die Prosa wählt drei maximalrangige Richtungen, die mit x₀ eine Basis bilden, über ein Produkt aus einem ρ-Minor und Linearformen. Lean nimmt w₁, w₁ + c₂w₂ und w₁ + c₃w₃ und meidet die endlich vielen schlechten c über `finite_finrank_range_lt`. Dass diese Richtungen mit x₀ eine Basis bilden, zeigt Lean nicht. Es braucht nur U_* ⊆ ∑ G_{x_i′}(D), und das folgt aus der Linearität von G_x in x.
4. **`n4_delta_zero_false` ohne Maximalität von x₁.** Der Satz gilt für jede Ergänzung mit δ = 0, denn k = ρ folgt aus dim N_U ≤ 2δ (`n4_count`) für jede Ergänzung. Maximalität braucht der Zusammenbau nur für δ ≤ 1.
5. **Basiswechsel als Wahl zweier Kombinationen.** Die Prosa ersetzt x₃ durch x₂ + λx₃ und schreibt danach dieselben Buchstaben. Lean behält die Familie und arbeitet mit g₁, g₂ (Abschnitt 4, Schritt 4). Die Bedingung „rk(C₂ + λC₃) = ρ − 1“ steht als k ≤ rk ḡ + dim M. Für λ fordert Lean nur rk(f̄₂ + λf̄₃) ≥ rk f̄₂, mit λ außerhalb einer endlichen Menge und λ ≠ 0.
6. **„B_i surjektiv auf T“ ohne den Isomorphismus N_U ≅ T².** Lean zeigt g(N) = S für jede Kombination (a, b) ≠ 0 mit dem Argument von `finrank_ker_le_sSpace` (Abschnitt 4, Schritt 5). Die Prosa schließt über die Bijektion N_U → T².
7. **(Sat) nur so weit, wie es gebraucht wird.** Lean leitet j = 2, dim M = 3 und M = f₁⁻¹(S) ab. q = 2ρ − 3 steckt in der Zählung von Schritt 3 und steht nicht als eigener Satz. l = 3ρ − 3 und h = 3ρ leitet Lean nicht ab; benutzt werden sie auch in der Prosa nicht (Gegenlesung, Abschnitt 10, Punkt 5).
8. **t ≤ ρ aus §2 wird nicht gebraucht**, wie die Gegenlesung feststellt (Abschnitt 10, Punkt 4).
9. **Ohne Yangs Satz 2.** Die Prosa schließt „Yangs Satz 2 liefert 6m + 1, deren Gleichheitsfall ist ausgeschlossen“. Lean schließt jede Länge r ≤ 6m + 1 aus, denn alle Eingänge gelten bei r ≤ 6m + 1 (wie schon in den Etappen 2 und 3). Yangs Satz 2 kommt in den Beweisen dieser Etappe nicht vor.
10. **Generischer Punkt statt K(z)**, wie in allen Etappen. Der ganze Widerspruch läuft an `genAlgR alg` über `GField K 3`. Das ist der Plan aus Etappe 2, Abschnitt 5, Punkt 3.

## 7. Lesung der Prosa an den formalisierten Stellen

Ich habe §§1–5 der Prosa Schritt für Schritt mit den Lean-Beweisen verglichen. Einen Fehler habe ich nicht gefunden. Im Einzelnen:
- **§1, Kerngröße.** s ≥ (2m − 11)/3 ≥ 3 stimmt. Lean braucht nur s ≥ 2.
- **Lemma 1.** Die Dimension 2t − q von 𝓡 und die Schranke 2(2t − q) für die Summe der Projektionen stimmen. Lean rechnet dieselbe Zählung in U².
- **§3.** Die Richtungsvariation trägt. Mitgeschleppt wird nur x₀, wie die Gegenlesung sagt. In Lean kommen t_x und M_x gar nicht vor; die Schranke für rk G_x ist die einzige Größe, die von der Richtung abhängt.
- **§4.1, Lemma 2.** Die Fallunterscheidung stimmt. (MPmix) wird nur gebraucht, wenn ein S_i null ist.
- **§4.2.** Die Zählung j = 2, t = ρ − 1, K_C = T stimmt.
- **§4.3.** Die Reihenfolge ist wesentlich, und Lean hält sie ein: Erst wird der Restrang beider Kombinationen hergestellt, erst dann folgt (Inv) aus C_gA_gB_g = 0.
- **§5.** Der Schluss stimmt. Die Kontrollrechnung zum Profil (5, 11, 14, 1, 7) habe ich nicht formalisiert; sie ist kein Teil der Herleitung.

Die Lean-Fassung ersetzt keine Gegenlesung im Sinn des Protokolls. Sie zeigt aber, dass die Schlüsse der Prosa aus den Eingängen der Etappen 1 bis 3 folgen, mit den Abweichungen aus Abschnitt 6.

## 8. Workflow, Bauliste und Bau

**Bauliste.** `N4Relation` und `N4Large` stehen in dieser Reihenfolge nach `N4Defect`. `N4Relation` importiert `N4Defect`, `N4Large` importiert `N4Relation` und `N4Coupling`. Jede neue Datei beginnt mit der Zeile `module`, dahinter steht der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“. Keine bestehende Datei ist geändert.

**Workflow.** Unverändert. Die Pfade `paket-n4/**` und `paket-n4-module.txt` lösen ihn schon aus.

**Lokaler Ablauf.** Lean `v4.36.0` kam aus den GitHub-Releases, der Mathlib-Cache über `lake exe cache get`. Die Schritte des Workflows habe ich mit `.github/scripts/erkundung_pakete.py` und der neuen Liste nachgespielt:
- `stage` hat alle 18 Dateien kopiert;
- `lake build` der 18 Module endete mit Exit 0;
- die beiden neuen Dateien erzeugen keine Warnung;
- `sorry-check` meldet `SORRY-COUNT|0`;
- `gen-axioms` und `axiom-report` melden `AXIOM-SUMMARY|theorems=488|nonstandard=0`, Hilfssätze eingeschlossen.

Danach habe ich die Kopien unter `lean/YangBounds/` wieder entfernt; `git status` zeigt unter `lean/` nichts. In Actions läuft das Paket mit dem Pull Request.

**Axiome.** `#print axioms` am Ende der beiden neuen Dateien, lokal:

| Satz | Axiome |
|---|---|
| `YangBounds.N4.range_G_zero_le_mSpace` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.coupling_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.coupling_bound_star` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.rank_G_zero_bound` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.sSpace_eq` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.comap_le_mSpace_of_sCore_eq_one` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.mkQ_comb` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.finrank_ker_le_sSpace` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.sum_three_smul` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.map_mSpace_le` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.delta_one_false` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.exists_smul_rank_ge` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.tail_ne_zero_of_rank_pos` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_h_le_l_add_three_U` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_rank_Gmap_le` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_delta_zero_false` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_delta_one_false` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_no_decomposition` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_bound_of_alpha_ne_zero` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_bound_algorithm` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_rank_ge` | `propext`, `Classical.choice`, `Quot.sound` |
| `YangBounds.N4.n4_yang_plus_one` | `propext`, `Classical.choice`, `Quot.sound` |

Das Paket benutzt weder `sorryAx` noch eigene Axiome oder `native_decide`.

## 9. Offene Punkte

- **Nicht geschafft, nicht im Paket:** nichts aus diesem Auftrag.
- **Prüfung.** Prüfen müsste man vor allem, ob die Aussagen die Prosa-Objekte richtig wiedergeben:
  - die basisfreie Übersetzung der Blöcke (Abschnitt 4), besonders K_C ↦ f₁(M) und A_i(T) ⊆ T ↦ f_i(M) ⊆ f₁(M);
  - die Ersetzung des Basiswechsels durch zwei Kombinationen (Abweichung 5);
  - die Aussage von `n4_rank_ge` gegen `yang_theorem_two`.

  Die Beweise hat Lean geprüft.
- **Abhängigkeit.** Der Endsatz stützt sich auf alle Etappen davor, besonders auf (P_s) und (I1) aus Etappe 1. Die Gegenlesung, Abschnitt 8, zeigt, dass (P5) scharf gebraucht wird. Ein Fehler in einer Definition von Etappe 1 oder 2 würde sich bis hierher durchziehen. Die Endaussage selbst spricht aber nur über `BilinearAlgorithm` und `tensorRank` aus `lean/YangBounds/Basic.lean`, nicht über Definitionen des Pakets.
- **Für Etappe 5 und 6.** Für den Endschluss aller m ≥ 6 (Etappe 6) muss Etappe 5 die Fälle m = 6 bis 9 liefern. Nach Abschnitt 7 der Gegenlesung reichen die Sätze dieser Etappe schon weiter: `n4_delta_zero_false` und `n4_delta_one_false` brauchen nur s ≥ 2. Etappe 5 kann sie für jedes Profil mit s ≥ 2 benutzen und muss nur die Restprofile mit s ≤ 1 behandeln.

## Verbrauch

| Posten | Wert |
|---|---|
| Subagenten | 0 |
| Fremdmodell-Anfragen | 0 |
| längster Rechenblock | Download des Mathlib-Caches, wenige Minuten |
| Paketbau | Abhängigkeiten etwa 80 Sekunden, je neue Datei unter 5 Sekunden |
