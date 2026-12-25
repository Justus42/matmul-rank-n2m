Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots H6-Kette bei θ = 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Gegenstand

Dot hat H6 (π′ = 1, 2) von Profil 14.3 bei θ = 1 in zwei Berichten unter `erkundung/char2-allgemein/` ganz ausgeschlossen. Keiner davon ist gegengelesen.
1. `chatgpt-14-3-h6.md`:
   - §1 Tupelschnitte und Klassenbudget (Q);
   - §2 Binarität bei θ = 1 und Normalenpreise;
   - §3 einseitiger Fünf-Richtungen-Satz;
   - §4 π′ = 1, θ = 2 (Binärschluss, Ausschluss von (1,1,0));
   - §5 π′ = 1, θ = 1;
   - §6 π′ = 2, θ = 1.
2. `chatgpt-14-3-h6-sechzehn.md`: Satz F (Zyklenzerlegung, endliche Klassifikation), Satz G (reiner Skalarzyklus), Satz H (Rohresiduen), Anwendung auf die vier 16-Ω-Lagen.

§7 von h6 (θ ≥ 2) ist nicht Gegenstand. Für den Rahmen gelten die Gegenlesungen `opus-gegenlesung-dot-h5-theta-eins.md` und `erkundung/moonshots/claude/antigravity-gegenlesung-satz-k-d.md` als gelesen.

## Aufgabe

**Teil 1, Urteil, zuerst und vollständig:** Trägt der Ausschluss von H6 bei θ = 1, und der von π′ = 1 bei θ = 2, unter (IH_14) und den genannten Eingängen?
- Urteil je Bericht und je tragendem Schritt: trägt, trägt mit Präzisierung, trägt nicht.
- Bei jeder Lücke die genaue Stelle und ob sie sich schließen lässt.
- Prüfe besonders:
  - die Vollständigkeit der Tupel- und Fallunterscheidungen (h6 §1, §§5–6);
  - die Herleitung von (S1) aus der Gleichheit in (Q) (h6 §3.2);
  - den Binärschluss bei θ = 2 (h6 §4);
  - die Vollständigkeit der Bahnaufzählung in Satz F (sechzehn §2; Orbitgewicht gegen den Koeffizienten von (1+15x+35x²+15x³+x⁴)^7);
  - die Übertragung der Ω-Basis auf die Skalarzyklen (sechzehn §1, §3);
  - die gleichzeitige Label-Umbasierung (sechzehn §6).
- Die Prüfer sind vom Begleitchat nachgelaufen. Lies den Code dort, wo ein Handschritt an einer Programmzahl hängt.

**Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte (neue Ideen, übersehene Werkzeuge, nächste Fragen), keine ausgeführten Beweise. Eine Frage dabei: Lässt sich Satz F als Handsatz fassen, ohne die Aufzählung?

## Lieferung

- `erkundung/char2-allgemein/opus-gegenlesung-dot-h6-theta-eins.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-gegenlesung-dot-h6-theta-eins` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
