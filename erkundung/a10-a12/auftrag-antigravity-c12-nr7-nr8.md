Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): C₁₂ über F₂, Nr. 7 Rang 3 und Nr. 8

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-c12-nr7-nr8`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Von den acht C₁₂-Resten (Tabelle in `erkundung/a10-a12/opus-moonshot-c12.md`) sind Nr. 3 bis 6 und bei Nr. 7 der Rang 2 zu; Nr. 1 und 2 bearbeitet Dot weiter. Offen und hier Gegenstand:
- **Nr. 7, Rang 3:** U_F = Ej = E′k mit j binär auf zwei Y-Punkten, k nicht als binär bewiesen (`chatgpt-c12-restfaelle.md` §2, letzter Teil).
- **Nr. 8:** D binär, Dg = U_F, f = D′g, g fest binär; auf dem Träger von U ein zweifarbiger Träger, Widerspruch zur Brent-Decodierung offen (`chatgpt-c12-restfaelle.md` §3).

Deine Gegenlesung `antigravity-gegenlesung-c12-restfaelle.md` schlägt in Teil 2, Punkte 1 und 2, für beide einen Weg vor: gemeinsame Projektion auf (E, E′, j, k) für Nr. 7; ein kleiner endlicher Test der (D, g₀)-Blöcke mit der Rang-12-Bedingung von Z₄ und f = D′g für Nr. 8. Vorbilder für exakte endliche Tests: Astra `codex-astra-c12-rest3.md`, Dot `chatgpt-c12-gemeinsamer-lift.md`, `chatgpt-c12-atomreste.md`.

## Ziel

Schließe Nr. 8 und Nr. 7 (Rang 3), in dieser Reihenfolge, oder engt sie so weit ein, dass genau benannte Teilfälle bleiben. Ein exakter endlicher Test ist erlaubt, wenn du die Reduktion auf ihn sauber herleitest und das Programm mit Ausgabe ablegst. Benutze nur Eingänge mit Fundstelle.

**Abbruchregel:** höchstens ein Ansatz je Rest. Gelingt kein Ausschluss, beschreibe genau, welche Aussage fehlt, lege den Ansatz in `versuche/` ab und höre auf.

## Lieferung

- Ein Bericht `erkundung/a10-a12/antigravity-c12-nr7-nr8.md`, Programme und Ausgaben in `erkundung/a10-a12/antigravity-c12-nr7-nr8/`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Schreibe die Dateien selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
