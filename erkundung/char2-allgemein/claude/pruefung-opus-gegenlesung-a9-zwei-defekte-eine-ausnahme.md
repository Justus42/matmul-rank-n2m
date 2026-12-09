Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-zwei-defekte-eine-ausnahme.md` (Pull Request 836)

Gegenlesung von `chatgpt-a9-zwei-defekte-eine-ausnahme.md` durch Opus 5.5 in Claude Code zum Auftrag `auftrag-opus-gegenlesung-a9-zwei-defekte-eine-ausnahme.md`. SHA-256 beginnt mit `96f03e8bf5235210`. Gelesen: Zusammenfassung im Chat. Das Skript `za_check.py` aus dem Anhang hat der Chat neu ausgeführt (`python3 -I`, Startwert 20261209); die Rohausgabe stimmt zeilengleich.

## Ergebnis

**übernommen (Quelle)** —
1. **Kein Schlussfehler; der Ausschluss trägt** unter den übernommenen Eingängen. Kern ist §1.3: Die Ausnahmegerade kostet acht, die Projektion V∞ → X_E ist ein Isomorphismus, daher K₄ plus Blattkante.
2. **Ergänzungen:** in §1.4 zwei fehlende Sätze (Doppelpunkt auf H nie auf E; Φ_H(β) ∈ V∞ über die π₀-Identität aus Opus §5 der früheren Gegenlesung); E markiert keinen Block auf H; jede defekte Gerade hat höchstens zwei Blöcke; in §1.5 enthält jede Paarung genau eine Kante an A; in §1.7 hat das Urbild von v keinen Anteil auf H.
3. Form der Paarzeilen λ(a, b) ⊗ ν nur aus ChatGPTs Text übernommen.
4. §2 im Wesentlichen richtig; für r ≤ 6 nicht belegt: Unabhängigkeit von k und den w_L (LR10 nur für r = 7 gesehen) und der Λ-Paarzeilen.
5. Rechenblock über GF(4), GF(8), GF(16): ZA2, ZA5, ZA6, ZA9, ZA10 und Hilfssatz ohne Abweichung; Gegenprobe mit Vorwärts- statt inverser Multiplikation scheitert erwartungsgemäß.

## Einordnung

**hergeleitet (Prosa)** —
- Damit sind bei ρ = 3 alle drei Tripel mit r = 7 ausgeschlossen: (7,1,2) über SZ5 bis SZ8, (7,3,0) über SZD und GS, (7,2,1) hier. Bei A₉ bleiben die zwanzig Tripel mit r ≤ 6.
- Zu Punkt 4: LR10 gibt r ≤ 7 und R ∩ F^Λ = 0 für jedes r; daraus folgt die Unabhängigkeit der Λ-Paarzeilen und damit der w_L modulo Fk allgemein. Das sollte die nächste Arbeit an r ≤ 6 ausdrücklich so herleiten statt nur zu übernehmen.

**offen** — die Familie r ≤ 6.
