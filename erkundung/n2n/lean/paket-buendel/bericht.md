Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht: Bündelsatz Yang + 1 für alle m ≥ n ≥ 4 in Lean (Erkundung)

Auftrag: `erkundung/n2n/auftrag-opus-lean-buendel-yang-plus-eins.md`.

## Lesestand

- Erster Commit, der die Auftragsdatei enthält: `4abfc7d94bb29d5f344404ab688e3111203f6182`
  („Ablage Lean Satz C, Ende Strang kleinste Dimension drei, Auftrag Buendelsatz“). Auf `main`
  kam er mit dem Merge `1e5cd23236822b0a3adfa447442cbb7ce581e3f4` (PR #1245) an.
- Mein Zweig `claude/wizardly-bohr-onzika` geht von `1e5cd23` ab. Zwischen `4abfc7d` und `1e5cd23`
  unterscheidet sich nur `erkundung/n2n/opus-gegenlesung-4210-rho7.md`. Diese Datei habe ich
  nicht gelesen.

## Gelesenes

Nur zum Nachschlagen von Namen, Signaturen, Importen und der Bauliste:

- `CLAUDE.md` (aus der Sitzung eingeblendet), die Auftragsdatei.
- `erkundung/n2n/lean/paket-rechteck/RectStatements.lean`, `RectSolution.lean`, Kopf und
  Importe von `RectEnd.lean` (dort `YangBounds.Rect.rectangle_rank_ge`, Zeilen 90–92).
- `erkundung/n2n/lean/paket-n4/N4Small.lean`, Zeilen 1–44 und 211–256 (`n4_rank_ge_six`,
  `section Generic`); `N4Large.lean`, Signatur von `n4_rank_ge` (Zeilen 231–233).
- `erkundung/n2n/lean/paket-425/C425End.lean` (ganz).
- `erkundung/n2n/lean/paket-quadrat/SquareEnd.lean`, nur die Importe.
- `lean/YangBounds/Gleich444.lean` (ganz). In `lean/YangBounds/Basic.lean` nur die Stelle von
  `def tensorRank` über `grep` gesucht.
- `lean/MatMulRank/Definitions.lean` (Kopf und Block der gemeinsamen Definitionen),
  `lean/MatMulRank/Solution.lean`, Zeilen 1–24 und 63–90 (`tensorRank_eq_yangBounds`).
- `lean/lakefile.toml`, `lean/lean-toolchain`.
- `.github/workflows/erkundung-n2n.yml`, `.github/scripts/erkundung_pakete.py`, die vier
  Baulisten `erkundung/n2n/lean/paket-*-module.txt`.

`STATUS.md`, `LOG.md`, `PROTOKOLL.md`, `versuche/`, `pruefvermerke/` und `archiv/` habe ich nicht
gelesen. Projektgedächtnis wurde mir nicht eingeblendet.

## Der Satz

`erkundung/n2n/lean/paket-buendel/BundleStatements.lean` (103 Zeilen) beginnt mit `module`. Er
hat genau die Importe von `MatMulRank/Definitions.lean` und deren Block der gemeinsamen
Definitionen zeichengleich, so wie `RectStatements.lean`. Beides habe ich mit `diff` geprüft.
Danach kommt der Satzkopf mit `sorry`:

```lean
namespace MatMulRank

theorem yang_plus_one_all (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m := by
  sorry
```

Hier ist `tensorRank` die `sInf`-Definition `MatMulRank.tensorRank`, dieselbe wie in
`RectStatements.lean`. Der Kommentar der Datei sagt, was der Satz aussagt: über jedem Körper
gilt für alle `4 ≤ n ≤ m` die Schranke `(n + 2) m + n − 2 ≤ R_K(⟨n,2,m⟩)`, also eins mehr als
Yangs `(n + 2) m + (n − 3)`. Er nennt auch die Grenzen der Aussage: Tensorrang, nur `m ≥ n` und
natürliche Subtraktion, die hier nicht abschneidet.

`erkundung/n2n/lean/paket-buendel/BundleSolution.lean` beginnt mit `module`. Der Satzkopf ist
zeichengleich mit dem der Aussagen-Datei (mit `diff` geprüft). Der Beweis setzt nur vorhandene
Sätze zusammen:

| Fall | Satz | Definition von `tensorRank` |
| --- | --- | --- |
| `n ≥ 5` | `MatMulRank.rectangle_rank_ge` (`RectSolution.lean`) | `MatMulRank` |
| `n = 4`, `m ≥ 6` | `YangBounds.N4.n4_rank_ge_six` (`N4Small.lean`), `6m + 2` | `YangBounds` |
| `n = 4`, `m = 5` | `YangBounds.C425.n425_rank_ge_final` (`C425End.lean`), `32` | `YangBounds` |
| `n = 4`, `m = 4` | `YangBounds.Gleich444.rank_four_two_four_eq_26` (`Gleich444.lean`), `26` | `YangBounds` |

Für `n = 4` gilt `(4 + 2) m + 4 − 2 = 6m + 2`, bei `m = 5` also 32 und bei `m = 4` also 26. Den
Rest erledigt jeweils `omega`. Die Fallunterscheidung läuft über `Nat.lt_or_ge`. `sorry`,
`native_decide` und eigene Axiome kommen nicht vor.

## Die Brücke

Die vier Sätze benutzen **nicht** dieselbe Definition:

- `MatMulRank.rectangle_rank_ge` ist über `MatMulRank.tensorRank` formuliert
  (`MatMulRank/Definitions.lean`, als `sInf`).
- `n4_rank_ge_six`, `n425_rank_ge_final` und `rank_four_two_four_eq_26` liegen im Namensraum
  `YangBounds` und sind über `YangBounds.tensorRank` formuliert (`YangBounds/Basic.lean`, über
  `Nat.find`).

Eine neue Brücke war nicht nötig. Ich benutze die vorhandene Gleichung
`MatMulRank.tensorRank_eq_yangBounds` aus `lean/MatMulRank/Solution.lean`
(`tensorRank K n l m = YangBounds.tensorRank K n l m`). Über diese Gleichung geht auch
`RectSolution.lean`. Im Fall `n = 4` schreibt der Beweis das Ziel mit
`rw [tensorRank_eq_yangBounds]` um und wendet dann die drei `YangBounds`-Sätze an. Der Satz
steht im Namensraum `MatMulRank` und über `MatMulRank.tensorRank`, so wie die Sätze von
`RectStatements.lean`.

## Bau in Actions

Die Dateien hängen an der vorhandenen Bauliste `erkundung/n2n/lean/paket-425-module.txt`. Der
Workflow ist unverändert. Die Liste enthält schon `N4Small`, `C425End` und deren Abhängigkeiten.
Angehängt habe ich vier Zeilen mit einem Kommentar:

```
n2n/lean/paket-quadrat/SquareEnd.lean
n2n/lean/paket-rechteck/RectEnd.lean
n2n/lean/paket-rechteck/RectSolution.lean
n2n/lean/paket-buendel/BundleSolution.lean
```

`SquareEnd`, `RectEnd` und `RectSolution` stehen dort unverändert, als Abhängigkeiten von
`BundleSolution`. `Gleich444` und `MatMulRank.Solution` liegen im Hauptbaum `lean/` und werden
als Importe mitgebaut. `BundleStatements.lean` steht absichtlich nicht in der Liste, so wie
`RectStatements.lean` in `paket-rechteck-module.txt`: Die Datei enthält `sorry` und deklariert
denselben Namen wie die Lösungsdatei.

Lauf: Workflow „Lean build (erkundung n2n)“, Run `49544547964`, ausgelöst vom Pull Request. Kopf
des Zweigs war `a22198a`, gebaut wurde der Merge-Commit `a9a608dbe3b2ecb43fb8847b7c96c73f38c04e0d`.
Die Bauliste hatte den sha256 `e3c26a03001ee00b2fededdfa8c2ad9c9d1d9aaaf415e361b4469795dc2af79f`.
Toolchain `leanprover/lean4:v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Alle vier
Matrixjobs endeten mit `success`, auch der Job `paket-425`.

Ein vorher lokal gebautes `lake build YangBounds.BundleSolution` mit derselben Toolchain und
demselben Mathlib-Stand lief ebenfalls durch. Lokal habe ich außerdem
`BundleStatements.lean` mit `lake env lean` übersetzt: Es gab nur die Warnung
„declaration uses `sorry`“ für den Satzkopf (Zeile 99).

## `#print axioms` aus dem Lauf

Aus dem Log des Jobs `paket-425` (Run `49544547964`):

```
ℹ [18396/18397] Built YangBounds.BundleSolution (894ms)
info: YangBounds/BundleSolution.lean:74:0: 'MatMulRank.yang_plus_one_all' depends on axioms: [propext, Classical.choice, Quot.sound]
SORRY-COUNT|0
AXIOM-RESULT|YangBounds.BundleSolution|MatMulRank.yang_plus_one_all|propext,Classical.choice,Quot.sound|STANDARD
AXIOM-SUMMARY|theorems=1309|nonstandard=0
```

Der Scan meldet für `BundleSolution` außerdem vier Hilfssätze, die Lean selbst erzeugt hat
(`_private…yang_plus_one_all._proof_1_1` bis `_1_4`). Sie hängen an `propext` und `Quot.sound`,
einer zusätzlich an `Classical.choice`. Alle vier tragen das Ergebnis STANDARD.

## Abweichungen

- Die Bauliste `paket-425-module.txt` sagt im Kopf: „Jede Etappe des Pakets paket-425 ergänzt
  hier nur ihre eigenen Zeilen.“ Die angehängten Zeilen gehören zum Paket `paket-buendel`, nicht
  zu einer Etappe von `paket-425`. Ich habe sie trotzdem dort angehängt, weil der Auftrag eine
  vorhandene Bauliste verlangt, wenn das möglich ist, und weil nur diese Liste die Bausteine für
  n = 4 schon enthält. Eine eigene Liste `paket-buendel-module.txt` hätte eine Änderung am
  Workflow gebraucht (Matrixeintrag und Pfade).
- Der Satz `rank_four_two_four_eq_26` liegt zweimal vor: als
  `YangBounds.Gleich444.rank_four_two_four_eq_26` und als `MatMulRank.rank_four_two_four_eq_26`
  in `MatMulRank/Solution.lean`. Benutzt habe ich, wie im Auftrag genannt, die Fassung aus
  `Gleich444.lean`, und zwar über die Brücke.
- Das Installationsskript von elan scheiterte lokal am Proxy. Deshalb habe ich elan und die
  Toolchain v4.36.0 von den GitHub-Releases von Hand installiert. Der Mathlib-Cache kam über
  `lake exe cache get`. Am Repo ändert das nichts. Die beim lokalen Bau nach `lean/YangBounds/`
  kopierten Dateien habe ich wieder entfernt; sie sind nicht im Commit.
- Ich habe keine anderen Dateien geändert, keine Fremdmodelle angefragt und keine Subagenten
  benutzt. Die Arbeit dauerte deutlich weniger als eine Sitzungsstunde.
