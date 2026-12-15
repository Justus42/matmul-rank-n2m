Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung ⟨4,2,15⟩, letztes Profil, und Kernschranke auf D₀

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/n2n/chatgpt-4215-letztes-profil.md` schließt das Profil (8, 17, 21, 0, 7) bei m = 15 und Länge 92 aus. Daraus folgt mit dem Familiensatz R(⟨4,2,15⟩) ≥ 93. Tragend ist §3.2–3.3: (HK) gibt d₀ ≥ 4. Die Mehrkernschranke, angewandt auf den inneren Kern D₀ statt auf D, gibt dim A b(D₀) ≥ d₀ + 5 ≥ 9. Wegen A b(D₀) ⊆ b(D) ist aber dim A b(D₀) ≤ 7.

Prüfe:

1. (HK) in m-Form ohne D₀ = 0: Γ: D → U³ mit Kern D₀ und Bild in ker H, dim ker H = 3k − h (`erkundung/n2n/chatgpt-n4-beweisfassung.md` §3.5).
2. (P-sub) für jeden Teilraum T′ ⊆ D mit dim T′ ≥ 2, also die Mehrkernschranke aus Beweisfassung §3.4 mit (P7) auf einem Teilraum. Gilt das auch für D₀ und in jeder Charakteristik?
3. Die Kontrolle über (Qshort) in §3.4 des Berichts und die Strukturaussagen in §2 und §3.1. Sie sind für den Ausschluss entbehrlich, bitte nur auf Fehler lesen.
4. Die Verallgemeinerung: Mit (HK), (QS) und (P-sub) zusammen überlebt ein Profil nur, wenn es ein d₀ gibt mit s − d₀ ≤ 3k − h, d₀ ≥ 1 ⟹ d₀ + 9 ≤ m und d₀ ≥ 2 ⟹ d₀ + 5 ≤ s. Der Begleitchat hat das auf die Restlisten aus deiner Familienzählung angewandt (`erkundung/n2n/begleitchat-hk-teilraum/hk_teilraum.py`). Ergebnis bei m = 11 bis 15: 32 → 24, 19 → 13, 8 → 4, 4 → 2, 1 → 0. Prüfe die Regel und lass das Programm laufen.

## Form

Datei `erkundung/n2n/opus-gegenlesung-4215.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Rechnen erlaubt, ein Block von höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
