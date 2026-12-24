Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zu opus-lean-f2-induktion: Induktionsrahmen und Register (L-A, Paket J1)

- **Auftrag:** `erkundung/lean-machbarkeit/auftrag-opus-lean-f2-induktion.md`, führt Auftrag L-A aus `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` §6 aus (im Folgenden „Plan“).
- **Lesestand:** `d6afdc0`, der erste Commit auf `main`, der die Auftragsdatei enthält. Der Arbeitsbaum stand auf `b8fa516` (Merge von #2049, der `d6afdc0` enthält). Zwischen beiden ändert sich keine der gelesenen Dateien.
- **Autor:** Claude-Code-Sitzung (Opus).
- **Lieferung:** dieser Ordner `erkundung/char2-allgemein/lean/paket-f2-induktion/` mit
  - `F2Induction.lean` (Rahmen, Plan-Endsätze 1–3 und 6, dazu `s16_sixteen`),
  - `F2InductionLeaves.lean` (Plan-Endsätze 4 und 5 ohne `s16_sixteen`; die nach Plan §6 erlaubte zweite Datei),
  - `paket-f2-induktion-module.txt` (Bauliste),
  - diesem Bericht.
- **Ergebnis in einem Satz:** Alle Endsätze aus Plan §6 L-A stehen ohne `sorry`, `admit` oder `native_decide`. Beide Dateien bauen lokal mit Rückgabecode 0. `#print axioms` zeigt für jeden Satz nur `propext`, `Classical.choice` und `Quot.sound` (einige nur die ersten zwei und den dritten). Es gibt keinen Abbruch und deshalb keinen Eintrag unter `versuche/`.

## 1 Endsätze

Namensraum `YangBounds.F2Induction`. `R(m)` steht für `YangBounds.tensorRank (ZMod 2) 3 2 m`.

### 1.1 `F2Induction.lean` (leicht, fester Bezug für die Schrittpakete)

| Plan | Satz | Zeile | Aussage |
|---|---|---|---|
| 1 | `S16` | 45 | `5 * m ≤ R(m) + m / 16` |
| 1 | `NoSaving` | 48 | `5 * m ≤ R(m)` |
| 1 | `IH` | 51 | Struktur mit `low : ∀ j, 3 ≤ j → j < m → NoSaving j`, `one : 6 ≤ R(1)`, `two : 11 ≤ R(2)` |
| 1 | `Step` | 57 | `IH m → BilinearAlgorithm (ZMod 2) 3 2 m (5 * m - 1) → False` |
| 2 | `saving_le_one` | 80 | `(hm : m ≤ 17) : 5 * m ≤ R(m) + 1` |
| 3 | `no_saving_upto` | 102 | `(hM : M ≤ 17) (h1 : 6 ≤ R(1)) (h2 : 11 ≤ R(2)) (hstep : ∀ m, 10 ≤ m → m ≤ M → Step m) : ∀ m, 3 ≤ m → m ≤ M → NoSaving m` |
| 6 | `not_noSaving_sixteen` | 128 | `¬ NoSaving 16` |
| 5 | `s16_sixteen` | 152 | `S16 16` |

Hilfssätze und zusätzliche Wächter in derselben Datei:

| Satz | Zeile | Aussage |
|---|---|---|
| `s16_iff_noSaving` | 63 | `(hm : m < 16) : S16 m ↔ NoSaving m` |
| `rank_le_of_alg` | 68 | ein Verfahren der Länge `r` gibt `R(m) ≤ r` (das ist `YangBounds.tensorRank_le` aus `lean/YangBounds/Basic.lean`; der Satz aus Plan §6 „Abbruch“ fehlt also nicht) |
| `step_of_noSaving` | 73 | `(hm : 1 ≤ m) (h : NoSaving m) : Step m` |
| `noSaving_of_le_nine` | 86 | `(hm : m ≤ 9) : NoSaving m` |
| `alg_of_saving` | 91 | `(hm : m ≤ 17) (h : ¬ NoSaving m) : Nonempty (BilinearAlgorithm (ZMod 2) 3 2 m (5 * m - 1))` |
| `rank_sixteen` | 123 | `R(16) = 79` |
| `not_step_sixteen` | 134 | `(h : IH 16) : ¬ Step 16` |
| `not_all_steps_upto_sixteen` | 145 | `(h1 : 6 ≤ R(1)) (h2 : 11 ≤ R(2)) : ¬ ∀ m, 10 ≤ m → m ≤ 16 → Step m` |

### 1.2 `F2InductionLeaves.lean` (Blätter und Register)

| Plan | Satz | Zeile | Quelle |
|---|---|---|---|
| 4 | `step_ten : Step 10` | 38 | `YangBounds.A10.ten_rank_ge_50` (paket-k6-k7/K7Rel.lean:164) |
| 4 | `step_eleven : Step 11` | 42 | `YangBounds.E11DotSchluss.eleven_rank` (paket-e11-rang-drei/E11DotSchluss.lean:1331) |
| 5 | `s16_ten : S16 10` | 48 | wie `step_ten` |
| 5 | `s16_eleven : S16 11` | 52 | wie `step_eleven` |
| 5 | `s16_seventeen : S16 17` | 56 | `binary_seventeen_rank_zmod_two` (paket-kubik/BinarySeventeen.lean:79) |
| 5 | `s16_eighteen : S16 18` | 62 | `binary_eighteen_rank_zmod_two` (paket-lemma-f/BinaryZeroD.lean:207) |
| 5 | `s16_nineteen : S16 19` | 68 | `rank_m19` (paket-m19/BinaryTightData.lean:943) |

Zusätzlich, für die Zusammenbaupakete P60-Z und P65-Z:

| Satz | Zeile | Aussage |
|---|---|---|
| `noSaving_upto_eleven` | 76 | `∀ m, 3 ≤ m → m ≤ 11 → NoSaving m`, ohne Voraussetzung |
| `ih_twelve` | 86 | `(h1 : 6 ≤ R(1)) (h2 : 11 ≤ R(2)) : IH 12` |
| `no_saving_upto_from_twelve` | 94 | wie `no_saving_upto`, aber mit `hstep : ∀ m, 12 ≤ m → m ≤ M → Step m`; die Blätter 10 und 11 sind eingesetzt |

## 2 Beweiswege

- **`saving_le_one`.** Aus `lower_bound_slope_44_9_zmod_two m : 44 * m ≤ 9 * R(m)` (paket-kopplungspreis/BinarySlopeFortyFour.lean:321) mit `omega`. Für `m ≤ 17` gilt `44m > 9(5m − 2)`, also `R(m) ≥ 5m − 1`. Das entspricht Plan §3.1.
- **`noSaving_of_le_nine`.** `tensorRank_attained` gibt ein Verfahren der Länge `R(m)`, `binary_length_ge_five_mul` (paket-f2-rest/BinaryRestProfiles.lean:215) mit `binaryCoeffs_zmod_two` gibt `5m ≤ R(m)`.
- **`no_saving_upto`.** Starke Induktion über `m` (`Nat.strong_induction_on`) wie in Plan §3.1:
  - Für `m ≤ 9` greift `noSaving_of_le_nine`.
  - Sonst ergibt die Annahme `¬ NoSaving m` mit `alg_of_saving` (also `saving_le_one`) ein Verfahren der Länge genau `5m − 1`.
  - `IH m` kommt aus der Induktionsvoraussetzung und aus `h1`, `h2`; `hstep m` liefert den Widerspruch.
- **Blätter.** `step_of_noSaving`: Ein Verfahren der Länge `5m − 1` gibt `R(m) ≤ 5m − 1`, gegen `5m ≤ R(m)`. `IH` wird dabei nicht gebraucht.
- **Register.** `S16 10`, `S16 11` über `s16_iff_noSaving`. `S16 17`, `18`, `19` mit `omega` aus 84, 89, 94 (je `⌊m/16⌋ = 1`).
- **Wächter und `S16 16`.** `rank_sixteen` schreibt `MatMulRank.Pappus.rank16 (ZMod 2) : MatMulRank.tensorRank (ZMod 2) 3 2 16 = 79` (lean/YangBounds/PappusBinary16.lean:106, Hauptbaum) mit `MatMulRank.tensorRank_eq_yangBounds` (lean/MatMulRank/Solution.lean:63) auf `YangBounds.tensorRank` um. Daraus folgen:
  - `¬ NoSaving 16` (`80 ≤ 79` ist falsch);
  - `S16 16` (`80 ≤ 79 + 1`);
  - `not_step_sixteen`: Bei `R(16) = 79` gibt `tensorRank_attained` ein Verfahren der Länge `5·16 − 1`;
  - `not_all_steps_upto_sixteen`: `no_saving_upto` bei `M = 16` gäbe `NoSaving 16`.

## 3 Abweichungen vom Plan und Entscheidungen

1. **Namensraum** `YangBounds.F2Induction` statt `F2Induction` mit `open YangBounds`. Der Grund ist Einheitlichkeit mit den übrigen Paketen unter `YangBounds.*`. Die Definitionen schreiben `YangBounds.tensorRank` voll aus, weil im Importbaum auch `MatMulRank.tensorRank` vorkommt.
2. **Wächter aus `rank16` statt aus `upper_floor16`.** Plan §3.1 nennt `upper_floor16`. Ich nehme `MatMulRank.Pappus.rank16`, also `R(16) = 79` über jedem Körper. Das ist dieselbe Quelle, die Plan §3.1 für `S16 16` nennt (B-043 `rank_16`), und sie gibt beide Richtungen. Damit importiert `F2Induction.lean` aus dem Hauptbaum nur `YangBounds.PappusBinary16` (120 Module des Hauptbaums im Importabschluss) statt `YangBounds.PappusFloor16` (135). Die Hauptbaum-Sätze heißen dort `MatMulRank.Pappus.rank16` und `MatMulRank.Pappus.upper_bound_floor16`. `MatMulRank.rank_16` und `MatMulRank.upper_floor16` aus `SolutionPappus.lean` sind nur Weiterleitungen darauf.
3. **Wächter `s16_sixteen` in der leichten Datei.** Plan §6 L-A führt `s16_sixteen` unter Punkt 5 (Register). Er braucht nur `rank_sixteen`, das die leichte Datei für den Wächter Punkt 6 ohnehin importiert. Deshalb steht er dort und nicht in `F2InductionLeaves.lean`.
4. **Die zweite Datei** `F2InductionLeaves.lean` ist genutzt, wie Plan §6 L-A „Import-Vorsicht“ erlaubt. Ihr Importabschluss umfasst 63 Dateien der Bauliste statt 8.
5. **Zusätzliche Sätze** (`s16_iff_noSaving`, `rank_le_of_alg`, `step_of_noSaving`, `noSaving_of_le_nine`, `alg_of_saving`, `rank_sixteen`, `not_step_sixteen`, `not_all_steps_upto_sixteen`, `noSaving_upto_eleven`, `ih_twelve`, `no_saving_upto_from_twelve`). Sie ändern keine Signatur aus Plan §3.1. Die beiden zusätzlichen Wächter machen die Absicht von Plan §3.1 („mit M ≥ 16 falsch“) als Sätze über den Rahmen selbst sichtbar:
   - `not_all_steps_upto_sixteen`: Die Schritte bis 16 können nicht alle gelten;
   - `not_step_sixteen`: `Step 16` ist unter `IH 16` widerlegbar.
6. **`R(1) ≥ 6` und `R(2) ≥ 11`** bleiben Hypothesen (`h1`, `h2`, Felder `IH.one`, `IH.two`), wie Plan §3.2 und §4 es vorsehen. Für `no_saving_upto_from_twelve` mit `M ≤ 11` werden sie nicht gebraucht (`noSaving_upto_eleven` steht ohne sie). Ich habe nicht geprüft, ob sie im Bestand anderswo als Satz stehen. Plan §1.3 sagt nein.

## 4 Hinweise für die Schrittpakete

- Ein Paket für `m = 12` liefert `twelve_step : Step 12`, also `IH 12 → BilinearAlgorithm (ZMod 2) 3 2 12 (5 * 12 - 1) → False`. Es importiert nur `YangBounds.F2Induction`. P60-Z schließt dann mit `no_saving_upto_from_twelve (M := 12) (by norm_num) h1 h2 (fun m h12 hm => by obtain rfl : m = 12 := by omega; exact twelve_step)`.
- Die Länge erscheint in `Step` als `5 * m - 1`, nicht als Literal. Ein Satz mit der Aussage `IH 12 → BilinearAlgorithm (ZMod 2) 3 2 12 59 → False` passt per `exact` direkt auf `Step 12`, weil `5 * 12 - 1` und `59` definitionsgleich sind.
- Beide Punkte sind in einer Probedatei im Scratchpad geprüft: `exact` mit Länge 59 und der Abschluss oben mit `no_saving_upto_from_twelve`, gegen die gebauten Module, Rückgabecode 0. Die Probedatei ist nicht Teil der Lieferung.
- `IH m` gibt die Rangwerte nur als `NoSaving j`, also `5 * j ≤ R(j)`. Für die Berichte gilt R(j) = 5j bei 3 ≤ j ≤ 15. Die Obergrenze steht nicht in `IH` und wird nach Plan §3.2 auch nicht gebraucht.

## 5 Bau

Lokal wie in `.github/workflows/erkundung-pakete.yml`. Keine Workflow-Datei angelegt oder geändert.

- Werkzeuge: Lean 4.36.0 (Commit `611c117`), Lake 5.0.0, Mathlib nach `lean/lake-manifest.json` (`fc4f59e`), `lake exe cache get` (9117 Dateien).
- Bereitstellung: `python3 .github/scripts/erkundung_pakete.py stage erkundung/char2-allgemein/lean/paket-f2-induktion/paket-f2-induktion-module.txt . modules.txt`. Das sind 63 Dateien nach `lean/YangBounds/`, keine Kollision mit einer vorhandenen Datei. Die Kopien sind nicht committet und nach dem Bau wieder entfernt.
- Bauläufe, jeder unter 30 Minuten, Rechner mit 4 Kernen und 15 GB:

| Lauf | Ziel | Rückgabecode | Wandzeit |
|---|---|---|---|
| 1 | `lake build YangBounds.PappusBinary16` (Hauptbaum-Abschluss des Wächters, frisch) | 0 | 5 min 38 s |
| 2 | `lake build` der ersten acht Module der Bauliste (bis `YangBounds.F2Induction`) | 0 | 1 min 16 s |
| 3 | `lake build` aller 63 Module der Bauliste (bis `YangBounds.F2InductionLeaves`) | 0 | 8 min 35 s |
| 4 | Axiomprüfung `gen-axioms` und `lake env lean` über die beiden eigenen Module | 0 | 19 s |

  Die eigenen Module selbst brauchen `YangBounds.F2Induction` 1,4 s und `YangBounds.F2InductionLeaves` 4,2 s.
- **`sorry`:** keine Zeile. `erkundung_pakete.py sorry-check` über alle 63 Module meldet `SORRY-COUNT|0`. `grep` nach `sorry`, `admit`, `native_decide` und `axiom` in beiden Dateien findet nichts.
- **`#print axioms`** (Ausgabe von Lauf 2 und 3, je Satz):

```
'YangBounds.F2Induction.s16_iff_noSaving' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.rank_le_of_alg' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.step_of_noSaving' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.saving_le_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.noSaving_of_le_nine' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.alg_of_saving' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.no_saving_upto' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.rank_sixteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.not_noSaving_sixteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.not_step_sixteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.not_all_steps_upto_sixteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.s16_sixteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.step_ten' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.step_eleven' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.s16_ten' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.s16_eleven' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.s16_seventeen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.s16_eighteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.s16_nineteen' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.noSaving_upto_eleven' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.ih_twelve' depends on axioms: [propext, Classical.choice, Quot.sound]
'YangBounds.F2Induction.no_saving_upto_from_twelve' depends on axioms: [propext, Classical.choice, Quot.sound]
```

  Die Abfrage im Stil des Workflows (`gen-axioms`, `axiom-report`) über alle 39 Sätze der beiden Module, die generierten Gleichungs- und Hilfssätze eingeschlossen, meldet `AXIOM-SUMMARY|theorems=39|nonstandard=0`.
- **`decide`-Stücke:** Nur Kleinigkeiten (`by decide` für `(2 : ZMod 2) = 0`), keine Suche. Die Stückregel aus Plan §2.1 ist nicht berührt.

## 6 Bauliste

`paket-f2-induktion-module.txt` in diesem Ordner, im Format von `erkundung/steigung-150-31/lean/paket-a9-module.txt`: Kommentarzeilen mit `#`, je Zeile ein Quellpfad unter `erkundung/`, in Bauordnung. Die Reihenfolge ist aus den `import`-Zeilen berechnet. Abhängigkeiten stehen vor den Dateien, die sie importieren. Zeilen 1–8 sind der leichte Teil:

```
char2-allgemein/lean/paket-lemma-f/BinaryLemmaF.lean
char2-allgemein/lean/paket-lemma-f/BinaryFrameBridge.lean
char2-allgemein/lean/paket-lemma-f/BinaryZeroD.lean
char2-allgemein/lean/paket-kopplungspreis/BinaryRelationFrobenius.lean
char2-allgemein/lean/paket-kopplungspreis/BinarySlopeFortyFour.lean
char2-allgemein/lean/paket-kubik/BinaryKubik.lean
char2-allgemein/lean/paket-f2-rest/BinaryRestProfiles.lean
char2-allgemein/lean/paket-f2-induktion/F2Induction.lean
```

Es folgen 54 unveränderte Dateien vorhandener Pakete: paket-a10, paket-m11, paket-rahmenbruecke, paket-k5-k7, paket-k6-k7, paket-e11, paket-e11-bruecke, paket-e11-kubik, paket-e11-k-zehn, paket-e11-crossy, paket-e11-rahmen, paket-e11-sieben, paket-e11-quadrik, paket-e11-elf, paket-e11-rang-drei, paket-kubik/BinarySeventeen, paket-m11-rest und paket-m19. Zuletzt steht `char2-allgemein/lean/paket-f2-induktion/F2InductionLeaves.lean`. Der Hauptbaum-Import `YangBounds.PappusBinary16` steht nicht in der Liste, weil er unter `lean/YangBounds/` liegt. Ein Workflow nach dem Muster von `erkundung-pakete.yml` kann die Liste unverändert lesen. Ob einer das tut, entscheidet Justus.

## Gelesen

- `CLAUDE.md`; `PROTOKOLL.md`, nur die Gliederung; `STATUS.md` und `LOG.md`, nur Anfang bzw. Ende. Der Auftrag liegt außerhalb der Stufen.
- `erkundung/lean-machbarkeit/auftrag-opus-lean-f2-induktion.md`; `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md` ganz, gründlich §§3, 6.
- `versuche/`: Liste gesehen, `grep` nach Induktionsrahmen und `no_saving`: kein Eintrag zu diesem Gegenstand.
- Lean, gezielt nach Signaturen und Namensräumen:
  - `lean/YangBounds/Basic.lean` (`tensorRank`, `tensorRank_attained`, `tensorRank_le`);
  - `paket-kopplungspreis/BinarySlopeFortyFour.lean` (Kopf, Zeilen 300–340);
  - `paket-f2-rest/BinaryRestProfiles.lean` (Kopf, Zeilen 200–245);
  - `paket-rahmenbruecke/RBCount.lean` (Kopf, `indepProducts_of_le`);
  - `paket-lemma-f/BinaryFrameBridge.lean` (`binaryCoeffs_zmod_two`), `paket-lemma-f/BinaryZeroD.lean` (Ende);
  - `paket-k6-k7/K7Rel.lean` (Ende), `paket-e11-rang-drei/E11DotSchluss.lean` (Ende), `paket-kubik/BinarySeventeen.lean` (Ende), `paket-m19/BinaryTightData.lean` (Ende);
  - `lean/MatMulRank/ChallengePappus.lean`, `lean/MatMulRank/SolutionPappus.lean` (`rank_16`, `upper_floor16`), `lean/MatMulRank/Solution.lean` (`tensorRank_eq_yangBounds`);
  - `lean/YangBounds/PappusBinary16.lean`, `PappusFloor16.lean`, `PappusRank.lean` (Kopf).
- Bauweg: `.github/workflows/erkundung-pakete.yml`, `.github/scripts/erkundung_pakete.py` (stage, sorry-check, gen-axioms, axiom-report), die Baulisten `paket-*-module.txt` unter `erkundung/char2-allgemein/lean/`, `erkundung/steigung-150-31/lean/paket-a9-module.txt` (Kopf).
- `erkundung/char2-allgemein/opus-lean-e11-anschluss.md` und `opus-lean-m19*.md`, nur die Kopfzeile „Verbrauch“ zur Abschätzung der Bauzeit.

## Offenlegung

Aus dem Projektgedächtnis wurde nichts eingeblendet. Keine Fremdmodelle, keine Subagenten. Bestehende Dateien sind unverändert. Die für den Bau nach `lean/YangBounds/` kopierten Dateien sind nicht committet. Im Scratchpad lagen nur Hilfsdateien, die nicht zur Lieferung gehören: Bauprotokolle, die Modulliste und ein Skript, das die Bauordnung aus den `import`-Zeilen berechnet.

## Verbrauch

- Rechenblöcke, jeder unter 30 Minuten:
  - Werkzeuge: elan und Lean 4.36.0 von Hand aus dem GitHub-Release, weil der elan-Installer an seiner Versionsabfrage scheiterte; dazu `lake exe cache get`;
  - die drei Bauläufe aus §5;
  - die Axiomprüfung;
  - die Probe zu §4.
- Gesamtdauer etwa eine Stunde.
- Keine Subagenten, keine Fremdmodell-Anfragen.
