Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Lean-Paket 22: κ-Test modulo J, Rückkehrteil und H2

**übernommen (Quelle)** — Grundlagen:
- Auftrag: `erkundung/steigung-150-31/auftrag-lean-paket-22-quotient.md`. Dazu die Nachricht von Justus in dieser Sitzung: Ziele 1 und 2 zuerst, lokaler Bau genügt, keine Subagenten, keine Fremdmodelle.
- Zweig: `claude/zen-thompson-ltlgft` von `main` (`1ebbb1b77f2e80b4096a2f852936815b1ea391cc`).
- Gelesen:
  - `CLAUDE.md`, `versuche/README.md` und die Ziel-Zeilen der Dateien unter `versuche/`. Keine behandelt κ modulo J, KJ oder H2 in Lean.
  - RET = `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` §1.1, §2.2, §2.3, für die Einschätzung von D auch §3.1 und §3.2;
  - `erkundung/char2-allgemein/chatgpt-gegenlesung-bauplan.md` §2;
  - `erkundung/char2-allgemein/bauplan-rueckkehrkette.md` §2 und §4;
  - `paket-21/SlopeConstantInputs.lean`, `paket-21/bericht-21.md`, aus Paket 20 die Definitionen in `SlopeSixtyThreeCharTwo.lean`;
  - die Kopfsätze der benutzten Dateien unter `lean/YangBounds/` (unten).
- Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, die Übergaben. Mir wurde nichts eingeblendet, was offenzulegen wäre.

## Ergebnis

**hergeleitet (Prosa)** — Alle drei Ziele sind in Lean umgesetzt, auch Ziel 3 (KJ):
- Die Datei baut lokal ohne `sorry`, ohne Fehler und ohne Warnung.
- Alle Sätze hängen nur von `propext`, `Classical.choice` und `Quot.sound` ab.
- KJ schloss im ersten Block. Die Abbruchregel kam nicht zur Anwendung. KJ ist damit in dieser Datei keine Annahme mehr: `ret11_of_moves` und `H2_of_moves` setzen nur `Moves alg M` und 2 = 0 voraus.
- Ein Bau in GitHub Actions hat nicht stattgefunden, siehe „Offen“.

## Dateien

**übernommen (Quelle)** — Pfade relativ zu `erkundung/steigung-150-31/lean/paket-22/`.

| Datei | Modul beim Bau | Zeilen | Inhalt |
|---|---|---|---|
| `SlopeQuotientKappa.lean` | `YangBounds.SlopeQuotientKappa` | 340 | Ziele 1 bis 3 |
| `bericht-22.md` | — | | dieser Bericht |

**übernommen (Quelle)** — Einziger Import: `YangBounds.SlopeConstantInputs` (öffentlich), die Datei aus Paket 21. Sie liegt nicht unter `lean/`. Für den Bau muss sie wie in Paket 21 nach `lean/YangBounds/` kopiert werden, zusammen mit `paket-20/SlopeSixtyThree.lean` und `paket-20/SlopeSixtyThreeCharTwo.lean`.

**übernommen (Quelle)** — Benutzt werden:
- aus Paket 21: `hv`, `Q_apply_raw`, `hasse_add`, `hasse_neg`, `hasse_qRaw`, `hasse_pLinear`, `hasse_one_z`, `hasse_one_eq`, `piJ_of_eq_Q`, `scaled_of_moves`, `E0V`, `D0`, `mem_D0`, `sharp_mem_D0`, `Q0V`, `w_mem_Q0V`, `nabla_w`;
- aus Paket 20: `jDiag`, `jDiag_add`, `jDiag_smul`, `mem_DEprime`;
- aus `lean/YangBounds/`:
  - `Fam3.piJ`, `Fam3.piJ_eq` (`Fam3K3.lean`);
  - `mem_Jspace`, `C_mem_Kprime`, `aVec_mul_mem_Kprime`, `cVec` (`S4BedingterAusschluss.lean`);
  - `c_comb_Kprime` (`SlopeTwentyOne.lean`);
  - `a_mul_H_mem_J` (`SlopeQuadratic.lean`);
  - `famV0_f0N_le_J` (`FamV0.lean`), `V0` (`FamDefs.lean`);
  - `moving_frame_coordinates`, `Moves.Q_mem` (`SlopeFrame.lean`);
  - `brentQ` (`SlopeBrentFixed.lean`);
  - `YangN3Teil3.finrank_map_add_finrank_inf_ker` (`YangN3Teil3.lean`).

**hergeleitet (Prosa)** — Private Hilfssätze aus Paket 21 brauchte ich nicht. Es wurde nichts kopiert, und keiner der privaten Sätze von Paket 21 müsste öffentlich werden. Die Leibnizregel für z·P (`hasse_one_z_mul`) folgt aus `hasseDerivation` und dem öffentlichen `hasse_one_z`.

## Sätze mit Datei und Zeile

**übernommen (Quelle)** — Namensraum `YangBounds.Slope.Brent`, Datei `SlopeQuotientKappa.lean`.

| Ziel | Satz oder Definition | Zeile | Inhalt |
|---|---|---:|---|
| — | `kappaJ`, `kappaJ_apply` | 46, 48 | κ(j) = π(j) − b₀j auf J, über jedem Körper |
| 3 | `b_mul_sub_a_mul_piJ_mem_Kprime` | 51 | (Br): bᵢj − aᵢπ(j) ∈ K′ für j ∈ J |
| 3 | `c_mul_sub_a_mul_kappa_mem_Kprime` | 61 | cᵢj − aᵢκ(j) = bᵢj − aᵢπ(j) ∈ K′ |
| 3 | `kj` | 73 | KJ: h ∈ H, κ(h) ∈ J ⟹ h = 0 (Scaled M, jede Charakteristik) |
| 2 | `KJ` | 87 | die Aussage KJ als Prädikat, Annahme in Ziel 2 |
| 3 | `kj_holds` | 89 | `Scaled M → KJ M` |
| 1 | `hasse_one_z_mul` | 106 | (zP)^[1] = zP^[1] + P |
| 1 | `hasse_one_add_b0_eq` | 113 | x = q_z η ⟹ x^[1] + b₀x = q_z η^[1] − κ(x), jede Charakteristik |
| 1 | `hasse_one_add_b0_eq_char2` | 124 | RET (9): dasselbe mit + κ(x) bei 2 = 0 |
| — | `exists_Q_eq`, `exists_inputs` | 130, 138 | jedes x ∈ J ist q_z η; Tripel in H³ haben Eingaben |
| 1 | `kappa_w_sub_w_sharp_mem_J` | 147 | (B4): κ(w(f)) − w(f^♯) ∈ J (bei 2 = 0) |
| 2 | `jDiagD0`, `wD0`, `wD0_apply` | 171, 178, 184 | j und w als lineare Abbildungen auf 𝒟₀ |
| 2 | `Mw` | 182 | ℳ = Bild von w auf 𝒟₀ |
| 2 | `Mw_le_Q0V` | 188 | ℳ ⊆ 𝒬₀ (bei 2 = 0) |
| 2 | `T`, `T_apply` | 197, 200 | T : ℳ ∩ H → F^r/J, h ↦ [κ(h)], F-linear |
| 2 | `T_injective` | 204 | KJ ⟹ T injektiv |
| 2 | `range_T_le` | 213 | Bild von T ⊆ Bild von ℳ in F^r/J (bei 2 = 0) |
| 2 | `rH_le_map_mkQ` | 224 | KJ ⟹ r_H ≤ dim(ℳ/(ℳ ∩ J)) (bei 2 = 0) |
| 2 | `finrank_map_mkQ_add` | 230 | dim(ℳ/(ℳ ∩ J)) + dim(ℳ ∩ J) = r_w |
| 2 | `ret11` | 236 | RET (11): KJ ⟹ r_H ≤ r_w − r_H (bei 2 = 0) |
| 2 | `alphaE` | 246 | α = dim E₀ − dim(E₀ ∩ W) |
| 2 | `E0V_le_J`, `a_sq_mul_mem_J` | 248, 253 | E₀ ⊆ J; x ∈ W ⟹ aᵢ²x ∈ J (i ≠ 0) |
| 2 | `finrank_map_a_sq_le` | 265 | dim [aᵢ²E₀] ≤ α in F^r/J |
| 2 | `ret12` | 281 | RET (12): dim [𝒬₀] ≤ 2α in F^r/J, jede Charakteristik |
| 2 | `H2` | 296 | H2: KJ ⟹ r_H ≤ 2α (bei 2 = 0) |
| 3 | `ret11_of_moves` | 305 | RET (11) ohne Annahme KJ (bei 2 = 0) |
| 3 | `H2_of_moves` | 310 | H2 ohne Annahme KJ (bei 2 = 0) |

**übernommen (Quelle)** — Die Aussagen in Lean, wie `#check` sie ausgibt (gekürzt um die Namensräume):
- `ret11 : Moves alg M → 2 = 0 → KJ M → finrank F ↥(Mw M ⊓ f0N M) ≤ finrank F ↥(Mw M) − finrank F ↥(Mw M ⊓ f0N M)`;
- `ret12 : Moves alg M → finrank F ↥(map (Jspace M).mkQ (Q0V M)) ≤ 2 * alphaE M`;
- `H2 : Moves alg M → 2 = 0 → KJ M → finrank F ↥(Mw M ⊓ f0N M) ≤ 2 * alphaE M`;
- `kj : Scaled M → ∀ x : Jspace M, ↑x ∈ f0N M → kappaJ M x ∈ Jspace M → ↑x = 0`.

## Wo die Lean-Fassung von der Prosa abweicht

**hergeleitet (Prosa)** — Ziel 1:
- **Charakteristikfreie Fassung zuerst.** `hasse_one_add_b0_eq` gilt über jedem Körper mit −κ(x), wie RET nach (9) anmerkt. Die Fassung (9) mit +κ(x) folgt bei 2 = 0 in einer Zeile.
- **h ∈ J statt h ∈ H.** Die Sätze verlangen nur x ∈ J mit x = q_z η. Das ist schwächer als h ∈ H. Ebenso verlangt (B4) nur w(f) ∈ J statt w(f) ∈ H.
- **q_z η^[1] ∈ J ist belegt.** `bauplan-rueckkehrkette.md` §2 führt als offen, dass der Schritt q_z η′ ∈ J benutzt. In `kappa_w_sub_w_sharp_mem_J` steht dafür `Moves.Q_mem`: Jedes q_z ζ liegt in J. Die Differenz ist genau −q_z η^[1].
- **f^♯ wie in Paket 21** als g mit gᵢ = q_z ξᵢ^[1] und g ∈ 𝒟₀, Eingaben und Elemente getrennt übergeben.

**hergeleitet (Prosa)** — Ziel 2:
- **ℳ als Bild statt Spann.** w ist auf 𝒟₀ linear (`wD0` = brentQ ∘ j). Darum ist der Spann von w(𝒟₀) das Bild von `wD0`. Lean definiert ℳ als dieses Bild.
- **T ohne ∇.** Wie im Bauplan §2: T(h) = [κ(h)] nach F^r/J. Die Linearität ist trivial, denn κ und die Quotientenabbildung sind linear. ∇ geht nur punktweise über `nabla_w` in `range_T_le` ein. H1 als Aussage über Unterräume wird nicht gebraucht.
- **Das Urbild f ist gewählt.** In `range_T_le` wird zu h ∈ ℳ ∩ H ein f ∈ 𝒟₀ mit w(f) = h gewählt, dazu Eingaben ξ und f^♯. Nur die Bildinklusion wird gezeigt. Eine Abhängigkeit von h, die linear wäre, braucht man nicht.
- **dim(ℳ/(ℳ ∩ J)) als dim des Bildes von ℳ in F^r/J.** Das ist (ℳ + J)/J ≅ ℳ/(ℳ ∩ J). `finrank_map_mkQ_add` ist der Rangsatz dazu.
- **Natürliche Zahlen.** (11) ist als r_H ≤ r_w − r_H über ℕ formuliert. Wegen r_H ≤ r_w ist das gleichwertig mit 2r_H ≤ r_w. α ist dim E₀ − dim(E₀ ∩ W) über ℕ. Wegen E₀ ∩ W ⊆ E₀ ist das die Kodimension.
- **(12) braucht weder 2 = 0 noch KJ.** `ret12` setzt nur `Moves alg M` voraus, und davon nur `Scaled M` für `a_mul_H_mem_J` und E₀ ⊆ H ⊆ J. Benutzt wird die Darstellung 𝒬₀ = E₀ + a₁²E₀ + a₂²E₀ (`Q0V`) aus Paket 21. Der Beweis geht über die Bilder der drei Summanden: E₀ fällt weg, die beiden anderen haben je Dimension ≤ α, weil E₀ ∩ W im Kern liegt.
- **2 = 0** geht in (11) und H2 nur über `sharp_mem_D0`, `nabla_w` und `w_mem_Q0V` aus Paket 21 und über (9) ein.

**hergeleitet (Prosa)** — Ziel 3:
- KJ ist über jedem Körper K für jedes Scaled M bewiesen, ohne bewegten Rahmen. Das entspricht RET §2.2 („charakteristikfrei“).
- Der Beweis folgt RET §2.2 Schritt für Schritt:
  - (Br): Für j = Σ y_k q_k ist π(j) = Σ y_k p_k (`piJ_eq`). Also ist bᵢj − aᵢπ(j) das Negative von `C_mem_Kprime`.
  - Aus κ(h) ∈ J folgt aᵢκ(h) ∈ K′ (`aVec_mul_mem_Kprime`).
  - Also ist cᵢh = (cᵢh − aᵢκ(h)) + aᵢκ(h) ∈ K′.
  - Die Θ-Trennung `c_comb_Kprime` mit (h, 0) ergibt h = 0. Dort steckt Z ∩ K′ = 0 aus `decomp_gen` und `c_comb_injective`.
- Gebraucht wird nur i = 1. Die Prosa sagt „cᵢh ∈ K′ ∩ Z“. In Lean steht c₁h + c₂·0 ∈ K′. Die Z-Zugehörigkeit liefert `c_comb_Kprime` selbst.

## Einschätzung von Paket D nach RET §3.1 und §3.2

**hergeleitet (Prosa)** — Paket D umfasst (15) bis (19) und RET0. Zuerst die Teile, die mit dem jetzigen Stand nah sind:
- **(15)** dim 𝒬₀ ≤ 3N₀ − k. Die Diagonalauswertung E₀³ → 𝒬₀, (fᵢ) ↦ Σ aᵢ²fᵢ, ist `diagEval` eingeschränkt. Ihr Bild ist `Q0V`. 𝒟₀ liegt im Kern über `mem_DE`. Der Rangsatz auf dem Unterraum E₀³ ⊆ H³ ergibt (15). Das ist Buchhaltung mit `finrank`, ohne neue Mathematik.
- **(16)** braucht ℳ ⊆ 𝒬₀ (`Mw_le_Q0V`) und E₀ ⊆ 𝒬₀ ∩ H. Dann ist ℳ ∩ (𝒬₀ ∩ H) = ℳ ∩ H, und `Submodule.finrank_sup_add_finrank_inf_eq` gibt die Formel. Leicht.
- **Fᵢ, Mᵢ und (17).** Das sind Rangsätze: E₀ ∩ W → H/W und Fᵢ → (𝒬₀ ∩ H)/E₀ mit f ↦ [aᵢ²f]. Dafür braucht man aᵢ²f ∈ H für aᵢf ∈ W, wie in `a_sq_mul_mem_J`. Die Größe v muss in Lean als Kodimension von W in H definiert werden. Wegen der natürlichen Subtraktion sollte man (16) und (17) additiv aufschreiben.

**hergeleitet (Prosa)** — Die eigentliche Arbeit liegt in §3.2:
- **F(f) ∈ 𝒟₀.** F(f) = (aᵢ²f, f an Stelle i, 0). Dann ist j(F(f)) = (aᵢ²f, aᵢf an Stelle i, 0).
  - Zu zeigen ist j(F(f)) ∈ J³₀. Paket 20 führt das in `DEprime` nur als Existenzaussage. Man muss es für dieses Tripel aus aᵢf ∈ W ⊆ J, aᵢ²f ∈ E₀ ⊆ J und der Syzygienbedingung von `J30` belegen.
  - Die Diagonalrelation gilt wegen a₀ = 1 und 2 = 0. Die ersten Fehler u₁, u₂ verschwinden, weil die Komponenten in E₀ liegen.
  - Für u_B(j(F(f))) = 0 genügt nach `brentU_jDiag_eq_zero` (Paket 20) der Y-Teil. Die Ω-Rechnung der Prosa entfällt damit.
- **Mᵢ⁰ und q_Y.** Mᵢ⁰ ist der Kern der linearen Abbildung f ↦ u_B(j(F(f)))|_Y auf Mᵢ. Die Schranke dim Mᵢ⁰ ≥ dim Mᵢ − q_Y braucht eine Lean-Definition von q_Y. Sie muss zu der Größe passen, die Paket E im Zertifikat benutzt. Diese Abstimmung halte ich für den heikelsten Punkt von D.
- **w(F(f)) = cᵢ²f.** Das ist (3) für 𝒟₀ auf Ω. In Paket 21 steht nur D·w = Σ Bⱼ² F_Ω(ξⱼ) (`D_mul_w_omega`). Mit der Eingabegleichung q_z ξ = −D·F_Ω(ξ) auf Ω (`input_of_mem_E0V`) und bⱼD = Bⱼ (`b_mul_D`) folgt w|_Ω = Σ bⱼ²fⱼ bei 2 = 0. Auf Y sind beide Seiten null, wie in `nabla_w`. Das ist eine Rechnung im Stil von Paket 21, etwa so lang wie `nabla_w`.
- **cᵢ² injektiv auf H.** Das folgt nicht direkt aus `c_mul_eq_zero`, weil cᵢh nicht in H liegen muss. Es folgt stellenweise: cᵢ(t)²h(t) = 0 ⟹ cᵢ(t)h(t) = 0 im Körper, also cᵢh = 0, dann `c_mul_eq_zero`. Leicht.
- **(18), (19), RET0.** f ↦ w(F(f)) = cᵢ²f ist linear und injektiv von Mᵢ⁰ nach ℳ, also r_w ≥ dim Mᵢ⁰. Danach ist nur noch Arithmetik nötig, mit H2 aus diesem Paket.

**hergeleitet (Prosa)** — Gesamturteil zum Aufwand: D ist größer als dieses Paket, schätzungsweise zwei Blöcke. Mathematisch neu gegenüber den Paketen 20 bis 22 sind nur (3) auf Ω und die Konstruktion F(f) mit dem J³₀-Nachweis. Der Rest sind Rangsätze. Bevor man D schreibt, sollte man festlegen, wie v und q_Y in Lean definiert werden, damit Paket E sie ohne Umbau übernimmt.

## Build

**übernommen (Quelle)** — Umgebung wie in Paket 21:
- `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`;
- Mathlib wie in `lean/lake-manifest.json`;
- `lakefile.toml`, `lake-manifest.json` und `lean-toolchain` unverändert.

**übernommen (Quelle)** — Nur für die Läufe kopierte ich nach `lean/YangBounds/`, jeweils unter gleichem Namen:
- `paket-20/SlopeSixtyThree.lean`, `paket-20/SlopeSixtyThreeCharTwo.lean`;
- `paket-21/SlopeConstantInputs.lean`;
- `paket-22/SlopeQuotientKappa.lean`.

Keine dieser Zieldateien gab es vorher. Danach:
- alle vier Kopien mit `cmp` gegen die Quellen geprüft (gleich) und gelöscht;
- die erzeugten Bauergebnisse zu diesen vier Modulen unter `lean/.lake/build/` gelöscht;
- `git status --short` zeigte nur `?? erkundung/steigung-150-31/lean/paket-22/`.

**übernommen (Quelle)** — Läufe (in `lean/`):

| Befehl | Exitcode | Dauer |
|---|---|---|
| `timeout 1700 lake build YangBounds.SlopeConstantInputs` (Abhängigkeiten aus dem Cache) | 0 | unter 5 min |
| `timeout 1200 lake build YangBounds.SlopeQuotientKappa` (Schlusslauf) | 0 | 4,5 s für die neue Datei |
| `lake env lean <Notiz>/Probe22.lean` | 0 | unter 1 min |

`<Notiz>` ist der Notizordner der Sitzung außerhalb des Repos. Auszug der Ausgabe des Schlusslaufs:

```
ℹ [5408/5409] Built YangBounds.SlopeQuotientKappa (4.5s)
YangBounds/SlopeQuotientKappa.lean:316:0: 'YangBounds.Slope.Brent.kappaJ_apply' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:317:0: 'YangBounds.Slope.Brent.b_mul_sub_a_mul_piJ_mem_Kprime' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:318:0: 'YangBounds.Slope.Brent.c_mul_sub_a_mul_kappa_mem_Kprime' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:319:0: 'YangBounds.Slope.Brent.kj' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:320:0: 'YangBounds.Slope.Brent.kj_holds' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:321:0: 'YangBounds.Slope.Brent.hasse_one_z_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:322:0: 'YangBounds.Slope.Brent.hasse_one_add_b0_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:323:0: 'YangBounds.Slope.Brent.hasse_one_add_b0_eq_char2' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:324:0: 'YangBounds.Slope.Brent.exists_Q_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:325:0: 'YangBounds.Slope.Brent.exists_inputs' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:326:0: 'YangBounds.Slope.Brent.kappa_w_sub_w_sharp_mem_J' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:327:0: 'YangBounds.Slope.Brent.Mw_le_Q0V' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:328:0: 'YangBounds.Slope.Brent.T_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:329:0: 'YangBounds.Slope.Brent.range_T_le' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:330:0: 'YangBounds.Slope.Brent.rH_le_map_mkQ' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:331:0: 'YangBounds.Slope.Brent.finrank_map_mkQ_add' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:332:0: 'YangBounds.Slope.Brent.ret11' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:333:0: 'YangBounds.Slope.Brent.a_sq_mul_mem_J' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:334:0: 'YangBounds.Slope.Brent.finrank_map_a_sq_le' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:335:0: 'YangBounds.Slope.Brent.ret12' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:336:0: 'YangBounds.Slope.Brent.H2' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:337:0: 'YangBounds.Slope.Brent.ret11_of_moves' depends on axioms: [propext, Classical.choice, Quot.sound]
YangBounds/SlopeQuotientKappa.lean:338:0: 'YangBounds.Slope.Brent.H2_of_moves' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5409 jobs).
```

**übernommen (Quelle)** — Zur neuen Datei gibt die Ausgabe weder `error` noch `warning` aus. `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf die Datei hat keinen Treffer.

## Probe

**übernommen (Quelle)** — `Probe22.lean` im Notizordner (SHA-256 `8f99c8ab6ca524cd1e2911b0bf60fe75de74130ec84b62fe10340193625158cf`):

```lean
import YangBounds.SlopeQuotientKappa
open YangBounds.Slope.Brent
#check @hasse_one_add_b0_eq
#check @hasse_one_add_b0_eq_char2
#check @kappa_w_sub_w_sharp_mem_J
#check @T_injective
#check @range_T_le
#check @ret11
#check @ret12
#check @H2
#check @kj
#check @H2_of_moves
#print axioms hasse_one_add_b0_eq
#print axioms hasse_one_add_b0_eq_char2
#print axioms kappa_w_sub_w_sharp_mem_J
#print axioms T_injective
#print axioms range_T_le
#print axioms rH_le_map_mkQ
#print axioms ret11
#print axioms ret12
#print axioms H2
#print axioms kj
#print axioms kj_holds
#print axioms ret11_of_moves
#print axioms H2_of_moves
```

## Axiome

**übernommen (Quelle)** — Ausgabe der Probe:

```
'YangBounds.Slope.Brent.hasse_one_add_b0_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.hasse_one_add_b0_eq_char2' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.kappa_w_sub_w_sharp_mem_J' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.T_injective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.range_T_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.rH_le_map_mkQ' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret11' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret12' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.H2' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.kj' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.kj_holds' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.ret11_of_moves' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.Brent.H2_of_moves' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Prüfsummen (SHA-256)

```
57e5830a6220905cabccbd0151880047fb222bdc23ea1f653b90c1344c0d2243  erkundung/steigung-150-31/lean/paket-22/SlopeQuotientKappa.lean
22f872d2b144f3aeab6e165364385d979e8588ed13d0c3e0e54dfbdaeaf9b4a7  erkundung/steigung-150-31/lean/paket-21/SlopeConstantInputs.lean
2b527312d1e112ff02d2e460d494577e967fbd4d70198f99a61a09f7b2af2f1f  erkundung/steigung-150-31/lean/paket-20/SlopeSixtyThree.lean
03bd1ddc718de0c2f92f362c546b278634b0209473c405d81070fbc55824b9e1  erkundung/steigung-150-31/lean/paket-20/SlopeSixtyThreeCharTwo.lean
```

Die drei letzten Dateien waren beim Bau unverändert. Ihre Summen dienen nur dem Abgleich.

## Offen

**offen** — Diese Punkte bleiben:
- **Build in Actions.** `lean-project.yml` baut nur `lean/`. Die Datei aus `paket-22/` und ihre Abhängigkeiten aus den Paketen 20 und 21 kommen darin nicht vor. Gebaut ist nur lokal in dieser Sitzung.
- **Die neuen Sätze sind ungeprüft.** Kein Prüfer nach Abschnitt 5 des Protokolls hat sie nachvollzogen. Die Aussagen sind nur von mir gegen RET §2.2 und §2.3 abgeglichen.
- **Abgleich der Definitionen.** ℳ, α und T sind hier eigene Definitionen. Ob sie mit den Größen übereinstimmen, die das spätere Zertifikat (Paket E) benutzt, ist offen. Das gilt besonders für α als Differenz über ℕ.
- **Paket D** ist nicht begonnen. Die Einschätzung oben ist eine Schätzung aus der Lektüre.

## Verbrauch

**übernommen (Quelle)** — Keine Subagenten, keine Fremdmodell-Anfragen. Ein Block nach der Uhr des Containers: Den Auftrag las ich gegen 11:17 UTC, der Schlusslauf lief gegen 11:27 UTC, der Bericht entstand danach bis etwa 11:35 UTC. Der längste Lean-Lauf war der Bau der Abhängigkeiten aus dem Cache, unter 5 Minuten.
