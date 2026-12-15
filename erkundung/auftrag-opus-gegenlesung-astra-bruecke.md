Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung „Astra-Brücke — Rückkehr in einer Zeilenebene“

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/codex-astra-bruecke.md` §§1–4. Prüfe:

1. **§2:** die Injektion (2) und die Schranke (3) s ≤ dim D₁ ≤ r − (n+1)m; bei n = 2 die Folgerung b₂ ≤ r − 3m.
2. **§3:** c₁ ≤ g ≤ 2b₂ (Vandermonde über drei Schnitte, auch in Charakteristik 2), die Polynomidentitäten (4) mit frischer Variable h, der Teilbarkeitsschluss bei Rang zwei und der Fall Rang eins, daraus die Behauptung und (5).
3. **§4:** Stimmen die übernommenen Eingänge rk G₁ ≤ τ + κ, 0 ≤ κ ≤ τ und τ + κ ≤ 6e mit (BUD) in `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §1 und deren gegengelesener Herkunft überein (`erkundung/n2n/opus-gegenlesung-steigung-n4.md`)? Rechne die Kette (6) bis 2m ≤ 31e + 12b₂ nach, ebenso die Folgerung für b₂ ≤ Ce + δ′m mit δ′ < 1/6.
4. Ist die abgeschwächte Brücke b₂ ≤ Ce + δ′m wirklich schwächer als die Steigungsaussage selbst? Fable (`erkundung/fable-bruecke-schnitte.md` §0 Punkt 3) hatte (BR) als gleichwertig zur Steigung beschrieben. Ein Satz Einordnung genügt.

## Form

Datei `erkundung/opus-gegenlesung-astra-bruecke.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Rechnen erlaubt, ein Block von höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
