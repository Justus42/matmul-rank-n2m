Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-rang-zwei-spalten.md` (Pull Request 800)

Gegenlesung von (B2) durch Opus 5.5 in Claude Code zum Auftrag `auftrag-opus-gegenlesung-rang-zwei-spalten.md`. SHA-256 der Datei beginnt mit `cb58ed08fd46d2e7`. Gelesen: Übersicht, §2, §3, dazu die Zusammenfassung im Chat. Das Skript aus Anhang A hat der Chat mit den Rahmendateien aus `steigung-fuenf/` neu ausgeführt (`python3 -I -B … all`, etwa 27 s); die Rohausgabe B.1/B.2 stimmt zeilengleich.

## Ergebnis

**übernommen (Quelle)** —
1. **(B2-P1) trägt** in allen sechs Kontrollpunkten, ohne Rang-eins-Annahme. Zwei knappe Stellen halten: (2) braucht X = X_i ⊕ G_i; im Kern von δ_{ik} schneiden sich die Bilder genau in Y_{ik}^*.
2. **Ergänzungen:** Gruppe i enthält mindestens e_i Rang-zwei-Spalten (schärfer als (1)). Bei p = 3 ist h = 0. Die Konstante binom(p−2, 2) vor h ist für reine (F1)-Daten nicht zu verbessern (Gleichheit bei p = 4, 5, 6).
3. **b₂ hängt von der Basis ab, h nicht:** Ein Basiswechsel in einer Gruppe des HK5-Rahmens gibt ein gültiges Verfahren der Länge 25 mit b₂ = 1, h = 0. Die eigentliche Aussage ist eine über h; für ein Verfahren mit festem Unterraumrahmen gilt Δ_B ≥ 2h.
4. **Kern 24 über F₄:** Schnitt 8 nachgerechnet. p ≤ 3 unmöglich, p = 4 verlangt b₂ ≥ 16, p = 5 verlangt b₂ ≥ 6. Die „Verträglichkeit mit 119“ ist nur die Definition von Δ_B.
5. **Vorhandene Rahmen:** HK4, HK5 haben b₂ = 0, p = 3. Ein Rahmen mit h > 0 an einem Blockkern liegt nicht vor.

## Einordnung

**hergeleitet (Prosa)** —
- (B2) ist damit von einem zweiten Modell gegengelesen; die Begleitdatei §7 („Gegenlesung läuft“) ist entsprechend überholt.
- **Wichtig für die Ideensuche:** Die gesuchte Größe Φ sollte an h ansetzen, nicht an b₂ oder Δ_B, weil b₂ keine Größe des Unterraumrahmens ist. Die laufenden Aufträge an Fable, Astra und Sol sprechen von b₂; beim Lesen ihrer Antworten ist zu prüfen, ob ein Argument nur über eine Basiswahl trägt.
- Der fehlende Satz ist eine obere Schranke für h aus der Reinheit (i) oder den Blockgleichungen; reine Linearalgebra kann sie nach §2.3 nicht liefern.

**offen** — obere Schranke für h am Kern 24; ob b₂ = 2h für echte Rahmen erreichbar ist; Test von (B2-P1) an einem Blockkern mit h > 0.
