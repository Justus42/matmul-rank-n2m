Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3 bei π′ = 2, der Zehnerrand und eine Untergrenze für κ₀

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Dein Bericht `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-zwei.md`: Bei π′ = 2 fallen alle Elferzeilen und die saturierten Schnitte mit j = 10, 11, 12 bei κ₀ ≤ 10. Offen bleiben 123 numerische Zeilen für κ₀ = 0 bis 10 (`rest.jsonl`), am engsten der Zehnerrand j = 13, e = 0, b = 0 mit sechs Rangtripeln, und die Neunerzeile mit b = 1. Eine Untergrenze für κ₀ fehlt; bei π′ = 1 kam sie aus Querkanal und Punktkapazität (κ₀ ≥ 9). Nicht gegengelesen.

## Ziel

**Eine Untergrenze für κ₀ bei π′ = 2**, so hoch wie möglich, über die Zahl der aktiven Paare (linke Matrix, Defektklasse) gegen die Kapazität der drei Nichtnullklassen. Danach, so weit die Zeit reicht, der Volltest des Zehnerrands (feste Rahmen und lokale Kerne, dann u ∈ F₁, v ∈ F₂, u + v ∈ F₃ mit vollem Spannrang). Den Weg wählst du; auch ein anderer Weg, der viele Zeilen auf einmal schließt, ist willkommen.

**Abbruchregel:** höchstens drei Stunden. Nicht an π′ ≥ 3 und nicht an m = 14 oder 15 arbeiten. Nenne am Ende die verbleibenden Zeilen genau. Findest du einen binären 64er, liefere ihn als Faktorliste.

## Lieferung

Ein Bericht `chatgpt-13-3-pi-zwei-rest.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP; nenne die Laufzeit des vollen Laufs. Keine Statuswörter außer „vermutet“.
