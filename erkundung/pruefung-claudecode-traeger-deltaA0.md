Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Claude Code zu den Trägertabellen bei Δ_A = 0

Gegenstand: `claudecode-traeger-deltaA0.md` mit Skript `claudecode-traeger-deltaA0.py` (Claude Code, Auftrag `auftrag-claudecode-traeger-deltaA0.md`, Pull Request #677, SHA-256 des Berichts beginnt mit `80261e1019ec9413`). Der Nachtrag im Auftrag zum Zusammenlegen kam nach dem Start der Sitzung und ist nicht bearbeitet.

**übernommen (Quelle)** — Ergebnis von Claude Code:
- **Daten:** 29 exakte Verfahren, darunter 24 mit Δ_A = 0, davon 16 mit r = 5m. Alle 16 stammen von HK5 bis HK8 und s422e ab, unabhängige Familien fehlen. Dazu 5 Gegenproben mit Δ_A > 0.
- **Drei Vermutungen,** jede gilt an allen Daten:
  - (V1) Aus Δ_A = 0 folgt Δ_B = 0. Gleichwertig: Jeder Y-Summand hat rk β_t = 1.
  - (V2) Bei Δ_A = 0 und r = 5m liegen die 4m Y-Summanden paarweise auf 2m Eingabelinien, je Paar mit demselben Bildpunkt.
  - (V3) Bei Δ_A = 0, r = 5m und 5 ≤ m ≤ 8 gilt M_k ≤ 5k, wobei M_k nur Löschungen zählt. Gleichheit gibt es genau bei einem Block der Breite k, sonst M_k = 5k − 1. Jeder Zeuge tötet 4k Y-Summanden und k − 1 Ω-Summanden ohne Block.
- **Kreuzidentität:** (4.1) gilt in allen 24 Verfahren mit Δ_A = 0 und in keinem mit Δ_A > 0. Die Gegenprobe s422a (Δ_A = 1) erreicht M₁ = 5 ohne Block.
- **Kontrahierte Träger:** In 28 von 31 Fällen ist der Verlust auch mit kontrahierten Trägern derselbe.

**hergeleitet (Prosa)** — Vom Chat nachgesehen: Das Skript ist in Claude Science neu ausgeführt, aus einem Auszug des PR-Zweigs mit allen gelesenen Datendateien. Laufzeit 238 s, Exitcode 0. Die 2 576 Ausgabezeilen stimmen ohne die Zeitangaben zeilengleich mit dem Anhang überein.

**hergeleitet (Prosa)** — Einordnung:
- **Gegenstück zum gemeldeten Abbau 40 → 35:** (V3) passt genau zu ChatGPTs Abbau (`auftrag-chatgpt-ergaenzung-kompression.md`). Reines Löschen erreicht ohne Block 5k − 1, und der fehlende Summand ist ein Ω-Summand. ChatGPTs Zusammenlegen dreier Terme mit gemeinsamem erstem Faktor zu zwei liefert bei m = 8 genau diesen einen Summanden.
- **Schärfere Frage für den Kompressionsweg:** Bringt Zusammenlegen immer den einen fehlenden Ω-Summanden, auch bei m = 5, wo ChatGPT es nicht fand?
- **Stützbasis:** Die Vermutungen ruhen auf einer schmalen Familie, nämlich HK und deren Umformungen. Für eine Aussage über Gegenverfahren fehlen unabhängige Verfahren mit Δ_A = 0.
- **(V2) als Arbeitshypothese:** (V2) ist eine starke Strukturaussage. Ließe sie sich aus Δ_A = 0 und den Kreuzidentitäten herleiten, wäre das ein erster echter Baustein für P(c).

**offen** — Nicht nachgelesen: die Gruppentabellen im Einzelnen und die Statistik nach Tiefe. Ob jeder Maximierer die Form des gefundenen Zeugen hat, hat auch Claude Code nicht untersucht.
