Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): binärer Frobenius-Schritt bei m = 10, 11, 12

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15). Eine Sitzung.

## Hintergrund

In der binären ⟨3,2,13⟩-Kette gibt es einen Frobenius-Schritt, der über F₂ s = 0 liefert. Deine Gegenlesung `erkundung/moonshots/3213-fanokern/opus-gegenlesung-fanokette.md`, Punkt 2, hat ihn für m = 13 nachgerechnet. Die Bestandsaufnahme `erkundung/a10-a12/opus-bestandsaufnahme-a10-a12.md` (§7.3 Punkt 1, §9.2 Auftrag 1) schlägt vor, ihn bei m = 10–12 einzusetzen. Dort wurde er nie benutzt.

## Frage

Gilt der Schritt bei m = 10, 11 und 12, Länge 5m − 1, über F₂ wörtlich oder mit Anpassung? Was bleibt dann von den Restprofilen über F₂?

Im Einzelnen:
1. Welche Voraussetzungen des Schritts benutzen m = 13 oder die dortigen Zahlen (q, ℓ, k, |Y|, |Ω|)? Gilt jede davon bei m = 10, 11, 12?
2. Welche Restprofile aus `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` (§1, §9, §10) überleben über F₂? Insbesondere: Fällt B₁₀? Bleibt A₁₀ mit L = 17, mit L = 18 oder mit beiden?
3. Falls der Schritt nicht oder nur teilweise trägt: An welcher Stelle bricht er, und lässt sich das reparieren?

## Eingänge

- `erkundung/moonshots/3213-fanokern/opus-gegenlesung-fanokette.md` und der dort unter Punkt 2 gegengelesene Bericht
- `erkundung/a10-a12/opus-bestandsaufnahme-a10-a12.md`
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`
- `lean/YangBounds/SlopeRestProfiles.lean`
- weitere Dateien nach Bedarf; nenne sie im Bericht

## Lieferung

Ein Bericht `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md`, mit einer Tabelle: m, Profil, Charakteristik, Lage vorher, Lage nachher, Beleg. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-binaerer-schritt-m10-12`.
