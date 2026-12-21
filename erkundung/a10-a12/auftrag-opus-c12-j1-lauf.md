Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): C₁₂, die Lücke bei j = 1 als endlicher Lauf

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-c12-j1-lauf`.

## Lage

Dots `erkundung/a10-a12/chatgpt-c12-singulaere-projektion.md` §2 überträgt Astras Projektionstest auf k_H = 11 (Nr. 4 und Fünferteil von Nr. 6). Helium (`antigravity-gegenlesung-c12-singulaer.md`, Punkt 2 und Teil 2, Punkt 1) findet: Bei j = 1 trägt die Punktsumme Σ_P(5 − h + dim D_P) ≥ 20 nicht; begründet ist nur ≥ 18. `chatgpt-c12-singulaere-projektion/search4orb.cpp` überspringt dadurch 1 110 Bahnen; Helium hat 19 davon (h = 5, Summe 18) nachgerechnet, 1 091 bei h = 3, 4 sind offen.

## Ziel

1. Prüfe Heliums Befund an der Quelle: Welche Punktsumme ist bei j = 1 wirklich begründet (Fables (B4) in `fable-c12-neuer-ansatz.md`)?
2. Lass die Aufzählung mit der begründeten Schranke laufen, ohne sonst etwas an der Logik zu ändern, und berichte für die zusätzlichen Bahnen die Zählungen wie in Dots Tabelle (Koeffiziententupel, mit Signaturebene, nach Rang, linear).
3. Bleibt „linear“ null, ist die Lücke 1 geschlossen. Sonst beschreibe die überlebenden Räume.

Ändere Dots Dateien nicht; lege deine Fassung des Programms daneben ab und nenne den Unterschied als `diff`.

**Abbruchregel:** Passt der Lauf nicht in drei Rechenblöcke, liefere eine Größenschätzung und höre auf.

## Lieferung

- Ein Bericht `erkundung/a10-a12/opus-c12-j1-lauf.md`, Programme und Ausgaben in `erkundung/a10-a12/opus-c12-j1-lauf/`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
