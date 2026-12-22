Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3 bei π′ = 4, die 71 übrigen Zeilen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien unter `erkundung/moonshots/3213-fanokern/`. Bei π′ = 4 bleibt nur θ = 2 mit (u, d_Ω, q_Ω) = (0, 1, 1). Deine beiden letzten Berichte (nicht gegengelesen) geben zwei Werkzeuge:

- `chatgpt-13-3-pi-vier-theta-zwei.md`: gemeinsamer Keilraum. Der Binärzweig σ = 0 fällt bei max β_c ≤ 8. Bei σ ≠ 0 hat der Koeffizientenspann höchstens Dimension zwei. Dazu der Rangpreis 2h + max(⌈(12−h)/2⌉, ⌈(j−1)/3⌉) ≤ 17. Register: 73 Zeilen, 3 965 Breitensignaturen (`chatgpt-13-3-pi-vier-theta-zwei/ref/rest.jsonl`).
- `chatgpt-13-3-dambrosio-transfer.md`: Acht-Slot-Bilanz im Quotienten X/W₀. Damit fallen (8, 12, (4,8,8)) und (8, 13, (5,8,8)). Allgemein gilt Rang ≤ 3 dim F₀ + t.

Damit bleiben 71 Zeilen. Am Achterrand sind es noch fünf: j = 12 mit r = (5,7,8), (6,6,8), (6,7,7) und j = 13 mit r = (6,7,8), (7,7,7). Darunter liegen die Zeilen mit κ₀ ≤ 7 bis hinunter zu κ₀ = j = 0.

## Ziel

**Die 71 Zeilen bei π′ = 4 ausschließen.** Beginne mit den fünf Achterrand-Zeilen, dann weiter nach unten. Den Weg wählst du. Naheliegend ist, beide Werkzeuge im selben Modell gemeinsam festzuhalten statt nacheinander. Für (6,7,8) mit j = 13 nennst du selbst Ausnahmeachsen in der Slotzerlegung. Lass den Rest vom Programm ausrechnen, nicht von Hand streichen. Das Register ist der Eingang: `chatgpt-13-3-pi-vier-theta-zwei/ref/rest.jsonl` ohne die zwei Zeilen, die nach dem Transfer gefallen sind.

**Abbruchregel:** höchstens drei Stunden. Nicht an π′ = 3 und nicht an m = 14 oder 15 arbeiten. Gelingt der Ausschluss nicht ganz, nenne die verbleibenden Zeilen und das fehlende Werkzeug genau. Findest du einen binären 64er, liefere ihn als Faktorliste.

## Lieferung

Ein Bericht `chatgpt-13-3-pi-vier-rest.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP; nenne die Laufzeit des vollen Laufs. `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`. Keine Statuswörter außer „vermutet“.
