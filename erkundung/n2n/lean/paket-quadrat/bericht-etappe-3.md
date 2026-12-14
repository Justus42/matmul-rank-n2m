Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „quadrat“, Etappe 3: generischer Punkt für beliebiges n

Gegenstand ist der Bauplan `erkundung/n2n/claude/lean-bauplan.md`, §3.4. Er gehört zum Beweisvorschlag `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`, im Folgenden „die Prosa“.

**Lesestand.** `main` auf Commit `c8f3201` (nach dem Merge von #1122). Gelesen habe ich `CLAUDE.md`, die Prosa, den Bauplan, `lean/YangBounds/SatzC444Generisch.lean` und die Paketdateien der Etappen 1 und 2. Nicht gelesen habe ich `PROTOKOLL.md`, `STATUS.md` und `LOG.md`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Gebaut ist eine neue Datei, `SquareGeneric.lean` mit 573 Zeilen, ohne `sorry`. Jeder Satz hängt nur von `propext`, `Classical.choice` und `Quot.sound` ab.

Die Datei verallgemeinert `SatzC444Generisch.lean` von ⟨4,2,4⟩ (Variablen `Var 3`) auf ⟨n,2,n⟩ mit n = d + 1 (Variablen `Var d`). Die Beweise sind dieselben. Gebaut ist nur m = n.

Die Datei ist aus der Vorlage mit festen Ersetzungen entstanden: `Var 3` → `Var d`, `Fin 4` → `Fin (d + 1)`, `GField K` → `GField K d`, `SatzB444.IsSymm` → `IsSymmSq`, `satzC_kern` → `satzC_kern_sq`. Danach habe ich Kopf, Kommentare und Zeilenumbrüche von Hand angepasst. Dabei habe ich auch veraltete Namen aus der Vorlage ersetzt: `push_neg` durch `push Not`, `if_pos` und `if_neg` durch `ite_eq_left` und `ite_eq_right`. Weggelassen sind `alpha_ne_zero_of_length_25` und `folgerungC1_*`, denn sie gehören nur zu ⟨4,2,4⟩. `exists_submatrix_det_ne_zero` ist schon allgemein und wird aus `SatzC444Generisch` importiert.

## Wie der generische Punkt aus einer Zerlegung über K entsteht

Gegeben ist ein Körper K und eine Zerlegung `alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r`.

1. **Funktionenkörper.** `GField K d` ist der Quotientenkörper von `GPoly K d`. Das ist der Polynomring über K in den (d+1)² + 4 Variablen `Var d`, also den Einträgen einer n×n-Matrix S und einer 2×2-Matrix T. `xg K d w` ist die Variable w als Element von `GField K d`.
2. **Generische Matrizen.** `Sg K d` und `Tg K d` sind S und T mit diesen Variablen als Einträgen. Beide sind invertierbar (`det_Sg_ne_zero`, `det_Tg_ne_zero`), denn ihre Determinanten sind von null verschiedene Polynome: An der Einheitsmatrix ausgewertet ergeben sie 1.
3. **Generische Normalform.**

   `genAlgSq alg := changeBasis (alg.baseChange (GField K d)) (Sg K d) (Tg K d) _ _`.

   Die Zerlegung wird erst nach `GField K d` erweitert, ihre Koeffizienten bleiben also in K. Dann wird die Basis mit S und T gewechselt, das ist der Schritt R3 aus Lemma 6.
4. **Innerer Punkt.** `prow K d = (T₀₀, T₀₁)` ist die Zeile 0 von T, `vT K d = T⁻¹ e₁`. Es gilt `prow_dot_vT : p·v = 0`. Die erste Spalte der Normalform ist a(x) = α_t((S x) pᵀ) (`genAlgSq_avecs`), die zweite Zeile ist b(z) = β_t(v zᵀ) (`genAlgSq_beta_emb`).
5. **Ableitung.** `Dg K d w0` mit w0 = T₀₁ ist ∂/∂T₀₁. Sie entsteht aus dem Ringhomomorphismus f ↦ f + ε·∂f/∂X_{w0} vom Polynomring in die dualen Zahlen über `GField K d`. Mit `IsLocalization.lift` wird er auf den Quotientenkörper fortgesetzt. Es gelten `isDeriv_Dg` (additiv, Leibniz-Regel), `Dg_algebraMap` (D verschwindet auf K) und `Dg_xg` (D xg_w = 1 für w = T₀₁, sonst 0).

Das entspricht K(z) in der Prosa mit p = (1, z), v = (−z, 1)ᵀ und d/dz. Hier sind alle Einträge von S und T Variablen, und D = ∂/∂T₀₁.

**Abweichung von der Prosa (vom Begleitchat freigegeben).** Die Prosa normalisiert mit einem rational gewählten x₀ und der festen Matrix T = [[1, −z], [0, 1]] über K(z). Hier ist der ganze Basiswechsel generisch. Den Funktionenkörper K(z) mit einer Variablen und seine Normalform muss man deshalb nicht neu aufbauen. (N1) und (N2) folgen wie für n = 4 aus Polynomen über K, die an einem K-Punkt nicht verschwinden. Das funktioniert über jedem Körper K, auch über endlichen. Einen algebraischen Abschluss braucht man nicht.

## Welche Hypothesen der generische Punkt liefert

**Für `isSymmSq_of_length` (Etappe 1).** Der Satz braucht (N1), (N2), 4 ≤ d und r + 3 ≤ n² + 3n.
- `genSN1Sq alg hα : SN1 (genAlgSq alg)` gilt, wenn kein α_t die Nullform ist (`hα : ∀ t, alg.alpha t ≠ 0`). Diese Voraussetzung stellt Etappe 4 mit `removeZeroAlpha` her.
- `genSN2Sq alg : SN2 (genAlgSq alg)` gilt ohne weitere Voraussetzung.
- Die Länge r bleibt beim Übergang zu `genAlgSq` gleich. d und r gehen also unverändert durch.

**Für `satzC_kern_sq` (Etappe 2).** `not_isSymmSq_genAlgSq` setzt die Hypothesen schon ein. Es wird mit `algL = alg.baseChange (GField K d)`, `D = Dg K d T₀₁`, `p = prow K d` und `v = vT K d` aufgerufen. Die Hypothesen kommen von hier:

| Hypothese von `satzC_kern_sq` | geliefert durch |
|---|---|
| `hD : IsDeriv D` | `isDeriv_Dg` |
| `hα`, `hβ`: D verschwindet auf α_t(e_ij), β_t(e_ij) | `baseChange_alpha_unit`, `baseChange_beta_unit` und `Dg_algebraMap`: Die Werte liegen in K |
| `hpv : p·v = 0` | `prow_dot_vT` |
| `hc : (Dp)·v ≠ 0` | `Dg_xg` gibt Dp = (0, 1); dann `vT_one`: v₁ = T₀₀ / det T ≠ 0 (`xg_ne_zero`, `det_Tg_ne_zero`) |
| `hb`: Terme mit β_t(v ·ᵀ) = 0 haben auch β_t((Dv) ·ᵀ) = 0 | `beta_eq_zero_of_vT`: Dann ist schon β_t = 0 über K |
| `E` injektiv | E = e ∘ S⁻¹ aus `IsSymmSq (genAlgSq alg)` |
| `hS`: β_t(v (E x)ᵀ) = μ_t α_t(x pᵀ) | `IsSymmSq` zusammen mit `genAlgSq_beta_emb` und `genAlgSq_avecs` |
| `hr : 2r < n(3n+1)` | bleibt Voraussetzung von `not_isSymmSq_genAlgSq`; für r ≤ n² + 3n − 3 folgt sie mit `nlinarith` |

**Probe für Etappe 4** (nicht im PR, nur lokal übersetzt). Diese Wegwerf-Datei, die `YangBounds.SquareGeneric` importiert, wird angenommen:

```lean
example {K : Type} [Field K] {d r : ℕ} (alg : BilinearAlgorithm K (d + 1) 2 (d + 1) r)
    (hα : ∀ t, alg.alpha t ≠ 0) (hd : 4 ≤ d)
    (hr : r + 3 ≤ (d + 1) * (d + 1) + 3 * (d + 1)) : False := by
  have hS := isSymmSq_of_length (genAlgSq alg) (genSN1Sq alg hα) (genSN2Sq alg) hd hr
  refine not_isSymmSq_genAlgSq ?_ alg hS
  nlinarith
```

Die Teile greifen also ineinander. Für Etappe 4 fehlen nur noch drei Dinge:
- der Übergang zu `removeZeroAlpha`, damit `hα` gilt;
- die Übersetzung n = d + 1;
- `le_tensorRank_iff` und die Aussagen-Datei.

## Modulliste und Bau

`erkundung/n2n/lean/paket-quadrat-module.txt` ist um `SquareGeneric.lean` ergänzt. Am Workflow ist nichts geändert.

Lokal habe ich mit Lean `v4.36.0` und dem Mathlib-Cache gebaut und die Workflow-Schritte mit `.github/scripts/erkundung_pakete.py` nachgespielt, für alle vier Paketdateien:
- Bau erfolgreich, ohne Warnung in den Paketdateien;
- `sorry-check` ohne Befund;
- `AXIOM-SUMMARY|theorems=83|nonstandard=0`.

Die Dateien waren dafür nur zeitweise nach `lean/YangBounds/` kopiert und sind wieder entfernt. `lean/` ist unverändert.

## Nächste Etappe

Etappe 4, nach Bauplan §3.5. Sie besteht aus `SquareEnd.lean`:
- `square_bound_algorithm`, mit `removeZeroAlpha` und der Probe oben;
- die Übersetzung n = d + 1.

Dazu kommt die Aussagen-Datei `SquareStatements.lean` mit `square_rank_ge`, `square_rank_ge_algorithm` und `rank_five_two_five_ge`. Wenn es billig ist, kommt ein kurzes Korollar zum Abgleich mit `yang_theorem_two` dazu.
