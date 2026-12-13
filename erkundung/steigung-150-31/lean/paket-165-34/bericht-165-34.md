Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Schluss für die Untergrenze 165/34

## Auftrag und Lesestand

Auftrag außerhalb der Stufen: im bewegten Rahmen aus drei vorhandenen Zeilen die Steigung 165/34 schließen und über jeden Körper zurücktransportieren. Gelesen habe ich `CLAUDE.md` und die Dateien der Liste im Auftrag:

- `erkundung/codex-durchsicht-einreichungsplan.md`, Abschnitt „Warum die universelle Untergrenze steigt“. Die Datei liegt nicht auf `main`, sondern nur auf dem Zweig `codex/durchsicht-einreichungsplan` (offener Pull Request [Justus42/matmul-rank-n2m#1059](https://github.com/Justus42/matmul-rank-n2m/pull/1059)). Ich habe sie von dort gelesen, nicht übernommen.
- `erkundung/steigung-150-31/lean/paket-626-129/Slope626.lean`, `SlopePureLift.lean`
- `erkundung/steigung-150-31/lean/paket-558-115/SlopeBrentImage.lean`, `Slope558.lean`
- `lean/YangBounds/SlopeDimensions.lean`, `erkundung/steigung-bauplan/paket-c/SlopeDimensions.lean`

Für Typfragen (ℕ oder ℤ bei `aStar`, `pY`, `bE`, `qY`) und die Bauliste habe ich zusätzlich per `grep` die Definitionszeilen sowie `.github/workflows/erkundung-pakete.yml` und `.github/scripts/erkundung_pakete.py` angesehen.

## Geänderte und neue Dateien

- neu: `erkundung/steigung-150-31/lean/paket-165-34/Slope165.lean` (82 physische Zeilen, beginnt mit `module`, importiert nur `YangBounds.Slope626`)
- neu: dieser Bericht
- ergänzt am Ende: `erkundung/steigung-150-31/lean/paket-a9-module.txt` um die Zeilen `# Paket 165/34` und `steigung-150-31/lean/paket-165-34/Slope165.lean`

Unter `lean/`, `ergebnisse/` und `lit/` und an vorhandenen Dateien unter `erkundung/` ist sonst nichts geändert.

## Satzköpfe

```lean
namespace YangBounds.Slope.Brent
-- variable {k : Type u} [Field k] {m r : ℕ}
--   {alg : BilinearAlgorithm k 3 2 m r} {M : BilinearAlgorithm (RatFunc k) 3 2 m r}
theorem slope_165_moving (hm : Moves alg M) (hs : Scaled M) (hTwo : (2 : RatFunc k) = 0) :
    165 * m ≤ 34 * r

namespace YangBounds
theorem brent_length_165 {K : Type u} [Field K] {m r : ℕ}
    (alg : BilinearAlgorithm K 3 2 m r) (h : (2 : K) = 0) : 165 * m ≤ 34 * r

theorem lower_bound_slope_165_34 (K : Type u) [Field K] [CharP K 2] (m : ℕ) :
    165 * m ≤ 34 * tensorRank K 3 2 m

theorem lower_bound_slope_165_34_all (K : Type u) [Field K] (m : ℕ) :
    165 * m ≤ 34 * tensorRank K 3 2 m
```

`tensorRank` ist hier `YangBounds.tensorRank`. Die Argumente von `slope_165_moving` sind dieselben wie bei `slope_626_moving`.

## Beweisweg

`slope_165_moving` wählt wie `pure_slack` in `Slope626.lean` eine gute Richtung l = (1, t) und holt

- `h7 := brent_row_seven`: B + T + q ≤ 2y,
- `h11 := brent_row_eleven_pure`: 2s + 2p + B + a + 2T ≤ 6y,
- `h13 := quadratic_row_pure`: 4s ≤ 5B + 5v + q + p + 3T + a,
- `h1`, `h2` aus `slope_dimension_identities`,

mit B = `bE`, T = `finrank F (EE M)`, q = `qY`, p = `pY`, a = `aStar`, y = g + 2d. Nach `unfold x` liefert

```lean
linear_combination 5 * h7 + 20 * h11 + 5 * h13 - 40 * h1 - 12 * h2
```

die Zeile 30g + 15v + 260e + 100h + 15a + 30T + 35p ≤ 680r − 3300m. Mit `koszul_defects_nonneg` (v, g, e, h ≥ 0) und den ℕ-Werten a, T, p schließt `omega` auf 3300m ≤ 680r, also 165m ≤ 34r. Vor dem Schreiben habe ich die Kombination in Python als ganzzahligen Koeffizientenvergleich nachgerechnet; die Differenz zwischen Zielzeile und Kombination ist in allen dreizehn Größen null.

Der Rücktransport `brent_length_165` und `lower_bound_slope_165_34` ist Zeile für Zeile `brent_length_626` und `lower_bound_slope_626_129` mit dem neuen Lemma und den neuen Koeffizienten. `lower_bound_slope_165_34_all` unterscheidet wie `lower_bound_slope_626_129_all` nach (2 : K) = 0. Im anderen Fall folgt die Aussage mit `omega` aus `lower_bound_slope_1626_335`, da 1626 · 34 = 55284 ≥ 55275 = 165 · 335.

Der Zusatz zu R(34k) ≥ 165k + 1 ist nach Auftrag nicht bearbeitet.

## Lauf und Axiome

Workflow „Lean build (erkundung packages paket-a9)“ (`.github/workflows/erkundung-pakete.yml`), manuell gestartet auf dem Zweig `claude/ecstatic-wozniak-rudihx`, Commit `00e613a3269f451755493ec0c8484b6b04701048`. Ergebnis: success, alle Schritte grün.

- Lauf: https://github.com/Justus42/matmul-rank-n2m/actions/runs/49099538127
- Job: https://github.com/Justus42/matmul-rank-n2m/actions/runs/49099538127/job/151034252035

Der Schritt „Copy the listed files“ meldet `paket-a9-module.txt:137 … paket-165-34/Slope165.lean → lean/YangBounds/Slope165.lean COPIED`. `YangBounds.Slope165` steht als letztes Modul in der Bauliste. Der Schritt „Build exactly the listed modules“ meldet `[18620/18651] Built YangBounds.Slope165 (2.4s)`, ohne Warnung zu dieser Datei. Der Schritt „No sorry in the listed modules“ ist grün. Die Datei enthält kein `sorry` und kein `native_decide`.

Ausgabe der `#print axioms`-Zeilen der Datei im Baulog:

```text
info: YangBounds/Slope165.lean:77:0: 'YangBounds.Slope.Brent.slope_165_moving' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/Slope165.lean:78:0: 'YangBounds.brent_length_165' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/Slope165.lean:79:0: 'YangBounds.lower_bound_slope_165_34' depends on axioms: [propext, Classical.choice, Quot.sound]
info: YangBounds/Slope165.lean:80:0: 'YangBounds.lower_bound_slope_165_34_all' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Die Axiomprüfung des Workflows über alle Sätze des Moduls (`AXIOM-MODULE|YangBounds.Slope165|7`) ergibt für alle sieben Einträge, darunter drei automatisch erzeugte Hilfsbeweise `_proof_1_1`, nur `propext, Classical.choice, Quot.sound` mit dem Urteil `STANDARD` des Skripts.

Der Endstand des Zweigs fügt diesem Commit nur den vorliegenden Bericht hinzu. `Slope165.lean` und die Bauliste sind dort byte-gleich. Der Pull Request ändert `paket-a9-module.txt` und löst damit denselben Workflow auf seinem Kopf erneut aus.

## Offene Punkte

- Die Herleitung des Abschnitts im Durchsichtsbericht liegt auf einem noch nicht gemergten Zweig. Die Lean-Datei hängt nicht von diesem Bericht ab, sondern nur von den vorhandenen Lemmata.
- Keine unabhängige Prüfung nach Abschnitt 5 des Protokolls. Der Bau in Actions zeigt nur, dass Lean die Datei annimmt.
