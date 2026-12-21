Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3 bei π′ = 1 vollständig

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Dein Bericht `erkundung/moonshots/3213-fanokern/chatgpt-straffe-kette-13-3.md` gibt im Zweig g = 0, θ ≥ 1 von 13.3: mindestens 20 Paare, also 1 ≤ π′ ≤ 5, und κ₀ ≤ 11; bei π′ = 1, κ₀ = 11 fällt b = 1. Offen ist bei π′ = 1 der Rand κ₀ = 11, b = 0, j = 13, D = 24 mit den sechs Rangtripeln aus §2.5, für den du eine exakte universelle Rechtsform angegeben hast, und darunter κ₀ ≤ 10. Nicht gegengelesen; die Gegenlesung kommt gebündelt, wenn 13.3 entschieden oder festgefahren ist.

## Ziel

**Den Fall π′ = 1 ganz ausschließen**: zuerst den Rand κ₀ = 11, b = 0 über die universelle Rechtsform und den Nebenklassentest mit fünf aktiven Matrizen, dann κ₀ ≤ 10. Wird die Aufzählung bei kleinerem κ₀ zu groß, suche einen Schluss, der von der anderen Seite kommt: Mit kleinem κ₀ gibt es 16 − κ₀ aktive Terme mit paarweise verschiedenen linken Matrizen und Pfaden in derselben Nebenklasse w + B. Den Weg wählst du.

**Ein möglicher Prüfstein (dein eigener Hinweis, vermutet):** Beim Rand κ₀ = 11 tragen fünf aktive Produkte den Defekt. Nach der Lesart von Lao et al. (Dezemberrevision, arXiv 2606.14205v2, §4; Fundstelle laut dir, vom Begleitchat nicht nachgeprüft) sind die Koeffizienten einer Rang-eins-Zerlegung Codewörter, und der Matrixrang erzwingt Mindestgewichte. Findet sich ein zweidimensionaler Raum von Matrixscheiben, der nach einer rangtreuen Restriktion nur von den fünf aktiven Produkten getragen wird und dessen drei Nichtnullscheiben alle Rang mindestens vier haben, dann bräuchte der binäre Code nach Griesmer mindestens 4 + 2 = 6 Stellen, mehr als fünf. Der offene Schritt ist, die inaktiven Beiträge loszuwerden, ohne Rang zu verlieren; die Blockschranke des Papers gilt nicht direkt für unseren Quotienten. Ob du diesen Weg nimmst, entscheidest du.

**Abbruchregel:** höchstens drei Stunden. Nicht an π′ ≥ 2 arbeiten, nicht an m = 14 oder 15. Gelingt der Ausschluss nicht ganz, nenne die kleinste offene Zeile genau. Findest du einen binären 64er, liefere ihn als Faktorliste.

## Lieferung

Ein Bericht `chatgpt-13-3-pi-eins.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit `run.sh` und Ausgabe als ZIP. Keine Statuswörter außer „vermutet“.
