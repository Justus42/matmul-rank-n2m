# S18-04: Aussagen-Abgleich durch den Prüfer

Gegenstand: `lean/MatMulRank/ChallengeRankNine.lean` im Stand von Commit
`8eb2e64a4a8f6723b4b3778af101e0f9463a515d`, Satz `rank_three_two_nine_eq_45_all`.

## Urteil

**bestätigt.** Der Lean-Satz ist die behauptete Aussage „Für jeden Körper K gilt R_K(⟨3,2,9⟩) = 45“.

## Prüfung der Datei

- SHA-256 der Datei im genannten Commit:
  `138f0a641819f5a5d28b9e368e58586fff84a1773bf8c5bd49d6c905f8c8ca63`. Sie stimmt mit dem Auftrag überein.

## Begründung

### Format und Reihenfolge der Dimensionen

Der Satz lautet

```lean
theorem rank_three_two_nine_eq_45_all (K : Type u) [Field K] :
    tensorRank K 3 2 9 = 45
```

`tensorRank K n l m` ist `sInf {r | Nonempty (BilinearAlgorithm K n l m r)}`. In
`BilinearAlgorithm K n l m r` ist `A : Matrix (Fin n) (Fin l) K` und `B : Matrix (Fin l) (Fin m) K`.
Gefordert ist `A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k`, mit `coeff k : Matrix (Fin n) (Fin m) K`.
Mit `n = 3`, `l = 2`, `m = 9` ist A eine 3×2-Matrix und B eine 2×9-Matrix. Das ist ⟨n,p,m⟩ = ⟨3,2,9⟩
in der Lesart der behaupteten Aussage: n×p mal p×m mit p = l = 2. Die Reihenfolge stimmt.

`alpha k` und `beta k` sind K-lineare Formen (`→ₗ[K] K`) auf den Matrixräumen. `coeff k` ist eine feste
Matrix. Jeder Summand ist also ein Produkt aus einer Linearform in A und einer in B, mal einer festen
Matrix. Das ist genau ein bilineares Verfahren mit r Produkten, also eine Zerlegung des Tensors in
r Rang-1-Tensoren. Die Minimalität kommt über `sInf`. `A * B` ist das gewöhnliche Matrixprodukt von Mathlib.

### Körper und Hypothesen

Die einzige Annahme ist `(K : Type u) [Field K]`, mit beliebigem Universum `u`. Es gibt keine weitere
Hypothese. Es gibt keine Annahme an Charakteristik, Endlichkeit oder Kardinalität.

### Zahlen

Die Zahlen sind 3, 2, 9 in dieser Reihenfolge und rechts 45. Sie stimmen mit der Aussage überein. Die
Docstrings im Satz und in der Tabelle der Kopfzeile nennen dieselben Werte.

### Definitionsblock

Ich habe aus beiden Dateien den Block von `-- BEGIN SHARED DEFINITIONS` bis `-- END SHARED DEFINITIONS`
herausgeschnitten und mit `cmp` verglichen. Die beiden Blöcke sind zeichengleich. Beide haben die
SHA-256 `9adb1396197999ae47594f42cf24aace40d942f56286dbce8bd5d1d47f74ec8a`.
Auch die Kopfzeilen 1–8 stimmen in beiden Dateien zeichengleich überein, also `module`, die vier
`public import` von Mathlib und `@[expose] public section`.

### Keine Charakteristik-Annahme als Instanz

Ich habe die Datei nach `instance`, `CharP`, `CharZero`, `Fact`, `axiom`, `attribute`, `variable`,
`set_option`, `notation`, `macro` und `local` durchsucht. Es gibt keinen Treffer. Der einzige Treffer
für `open` ist `open scoped BigOperators` im gemeinsamen Block. Außerhalb des Blocks stehen nur
`namespace MatMulRank`, `universe u`, der Satz und `end MatMulRank`.

### Leere oder triviale Wahrheit

- `sInf ∅ = 0`: Wäre die Menge der Längen leer, so wäre `tensorRank K 3 2 9 = 0`, und die Gleichung
  `= 45` wäre falsch, nicht wahr. Die Konvention kann den Satz also nicht trivial wahr machen.
- Die Gleichung verlangt beides. Es muss ein bilineares Verfahren der Länge 45 geben, denn sonst läge
  45 nicht in der Menge und wäre kein Infimum. Und es darf keines der Länge ≤ 44 geben. Die
  Längenmenge ist nach oben abgeschlossen, weil man Nullprodukte anhängen kann. Das Infimum ist also
  wirklich der kleinste Rang.
- `BilinearAlgorithm` ist nicht leer bewohnbar: `correct` muss für alle A, B gelten. Kein Feld
  erlaubt es, die Bedingung zu umgehen.
- Wenn eine Dimension 0 wäre, wäre der Satz entartet. Hier ist das nicht der Fall: 3, 2 und 9 sind
  positiv.

Der Satz endet mit `sorry`. Das ist für eine Aussagen-Datei so vorgesehen. Den Beweis habe ich nicht geprüft, er gehörte nicht zum Auftrag.

## Leseliste

1. `CLAUDE.md` (eingeblendet als Projektanweisung)
2. `PROTOKOLL.md`, nur Abschnitt 5, auf `main`
3. `lean/MatMulRank/ChallengeRankNine.lean` im Commit `8eb2e64a4a8f6723b4b3778af101e0f9463a515d`
4. `lean/MatMulRank/Definitions.lean` auf `main` (`e1b6da9`)
5. der Auftrag `erkundung/stufe18/s18-04-auftrag-pruefer-aussagen.md` auf `main`

## Offenlegung

- Eingeblendet wurde die Datei `CLAUDE.md` als Projektanweisung. Sie enthält Angaben zu Stufen,
  Sammelzweigen und dazu, welche Dateien unter `erkundung/` als ungeprüft gelten. Ein Urteil zu
  dieser Behauptung enthält sie nicht.
- Um zu prüfen, ob meine Ablage schon existiert, habe ich die Dateinamen in `pruefvermerke/` nach
  „s18“ gefiltert, lokal und auf `main`. Das Ergebnis war leer. Den Inhalt einer Datei dort habe ich
  nicht gelesen.
- Die geprüfte Datei enthält Spuren anderer Dateien, aber keine Urteile. Der Docstring verweist auf
  `MatMulRank/ChallengePlusOne.lean`, `MatMulRank/Challenge.lean` und
  `MatMulRank/SolutionRankNine.lean`. Diese Dateien habe ich nicht gelesen.
- Ich habe keine Fremdmodelle und keine Subagenten eingesetzt.
