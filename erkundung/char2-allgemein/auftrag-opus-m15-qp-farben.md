Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Qp-Zeilen bei u = 2, Farbstruktur der Y-Stellen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`, vor allem `V-QM-q-merkmal-m15.md`.

## Lage

Grundlage ist `erkundung/char2-allgemein/fable-m15-q-merkmal.md` (Fable, nicht gegengelesen), davor `chatgpt-m15-theta-vier.md`.
- Bei ⟨3,2,15⟩ über F₂ bleiben in den vier Qp-Zeilen mit u = 2 im Fall dim K₀ = 1 noch 30 Modelle in zwei Tafeln mit B* = 28: {32,1024,65536} (c = 4) und {16,512,32768} (c = 3). Jedes hat ein Register von Formklassen, die den universellen Spanntest bestehen.
- Bei den drei 15.10-Zeilen mit D = 2 ist dim K₀ = 1 erzwungen. Fallen diese 30 Modelle, so fallen diese drei Zeilen ganz.
- Nach Fable §4 (H1′) sieht der Test zweierlei nicht:
  - die Farbstruktur der Y-Stellen. Vermutet ist P = ⊕_v P^{(v)}: bei ε = 0 Graphpaare mit Label und binärer Farbe, der Y-Anteil ⊕_v π_v(z)·P^{(v)};
  - die Vielfachheiten |Ω| = 18 + D, y = 56 − D und die Schranken aus Lemma S.

## Ziel

Ein Ziel: **Baue den Test mit der Zerlegung P = ⊕ P^{(v)} und den Vielfachheiten, und entscheide damit die 30 Modelle.**

Vorgaben:
- Leite die Zerlegung zuerst her. Halte die Teile, die Fable nur vermutet hat, als hergeleitet oder als offen fest.
- Prüfe danach jede Formklasse des Registers.
- Für jedes Modell gibt es ein Ergebnis: ausgeschlossen oder offen, mit der genauen Stelle.
- Gilt die Zerlegung nur bei ε = 0, entscheide zuerst 15.9 (2,1,1) und 15.10 (2,2,0) und nenne, was bei ε > 0 fehlt.
- Eingänge: (IH_15) und die genannten Berichte. R₂(15) ist kein Eingang.
- Programme aus `fable-m15-q-merkmal/` darfst du in deinen Ordner kopieren und erweitern.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle.

## Lieferung

- Genau eine Datei `erkundung/char2-allgemein/opus-m15-qp-farben.md` mit Tafel. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Dazu ein gleichnamiger Ordner mit POSIX-`run.sh`:
  - Rückgabecode 0, auch mit PYTHONSAFEPATH;
  - auf zwei Kernen in höchstens 30 Minuten;
  - pip, falls nötig, ohne geerbtes `PIP_TARGET`;
  - Referenzen und Gegenproben.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-m15-qp-farben` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Keine Fremdmodelle.
