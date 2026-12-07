Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: den Diagonalkern δ_T in Charakteristik 2 messen

**Modell: Gemini 4 Neon, Reasoning hoch.**

Ergebnisdatei `erkundung/char2-allgemein/antigravity-diagonalkern-messung.md` mit Skripten im selben Ordner, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil. Rechenblöcke höchstens 30 Minuten, höchstens sechs Blöcke.

## Lage

**übernommen (Quelle)** — In Charakteristik 2 hängt die Steigung über jedem Körper am Kern δ_T des quadratischen Dreieckszeugen (`erkundung/char2-allgemein/auftrag-chatgpt-diagonalkern.md`, Abschnitt Lage). Bekannt ist δ_T ≤ min(h* + v + B, 2v + B, 2N, 2(N − t) + B). Mit δ_T ≤ 2v statt 2v + B wäre über jedem Körper 606/125 erreicht.

**übernommen (Quelle)** — Die bisherige Messung (`messung-p-delta.md`, `messung-p-delta.py`) fand überall δ_T = 0, aber nur weil N ≤ 3 und K₂ = 0 waren. Der kritische Bereich (B > 0 und N ≥ 2 zugleich, K₂ ≠ 0, d ≥ 1) kam in keinem Werkzeug vor.

**übernommen (Quelle)** — Deine Familie `4Om+k·HK` (`erkundung/steigung-150-31/quadratisch/antigravity-ausnahmegerade.md`) hat in Charakteristik 2 dim H_λ = k bis 3. Sie ist ein naheliegender Startpunkt mit größerem H.

## Ziel

1. **Messgrößen:** Erweitere `messung-p-delta.py` oder dein Diagnosemodul. Für jedes Verfahren in Charakteristik 2 (über F_{2^12} oder F_{2^16}) sind auszugeben:
   - n, s, v, B, N, t, h*, d, ν;
   - δ_T, getrennt in Koszul-Anteil (y ∈ T_E) und Diagonalanteil (e₀ + a₁²e₁ + a₂²e₂ = 0), Definitionen nach `quadratisch/claudecode-606-char2.md` (Abschnitt zur Gestalt des Kerns bei 2 = 0);
   - beim Diagonalanteil außerdem der Rang der Tripel (eins oder zwei, wie in `versuche/V-Q1-diagonalkern-rang-drei.md`) und der Teil, der unter ψ nicht in E fällt.
   - Prüfe für jedes Verfahren δ_T ≤ 2v, δ_T ≤ h* + v, δ_T ≤ N und δ_T ≤ d.
2. **Gezielte Konstruktion:** Suche Verfahren mit B > 0, N ≥ 2 und K₂ ≠ 0, möglichst mit großem s. Diesen Bereich hat bisher kein Werkzeug erreicht. Startpunkte:
   - `4Om+k·HK`;
   - die HK-Konstruktion m = 3, r = 15 in Charakteristik 2 und ihre Kopien und Kopplungen;
   - deine Kurzverfahren-Familien (`antigravity-kurzverfahren-tlambda.md`).
   Länge zunächst egal.
3. **Hauptfrage:** Gibt es ein Verfahren mit δ_T > 2v + h*, also mit echtem B-Anteil? Wenn ja: Gib es vollständig an, mit Reproduktionskennung und Brent-Prüfung. Wenn nein: Melde den abgedeckten Bereich als Nullmessung, ausdrücklich ohne Ausschluss.
4. **Kontrolle:** in ungerader Charakteristik dieselben Verfahren (sofern vorhanden) mit δ_T = 0.

## Lies

- `CLAUDE.md`, `versuche/README.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`
- `erkundung/char2-allgemein/auftrag-chatgpt-diagonalkern.md` (nur Abschnitt Lage)
- `erkundung/char2-allgemein/messung-p-delta.md`, `messung-p-delta.py`, `chatgpt-kernungleichung.md`
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md`
- `erkundung/steigung-150-31/quadratisch/antigravity-ausnahmegerade.md` und deine Skripte dort
- `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-tlambda.md`

Nicht öffnen: Dateien `pruefung-*.md`, `opus-gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Rechnungen mit `python3 -I -B`, Rohausgaben unverändert im Anhang.
- Am Anfang ein Urteil: Verfahren mit echtem B-Anteil gefunden, oder Nullmessung mit abgedecktem Bereich.
