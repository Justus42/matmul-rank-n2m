Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots H5-Kette bei θ = 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Gegenstand

Dot hat H5 (π′ = 3) von Profil 14.3 bei θ = 1 in drei Berichten unter `erkundung/char2-allgemein/` ganz ausgeschlossen. Keiner davon ist gegengelesen.
1. `chatgpt-14-3-h5.md`:
   - §1 Klassen und Defektbits;
   - §2 Binarität bei θ = 1;
   - §3 Satz D und §3.1;
   - §4 billige und volle Kollision;
   - §6 nur der Teil zu θ = 1: (1,1,1) mit verschiedenen Kollisionspunkten.
2. `chatgpt-14-3-h5-theta-eins.md`:
   - §2 reiner Relationspreis, κ₀ ≤ 11;
   - §3 (0,1,1): affiner Viererträger, Sättigungsbedingung (S*), Fixpunkttest;
   - §4.2 Mischlabel.
3. `chatgpt-14-3-h5-gleichpunktig.md`: §2 Normalen- und Kernpreise, §3 Satz E, §4 Registertest.

θ = 2 und 3 sind nicht Gegenstand.

Opus hat in `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` Satz K und Satz D allgemein neu hergeleitet und in §6 Stellen der Quellen vermerkt. Nutze das, aber lies die Kette selbst. Satz D gilt durch die unabhängige Fano-Tafel dort als nachgerechnet, sein Handbeweis bleibt Gegenstand.

## Aufgabe

**Teil 1, Urteil, zuerst und vollständig:** Trägt der Ausschluss von H5 bei θ = 1 unter (IH_14) und den genannten Eingängen?
- Urteil je Bericht und je tragendem Schritt: trägt, trägt mit Präzisierung, trägt nicht.
- Bei jeder Lücke die genaue Stelle und ob sie sich schließen lässt.
- Prüfe besonders:
  - die Vollständigkeit der Fallunterscheidungen (Satz E §3.2, Kollisionsarten in H5 §4);
  - die Monotonie der Filter im Registertest (`gleichpunktig` §4.3);
  - dass (S*) für dieselben Ω auf beiden Seiten gilt (`theta-eins` §3.3).
- Die Prüfer sind vom Begleitchat nachgelaufen. Lies den Code dort, wo ein Handschritt an einer Programmzahl hängt.

**Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte (neue Ideen, übersehene Werkzeuge, nächste Fragen), keine ausgeführten Beweise.

## Lieferung

- `erkundung/char2-allgemein/opus-gegenlesung-dot-h5-theta-eins.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-gegenlesung-dot-h5-theta-eins` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
