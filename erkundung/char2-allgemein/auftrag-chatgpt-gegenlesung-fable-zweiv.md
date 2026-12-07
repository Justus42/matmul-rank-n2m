Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Gegenlesung der Reduktion und Werkzeuge in `fable-zweiv.md`

Ergebnis als neue Datei `chatgpt-gegenlesung-fable-zweiv.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Neuer Chat oder der Chat von `chatgpt-zweiv-2.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Ein Ziel

Prüfe die Teile von `erkundung/char2-allgemein/claude/fable-zweiv.md`, auf denen der offene Schritt S aufbaut. Ob S selbst gilt, ist nicht gefragt; daran arbeitet eine andere Sitzung. Zwei Teilfragen:

1. **Reduktion FR (§3.5):** Trägt der Schluss „S ⇒ 2t₀ ≤ N₀ ⇒ 2t ≤ N + 2R“? Prüfe dabei:
   - t ≤ t₀ + a* mit a* = N − N₀;
   - a* ≤ 2R;
   - die Variante 2t ≤ N + 3R − EE über die RET-Kappe für a*;
   - ob die Schnittdimension an zwei Scherwerten richtig mit t₀ verglichen wird (Umbenennen der Transzendenten).
2. **Werkzeuge FE (§3.3) und FP (§3.4):** Trägt E(z) ∩ H(z′) = G₀ ⊗ K? Trägt das Pollemma für k = 1 und die Induktion, unter (G1)/(G2)? Markiere die Stellen, die Charakteristik 2 benutzen. Vergleiche FP mit `chatgpt-zweiv-2.md` §2.3, das dasselbe Argument enthält.

**Abbruchregel:** Für jeden Schritt ein Urteil (trägt / trägt mit Korrektur / Lücke) und bei einer Lücke der genaue fehlende Satz. Keine neuen Herleitungen über eine Korrektur hinaus, kein LP, keine Rechnungen.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/fable-zweiv.md` §1 bis §3 und §6
- `erkundung/char2-allgemein/chatgpt-zweiv.md` §1 und §3
- `erkundung/char2-allgemein/chatgpt-zweiv-2.md` §2
- bei Bedarf `erkundung/char2-allgemein/chatgpt-diagonalkern.md` §3.2 und `chatgpt-diagonalkern-2.md` §2

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Schritt, Urteil, Korrektur oder fehlender Satz.
- Höchstens etwa 8 Seiten.
