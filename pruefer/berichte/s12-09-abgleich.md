# S12-09: Aussagen-Abgleich zu B-038

Prüfer nach Protokoll Abschnitt 5.1 Punkt 3. Datum: 30.11.2026.

## Urteil

**stimmt überein.**

Der Lean-Satz `MatMulRank.rank_three_two_eight_eq_40` in `lean/MatMulRank/Challenge328.lean` (Commit `ffc8f7558fdd46899f77add4aeb1e68870a80c54`) ist mit den Definitionen dieser Datei genau die Aussage aus `behauptungen/B-038.md`: Für jeden Körper K ist R_K(⟨3,2,8⟩) = 40. Ich finde keine Abweichung in der Aussage. Kleine Abweichungen nur in Kommentaren stehen unten unter „Kleinigkeiten“; sie ändern die Aussage nicht.

Ob der Satz wahr oder bewiesen ist, war nicht meine Frage. Das `sorry` in Zeile 98 ist laut Auftrag gewollt. Einen Status setze ich nicht.

## Gelesen

| Gegenstand | Stand |
|---|---|
| `CLAUDE.md` | `main` bei `9c2b7ae25324a5308066f648f04e9fe55114c1e6` |
| `PROTOKOLL.md`, nur Abschnitt 5 | `main` bei `9c2b7ae` (dazu die Liste der Abschnittsüberschriften, um Abschnitt 5 zu finden) |
| `behauptungen/B-038.md` (6 Zeilen) | `main` bei `9c2b7ae` |
| `lean/MatMulRank/Challenge328.lean` | Commit `ffc8f7558fdd46899f77add4aeb1e68870a80c54`, Blob `7357b0c532d934778809986ee59c3bee83213f1e`, sha256 `70ca3978e5d83ed27e08ae81e379af9bc91a85ede40409fd46d522418daeb784` |
| Actions-Job 141981738329 | Metadaten und Log über die GitHub-API |

Blob und sha256 stimmen mit den Angaben in B-038 überein.

## Abgleich im Einzelnen

**Format.** B-038 meint ⟨3,2,8⟩, also das Produkt einer 3×2- mit einer 2×8-Matrix. In der Datei ist `tensorRank K n l m` über `BilinearAlgorithm K n l m r` erklärt: `alpha k` auf `Matrix (Fin n) (Fin l) K`, `beta k` auf `Matrix (Fin l) (Fin m) K`, `coeff k : Matrix (Fin n) (Fin m) K`. Der Satz setzt `tensorRank K 3 2 8`, also n = 3, l = 2, m = 8: 3×2 mal 2×8. Das passt zu ⟨3,2,8⟩ und zur Schreibweise in B-038 (`tensorRank K 3 2 8 = 40`). Die Zahlen sind Literale vom Typ ℕ.

**Körper.** Der Satz nimmt `(K : Type u) [Field K]` mit freier Universumsvariable `u` und keiner weiteren Klasse: keine Annahme zu Charakteristik, Endlichkeit, algebraischem Abschluss oder Entscheidbarkeit. `Field` ist in Mathlib der kommutative Körper. Das ist „für jeden Körper K“ aus B-038. Die Signatur stimmt wörtlich mit der in B-038 überein.

**Zahl und Relation.** Die Aussage ist die Gleichheit `tensorRank K 3 2 8 = 40` in ℕ, keine Ungleichung und keine Existenzaussage.

**`tensorRank` meint den Tensorrang.** Ein `BilinearAlgorithm K n l m r` besteht aus r K-linearen Formen α_k auf K^{n×l} (`→ₗ[K] K`), r K-linearen Formen β_k auf K^{l×m} und r festen Matrizen C_k ∈ K^{n×m} mit `A * B = ∑ k : Fin r, (alpha k A * beta k B) • coeff k` für alle A, B. Dabei ist `A * B` das gewöhnliche Matrixprodukt von Mathlib und `•` die Skalarmultiplikation von K auf Matrizen. Das ist genau eine Zerlegung des Tensors ⟨n,l,m⟩ in r Tensoren vom Rang eins (α_k ⊗ β_k ⊗ C_k), also ein nichtkommutativer bilinearer Algorithmus. Es ist weder Grenzrang noch symmetrischer Rang noch ein kommutativer (quadratischer) Algorithmus, da α_k nur von A und β_k nur von B abhängt. `tensorRank` ist `sInf {r : ℕ | Nonempty (BilinearAlgorithm K n l m r)}`. Über ℕ ist das Infimum einer nichtleeren Menge ihr kleinstes Element. Die Menge ist nichtleer (Schulmethode mit n·l·m Produkten). Wäre sie leer, ergäbe Mathlibs Konvention `sInf ∅ = 0`, und `= 40` wäre falsch, nicht leer wahr. `tensorRank K 3 2 8 = 40` heißt also: Es gibt einen bilinearen Algorithmus der Länge 40, und keinen kürzeren. Das ist R_K(⟨3,2,8⟩) = 40.

**Keine versteckten Annahmen.** In der Datei stehen kein `axiom`, kein `opaque`, kein `set_option`, keine `local instance`, keine eigene Notation, kein `variable`-Block, keine Hypothese im Satz und kein Makro. Die zweite Deklaration `universe u` (Zeile 92) steht nach `end MatMulRank` in einem neuen Namensraumblock und ist nur die Wiederholung der Universumsvariable. Die Datei enthält kein BOM, keine Wagenrückläufe, keine Tabulatoren und keine unsichtbaren Steuer- oder Formatzeichen (Unicode-Kategorien Cc außer Zeilenvorschub, Cf, Co). Alle Nicht-ASCII-Zeichen sind gewöhnliche mathematische Zeichen (ℕ, →, ₗ, ∀, ∑, •, ×, ⟨ ⟩, α, β und einige in Kommentaren).

**Nur Lean-Kern und Mathlib.** Die Datei beginnt mit `module` und importiert nur `Mathlib.Algebra.Field.Defs`, `Mathlib.Algebra.Module.LinearMap.Defs`, `Mathlib.Data.Matrix.Mul` und `Mathlib.Order.Lattice.Nat` (alle `public import`). Danach folgt `@[expose] public section`. Es gibt keinen Import aus dem eigenen Projekt.

## Der Bau im Job 141981738329

- Job „Build lean/ and report axioms“, Workflow „Lean build (own project lean/)“, Lauf 46456746195, Zweig `stufe12`, `head_sha` `ece28cfcc0408b3f215fea5219ca57f275c7ca4a`, Ergebnis `success`, 16:00:06 bis 16:03:21 UTC. Alle Schritte `success`.
- In `ece28cf` hat `lean/MatMulRank/Challenge328.lean` denselben Blob `7357b0c…`. `ffc8f75` ist Vorfahr von `ece28cf`.
- Werkzeuge: `leanprover/lean4:v4.36.0`, Mathlib-Revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- Log Zeile 782 bis 783: `⚠ [4278/4417] Built MatMulRank.Challenge328 (991ms)` mit der einzigen Meldung `warning: MatMulRank/Challenge328.lean:97:8: declaration uses sorry`. Keine weitere Warnung und kein Fehler zu dieser Datei.
- Log Zeile 1478: `Build completed successfully (4417 jobs).`
- Der Schritt zum Abgleich der gemeinsamen Definitionen meldet für diese Datei: `shared definitions and imports identical (33 block lines)` (verglichen gegen `MatMulRank/Definitions.lean`). Diese Vergleichsdatei habe ich nicht gelesen.
- Der sorry-Bericht führt `Challenge328.lean:97` und `:98` als gewollte Lücke einer Aussagen-Datei.

## Kleinigkeiten (ändern die Aussage nicht)

1. Der Kommentar in Zeile 56 sagt, der Definitionsblock sei gleich dem in `MatMulRank/Challenge.lean` und `MatMulRank/Definitions.lean`. Der Kopfkommentar (Zeile 13 bis 16) nennt stattdessen `Challenge.lean`, `Challenge327.lean`, `ChallengeFamily.lean` und `ChallengeFamily3.lean` und nicht `Definitions.lean`. Die beiden Listen passen nicht zueinander. Keine dieser Dateien habe ich gelesen. Für meinen Abgleich zählt nur der Block in dieser Datei.
2. `open scoped BigOperators` (Zeile 60) ist in neueren Mathlib-Fassungen überflüssig. Der Bau meldet dazu nichts.
3. Der Kopfkommentar nennt als obere Schranke Hopcroft und Kerr (1971), ⌈(3·3·8 + max(3,8))/2⌉ = 40. Die Rechnung stimmt ((72 + 8)/2 = 40). Es ist nur Kommentar und nicht Teil des Satzes.
4. Nicht nachgeprüft habe ich, welche `InfSet ℕ`-Instanz Lean für `sInf` wählt. Den Mathlib-Quelltext habe ich nicht gelesen, weil er nicht auf der Positivliste steht. Da die Datei nur Mathlib importiert und Mathlib für ℕ eine einzige solche Instanz hat (kleinstes Element, sonst 0), schließe ich auf diese. Das ist ein Schluss, keine Prüfung.

## Offenlegung

- **Eingeblendetes Projektgedächtnis (Regel 12):** Beim Start war mir der Index `team/silo/MEMORY.md` („Projekt: Matrizen-Multiplikation“) vollständig eingeblendet: Regeln und Rechte des Orchestrators, Vorgaben zu Stufe 12 (Runden, Tor, Fremdmodell-Anfragen, Sammelzweig `stufe12`, Hinweis, dass Prosa unter `erkundung/…` ungeprüft ist), Hinweise zu Literaturwachen, Domains und Merges, Verweise auf `verfahren-datenformat` und `lean-project-ci`. Während der Arbeit wurden mir zusätzlich die Einzeleinträge `pruefer-abgleich-s1-20`, `verfahren-datenformat`, `pruefer-python-s1-07`, `pruefer-rust` und `verfahren-randfaelle-s1-04` eingeblendet (Prüfprogramme und Datenformat der Verfahren aus Stufe 1). Keiner dieser Einträge enthält ein Urteil zu B-038 oder zu dieser Lean-Datei. Ich habe dem Orchestrator den Index zu Beginn gemeldet.
- **Außerhalb der Positivliste:** Ich habe nichts Gesperrtes geöffnet. Technisch angefallen: `git fetch` hat `origin/main` aktualisiert. Ich habe die Überschriftenliste von `PROTOKOLL.md` ausgegeben, um Abschnitt 5 zu finden. Ich habe die Zahl der Dateien in `pruefer/berichte/` gezählt (eine), ohne Namen oder Inhalt zu sehen. Ich habe in `ece28cf` nur die Blob-Kennung dieser Datei und die Vorfahrenbeziehung abgefragt. Das Job-Log nennt zwangsläufig andere Dateien und deren Axiom-Ausgaben. Ich habe dort nur nach dieser Datei gesucht.
- **Spuren früherer Arbeiten:** Im Kopfkommentar verweist die Datei auf `MatMulRank/Challenge327.lean` als Vorbild und auf weitere Aussagen-Dateien. B-038 nennt die Aussagen-Datei S12-04 und PR #319. Der Abgleichschritt im Job trägt im Namen die Auftragsnummern S5-08, S9-04, S11-05 und S12-04. Ein Prüfurteil zu B-038 habe ich vor meinem Urteil nicht gesehen. Der Auftrag nannte kein erwünschtes Ergebnis.
- Keine eigenen Subagenten, keine Fremdmodell-Anfragen, kein Eintrag ins Projektgedächtnis.
