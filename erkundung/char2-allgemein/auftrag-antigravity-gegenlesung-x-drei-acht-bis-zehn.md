Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: gebündelte Gegenlesung von Dots x.3-Teilen VIII, IX und X

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Schreibe deine Ergebnisdatei selbst ins Repo und öffne einen eigenen Pull Request gegen `main`. Ändere nur deine Zieldatei.

## Gegenstand

Alle Dateien unter `erkundung/char2-allgemein/`:

- Teil VIII: `chatgpt-f2-x-drei-acht.md`, Prüferordner `chatgpt-f2-x-drei-acht/`.
- Teil IX: `chatgpt-f2-x-drei-neun.md`, Prüferordner `chatgpt-f2-nachtsitzung/` (dort liegen auch die Programme zum Verdrehungspreis; die gehören nicht zu diesem Auftrag).
- Teil X: `chatgpt-f2-x-drei-zehn.md`, Prüferordner `chatgpt-f2-x-drei-zehn/`.

Die drei Teile bauen aufeinander auf. Zusammen sollen sie im Zweig H6, h = 5, n = 1 bei m = 14 von den Formen aus Teil VII auf 153 Restformen führen. Lies sie als eine Kette. Zum Nachschlagen: `chatgpt-f2-x-drei-sieben.md`, `opus-14-3-h6-budget.md`, `opus-14-3-h6-u-null-rest.md`, `opus-14-3-h6-rho-eins-rest.md`, `opus-14-3-h6-gleichheit.md`.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe diese Punkte. Gib je Punkt ein Urteil: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ nenne die genaue Stelle.

- (a) Teil VIII: LQ8 und CQ8 (Kreuzspann), E8 (direkte Farbteilung bei k₂ = 0) und G8 (k = 1, r = 2 fällt).
- (b) Teil VIII: der Übergang zu den 235 Formen im Fünferraum. Ist die Aufzählung vollständig?
- (c) Teil IX: FC9 (Faserkapazität) und FS9 (Farb-Split). Fällt die 24er-Familie wirklich ganz?
- (d) Teil IX: der J_*-Quotient (§4.1) und die 38 Quotientenregister.
- (e) Teil X §1: B10 und GL10, besonders der Schluss vom Relationsblock auf g ≥ 2 und das Argument mit Gewicht ≤ 2 bei dim K = 2.
- (f) Teil X §2: IQ10, besonders b_in = j + κ₀ − k_in + e − ρ_in, der Schluss auf j ∈ {11, 12} und der vollständige Test auf Breite 3 bzw. 2 (§2.2).
- (g) Teil X §3: Ist der Rest von 153 Formen richtig beschrieben (ρ′ = 0, Σ_c g_c ≤ 1)? Sind die drei Relaxierungen korrekt als notwendige Bedingungen gebaut?
- (h) Die Kette: Hängt ein Schritt an einer Annahme, die ein früherer Teil nicht liefert? Stimmen die übergebenen Zahlen (235, 211, 153) über die Teile hinweg?
- (i) Prüferordner: Lass die drei `run.sh` laufen. Melde je Rückgabecode, Laufzeit und ob alle Referenzen gleich sind. Prüfe die Gegenproben.

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Neue Ideen, übersehene Werkzeuge oder nächste Fragen, besonders zu einem gekoppelten Test für die 153 Restformen. Keine ausgeführten Beweise.

## Lieferung

- Datei `erkundung/char2-allgemein/antigravity-gegenlesung-x-drei-acht-bis-zehn.md`, Pull Request gegen `main`. Der Titel beginnt mit `antigravity-gegenlesung-x-drei-acht-bis-zehn`. Titel und Commit-Betreff nennen keine Zählerstände, Statuswörter oder Urteile.
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
