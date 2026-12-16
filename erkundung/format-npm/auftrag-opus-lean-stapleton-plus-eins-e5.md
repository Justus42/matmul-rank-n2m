Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Stapleton + 1 in Lean (Erkundung), Etappe E5

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Stand

E1 bis E4 bauen ohne `sorry` (`erkundung/format-npm/lean/paket-stapleton/bericht.md`, #1373, #1376, #1380). Lies zuerst den Abschnitt „Etappe E4“, besonders §E4.3 (Basisfrage, Hinweise für E5) und §E4.6 (Stand und Schätzung). Die Nummern beziehen sich auf S1, `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`, dort §7.

## Ziel: Etappe E5, der Fall ⟨4,3,m⟩ (d = 3, a = 2)

Nach §E4.6 umfasst E5:
- das verstärkte Sternbudget für d = 3 (h ≥ 2ρ + δ + t);
- (14) samt k = 5;
- die Büschelnormalform mit dem dritten Schur-Koeffizienten;
- q ∈ {2,3,4}, mit q = 4 und q = 3 über (11) und `returns_span` oder über `coupling_bound` aus `paket-n4`;
- das Glied vom Rang 2.

Für die Basiswahl stehen die E1-Sätze zur Verfügung. Bleibt Zeit, schließe den Ausschluss (d,a) = (3,2) als eigenen Satz ab. E6 beginnst du nicht.

## Regeln

- Wie bisher: Jede Datei beginnt mit `module`.
- Kein `sorry` außer im Endsatz der Aussagen-Datei, kein `native_decide`, keine eigenen Axiome.
- Bau in Actions über `paket-stapleton-module.txt`.
- Ändere keine Datei unter `lean/`. Ändere keine fertige Datei aus E1 bis E4, außer um sie zu ergänzen.
- Höchstens zwei Sitzungsstunden in diesem Lauf. Reicht das nicht, liefere den Stand: Was baut, was fehlt, wo hakt es? Ein weiterer Lauf mit derselben Auftragsdatei setzt dann fort. Er liest zuerst `bericht.md`.

## Form

Ergänze `bericht.md` um einen Abschnitt „Etappe E5“ mit:
- Lesestand;
- neuen Dateien;
- `#print axioms`;
- Bauweg und Actions-Lauf;
- Stand;
- aktualisierter Schätzung für E6.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
