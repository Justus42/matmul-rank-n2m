Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Gegenlesung des Bauplans für die Rückkehrkette

Ein Ziel: prüfen, ob zwei Vereinfachungen im Bauplan die Prosa der Rückkehrkette richtig wiedergeben. Beweisprüfung, keine neue Rechnung. Der Bauplan stammt von einem Claude-Modell; deshalb liest ein Nicht-Claude-Modell gegen.

## Dateien

Repo `Justus42/matmul-rank-n2m`, Zweig `main`, alle unter `erkundung/char2-allgemein/`:

- `bauplan-rueckkehrkette.md` (Gegenstand, §1 und §2)
- `chatgpt-diagonalkern-2.md` (RET), §1.1, §2.1 bis §2.3, §3
- `chatgpt-diagonalkern.md` (DK), §3.2 und §3.3

Andere Dateien nicht öffnen.

## Teilfragen

1. **Bauplan §1, Konstanz ohne Skalenerweiterung.** Braucht die Kette in RET §2 und §3 und in DK §3.2 und §3.3 den Raum G₀ nur in diesen zwei Formen?
   - Lösungen des konstanten Liftsystems bleiben unter Hasse-Ableitungen Lösungen.
   - F_Ω vertauscht mit Hasse-Ableitungen.

   Oder wird G₀ irgendwo als Raum über dem Konstantenkörper gebraucht, etwa für eine Dimensionszählung oder eine Basiswahl? Nenne jede solche Stelle mit Formelnummer.
2. **Bauplan §2, κ statt ∇.** Gibt die Abbildung h ↦ [κ(h)] von ℳ ∩ H nach F^r/J mit dem punktweisen Schritt κ(w(f)) − w(f^♯) ∈ J (für f ∈ 𝒟₀ mit w(f) ∈ H) genau H2, r_H ≤ 2α? Prüfe dabei, ob q_z η′ ∈ J gilt, und wo RET das benutzt.

Antworte je Teilfrage mit „trägt“, „trägt mit Korrektur“ oder „Lücke“, dazu die Korrektur oder den fehlenden Satz.

**Abbruchregel:** Schließt Teilfrage 1 nicht in einem Durchgang, liefere den Zwischenstand und gehe zu Teilfrage 2. Keine Ausweitung auf andere Abschnitte.

## Form

Deutsch. Absätze mit den Marken **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**, nie „bewiesen“ oder „gelöst“. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Eine Markdown-Datei als Antwort; die Ablage übernimmt Justus als `erkundung/char2-allgemein/chatgpt-gegenlesung-bauplan.md`.
