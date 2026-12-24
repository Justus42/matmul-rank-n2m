Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Sechzehner-Satz ohne Straffheit und Punktdirektheit

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`, dann `versuche/V-SZ-sechzehner-satz.md`.

## Frage

Hat ein binäres Verfahren für ⟨3,2,m⟩ mit Ersparnis k = 1 notwendig m ≥ 16? Fable hat das für straffe, punktdirekte Verfahren bis m = 13 gezeigt (`erkundung/moonshots/claude/fable-sechzehner-satz.md`, Satz G). Den straffen punktdirekten Fall bei m = 14 und 15 bearbeitet ein paralleler Auftrag (`opus-sechzehner-keimpaare`); fass ihn nicht an. **Dieser Auftrag nimmt sich die beiden anderen Lücken vor:**

1. **Fehlende Punktdirektheit (e_tot ≥ 1),** Fables §8.2. Dort ergibt die Zählung nur b ≥ 1, und der zweite gewichtete Vektor hat einen affinen Defekt.
2. **Nicht straffe Verfahren (Schlupf σ > 0),** §8.3. Dort fehlen die Bedingungen (G), (L) und (S). Die Bilanz hätte die Form m ≥ 16k + 8(σ₂ + σ₃) − σ₁ + …, und der Schlupf σ₁ (abhängige Klassen) schadet.

## Neue Werkzeuge

Dots Flaggenpilot `erkundung/char2-allgemein/chatgpt-sechzehner-flaggenpilot.md` (nicht gegengelesen):
- **P3:** ein Dreipunkt-Gruppenpreis je Flagge, ohne Straffheit und ohne Punktdirektheit.
- **Exakt 21 Flaggenpartitionen** statt 168.
- **Globale Bilanz 4D_G + 3e_tot ≥ 24k.** Sie ist für sich zu schwach, behandelt aber genau die beiden Lücken dieses Auftrags.

Dazu Fables Aussagen A und B, die für jedes binäre Verfahren gelten, und sein früherer Bericht `fable-ersparnis-und-steigung.md`.

## Ziel

Zeige für k = 1 eine der beiden Lücken:
- dass Punktdirektheit erzwungen ist oder ihr Fehlen genug kostet, oder
- dass Schlupf erzwungen klein ist oder genug kostet.

Die beiden Lücken dürfen in beliebiger Reihenfolge angegangen werden. Ein Teilergebnis ist ebenfalls wertvoll, etwa „σ₁ = 0 bei k = 1“ oder „e_tot ≤ 1“. Den Weg wählst du selbst. Unwahrscheinlichere Routen sind erwünscht, wenn du sie begründest. Die Werte R₂(m) = 5m für m ≥ 10 und die Fallanalysen dahinter sind **keine** Eingänge.

**Abbruchregel:** Gibt es auf einem Weg nach drei Ansätzen keinen Fortschritt, beende ihn und benenne die Hängestelle. Leg gescheiterte Wege unter `versuche/` ab.

## Lieferung

- Genau eine Datei `erkundung/moonshots/claude/opus-sechzehner-schlupf.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tafel mit Aussage, Geltung und Belegart (hergeleitet, nachgerechnet, übernommen, vermutet).
- Bei Rechnungen dazu ein gleichnamiger Ordner mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH) und Referenzausgabe.
- Eigener Zweig von `main`, Pull Request an `main`. Der Titel beginnt mit `opus-sechzehner-schlupf` und nennt keine Ziffern, Zahlwörter oder Urteile. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.
