Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Theorie der Umleitungsblöcke – wie weit trägt der Mechanismus von F27?

Dein letzter Lauf (`claude/fable-e4.md`, beigelegt) hat einen allgemeinen Beweis von ℓ ≥ 7e nicht geliefert. Stattdessen hat er an den Umleitungspunkten gezeigt, wo ein solcher Beweis scheitern muss, und daraus den Kandidaten F27 gebaut. Seitdem ist Folgendes passiert:

- **F27 trägt.** Der Begleitchat hat F27 mit eigenem Code gebaut: über GF(11), mit Koordinaten- und mit Zufallsbasen, gilt x = 0, D = 33, σ_f = 0, B1 an allen zwölf Punkten, Stabilisator eindimensional.
- **Daraus gibt es ein Verfahren.** ChatGPT hat ⟨3,2,25⟩ mit 123 Produkten über GF(11) explizit konstruiert (`chatgpt-f27-zertifikat.md`, beigelegt). Alle Brent-Identitäten gelten, vom Begleitchat unabhängig nachgerechnet. Die Typen sind 96 × (1,1) und 27 × (2,2), Δ_A = Δ_B = 0.
- **Folgen:** In Charakteristik 11 gilt 122 ≤ R(⟨3,2,25⟩) ≤ 123. Die obere Steigung ist dort höchstens 123/25 < 64/13. Deine Vermutung ℓ ≥ 7e ist widerlegt, wie du es selbst vorhergesagt hattest.
- **Noch nicht gegengelesen** sind deine Sätze R, J, N und 7e und die Verlustregel. Ein Nicht-Claude-Modell prüft sie parallel zu diesem Lauf; Satz R wird zusätzlich numerisch getestet. Behandle sie also als deine eigenen, noch ungeprüften Werkzeuge.
- **T14** (`chatgpt-t14-e4-27.md`, beigelegt): Eine Zufallssuche bei (4, 27) mit J = 0 fand nichts; alle Kandidaten scheiterten am Mehrfachtripelbudget. F27 lag nicht in den dort erzeugten Familien. Zeuge C dort hat x = 3 bei J = 0 (Lesenotiz §17).

Zur Einordnung, mit r/m = 5 − e/(2ℓ − e):

| ℓ/e | Beispiel | Steigung |
|---|---|---|
| 7 | 64er (2, 14) | 64/13 ≈ 4,9231 |
| 6,75 | F27 (4, 27) | 123/25 = 4,92 |
| 6,5 | (4, 26) oder (6, 39) | 59/12 ≈ 4,9167 |
| 6 | (4, 24) oder (6, 36) | 54/11 ≈ 4,9091 |

Ein ℓ/e von 6,5 entspräche dem exakten Rang 59 bei m = 12 nur in der Steigung, nicht in der Breite.

## Die Frage

Wie weit trägt der Umleitungsmechanismus, und warum?

- **Konstruktion:** Gibt es Blöcke in 𝔐 (σ_f = 0, x = 0) mit ℓ/e < 27/4? Zum Beispiel (4, 26) mit vier Umleitungseinheiten, wie in deinem §8 offen gelassen, oder eine Familie mit wachsendem e, deren ℓ/e unter 6,75 fällt. Gib den Bauplan so explizit an wie bei F27, damit er sich rechnen lässt.
- **Grenze:** Oder gibt es eine Schranke für ℓ/e mit Umleitungen, also eine Schranke für K in deiner Buchhaltung Σκ = 15e/2 − ℓ + K? Wo liegt sie, und was erzwingt sie: die Geometrie des Netzes, die Ränge der Zusatzpunkte oder die Verlustregel?
- **Verständnis:** Warum trägt F27? Was unterscheidet ihn von den T14-Kandidaten und vom Zeugen C? Wenn Satz R über das Neun-Geraden-Netz hinaus gilt (andere Konfigurationen, Zusatzpunkte auf drei Geraden, höhere Ränge), formuliere das.

Den Weg wählst du selbst. Ein ehrliches Teilergebnis ist mehr wert als eine Antwort auf alles. Wenn eine Frage nicht schließt, sag, an welcher Stelle sie hängt.

## Rahmen

- Kennzeichne jeden Absatz mit „hergeleitet (Hand)“, „übernommen“ oder „offen“. Schreibe nicht „bewiesen“.
- Prüfe deine Behauptungen, wo möglich, an den beigelegten Daten (F27, 64er, Kandidat 234).
- Formuliere entscheidbare Schritte als endliche Tests für ChatGPT, höchstens drei, jeder mit einem Ziel. Ein neuer Bauplan ist immer Test Nummer eins.
- Aussagen über F₂ und über Tensorrang außerhalb von 𝔐 brauchen besondere Vorsicht; dort lagst du früher schon einmal daneben.

## Beigelegte Dateien (unter `erkundung/steigung-fuenf/pappus/`)

1. `claude/fable-e4.md` (dein letzter Lauf)
2. `claude/fable-schranke-14.md` (Satz K, Satz L)
3. `chatgpt-f27-zertifikat.md`
4. `begleitchat-f27-kern-gf11.json` (F27, Koordinatenbasen)
5. `chatgpt-t14-e4-27.md`
6. `begleitchat-lesenotiz-fable-dichte-bloecke.md` (besonders §13 bis §19)
7. `chatgpt-gks27-best-smallcore.json` (Kandidat 234, x = 3)
8. `chatgpt-g2-unter-14-best-7-14-714.json` (64er)
