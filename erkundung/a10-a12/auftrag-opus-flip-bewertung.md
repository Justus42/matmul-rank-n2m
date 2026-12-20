Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): bewertete Flip-Suche gegen Zufall

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten.

## Anlass

Dot schlägt vor, sich an Fu und Mortazavi (arXiv:2612.14593) anzulehnen. Dort lernt ein Modell, welche Flips im Flip-Graphen Vorrang haben sollen. Dot will das Modell nicht nachbauen, sondern eine einfache Bewertung nach dem Brent-Rest gegen reinen Zufall stellen, beide mit gleichem Aufwand. Sein Ziel ist der binäre 49er für ⟨3,2,10⟩. Ein Zweig des hypothetischen binären 64ers für ⟨3,2,13⟩ würde einen solchen 49er erzwingen (`erkundung/moonshots/3213-fanokern/chatgpt-3213-brent-aussenquotient.md`).

Deine Bestandsaufnahme (`erkundung/a10-a12/opus-bestandsaufnahme-a10-a12.md`, §8.3 und §9.2 Punkt 6) zeigt das Problem: Ohne bestandene Positivkontrolle sagt eine erfolglose Suche nach 49 nichts. Deshalb wird zuerst an Zielen gemessen, die es sicher gibt.

## Frage

Trifft eine bewertete Flip-Suche bekannte Ziele bei gleichem Aufwand deutlich öfter oder schneller als die vorhandene Zufallssuche?

1. **Bewertung festlegen.** Flips führen von einem gültigen Schema zum nächsten, der volle Brent-Rest ist also immer null. Lege eine Bewertung fest, die etwas misst, zum Beispiel den Rang des Rests nach dem Streichen eines Terms oder die Zahl der Termpaare, die zu einer Reduktion fehlen. Begründe die Wahl. Ein anderes billiges Maß ist erlaubt.
2. **Messen an bekannten Zielen.** Vergleiche Zufall und Bewertung mit gleichem Flip- oder Zeitbudget und mehreren Seeds. Gemessen werden die Trefferquote und die Zeit bis zum Treffer. Die Ziele wählst du selbst, von leicht bis schwer, zum Beispiel:
   - von einem aufgeblähten binären Schema für ⟨3,2,10⟩, etwa 52 Terme aus Hopcroft–Kerr plus Gegenreduktionen, zurück zu 50;
   - kleinere ⟨3,2,m⟩;
   - deine Kontrolle HK-65 → 64 über GF(3) bei m = 13 aus §8.3.
3. **Nur wenn die Bewertung dort klar besser ist:** ein Lauf über F₂ auf 49 für ⟨3,2,10⟩ im selben Rahmen. Ein Treffer muss mit `brent.py` exakt geprüft werden. Kein Treffer ist ein Hinweis und kein Ausschluss.

## Eingänge

- `erkundung/flipgraph/flipgraph.c`
- `erkundung/flipgraph-m10/` (`startpunkte.py`, `brent.py`, `alle.sh`, `bericht.md`)
- deine Bestandsaufnahme, §8 und Anhang A
- arXiv:2612.14593 nur als Anregung; nichts von dort übernehmen, was eine Lizenzfrage aufwirft

## Lieferung

- Ein Bericht `erkundung/a10-a12/opus-flip-bewertung.md`. Er enthält:
  - die Bewertung;
  - eine Tabelle je Ziel mit Budget, Seeds, Treffern und Medianzeit, für Zufall und für die Bewertung;
  - eine Folgerung.
  
  Kennzeichne jede Aussage als hergeleitet, gerechnet oder übernommen.
- Programme und Ausgaben in `erkundung/a10-a12/opus-flip-bewertung/`, mit `run.sh` und den Logs.
- Ein Eintrag in `versuche/`, falls die Bewertung nichts bringt.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-flip-bewertung`.
