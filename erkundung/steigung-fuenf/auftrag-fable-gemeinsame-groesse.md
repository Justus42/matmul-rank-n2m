Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: eine Größe aus A- und B-Seite zugleich

Modell: `claude-fable-5-2` über die Bridge (`ask_claude`, `batch: true`, Aufwand hoch). Dateien aus dem Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Antwort als `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md`. Bezahlt; nur nach Freigabe der konkreten Anfrage durch Justus. Liefert der Lauf nur Denken, Fortsetzung mit `continue_from` und neutraler Bitte („Schreibe jetzt die Antwort auf den Auftrag. Beginne sofort mit dem Text.“). Parallel: Astra zur Gegenseite (`auftrag-astra-defekt-b-seite.md`), Sol zur Breite (`auftrag-sol-kandidaten.md`).

## Prompt

Du arbeitest an unteren Schranken für den Tensorrang R_K(⟨3,2,m⟩). Lies zuerst `begleitdatei-konik-rahmen.md`, besonders §7 und §8. Alles dort ist ungeprüfte Prosa verschiedener Modelle; nenne jede Stelle, auf der du aufbaust.

**Ein Ziel.** Finde die Größe Φ aus §8: null bei HK-Verfahren, wachsend mit ℓ − m, weder grenzrangfest noch eine Funktion der Summenräume. Beschränke dich auf den Fall Δ_A = 0 (exakter Blockkern plus Konik-Rahmen, Δ_B = b₂). Liefere das stärkste Argument, das du herleiten kannst, oder den genauen Grund, warum eine solche Größe in diesem Rahmen nicht existiert.

Zwei Teilfragen:

1. **Gemeinsame Struktur.** Nach (B2) kostet jede Verletzung von (P1) Rang-zwei-B-Spalten, und die B-Bilanz allein ist nur die gespiegelte Frage. Welche Struktur entsteht, wenn man den A-Rahmen (Begleitoperator T, Paarsummen) und die Rang-zwei-B-Spalten zugleich betrachtet? Denkbar sind etwa: eine B-seitige Konikschar für die b₂ Spalten, der Kommutator [A, B] als Maß, eine Kopplung der Paarstücke Y_{ik} an die Zeilenräume der Rang-zwei-B_s. Ziel ist eine Ungleichung der Form ℓ − m ≤ F(Daten), die bei HK null gibt.
2. **Prüfstein.** Nur wenn Teilfrage 1 eine Kandidatenungleichung liefert: Was sagt sie am Kern m = 24, ℓ = 25 über F₄ mit b₂ ≥ 6 und an einem einzelnen Sechserkern (ℓ = m, dim J_Y = 2)? Die Ungleichung darf die Sechserkerne nicht ausschließen, wenn sie dort nur J_Y benutzt.

**Abbruchregel.** Schließt Teilfrage 1 nicht, liefere den Zwischenstand, die genau fehlende Aussage und eine endliche Rechnung (Ränge, Dimensionen über F₄ oder F₁₆), die sie an HK5, am Sechserkern und am Kern 24 prüfen könnte. Keine Wiederholung der Wege aus Begleitdatei §5, keine Profil- oder Fallaufzählung.

**Form.** Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden. Am Anfang ein Urteil in drei Sätzen. Charakteristik 2 und |K| markieren, wo sie eingehen. Höchstens etwa 8 Seiten.

## Dateien

- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`
- `erkundung/steigung-fuenf/chatgpt-rang-zwei-spalten.md` (Herleitung von (B2))
