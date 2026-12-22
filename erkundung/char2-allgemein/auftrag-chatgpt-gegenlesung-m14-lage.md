Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Gegenlesung von Opus' Lage bei m = 14, §§2–5

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, eigene Programme als ZIP mit `run.sh`.

## Gegenstand

`erkundung/char2-allgemein/opus-m14-f2-lage.md` §§2–5 mit den Programmen in `opus-m14-f2-lage/` (Opus, nicht gegengelesen). Kern:
- **Profilliste (§2):** Für einen binären 69er bleiben 14.1, 14.2, 14.3, 14.7 und 14.8. Davon sind 14.1 und 14.2 nach deinen eigenen Berichten typ-3000/typ-4001 erledigt.
- **§3.1:** f₁ ≤ 1 in 14.7 und 14.8 ohne die 65. Lemma S mit B-040 gibt f₁ ≤ 2; bei f₁ = 2 erbt der 64er nach deinem Satz P n′ = 5, und einen solchen 64er gibt es nicht.
- **Satz P′ (§3.2, neu):** Für eine binäre Ebene U mit f(U) ≥ 4 (g = 0) gilt n′ ≥ n − 1. Daraus folgt f₂ ≤ 3 in 14.7/14.8 mit der 59 und dem C₁₂-Ausschluss. Bei Ebenen der Dimension drei trägt der Schluss nicht.
- **§§4–5:** Paarzählung, Übertrag der 13.3-Werkzeuge, null Spielraum der Schlussbilanzen bei 14.3.

## Ziel

Gib ein Urteil, ob §§2–5 tragen. Prüfe besonders:
- Satz P′ (der neue Schritt): Beweis, Voraussetzungen und die Rechnung `adm.py`;
- die Folgerung f₁ ≤ 1 für n = 5: Gibt es wirklich keinen binären 64er mit n′ = 5?
- die Profilliste: Lass `profile.py` laufen und baue mindestens einen Filter unabhängig nach.

Lass `run.sh` selbst laufen.

Form:
- **Teil 1** zuerst und vollständig: Urteil je Prüfpunkt (trägt, trägt mit Korrektur, trägt nicht) und ein Gesamturteil.
- **Teil 2:** höchstens drei vermutete Punkte.

**Abbruchregel:** höchstens drei Stunden.

## Lieferung

- Bericht `chatgpt-gegenlesung-m14-lage.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage gekennzeichnet als hergeleitet, nachgerechnet oder übernommen.
- Eigene Programme als ZIP mit `run.sh`. `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
