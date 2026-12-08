Außerhalb der Stufen, ungeprüft, kein Status.

# Literaturauftrag an ChatGPT: Rangadditivität auf direkten Summen

Ergebnis als neue Datei `chatgpt-direktsummen.md`; Justus legt sie unter `erkundung/literatur/` ab. Mit Websuche. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, nur die unten genannten Dateien, und nenne den Commit. (Ersatz für Gemini Deep Research, das am 08.12.2026 nicht lief.)

## Lage

**übernommen (Quelle)** — Im Projekt fehlt ein Lemma (LR): Ein Konik-Rahmen auf einer direkten Summe zweier exakter Blockkerne soll sich in lokale Rahmen gleicher Gesamtlänge zerlegen lassen. In Matrixform: Aus Id_V = Σ M_{xy} mit M_{xy} ∈ P_x ⊗ R_y und Rangsumme n₁ + n₂ sollen lokale Zerlegungen mit höchstens derselben Rangsumme folgen. Das ist eine Rangadditivität für besondere Familien von Teilräumen, verwandt mit Strassens Direktsummen-Vermutung. Diese ist allgemein falsch (Shitov).

## Ein Ziel

**Literaturlage zur Rangadditivität auf direkten Summen, mit Blick auf (LR).** Zwei Teilfragen:

1. **Bekannte Fälle.** In welchen Fällen ist die Direktsummen-Vermutung für Tensorrang bewiesen, und welche Gegenbeispiele gibt es? Gefragt sind jeweils
   - die genaue Aussage, Körper und Formate;
   - die Quelle mit DOI oder arXiv-Nummer;
   - die Beweisidee in zwei bis drei Sätzen.

   Zu erfassen: der Fall eines kleinen Summanden (etwa JaJa–Takche, ein Faktor der Dimension höchstens zwei; nach Erinnerung des Begleitchats, bitte prüfen), Matrixbüschel, Multiplikationstensoren, Shitovs Gegenbeispiel (Körper, Größe, Mechanismus), Grenzrang und Ränge über endlichen Körpern.
2. **Bezug zu (LR).** Gibt es Ergebnisse zu Zerlegungen der Eins (oder eines Projektors) in Rang-eins-Terme mit Faktoren in vorgegebenen Teilräumen, mit Additivität über direkte Summen? Stichworte dazu: biorthogonale Systeme, Rahmen mit Trägerbedingungen, „matrix completion“ mit Rangsumme, Sätze vom Typ Kronecker–Weierstraß für Büschel auf Summen. Welche bekannte Aussage käme (LR) am nächsten, und was fehlte ihr?

**Abbruchregel:** Findest du zu Teilfrage 2 nichts Belastbares, sag das klar und höre auf; erfinde keine Quelle. Nenne nur Arbeiten, die du über die Suche tatsächlich gefunden hast. Markiere jede Angabe, die du nicht an der Quelle selbst gesehen hast.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`
- `erkundung/steigung-fuenf/chatgpt-rahmen-lokalisierung.md` §2 und §4

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **übernommen (Quelle)**, **hergeleitet (Prosa)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nur in Zitaten aus der Literatur.
- Am Anfang ein Urteil in drei Sätzen.
- Am Ende eine Quellenliste mit DOI oder arXiv-Nummer. Keine Volltexte und keine längeren Zitate; urheberrechtlich geschützte PDFs kommen nicht ins Repo.
- Höchstens etwa sechs Seiten.
