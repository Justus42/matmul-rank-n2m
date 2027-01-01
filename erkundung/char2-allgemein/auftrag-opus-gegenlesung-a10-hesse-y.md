Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Dots A₁₀-Bericht „Hesse-Rest“

Auftragsnummer: `opus-gegenlesung-a10-hesse-y`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Ändere nur deine Zieldatei.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-a10-hesse-y.md` mit Prüferordner `chatgpt-a10-hesse-y/` (Autor Dot, OpenAI). Er baut auf `chatgpt-a10-basisstellen-hermite.md` (BH) auf. Deine Gegenlesung von BH liegt vor: `opus-gegenlesung-a10-basisstellen.md`, #2248.

Zu lesen sind:

- Satz O (Auslassungsrang, Zertifikat über ℤ[w] und die Ausnahme F₄);
- Satz T (Trägerdreieck, Schranke (2) und (T));
- Satz I;
- Satz D3 (§§4.1–4.5 mit beiden Preisrechnungen);
- Satz C;
- Satz Q4;
- der Defekttest (R) mit dem Zertifikat für das u = 8-Modell;
- die Resttafel in §7.

Eingänge: AF, U, AL und die Defektträger-Datei wie in Dots §0. Die Profilreduktion gehört nicht zum Auftrag.

## Teil 1: Urteil (zuerst und vollständig)

- Je Satz bzw. Abschnitt: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ die genaue Stelle.
- Achte besonders auf:
  - die Herleitung der drei reinen Kernrichtungen und des nichtkonkurrenten Dreiecks in T;
  - die Zählung 24 Inzidenzen → Σ d_P ≥ 20 in I;
  - die Fallunterscheidung „C Dreiecksseite oder nicht“ in D3;
  - die Annahme „dim D ≤ 1“ und wo sie herkommt.
- Lass `run.sh` laufen (Rückgabecode, Laufzeit, Referenzen). Rechenblöcke höchstens 30 Minuten.

Am Ende eine Zeile: Was bleibt vom Zweig K₀ ≠ 0 bei L = 18 nach dieser Gegenlesung offen?

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Keine ausgeführten Beweise.

## Lieferung

- Datei `erkundung/char2-allgemein/opus-gegenlesung-a10-hesse-y.md`, eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Kennzeichnung [H], [N], [Ü], [V]. In Urteilsspalten nur „trägt“, „trägt mit Präzisierung“, „trägt nicht“. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
