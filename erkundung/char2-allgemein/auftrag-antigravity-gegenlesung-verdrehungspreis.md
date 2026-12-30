Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Gegenlesung von Dots Verdrehungspreis (Satz V0)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Schreibe deine Ergebnisdatei selbst ins Repo und öffne einen eigenen Pull Request gegen `main`. Ändere nur deine Zieldatei.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-f2-verdrehungspreis.md`. Die Programme liegen im gemeinsamen Prüferordner `chatgpt-f2-nachtsitzung/` (die Dateien `twist*.py` und deren Referenzen unter `ref/twist*.txt`).

Der Bericht behauptet Satz V0: In der Klasse k = 1, g = 0, θ ≥ 1, d + e ≤ 2 ist h* = 0 mit a_Ω ≤ 2 unmöglich. Damit fielen E₁₁ und 14.7 sowie bei 14.8 der Zweig a_Ω = 2.

Zum Nachschlagen:
- Astra `erkundung/moonshots/astra-verdrehung.md` und deine Gegenlesung dazu (`antigravity-gegenlesung-x-drei-zwei.md`, Astra-Teil);
- `erkundung/moonshots/claude/opus-vh-ersparnis-eins.md`;
- Dots Architekturbericht `chatgpt-f2-architektur.md` (G3);
- Opus' `opus-vh-frobenius.md`.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe diese Punkte. Gib je Punkt ein Urteil: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ nenne die genaue Stelle.

- (a) §1: Übernahme aus Astra, besonders L = [A]_× T bei a_Ω = 2, h* = 0, die Dichotomie (Rang-eins-Richtung oder symmetrischer Kern) und k_H = m aus (G3).
- (b) §2.1: Quotient der rechten Koordinaten und der Fixpunkttest W_out.
- (c) §2.2: Satz OQ (Outputquotienten-Preis) und seine duale Formel.
- (d) §3: die symmetrische Alternative (S9). Sind die sieben Normalformen für alle 385 primitiven Normalen vollständig? Stimmt der Schluss in der konstanten Klasse?
- (e) §4.1: Normalform der Rang-eins-Alternative (30 Paare, 12 übrig, zwei Gradtypen, drei Familien).
- (f) §4.2 und §4.3: zwei binäre Relationen, Konzentration der Konstanten und die Rechtfertigung, freie Blöcke auf null zu setzen.
- (g) §5: Grad eins: 307 → 178 → kein Preis null.
- (h) §6: Grad zwei: 1.608 Normformen und die zwölf Endzeugen.
- (i) §6.1 und §7: Folgerungen für E₁₁, 14.7, 14.8 und den Übertrag auf h* = 1. Sind die Grenzen richtig gezogen?
- (j) Prüferordner: Lass `run.sh` laufen. Er rechnet auch Teil IX mit; der Gesamtlauf kann lange dauern. Melde Rückgabecode, Laufzeit und ob alle Referenzen gleich sind. Prüfe die Gegenproben aus §8.

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Neue Ideen, übersehene Werkzeuge oder nächste Fragen, besonders zu 14.8 bei a_Ω = 3, 4 und zu h* = 1. Keine ausgeführten Beweise.

## Lieferung

- Datei `erkundung/char2-allgemein/antigravity-gegenlesung-verdrehungspreis.md`, Pull Request gegen `main`. Der Titel beginnt mit `antigravity-gegenlesung-verdrehungspreis`. Titel und Commit-Betreff nennen keine Zählerstände, Statuswörter oder Urteile.
- Erste Zeile der Datei: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
