Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung „Stapleton + 2“, Teilfamilie

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/format-npm/chatgpt-stapleton-plus-zwei.md` behauptet R(⟨n,p,m⟩) ≥ (n + p)m + n über jedem Körper für m ≥ n ≥ 6 mit ⌊(n − 1)/2⌋ + 3 ≤ p ≤ n und für n = p = 5, m ≥ 5. Insbesondere R(⟨n,n,m⟩) ≥ 2nm + n für m ≥ n ≥ 5. Eingang ist (S+1) aus `chatgpt-stapleton-plus-eins.md`, gegengelesen in `opus-gegenlesung-stapleton-plus-eins.md`.

Prüfe die Punkte aus §6 des Berichts:

1. **Lemma (DG), §2.2:** Orientierung der Auswertungsmatrix T(x), Kodimension der Determinantenvarietät, Dimension des Urbildkegels auch bei nicht injektivem x ↦ T(x), die Inzidenz mit beliebigen y_i im Kern (nicht nur proportionalen), Vektorbündel auf einer dichten offenen Menge der Komponente, Anwendung von (SN) auf das Segre-Bild. Hier liegt die eigentliche Neuerung.
2. **(G+), (W) und (P+), §2.3.**
3. **(Q-sub) und (Q-out), §3.1:** gewichtete Quadrikeninjektivität auf dem äußeren Kern D_R, Verkürzung, Zielinklusion in P.
4. **§4.1 und §4.2:** die ganzzahlige Fallrechnung, besonders 6C − d(a + 1) > 0, u = 0 aus (P+), s > 0, die Schranke für k + l und bei n = p = 5 der Schritt mit DG für v = 2.
5. **§5:** nur auf Fehler lesen. Die Teilfamilie hängt nicht davon ab.

Rechnen erlaubt, ein Block von höchstens 30 Minuten, etwa (DG) an Lille-Verfahren prüfen oder die Fallrechnung abzählen. Nichts davon ins Repo außer dem Bericht.

## Form

Datei `erkundung/format-npm/opus-gegenlesung-stapleton-plus-zwei.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
