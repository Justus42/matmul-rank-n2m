Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3 bei π′ = 4 schließen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien unter `erkundung/moonshots/3213-fanokern/`. Nach deinem Bericht `chatgpt-13-3-pi-drei.md` (nicht gegengelesen) fällt π′ = 5. Bei π′ = 4 bleibt nur (u, d_Ω, q_Ω) = (0, 1, 1) mit κ₀ ≤ 8, zwei Dreierpaketen, keiner weiteren aktiven Y und θ ∈ {1, 2}; die numerische Restliste hat 88 Zeilen (`chatgpt-13-3-pi-drei/refs/rest.jsonl`), im Achterrand j = 10, 11 ist ein nichtreiner dichter Schnitt nötig (§5). Offen ist nach deinem §6 für θ = 1 die zweite erzwungene Kollision, für θ = 2 ein Ersatz für die Skew-Abbildung aus §3.2.

Neu und für dich wichtig: Opus hat die Paarzahl gegengelesen (`gegenlesung-paarzahl.md`, trägt). Er präzisiert die Zählung zu **p = 24 − q_Ω − c**, mit p der Zahl der Graphpaare, c der Zahl der Dreierblöcke, s der Einzelblöcke, y = 2p + s + 3c und ε = s + c = 2 − u − d_Ω + q_Ω (§4 dort). Bei π′ = 4 mit (0, 1, 1) folgt daraus (vom Begleitchat nachgerechnet, vermutet bis zur Gegenlesung): ε = 2, p ≤ β = 21, also **c = 2, s = 0 und p = β = 21**. Jeder reine Pfad aus B ist dann ein Graphpaar, und alle 48 Y liegen in 21 Paaren und zwei Dreierblöcken. Prüfe selbst, ob Opus' Dreierblöcke deine Dreierpakete aus §2 sind; wenn ja, ist das eine starke Starrheit.

## Ziel

**π′ = 4 ausschließen**, also die 88 Zeilen bei (0, 1, 1), κ₀ ≤ 8, für θ = 1 und θ = 2. Den Weg wählst du. Lass den Rest vom Programm ausrechnen, nicht von Hand streichen.

**Abbruchregel:** höchstens drei Stunden. Nicht an π′ = 3 und nicht an m = 14 oder 15 arbeiten. Gelingt der Ausschluss nicht ganz, nenne die kleinsten offenen Zeilen genau und sag, welches Werkzeug fehlt. Findest du einen binären 64er, liefere ihn als Faktorliste.

## Lieferung

Ein Bericht `chatgpt-13-3-pi-vier.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP; nenne die Laufzeit des vollen Laufs. `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`. Keine Statuswörter außer „vermutet“.
