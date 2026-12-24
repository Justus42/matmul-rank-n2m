Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Sechzehner-Satz, straffe Verfahren mit einem Defekt und einer einzigen Relation

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`, dann `versuche/V-SZ-sechzehner-satz.md` und `versuche/V-SS-sechzehner-schlupf.md`.

## Lage

Die Frage lautet: Erzwingt über F₂ eine Ersparnis k = 1 die Breite m ≥ 16? Für straffe binäre Verfahren sind zwei Fälle erledigt, beide nicht gegengelesen:
- **Straff und punktdirekt:** keines der Länge 5m − 1 für m ≤ 15. Fable hat das bis m = 13 gezeigt (`erkundung/moonshots/claude/fable-sechzehner-satz.md`, Satz G), Opus für m = 14 und 15 (`opus-sechzehner-keimpaare.md`).
- **Straff mit Defekt:** Unter der Induktionsvoraussetzung (IH_m) hat ein solches Verfahren höchstens einen Defekt (`opus-sechzehner-schlupf.md`, P2), und es bleiben nur sieben Profile (P3):
  - m = 13: ein Profil mit b = 1;
  - m = 14: ein Profil mit b = 1;
  - m = 15: eines mit b = 1, drei mit b ∈ {1, 2} und eines mit b = 2.

In den Fällen mit b = 1 zeigt P4: Die einzige Ω-Relation T ist punktdirekt, hat nach Fables Aussage E mindestens zehn Gruppen und trifft die Defektfarbe in genau drei Punkten. Zählen trägt dort nicht mehr (§7). Nötig ist eine endliche Aufzählung, wie in `opus-sechzehner-schlupf.md` §7 skizziert: T vom Keimtyp oder mit mindestens elf Gruppen, dazu ein affiner Defekt vom Typ Aff3 oder Aff4 an mindestens sechs Punkten der Defektfarbe, getragen von höchstens m + 1 − |T| übrigen Stellen und den drei Gruppen von T.

## Ziel

Ein Ziel: **die drei Profile mit b = 1 ausschließen** (m = 13, m = 14 und das erste bei m = 15). Für jedes Profil ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Hängestelle.
- Führe dazu die Aufzählung aus.
- Die vier übrigen Profile bei m = 15 (b ∈ {1, 2} und b = 2) bearbeitet Dot parallel (`erkundung/moonshots/auftrag-chatgpt-sechzehner-defekt-m15.md`). Fass sie nicht an.
- Nutze die Typenliste und Programme aus `opus-sechzehner-keimpaare/` und `opus-sechzehner-schlupf/` sowie Dots Flaggenpreis P3 (`erkundung/char2-allgemein/chatgpt-sechzehner-flaggenpilot.md` §2), wo er greift.
- Eingänge wie in den beiden Berichten, also (IH_m) als Induktionsvoraussetzung. Die Werte R₂(m) = 5m für m ≥ 10 und die Fallanalysen dahinter sind **keine** Eingänge.

**Abbruchregel:** Gibt es bei einem Profil nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Genau eine Datei `erkundung/moonshots/claude/opus-sechzehner-defekt.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tafel mit Ergebnis, Belegart und Geltung.
- Dazu ein gleichnamiger Ordner mit allen Programmen, Referenzausgabe und POSIX-`run.sh`, mit Rückgabecode 0 auch bei gesetztem PYTHONSAFEPATH. Das Skript enthält **Gegenproben**: Mindestens zwei Filterstufen laufen absichtlich verfälscht, und der Referenzvergleich erkennt das.
- Eigener Zweig von `main`, Pull Request an `main`. Der Titel beginnt mit `opus-sechzehner-defekt` und nennt keine Ziffern, Zahlwörter oder Urteile. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.
