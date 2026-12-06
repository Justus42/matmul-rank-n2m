Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Steigung 606/125 in Charakteristik 2

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Höchstens drei Blöcke zu je 30 Minuten. Ergebnisdatei: `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md`, dazu Skripte im selben Ordner, als Pull Request an `main`.

## Lage

- Über jedem Körper ist 150m ≤ 31R in Lean (Paket 14, `rank_three_two_slope_150_31`), Steigung 4,8387.
- Für 2 ≠ 0 ist 606m ≤ 125R in Lean (Paket 8, `SlopeQuadraticRank.lean`), Steigung 4,848.
- Die Prosa dazu ist `quadratisch/chatgpt-2-606-125.md`. Dort steht am Ende, dass die Schritte Q20/Q24 und die Koszul-Fehleridentitäten charakteristikfrei sind, die Steigung 606/125 aber „weiterhin die Division durch 2“ benutzt.
- Seither gibt es Werkzeuge für Charakteristik 2: Diagonalkern mit Frobenius, Gram-Form des Split-Flattenings, Ratio-Sättigung.

## Frage

1. **Wo wird durch 2 geteilt?** Liste jeden Schritt der Kette zu 606/125 auf, der 2 ≠ 0 benutzt, in Prosa und in Lean (`paket-8/SlopeQuadraticRank.lean`, `lean/bauplan-606.md`). Nenne je Schritt Datei und Zeile.
2. **Ersatz in Charakteristik 2:** Ersetze jeden solchen Schritt durch ein Argument ohne Division durch 2, etwa einen Diagonalkern, die Frobenius-Struktur oder die Gram-Form. Gelingt das nicht, bestimme den genauen Verlust als Korrekturterm im linearen Budget.
3. **Steigung:** Rechne mit dem Ergebnis die beste Steigung über jedem Körper aus (exakte rationale Arithmetik, als LP über die Profilgrößen wie in den Quellen). Sie ist entweder 606/125 oder eine Zwischenstufe über 150/31. Gib auch die Profile an, in denen das LP scharf ist.
4. **Kontrolle:** Prüfe neue Identitäten, wo möglich, exakt an kleinen Beispielen über GF(2^k).

Trägt ein Prosa-Schritt der Vorlage nicht, ist das ein Befund und wird berichtet. Eine bedingte Verbesserung, also eine Steigung unter einer genau benannten Zusatzannahme, ist ein eigenes Ergebnis.

## Lies

- `CLAUDE.md`, `erkundung/begleitchat-einstieg.md` (Begriffe)
- `erkundung/steigung-150-31/quadratisch/chatgpt-2-606-125.md`
- `erkundung/steigung-150-31/uebergabe-chatgpt.md` (Herleitung von 150/31)
- `erkundung/steigung-150-31/lean/bauplan-606.md`, `lean/paket-8/` und `lean/paket-14/bericht-14.md` (wie 150/31 auf jeden Körper gebracht wurde)
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §2.1 (Diagonalkern in Charakteristik 2) und `chatgpt-e11-deltaA-eins-gram.md` §3 (Gram-Form)
- `versuche/`, soweit es um Steigung oder Charakteristik 2 geht

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Skripte mit Code und Rohausgabe.
- Am Ende eine Bilanz: Schritte mit 2 ≠ 0, ersetzt oder nicht, erreichte Steigung, was eine Gegenlesung braucht.
- Commit-Betreff und PR-Titel ohne Ziffern, Zahlwörter und Urteil. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
