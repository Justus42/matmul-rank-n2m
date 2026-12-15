Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Obergrenze R(⟨4,2,5⟩) ≤ 32 in Lean, Charakteristik ≠ 2

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 10, 11, 15). Regel 1 gilt wie die Ausnahme für Prüfer: Lies nur, was dieser Auftrag nennt, und was du zum Nachschlagen brauchst.

## Ziel

```lean
theorem rank_four_two_five_le_32 (K : Type u) [Field K] (h2 : (2 : K) ≠ 0) :
    tensorRank K 4 2 5 ≤ 32
theorem rank_four_two_five_eq_32 (K : Type u) [Field K] (h2 : (2 : K) ≠ 0) :
    tensorRank K 4 2 5 = 32
```

Die zweite Aussage folgt mit der Untergrenze `n425_rank_ge_final` (`erkundung/n2n/lean/paket-425/C425End.lean`). Formuliere über der Definition, die auch `BundleStatements.lean` benutzt (`MatMulRank.tensorRank`), und benutze die Brücke `tensorRank_eq_yangBounds`, wo nötig.

## Quelle des Verfahrens

Das 32er-Verfahren (AlphaEvolve) aus dem FMM-Katalog der Universität Lille, Datei `2x4x5_tensor.mpl.bz2`. Abruf, exakte Prüfung und Körperbereich stehen in `erkundung/claude-425-pruefung/bericht.md` §3a und `erkundung/claude-425-pruefung/check_32.py`: Koeffizienten in {0, ±1/2, ±1, ±2}, Nenner höchstens 2. Lizenz und Herkunft nach Regel 10 klären und im Bericht nennen. Es ist ein Verfahren für ⟨2,4,5⟩; bringe es durch Vertauschen der Indizes in die Form ⟨4,2,5⟩ und nenne die Umrechnung.

## Vorgehen (Vorschlag, frei abänderbar)

Nach dem Vorbild von `lean/YangBounds/Upper4x2x4.lean`: Koeffizienten als ganze Zahlen mit gemeinsamem Nenner, eine ganzzahlige Tensoridentität (mit Faktor 2^k auf der rechten Seite) per `decide +kernel` (kein `native_decide`), dann Übertragung in einen Körper mit (2 : K) ≠ 0. Die Koeffiziententabellen maschinell erzeugen und den SHA-256 der Quelldatei im Kopf nennen.

## Dateien

- `erkundung/n2n/lean/paket-425-obergrenze/Upper4x2x5.lean` (und weitere Dateien im selben Ordner, falls nötig), jede mit `module` in der ersten Zeile, kein `sorry`, kein `native_decide`, keine eigenen Axiome.
- Die Verfahrensdatei als Daten im selben Ordner (nicht unter `verfahren/`).
- An `erkundung/n2n/lean/paket-425-module.txt` anhängen (nur anhängen). Keine anderen Dateien ändern, keinen Workflow.
- Bericht `erkundung/n2n/lean/paket-425-obergrenze/bericht.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, mit Lesestand, Quelle und Lizenz, Umrechnung, `#print axioms`.

## Abbruchregel

Zwei Sitzungsstunden. Wird der Kernel-Check zu langsam, liefere den Stand mit Laufzeitangaben.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
