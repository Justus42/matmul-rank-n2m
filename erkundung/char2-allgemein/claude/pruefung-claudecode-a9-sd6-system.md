Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-a9-sd6-system.md` (Pull Request 825)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-a9-sd6-system.md`, mit Skript `claudecode-a9-sd6-system.py`. SHA-256 des Berichts beginnt mit `ead2573a4b5f6a7e`. Gelesen: §2.2, §3, §5 und die Zusammenfassung im Chat. Das Skript hat der Chat in einem Abzug des PR-Stands mit SymPy 1.14.0 neu ausgeführt (`python3 -I -B …`, etwa 2 min); die Rohausgabe stimmt bis auf Zeitangaben und eine Leerzeile.

## Ergebnis

**übernommen (Quelle)** —
1. **Der Typ SD6 ist leer, für jede Realisierung,** nicht nur für den kleinsten Kostentyp. Reduktion (§2.2, neu, von Claude Code allein):
   - Aus SD6, SD7 und LR10: K₂(x) = (x + α₁)(x + α₂)k + θ₁(x + α₂)w_{L₁} + θ₂(x + α₁)w_{L₂} mit θ₁θ₂ ≠ 0.
   - Mindestens eine Markierung P von L₁ hat r_P(α₂) ≠ 0, weil die drei Markierungsparameter verschieden sind; P ist ein Zweierblock, den nur L₁ markiert, und k_P liegt nicht auf der Markierungsrichtung. Ebenso ein Block P′ für L₂ mit α₁, P′ ≠ P.
   - SD1 für c¹ erzwingt an beiden Blöcken d₁ = s₁·F_{H₁,P}/n₁(P); nach RE8 folgt P = P′. Widerspruch.
   - Kostentyp, Partner, SD8, H₂ und H₃ werden nicht gebraucht.
2. **Rechnung:** Gröbner-Basen über GF(2) für die Teilsysteme A bis F ergeben {1} (F mit 47 Variablen); Kofaktoren für A bis D mod 2 nachgerechnet, für E und F keine. Suche über GF(4), GF(8) ohne Lösung für B, D, E; Gegenproben ohne die entscheidende Voraussetzung haben Lösungen. Gegenprobe zu F abgebrochen.
3. Das volle System (196 Unbekannte, rund 930 Gleichungen) steht nur als Tabelle; entschieden ist das Teilsystem, die Übertragung ist Prosa.

## Einordnung

**hergeleitet (Prosa)** —
- **Trägt die Reduktion, ist (7,3,0) bei ρ = 3 ausgeschlossen** (mit SZD §1.4 und dessen Gegenlesung). Dann bleibt bei r = 7 nur (7,2,1).
- Das Argument ist kurz und nutzt nur eine Einheitsrelation. Gerade deshalb verdient es eine Gegenlesung durch ein Modell einer anderen Familie, mit Claude Codes eigenen offenen Punkten (E4 an Markierungen in K, E5 an Blöcken mit genau einer Markierung, Leitkoeffizient von p₀ über LR10). Auftrag an ChatGPT: `auftrag-chatgpt-gegenlesung-a9-sd6.md`.
- Zweifel des Begleitchats: Ob jede Markierung P von L₁ mit r_P(α₂) ≠ 0 tatsächlich ein Zweierblock sein muss, hängt an (E4) und (E5); das ist der Kern, den die Gegenlesung prüfen muss.

**offen** — Gegenlesung; (7,2,1).
