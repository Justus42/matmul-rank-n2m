# S12-16: Bericht zu L-32 (obere Schranke für ⟨3,2,8⟩)

Auftrag S12-16, Stufe 12, Runde 4, Rolle Formalisierer. Datum 30.11.2026. Dieser Bericht setzt keinen Status.

## Eingeblendet

Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-upper-3x2x6`, `hk-verfahren-a10`, `verfahren-datenformat`, `git-regeln` und `lean-build-cloud`. Benutzt habe ich daraus nichts Inhaltliches; die Technik steht in `lean/YangBounds/Upper3x2x7.lean` selbst.

## Ergebnis

- Datei `lean/YangBounds/Upper3x2x8.lean`, Satz `YangBounds.Upper3x2x8.rank_three_two_eight_le_40` (L-32), ohne `sorry`.
- Wortlaut unverändert: `theorem rank_three_two_eight_le_40 (K : Type u) [Field K] : tensorRank K 3 2 8 ≤ 40`. Auch Namensraum, Universum und Docstring des Satzes sind unverändert. **Keine Abweichung vom Wortlaut.**
- Keine Lücke gemeldet.

## Aufbau des Beweises (wie `Upper3x2x7.lean`)

1. `u`, `v`, `w`: Koeffiziententabellen `Fin 40 → Fin 3 → Fin 2 → ℤ`, `Fin 40 → Fin 2 → Fin 8 → ℤ`, `Fin 40 → Fin 3 → Fin 8 → ℤ`, ein Eintrag je Produkt in der Reihenfolge der Datei.
2. `tensor_identity`: für alle 3·2·2·8·3·8 = 2304 Indextupel ist `∑ r, u r i j * v r p q * w r s t = if i = s ∧ j = p ∧ q = t then 1 else 0`, mit `decide +kernel` (kein `native_decide`, kein Zusatzaxiom).
3. `intForm`, `intForm_apply`, `algorithm`: Übertrag mit `Int.cast` in einen beliebigen Körper `K`, Beweis der Richtigkeit wörtlich wie in `Upper3x2x7.lean`, nur mit 40 statt 35 Produkten und `Fin 8` statt `Fin 7`. Einzige Abweichung von der Vorlage: im letzten `simp` steht nur `Finset.sum_ite_eq'`, weil Lean `Finset.sum_ite_eq` im ersten Lauf als unbenutzt gemeldet hat.
4. `rank_three_two_eight_le_40 := tensorRank_le (algorithm K)`.

Importe wie in `Upper3x2x7.lean` (`YangBounds.Basic` und fünf Mathlib-Module). Bauzeit der Datei in Actions: 24 s.

## Gleichheit mit der abgelegten Verfahrensdatei

- Quelle: `verfahren/3x2x8-r40-hk71.json` auf `stufe12`, SHA-256 `ec9d78c303279d7e92496731f901c6c82985147d8c81ebe77c51d77572d35770` (derselbe Wert wie in `lean/prosa/s12_03_verfahren.md`). Die Datei ist unverändert.
- Neuer Erzeuger `lean/prosa/s12_16_erzeuger.py` (nur Python-Standardbibliothek):
  - `python3 lean/prosa/s12_16_erzeuger.py tables` prüft den SHA-256 der JSON-Datei, liest die 40 Produkte (Koeffizienten als exakte Brüche, Abbruch bei Nenner ≠ 1) und druckt die drei Lean-Definitionen. Die Tabellen in der Lean-Datei sind diese Ausgabe, unverändert eingesetzt.
  - `python3 lean/prosa/s12_16_erzeuger.py check` liest die Tabellen **aus der Lean-Datei zurück** (unabhängig vom Drucker: alle ganzen Zahlen zwischen `def u` und `def v` usw., Kommentare entfernt), vergleicht sie Eintrag für Eintrag mit der JSON-Datei und rechnet die Tensoridentität über ℤ für alle 2304 Tupel nach.
- Lauf am Ende (Stand der Lean-Datei in diesem PR):

```
$ python3 lean/prosa/s12_16_erzeuger.py check
tables in Lean file equal JSON file: True
index tuples: 2304 violations of the tensor identity: 0
```

- Gegenprobe: Mit einem absichtlich geänderten Eintrag in Produkt 40 meldet `check` `False` und 8 Verletzungen, Rückgabewert 1; danach wurde die Datei wiederhergestellt.
- Unabhängig davon prüft der Kern mit `tensor_identity`, dass die Tabellen in Lean ein Verfahren für ⟨3,2,8⟩ sind. Der Abgleich mit der JSON-Datei sichert zusätzlich, dass es *dasselbe* Verfahren ist.

## Lauf in GitHub Actions

Workflow „Lean build (own project lean/)“ auf PR #338.

- Erster Lauf, Kopf `e2709fa`: Lauf 46479401075, Job 142062324232, grün. `SORRY: 19 declaration(s)` (vorher 20 im Gerüst, alle übrigen in `R328*`-Dateien), keine in `Upper3x2x8.lean`. Axiom-Bericht: `AXIOM-RESULT|YangBounds.Upper3x2x8.rank_three_two_eight_le_40|propext, Classical.choice, Quot.sound`, Einordnung `[STANDARD]`.
- Der maßgebliche Lauf auf dem letzten Kopf (mit diesem Bericht und dem gekürzten `simp`) steht in der Meldung an den Orchestrator.

Lokal wurde nicht gebaut: der Mathlib-Cache (`lakecache.blob.core.windows.net`) und `releases.lean-lang.org` sind aus dieser Umgebung nicht erreichbar.

## Geänderte und neue Dateien

- geändert: `lean/YangBounds/Upper3x2x8.lean`
- neu: `lean/prosa/s12_16_erzeuger.py`, `lean/prosa/s12_16_bericht.md`

`Axioms.lean`, `lean_report.py`, Workflows, Aussagen-Dateien und `verfahren/` sind unverändert; dort war keine Änderung nötig.
