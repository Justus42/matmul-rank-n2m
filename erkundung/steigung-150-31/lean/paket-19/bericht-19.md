Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu Lean-Paket 19: Bündelsatz Yang + 1 ab m = 12 und Steigung 1647/340

**übernommen (Quelle)** — Grundlagen:
- Auftrag: `erkundung/steigung-150-31/auftrag-lean-paket-19-buendel.md`.
- Vorarbeit: `erkundung/stufe14-vorbereitung.md`, §1 bis §3.
- Zweig: `ccr-554fb14a-gdmvnh` von `main` (`ed265de`).
- Vorlagen: `lean/MatMulRank/Challenge328.lean`, `ChallengeFamily.lean`, `SolutionFamily.lean`, `ChallengeFamily3.lean`, `SolutionFamily3.lean`. Dazu Paket 18 (Bericht, Challenge, Solution), `paket-17/bericht-17.md` und `paket-14/bericht-14.md` mit Kopierliste und Build.
- Aus den Paketen 12, 14, 15 und 16 habe ich nur die Kopfsätze der verwendeten Sätze und die `import`-Zeilen gelesen.
- In `versuche/` liegt nichts zu diesem Gegenstand.
- Keine Subagenten, keine Fremdmodelle.

## Ergebnis

**hergeleitet (Prosa)** — Alle vier Ziele sind umgesetzt:
- Der Bündelsatz `MatMulRank.yang_plus_one_from_twelve` und die beiden Sätze der Aussagen-Datei bauen ohne `sorry`.
- Ihre Axiome sind `[propext, Classical.choice, Quot.sound]`.
- Die Aussagen von Challenge, Solution und einer zweiten, unabhängig getippten Fassung stimmen nach `cmp` überein.
- Der Import-Abschluss stimmt mit §3 der Vorarbeit überein: 26 Dateien unter `erkundung/` außerhalb von Paket 19, davon 17 aus der Kette und 9 neue.

Nicht ausgeführt habe ich das Werkzeug `comparator` selbst. Das steht unter „Offen“.

## Dateien

**übernommen (Quelle)** — Pfade relativ zu `erkundung/steigung-150-31/lean/paket-19/`.

| Datei | Modul beim Bau | Zeilen | Inhalt |
|---|---|---|---|
| `YangPlusOneBundle.lean` | `MatMulRank.YangPlusOneBundle` | 76 | Bündelsatz, Fallunterscheidung nach `m % 5` |
| `ChallengeBundle.lean` | `MatMulRank.ChallengeBundle` | 110 | Aussagen-Datei, importiert nur Mathlib, zwei `sorry` |
| `SolutionBundle.lean` | `MatMulRank.SolutionBundle` | 47 | Lösung beider Aussagen |
| `comparatorBundle.json` | — | 6 | Comparator-Konfiguration mit beiden Namen in `theorem_names` |
| `bericht-19.md` | — | | dieser Bericht |

Inhalt von `comparatorBundle.json`:

```json
{
  "challenge_module": "MatMulRank.ChallengeBundle",
  "solution_module": "MatMulRank.SolutionBundle",
  "theorem_names": ["MatMulRank.rank_three_two_yang_plus_one", "MatMulRank.rank_three_two_slope_1647_340"],
  "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"]
}
```

Die Felder und ihre Reihenfolge folgen `lean/comparatorFamily3.json`.

## Sätze mit Datei und Zeile

**übernommen (Quelle)** — Alle Sätze liegen im Namensraum `MatMulRank` und sind über `MatMulRank.tensorRank` aus `lean/MatMulRank/Definitions.lean` formuliert.

| Satz | Datei:Zeile | Aussage |
|---|---|---|
| `yang_plus_one_from_twelve` | `YangPlusOneBundle.lean:46` | `(K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) : 24 * m + 7 ≤ 5 * tensorRank K 3 2 m` |
| `rank_three_two_yang_plus_one` | `ChallengeBundle.lean:99`, `SolutionBundle.lean:33` | wie oben |
| `rank_three_two_slope_1647_340` | `ChallengeBundle.lean:106`, `SolutionBundle.lean:39` | `(K : Type u) [Field K] (m : ℕ) : 1647 * m ≤ 340 * tensorRank K 3 2 m` |

**übernommen (Quelle)** — Benutzte Sätze, je mit Fundstelle:

| `m % 5` | Werte von `m` | Satz | Fundstelle |
|---|---|---|---|
| 0 | 15 | `YangBounds.lower_bound_yang_plus_one_fifteen` | `paket-15/SlopeFifteen.lean:1419` |
| 0 | 20, 25, … | `YangBounds.lower_bound_yang_plus_one_seventeen_all` | `paket-14/SlopeTwentyOne.lean:902` |
| 1 | 16 | `YangBounds.lower_bound_yang_plus_one_sixteen_any` | `paket-16/SlopeSixteenCharTwoWzeroR1.lean:1135` |
| 1 | 21, 26, … | `YangBounds.lower_bound_yang_plus_one_seventeen_all` | `paket-14/SlopeTwentyOne.lean:902` |
| 2 | 12, 17, 22, … | `MatMulRank.lower_bound_family` (B-036) | `lean/MatMulRank/SolutionFamily.lean` |
| 3 | 13, 18, 23, … | `MatMulRank.lower_bound_family3` (B-037) | `lean/MatMulRank/SolutionFamily3.lean` |
| 4 | 14, 19, 24, … | `YangBounds.lower_bound_yang_plus_one_four_mod_five` | `paket-12/YangPlusOneAnyChar.lean:92` |
| Steigung | alle `m` | `YangBounds.lower_bound_slope_1647_340` | `paket-18/SlopePairSpace.lean:700` |

`YangBounds.lower_bound_yang_plus_one_small_any` (Paket 12, m = 12 und 13) wird nicht benutzt. B-036 und B-037 decken diese Werte ab.

## Beweis des Bündelsatzes

**hergeleitet (Prosa)** — `omega` liefert die fünf Fälle `m % 5 = 0, …, 4`:
- **`m % 5 = 0`:** Wegen `m ≥ 12` gilt `m = 15` oder `m ≥ 20 ≥ 17`. Nach `rw [tensorRank_eq_yangBounds]` greift für `m = 15` der Satz aus Paket 15 (nach `subst` wörtlich das Ziel), sonst `…_seventeen_all` mit `Or.inl`.
- **`m % 5 = 1`:** `m = 16` oder `m ≥ 21`. Ebenso, mit dem Satz aus Paket 16 und `…_seventeen_all` mit `Or.inr`.
- **`m % 5 = 2`:** `m = 5k + 2` mit `k = m / 5 ≥ 2`. `lower_bound_family K k` liefert `24k + 11 ≤ R`. Mit `24(5k + 2) + 7 = 5(24k + 11)` schließt `omega`.
- **`m % 5 = 3`:** `m = 5k + 3` mit `k ≥ 2`. `lower_bound_family3 K k` liefert `24k + 16 ≤ R`. Mit `24(5k + 3) + 7 = 120k + 79 ≤ 120k + 80 = 5(24k + 16)` schließt `omega`.
- **`m % 5 = 4`:** `m ≥ 14`, Satz aus Paket 12.

`omega` behandelt `tensorRank K 3 2 m` dabei als Atom. Der Beweis baute im ersten Lauf.

## Einbindung von B-036 und B-037

**hergeleitet (Prosa)** — Entscheidung:
- Der Bündelsatz steht im Namensraum `MatMulRank` und ist über `MatMulRank.tensorRank` formuliert.
- Er benutzt B-036 und B-037 so, wie sie in `lean/MatMulRank/SolutionFamily.lean` und `SolutionFamily3.lean` stehen, also die registrierten Sätze `MatMulRank.lower_bound_family` und `MatMulRank.lower_bound_family3`. Dafür importiert er die beiden Solution-Module.
- Die übrigen Fälle sind über `YangBounds.tensorRank` formuliert. Sie werden mit `rw [tensorRank_eq_yangBounds]` (`lean/MatMulRank/Solution.lean:63`) übertragen, wie in jeder Solution-Datei des Hauptbaums.
- Keine Datei unter `lean/` wird geändert. Die Challenge-Dateien `ChallengeFamily*` werden nicht importiert, sonst kämen dieselben Namen doppelt vor.
- `SolutionBundle.lean` importiert `MatMulRank.YangPlusOneBundle` und `YangBounds.SlopePairSpace`. Es importiert nicht `paket-18/SolutionSlope1647340.lean`, weil diese Datei denselben Namen `MatMulRank.rank_three_two_slope_1647_340` deklariert.

**offen** — Die Alternative wäre ein Bündelsatz im Namensraum `YangBounds` über `YangBounds.Fam.lower_bound_family` und `YangBounds.Fam3.lower_bound_family3`. Er bräuchte keinen Import von `MatMulRank`, beruht aber nicht wörtlich auf den registrierten Sätzen. Welche Form Stufe 14 portiert, entscheidet der Bauplan.

## Build

**übernommen (Quelle)** — Umgebung:
- `Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`
- `Lake version 5.0.0-src+611c117 (Lean version 4.36.0)`
- Mathlib wie in `lean/lake-manifest.json`. `lakefile.toml` und `lake-manifest.json` blieben unverändert.

`elan toolchain install` scheiterte mit 403 an `release.lean-lang.org`. Wie in Paket 18 lud ich deshalb `lean-4.36.0-linux.tar.zst` von der GitHub-Release-Seite, entpackte es mit Python-`zstandard` und band es mit `elan toolchain link` ein. `lake exe cache get` lief in 60 s.

**übernommen (Quelle)** — Nur für die Läufe kopierte ich nach `lean/`:
- die 17 Abhängigkeiten bis Paket 17 nach der Kopierliste von Bericht 14 und 18, mit `paket-f/SlopeDimensionsIntegrated.lean → YangBounds/SlopeDimensions.lean`, und `paket-17/SlopeKappa.lean`;
- die 9 neuen Dateien nach `lean/YangBounds/` unter gleichem Namen:
  - `paket-12/YangPlusOneAnyChar.lean`
  - `paket-15/SlopeFifteen.lean`
  - aus `paket-16/`: `SlopeSixteen.lean`, `SlopeSixteenCharTwo.lean`, `SlopeSixteenCharTwoClose.lean`, `SlopeSixteenCharTwoYline.lean`, `SlopeSixteenCharTwoWzero.lean`, `SlopeSixteenCharTwoWzeroR1.lean`
  - `paket-18/SlopePairSpace.lean`
- die drei Lean-Dateien aus Paket 19 nach `lean/MatMulRank/`.

Keine der Zieldateien gab es vorher. Nach den Läufen habe ich alle 29 Kopien mit `cmp` gegen ihre Quellen geprüft (alle gleich) und gelöscht. Danach zeigte `git status --porcelain` nur `?? erkundung/steigung-150-31/lean/paket-19/`.

| Befehl (in `lean/`) | Exitcode | Dauer (real) |
|---|---|---|
| `lake exe cache get` | 0 | 60 s |
| `timeout 1700 lake build YangBounds.SlopePairSpace YangBounds.SlopeSixteenCharTwoWzeroR1 YangBounds.SlopeFifteen YangBounds.YangPlusOneAnyChar MatMulRank.SolutionFamily MatMulRank.SolutionFamily3` | 0 | 3 min 45 s |
| `timeout 1700 lake build MatMulRank.YangPlusOneBundle MatMulRank.SolutionBundle MatMulRank.ChallengeBundle` (vorher `.lake/build/{lib/lean,ir}/MatMulRank/{YangPlusOneBundle,SolutionBundle,ChallengeBundle}.*` gelöscht) | 0 | 4,4 s |
| `lake env lean <Notiz>/CheckChallenge.lean` | 0 | 1,7 s |
| `lake env lean <Notiz>/CheckSolution.lean` | 0 | 2,4 s |
| `lake env lean <Notiz>/RetypedBundle.lean` | 0 | 1,8 s |
| `lake env lean <Notiz>/ProbeBundle.lean` | 0 | 2,1 s |
| `lake env lean <Notiz>/ImportClosure.lean` | 0 | 2,0 s |

`<Notiz>` ist der Notizordner der Sitzung außerhalb des Repos.

**übernommen (Quelle)** — Im ersten Bau wurden alle 26 kopierten Module neu übersetzt, darunter `Built YangBounds.SlopeSixteen (24s)` als längstes. Schluss der Ausgabe des zweiten Baus:

```
⚠ [5498/5503] Built MatMulRank.ChallengeBundle (890ms)
warning: MatMulRank/ChallengeBundle.lean:99:8: declaration uses `sorry`
warning: MatMulRank/ChallengeBundle.lean:106:8: declaration uses `sorry`
ℹ [5500/5503] Built MatMulRank.YangPlusOneBundle (1.4s)
info: MatMulRank/YangPlusOneBundle.lean:76:0: 'MatMulRank.yang_plus_one_from_twelve' depends on axioms: [propext, Classical.choice, Quot.sound]
ℹ [5502/5503] Built MatMulRank.SolutionBundle (1.1s)
info: MatMulRank/SolutionBundle.lean:46:0: 'MatMulRank.rank_three_two_yang_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]
info: MatMulRank/SolutionBundle.lean:47:0: 'MatMulRank.rank_three_two_slope_1647_340' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (5503 jobs).
```

**übernommen (Quelle)** — Warnungen und `sorry`:
- Zu `YangPlusOneBundle.lean` und `SolutionBundle.lean` gibt es keine Warnung.
- Die übrigen Warnungen der Bau-Ausgabe (Linter, veraltete Namen) betreffen Dateien des Hauptbaums und die kopierten Dateien der früheren Pakete.
- `grep -nE "sorry|admit|native_decide|^axiom|opaque"` auf `YangPlusOneBundle.lean` und `SolutionBundle.lean` trifft nur den Kommentar in `SolutionBundle.lean:24` („This file has no `sorry` of its own“). Ein `sorry` außerhalb der Aussagen-Datei gibt es nicht.
- Die Aussagen-Datei enthält wie vorgesehen genau zwei `sorry` (Zeilen 101 und 108).

## Axiome

**übernommen (Quelle)** — `#print axioms` in der Bau-Ausgabe (siehe oben) und in der Probe:

```
'MatMulRank.yang_plus_one_from_twelve' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_yang_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_slope_1647_340' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Aussagen-Abgleich mit `cmp`

**übernommen (Quelle)** — Ich habe drei kleine Dateien im Notizordner je einzeln mit `lake env lean` übersetzt. Jede gibt `#check` für beide Namen aus:
- `CheckChallenge.lean`: `import MatMulRank.ChallengeBundle`, dann die beiden `#check`.
- `CheckSolution.lean`: `import MatMulRank.SolutionBundle`, dann die beiden `#check`.
- `RetypedBundle.lean`: die zweite, unabhängig getippte Fassung. Sie importiert nur `MatMulRank.Definitions` aus dem Hauptbaum und tippt beide Aussagen aus §1 der Vorarbeit neu, in der Reihenfolge der Vorarbeit, ohne Kopie aus der Challenge:

```lean
import MatMulRank.Definitions

namespace MatMulRank

universe u

theorem rank_three_two_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * tensorRank K 3 2 m := by
  sorry

theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m := by
  sorry

end MatMulRank

#check MatMulRank.rank_three_two_yang_plus_one
#check MatMulRank.rank_three_two_slope_1647_340
```

Aus der Ausgabe von `RetypedBundle.lean` habe ich die beiden Zeilen `declaration uses 'sorry'` gestrichen. Die Ausgabe von `CheckChallenge.lean` enthält keine solche Zeile, weil die Warnung beim Import nicht wiederholt wird.

| Vergleich | `cmp`-Exitcode |
|---|---|
| Challenge gegen Solution | 0 |
| Challenge gegen zweite Fassung | 0 |
| Solution gegen zweite Fassung | 0 |

Gemeinsame Ausgabe (SHA-256 `7eced9d741ee78a40d0b568a396558a7669fc6fc83e0933cecc5ead517cd2e8c`):

```
MatMulRank.rank_three_two_yang_plus_one.{u} (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
  24 * m + 7 ≤ 5 * MatMulRank.tensorRank K 3 2 m
MatMulRank.rank_three_two_slope_1647_340.{u} (K : Type u) [Field K] (m : ℕ) :
  1647 * m ≤ 340 * MatMulRank.tensorRank K 3 2 m
```

**übernommen (Quelle)** — Gemeinsamer Definitionsblock:
- Der Block von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS` (33 Zeilen) in `ChallengeBundle.lean` ist bytegleich mit `lean/MatMulRank/Challenge.lean`, `lean/MatMulRank/Definitions.lean`, `lean/MatMulRank/Challenge328.lean` und `paket-18/ChallengeSlope1647340.lean` (`cmp`, je Exitcode 0).
- SHA-256 des Blocks ohne abschließenden Zeilenumbruch: `7403d8085c34213b33f9d9bd588a82d5aa64f251f2281188fb47f7e4035967de`, wie in den Berichten 14, 17 und 18.
- Ich habe den Block per Skript aus `Challenge328.lean` übernommen, nicht von Hand getippt.

## Probe über ZMod 2 und ZMod 3

**übernommen (Quelle)** — `ProbeBundle.lean` lag im Notizordner. Inhalt:
- `import MatMulRank.SolutionBundle`, `import Mathlib.Algebra.Field.ZMod`;
- `example : (2 : ZMod 2) = 0 := rfl`;
- `example`: beide Sätze für `ZMod 2` und für `ZMod 3`, mit allgemeinem `m`;
- `example`: Yang + 1 über `ZMod 2` für `m = 12, 13, 14, 15, 16`, also je ein Wert pro Restklasse;
- `example : 77 ≤ MatMulRank.tensorRank (ZMod 3) 3 2 16`, aus Yang + 1 mit `omega`;
- `#check` der vier Instanzen und `#print axioms` beider Sätze.

Exitcode 0, ohne `error`, `warning` und `sorry`. SHA-256 der Probe: `bb62e5ab636f1f63349a5bbca12c967cb1ae903841fcc826fbda3e2974bfc96c`. Ausgabe:

```
MatMulRank.rank_three_two_yang_plus_one
  (ZMod 2) : ∀ (m : ℕ), 12 ≤ m → 24 * m + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 2) 3 2 m
MatMulRank.rank_three_two_yang_plus_one
  (ZMod 3) : ∀ (m : ℕ), 12 ≤ m → 24 * m + 7 ≤ 5 * MatMulRank.tensorRank (ZMod 3) 3 2 m
MatMulRank.rank_three_two_slope_1647_340 (ZMod 2) : ∀ (m : ℕ), 1647 * m ≤ 340 * MatMulRank.tensorRank (ZMod 2) 3 2 m
MatMulRank.rank_three_two_slope_1647_340 (ZMod 3) : ∀ (m : ℕ), 1647 * m ≤ 340 * MatMulRank.tensorRank (ZMod 3) 3 2 m
'MatMulRank.rank_three_two_yang_plus_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatMulRank.rank_three_two_slope_1647_340' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Import-Abschluss

**übernommen (Quelle)** — Erzeugt mit Lean:
- `ImportClosure.lean` im Notizordner importiert `MatMulRank.SolutionBundle`.
- Es gibt per `run_cmd` jedes Modul aus `(← getEnv).header.moduleNames` aus, dessen Wurzel `YangBounds` oder `MatMulRank` ist.
- SHA-256 der Datei: `d4c66f171174ff11485f89f0ee78c4e3daac989dcab4298bf7b54471f7ad33fc`.
- Ergebnis: 114 Module.

Die Zuordnung Modul → Datei lief per Skript:
- Ist `lean/<Modul>.lean` in Git erfasst, ist das die Datei des Hauptbaums.
- Sonst ist die Datei eine Kopie. Ihre Quelle unter `erkundung/` habe ich über gleichen SHA-256 gesucht; jede Kopie hatte genau eine Quelle.

Gegenprobe: Eine zweite Rechnung aus den `import`-Zeilen der Dateien (Python, transitiv ab `MatMulRank.SolutionBundle`) ergab dieselben 114 Module.

**übernommen (Quelle)** — Ergebnis:
- **Paket 19:** 2 Module, `YangPlusOneBundle.lean` und `SolutionBundle.lean`. `ChallengeBundle.lean` gehört nicht zum Abschluss.
- **Weitere Dateien unter `erkundung/`:** 26 Dateien, unten aufgelistet.
- **Unter `lean/`:** 86 Dateien, darunter `MatMulRank/Definitions.lean`, `MatMulRank/Solution.lean`, `MatMulRank/SolutionFamily.lean`, `MatMulRank/SolutionFamily3.lean`, die Ketten `Fam*` und `Fam3*`, die `K327*`-Dateien, die Dateien zu ⟨4,2,4⟩ (`*444`), `YangN3*`, `YangN4*`, `R328Defs`, `R328D`, `R328Fasern`, `S4BedingterAusschluss`, `S8Kpp*`, `Basic`, `CeilBound`, `Statements`, `Upper3x2x6`, `Upper4x2x4`, `Lemma13Prime`.

Die 26 Dateien unter `erkundung/`, in der Reihenfolge der Lean-Ausgabe:

```
erkundung/steigung-bauplan/paket-d/SlopeErrorSpace.lean
erkundung/steigung-150-31/lean/paket-1/SlopeBrentFixed.lean
erkundung/steigung-bauplan/paket-a/SlopePolynomial.lean
erkundung/steigung-bauplan/paket-b/SlopeFrame.lean
erkundung/steigung-bauplan/paket-e/SlopeMovingRelations1.lean
erkundung/steigung-150-31/lean/paket-2/SlopeBrentMoving.lean
erkundung/steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean
erkundung/steigung-150-31/lean/paket-3/SlopeQuadratic.lean
erkundung/steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean
erkundung/steigung-150-31/lean/paket-6/SlopeFiberK52.lean
erkundung/steigung-150-31/lean/paket-11/SlopeHasse.lean
erkundung/steigung-150-31/lean/paket-5/SlopeGrowth.lean
erkundung/steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean
erkundung/steigung-150-31/lean/paket-12/YangPlusOneAnyChar.lean
erkundung/steigung-150-31/lean/paket-13/SlopeOmega.lean
erkundung/steigung-150-31/lean/paket-14/SlopeRestProfiles.lean
erkundung/steigung-150-31/lean/paket-14/SlopeTwentyOne.lean
erkundung/steigung-150-31/lean/paket-15/SlopeFifteen.lean
erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean
erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwo.lean
erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoClose.lean
erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoYline.lean
erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzero.lean
erkundung/steigung-150-31/lean/paket-16/SlopeSixteenCharTwoWzeroR1.lean
erkundung/steigung-150-31/lean/paket-17/SlopeKappa.lean
erkundung/steigung-150-31/lean/paket-18/SlopePairSpace.lean
```

**hergeleitet (Prosa)** — Vergleich mit §3 der Vorarbeit:
- Die Vorarbeit nennt 26 Dateien unter `erkundung/`, davon 17 aus der Kette der Stufe 13 und 9 neu zu portierende. Die Liste oben hat genau 26 Einträge.
- Die 9 neuen Dateien der Tabelle in §3 stehen alle darin: `YangPlusOneAnyChar`, `SlopeFifteen`, die sechs Dateien aus Paket 16 und `SlopePairSpace`.
- Die übrigen 17 sind genau die 17 Abhängigkeiten aus Bericht 18 (Kopierliste bis Paket 17).
- `*Probe.lean` aus Paket 16 und alle Challenge- und Solution-Dateien der Pakete 1 bis 18 kommen nicht vor, wie §3 sagt.
- Hinzu kommen die beiden neuen Dateien aus Paket 19.

**offen** — Ob die 17 Dateien zeichengleich mit den Dateien der Kette auf dem Sammelzweig `stufe13` sind, habe ich nicht geprüft. Der Auftrag nennt diesen Zweig nicht.

**offen** — Eine Abhängigkeit auf Ebene der Konstanten (welche Module die Beweisterme tatsächlich benutzen) ließ sich aus einer importierenden Datei nicht erzeugen. Unter dem Modulsystem sind die Beweisterme importierter Sätze dort nicht sichtbar; mein Versuch über `env.checked` fand nur die Module `MatMulRank.SolutionBundle` und `MatMulRank.Definitions`. Die Liste oben ist deshalb der Import-Abschluss, keine engere Auswahl.

## Prüfsummen (SHA-256)

```
3ea96a30ed3b8c584843500386e1914892040a25a2139e5d9156f1890887307b  erkundung/steigung-150-31/lean/paket-19/YangPlusOneBundle.lean
56465c5d7a8b077aa37edcf46316861dcb31265ea163dd38b404f19f9d730f2f  erkundung/steigung-150-31/lean/paket-19/ChallengeBundle.lean
42d286d3f295baf8fcfd10835c4245a0b64faf3484a8df3ca2b79a2a5ec94cc0  erkundung/steigung-150-31/lean/paket-19/SolutionBundle.lean
0801ba709b14552e37600df619d7f99f6050b3ec9600f47f15fc2057d3c1b2a2  erkundung/steigung-150-31/lean/paket-19/comparatorBundle.json
```

Probedateien im Notizordner, nicht im Repo:

```
362abca3eba103ae03062ba8ae4fa118a5b23333a05ea1ae1d084b25161ed4d1  CheckChallenge.lean
8f261b001f26786d14d40f38b595b0483a416d74ebc7dcddd31333c3d89ca849  CheckSolution.lean
4783a5ddbf82d970f73c944d162352f68fb2c472e3e9f0bababecd448f572036  RetypedBundle.lean
bb62e5ab636f1f63349a5bbca12c967cb1ae903841fcc826fbda3e2974bfc96c  ProbeBundle.lean
d4c66f171174ff11485f89f0ee78c4e3daac989dcab4298bf7b54471f7ad33fc  ImportClosure.lean
```

## Offen

**offen** — Diese Punkte bleiben:
- `comparator` selbst habe ich nicht ausgeführt. Geprüft sind nur die Gültigkeit der Konfiguration als JSON, der Abgleich der `#check`-Ausgaben und die Axiomzeilen.
- Die Aussagen-Datei verweist im Kopf auf `MatMulRank/Challenge328.lean` als Muster. Beim Bau lag sie als `MatMulRank/ChallengeBundle.lean` neben den Dateien des Hauptbaums. In Stufe 14 muss ihr Ort mit den Modulnamen `MatMulRank.ChallengeBundle`, `MatMulRank.SolutionBundle` und `MatMulRank.YangPlusOneBundle` in `comparatorBundle.json` zusammenpassen.
- Ob die Bündeldatei in Stufe 14 unter `MatMulRank` bleibt oder als `YangBounds`-Satz neu gefasst wird, ist eine Frage des Bauplans (siehe „Einbindung von B-036 und B-037“).

## Verbrauch

**übernommen (Quelle)** — Verbrauch:
- Keine Subagenten, keine Fremdmodell-Anfragen.
- Ein Block nach der Uhr des Containers, etwa 00:15 bis 00:35 UTC.
- Kein Lean-Lauf dauerte länger als 4 Minuten.
