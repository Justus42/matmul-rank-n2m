Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Dots x.3-Teil V und dem Defektkern-Bericht

Auftragsnummer: `opus-gegenlesung-x-drei-fuenf`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Gegenstand

1. `erkundung/char2-allgemein/chatgpt-f2-x-drei-fuenf.md` mit dem Prüferordner `chatgpt-f2-x-drei-fuenf/` (Hauptgegenstand).
2. `erkundung/char2-allgemein/chatgpt-f2-dualer-defektkern.md` mit dem Prüferordner `chatgpt-f2-dualer-defektkern/`, nur die unten genannten Punkte.

Beide bauen auf deinen H6-Berichten auf (ORR, OFZ, OAX, ONB, OBU, KM/Q). Prüfe besonders, ob sie diese richtig übernehmen. Die Normalenquotienten hast du schon gegengelesen (`opus-gegenlesung-normalen-relationspreis.md`). Du darfst dich darauf stützen.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe diese Punkte. Gib je Punkt ein Urteil: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ nenne die genaue Stelle.

**Teil V**
- (a) §1: Werkzeugaudit, besonders die Ersetzung der Ein-Label-Palette durch die Teilräume L_{c,P}.
- (b) §2: Satz PR⁺ und Satz SP.
- (c) §3: Stufen A bis D. Vollständigkeit der Suche, die Nicht-Monotonie von K4 und der Codeworttest für k = 1.
- (d) §4: Satz SR1. Stimmen die numerischen Voraussetzungen κ ≤ 11 + k, Tot ≤ 10 bzw. 12, und ist die Rechnung vollständig?
- (e) §5: die gemeinsame Keilmaske und Satz NK (Kapazitätstafel).
- (f) §6: Satz MPreis (MB, Δ) und die inverse Slotformel §6.1.
- (g) §7: die Ausschlüsse bei r = 2 (κ ≤ 6; κ = 7, 8 mit t = 1) und die unteren Schranken bei r = 3.
- (h) §8: Satz ZK und seine Anwendung.
- (i) Prüferordner: Lass `run.sh` laufen. Melde Rückgabecode, Laufzeit und ob die Referenzen gleich sind. Prüfe die fünf Gegenproben aus §10.

**Defektkern-Bericht**
- (j) §1: Satz DK, die Zerlegung (DK) und die Schranke 162θ.
- (k) §2: (VR), (2) und (VP), dazu die Gegenprobe am 79er (§2.1).
- (l) §3: SP19 und die Bilanz in §3.1.
- (m) §5: der Pilot zur gemeinsamen Keilrichtung, besonders die Anwendung auf H6 bei k₂ = 2 (alle r = 3 fallen; bei r = 2 bleibt nur (κ, k) = (11, 1)).
- (n) Prüferordner: Lass `run.sh` laufen und melde wie in (i).

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Neue Ideen, übersehene Werkzeuge oder nächste Fragen, besonders zum Rest des Zweigs (0, 1, 1), π′ = 2 bei m = 14. Keine ausgeführten Beweise.

## Lieferung

- Bericht `erkundung/char2-allgemein/opus-gegenlesung-x-drei-fuenf.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer. Titel und Commit-Betreff nennen keine Zählerstände, Statuswörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
