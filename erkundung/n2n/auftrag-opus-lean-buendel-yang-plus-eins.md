Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Bündelsatz Yang + 1 für alle m ≥ n ≥ 4 in Lean (Erkundung)

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15). Regel 1 gilt wie die Ausnahme für Prüfer: Lies nur, was dieser Auftrag nennt, und was du zum Nachschlagen von Namen und Signaturen brauchst.

## Ziel

Ein Satz ohne Hypothese, über jedem Körper:

```lean
theorem yang_plus_one_all (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m
```

Er setzt nur vorhandene Sätze zusammen:

- n ≥ 5: `rectangle_rank_ge` (`erkundung/n2n/lean/paket-rechteck/RectSolution.lean`);
- n = 4, m ≥ 6: `n4_rank_ge_six` (`erkundung/n2n/lean/paket-n4/N4Small.lean`);
- n = 4, m = 5: `n425_rank_ge_final` (`erkundung/n2n/lean/paket-425/C425End.lean`);
- n = 4, m = 4: `rank_four_two_four_eq_26` (`lean/YangBounds/Gleich444.lean`, B-034).

Prüfe zuerst, ob die vier Sätze dieselbe Definition von `tensorRank` benutzen (`YangBounds` gegenüber `MatMulRank`). Wenn nicht, baue die Brücke so wie `RectSolution.lean` (dort über `MatMulRank.Solution`) und nenne sie im Bericht. Der Satz soll im Namensraum und über der Definition stehen, die auch `RectStatements.lean` benutzt.

## Dateien

- `erkundung/n2n/lean/paket-buendel/BundleStatements.lean`: nur der Satzkopf mit `sorry`, nach dem Vorbild von `RectStatements.lean`, höchstens 300 Zeilen, mit Kommentar, was er sagt.
- `erkundung/n2n/lean/paket-buendel/BundleSolution.lean`: der Beweis.
- `erkundung/n2n/lean/paket-buendel/bericht.md`: Bericht.
- Jede `.lean`-Datei beginnt mit der Zeile `module`. Kein `sorry` außer im Satzkopf der Aussagen-Datei, kein `native_decide`, keine eigenen Axiome.

Damit die Dateien in Actions gebaut werden: Hänge sie, wenn möglich, an eine vorhandene Bauliste unter `erkundung/n2n/lean/` an, ohne den Workflow zu ändern. Geht das nicht, ändere `.github/workflows/erkundung-n2n.yml` so knapp wie möglich und nenne die Änderung im Bericht. Andere Dateien änderst du nicht.

## Abbruchregel

Zwei Sitzungsstunden. Passen die Definitionen nicht zusammen und ist die Brücke größer als erwartet, liefere den Stand mit genauer Beschreibung der Lücke.

## Form

Bericht `erkundung/n2n/lean/paket-buendel/bericht.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Inhalt: Lesestand, Gelesenes, der Satz, die Brücke (falls nötig), `#print axioms` aus dem Lauf, Abweichungen. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
