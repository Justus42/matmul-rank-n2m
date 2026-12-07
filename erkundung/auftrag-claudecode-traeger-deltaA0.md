Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Trägertabellen für Verfahren mit Δ_A = 0

Einzelne Claude-Code-Sitzung außerhalb der Stufen, nicht der Orchestrator, Aufwand mittel. Keine Subagenten, keine Fremdmodelle, höchstens drei Rechenblöcke von je 30 Minuten. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/claudecode-traeger-deltaA0.md` und Skript `erkundung/claudecode-traeger-deltaA0.py`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Lage

**übernommen (Quelle)** — Der Kompressionsbericht (`erkundung/chatgpt-kompression.md`) gibt ein exaktes Kriterium (C). Danach lässt sich eine Spaltenrestriktion, die alle Summanden der Indexgruppen I (Eingabeseite) und J (Ausgabeseite) tötet, genau dann finden, wenn κ(I,J) = a + b − p ≤ k:
- a = dim Σ_{t∈I} V_t,
- b = dim Σ_{t∈J} W_t,
- p = Rang der Paarung.

Der offene Teilfall (§4.2, §6) ist das System mit Δ_A = 0. Dabei ist Δ_A = Σ_t rk α_t − 6m. Nach `erkundung/radar/methodentransfer-antigravity.md` (Formel in Zeile 80) gilt Δ_A = g + u + d_Ω + q. Gesucht ist eine Struktur, die günstige Indexgruppen erzwingt (|I ∪ J| ≥ cκ mit c > 24/5). Bisher gibt es nur die Gegenprobe an vier HK-Dateien.

## Ziel

Daten, keine Beweise. Ziel ist, Muster sichtbar zu machen, aus denen sich ein Lemma formulieren lässt.

1. **Verfahren sammeln:** alle exakten ⟨3,2,m⟩-Zerlegungen, die im Repo als Daten oder aus Skripten verfügbar sind:
   - `verfahren/3x2x*-hk71.json`;
   - die Konstruktionen in `erkundung/abflachung-bloecke/` (`hk_bloecke.py`, `blocksuche.py`);
   - direkte Summen dieser Blöcke;
   - einfache Basiswechsel (GL_3 × GL_2 × GL_m), die Δ_A erhalten.
   Prüfe jedes Verfahren über die Brent-Gleichungen. Berechne Δ_A und, wo möglich, Δ_B.
2. **Trägertabelle je Verfahren mit Δ_A = 0:**
   - Gruppiere die Summanden natürlich: Y-Fasern (Rang-eins-α mit gleichem Punkt), Ω-Summanden, Blöcke einer direkten Summe.
   - Gib für jede Gruppe und jede Vereinigung bis zu drei Gruppen die Werte (|I ∪ J|, a, b, p, κ, |I ∪ J| − 5κ) an.
   - Für m ≤ 8 zusätzlich das exakte Maximum M_k nach dem Skript aus `chatgpt-kompression.md` Anhang A, umgeschrieben nach Python.
3. **Kreuzidentitäten:** Prüfe an denselben Verfahren die Orthogonalität (4.1) aus `chatgpt-kompression.md` §4.2. Miss, wie weit die vollen Träger V_t, W_t über die kontrahierten Vektoren hinausgehen. Das ist der Anteil, der κ erhöht.
4. **Muster benennen:** Welche Gruppen sind günstig (|I ∪ J| ≥ 5κ), welche verlieren, und wie hängt der Verlust mit Fasergröße, Ω-Anteil oder Blockgrenzen zusammen? Formuliere höchstens drei Vermutungen. Jede muss an allen Daten gelten, mit Angabe, wie viele Fälle sie stützen.
5. **Gegenproben:** Nimm auch Verfahren mit Δ_A > 0 auf, falls verfügbar, und markiere den Unterschied.

## Lies

- `CLAUDE.md`, `versuche/README.md`
- `erkundung/chatgpt-kompression.md` (ganz)
- `erkundung/radar/methodentransfer-antigravity.md` §1, §3
- `erkundung/abflachung-bloecke/antwort.md` und die Skripte im selben Ordner
- `verfahren/README.md` und die JSON-Dateien dort

Nicht öffnen: Dateien `pruefung-*.md`, `opus-gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**.
- Skript mit Standardbibliothek oder SymPy, Aufruf `python3 -I -B`, exakte rationale Arithmetik, Rohausgabe unverändert im Anhang.
- Am Anfang: Zahl der Verfahren mit Δ_A = 0, beste und schlechteste Gruppenrate, die Vermutungen.

## Nachtrag (07.12.2026, Begleitchat)

**übernommen (Quelle)** — ChatGPT meldet für `verfahren/3x2x8-r40-hk71.json` einen Abbau 40 → 35: vier Terme gelöscht, drei Terme mit gemeinsamem erstem Faktor durch zwei ersetzt. Das ist noch nicht im Repo belegt. Falls die Sitzung noch nicht begonnen hat, gilt zusätzlich zu Ziel 2: Gib neben den reinen Löschungen auch den Gewinn durch Zusammenlegen an. Für jede Gruppe mit gemeinsamem Faktor in einem Slot ist das |G| minus der Rang des eingeschränkten Gruppenanteils.
