Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): m = 15, Lagebild und erster Angriff mit den neuen Werkzeugen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-m15-lagebild`. Lies `CLAUDE.md` und `versuche/`, vor allem die Regeln 3, 5, 6, 7, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Für den Wert 75 bei ⟨3,2,15⟩ über F₂ sind schon viele Lagen ausgeschlossen. Den Stand zeigen die Einträge `f2-m15-*` in `erkundung/stand.yml`, die Berichte liegen in `erkundung/char2-allgemein/`. Erledigt sind:
- 15.1, 15.2 und θ = 0 von 15.3;
- die Qp-Zeilen mit dim K₀ = 1 und ε = 0 bei u = 2, 3, 4;
- dim K₀ = 2 bei 15.9 (2,1,1);
- R3l, R3h und R3e.

Offen sind nach den Einträgen vor allem:
- 15.3 mit θ ≥ 1;
- ε > 0;
- dim K₀ ≥ 2 außerhalb von 15.9 (2,1,1);
- die Zeilen Qm und Q1c sowie gemischte D-Zeilen.

Seitdem sind bei 14.3 Werkzeuge entstanden, die nach den Gegenlesungen nicht an m hängen:
- **Gegengelesen:**
  - das Sättigungslemma S*;
  - Slotcode und Farb-Koeffizientenpreis (`chatgpt-14-3-h5-ungesaettigt.md`, gelesen in `opus-gegenlesung-h5-kette.md`);
  - die Zweifarbenlemmas aus deiner `antigravity-saettigungsstarre.md`;
  - B″ und Lemma R (`opus-14-3-h6-ungesaettigt.md`, `opus-14-3-h6-rest.md`).
- **Nicht gegengelesen:** Dots Einzelgruppenpreis, Transporter und K₃,₂-Kern (`chatgpt-14-3-h4-rest.md`, `-transporter.md`, `-gruppencode.md`).

## Ziel

Ein Ziel: **Erstelle ein genaues Lagebild der offenen m = 15-Lagen und schließe aus, was mit den neuen Werkzeugen direkt fällt.**
1. Liste jede offene Lage mit Register, Größe, genauer Hängestelle und Quelle auf.
2. Prüfe je Lage, welche der neuen Werkzeuge greifen. Bei m = 15 gilt β − m an Stelle von 10. Prüfe auch, ob die Voraussetzungen erfüllt sind: P1, P2, W = X, Punktdirektheit.
3. Wende sie an, wo es trägt.

Ergebnis: das Lagebild als Tafel, dazu je Lage ausgeschlossen, verkleinert oder offen mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₅) und die Berichte zu m = 15 und 14.3. R₂(15) ist kein Eingang.

**Abbruchregel:** Gibt es bei einer Lage nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zur nächsten.

## Lieferung

- Ein Bericht `erkundung/char2-allgemein/antigravity-m15-lagebild.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Falls gerechnet wird: Programme in `erkundung/char2-allgemein/antigravity-m15-lagebild/` mit POSIX-`run.sh`. Bedingungen: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, eine absichtlich verfälschte Gegenprobe. Der Prüfer vergleicht seine Ausgabe selbst mit der Referenz.
- Schreibe die Dateien selbst ins Repo: eigener Zweig, eigener Pull Request an `main`. Der Titel enthält die Auftragsnummer, aber keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
