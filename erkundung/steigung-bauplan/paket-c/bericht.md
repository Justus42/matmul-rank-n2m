Außerhalb der Stufen, ungeprüft, kein Status.

# Dimensionsrechnung unter (SC)

Die Aussagen gelten für `M : BilinearAlgorithm F 3 2 m r` über jedem Körper `F` mit `hs : Scaled M`. Alle Tabellengrößen aus dem Bauplan sind in `ℤ` definiert. Die additive Dimensionsgleichung von S-07 bleibt in `ℕ`. [Bauplan, Abschnitte 5 und 6](../bauplan.md#dimensionsrechnung-allein-aus-sc)

`g`, `d` und S-07 (`syzygy_dimension` samt privatem Hilfssatz `syzygy_span_le`) sind wörtlich übernommen. Die betreffenden Blöcke tragen den Vermerk „Kopie aus Paket D, bei der Integration zu entfernen". [SlopeErrorSpace.lean](../paket-d/SlopeErrorSpace.lean)

## Aussagen

| Aussage | Name in `YangBounds.Slope` | Stand |
|---|---|---|
| S-07 | `syzygy_dimension` | Kopie aus Paket D, bei der Integration zu entfernen |
| S-09 | `slope_dimension_identities` | Beide Gleichungen formalisiert |
| S-08 | `koszul_defects_nonneg` | Alle fünf Ungleichungen formalisiert |
| Folgerung aus S-09 und S-08 | `g_add_two_d_le_x` | `g M + 2 * d M ≤ x M` als eigener Satz formalisiert |

S-09 setzt die Definitionen in beide Gleichungen ein. Für die lineare Ganzzahlarithmetik genügen `dim K′ + 3m = r` aus `K327.decomp_finrank_Kprime` und `dim J³₀ + dim S = 3m` aus S-07. Die Folgerung nutzt die erste Gleichung und die Nichtnegativität von `v`, `e` und `hStar`.

In S-08 liefert `Fam.famV0_V0_le_f0N` die Abschätzung für `v`. Die Inklusion aus S-07 liefert die für `g`, `Fam3.k1` die für `d`, und `S8.kpp_dim_bound_alg` liefert direkt die für `e`. Für `hStar` legt `Fam.delta_props` das Bild der Koszul-Abbildung auf `D_N³` in `J30 M`. Dazu kommen `Fam.famV0_finrank_ker_le` für die Kerndimension und `Fam3.j30_finrank_cube` für die Quelldimension. Rang-Nullität gibt `3n ≤ ρ + s`. [SlopeDimensions.lean](SlopeDimensions.lean)

## Lean-Lauf

Der Lauf erfolgte aus `lean/` in einer separaten Kopie von `main` bei `c7bae481c806ca2b8b084131e9116aa0ae4fee30` mit der unten genannten Paketdatei. `lakefile.toml` und `lake-manifest.json` waren bytegleich mit den Dateien in `main`.

- `lake env lean --version` endete mit Exitcode `0` und meldete `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.
- Mathlib war auf `v4.36.0` (`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`) ausgecheckt. Das entspricht dem Manifest.
- `lake build +YangBounds.Fam3J30 +YangBounds.Fam3K1 +YangBounds.FamV0` endete mit Exitcode `0` und meldete Linterwarnungen in Bestandsdateien.

Der abschließende Dateilauf endete mit Exitcode `0`.

```sh
lake env lean ../erkundung/steigung-bauplan/paket-c/SlopeDimensions.lean
```

Vollständige Ausgabe der `#print axioms`-Anweisungen.

```text
'YangBounds.Slope.syzygy_dimension' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.slope_dimension_identities' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.koszul_defects_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.Slope.g_add_two_d_le_x' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die Datei enthält kein `sorry`, kein `native_decide` und keine neuen Axiome.

## Nicht ausgeführt

Vollständiger Projektbau, separater GitHub-Actions-Lauf für die Paketdatei, Comparator, Zweitlauf mit `leanchecker` und Integration der Pakete C und D in das Lake-Projekt.
