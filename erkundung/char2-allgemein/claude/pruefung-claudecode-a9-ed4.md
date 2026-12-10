Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-a9-ed4.md` (PR #889)

Claude Code (Sonnet, Aufwand mittel) zum Auftrag `auftrag-claudecode-a9-ed4.md`. Nach dem Bericht in der Sitzung; nicht nachgerechnet.

**übernommen (Quelle)** —
- Schritte 1–3 sind umgesetzt; keine Lage aus Schritt 4 erzeugt.
- **Zählung, nicht gemessen:** Jede H kostet neun Bedingungen bei zwei Parametern, also Lagendimension 21 − 7m. Bei m = 4 sind das −7, mit Schritt 5 zusammen −28.
- **Auffälligkeit:** Schon für **eine** H, erwartete Dimension 14, gab es in rund 3,5·10⁷ Kandidaten über GF(2⁴) bis GF(2⁸) keinen Treffer. Wo die Blattbedingungen erfüllbar schienen, verschwand stets der u-Anteil am Zweierblock X.
- Abdeckung: nur die Karte n₀ = 1 und ein Teil der Blockfälle.

**hergeleitet (Prosa)** —
- Die Auffälligkeit ist entweder ein Modellfehler oder eine echte Identität. Wäre sie echt, schlösse sie die Minimallage schon mit einer einzigen Defektgeraden aus, ohne EP5.
- Die Zählung −28 ist nur ein Hinweis, solange die Unabhängigkeit nicht gemessen ist.
- Nächster Schritt: Beweisfrage an ChatGPT, ob die Identität gilt (Auftrag `auftrag-chatgpt-a9-eine-h-minimal.md`). Eine weitere Rechnung erst, wenn das nicht trägt.

**offen** — die Identität; EP5.
