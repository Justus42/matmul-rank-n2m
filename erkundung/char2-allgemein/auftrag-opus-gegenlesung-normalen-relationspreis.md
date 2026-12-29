Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Dots Normalenquotienten-Bericht

Auftragsnummer: `opus-gegenlesung-normalen-relationspreis`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-f2-normalen-relationspreis.md` mit dem Prüferordner `chatgpt-f2-normalen-relationspreis/`. Nach seiner Tafel gilt:
- Mit den Normalenquotienten (Sätze N, C, C0, N6, NL, N0, SLOT) fallen die vier Fall-I-Zeilen des 82er-Registers von 14.3, H6, u = 0, ρ′ = 1 für alle Modelle. Das gilt relativ zu deinen Modellgleichungen.
- Die Zeilen sind (8, 0, 3, I, 12), (8, 0, 3, I, 13), (9, 0, 3, I, 13) und (10, 0, 2, I, 13).

Der Bericht baut auf deinen Berichten auf (OFZ, OGL, ORR, OST, `opus-14-3-h6-abgleich-x-drei.md`). Prüfe besonders, ob er sie richtig übernimmt.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe diese Punkte. Gib je Punkt ein Urteil: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ nenne die genaue Stelle.

- (a) §1.1: Satz N (d_n ≤ i_n), die gemeinsame Spannbedingung (G) und der Unterschied zwischen D_N und r_N.
- (b) §1.2: Kopplungskern und (C0) b_N ≤ m − j.
- (c) §2: Relationsabschluss C, seine Monotonie und die Vollständigkeit des endlichen Tests. Satz N6 (108 hohe Signaturen) und Satz NL.
- (d) §3: (Nin), (SLOT), (ONE). Hier geht es um den Fall s = v = 1 und den Slotwert außerhalb von X_in.
- (e) §4: Übernahme deiner Modellgleichungen (K_loc, r_α, Lemma G, Lemma E, Lemma K), die Schranke (Klein) mit ihrem Gleichheitsfall und das Graphlemma §4.2 mit §4.3.
- (f) §5: Satz N0 und seine Lockerung. Ist das Ersetzen von B_c durch größere Räume zulässig, und ist der Volltest vollständig?
- (g) §6: die Tafel der vier Zeilen. Stimmen Tot, β_in, s, v und jeder einzelne Schluss?
- (h) §7: Transfer auf m = 15 (dim ℒ = 3, Formel m15N). Bewerte das nur als Filter, nicht als Ausschluss.
- (i) §8.1: Satz BM und sein Anschluss an deinen Flachtest (OST §4.4).
- (j) Prüferordner: Lass `run.sh` laufen. Melde Rückgabecode, Laufzeit und ob die Referenzen gleich sind. Prüfe, ob die Gegenproben (§4.4 und §8) das zeigen, was der Bericht sagt.

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Neue Ideen, übersehene Werkzeuge oder nächste Fragen, besonders zu den 78 Fall-II-Zeilen und zu θ ≥ 2 allgemein. Keine ausgeführten Beweise.

## Lieferung

- Bericht `erkundung/char2-allgemein/opus-gegenlesung-normalen-relationspreis.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer. Titel und Commit-Betreff nennen keine Zählerstände, Statuswörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
