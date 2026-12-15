Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung des Punktschnitts bei kleinster Dimension 3

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/fable-innere-dimension-drei.md`, die Punkte 3 bis 6 der Liste in §8:

3. die Identität a(x′) ⊙ gⁱ_ζ = Σ_c a(x_c) ⊙ κ_c mit κ_c ∈ 𝒦 und daraus dim A𝒦 ≥ r − σ_R (§2.3);
4. dim A𝒦 = (k−1)m + n(m+e) − h − η₁ − η₂ mit η₁, η₂ ≥ 0, insbesondere die Wohldefiniertheit der beiden Surjektionen bei u ≠ 1 (§2.3);
5. 0 ≤ σ_R ≤ m + l/(k−1), mit σ_R = m + l bei k = 2 (§2.3);
6. Lemma 12 für n = 3 in der Form dim D₁ ≥ s − (2h − l) mit h = (k−1)m − s (§2.2).

Die Punkte 1 und 2 (§2.1, §2.2) nur, soweit 3 bis 6 an ihnen hängen. Nicht Gegenstand: die Schranken in §2.5 und §2.6, §§3 bis 7, die Rechnungen.

## Eingänge

Lies auch `erkundung/literatur/begleitchat-pruefung-stapleton-24732045.md` (Zenodo 24732045, Stapleton). Dort läuft Lemma 12 für n = 3 über Lemma 8 und ist charakteristikfrei. Prüfe, ob Fables Einschränkung auf Charakteristik 0 oder groß in §2.5 damit entfällt.


Bei k = 2 soll alles mit den gegengelesenen Aussagen übereinstimmen: (N) und die Koszul-Budgets aus `erkundung/n2n/chatgpt-moonshot-4210.md` §§2 bis 3 nach `erkundung/n2n/opus-gegenlesung-ds.md`. Prüfe diesen Grenzfall ausdrücklich. Die Programme unter `erkundung/innere-dimension-drei-programme/` darfst du benutzen, sie sind aber kein Beleg.

## Form

Datei `erkundung/opus-gegenlesung-innere-dimension-drei.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Für jeden der vier Punkte ein Urteil (trägt / trägt mit Reparatur / trägt nicht), mit der ersten Stelle, an der etwas fehlt, und gegebenenfalls der Reparatur. Rechnen erlaubt, ein Block von höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
