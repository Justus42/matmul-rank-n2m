Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung der Familie ⟨4,2,m⟩, R ≥ 6m + 3 ab m = 16

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/n2n/chatgpt-familie-4m-einheitlich.md` behauptet: Für jeden Körper und jedes m ≥ 16 gilt R(⟨4,2,m⟩) ≥ 6m + 3, ohne Annahme über den inneren Rückkehrkern D₀ und ohne (HK). Lies den Bericht vollständig. Für die Eingänge nimm `erkundung/n2n/opus-kette-4210-63.md` (Kettentabelle G1–G22), `erkundung/n2n/chatgpt-4210-schlupf-zwei.md` §3 und deine Gegenlesung `erkundung/n2n/opus-gegenlesung-4210-schlupf-zwei.md` dazu, soweit nötig auch `erkundung/n2n/opus-familie-4m-yang2.md`.

Prüfe die Punkte aus §6 des Berichts, besonders:

1. **Lemma 1 (§2):** die zweite (C+)-Ungleichung und die Bildgeradeninvarianz für beliebiges m und ohne D₀ = 0; die Zeilen von (AB); der Schluss s ≥ 2 ab m = 15.
2. **§3.1:** (N) und (SB) in m-Form, ohne Bezug auf den inneren Rückkehrkern.
3. **§3.2–3.3:** (RH) einschließlich der Striktheit für n′ ≥ 3 und (PZ+-a) in m-Form. Prüfe, ob der maximale Sternrang ρ auch für die nachträglich gewählte konstante Scheibe gilt.
4. **§3.4:** (BLOCK), RP links, statische Restriktion und Lemma 2, vor allem die beiden Zusätze: ε = 0 bei d = 1, γ = 0 und Konstanz von R_z bei Δ = 0.
5. **§4:** (FAM) und die Grenzfälle m = 17 und m = 16 (υ = 0, 1, 2).
6. **§5:** Stimmt die Behauptung, dass G11/G12, G13 (soweit HK betroffen), G14, G17–G19 und G21–G22 entbehrlich sind? Hängt irgendein benutzter Eingang doch an m = 10 oder an D₀ = 0?

## Zusatzrechnung

Zähle für m = 11, 12, 13, 14 und 15 die Profile (ρ, l, h, δ, s) mit Zusatzgrößen (t, υ, Δ, γ, ε), die genau die Bedingungen des Berichts erfüllen: (ZB), (Lmin), (PZ+_m) mit Lemma 2 und die Sonderfälle bei Δ ≤ 1, ohne (HK) und ohne D₀ = 0. Vergleiche mit der Spalte „roh“ in `opus-familie-4m-yang2.md`. Ein Rechenblock von höchstens 30 Minuten. Lege das Programm in einen Ordner neben deiner Datei.

## Form

Datei `erkundung/n2n/opus-gegenlesung-familie-4m.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Am Ende die Restliste je m für 11 bis 15. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
