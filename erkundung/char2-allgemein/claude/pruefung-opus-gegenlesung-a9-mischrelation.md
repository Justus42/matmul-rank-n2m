Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-mischrelation.md` (Pull Request 783)

Gegenlesung von Opus in Claude Code zum Auftrag `auftrag-opus-gegenlesung-a9-mischrelation.md`, Gegenstand `chatgpt-a9-mischrelation.md` (MR). Datei auf dem Zweig `claude/gegenlesung-mischrelation-axw4kh` bei `44cc2f4`, SHA-256 beginnt mit `8345ee124aaf1bbf`. Gelesen: Zusammenfassung im Chat, Übersicht, §2 und der offene Punkt. Der Rechenblock im Anhang ist vom Chat neu ausgeführt (`python3 -I -B`, nur Standardbibliothek); die Ausgabe ist zeichengleich mit der Rohausgabe im Bericht.

## Ergebnis

**übernommen (Quelle)** —
1. **Alle sechs Kontrollpunkte tragen** im übernommenen Rahmen. Bei ρ ≤ 2 ist dim R = 3 mit den Blockdaten unverträglich, für jedes r ≤ 7, ohne Profilarbeit. Kein Schlussfehler.
2. **Korrekturen und Ergänzungen:**
   - §2: Bei der Deckung einer Ausnahmegeraden decken die Λ-Geraden höchstens zwei Punkte, nicht vier. Der Widerspruch wird damit stärker.
   - (MR1): (MR3) braucht die Polynomform, weil bei x = α beide Seiten verschwinden.
   - (MR2): Drei Lesarten sind ausdrücklich zu nennen. (a) V ist innere direkte Summe, h_E(α) also die Summe seiner Blockkomponenten. (b) P ist auf E markiert genau dann, wenn ν_E ∈ G_P. (c) m_E ≤ 2. Das Bild modulo Fν_E ist genau eindimensional, außer beim markierten Einerblock.
   - (MR6): Nach FP9 sind bei jedem r ≤ 7 alle w_L unabhängig; die Schranke „bis sechs“ ist nicht nötig.
   - (MR5) gilt schärfer: R₊ ∩ ker_P = 0 für jede Gruppe.
3. **Reichweite (Punkt 6):** §3 deckt r = 7 schon selbst. Bei u ≥ 8 gilt allgemein dim R ≤ |Ω₋ ∖ Λ| ≤ e ≤ 2. §2 ist ein zweiter, unabhängiger Weg. Bei a = 1, u = 8 kann eine Λ-Gerade α markieren; die übrigen Restvektoren bleiben unabhängig.
4. **Offen gelassen:** Die Lesarten (a) und (b) gegen DQ §1 und §2, die außerhalb der Leseliste lagen.
5. **Nicht erneut kontrolliert:** FL, EI, FE, die DQ-Tabelle, DQ §4.1, §4.2, §5.2 und FP9 mit FP13 bis FP18.

## Einordnung

**hergeleitet (Prosa)** —
- **Der offene Punkt ist durch Nachlesen erledigt.** DQ §2 (Zeile 94 auf `main`) definiert: „Ein Punkt P ∈ L heißt für L markiert, wenn P² ⊗ n^{[2]} ∈ X_P.“ Wegen ν_L = n_L^{[2]} ist das genau Lesart (b). Lesart (a) ist die Grundannahme des SC/FE-Rahmens, in dem V = ⊕ X_P als innere Summe eingeführt wird. Keine der beiden Lesarten verlangt einen neuen Satz.
- **Damit ist bei A₉ (u_Ω = 7, dim D = 1) der Zweig ρ ≤ 2 profilunabhängig ausgeschlossen,** unter den übernommenen Eingängen. Den Beweis hat ChatGPT geführt, gegengelesen hat ihn Opus, also ein zweites Modell aus einer anderen Familie. Es bleibt ρ = 3.
- **Die Last liegt jetzt auf der Kette der Eingänge:** SC/FE, (FL) und (EI) von Fable (von ChatGPT gegengelesen), DQ (in Teilen von Claude Code gegengelesen), FP9 (von Opus gegengelesen). Bevor das in einen Protokolltext oder Lean geht, braucht es eine Wegdatei, die diese Kette vollständig aufzählt.
- **Für ρ = 3 überträgt sich der Kern nicht direkt.** MR1 und alles danach brauchen eine gemeinsame Defektwurzel α mit K₂(α) = 0. Bei ρ = 3 gibt es keine (DQ §3.1). Die Graphenschritte aus FP und der Büscheltest sind dagegen ρ-frei.

**offen** — ρ = 3; eine vollständige Liste der Eingänge für den Zweig ρ ≤ 2.
