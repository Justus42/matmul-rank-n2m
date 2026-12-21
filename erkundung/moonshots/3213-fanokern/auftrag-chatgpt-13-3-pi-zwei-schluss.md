Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3 bei π′ = 2, die 41 Zeilen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Dein Bericht `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-zwei-rest.md`: Bei π′ = 2 gilt κ₀ ≥ 8; es bleiben 41 numerische Zeilen (22 bei κ₀ = 8, 14 bei 9, fünf bei 10; `referenz/rest.jsonl`). Bei κ₀ = 8 ist die Lage eng: ganze Paarfarbränge (6, 8, 9), rechte Breiten (6, 8, 8), Klassen mit 2, 3 und 5 aktiven Paaren, alle linken Faktoren der aktiven Produkte auf einer Fano-Geraden.

Opus hat den Zweig π′ = 1 gegengelesen (`gegenlesung-13-3-pi-eins.md`, gleicher Ordner): kein Schritt falsch, Präzisierungen P1 bis P5. Sein Teil 2 (vermutet) zu π′ = 2: Der Auswertungsfilter braucht u ≤ 1; bei u = 2 ist er gesondert zu behandeln. Dein Bericht `chatgpt-13-3-pi-zwei.md` §5 tut das schon für e > 0; prüfe, ob alle späteren Schritte das berücksichtigen.

## Ziel

**Die 41 Zeilen schließen**, zuerst κ₀ = 8 (die Fano-Geraden-Lage der aktiven linken Faktoren ist ein starker Hebel), dann den Volltest für κ₀ = 9 und 10 (feste Rahmen und lokale Kerne, dann die Defektebene mit u ∈ F₁, v ∈ F₂, u + v ∈ F₃ und vollem Spannrang). Den Weg wählst du; Opus' Vorschlag, `kappa.cpp` aus `chatgpt-13-3-kappa-zehn/` auf eine Defektebene umzustellen, ist eine Möglichkeit.

**Abbruchregel:** höchstens drei Stunden. Nicht an π′ ≥ 3 und nicht an m = 14 oder 15 arbeiten. Nenne am Ende die verbleibenden Zeilen genau. Findest du einen binären 64er, liefere ihn als Faktorliste.

## Lieferung

Ein Bericht `chatgpt-13-3-pi-zwei-schluss.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP; nenne die Laufzeit des vollen Laufs. Keine Statuswörter außer „vermutet“.
