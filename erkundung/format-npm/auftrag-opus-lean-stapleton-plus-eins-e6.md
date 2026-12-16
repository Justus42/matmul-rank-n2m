Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Stapleton + 1 in Lean (Erkundung), Etappe E6 (Endsatz)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Stand

E1 bis E5 bauen ohne `sorry` (`erkundung/format-npm/lean/paket-stapleton/bericht.md`, zuletzt #1384). Lies zuerst §E5.5 „Was bis zum Endsatz fehlt“.

## Ziel: Etappe E6

1. Nullprodukte weglassen (`removeZeroAlpha`).
2. Längen unter (n+p)m abfangen. Das ist Punkt 2 in §E5.5: Auffüllen oder ein eigener Schluss. Prüfe, ob das mit `genSN1` verträglich ist.
3. Endsatz `stapleton_plus_one_all` aus `PlusOneStatements.lean` ohne `sorry` beweisen, in einer Lösungsdatei nach dem Muster von `paket-buendel` (`BundleSolution.lean`). Dazu gehört die Brücke `YangBounds.tensorRank` ↔ `MatMulRank.tensorRank` nach dem Muster der Endsätze im Hauptbaum und von `n4_rank_ge`.
4. Comparator-Konfiguration für die Lösungsdatei, nach dem Muster der vorhandenen Pakete.

Bleibt Zeit: die Folgerungen aus `erkundung/format-npm/opus-buendelung-stapleton-yang.md` §7. Das sind die Transpositionsbrücke, die symmetrische Fassung und `plus_one_bundle`. Sie kommen in eine eigene Datei, nicht in die Aussagen-Datei.

## Regeln

- Wie bisher: Jede Datei beginnt mit `module`.
- Kein `sorry` außer im Endsatz der Aussagen-Datei, kein `native_decide`, keine eigenen Axiome.
- Bau in Actions über `paket-stapleton-module.txt`.
- Ändere keine Datei unter `lean/`. Ändere keine fertige Datei aus E1 bis E5, außer um sie zu ergänzen.
- Höchstens zwei Sitzungsstunden in diesem Lauf. Reicht das nicht, liefere den Stand: Was baut, was fehlt, wo hakt es? Ein weiterer Lauf mit derselben Auftragsdatei setzt dann fort.

## Form

Ergänze `bericht.md` um einen Abschnitt „Etappe E6“. Er enthält:
- Lesestand;
- neue Dateien;
- `#print axioms` des Endsatzes;
- Bauweg und Actions-Lauf;
- Stand;
- was für eine Überführung in den Hauptbaum zu beachten ist, zum Beispiel Namenskonflikte oder Dateigrößen.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
