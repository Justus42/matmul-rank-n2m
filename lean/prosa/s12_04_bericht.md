# S12-04: Aussagen-Datei zu ⟨3,2,8⟩

Auftrag S12-04 (Stufe 12, Runde 1, Lean-Auftrag). Zweig `claude/project-thread-buhted` aus `stufe12` bei `6977f77`, Pull Request an `stufe12`.

## 1. Was angelegt ist

- `lean/MatMulRank/Challenge328.lean` (neu). Aufbau wie `lean/MatMulRank/Challenge327.lean`: `module`, dieselben vier `public import`-Zeilen aus Mathlib (Field.Defs, Module.LinearMap.Defs, Data.Matrix.Mul, Order.Lattice.Nat), `@[expose] public section`, Kopfkommentar, der Block der gemeinsamen Definitionen, dann im Namensraum `MatMulRank` der Satz

  ```lean
  theorem rank_three_two_eight_eq_40 (K : Type u) [Field K] : tensorRank K 3 2 8 = 40 := by
    sorry
  ```

  Die Zeile des Satzes ist zeichengleich der Zielsatz aus Protokoll Abschnitt 3, Stufe 12, „Ziel“; `tensorRank` ist die Definition aus dem Block. Das `sorry` ist das gewollte Loch der Aussagen-Datei wie in den vier vorhandenen Aussagen-Dateien.
- Kopfkommentar nach dem Muster von `Challenge327.lean`: „The notion“ wörtlich übernommen; „The claim“ mit der Aussage für ⟨3,2,8⟩ und der Formel von Hopcroft und Kerr `⌈(3 * 3 * 8 + max 3 8) / 2⌉ = 40`; „Limitations of the statement“ wie dort, ergänzt um den Satz, dass die Aussage nur das Format ⟨3,2,8⟩ betrifft. Abweichend von `Challenge327.lean` nennt die Überschrift die Datei „Statement“ statt „Challenge“ und der erste Absatz verweist auf `Challenge327.lean` statt auf das Format eines Registers (wie `ChallengeFamily.lean` und `ChallengeFamily3.lean`). Der Kommentar sagt nicht, die Aussage sei bewiesen.
- `diff` von `Challenge327.lean` gegen `Challenge328.lean` zeigt Unterschiede nur im Kopfkommentar und im Satz mit Docstring, keine im Block und keine in den Importzeilen.
- Nicht angelegt (Auftrag): Lösungsdatei, Comparator-Konfiguration, Einträge im Axiom-Bericht. Keine der vier vorhandenen Aussagen-Dateien geändert.

sha256 von `lean/MatMulRank/Challenge328.lean`: `70ca3978e5d83ed27e08ae81e379af9bc91a85ede40409fd46d522418daeb784`.

## 2. Zeichengleichheit des Blocks

Der Block (von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS`) ist per Programm als Teilzeichenkette aus `Challenge327.lean` kopiert, nicht abgetippt. Nachgesehen mit denselben `sed`-Ausdrücken wie im Workflow:

| Datei | Zeilen des Blocks | SHA-256 des Blocks | SHA-256 des Kopfs bis `@[expose] public section` |
|---|---|---|---|
| `MatMulRank/Definitions.lean` | 33 | `9adb1396197999ae…` | `8fa18a0cf98d9c1e…` |
| `MatMulRank/Challenge.lean` | 33 | `9adb1396197999ae…` | `8fa18a0cf98d9c1e…` |
| `MatMulRank/Challenge327.lean` | 33 | `9adb1396197999ae…` | `8fa18a0cf98d9c1e…` |
| `MatMulRank/ChallengeFamily.lean` | 33 | `9adb1396197999ae…` | `8fa18a0cf98d9c1e…` |
| `MatMulRank/ChallengeFamily3.lean` | 33 | `9adb1396197999ae…` | `8fa18a0cf98d9c1e…` |
| `MatMulRank/Challenge328.lean` | 33 | `9adb1396197999ae…` | `8fa18a0cf98d9c1e…` |

Volle Hashes für die neue Datei: Block `9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a`, Kopf `8fa18a0cf98d9c1e5ff14343ed607b2516f8490cfe67e2e2c6334899dc8a5ffd`. Maßgeblich ist der Schritt im Workflow (Abschnitt 5).

## 3. Änderungen an Workflow und Bericht-Skript

- `.github/workflows/lean-project.yml`, Schritt „Shared definitions of all statement files and Solution are identical“: `MatMulRank/Challenge328.lean` in beide Schleifen aufgenommen (genau ein BEGIN- und ein END-Marker; Block und Importkopf gleich `MatMulRank/Definitions.lean`), Schlusszeile „all five statement files“, Name um „S12-04“ ergänzt. Sonst nichts.
- `.github/scripts/lean_report.py`: `MatMulRank/Challenge328.lean` in `CHALLENGE_FILES` aufgenommen, mit Kommentar, wie S11-05 es für `ChallengeFamily3.lean` getan hat. Ohne den Eintrag zählte der `sorry`-Bericht das gewollte Loch als offenes `sorry`.
- Zweitlauf und Comparator nicht geändert.

## 4. Bau

Lokal nicht gebaut. Nach dem Auftrag gilt der Lauf in GitHub Actions auf dem Pull Request als Bau.

## 5. Läufe

Workflow `lean-project.yml` („Lean build (own project lean/)“, Job „Build lean/ and report axioms“) auf dem Pull Request 319, Kopf `ffc8f7558fdd46899f77add4aeb1e68870a80c54` (Aussagen-Datei, Workflow, Skript, Bericht in der ersten Fassung), gebaut auf dem Prüf-Merge `6b8d977147f2a0df23b13ef07923f364557d646e` mit `stufe12`: Lauf 46455117450, Job 141975868536, Ergebnis `success` (15:51:27–15:54:28 UTC). Aus dem Job-Log:

- Definitionsvergleich: `MatMulRank/Challenge328.lean: shared definitions and imports identical (33 block lines)`, Schlusszeile `shared definitions and imports identical in all five statement files`.
- Bau: `Built MatMulRank.Challenge328`, Warnung `MatMulRank/Challenge328.lean:97:8: declaration uses sorry` (das gewollte Loch), `Build completed successfully (4417 jobs).`
- `sorry`-Bericht: `SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log`, `SORRY: 0 'sorry' token(s) in the sources outside comments`, `INTENDED: 5 declaration(s) and 5 token(s) in the statement files`, darunter `lean/MatMulRank/Challenge328.lean:97` und `:98`.
- Axiom-Bericht: `TOTAL: STANDARD=139`.

Der Commit mit diesem Nachtrag ändert nur den Bericht; der Lauf auf ihm steht im Pull Request.
