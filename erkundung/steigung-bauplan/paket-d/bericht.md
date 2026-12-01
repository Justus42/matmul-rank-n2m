Außerhalb der Stufen, ungeprüft, kein Status.

# Gemeinsamer Fehlerraum

Für jedes bilineare Verfahren `M : BilinearAlgorithm F 3 2 m r` über einem beliebigen Körper `F` genügt (SC) für `dim E ≤ 3·(g+d)`. Die Signaturen kommen ohne (SN2), (FE), Modulstabilität von `Kpp M` und Charakteristikannahme aus. S-07 ist enthalten und liefert die in S-13 verwendete Gleichung `dim K″ − 3m = g + d`. Es gibt kein `sorry`, kein `native_decide` und keine neuen Axiome.

## Aussagen

| Aussage | Lean-Name in `YangBounds.Slope` | Ergebnis der Machbarkeitsprobe |
|---|---|---|
| S-10 | `projected_b_surjective` | fertig ohne `sorry` |
| S-12 | `error_projection_identity` | fertig ohne `sorry` |
| S-11 | `projected_c_span_bound` | fertig ohne `sorry` |
| S-07 | `syzygy_dimension` | fertig ohne `sorry` |
| S-13 | `error_space_dimension` | fertig ohne `sorry` |

S-12 bindet `i : Fin 2`. Die Indizes `0` und `1` wählen die Richtungen `![1, 0]` und `![0, 1]`, also `u₁` und `u₂`. `i.succ` ist der Zeilenindex von `c₁` bzw. `c₂` in `Fin 3`. `errorKappa M h` ist `piN M h − b₀ * h`. Die Dimensionsdifferenzen werden wie im Bauplan in `ℤ` gebildet. S-07 hat eine additive Dimensionsgleichung in `ℕ`.

## Beweisschritte

- **S-10.** Der erste Teil von `Fam.decomp_gen` zerlegt jeden Quotientenvertreter in `y + b₀ * x` mit `y ∈ K″` und `x ∈ K′`. Rang-Nullität für `B`, die Quotientendimension und `dim K′ + 3m = r` ergeben die Kerndimension.
- **S-12.** `R328.d2` liefert beide Komponenten in `K′`. Die zweite Komponente verschwindet unter `P`. Nach `Fam.brent_groups_gen` liegen `bᵢ * π(h)` und `b₀ * π(h)` in `K′`, also liegt `cᵢ * π(h) = bᵢ * π(h) − aᵢ * (b₀ * π(h))` in `K″`. Mit `b₀ * h = π(h) − κ(h)` ergibt sich das Minuszeichen.
- **S-11.** Sei `T = K′ + Θ(J³₀)`. Injektivität von `Θ` auf `J³₀` und Disjunktheit der Summanden liefern `dim T = dim K′ + dim J³₀`. Der erste Teil von `Fam3.k1` und `K327.decomp_mul_mem_Kpp` legen `T` in den Kern beider projizierten Multiplikationen mit `a₁` und `a₂`. Auf `K″` hat jede dieser Abbildungen daher Rang höchstens `d`. Für `cᵢJ ⊆ K″` verwendet die Datei direkt `ω₀ᵢJ ⊆ K″` aus dem letzten Teil von `Fam.decomp_gen` mit `a₀ = 1`. Ein Komplement `G₀` von `S` im Umgebungsraum liefert durch Schnitt mit `K′` ein Komplement `G` von `S` in `K′` der Dimension `g`. Aus `P(cᵢ aⱼ h) = P(aⱼ cᵢ h)` für `h ∈ J` folgt, dass beide Bilder von `S` in **derselben** Summe `P(a₁K″) + P(a₂K″)` liegen. Die beiden Bilder von `G` tragen höchstens `2g` weitere Dimensionen bei.
- **S-07.** Das Bild der Summenabbildung auf `cube J` ist `S = J + a₁J + a₂J`. Ihr Kern auf `cube J` ist `J30 M`. Rang-Nullität und `Fam3.j30_finrank_cube` mit `dim J = m` ergeben `dim J³₀ + dim S = 3m`. Die Inklusion `S ≤ K′` folgt aus den Brent-Gleichungen.
- **S-13.** S-12 legt `E` in `K′` und, da `κ(h) ∈ K′`, das Bild unter `B` in den Summenraum aus S-11. Rang-Nullität auf dem Urbild von `E` entlang der Einbettung `K′ ↪ Fʳ` beschränkt `dim E` durch `dim ker B + 2d + 2g`. Mit S-10 und S-07 ist dies `3(g+d)`.

## Endgültige Signaturen

Ausgabe der fünf `#check`-Anweisungen hinter dem Dateitext über `lake env lean --stdin` (Exitcode `0`).

```text
YangBounds.Slope.projected_b_surjective.{u} {F : Type u} [Field F] {m r : ℕ}
  (M : YangBounds.BilinearAlgorithm F 3 2 m r) (hs : YangBounds.K327.Scaled M) :
  Function.Surjective ⇑(YangBounds.Slope.B M) ∧
    ↑(Module.finrank F ↥(YangBounds.Slope.B M).ker) = ↑(Module.finrank F ↥(YangBounds.K327.Kpp M)) - 3 * ↑m
YangBounds.Slope.error_projection_identity.{u} {F : Type u} [Field F] {m r : ℕ}
  (M : YangBounds.BilinearAlgorithm F 3 2 m r) (hs : YangBounds.K327.Scaled M) (i : Fin 2)
  (h : ↥(YangBounds.S8.f0N M)) :
  (YangBounds.Slope.errorMap M i) h ∈ YangBounds.S4BedingterAusschluss.Kprime M ∧
    (YangBounds.Slope.P M) (YangBounds.S4BedingterAusschluss.bVec M 0 * (YangBounds.Slope.errorMap M i) h) =
      -(YangBounds.Slope.P M) (YangBounds.S4BedingterAusschluss.cVec M i.succ * YangBounds.Slope.errorKappa M h)
YangBounds.Slope.projected_c_span_bound.{u} {F : Type u} [Field F] {m r : ℕ}
  (M : YangBounds.BilinearAlgorithm F 3 2 m r) (hs : YangBounds.K327.Scaled M) :
  ↑(Module.finrank F
        ↥(YangBounds.Slope.image M (YangBounds.S4BedingterAusschluss.cVec M 1)
              (YangBounds.S4BedingterAusschluss.Kprime M) ⊔
            YangBounds.Slope.image M (YangBounds.S4BedingterAusschluss.cVec M 2)
              (YangBounds.S4BedingterAusschluss.Kprime M))) ≤
    2 * YangBounds.Slope.d M + 2 * YangBounds.Slope.g M
YangBounds.Slope.syzygy_dimension.{u} {F : Type u} [Field F] {m r : ℕ} (M : YangBounds.BilinearAlgorithm F 3 2 m r)
  (hs : YangBounds.K327.Scaled M) :
  YangBounds.Fam.subP1 M (YangBounds.S4BedingterAusschluss.Jspace M) ≤ YangBounds.S4BedingterAusschluss.Kprime M ∧
    Module.finrank F ↥(YangBounds.K327.J30 M) +
        Module.finrank F ↥(YangBounds.Fam.subP1 M (YangBounds.S4BedingterAusschluss.Jspace M)) =
      3 * m
YangBounds.Slope.error_space_dimension.{u} {F : Type u} [Field F] {m r : ℕ} (M : YangBounds.BilinearAlgorithm F 3 2 m r)
  (hs : YangBounds.K327.Scaled M) :
  ↑(Module.finrank F ↥(YangBounds.Slope.E M)) ≤ 3 * (YangBounds.Slope.g M + YangBounds.Slope.d M)
```

## Lean-Lauf

- Grundlage war `main` bei `612a497b31808ea064164fe6b4eda9aa2d79fb5c`.
- `lake env lean --version` meldete `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.
- Mathlib war auf `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` ausgecheckt. Die Revision entspricht `lean/lake-manifest.json`.
- Der gezielte Bau aus `lean/` mit `lake build +YangBounds.R328D +YangBounds.Fam3K1 +YangBounds.Fam3J30` endete mit Exitcode `0`. Er meldete Linterwarnungen in Bestandsdateien.

Befehl für die endgültige Datei aus `lean/` (Exitcode `0`, Ausgabe ausschließlich von `#print axioms`).

```sh
lake env lean ../erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean
```

```text
'YangBounds.Slope.projected_b_surjective' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.error_projection_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.projected_c_span_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.syzygy_dimension' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.error_space_dimension' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Gelesene Grundlagen

Abschnitte 2, 5 und 7 des [Bauplans](../bauplan.md), Schritt 7 der [Wegprüfung](../../astra-erweiterung-7/openrouter/wegpruefung-sol.md) und die sechs angeforderten Bestandsdateien unter `lean/YangBounds/`. Für die konkreten Typen und Beweisanschlüsse kamen die einschlägigen Definitionen in `R328Defs.lean`, `FamDefs.lean`, `K327Defs.lean` und `S4BedingterAusschluss.lean` sowie die Dimensionslemmata in `YangN3Teil3.lean` hinzu.

## Nicht ausgeführt

- Vollständiger Projektbau, GitHub-Actions-Prüflauf dieser Datei, Comparator, unabhängiger Aussagen-Abgleich und Zweitlauf mit `leanchecker`.
- Eigenständige Läufe der Taylor-Probe und der Aussagen-Datei aus dem Bauplan, numerische Tests an konkreten Verfahren und eine Gegenbeispielsuche.
- Die übrigen Pakete, die Konstruktion des bewegten Rahmens und die Steigungsschranke für den Tensorrang. Von Paket C wurde S-07 ausgeführt.
