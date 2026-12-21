Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung C₁₂ Nr. 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-gegenlesung-c12-nr1`.

## Gegenstand

Der Ausschluss von C₁₂ Nr. 1 über F₂ durch ChatGPT (Dot), in vier Berichten unter `erkundung/a10-a12/`, jeweils mit Programmen im gleichnamigen Ordner:
1. `chatgpt-c12-atomreste.md` §1 (zwei Einzelatome, Grad eins);
2. `chatgpt-c12-nr1-luecke.md` (p-Relation zurückgezogen; höchstens zwei aktive Rahmen mit der q-Relation);
3. `chatgpt-c12-nr1-drei-rahmen.md` (erweiterter Moment: q-Spalte und skalarer H-Wert mit demselben Gewicht);
4. `chatgpt-c12-nr1-rest.md` (Gradfilter aus beiden rohen Fehlern; Dreieratome; Rangbudget der binären H-Kanäle).

Dazu Heliums Gegenlesung `antigravity-gegenlesung-c12-lift-atome.md` (Punkte A1a bis A1e) und `chatgpt-c12-l0-reste.md`. Die Rahmeneingänge (`chatgpt-c12-restfaelle.md`, `codex-astra-e11-c12-f2.md`, `chatgpt-c12-gemeinsamer-lift.md`, `antigravity-c12-reste.md`) prüfst du an ihren Fundstellen nach, nicht deren eigene Herleitung.

## Teil 1: Urteil (zuerst und vollständig)

Für jeden Schritt: trägt, trägt mit Präzisierung, Lücke, falsch. Vor allem:
- das gleiche Gewicht in beiden Momenten (Bericht 3 §1, Bericht 4 §1, Gleichung (M));
- ℓ_z ∈ H und h_t = ℓ_z(η_t) (Bericht 3 §2);
- der Gradfilter aus beiden rohen Fehlern und der Schluss auf Grad eins (Bericht 4 §2);
- der Einrahmenfall und das Rangbudget s − 4 der binären H-Kanäle mit Gleichung (4) (Bericht 4 §§3–4);
- ob die Programme (`zwei.cpp`, `pruefer.cpp`, `local.py`, `projection.cpp`, `bit.py`, `h3.cpp`) prüfen, was der Text sagt, und ob ihre Aufzählungen vollständig sind. Ein eigener Gegenprüfer ist erwünscht, wo ein Programm allein trägt.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen, keine ausgeführten Beweise. Insbesondere: Lassen sich das Rangbudget der binären H-Kanäle oder der erweiterte Moment auf Nr. 2 Grad zwei oder Nr. 7 übertragen?

**Abbruchregel:** höchstens acht Rechenblöcke.

## Lieferung

Ein Bericht `erkundung/a10-a12/opus-gegenlesung-c12-nr1.md`, Gegenprüfer mit Ausgaben unter `opus-gegenlesung-c12-nr1/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
