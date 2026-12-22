Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Wo hängt die 13.3-Kette an R_F₂(⟨3,2,11⟩) ≥ 55, und lässt sich das ersetzen?

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei. Programme mit `run.sh` als ZIP nur, falls du rechnest.

## Lage

Nach dem Lagebild `erkundung/lage-n2m.md` §3 hängt die F₂-Kette für m = 13 an R_F₂(⟨3,2,11⟩) = 55. In Lean steht dieser Wert nur unter dem Ausschluss von E₁₁. Der Fall E₁₁ (11,21) ist dort offen, eine Opus-Sitzung arbeitet daran. Die Bestandsaufnahme `erkundung/bestandsaufnahme-werkzeuge-f2.md` (Teil B, Rang 2; Nutzungsstellen in A28) vermutet: Wo die 13.3-Kette die 55 benutzt, könnte die Direktheit der Farbhüllen aus `chatgpt-13-3-klasse-dreizehn-schnitt.md` §1 an ihre Stelle treten. Dein Bericht `chatgpt-13-3-pi-drei-null-eins-eins-hebung.md` brauchte zum Beispiel nur R_F₂(⟨3,2,9⟩) ≥ 45.

## Ziel

**Eine vollständige Liste der Stellen, an denen die 13.3-Kette eine binäre Untergrenze für kleinere Breiten benutzt.** Zu jeder Stelle gehören:
- welche Breite und welcher Wert (45, 50, 55, 60);
- in welcher Form (Lemma S, Quotient, Schnitt);
- ob die Stelle ersetzbar ist, und wenn ja, wodurch;
- im besten Fall die Herleitung des Ersatzes.

Abdecken sollst du mindestens:
- deine Berichte zu π′ = 1 bis 5, Klassen, Zweierschnitt, Fünferklassen und Nebentupeln;
- `chatgpt-13-3-pi-vier.md` (PV) §4;
- `chatgpt-13-3-pi-drei.md` (P3) §5;
- `chatgpt-straffe-kette-13-3.md`;
- `fable-beweisarchitektur-m13.md`;
- die Gegenlesungen.

Ziel ist eine Kette für m = 13, die keine 55 und keine 60 braucht, oder ein genauer Befund, welche Stellen unersetzbar sind.

**Abbruchregel:** höchstens drei Stunden. Gelingt der Ersatz nicht überall, liefere die vollständige Liste mit dem Stand je Stelle.

## Lieferung

- Ein Bericht `chatgpt-13-3-ohne-fuenfundfuenfzig.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung: „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage ist als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) gekennzeichnet.
- Programme nur, falls nötig, mit `run.sh`, Referenzausgaben und Vergleich am Ende. `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
