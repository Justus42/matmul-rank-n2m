Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3 bei π′ = 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Nach deinen Berichten `chatgpt-straffe-kette-13-3.md`, `chatgpt-13-3-pi-eins.md`, `chatgpt-13-3-pi-eins-rest.md` und `chatgpt-13-3-kappa-zehn.md` (alle unter `erkundung/moonshots/3213-fanokern/`, nicht gegengelesen) fällt im Zweig g = 0, θ ≥ 1 von 13.3 der Fall π′ = 1 ganz. Bei π′ = 2 fallen die vier Zeilen κ₀ = 11, j = 12. Offen sind bei κ₀ = 11 die vier Zeilen mit j = 13 (§6 von `chatgpt-13-3-kappa-zehn.md`) und alles mit κ₀ ≤ 10; danach π′ = 3 und π′ = 4, 5 (nur bei q_Ω = 1).

## Ziel

**π′ = 2 ganz ausschließen**: zuerst die vier Zeilen κ₀ = 11, j = 13 (alle drei Nichtnullklassen der Defektebene gemeinsam testen), dann κ₀ ≤ 10. Den Weg wählst du. Ist eine Untergrenze für κ₀ bei π′ = 2 (wie κ₀ ≥ 9 bei π′ = 1) schneller als die Einzelzeilen, nimm sie zuerst.

**Abbruchregel:** höchstens drei Stunden. Nicht an π′ ≥ 3 und nicht an m = 14 oder 15 arbeiten. Gelingt der Ausschluss nicht ganz, nenne die kleinsten offenen Zeilen genau. Findest du einen binären 64er, liefere ihn als Faktorliste.

## Lieferung

Ein Bericht `chatgpt-13-3-pi-zwei.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP; nenne die ungefähre Laufzeit des vollen Laufs. Keine Statuswörter außer „vermutet“.
