Außerhalb der Stufen, ungeprüft, kein Status.

# Bewegter Rahmen über rationalen Funktionen

S-06 und S-05 sind fertig ohne `sorry`. Die Konstruktion gilt über jedem Körper `k` für jedes skalierte Ausgangsverfahren. S-06 verwendet `Moves` als Hypothese. S-05 liefert `Scaled M` und `Moves alg M` für dasselbe Verfahren `M`. Paket B benötigt Bestandsmodule und Mathlibs `RatFunc`, daher gibt es keinen Import von Paket A.

## Vertrag `Moves`

Hier ist `F = RatFunc k`, `z k = RatFunc.X`, `Acoeff` bzw. `Bcoeff` sind die mit `algebraMap k F` eingebetteten α-Spalten des Ausgangsverfahrens, und `shearedA alg i t = Acoeff alg i t + z k * Bcoeff alg i t`. `pCoeff` und `qCoeff` betten entsprechend die β-Koeffizienten aus Zeile null bzw. eins ein. Die fünf Felder sind Aussagen über das Paar `(alg, M)`. `Scaled M` steht als eigener Konjunkt in S-05. Die Referenz für alle Felder ist [Abschnitt 5, Konstruktion des Rahmens](../bauplan.md#konstruktion-des-rahmens).

| Feld von `Moves alg M` | Aussage in Lean | Stelle im Bauplan |
|---|---|---|
| `a0_ne_zero` | `∀ t : Fin r, shearedA alg 0 t ≠ 0` | S-05, Nichtnullheit von (A₀(z)(t)) |
| `a_eq` | `∀ (i : Fin 3) (t : Fin r), aVec M i t = shearedA alg i t / shearedA alg 0 t` | S-05, (aᵢ = Aᵢ(z)/A₀(z)) |
| `b_eq` | `∀ (i : Fin 3) (t : Fin r), bVec M i t = Bcoeff alg i t / shearedA alg 0 t` | S-05, (bᵢ = Bᵢ/A₀(z)) |
| `p_eq` | `∀ (j : Fin m) (t : Fin r), pVec M j t = pCoeff alg j t` | S-05, (p′ⱼ = pⱼ) |
| `q_eq` | `∀ (j : Fin m) (t : Fin r), qVec M j t = qCoeff alg j t - z k * pCoeff alg j t` | S-05, (q′ⱼ = qⱼ - z pⱼ) |

## Aussagen

| Aussage | Lean-Name in `YangBounds.Slope` | Stand |
|---|---|---|
| S-06 | `moving_frame_coordinates` | fertig ohne `sorry` |
| S-05 | `exists_moving_frame` | fertig ohne `sorry` |

- **S-06.** `Q` ist die lineare Abbildung (H ↦ qH - zpH), `pLinear` ist (H ↦ pH). Die Namen `π`, `Jspace` und `c` bezeichnen die vorhandenen Definitionen `Fam3.piJ`, `S4BedingterAusschluss.Jspace` und `S4BedingterAusschluss.cVec` für `M` über `F`. Mit `q_eq` stimmt `Q` nach `Fam3.jL_apply` mit `Fam3.jL M` überein. `Fam3.jL_injective` und `Fam3.range_jL` liefern Injektivität und Bild. `Moves.Q_mem` liefert das Zeugnis für den `Jspace`-Subtyp. `Fam3.piJ_eq` und `p_eq` geben `π(Q H) = p H`. Die letzte Gleichung ist eine Vektorgleichung, die koordinatenweise aus `a_eq`, `b_eq` und `a0_ne_zero` folgt.
- **S-05.** `BilinearAlgorithm.baseChange` hebt `alg` nach `F` an. `YangN3Teil2.changeBasis` verwendet `S = 1` und `T = !![1, z k; 0, 1]` mit Determinante eins. `T * !![1, -z k; 0, 1] = 1` stellt die Inverse explizit fest. `K327.apoints_change_unit` liefert die α-Einträge aus den Zeilen von `T`. Linksmultiplikation der β-Einheitsmatrizen mit `T⁻¹` liefert aus dessen Spalten die β-Einträge. Der Nenner `shearedA alg 0 t` ist das Bild eines Polynoms mit Auswertung eins bei null. Die Injektivität der Polynomeinbettung liefert (SN1) für das durch den Scherwechsel entstandene Verfahren. `K327.scaleAlg` normiert dessen α-Einträge, belässt β und skaliert die Ausgabekoeffizienten gegenläufig. `K327.scale_props` liefert (SC) für das Ergebnis. Der Satz bindet neben `Field k` nur `Scaled alg` als Voraussetzung.

## Endgültige Signaturen

Ausgabe der beiden `#check`-Anweisungen hinter dem Dateitext über `lake env lean --stdin` (Exitcode `0`). Der Existenzbinder `M` in S-05 hat den Typ `BilinearAlgorithm (RatFunc k) 3 2 m r`.

```text
YangBounds.Slope.moving_frame_coordinates.{u} {k : Type u} [Field k] {m r : ℕ}
  {alg : YangBounds.BilinearAlgorithm k 3 2 m r} {M : YangBounds.BilinearAlgorithm (RatFunc k) 3 2 m r}
  (hm : YangBounds.Slope.Moves alg M) :
  YangBounds.Slope.Q alg = YangBounds.Fam3.jL M ∧
    Function.Injective ⇑(YangBounds.Slope.Q alg) ∧
      (YangBounds.Slope.Q alg).range = YangBounds.Slope.Jspace M ∧
        (∀ (H : Fin m → RatFunc k),
            (YangBounds.Slope.π M) ⟨(YangBounds.Slope.Q alg) H, ⋯⟩ = (YangBounds.Slope.pLinear alg) H) ∧
          ∀ (i : Fin 3),
            YangBounds.Slope.shearedA alg 0 ^ 2 * YangBounds.Slope.c M i =
              YangBounds.Slope.Acoeff alg 0 * YangBounds.Slope.Bcoeff alg i -
                YangBounds.Slope.Acoeff alg i * YangBounds.Slope.Bcoeff alg 0
YangBounds.Slope.exists_moving_frame.{u} {k : Type u} [Field k] {m r : ℕ} (alg : YangBounds.BilinearAlgorithm k 3 2 m r)
  (hs : YangBounds.K327.Scaled alg) : ∃ M, YangBounds.K327.Scaled M ∧ YangBounds.Slope.Moves alg M
```

## Lean-Lauf

- Grundlage war `main` bei `9795598c371b833204a631ebbbdc9f7aea470911`.
- `lake env lean --version` meldete `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.
- Mathlib war auf `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` ausgecheckt. Die Revision entspricht `lean/lake-manifest.json`.
- Der gezielte Bau aus `lean/` mit `lake build +YangBounds.K327APoints +YangBounds.Fam3K3 +YangBounds.YangN3Teil1` endete mit Exitcode `0`. Er meldete Linterwarnungen in Bestandsdateien.

Befehl für die endgültige Datei aus `lean/` (Exitcode `0`, Ausgabe ausschließlich von `#print axioms`).

```sh
lake env lean ../erkundung/steigung-bauplan/paket-b/SlopeFrame.lean
```

```text
'YangBounds.Slope.moving_frame_coordinates' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.exists_moving_frame' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Gelesene Grundlagen

Abschnitte 3, 4 und 6 des Bauplans sowie Einleitung und Konstruktion des Rahmens in Abschnitt 5. Dazu der Modulkopf von Paket D und die einschlägigen Stellen zu Basiswechsel, Normalisierung und Koordinaten in `K327APoints.lean`, `K327Defs.lean`, `K327Scale.lean`, `Fam3K3.lean`, `YangN3Teil2.lean`, `YangN3Teil1.lean` und `S4BedingterAusschluss.lean`. [Bauplan](../bauplan.md) · [Modulmuster](../paket-d/SlopeErrorSpace.lean)

## Nicht ausgeführt

- Vollständiger Projektbau, GitHub-Actions-Prüflauf dieser Datei, Comparator, unabhängiger Aussagen-Abgleich und Zweitlauf mit `leanchecker`.
- Läufe an konkreten Verfahren oder konkreten Körpern und gemeinsamer Lauf mit Paket A oder D.
- Einbindung des Rahmens in die späteren Ableitungs- und Rangargumente.
