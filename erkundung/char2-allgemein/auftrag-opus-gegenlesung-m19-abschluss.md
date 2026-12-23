Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots R_F₂(⟨3,2,19⟩) = 94

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen außer deiner Zieldatei. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

`erkundung/char2-allgemein/chatgpt-m19-f2-kopplungspreis-abschluss.md` (Dot) mit Prüfer im Ordner daneben. Behauptet ist R_F₂(⟨3,2,19⟩) = 94, ohne exakte Ränge kleinerer Breite. Eingänge:
- der Kopplungspreis `chatgpt-f2-kopplungspreis-44-9.md`, gegengelesen in `opus-gegenlesung-kopplungspreis.md` (#1977);
- `chatgpt-m19-f2.md` §§1–3 und `chatgpt-m19-zwei-profile.md`;
- der binäre Abstieg aus `erkundung/moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md` §2, gegengelesen in `…/opus-gegenlesung-binaerer-abstieg.md`.

## Prüfpunkte

1. **§1:** Reduktion auf das eine straffe Profil (k, g, d, e, h*, n) = (2, 0, 0, 0, 3, 6) aus d > 0 ⇒ m ≥ 9k + 2 und d = 0 ⇒ 2m ≥ 19k + 7g + 6e.
2. **§2.1:** Dimensionsanschluss bei n = 6: kubischer Kern der Dimension 3, Unabhängigkeit der drei Kreuzkubiken, |Ω| = 21, direkte Punktkerne.
3. **§2.2:** Übertrag des binären Abstiegs von n = 4 (13.5) auf n = 6. Trägt die Punktkernbedingung in der Form, die der Bildraumtest benutzt?
4. **§3:** Reduktion auf das Bild (Rang = Bildrang + 3(6 − j)) und Vollständigkeit der Bildraumaufzählung (W₀, sieben Zweiräume).
5. **§4:** den Test laufen lassen und **unabhängig nachbauen**, mit eigener Arithmetik und ohne Dots Code.

**Abbruchregel:** höchstens acht Rechenblöcke, je höchstens 30 Minuten.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-gegenlesung-m19-abschluss.md` in zwei Teilen:
- **Teil 1, Urteil:** zuerst und vollständig, je Prüfpunkt trägt / trägt mit Korrektur / trägt nicht, dazu ein Gesamturteil. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- **Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte, keine ausgeführten Beweise. Nenne dort auch, für welche weiteren m dieselbe Kette (Kopplungspreis, Null-Defekt, ein endlicher Test) einen exakten F₂-Rang geben könnte.

Programme und Ausgaben in einen Ordner daneben, mit `run.sh`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-m19-abschluss`.
