Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3 bei π′ = 3, 4, 5

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Im Zweig g = 0, θ ≥ 1 des Profils 13.3 fallen π′ = 1 (gegengelesen, `gegenlesung-13-3-pi-eins.md`) und nach deinem Bericht `chatgpt-13-3-pi-zwei-schluss.md` auch π′ = 2 (nicht gegengelesen). Nach `chatgpt-straffe-kette-13-3.md` §2.1 gilt β ≥ 22 + u + d_Ω − 2q_Ω ≥ 20, also π′ ≤ 5, und π′ = 4, 5 nur bei q_Ω = 1 (π′ = 5 zusätzlich u = d_Ω = 0). Alle Dateien unter `erkundung/moonshots/3213-fanokern/`.

## Ziel

**π′ = 3, 4, 5 ausschließen.** Damit fiele 13.3 und mit ihm R_F₂(⟨3,2,13⟩) = 65 in Prosa. Den Weg wählst du; naheliegend ist eine Untergrenze für κ₀ über die gemeinsame Kapazität des Defektraums der Dimension π′ − 1 wie bei π′ = 2, dann der reine Kernausschnitt aus deinem letzten Bericht §3 und dichte Schnitte, die eine Defektrichtung töten (Opus' Teil 2 in der Gegenlesung). Beginne mit dem Fall, der am meisten verspricht.

**Abbruchregel:** höchstens drei Stunden. Nicht an m = 14 oder 15 arbeiten. Gelingt der Ausschluss nicht ganz, nenne die kleinsten offenen Zeilen genau. Findest du einen binären 64er, liefere ihn als Faktorliste.

## Lieferung

Ein Bericht `chatgpt-13-3-pi-drei.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP; nenne die Laufzeit des vollen Laufs. Python-Programme, die Nachbardateien importieren, sollen auch mit gesetztem `PYTHONSAFEPATH` laufen. Keine Statuswörter außer „vermutet“.
