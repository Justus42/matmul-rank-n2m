Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Lean-Paket 23: quadratische Rückkehr und RET0

**übernommen (Quelle)** — Grundlagen:
- Auftrag: `erkundung/steigung-150-31/auftrag-lean-paket-23-rueckkehr.md`. Dazu die Nachricht von Justus in dieser Sitzung: Ziel 0 zuerst, bei Lücke aufhören; lokaler Bau genügt; keine Subagenten, keine Fremdmodelle.
- Zweig: `claude/festive-euler-4yh45i` von `main` (`90a5747319e1e86828f1b17e02066253742b8f9e`).
- Gelesen:
  - `CLAUDE.md`, `versuche/README.md` und die Liste unter `versuche/`. Keine Datei dort behandelt die quadratische Rückkehr, (15) bis (19) oder RET0 in Lean.
  - RET = `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` §1.1, §1.3, §2.1 bis §2.3, §3.1 bis §3.3;
  - `paket-22/bericht-22.md`, `paket-22/SlopeQuotientKappa.lean`, aus `paket-21/SlopeConstantInputs.lean` die Abschnitte `E0` und `Lifts`, `paket-20/SlopeSixtyThreeCharTwo.lean`, aus `paket-20/SlopeSixtyThree.lean` den Kopf von `weighted_Z63`;
  - unter `lean/YangBounds/`: `SlopeDimensions.lean` (Definitionen von `n`, `s`, `v`), `SlopeQuadratic.lean` (`qY`, `GoodDirection`), dazu die Definitionen von `V0`, `f0N`, `J30`, `brentU`, `brentQ`, `diagEval`, `DE`, `c_mul_eq_zero`.
- Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, die Übergaben. Mir wurde nichts eingeblendet, was offenzulegen wäre.

## Ergebnis

**hergeleitet (Prosa)** — Ziel 0 schließt. Die Abbruchregel kam nicht zur Anwendung:
- `v M` ist in Lean genau die Größe v = n − s der Prosa (siehe „Ziel 0“ unten).
- `qY M` ist in Lean genau der Rang von u_B|_Y auf J³₀, wie RET §1.1 q_Y definiert.
- Beide Kosten sind in Lean bewiesen, sogar für jeden Unterraum P ⊆ W statt nur für die Räume aus §3.1.

**hergeleitet (Prosa)** — Die Ziele 1 bis 3 sind ebenfalls umgesetzt:
- Die Datei baut lokal ohne `sorry`, ohne Fehler und ohne Warnung.
- Alle Sätze hängen nur von `propext`, `Classical.choice` und `Quot.sound` ab.
- RET0 steht als `ret0` mit `v M` und `qY M` aus dem Zertifikat. Annahmen sind nur `Moves alg M` und 2 = 0.
- Ein Bau in GitHub Actions hat nicht stattgefunden, siehe „Offen“.

## Dateien

**übernommen (Quelle)** — Pfade relativ zu `erkundung/steigung-150-31/lean/paket-23/`.

| Datei | Modul beim Bau | Zeilen | Inhalt |
|---|---|---|---|
| `SlopeQuadraticReturn.lean` | `YangBounds.SlopeQuadraticReturn` | 488 | Ziele 0 bis 3 |
| `bericht-23.md` | — | | dieser Bericht |

**übernommen (Quelle)** — Einziger Import: `YangBounds.SlopeQuotientKappa` (öffentlich), die Datei aus Paket 22. Für den Bau muss sie wie in Paket 22 nach `lean/YangBounds/` kopiert werden. Dazu kommen `paket-21/SlopeConstantInputs.lean`, `paket-20/SlopeSixtyThree.lean` und `paket-20/SlopeSixtyThreeCharTwo.lean`.

**übernommen (Quelle)** — Benutzt werden, alle öffentlich:
- aus Paket 22: `alphaE`, `Mw`, `wD0`, `wD0_apply`, `Mw_le_Q0V`, `a_sq_mul_mem_J`, `exists_inputs`, `H2_of_moves`;
- aus Paket 21: `E0`, `E0V`, `D0`, `mem_D0`, `Q0V`, `mem_E0V_of_mem_E0`, `w_formula`, `D_mul_w_omega`, `input_of_mem_E0V`, `D_ne_zero`, `b_mul_D`, `D0_Y_eqs`, `Q_apply_raw`, `scaled_of_moves`, `mem_Y_of_not_mem_Om`, `c_eq_zero_of_mem_Y`;
- aus Paket 20: `jDiag`, `DEprime`, `mem_DEprime`, `DEprime_le_DE`, `brentU_jDiag_eq_zero`;
- aus `lean/YangBounds/`:
  - `v`, `n`, `s` (`SlopeDimensions.lean`);
  - `qY`, `a_mul_H_mem_J`, `HE`, `psi`, `uOnH` (`SlopeQuadratic.lean`);
  - `V0` (`FamDefs.lean`), `famV0_V0_le_f0N` (`FamV0.lean`), `f0N` (`S8KppAnwendung.lean`);
  - `J30`, `mem_J30`, `onSet`, `Yset`, `Om` (`K327Defs.lean`);
  - `brentU`, `brentQ` (`SlopeBrentFixed.lean`);
  - `diagEval`, `diagEval_apply`, `DE`, `mem_DE` (`SlopeSixteenCharTwoClose.lean`);
  - `c_mul_eq_zero` (`SlopeTwentyOne.lean`);
  - `aVec`, `bVec`, `cVec` (`S4BedingterAusschluss.lean`);
  - `YangN3Teil3.finrank_map_add_finrank_inf_ker`, `YangN3Teil3.finrank_map_mkQ_add` (`YangN3Teil3.lean`).

**hergeleitet (Prosa)** — Private Hilfssätze aus früheren Paketen brauchte ich nicht. Es wurde nichts kopiert, und kein privater Satz müsste öffentlich werden.

## Ziel 0: Abstimmung mit dem Zertifikat

**übernommen (Quelle)** — Die Lean-Definitionen, wörtlich:
- `SlopeDimensions.lean`: `n M = finrank (f0N M)`, `s M = finrank (V0 M)`, `v M = n M − s M`, alle in ℤ.
- `FamDefs.lean`: `V0 = f0N ⊓ (f0N).comap (a₁·) ⊓ (f0N).comap (a₂·)`, also W = {h ∈ H : a₁h, a₂h ∈ H}.
- `S8KppAnwendung.lean`: `f0N = J ⊓ J.comap (a₁·) ⊓ J.comap (a₂·)`, also H = {h ∈ J : a₁h, a₂h ∈ J}.
- `SlopeQuadratic.lean`: `qY M = finrank (range ((onSet (Yset M)).comp (brentU M)))` mit `brentU M : J30 M →ₗ V`.

**hergeleitet (Prosa)** — Abgleich mit RET §1.1:
- H, W, n, s und v = n − s stimmen mit RET §1.1 überein. `v M` ist also genau v.
- q_Y ist in RET §1.1 „der Rang von u_B|_Y auf J³₀“. Das ist genau `qY M`.
- Die Größen der Prosa sind damit nicht größer als die Lean-Größen. Es gibt keine Lücke.

**hergeleitet (Prosa)** — Die beiden Kosten in Lean:
- `cost_v` (Zeile 95): Für P ⊆ W ist dim P ≤ dim {x ∈ P : a₁x ∈ W} + `v M`. Beweis: x ↦ [a₁x] ∈ H/W hat auf P den Kern {x ∈ P : a₁x ∈ W}, und dim(H/W) = n − s. Für x ∈ W liegt a₁x in H.
- `cost_qY` (Zeile 158): Für P ⊆ W ist dim P ≤ dim {x ∈ P : u_B(j(F(x)))|_Y = 0} + `qY M`. Beweis: Die Abbildung `retY` faktorisiert über `retJ : W → J³₀` und u_B|_Y. Ihr Bild liegt also im Bild von u_B|_Y.
- Die natürliche Fassung von `cost_v` ist `cost_v_nat` (Zeile 80) mit dim H − dim W in ℕ.

## Sätze mit Datei und Zeile

**übernommen (Quelle)** — Namensraum `YangBounds.Slope.Brent`, Datei `SlopeQuadraticReturn.lean`. Der feste Index aus RET §3.1 ist i = 1, a = a₁, c = c₁.

| Ziel | Satz oder Definition | Zeile | Inhalt |
|---|---|---:|---|
| — | `E0V_le_H`, `V0_le_H`, `E0V_le_Q0V` | 45, 49, 51 | E₀ ⊆ H, W ⊆ H, E₀ ⊆ 𝒬₀ |
| — | `alphaE_add` | 58 | α + dim(E₀ ∩ W) = N₀ |
| 3 | `alphaE_le_v` | 64 | α ≤ v (für Paket E) |
| 0 | `retW` | 75 | {x ∈ P : a₁x ∈ W} |
| 0 | `cost_v_nat`, `cost_v` | 80, 95 | Kosten der Bedingung a₁x ∈ W höchstens v |
| 0 | `jRet`, `jRet_mem_J30` | 104, 106 | j(F(x)) = (a₁²x, a₁x, 0) ∈ J³₀ für x ∈ W (2 = 0) |
| 0 | `retJ`, `retY`, `retY_apply` | 122, 135, 138 | x ↦ j(F(x)) und x ↦ u_B(j(F(x)))\|_Y, linear auf W |
| 0 | `retKer`, `mem_retKer`, `retKer_le` | 142, 145, 153 | {x ∈ P : u_B(j(F(x)))\|_Y = 0} |
| 0 | `cost_qY` | 158 | Kosten der Y-Bedingung höchstens q_Y |
| 1 | `diagEvalE0`, `diagEvalE0_apply` | 177, 182 | (fᵢ) ↦ Σ aᵢ²fᵢ auf E₀³ |
| 1 | `Q0V_le_range_diagEvalE0` | 186 | 𝒬₀ liegt im Bild |
| 1 | `D0toE0` | 197 | 𝒟₀ → E₀³, die Komponenten |
| 1 | `ret15` | 203 | RET (15): dim 𝒬₀ + k ≤ 3N₀ |
| 1 | `ret16` | 227 | RET (16): dim(𝒬₀ ∩ H) + r_w ≤ dim 𝒬₀ + r_H (2 = 0) |
| 1 | `E0V_le_Q0V_inf_H` | 240 | E₀ ⊆ 𝒬₀ ∩ H |
| 1 | `Fret`, `Mret` | 243, 246 | Fᵢ und Mᵢ aus RET §3.1 |
| 1 | `ret17_rank` | 254 | dim Fᵢ + N₀ ≤ dim Mᵢ + dim(𝒬₀ ∩ H) |
| 0, 1 | `Fret_cost` | 275 | dim(E₀ ∩ W) ≤ dim Fᵢ + v |
| 1 | `ret17` | 280 | RET (17): k − N₀ − α − v + r_w − r_H ≤ dim Mᵢ (in ℤ, 2 = 0) |
| 2 | `w_omega`, `w_Y` | 293, 325 | RET (3) auf 𝒟₀: w(f) = Σ bⱼ²fⱼ auf Ω, w(f) = 0 auf Y (2 = 0) |
| 2 | `retTriple`, `jDiag_retTriple` | 334, 336 | F(f) = (a₁²f, f, 0) und j(F(f)) |
| 2 | `ret_mem_D0` | 343 | F(f) ∈ 𝒟₀ (2 = 0) |
| 2 | `w_ret` | 374 | w(F(f)) = c₁²f (2 = 0) |
| 2 | `c_sq_mul_eq_zero` | 391 | c₁² ist auf H injektiv |
| 2 | `Mret0`, `Mret0_cost` | 403, 406 | Mᵢ⁰ und dim Mᵢ ≤ dim Mᵢ⁰ + q_Y |
| 2 | `ret18` | 411 | RET (18): dim Mᵢ⁰ ≤ r_w (2 = 0) |
| 3 | `ret19` | 441 | RET (19): k ≤ N₀ + α + v + q_Y + r_H (2 = 0) |
| 3 | `ret0` | 451 | RET0: k ≤ N₀ + 3α + v + q_Y (2 = 0) |
| 3 | `ret0_v` | 458 | k ≤ N₀ + 4v + q_Y (2 = 0) |

**übernommen (Quelle)** — Bezeichnungen: k = dim 𝒟₀ = `finrank (D0 M)`, N₀ = `finrank (E0V M)`, α = `alphaE M`, r_w = `finrank (Mw M)`, r_H = `finrank (Mw M ⊓ f0N M)`, 𝒬₀ = `Q0V M`.

## Die genaue Aussage von RET0 in Lean

**übernommen (Quelle)** — Ausgabe von `#check @ret0`:

```
@ret0 : ∀ {k : Type u_1} [inst : Field k] {m r : ℕ} {alg : YangBounds.BilinearAlgorithm k 3 2 m r}
  {M : YangBounds.BilinearAlgorithm (RatFunc k) 3 2 m r},
  YangBounds.Slope.Moves alg M →
    2 = 0 →
      ↑(Module.finrank (RatFunc k) ↥(D0 M)) ≤
        ↑(Module.finrank (RatFunc k) ↥(E0V M)) + 3 * ↑(alphaE M) + YangBounds.Slope.v M + ↑(qY M)
```

**übernommen (Quelle)** — Ausgabe von `#check @ret0_v`, die Form mit α ≤ v:

```
@ret0_v : ∀ {k : Type u_1} [inst : Field k] {m r : ℕ} {alg : YangBounds.BilinearAlgorithm k 3 2 m r}
  {M : YangBounds.BilinearAlgorithm (RatFunc k) 3 2 m r},
  YangBounds.Slope.Moves alg M →
    2 = 0 →
      ↑(Module.finrank (RatFunc k) ↥(D0 M)) ≤
        ↑(Module.finrank (RatFunc k) ↥(E0V M)) + 4 * YangBounds.Slope.v M + ↑(qY M)
```

**hergeleitet (Prosa)** — Die Ungleichung steht in ℤ, wie die RET-v-Annahme von `weighted_Z63_two`. `v M` und `qY M` sind dieselben Ausdrücke wie dort. Paket E kann `ret0` ohne Umbau einsetzen. Die Größen 𝒟₀, E₀ und α sind die aus den Paketen 21 und 22. Neue Definitionen braucht man für die Aussage nicht.

## Wo die Lean-Fassung von der Prosa abweicht

**hergeleitet (Prosa)** — Ziel 0:
- **Allgemeiner Unterraum.** `cost_v` und `cost_qY` gelten für jedes P ⊆ W, nicht nur für E₀ ∩ W und Mᵢ. Angewandt werden sie in `Fret_cost` und `Mret0_cost`.
- **Lineare Abbildung auf W.** j(F(x)) ist für jedes x ∈ W in J³₀ (`jRet_mem_J30`). Dafür braucht man nur x ∈ W, 2 = 0 und `a_sq_mul_mem_J`. Darum ist `retY` eine lineare Abbildung W → F^r. Die Definitionen `retJ`, `retY`, `retKer`, `Mret0` tragen die Beweise `Scaled M` und 2 = 0 als Argumente.

**hergeleitet (Prosa)** — Ziel 1:
- **Ein Index.** Nur i = 1 ist ausgeführt. RET §3.1 sagt selbst: „ein einziger Index genügt“.
- **Additive Formen.** (15) ist dim 𝒬₀ + k ≤ 3N₀. (16) ist dim(𝒬₀ ∩ H) + r_w ≤ dim 𝒬₀ + r_H, und E₀ ⊆ 𝒬₀ ∩ H steht getrennt in `E0V_le_Q0V_inf_H`. Der Quotient (𝒬₀ ∩ H)/E₀ kommt nur in `ret17_rank` vor, als Bild unter `mkQ`. Keine Subtraktion in ℕ.
- **(17) in ℤ.** `ret17` ist die Zeile (17) als ganzzahlige Ungleichung. Sie entsteht durch `omega` aus `ret15`, `ret16`, `ret17_rank`, `Fret_cost` und `alphaE_add`.
- **E₀³ als Funktionenraum über E0V.** (15) benutzt `Fin 3 → E0V M`, nicht `Fin 3 → E0 M`. Beim Unter-Untermodul `E0 M` scheiterte die Instanzsuche für den Rangsatz. Bei `E0V M` (Untermodul von F^r) geht sie durch.
- **(15) ohne Gleichheit des Bildes.** Gezeigt ist nur 𝒬₀ ⊆ Bild. Mehr braucht die Abschätzung nicht.

**hergeleitet (Prosa)** — Ziel 2:
- **F(f) mit getrenntem g.** `retTriple g h` ist (g, h, 0) für g, h ∈ H. Die Bedingung g = a₁²h wird als Gleichung übergeben. So muss man a₁²h nicht als Element von H konstruieren.
- **u_B auf Ω nicht gerechnet.** u_B(j(F(f))) = 0 folgt aus der Y-Bedingung über `brentU_jDiag_eq_zero` (Paket 20). Die Ω-Rechnung der Prosa entfällt, wie in `bericht-22.md` geplant.
- **(3) nur für 𝒟₀.** `w_omega` und `w_Y` gelten für f ∈ 𝒟₀, nicht für ganz 𝒟. Der Beweis geht über die Eingaben: D·w = Σ Bⱼ²φⱼ (`D_mul_w_omega`), fⱼ = −Dφⱼ auf Ω (`input_of_mem_E0V`) und bⱼD = Bⱼ (`b_mul_D`). Auf Y verschwindet w über `D0_Y_eqs`, wie in `nabla_w`. T-17′ wird nicht benutzt.
- **c₁²f statt (b₀²a₁² + b₁²)f.** `w_ret` rechnet die Gleichung bei 2 = 0 direkt auf c₁ = b₁ − a₁b₀ um. Auf Y sind beide Seiten null (`c_eq_zero_of_mem_Y`).
- **Injektivität von c₁².** `c_sq_mul_eq_zero` geht stellenweise: c₁(t)²h(t) = 0 ⟹ c₁(t)h(t) = 0, dann `c_mul_eq_zero`. Das ist der Schluss aus RET §1.1.
- **(18) über das Bild.** `ret18` zeigt c₁²·Mᵢ⁰ ⊆ ℳ und Mᵢ⁰ ∩ ker(c₁²·) = 0. Die Abbildung f ↦ F(f) ∈ 𝒟₀ wird nicht als lineare Abbildung gebaut.

**hergeleitet (Prosa)** — Ziel 3:
- `ret19` und `ret0` sind reine `omega`-Schritte aus (17), `Mret0_cost`, (18) und `H2_of_moves`. r_w hebt sich wie in der Prosa weg.
- Zusätzlich: `alphaE_le_v` (α ≤ v aus E₀ ⊆ H) und `ret0_v`. RET §3.3 benutzt α ≤ N − t ≤ v. Lean zeigt α ≤ v direkt: dim E₀ + dim W ≤ dim(E₀ + W) + dim(E₀ ∩ W) ≤ n + dim(E₀ ∩ W).

## Was Paket E noch braucht

**hergeleitet (Prosa)** — Ziel ist die RET-v-Annahme von `weighted_Z63_two` (Paket 20):

```
(finrank F (DEprime M) : ℤ) ≤ (n M - bE M) + 4 * v M + qY M + 4 * rE M l - 2 * finrank F (EE M) + 2 * nu M l
```

mit dem l aus `GoodDirection M l` und `l 0 = 1`. Mit `ret0_v` fehlen:
1. **(20)**, der Übergang von 𝒟′ = `DEprime M` zu 𝒟₀ = `D0 M`: dim 𝒟′ − dim 𝒟₀ ≤ 3a_* − r₁^Ω − r₂^Ω, über die Komponentenprojektionen. Dabei ist a_* = N − N₀ mit N = dim E = `finrank (HE M)`. Für die Formel braucht man Lean-Definitionen von r_i = rk(u_i|_E) (das ist `rE M (direction i)`) und von r_i^Ω, dem Rang nach Restriktion auf Ω.
2. **N = n − bE.** Das ist der Rangsatz für `psi M`, wie in `quadratic_budget_two` (Paket 20).
3. **(21) und (22)** mit R = `rE M l` und ν = `nu M l`:
   - r_i ≤ R folgt aus `GoodDirection`, zweite Bedingung.
   - r_i − r_i^Ω ≤ ν braucht die dritte Bedingung (Y-Ränge der Koordinatenrichtungen ≤ Y-Rang von l). Die Ungleichung rk − rk_Ω ≤ rk_Y muss man dazu zeigen.
   - **Achtung:** (21) braucht λ₁, λ₂ ≠ 0. In Lean ist nur `l 0 = 1` vorausgesetzt. Ist `l 1 = 0`, trägt das Kernargument von (21) nicht. Paket E muss diesen Fall eigens behandeln, oder zeigen, dass `GoodDirection` ihn ausschließt. Das habe ich nicht geprüft.
4. **Zusammensetzen:** dim 𝒟′ ≤ N + 3α + v + q_Y + 4R − 2EE + 2ν aus `ret0`, (20), (22), N₀ = N − a_*. Mit `alphaE_le_v` folgt die Annahme in der Form oben.

**hergeleitet (Prosa)** — Für Paket E ist `ret0` die passende Schnittstelle, nicht `ret0_v`: Der Term 3α wird in (20) bis (22) nicht gebraucht und erst am Ende durch 3v ersetzt.

## Build

**übernommen (Quelle)** — Umgebung:
- `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`, `Lake version 5.0.0-src+611c117`;
- Mathlib wie in `lean/lake-manifest.json`, Abhängigkeiten über `lake exe cache get`;
- `lakefile.toml`, `lake-manifest.json` und `lean-toolchain` unverändert.
- elan konnte die Toolchain nicht selbst laden (der Proxy wies den Abruf ab). Ich lud `lean-4.36.0-linux.zip` aus den GitHub-Releases von `leanprover/lean4` und band sie mit `elan toolchain link leanprover/lean4:v4.36.0 <Pfad>` ein. Die Version ist dieselbe wie in `lean-toolchain`.

**übernommen (Quelle)** — Nur für die Läufe kopierte ich nach `lean/YangBounds/`, jeweils unter gleichem Namen:
- `paket-20/SlopeSixtyThree.lean`, `paket-20/SlopeSixtyThreeCharTwo.lean`;
- `paket-21/SlopeConstantInputs.lean`;
- `paket-22/SlopeQuotientKappa.lean`;
- `paket-23/SlopeQuadraticReturn.lean`.

Keine dieser Zieldateien gab es vorher. Danach:
- alle fünf Kopien mit `cmp` gegen die Quellen geprüft (gleich) und gelöscht;
- die erzeugten Bauergebnisse zu diesen fünf Modulen unter `lean/.lake/build/` gelöscht;
- `git status --short` zeigte nur `?? erkundung/steigung-150-31/lean/paket-23/`.

**übernommen (Quelle)** — Läufe (in `lean/`):

| Befehl | Exitcode | Dauer |
|---|---|---|
| `timeout 1700 lake exe cache get` | 0 | unter 2 min |
| `timeout 1700 lake build YangBounds.SlopeQuotientKappa` (Abhängigkeiten) | 0 | etwa 5 min |
| `timeout 600 lake build YangBounds.SlopeQuadraticReturn` (Schlusslauf) | 0 | 6,0 s für die neue Datei |
| `lake env lean <Notiz>/Probe23.lean` | 0 | unter 1 min |

Die ersten beiden Bauversuche der neuen Datei scheiterten. Beim ersten gab es vier Fehler: Instanzsuche auf `Fin 3 → E0 M`, zweimal `mul_assoc`, ein Index `Fin.succ 0`. Beim zweiten gab es drei: zweimal `mul_assoc`, ein Typfehler in `congrArg`. Der dritte Versuch baute. `<Notiz>` ist der Notizordner der Sitzung außerhalb des Repos.

**übernommen (Quelle)** — Auszug der Ausgabe des Schlusslaufs:

```
ℹ [5410/5411] Built YangBounds.SlopeQuadraticReturn (6.0s)
Build completed successfully (5411 jobs).
```

Ein zweiter Lauf zum Mitschnitt der Axiomzeilen (Modul „Replayed“) gab:

```
info: YangBounds/SlopeQuadraticReturn.lean:466:0: 'YangBounds.Slope.Brent.alphaE_add' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:467:0: 'YangBounds.Slope.Brent.alphaE_le_v' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:468:0: 'YangBounds.Slope.Brent.cost_v_nat' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:469:0: 'YangBounds.Slope.Brent.cost_v' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:470:0: 'YangBounds.Slope.Brent.jRet_mem_J30' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:471:0: 'YangBounds.Slope.Brent.cost_qY' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:472:0: 'YangBounds.Slope.Brent.ret15' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:473:0: 'YangBounds.Slope.Brent.ret16' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:474:0: 'YangBounds.Slope.Brent.ret17_rank' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:475:0: 'YangBounds.Slope.Brent.Fret_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:476:0: 'YangBounds.Slope.Brent.ret17' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:477:0: 'YangBounds.Slope.Brent.w_omega' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:478:0: 'YangBounds.Slope.Brent.w_Y' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:479:0: 'YangBounds.Slope.Brent.ret_mem_D0' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:480:0: 'YangBounds.Slope.Brent.w_ret' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:481:0: 'YangBounds.Slope.Brent.c_sq_mul_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:482:0: 'YangBounds.Slope.Brent.Mret0_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:483:0: 'YangBounds.Slope.Brent.ret18' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:484:0: 'YangBounds.Slope.Brent.ret19' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:485:0: 'YangBounds.Slope.Brent.ret0' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/SlopeQuadraticReturn.lean:486:0: 'YangBounds.Slope.Brent.ret0_v' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5411 jobs).
```

**übernommen (Quelle)** — Zur neuen Datei gibt die Ausgabe weder `error` noch `warning` aus. `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf die Datei hat keinen Treffer.

## Probe und Axiome

**übernommen (Quelle)** — `Probe23.lean` im Notizordner (SHA-256 `3a48d9269ae66dcd8f88783b5bbb198866021d585ed3e5091641e3c7c1af6dfc`):

```lean
import YangBounds.SlopeQuadraticReturn
open YangBounds.Slope.Brent
#check @cost_v
#check @cost_qY
#check @ret15
#check @ret16
#check @ret17
#check @ret_mem_D0
#check @w_ret
#check @c_sq_mul_eq_zero
#check @ret18
#check @ret19
#check @ret0
#check @ret0_v
#check @alphaE_le_v
#print axioms cost_v
#print axioms cost_qY
#print axioms ret15
#print axioms ret16
#print axioms ret17
#print axioms ret_mem_D0
#print axioms w_ret
#print axioms c_sq_mul_eq_zero
#print axioms ret18
#print axioms ret19
#print axioms ret0
#print axioms ret0_v
#print axioms alphaE_le_v
```

**übernommen (Quelle)** — Axiom-Ausgabe der Probe:

```
'YangBounds.Slope.Brent.cost_v' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.cost_qY' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret15' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret16' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret17' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret_mem_D0' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.w_ret' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.c_sq_mul_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret18' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret19' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret0' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret0_v' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.alphaE_le_v' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**übernommen (Quelle)** — Die übrigen Aussagen der Probe, wie `#check` sie ausgibt (Namensräume gekürzt, ∀ über k, m, r, alg, M weggelassen):
- `cost_v : ∀ P ≤ V0 M, ↑(finrank P) ≤ ↑(finrank (retW P)) + v M`;
- `cost_qY : (hs : Scaled M) (hTwo : 2 = 0), ∀ P ≤ V0 M, finrank P ≤ finrank (retKer hs hTwo P) + qY M`;
- `ret15 : finrank (Q0V M) + finrank (D0 M) ≤ 3 * finrank (E0V M)`;
- `ret16 : Moves alg M → 2 = 0 → finrank (Q0V M ⊓ f0N M) + finrank (Mw M) ≤ finrank (Q0V M) + finrank (Mw M ⊓ f0N M)`;
- `ret17 : Moves alg M → 2 = 0 → ↑(finrank (D0 M)) − ↑(finrank (E0V M)) − ↑(alphaE M) − v M + ↑(finrank (Mw M)) − ↑(finrank (Mw M ⊓ f0N M)) ≤ ↑(finrank Mret)`;
- `ret18 : (hm : Moves alg M) (hTwo : 2 = 0), finrank (Mret0 _ hTwo) ≤ finrank (Mw M)`;
- `ret19 : Moves alg M → 2 = 0 → ↑(finrank (D0 M)) ≤ ↑(finrank (E0V M)) + ↑(alphaE M) + v M + ↑(qY M) + ↑(finrank (Mw M ⊓ f0N M))`;
- `alphaE_le_v : ↑(alphaE M) ≤ v M`.

## Prüfsummen (SHA-256)

```
c975d798614636916d6ff27a3f4856ed029622127729304d63c7f891c8ffe40e  erkundung/steigung-150-31/lean/paket-23/SlopeQuadraticReturn.lean
57e5830a6220905cabccbd0151880047fb222bdc23ea1f653b90c1344c0d2243  erkundung/steigung-150-31/lean/paket-22/SlopeQuotientKappa.lean
22f872d2b144f3aeab6e165364385d979e8588ed13d0c3e0e54dfbdaeaf9b4a7  erkundung/steigung-150-31/lean/paket-21/SlopeConstantInputs.lean
2b527312d1e112ff02d2e460d494577e967fbd4d70198f99a61a09f7b2af2f1f  erkundung/steigung-150-31/lean/paket-20/SlopeSixtyThree.lean
03bd1ddc718de0c2f92f362c546b278634b0209473c405d81070fbc55824b9e1  erkundung/steigung-150-31/lean/paket-20/SlopeSixtyThreeCharTwo.lean
```

Die vier letzten Dateien waren beim Bau unverändert. Ihre Summen stimmen mit `bericht-22.md` überein.

## Offen

**offen** — Diese Punkte bleiben:
- **Build in Actions.** `lean-project.yml` baut nur `lean/`. Die Datei aus `paket-23/` und ihre Abhängigkeiten aus den Paketen 20 bis 22 kommen darin nicht vor. Gebaut ist nur lokal in dieser Sitzung.
- **Die neuen Sätze sind ungeprüft.** Kein Prüfer nach Abschnitt 5 des Protokolls hat sie nachvollzogen. Den Abgleich mit RET §3.1 und §3.2 und mit den Definitionen von `v` und `qY` habe nur ich gemacht.
- **Paket E** ist nicht begonnen. Insbesondere der Fall `l 1 = 0` in (21) ist ungeklärt (siehe oben).
- **Index i = 2** ist nicht ausgeführt. Für RET0 wird er nicht gebraucht.

## Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Ein Block nach der Uhr des Containers: Den Auftrag las ich gegen 11:36 UTC, der Schlusslauf lief gegen 11:49 UTC, der Bericht entstand danach bis etwa 11:58 UTC. Der längste Lean-Lauf war der Bau der Abhängigkeiten, etwa 5 Minuten.
