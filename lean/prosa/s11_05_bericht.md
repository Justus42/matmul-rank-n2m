# S11-05: Aussagen-Datei zur Familie ⟨3,2,5k+3⟩

Auftrag S11-05 (Stufe 11, Runde 2, Lean-Auftrag). Zweig `claude/project-thread-uaf4c1` aus `stufe11` bei `920e678`, Pull Request an `stufe11`.

## 1. Was angelegt ist

- `lean/MatMulRank/ChallengeFamily3.lean` (neu). Aufbau wie `lean/MatMulRank/ChallengeFamily.lean`: `module`, dieselben vier `public import`-Zeilen aus Mathlib (Field.Defs, Module.LinearMap.Defs, Data.Matrix.Mul, Order.Lattice.Nat), `@[expose] public section`, Kopfkommentar, der Block der gemeinsamen Definitionen, dann im Namensraum `MatMulRank` der Satz

  ```lean
  theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
      24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3) := by
    sorry
  ```

  Das ist zeichengleich der Zielsatz aus Protokoll Abschnitt 3, Stufe 11, „Ziel“; `tensorRank` ist die Definition aus dem Block. Das `sorry` ist das gewollte Loch der Aussagen-Datei wie in den drei vorhandenen Aussagen-Dateien.
- Kopfkommentar nach dem Muster von `ChallengeFamily.lean`: Abschnitt „The notion“ wörtlich übernommen, „The claim“ mit der Aussage für k ≥ 2 und dem Fall k = 2 (`64 ≤ R_K(⟨3, 2, 13⟩)`), „Limitations of the statement“ wie dort, ergänzt um den Satz, dass die Aussage nichts über k = 0 und k = 1 sagt. Der Text entspricht dem Vorschlag in Abschnitt 10 des Bauplans `lean/prosa/s11_familie3_bauplan.md`; einzige Abweichung ist ein Zeilenumbruch im zweiten Absatz, damit keine Kommentarzeile außerhalb des Blocks länger als 100 Zeichen ist.
- Nicht angelegt (Auftrag): Lösungsdatei, Comparator-Konfiguration, Einträge im Axiom-Bericht. Keine Datei zu B-034, B-035, B-036 geändert.

## 2. Zeichengleichheit des Blocks

Der Block (von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS`) ist per Programm als Teilzeichenkette aus `ChallengeFamily.lean` kopiert, nicht abgetippt. Nachgesehen mit denselben `sed`-Ausdrücken wie im Workflow:

| Datei | Zeilen des Blocks | SHA-256 des Blocks (Anfang) | SHA-256 des Kopfs bis `@[expose] public section` (Anfang) |
|---|---|---|---|
| `MatMulRank/Definitions.lean` | 33 | `9adb1396197999ae` | `8fa18a0cf98d9c1e` |
| `MatMulRank/Challenge.lean` | 33 | `9adb1396197999ae` | `8fa18a0cf98d9c1e` |
| `MatMulRank/Challenge327.lean` | 33 | `9adb1396197999ae` | `8fa18a0cf98d9c1e` |
| `MatMulRank/ChallengeFamily.lean` | 33 | `9adb1396197999ae` | `8fa18a0cf98d9c1e` |
| `MatMulRank/ChallengeFamily3.lean` | 33 | `9adb1396197999ae` | `8fa18a0cf98d9c1e` |

Voller Hash des Blocks der neuen Datei: `9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a`; des Kopfs: `8fa18a0cf98d9c1e5ff14343ed607b2516f8490cfe67e2e2c6334899dc8a5ffd`. `diff` von `ChallengeFamily.lean` gegen `ChallengeFamily3.lean` zeigt Unterschiede nur im Kopfkommentar und im Satz mit Docstring, keine im Block und keine in den Importzeilen. Maßgeblich ist der Schritt im Workflow (Abschnitt 4).

## 3. Änderungen an Workflow und Bericht-Skript

- `.github/workflows/lean-project.yml`, Schritt „Shared definitions of all statement files and Solution are identical“: `MatMulRank/ChallengeFamily3.lean` in beide Schleifen aufgenommen (genau ein BEGIN- und ein END-Marker; Block und Importkopf gleich `MatMulRank/Definitions.lean`), Schlusszeile „all four statement files“, Name um „S11-05“ ergänzt. Sonst nichts.
- `.github/scripts/lean_report.py`: `MatMulRank/ChallengeFamily3.lean` in `CHALLENGE_FILES` aufgenommen, mit Kommentar. Grund: Ohne den Eintrag zählt der `sorry`-Bericht das gewollte Loch als offenes `sorry` (Warnung `::warning::declaration uses sorry` und Zählung in der Summenzeile). Der Job schlägt deswegen nicht fehl (der Bericht scheitert nie an `sorry`), aber die Zählung offener Beweise wäre falsch. So hat es S8-04 für `ChallengeFamily.lean` gemacht (`7491bb0`). Ich lege das als strengere Lesart von „sonst als Fehler meldet“ offen.
- Zweitlauf und Comparator nicht geändert: Der Zweitlauf baut alle Module und listet `sorry`-Zeilen nur auf, ohne daran zu scheitern; die Comparator-Konfiguration kommt mit dem Gerüst.

## 4. Bau

Lokal nicht gebaut: Der Proxy dieser Umgebung weist `lakecache.blob.core.windows.net` (Mathlib-Cache) mit 403 ab („no rule or network setting allows this host“), ebenso sind `mathlib4.lean-lang.org` und `reservoir.lean-lang.org` nicht erreichbar. Erreichbar waren `raw.githubusercontent.com` und die Releases von `github.com`. Nach dem Auftrag gilt der Lauf in GitHub Actions auf dem Pull Request als Bau.

## 5. Läufe

Workflow `lean-project.yml` („Build lean/ and report axioms“) auf dem Pull Request 291, Commit `fedb3f6bd95f4e7c94fd55691c3228c3eb674de6` (Aussagen-Datei, Workflow, Skript, Bericht in der ersten Fassung): Lauf 46383486933, Job 141727970806, Ergebnis `success`. Aus dem Job-Log:

- Definitionsvergleich: `MatMulRank/ChallengeFamily3.lean: shared definitions and imports identical (33 block lines)`, Schlusszeile `shared definitions and imports identical in all four statement files`.
- Bau: `Built MatMulRank.ChallengeFamily3`, Warnung `MatMulRank/ChallengeFamily3.lean:99:8: declaration uses sorry` (das gewollte Loch), `Build completed successfully (4387 jobs).`
- `sorry`-Bericht: `SORRY: 0 declaration(s)`, `SORRY: 0 'sorry' token(s)`, `INTENDED: 4 declaration(s) and 4 token(s) in the statement files`, darunter `lean/MatMulRank/ChallengeFamily3.lean:99` und `:101`.

Der Commit mit diesem Nachtrag ändert nur den Bericht; der Lauf auf ihm steht im Pull Request.
