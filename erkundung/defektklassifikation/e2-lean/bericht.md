Außerhalb der Stufen, ungeprüft, kein Status.

# Quadratische Defektschranke aus der Brent-Kopplung

Die Fassung in `YangBounds.R328` verwendet `Scaled alg` und `|Y| = 2 · dim K′`. Für die quadratische Injektivität kommt `(2 : K) ≠ 0` hinzu. Die Dimensionsgleichheit für `Kpp alg` ist für diesen Beweis entbehrlich. [Brent-Kopplung, §§4–6](../brent-kopplung/chatgpt-brent-e2.md#4-neue-kopplung-an-die-brent-gleichungen-n1-und-n2) · [Prüfnotiz](../brent-kopplung/pruefnotiz.md)

## Aussagen

| Aussage | Name in `YangBounds.R328` | Stand |
|---|---|---|
| N1 | `e2_brent_n1` | Globale Gleichheit `∑ aᵢπ(jᵢ) = Θ(j)` auf `J30 alg` vollständig |
| N3 | `e2_brent_n3` | `π(aᵢh)(t) = −bᵢ(t)h(t)` für alle drei Zeilen und `t ∉ Yset alg` vollständig |
| E2 | `e2` | Mit der vorgegebenen Signatur und Zielraum `subP1 alg (Jspace alg)` vollständig |
| Korollar | `e2_kprime` | Abschätzung mit `finrank K (Kprime alg)` vollständig |
| Spezialisierung | `e2_m12` | `finrank K (f0N alg) ≤ 3` bei `m = 12` und `r = 59` unter denselben Annahmen vollständig |

- `d1` und die Kardinalitätsgleichung ergeben `Dsp alg = ⊥`. In N1 legen die Brent-Gruppen B2 und B3 beide Komponenten des Paars in `Kprime alg`. Auf `Yset alg` gilt `bᵢ = aᵢ b₀` und `Θ(j) = 0`. Damit verschwindet dort auch `Gmap`, und das Paar liegt in `Dsp alg`. Seine erste Komponente liefert N1.
- In N3 verschwindet `Fl` nach `d2` im Nullraum `Dsp alg`. Die beiden Richtungen liefern die Faktoren `c₁` und `c₂`, von denen außerhalb von `Yset alg` mindestens einer ungleich null ist. So folgt zuerst `piN alg h = −b₀h` auf diesem Komplement. Die Formel für die erste Komponente von `Fl` ergibt die beiden weiteren Zeilen.
- Der private Satz `e0_triple` ist als lokale Kopie aus `R328E0.lean` markiert. Er behält dessen Aussage bei und verwendet N3 für den Beweis. In E2 wird die quadratische Relation als symmetrische Matrix dargestellt. N1, N3 und das Vertauschen der Summationsindizes geben `2Θ(j) = 0` außerhalb von `Yset alg`. Auf `Yset alg` verschwindet `Θ(j)` direkt nach `decomp_gen`. Die Injektivität von `Θ` auf `J30 alg` ergibt `j = 0`, und `e0_triple` leert jede Zeile der Matrix. Damit ist die Auswertung der sechs Monome aus `(Fin 6 → f0N alg)` injektiv.
- Die Inklusion `subP1 alg (Jspace alg) ≤ Kprime alg` gibt das erste Korollar. Der vorhandene Satz `K327.decomp_finrank_Kprime` formuliert die Rangrechnung additiv als `finrank K (Kprime alg) + 3 * m = r`. Bei `m = 12`, `r = 59` folgt `dim K′ = 23` und damit die Schranke `6 * dim f₀(N) ≤ 23`. [R328E2.lean](R328E2.lean)

## Lean-Lauf

Grundlage war `main` bei `6c23e1113d77e1f78c2a68a484548dce06eecd78`. Die Befehle liefen aus `lean/` in der separaten Projektkopie. `../erkundung` dort verweist auf den Arbeitscheckout. In diesem Checkout bestätigte `git diff --exit-code c7bae481c806ca2b8b084131e9116aa0ae4fee30 origin/main -- lean` mit Exitcode `0` die Übereinstimmung der Basisdateien unter `lean/`. Die abschließenden Bytevergleiche von `lakefile.toml` und `lake-manifest.json` mit dem Arbeitscheckout endeten jeweils mit Exitcode `0`.

- `lake env lean --version` endete mit Exitcode `0` und meldete `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`.
- `git -C .lake/packages/mathlib rev-parse HEAD` und `git -C .lake/packages/mathlib describe --tags --exact-match HEAD` endeten jeweils mit Exitcode `0`. Mathlib war auf `v4.36.0` bei `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` ausgecheckt.
- `lake build +YangBounds.R328D` endete mit Exitcode `0`.

Alle vier folgenden Befehle endeten mit Exitcode `0`. Original und Kopie haben SHA-256 `68712b285d030019de819ec4905266b311c730000f1ed32647828651d444d3b8`.

```sh
cp ../erkundung/defektklassifikation/e2-lean/R328E2.lean YangBounds/
cmp ../erkundung/defektklassifikation/e2-lean/R328E2.lean YangBounds/R328E2.lean
sha256sum ../erkundung/defektklassifikation/e2-lean/R328E2.lean YangBounds/R328E2.lean
lake env lean YangBounds/R328E2.lean
```

Vollständige Ausgabe des Dateilaufs mit den fünf `#print axioms`-Anweisungen.

```text
'YangBounds.R328.e2_brent_n1' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.R328.e2_brent_n3' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.R328.e2' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.R328.e2_kprime' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.R328.e2_m12' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die Datei enthält kein `sorry`, kein `native_decide` und keine neuen Axiome.

## Nicht ausgeführt

Vollständiger Projektbau, separater GitHub-Actions-Lauf, Zweitlauf mit `leanchecker`, numerische Gegenproben und dauerhafte Einbindung in das Lake-Projekt.
