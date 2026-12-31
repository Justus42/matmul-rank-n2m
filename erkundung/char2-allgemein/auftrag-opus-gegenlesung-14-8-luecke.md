Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Dots Reparatur der 14.8-Lücke

Auftragsnummer: `opus-gegenlesung-14-8-luecke`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Ändere nur deine Zieldatei.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-f2-14-8-luecke.md` mit Prüferordner `chatgpt-f2-14-8-luecke/` (vom Begleitchat nachgelaufen, nicht gegengelesen). Dot behauptet: Die Fälle, die nach deiner Gegenlesung `opus-gegenlesung-eingaenge-siebzig.md` (A2, A5, A7, A8, A14, A18) offen waren, fallen ohne die unbegründete Inklusion K₁^Ω ⊂ P₁(z)K₀: (2,2,3) bei b = 0, j(U) = 1 und (2,2,4) bei b < j(U), jeweils h = 6, 7, 8.

## Teil 1: Urteil (zuerst und vollständig)

Je Punkt: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ die genaue Stelle.

- (a) §0: Was genau übernommen wird und was nicht. Fehlt ein Schritt, der doch noch auf der Inklusion steht?
- (b) §1.1–1.3: μ-Kanal, h − 5 ≤ j(U) bei u = 4; u = 3: h = 8 fällt; h = 7, Sättigung acht, r_Y = 2; r_Y = 0.
- (c) §1.4: Übertragung von G1 auf den reinen u = 3-Zweig; quadratischer Zweig.
- (d) §2: u = 4, Sättigung acht: sichtbarer Quadrikschlüssel, die fünf Bahnen, Rekonstruktion von K₁^Ω, Bahn 252 am Ein-Normalen-Verbot, der volle Siebenerraum (`sat8.py`).
- (e) §3: j(U) = 2 bei u = 4, h = 7 (Gleichheit der Rechtsformen), die Normalformen (31), (40), (41), das projizierte Register.
- (f) §4: Quotient nach W₀, Hebungswechsel samt RHS, Vollständigkeit der Schlüsselsuche in `key.cpp`, die Untergrenze für b.
- (g) Prüferordner: `run.sh` laufen lassen (Rückgabecode, Laufzeit, Referenzen), Gegenproben.

Am Ende eine Zeile: Ist 14.8 nach deinem Urteil jetzt relativ zu den gegengelesenen Eingängen lückenlos ausgeschlossen? Welche Eingänge sind dabei selbst noch ungelesen?

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Keine ausgeführten Beweise.

## Lieferung

- Datei `erkundung/char2-allgemein/opus-gegenlesung-14-8-luecke.md`, eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Kennzeichnung [H], [N], [Ü], [V].
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
