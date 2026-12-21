Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): C₁₂, Gegenlesung der Eingänge und Nachbau der Grad-eins-Lifts

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-c12-eingaenge`.

## Lage

Alle Reste von C₁₂ über F₂ sind ausgeschlossen und gegengelesen (Nr. 1: `opus-gegenlesung-c12-nr1.md`; Nr. 2, Nr. 7, Nr. 8: `gegenlesung-c12-nr2-nr7.md`, Fable). Fable (Teil 2, Punkt 3) nennt die dünnsten Stellen: Die Ausschlüsse hängen an wenigen Eingängen, die bisher nur als Fundstellen nachgeschlagen wurden, und Nr. 2 Grad eins ruht allein auf Suchprogrammen.

## Ziel

1. **Gegenlesung der Eingänge**, zweiteilig (Teil 1 Urteil, Teil 2 höchstens drei vermutete Punkte): `chatgpt-c12-f2-e11-hebel.md` §3 und §5 (formale Budgets und H-Kerne bei (11, 20), (11, 21), (12, 23)) und `chatgpt-c12-restfaelle.md` §1 und §2 (Y-Atome, gemeinsamer Fehlerkern; Rang-3-Normalform mit genau zwei Ausnahmen, Q₄ ∝ EE′, Q = cQ_F + EL + B′R), jeweils mit den dort genannten Quellen.
2. **Unabhängiger Nachbau** der beiden Grad-eins-Ausschlüsse von Nr. 2 (Einzelatom: `chatgpt-c12-gemeinsamer-lift.md` §§1–3; Dreieratom: `chatgpt-c12-atomreste.md` §2), ohne Code der vorhandenen Programme. Prüfe dabei Fables Frage, ob die Paare mit E₀ ≠ 0 schon an einer konstanten Spaltenrelation in Z₄ oder am Budget der binären H-Kanäle fallen.

**Abbruchregel:** höchstens acht Rechenblöcke; Teil 1 zuerst.

## Lieferung

Ein Bericht `erkundung/a10-a12/opus-c12-eingaenge.md`, Programme mit Ausgaben unter `opus-c12-eingaenge/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
