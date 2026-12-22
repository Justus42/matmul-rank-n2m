# Auftrag S18-12: Herkunftskennzeichnung von Hopcroft–Kerr und Lacelle

Stufe 18. Auftrag des Begleitchats vom 22.12.2026. Auftragsnummer `S18-12`. An: Claude Code, Opus 5.5, Effort medium.

## Anlass

Justus hat `stufe18` bei Commit `926ced2d968c4b397ff9df83f121dc69e89b48f6` erneut bei Palomar eingereicht. Die mechanische Prüfung ist bestanden (Lauf 51029661396). Die automatische Durchsicht (`codex:gpt-6.2-sol`, 22.12.2026, 14:49 UTC) meldet **keine blockierenden Probleme**. Sie macht einen Hinweis, im Wortlaut:

> Both sources are labelled `background`, although the upper-bound proof follows the Hopcroft–Kerr construction and uses diagonal formulas reproduced verbatim from Lacelle. This obscures the direct reuse in the structured provenance record. Use `other` for these component-level relationships and retain the notes identifying the adapted construction, the reused formulas, and the products found in the repository.

Die beiden Quelleneinträge stehen in `lean/palomarRankNine/formalization.yaml` (Stand `926ced2d`):
- Hopcroft–Kerr, `doi:10.1137/0120004`, Zeile 234: `relationship: background`;
- Lacelle, `arXiv:2606.13408`, Zeile 254: `relationship: background`.

## Auftrag

1. Setze bei diesen beiden Einträgen `relationship: other`. Die `note`-Felder bleiben, wie sie sind. Sie nennen bereits die übernommene Konstruktion, die wörtlich übernommenen Diagonalformeln und die im Repo gefundenen Produkte.
2. Ändere sonst nichts an den Quellen. Den Eintrag zu Yang und alle übrigen Einträge mit `background` lässt du unverändert, weil Palomar sie nicht beanstandet hat.
3. Suche im eingereichten Stand nach Stellen, die die Kennzeichnung der beiden Quellen als `background` wiedergeben, etwa Kopfkommentare der YAML-Datei, Eintragstext Fassung 4, `review.notes` und Berichte unter `erkundung/stufe18/`. Passe nur die Stellen an, die eingereicht werden und sonst der YAML widersprächen. Historische Protokolle bleiben unverändert.
4. Prüfe, dass `formalization.yaml` danach gültiges YAML ist und das Schema der vorigen Fassung erfüllt (gleiche Schlüssel, gleiche Typen). Lass die Actions auf `stufe18` laufen; alle müssen grün sein.

## Grenzen

- Keine Änderung an `.lean`-Dateien, Workflows, Comparator-Konfiguration oder `verfahren/`.
- Pull Request an `stufe18`, Titel = Auftragsnummer ohne Ziffern und Zahlwörter, ohne Urteil.
- Keine Einreichung. Das Einreichformular ruft kein Agent auf.
- Bericht `erkundung/stufe18/s18-12-bericht.md`. Er enthält den Diff der YAML, die Liste der geprüften Stellen und das Ergebnis der Actions.
