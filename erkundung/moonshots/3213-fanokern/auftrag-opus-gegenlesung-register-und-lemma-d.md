Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung der Registerregeln von D3 und von Lemma D

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Anlass

Im Zweig g = 0, θ ≥ 1 des Profils 13.3 sind alle π′ = 1 bis 5 leer und gegengelesen (Lesenotiz `erkundung/moonshots/3213-fanokern/begleitchat-lesenotiz.md`, letzte Einträge). Zwei Eingänge, auf denen mehrere Gegenlesungen aufbauen, sind selbst noch nicht gegengelesen:
1. **Die Registerregeln von D3 §§5–6** (`chatgpt-13-3-pi-drei.md`), aus denen die 111 Eingangszeilen und die Seitentupel bei π′ = 3 entstehen, samt den Programmen in `chatgpt-13-3-pi-drei/`. Vorbehalt V1 in `opus-gegenlesung-13-3-pi-drei.md`: Opus hat dort das Register aus diesen Regeln neu erzeugt, die Regeln selbst aber nicht geprüft.
2. **Lemma D** (k_H ≥ 12 − u). Die Gegenlesungen zu π′ = 1, 2 und 3 und `gegenlesung-paarzahl.md` übernehmen es jeweils. Finde zuerst seine Quelle im Repo; sie heißt in den Texten „Fables Lemma D“.

Die Paarzahl aus `chatgpt-straffe-kette-13-3.md` §2.1 ist durch `gegenlesung-paarzahl.md` schon gegengelesen. Sie gehört nicht zum Auftrag.

## Teil 1: Urteil (zuerst und vollständig)

- **D3 §§5–6:**
  - Folgen die Regeln aus den gegengelesenen Eingängen (D3 bis §4.1 nach GK, Paarzahl nach GP)?
  - Ist die Erzeugung der Zeilen vollständig, also keine zulässige Zeile ausgelassen?
  - Setzen die Programme genau die Regeln um?
  - Lass `run.sh` selbst laufen. Baue mindestens eine Regel unabhängig nach, die Zeilen ausschließt, und keine, die nur Zeilen aufzählt.
- **Lemma D:**
  - Quelle, Aussage und Beweis.
  - Welche Eingänge braucht es? Insbesondere: Braucht es die 55, die 60, die Punktdirektheit oder C₁₂?
  - Trägt es für alle π′ und u, in denen es benutzt wird?

Urteil je Prüfpunkt: trägt, trägt mit Korrektur (welche) oder trägt nicht (warum). Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Am Ende steht ein Gesamturteil.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte, keine ausgeführten Beweise.

## Rahmen

- Rechenblöcke höchstens 30 Minuten, insgesamt höchstens vier Stunden. Ist ein Punkt bis dahin offen, benennst du ihn.
- Lieferung: genau eine Datei `erkundung/moonshots/3213-fanokern/opus-gegenlesung-register-und-lemma-d.md`, dazu ein gleichnamiger Ordner für Code und Ausgaben. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig von `main`, Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil.
- Keine Statuswörter außer „vermutet“. Keine Fremdmodelle.
