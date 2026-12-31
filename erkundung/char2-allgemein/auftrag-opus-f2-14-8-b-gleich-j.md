Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): die Fälle b = j(U) der 14.8-Kette ins Register von Dots Reparatur holen

Auftragsnummer: `opus-f2-14-8-b-gleich-j`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`. Ändere nur die Dateien deines Auftrags (Bericht und dein Ordner). Rechenblöcke höchstens 30 Minuten; Längeres in Blöcke teilen.

Dieser Auftrag war zuerst an Dot gerichtet. Er ging an Opus, weil Dot belegt ist.

## Lage

- Dots Reparatur `erkundung/char2-allgemein/chatgpt-f2-14-8-luecke.md` (LÜ) mit Ordner `chatgpt-f2-14-8-luecke/` (`fullgen.py`, `full.cpp`, `key.cpp`, `refine.py`, `run.sh`) ist von Opus gegengelesen (`opus-gegenlesung-14-8-luecke.md`). Dort trägt kein Punkt nicht. 14.8 ist danach relativ zu den Eingängen lückenlos ausgeschlossen.
- Offen bleiben ungelesene Eingänge, vor allem **DV §§6.1, 6.2, 7.1–7.3** ((2,2,4), h = 7, b = j(U) = 2, `chatgpt-14-8-d-vier.md`). Dazu kommen **DVR §§5.2–7** ((2,2,3), h = 7, r_Y = 1, b = 1, `chatgpt-14-8-d-vier-rest.md`), die bisher nur als Gang gelesen sind. Siehe `erkundung/weg-siebzig.md` §3, Rang 6 („Naht B23“).
- `opus-gegenlesung-14-8-luecke.md` Teil 2, Punkt 2 vermutet zweierlei. Erstens ist DVRs Fall (4) strukturell Modus 41 mit u = 3. Zweitens wäre DV §7 (b = 2) ein Modus „42“ mit W_G = P_G k₁ + Q_G k₂ und u = 4. Fallen beide in `fullgen`/`full`/`key`, sind DV §§6.1–7.3 und DVR §§5.2–7 nicht mehr nötig. Die Kette hinge dann für h = 7 an einem einzigen Programmtyp.

## Ziel

Ein Ziel: **Rechne die Fälle b = j(U) (u = 3 bei b = 1, u = 4 bei b = 2) mit dem LÜ-Register nach.** Danach sollen DV §§6.1–7.3 und DVR §§5.2–7 als Eingänge entfallen. Weitere Fälle gehören nicht dazu.

- Leite die Normalformen der neuen Modi selbst her, oder begründe die Übernahme aus DV/DVR Zeile für Zeile.
- Ändere Dots Programme nicht. Lege angepasste Kopien in deinen Ordner und nenne jede Abweichung.
- Findest du ein Gegenmodell, prüfe es getrennt an den übrigen 14.8-Voraussetzungen und melde es. Das ist ein gleichwertiges Ergebnis.

**Abbruchregel:** Bringen drei Ansätze keinen Fortschritt, benenne die Hängestelle, lege sie unter `versuche/` ab und hör auf.

## Lieferung

- Bericht `erkundung/char2-allgemein/opus-f2-14-8-b-gleich-j.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“.
  - Danach eine Tafel mit den Spalten Satz, Voraussetzungen, Geltungsbereich, Belegart und offene Teile.
  - Kennzeichnung [H], [N], [Ü], [V].
- Ordner `erkundung/char2-allgemein/opus-f2-14-8-b-gleich-j/` mit:
  - POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH; zwei Kerne; höchstens 30 Minuten; gemessene Laufzeit im Bericht);
  - Referenzen als `.txt` (`.gitignore` ignoriert `*.out`);
  - `SHA256SUMS`;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. „geprüft“ nicht für eigene Rechnungen.
- Die Gegenlesung kommt danach aus einer anderen Modellfamilie.
