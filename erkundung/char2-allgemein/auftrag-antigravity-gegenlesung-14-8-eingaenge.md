Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Gegenlesung der offenen Eingänge der 14.8-Kette

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Schreibe deine Ergebnisdatei selbst ins Repo und öffne einen eigenen Pull Request gegen `main`. Ändere nur deine Zieldatei.

## Gegenstand

Opus' Gegenlesung `erkundung/char2-allgemein/opus-gegenlesung-astra-vh-14-8.md` (Schlusszeile und §5) hält fest: 14.8 ist bei a_Ω = 3, 4 bedingt auf die ältere 14.8-Kette ausgeschlossen. Offen sind vier Eingänge, die keiner gegengelesen hat:

- DV §2, DV §6.3, DV §8.2 in `erkundung/char2-allgemein/chatgpt-14-8-d-vier.md` (Prüferordner `chatgpt-14-8-d-vier/`), dazu das h = 6-Register und die 20 Bahnen bei u = 1 (davon 19 injektiv) aus §8.2;
- CX §2 in `erkundung/char2-allgemein/codex-14-8-schluss.md` (Prüferordner `codex-14-8-schluss/`).

Hintergrund: Deine frühere Gegenlesung `antigravity-gegenlesung-14-8.md` hat die Kette als ganze gelesen; Opus' Gegenlesungen `opus-gegenlesung-14-8-teil.md` und `-zwei.md` decken andere Abschnitte ab. Lies die Präzisierungen P1 bis P5 bei Opus.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe diese Punkte. Gib je Punkt ein Urteil: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ nenne die genaue Stelle.

- (a) DV §2 (Sättigung, die 14-dimensionale Hyperebene und das Register `register/f4-high.txt`, 1784 Zeilen): Herleitung und Vollständigkeit.
- (b) DV §6.3.
- (c) DV §8.2: der gelockerte Punktpreis, das h = 6-Register, die 20 Bahnen bei u = 1.
- (d) CX §2.
- (e) Opus' Präzisierung P2: Deckt die h = 6-Rechnung der älteren Kette den injektiven Fall (H2) mit ab? Wo scheitern Opus' Gegenmodelle aus `opus-vh-14-8-injektiv.md` E6 dort?
- (e′) Zum Vergleich: Dots Nachtbericht `erkundung/moonshots/chatgpt-n2m-moonshot-kubikpreis-nacht.md` §§7–10 schließt auf anderem Weg (Kubikpreis, Außenquotientenmoment) 903 der 987 Registerzeilen aus Opus' H2-Register aus; 84 bleiben. Nicht gegenlesen, nur vermerken, ob die ältere Kette diese 84 abdeckt.
- (f) Prüferordner: `run.sh` von DV und CX laufen lassen, Rückgabecode, Laufzeit, Referenzen gleich.

Am Ende eine Zeile: Welche Voraussetzungen bleiben für den bedingten Ausschluss von 14.8 bei a_Ω = 3, 4 noch offen?

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Neue Ideen, übersehene Werkzeuge oder nächste Fragen. Keine ausgeführten Beweise.

## Lieferung

- Datei `erkundung/char2-allgemein/antigravity-gegenlesung-14-8-eingaenge.md`, Pull Request gegen `main`. Der Titel beginnt mit `antigravity-gegenlesung-14-8-eingaenge`. Titel und Commit-Betreff nennen keine Zählerstände, Statuswörter oder Urteile.
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet. In Urteilsspalten nur „trägt“, „trägt mit Präzisierung“, „trägt nicht“. Das Wort „geprüft“ ist dem Status vorbehalten.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
