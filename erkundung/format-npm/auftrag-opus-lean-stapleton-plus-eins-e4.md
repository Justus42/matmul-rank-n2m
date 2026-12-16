Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Stapleton + 1 in Lean (Erkundung), Etappe E4

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Stand

E1 bis E3 bauen ohne `sorry` (`erkundung/format-npm/lean/paket-stapleton/bericht.md`, #1373 und #1376). Lies zuerst den Abschnitt „Etappe E3“, besonders §E3.5 („Was zu E3 noch fehlt“) und §E3.6 (Schätzung). Der Plan steht in `erkundung/format-npm/opus-buendelung-stapleton-yang.md` §4.2. Die Nummern beziehen sich auf S1, `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`.

## Ziel

1. **Rest von E3:** der Gleichheitsfall von (10). Bei k = 2d − 1 und s ≥ 2 gilt 𝒜B(D_R) = B, und die G_i spannen U′.
2. **E4:**
   - (7w) über Lemma 8 (Zerlegung row M = R^{⊕a} ⊕ C, ι₁*);
   - (8), (12) und (13);
   - der Ausschluss (d,a) ≠ (3,2);
   - die Verbindung der Basiswahl aus E1 mit `genAlg`. Das ist die Frage aus §E3.5 Punkt 2: Genügen die Invarianzsätze, oder braucht es die Erhaltung von `QuadPolar` unter einem Basiswechsel in X?

E5 (⟨4,3,m⟩) beginnst du nicht.

## Regeln

- Wie bei E1 bis E3: Jede Datei beginnt mit `module`.
- Kein `sorry` außer im Endsatz der Aussagen-Datei, kein `native_decide`, keine eigenen Axiome.
- Bau in Actions über `paket-stapleton-module.txt`.
- Ändere keine Datei unter `lean/`. Ändere keine fertige Datei aus E1 bis E3, außer um sie zu ergänzen.
- Höchstens zwei Sitzungsstunden in diesem Lauf. Reicht das nicht, liefere den Stand: Was baut, was fehlt, wo hakt es? Ein weiterer Lauf mit derselben Auftragsdatei setzt dann fort. Er liest zuerst `bericht.md`.

## Form

Ergänze `bericht.md` um einen Abschnitt „Etappe E4“ mit:
- Lesestand;
- neuen Dateien;
- `#print axioms`;
- Bauweg und Actions-Lauf;
- Stand;
- aktualisierter Schätzung für E5 und E6.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
