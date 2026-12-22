Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): unabhängiger Nachbau der zwei Grad-eins-Lifts von C₁₂ Nr. 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Anlass

Die 13.3-Kette für ⟨3,2,13⟩ über F₂ stützt sich jetzt auf die C₁₂-Fallbeweise (`erkundung/moonshots/3213-fanokern/opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md`, Gesamturteil). Zwei Fälle davon tragen allein Programme von ChatGPT. Niemand hat sie bisher unabhängig nachgebaut (Front 9):
1. **Nr. 2, Einzelatom, Grad eins:** `erkundung/a10-a12/chatgpt-c12-gemeinsamer-lift.md` mit `chatgpt-c12-gemeinsamer-lift/` (`projection.cpp`, `lift.cpp`, `ausgabe.txt`).
2. **Nr. 2, Dreieratom, Grad eins:** `erkundung/a10-a12/chatgpt-c12-atomreste.md` §2 mit `chatgpt-c12-atomreste/` (`trio.cpp`, `tl.cpp`, `tl_fast.cpp`, `shards/`, `finish/`, `check-coverage.py`). Behauptet: Alle 126 Seeds sind abgeschlossen, und an vollständigen Blättern ist der Ausgaberang höchstens 10 statt 15.

## Ziel

**Baue für beide Fälle einen eigenen Prüfer.** Leite die Suche aus der Prosa der beiden Berichte und den dort genannten Eingängen her, nicht aus dem Code: Raum, Normalform, Seeds, Lift-Bedingung, Abbruchkriterium. Vergleiche danach deine Ergebnisse mit den abgelegten Ausgaben.

- Zähle, was sich zählen lässt: Seeds, Blätter, Ränge.
- Wo deine Zahlen abweichen, klärst du, ob die Abweichung am Prüfer, an der Prosa oder am Originalcode liegt.
- Lies den Originalcode erst, wenn dein eigener Prüfer steht, und dann nur, um Abweichungen zu erklären.
- Ist ein vollständiger Nachbau in der Zeit nicht möglich, baue zuerst Fall 1 ganz und von Fall 2 eine Stichprobe von Seeds, die du angibst.

**Urteil je Fall:** trägt, trägt mit Korrektur oder trägt nicht. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.

Teil 2: höchstens drei vermutete Punkte.

## Rahmen

- Rechenblöcke höchstens 30 Minuten, insgesamt höchstens sechs Stunden. Lange Läufe zerlegst du in Blöcke und hältst die Zwischenstände in Dateien fest.
- Lieferung: genau eine Datei `erkundung/a10-a12/opus-nachbau-c12-lifts.md`, dazu ein gleichnamiger Ordner mit `run.sh`, Referenzausgaben und Vergleich am Ende.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`. Ist der volle Lauf länger als 30 Minuten, hat `run.sh` einen Stichprobenmodus als Standard und einen Schalter für den vollen Lauf.
- Eigener Zweig von `main`, Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil.
- Keine Statuswörter außer „vermutet“. Keine Fremdmodelle.
