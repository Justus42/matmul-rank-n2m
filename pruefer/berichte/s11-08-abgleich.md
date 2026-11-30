# S11-08: Aussagen-Abgleich zu B-037 (`lower_bound_family3`)

Prüfer: Thread S11-08 (Stufe 11). Auftrag: Protokoll Abschnitt 5.1 Punkt 3.

## Urteil

**stimmt überein.** Der Lean-Satz `MatMulRank.lower_bound_family3` in `lean/MatMulRank/ChallengeFamily3.lean` am Commit `fedb3f6bd95f4e7c94fd55691c3228c3eb674de6` ist mit den Definitionen dieser Datei genau die Aussage aus `behauptungen/B-037.md`. Die Abweichungen, die ich gefunden habe, betreffen nur Kommentare und die Form des Actions-Laufs, nicht die Aussage (siehe unten).

## Gelesen

- `CLAUDE.md` auf `main` (Commit `c42219d36fdc4f006aa95525a696020ad9e2f896`)
- `PROTOKOLL.md` auf `main`, nur Abschnitt 5 (gleicher Commit)
- `behauptungen/B-037.md` auf `main` (gleicher Commit)
- `lean/MatMulRank/ChallengeFamily3.lean` am Commit `fedb3f6bd95f4e7c94fd55691c3228c3eb674de6`, Blob `de80363889cf423455cbfa31a1e3360fe00c360d`, sha256 `8a9e9b6faa6231ddaa1219130af5ef6d68bc29a4a7dbde731e874e72d0a9adfb` (beides selbst nachgerechnet, stimmt mit B-037 überein)
- Log des Actions-Jobs 141727970806 (Lauf 46383486933, Job „Build lean/ and report axioms“)

## Begründung

### Wortlaut

B-037 nennt: `MatMulRank.lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) : 24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)`.
Die Datei enthält in `namespace MatMulRank` in Zeile 99 bis 101:

```lean
theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3) := by
  sorry
```

Zeichengleich bis auf den Zeilenumbruch. Zeilennummern 99 (Satz) und 101 (`sorry`) stimmen mit B-037.

### Körper

`(K : Type u) [Field K]`, universenpolymorph, keine weitere Typklasse (keine Charakteristik, keine Endlichkeit, kein algebraischer Abschluss, keine Entscheidbarkeit). Das ist „jeder Körper“ aus B-037.

### Format

`BilinearAlgorithm K n l m r` multipliziert `A : Matrix (Fin n) (Fin l) K` mit `B : Matrix (Fin l) (Fin m) K`. Mit `n = 3`, `l = 2`, `m = 5 * k + 3` ist das das Produkt einer 3×2- mit einer 2×(5k+3)-Matrix, also ⟨3,2,5k+3⟩ in der üblichen Schreibweise ⟨n,l,m⟩. Die Reihenfolge der Argumente in `tensorRank K 3 2 (5 * k + 3)` entspricht der Reihenfolge in B-037. (Der Rang ist ohnehin unter Vertauschung der drei Formate invariant, das wird hier aber nicht gebraucht.)

### `tensorRank`

- `BilinearAlgorithm` verlangt `r` K-lineare Formen `alpha k` auf den n×l-Matrizen, `r` K-lineare Formen `beta k` auf den l×m-Matrizen, `r` Matrizen `coeff k` der Größe n×m und für alle `A`, `B` die Gleichung `A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k` mit dem gewöhnlichen Mathlib-Matrixprodukt. Da beide Seiten bilinear in `(A, B)` sind, ist das genau eine Zerlegung des Matrixmultiplikationstensors in `r` Tensoren vom Rang eins. Keine zusätzliche Bedingung (etwa Kommutativität, Symmetrie, Grenzrang, Einschränkung der Koeffizienten auf einen Teilkörper).
- `tensorRank K n l m := sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}`. Für eine nichtleere Menge natürlicher Zahlen ist `sInf` das kleinste Element, also das kleinste `r`, das ist R_K(⟨n,l,m⟩).
- Leere Menge: Mit der Mathlib-Konvention `sInf ∅ = 0` wäre `24 * k + 16 ≤ 0` falsch. Die Konvention kann die Aussage also nicht leer wahr machen, höchstens unbeweisbar. Mathematisch ist die Menge nicht leer (Schulmethode mit 3·2·(5k+3) Produkten). Die Datei beweist die Nichtleere nicht; für den Abgleich ist das nicht nötig.

### Zahlen, Voraussetzung, Richtung

- Schranke `24 * k + 16`, Format `5 * k + 3`, beides in ℕ nur mit `+` und `*`, also ohne Abschneiden (keine Subtraktion, keine Division).
- Voraussetzung `hk : 2 ≤ k`, wie „k ≥ 2“ in B-037. Keine weitere Voraussetzung.
- Richtung: untere Schranke `24 * k + 16 ≤ tensorRank …`, wie „24k + 16 ≤ R(⟨3,2,5k+3⟩)“.
- Probe k = 2: 64 ≤ R(⟨3,2,13⟩), wie in der Kopfzeile der Datei angegeben.

### Keine versteckten Annahmen

In der Datei stehen nur: die `module`-Kopfzeile, vier Importe, `@[expose] public section`, Kommentare, die beiden `structure`/`def` und der Satz. Kein `axiom`, `opaque`, `instance`, `attribute`, `notation`, `macro`, `set_option` oder `variable`. Die beiden `universe u` stehen in getrennten `namespace`-Blöcken und sind unschädlich (der Bau läuft durch). `tensorRank` im Satz löst innerhalb von `namespace MatMulRank` auf die Definition dieser Datei auf.

### Nur Lean-Kern und Mathlib

Importe (Zeilen 3 bis 6): `Mathlib.Algebra.Field.Defs`, `Mathlib.Algebra.Module.LinearMap.Defs`, `Mathlib.Data.Matrix.Mul`, `Mathlib.Order.Lattice.Nat`. Sonst nichts.

### Bau im Job 141727970806

- Ergebnis `success`, alle Schritte `success`. Toolchain `leanprover/lean4:v4.36.0`, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- Zeile 569/570 des Logs: `Built MatMulRank.ChallengeFamily3`, einzige Meldung dazu `MatMulRank/ChallengeFamily3.lean:99:8: declaration uses 'sorry'` (das gewollte `sorry`).
- Schritt zum Definitionsvergleich: `MatMulRank/ChallengeFamily3.lean: shared definitions and imports identical (33 block lines)`, verglichen mit `MatMulRank/Definitions.lean`. Diese Gleichheit habe ich nicht selbst nachgesehen, weil die anderen Dateien nicht auf meiner Positivliste stehen; für den Abgleich genügen die Definitionen dieser Datei.
- Der sorry-Bericht führt `lean/MatMulRank/ChallengeFamily3.lean:99` und `:101` als gewollte Lücke. Für `lower_bound_family3` gibt der Job kein `#print axioms` aus; das ist bei einer Aussagen-Datei mit gewolltem `sorry` folgerichtig.

## Abweichungen (klein, ohne Einfluss auf die Aussage)

1. **Gebauter Commit.** Der Job hat nicht `fedb3f6` selbst ausgecheckt, sondern den Merge-Commit `5b10692` („Merge fedb3f6… into 920e678…“, Zweig `claude/project-thread-uaf4c1`). Ich habe geprüft, dass `920e678092c8f9a17ddcf314f1113ed1c0de75f9` Vorfahre von `fedb3f6` ist und die Datei dort nicht enthält. Der Merge eines Nachfahren in seinen Vorfahren hat denselben Baum wie `fedb3f6`, die gebaute Datei ist also dieselbe. `5b10692` selbst war nicht mehr abrufbar.
2. **Kommentar am BEGIN-Marker.** Er sagt „identical in MatMulRank/Challenge.lean and MatMulRank/Definitions.lean“, das Docstring der Datei nennt dagegen `Challenge.lean`, `Challenge327.lean` und `ChallengeFamily.lean`. Nur Kommentar, ohne Wirkung.
3. **Nichtleere** der Menge in `tensorRank` steht nur im Kommentar, nicht als Lemma. Sie macht die Aussage nicht schwächer (siehe oben).
4. **Herkunftsangaben in B-037** (PR #291, Merge `7c18ccd`, Prosa-Dateien) habe ich nicht nachgesehen, sie liegen außerhalb meiner Positivliste.

## Offenlegung

- **Projektgedächtnis.** Eingeblendet war mir zu Beginn der Index `MEMORY.md` mit allen Zeilen (Projektregeln, Stufe 11, Fremdmodell, Prüferaufträge, Verweise auf die Einträge `verfahren-datenformat` und `lean-project-ci`, deren Inhalt nicht). Während der Arbeit wurde mir zusätzlich der Eintrag `lean-yang-bounds` eingeblendet (Stufe 1: Lake-Projekt `yang_bounds`, ein `tensorRank` über `Nat.find` in `YangBounds/Basic.lean`). Er betrifft eine andere Datei und Definition; ich habe ihn nicht verwendet. Ein Urteil zu B-037 stand in keinem davon.
- **Außerhalb der Positivliste.** Ich habe `git ls-tree` auf `920e678…` (nur, ob die Datei dort existiert) und `git merge-base` ausgeführt, um den gebauten Merge-Commit einzuordnen, und `git ls-tree` auf `pruefer/` auf `main`, um den Zielordner anzulegen (gesehen: `README.md`, `abgleich`, `python`, `rust`; nicht geöffnet). Keine weitere Datei geöffnet, keine Pull-Request-Diskussion gelesen.
- **Spuren.** B-037 nennt die Aufträge S11-01 und S11-05 und Prosa-Dateien unter `lean/prosa/` (nicht geöffnet). Die Datei verweist in Kommentaren auf andere Aussagen-Dateien. Das Job-Log nennt im Schrittnamen „S5-08, S9-04, S11-05“ und Gerüste `<3,2,7>` und `<3,2,5k+2>`. Ein Urteil zu B-037 habe ich nirgends gesehen; ein erwünschtes Ergebnis war mir nicht genannt.
- Kein Status gesetzt. Keine Fremdmodell-Anfrage, keine Subagenten.
