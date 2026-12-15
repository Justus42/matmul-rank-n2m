Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Restlisten für ⟨4,2,m⟩, m = 6 bis 9, bei Länge 6m + 2

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Hintergrund

Für m = 10 und m ≥ 11 ist R(⟨4,2,m⟩) ≥ 6m + 3 geschlossen oder als Prosa vorhanden (`erkundung/LANDKARTE.md`, Strang 5). Offen sind m = 6, 7, 8, 9. Bei m = 6, 7, 8 wäre 6m + 3 der exakte Rang. Die Untergrenze 6m + 2 liegt dort in Lean vor (`n4_rank_ge_six`), und D₀ = 0 folgt aus (QS). Die grobe Sichtung des Begleitchats (`erkundung/n2n/begleitchat-hk-teilraum/rest_klein.py`, `ausgabe_klein.txt`) lässt 78, 65, 54 und 39 Profile.

## Aufgabe

Eine exakte Bestandsaufnahme, keine Beweise:

1. Stelle die Liste der gegengelesenen Profiltests zusammen, die für jedes m gelten. Quellen: deine Familienzählung (`opus-gegenlesung-familie-4m-programme/zaehlung.py`), die Kernschranke auf D₀, die Schlupf-0-Regeln 4s ≤ m und 3m − l ≤ 3(ρ − δ) und die Zahlentests aus 4211–4214 (κ = 3ρ − h, R3, c = 1 und die Kettenlänge, das Ende über K7, Bildebene bei δ = 2, VZ bei Schlupf 1). Prüfe bei jedem Test, ob er für m = 6–9 gilt. Achte besonders auf Lemma 1 (υ ≤ 2), das erst ab m = 15 bewiesen ist.
2. Rechne die Restlisten für m = 6, 7, 8, 9 aus, nach Schlupf und Werkzeugtyp gegliedert. Welche Profile fallen schon durch bewiesene Zahlentests, welche passen zu einem vorhandenen Ausschlussmuster (Kette, Bildebene, Träger, freie Rückkehr), welche brauchen ein neues Werkzeug?
3. Schlage für m = 8 und m = 9 eine Aufteilung in ChatGPT-Aufträge zu je höchstens etwa 15 Profilen vor, gleiche Werkzeugtypen zusammen. Für m = 6 und m = 7 nenne, was bei Schlupf 3 und 4 fehlt.

Ein Rechenblock von höchstens 30 Minuten. Lege das Programm in einen Ordner neben deiner Datei.

## Form

Datei `erkundung/n2n/opus-restlisten-4m-klein.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
