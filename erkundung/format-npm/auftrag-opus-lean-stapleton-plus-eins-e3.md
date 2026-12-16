Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Stapleton + 1 in Lean (Erkundung), Etappe E3

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Stand

E1 und E2 bauen ohne `sorry`, das Tor ist erreicht (`erkundung/format-npm/lean/paket-stapleton/bericht.md`, #1373). Der Plan steht in `erkundung/format-npm/opus-buendelung-stapleton-yang.md` §5, die Aufwandsschätzung in `bericht.md` §6.

## Ziel: Etappe E3

E3 umfasst:
- den generischen Punkt mit einer (a+1)×(a+1)-Matrix T und a Ableitungen ∂/∂T₀ᵢ, als Anpassung von `SquareGeneric`/`RectGeneric`;
- die Rückkehrabbildungen nach U;
- (9) je Ableitung;
- die gewichteten Quadriken;
- die Zweikernbarriere;
- (10) und (11) in S1 (`erkundung/format-npm/chatgpt-stapleton-plus-eins.md`).

Wenn es sich anbietet, schließe E4 an: (7w) über Lemma 8, (8), (12), (13) und den Ausschluss (d,a) ≠ (3,2).

## Regeln

- Wie bei E1/E2: Jede Datei beginnt mit `module`.
- Kein `sorry` außer im Endsatz der Aussagen-Datei, kein `native_decide`, keine eigenen Axiome.
- Bau in Actions über `paket-stapleton-module.txt`.
- Ändere keine Datei unter `lean/`. Ändere keine fertige Datei aus E1/E2, außer um sie zu ergänzen.
- Höchstens zwei Sitzungsstunden in diesem Lauf. Reicht das nicht, liefere den Stand: Was baut, was fehlt, wo hakt es? Ein weiterer Lauf mit derselben Auftragsdatei setzt dann fort. Er liest zuerst `bericht.md`.

## Form

Ergänze `erkundung/format-npm/lean/paket-stapleton/bericht.md` um einen Abschnitt „Etappe E3“ mit:
- Lesestand,
- neuen Dateien,
- `#print axioms`,
- Bauweg,
- Stand,
- aktualisierter Schätzung für die übrigen Etappen.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
