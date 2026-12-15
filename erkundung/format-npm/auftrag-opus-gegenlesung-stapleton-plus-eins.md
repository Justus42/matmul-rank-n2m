Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung „Stapleton + 1“ für ⟨n,p,m⟩

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/format-npm/chatgpt-stapleton-plus-eins.md` behauptet: Für jeden Körper und n ≥ 4, p ≥ 3, m ≥ 4 mit (p − 1)m ≥ n − 1 gilt R(⟨n,p,m⟩) ≥ (n + p)m + n − 1. Lies den Bericht vollständig. Zum Vergleich der Werkzeuge bei innerer Dimension 1 kannst du `erkundung/n2n/chatgpt-moonshot-4210.md` §3 (Dualinklusion), `erkundung/n2n/chatgpt-n4-beweisfassung.md` §§3.3–3.4 (Zweikernbarriere) und `erkundung/n2n/chatgpt-laenge-6m2-m10.md` §2 (Bildgerade) heranziehen.

Prüfe die Punkte aus §10, 1 bis 4, des Berichts, besonders:

1. **(SN)** für mehrere innere Richtungen und nach Körpererweiterung (§3), und das Sternbudget (2) mit der Mittelung über Ordnungen (§4.1).
2. **(5)**, die Mehrschnitt-Dualinklusion. Sie braucht die gemischten Brent-Identitäten für alle a inneren Richtungen. Prüfe auch (6) und die Definition von B_*.
3. **(7):** Dimension der Komponente des Nullorts von R auf dem Segre-Raum, Übergang zur dreifachen Segre-Einbettung, Gebrauch von (SN) auf dem algebraischen Abschluss, die beiden Zweige nach j.
4. **(9) und (10):** Ableitung nach z_i mit mehreren Parametern, gewichtete Quadrikeninjektivität in Charakteristik 2, der Schnitt zweier Rückkehrbilder und die Projektion auf s − 2 Koordinaten.
5. **§6 und §7:** die ganzzahlige Reduktion und die Büschelschlüsse für n = 4, p = 3, besonders der dritte Schur-Koeffizient und A_i(T) ⊂ T bei q = 3.

Rechnen erlaubt, ein Block von höchstens 30 Minuten, etwa um die Schlüsse aus §6 für kleine (n, p, m) abzuzählen oder (5) an einem echten Verfahren nachzuprüfen (Lille-Katalog, nichts davon ins Repo).

## Form

Datei `erkundung/format-npm/opus-gegenlesung-stapleton-plus-eins.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
