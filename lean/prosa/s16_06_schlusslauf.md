# S16-06: Schlusslauf auf dem Einreichungsstand

Auftrag: `erkundung/stufe16/s16-06-auftrag-abschluss.md`, Schritte 4 und 5. Dieser Bericht hält den Schlusslauf fest, auf den der Kopfkommentar und `review.notes` in `lean/palomarPappus/formalization.yaml` verweisen. Er ändert keine Lean-Datei und setzt keinen Status.

## 1. Commit

- Zweig: `stufe16`
- Volle Commit-ID: `bebced2bd2744fd7eef3a6438c330f8ff56bf6c1`
- Commit: „Merge pull request #1097 from Justus42/main“, 13.12.2026, 17:25:09 UTC
- Erster Elter: `f61b14f7f5936b8607d91a76992686c14eff71e5` (Merge von #1093, die gefüllte YAML)
- Zweiter Elter: `22f39e1cba0de4802fc09370e515b3e83a9443f1` (`main` nach dem Merge von #1096)

Dieser Bericht kommt erst nach dem Einreichungsstand dazu. Der neue Kopf von `stufe16` unterscheidet sich von `bebced2` dann nur um diese Datei.

## 2. Läufe

Alle vier Workflows wurden um 17:25:33 UTC per `workflow_dispatch` auf `stufe16` gestartet. Alle Läufe haben den Kopf `bebced2bd2744fd7eef3a6438c330f8ff56bf6c1`. Beim Second run wurde zusätzlich der Input `ref` auf die volle Commit-ID gesetzt; ohne ihn prüft der Workflow `main`. Im Log steht `TARGET_REF` und `TARGET_SHA` = `bebced2bd2744fd7eef3a6438c330f8ff56bf6c1` sowie `HEAD is now at bebced2`.

| Workflow | Lauf | Job | Zeit (UTC) | Ergebnis |
|---|---|---|---|---|
| Lean build (own project lean/) | 49140335894 | 151163550259 „Build lean/ and report axioms“ | 17:25:41–17:33:10 | Erfolg |
| Second run B-016 (fresh statement file) | 49140337728 | 151163542428 „Check fresh statement file“ | 17:25:39–17:27:50 | Erfolg |
| Comparator (Challenge vs Solution) | 49140339720 | 151173493103 „lake comparator, NanoDa, con-ron (earlier pairs)“ | 17:55:07–18:23:25 | Erfolg |
| Comparator (Challenge vs Solution) | 49140339720 | 151173493310 „lake comparator, NanoDa, con-ron (stage 16 pair)“ | 17:55:06–18:25:34 | Erfolg |
| Second run (fresh build + lean4checker) | 49140341597 | 151175956295 „Fresh build, lean4checker, axioms“ | 18:02:21–19:24:48 | Erfolg |

In allen fünf Jobs steht jeder Schritt auf `success`. Hinweise mit der Stufe `warning` gibt es nur einen je Job: die Plattformmeldung, dass Node.js 20 veraltet ist (`actions/checkout@v4`, `actions/cache@v4`). Fehler-Hinweise gibt es keine.

Außerhalb der Tabelle: Beim Merge von #1097 startete auf demselben Commit der Push-Lauf 49140295847 von „Lean build“ (17:25:13 UTC). Er wurde um 17:25:39 UTC abgebrochen (`cancelled`), als der Dispatch-Lauf 49140335894 anlief. Ergebnisse hat er keine. Er zählt nicht zum Schlusslauf.

## 3. Lean build (Job 151163550259)

- **Aussagen-Datei:** `S16-STATEMENT|MatMulRank/ChallengePappus.lean|lines=163|bytes=7943|sorry tokens=9`. Definitionsblock und Kopf sind in allen Aussagen-Dateien gleich dem aus `Definitions.lean`.
- **Palomar-Regeln:** `PALOMAR-RULES|OK|375 .lean files|longest 3764 lines (erkundung/steigung-150-31/lean/paket-16/SlopeSixteen.lean)`. Zur Zahl 375 siehe Abschnitt 8.
- **Vergleich mit den Quellen:** Alle portierten Dateien sind byteweise gleich ihren Quellen unter `erkundung/`.
  - 19 Zeilen `PORT-COMPARE … IDENTICAL` (Stufe 13)
  - 13 Zeilen `PORT-COMPARE-S14 … IDENTICAL`
  - 6 Zeilen `PORT-COMPARE-S15 … IDENTICAL`
  - 42 Zeilen `PORT-COMPARE-S16 … IDENTICAL`
  - Keine Zeile `DIFFERS`.
- **Bau:** `Build completed successfully (6169 jobs)`.
- **`sorry`:**
  - `SORRY: 0 declaration(s) with 'declaration uses sorry' in the build log`
  - `SORRY: 0 'sorry' token(s) in the sources outside comments`
  - `SORRY-STRICT|OK|0 occurrence(s) outside the statement files`
  - Die Warnungen „declaration uses `sorry`“ im Bauprotokoll stehen nur in den Aussagen-Dateien `Challenge*.lean`. Davon neun in `ChallengePappus.lean`, eine je Satz.
- **Axiom-Berichte:**
  - Hauptbericht `TOTAL: STANDARD=199`
  - Stufe 15 `S15-TOTAL: STANDARD=4`
  - Stufe 16 `S16-TOTAL: STANDARD=9` (Abschnitt 4)
- **Import-Sperre:** 211 Zeilen `IMPORT-GUARD|…|OK` und `IMPORT-GUARD-RESULT|OK`. Erfasst sind die eigenen Axiom- und Probendateien der Stufen 13 bis 16, alle Aussagen- und Lösungsdateien und alle Module unter `YangBounds/`. Die Bündelmodule der Stufen 14 und 15 werden nirgends gemeinsam importiert; der Schritt endet mit `success`.
- **Probe:** Abschnitt 5.

## 4. Axiom-Bericht der neun Sätze

Den Bericht erzeugt eine eigene Datei, die nur `MatMulRank.Definitions` und `MatMulRank.SolutionPappus` importiert. Lean build und Second run ergeben dasselbe:

| Satz | Lean build (`S16-AXIOMS`) | Second run (`S16-SECOND-RUN-AXIOMS`) |
|---|---|---|
| `MatMulRank.rank_16` | `STANDARD`: `Classical.choice, Quot.sound, propext` | `STANDARD` |
| `MatMulRank.ranks_13_to_15` | `STANDARD`: `Classical.choice, Quot.sound, propext` | `STANDARD` |
| `MatMulRank.upper_floor16` | `STANDARD`: `Classical.choice, Quot.sound, propext` | `STANDARD` |
| `MatMulRank.upper_floor25` | `STANDARD`: `Classical.choice, Quot.sound, propext` | `STANDARD` |
| `MatMulRank.lower_all` | `STANDARD`: `Classical.choice, Quot.sound, propext` | `STANDARD` |
| `MatMulRank.lower_ne_two` | `STANDARD`: `Classical.choice, Quot.sound, propext` | `STANDARD` |
| `MatMulRank.rank_25_bounds` | `STANDARD`: `Classical.choice, Quot.sound, propext` | `STANDARD` |
| `MatMulRank.rank_99_bounds` | `STANDARD`: `Classical.choice, Quot.sound, propext` | `STANDARD` |
| `MatMulRank.limit_bounds` | `STANDARD`: `Classical.choice, Quot.sound, propext` | `STANDARD` |

Ergebnis im Lean build: `S16-TOTAL: STANDARD=9`. Der Second run meldet außerdem fünf Zwischensätze auf `STANDARD`:

- `YangBounds.lower_bound_slope_165_34_all`
- `YangBounds.lower_bound_slope_1626_335`
- `MatMulRank.Kernsatz.tensorRank_3_2_99_le`
- `MatMulRank.Pappus.upper_bound_floor16`
- `MatMulRank.Pappus.upper_bound_floor25`

## 5. Probe

- **Probendatei:** `.github/scripts/s16_probe.lean.txt`, SHA-256 `ac0c7a06e3a39de18ac2498054840cb3beec87833c3e3596ad070ec755fe29a1`.
- **Inhalt:** Sie importiert nur `MatMulRank.SolutionPappus`. Jeder Satz wird auf jeden Körper angewandt, über dem er gilt: `ZMod 2`, `ZMod 3`, `ZMod 5` und `RatFunc (ZMod 2)`. Vorher legt die Probe je Körper fest, welche Voraussetzungen (`2 ≠ 0`, `∃ a, a ≠ 0 ∧ a ≠ 1`) gelten.
- **Ausgabe:**
  - Die Signaturen der neun Sätze stimmen mit der Aussagen-Datei überein. Zum Beispiel `rank_16 : ∀ (K : Type u_1) [inst : Field K], tensorRank K 3 2 16 = 79` und `lower_all : … 165 * m ≤ 34 * tensorRank K 3 2 m`.
  - Die beiden Hilfssätze `probe_two_ratfunc` und `probe_third_ratfunc` hängen nur von `propext, Classical.choice, Quot.sound` ab.
- **Ergebnis:** `PROBE16-EXIT|0`, neunmal `PROBE16-AXIOMS|…|STANDARD`, `PROBE16-RESULT|OK`.
- **Frühere Proben:** `PROBE-RESULT|OK` (Stufe 14), `PROBE15-RESULT|OK` (Stufe 15).

## 6. Comparator

Comparator, NanoDa und con-ron haben dieselben SHA-256 wie im Einreichungsstand:

| Datei oder Werkzeug | SHA-256 |
|---|---|
| `comparatorPappus.json` | `01a7c42a04d3a69976cd08027c77f99eba58a673d6335026b9224615e5edec6d` |
| `MatMulRank/ChallengePappus.lean` | `d4e7ece30c3afd5ee46348b7af9115152e5a39e401fd008f8e03546e68251bd8` (gleich der Datei des Aussagen-Abgleichs) |
| `MatMulRank/SolutionPappus.lean` | `78f3856a9e739d7b1ed3113a644fbcc46755333d1d9f091399271d566cad112f` |
| `nanoda_bin` | `8241c5e6baa29490aa118d382f97961b208ae730fdb96545c2abed74c9ece5a8` |
| `con-ron` | `4e5616d94374cae37324dad2594f6230c2bb2297240249fc78ff508f3bc5acef` |

Erlaubte Axiome: `propext, Quot.sound, Classical.choice`. Toolchain `leanprover/lean4:v4.36.0` (Commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`).

**Paar der Stufe 16 (Job 151173493310), `MatMulRank.ChallengePappus` gegen `MatMulRank.SolutionPappus`:**

- **Lauf A** (`lake comparator`), Start 17:56:45 UTC:
  - Exportiert werden die neun Sätze und `propext, Quot.sound, Classical.choice`.
  - „Running nanoda kernel on solution“ endet mit „nanoda kernel accepts the solution“.
  - `real 15m10.692s` für Lauf A insgesamt; NanoDa läuft darin mit.
  - `COMPARATOR-RESULT|pappus|runA|exit=0`.
- **Exportziele:** Alle neun Namen stehen als `COMPARATOR-TARGET|pappus|…|EXPORTED` darin.
- **Lauf B** (Exporte und Urteil), Start 18:11:56 UTC:
  - NanoDa akzeptiert erneut.
  - `real 7m36.199s`.
  - `COMPARATOR-RESULT|pappus|runB|exit=0`.
- **con-ron:**
  - `accepted 37794 declarations (--verified)`.
  - `real 5m22.575s`.
  - `COMPARATOR-RESULT|pappus|con-ron|exit=0`.
- **Kontrolllauf** ohne `Classical.choice` unter den erlaubten Axiomen:
  - `error: Illegal axiom detected: 'Classical.choice'`.
  - `COMPARATOR-RESULT|pappus|control|exit=1 (expected non-zero)`.
- **Gesamt:** `COMPARATOR-SUMMARY|pappus|MatMulRank.ChallengePappus|MatMulRank.SolutionPappus|OK`.

**Frühere Paare (Job 151173493103).** Alle acht Paare enden mit `COMPARATOR-SUMMARY|…|OK`: 444, 327, fam, fam3, 328, slope, bundle, bundle6313. Jeweils enden Lauf A, Lauf B und con-ron mit Exit 0, der Kontrolllauf mit Exit 1 wie erwartet. Alle Zielnamen stehen in den Exportzielen.

## 7. Second run und B-016

**Second run (Job 151175956295).**

- **Ausgangslage:** frischer Checkout von `bebced2`. Vor dem Bau ist kein `.lake/build` vorhanden (`project .lake/build absent before build: OK`). Die Toolchain wird ohne Cache installiert.
- **Bau:** `Build completed successfully (6169 jobs)`.
- **leanchecker über alle Projektmodule:** `L4C-SUMMARY|checked=196|ok=196|failed=0`. Alle 196 Zeilen `L4C-RESULT` mit `exit=0`.
- **`leanchecker --fresh`:** Exit 0 auf allen neun Lösungsmodulen:
  - `YangBounds.Transponiert444`
  - `MatMulRank.Solution327`
  - `MatMulRank.SolutionFamily`
  - `MatMulRank.SolutionFamily3`
  - `MatMulRank.Solution328`
  - `MatMulRank.SolutionSlope40283`
  - `MatMulRank.SolutionBundle`
  - `MatMulRank.SolutionBundle6313`
  - `MatMulRank.SolutionPappus`
- **Abhängigkeitslisten der neun Sätze** (`DEPS-MODULES`, `DEPS-TOTAL`, von 162 geladenen Projektmodulen):

| Satz | erreichte Module | benutzte Deklarationen | unbenutzte |
|---|---|---|---|
| `rank_16` | 88 | 1251 | 392 |
| `ranks_13_to_15` | 94 | 1284 | 389 |
| `upper_floor16` | 102 | 1314 | 396 |
| `upper_floor25` | 102 | 1314 | 409 |
| `lower_all` | 68 | 770 | 999 |
| `lower_ne_two` | 64 | 752 | 985 |
| `rank_25_bounds` | 76 | 824 | 1013 |
| `rank_99_bounds` | 73 | 1010 | 1019 |
| `limit_bounds` | 112 | 1748 | 581 |

Die Listen sind als Artefakte des Laufs 49140341597 abgelegt.

**Second run B-016 (Job 151163542428).** Commit `bebced2bd2744fd7eef3a6438c330f8ff56bf6c1`. Die frische Aussagen-Datei `Zweitlauf/B016Aussage.lean` (SHA-256 `8f835bf0a08c543c7e61d1ed7960bf7ca6ca2d622112835d2cafa28a5c0eab51`) läuft mit `lake env lean` ohne Fehler durch. Sowohl `B016Aussage.rank_four_two_four_ge_26` als auch `YangBounds.Transponiert444.rank_four_two_four_ge_26` hängen nur von `propext, Classical.choice, Quot.sound` ab.

## 8. git diff von `1a47909`

Verglichen wurde `1a47909` (Stand der Läufe, die in `review.notes` stehen) mit `bebced2bd2744fd7eef3a6438c330f8ff56bf6c1`.

```
git diff 1a47909 bebced2 -- 'lean/*.lean' 'lean/**/*.lean' lean/lakefile.toml \
    lean/lake-manifest.json lean/lean-toolchain lean/comparatorPappus.json .github/
```

**Ergebnis: leer.** Es gibt keinen Unterschied in den `.lean`-Dateien unter `lean/`, in der Lake-Konfiguration, im Manifest, in der Toolchain-Datei, in `lean/comparatorPappus.json` und unter `.github/`.

**Ganz `lean/` mit `.github/`:** Unter `lean/` unterscheiden sich nur zwei Dateien:
- `lean/palomarPappus/formalization.yaml` (gefüllt in S16-06)
- `lean/prosa/s16_abhaengigkeiten.md` (neu nach `1a47909`, Prosa)

Ohne diese beiden ist der Vergleich über `lean/` und `.github/` ebenfalls leer.

**Ganzes Repository:** Drei `.lean`-Dateien sind seit `1a47909` hinzugekommen, alle unter `erkundung/` und alle außerhalb des Lake-Projekts:
- `erkundung/steigung-150-31/lean/paket-a9-n/TorusBoundN.lean`
- `erkundung/steigung-150-31/lean/paket-a9-n/TorusCoreN.lean`
- `erkundung/steigung-150-31/lean/paket-5411/Upper5411.lean`

Deshalb zählt die Palomar-Regelprüfung jetzt 375 `.lean`-Dateien statt 372. Alle 375 erfüllen die Regeln (`PALOMAR-RULES|OK`).

## 9. Abweichungen

1. **Byte-Gleichheit nur unter `lean/` und `.github/`.** Die Byte-Gleichheit mit `1a47909` gilt für die Pfade aus Abschnitt 8, nicht für alle `.lean`-Dateien des Repositorys. Unter `erkundung/` sind drei `.lean`-Dateien dazugekommen. Die YAML sagt das schon so; der Begleitchat trägt es mit.
2. **Push-Lauf abgebrochen.** Der Push-Lauf 49140295847 auf demselben Commit endete mit `cancelled`; an seine Stelle trat der Dispatch-Lauf 49140335894. Ergebnisse hat er keine.
3. **Second run mit `ref`.** Er wurde mit `ref` = volle Commit-ID gestartet, weil der Workflow ohne diesen Input `main` prüft. Der Log nennt den richtigen Commit.
4. **Laufzeit Lauf A.** Für Lauf A gibt es nur eine Gesamtzeit (15m10.692s), in der NanoDa mitläuft. Eine eigene Zeit allein für NanoDa nennt der Log nicht.
5. **Wartezeit der Jobs.** Der Comparator wartete etwa 30 Minuten auf freie Runner, der Second run etwa 37 Minuten. Am Ergebnis ändert das nichts.

Sonst gibt es keine Abweichung. Es gibt keinen roten Schritt, keine Fehlermeldung, keine Zeile `DIFFERS`, kein `sorry` außerhalb der Aussagen-Dateien und kein Axiom außer `propext`, `Quot.sound` und `Classical.choice`.
