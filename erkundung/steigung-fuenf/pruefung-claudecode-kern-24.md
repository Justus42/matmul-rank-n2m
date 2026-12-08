Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-kern-24.md` (Pull Request 768)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-kern-24.md`. SHA-256 beginnt mit `e1eb6a511f66d800`. Gelesen: die Zusammenfassung im Chat und einzelne Stellen des Berichts. Skripte nicht nachgerechnet.

## Ergebnis

**übernommen (Quelle)** —
1. **Konstruktion gelingt** aus jedem der dreißig Sechserkerne über F₂: alle Blockgleichungen, die 25 M_u unabhängig modulo W₀, dim X = 47, dim F = 72. Damit ist die Prämisse von Fables Hindernis (Sechserkern mit dim W₀ = 11, dim F = 17) an echten Matrizen bestätigt.
2. **Über F₂ kein Konik-Rahmen.** Der Spaltentest besteht (94), der Zeilentest scheitert (82 < 94), Filter (B) verwirft in Runde 1 alle reinen Spalten. Grund: Über F₂ gibt es nur drei y-Punkte; die Konikschnitte W_y müssten W₀ direkt zerlegen, ihre Dimensionen summieren sich aber auf 59 statt 47.
3. **Auch die Sechserkerne selbst bestehen den Zeilentest über F₂ nicht** (21 < 24).
4. **Über F₄ entscheiden die Filter nicht:** beide linearen Tests bestehen (94, 94), die (KR)-Zählung gibt 126 ≥ 94, und eine Stichprobe liefert eine in sich verträgliche Menge mit vollem Spann. Ob der Kern über F₄ einen Rahmen trägt, ist offen.
5. **Positivkontrolle** an HK4 und HK5 (über F₂, HK5 auch über F₄) besteht.
6. **Abweichungen:** HK-Verfahren aus `positivkontrollen.py` und `verfahren/3x2x5-r25-hk71.json` statt aus `zeugen.py`; Tests über F₂ und F₄ neu geschrieben, weil `span_engine.py` nur Primkörper kann.

## Einordnung

**hergeleitet (Prosa)** —
- **Das F₂-Ergebnis ist ein Kleinkörpereffekt, kein Strukturbefund.** Punkt 3 zeigt: Schon die Sechserkerne mit ℓ = m scheitern über F₂ am Zeilentest. Das passt zu Fable §1.6 (Rechtsminimalblöcke brauchen |K| ≥ ε + 1) und ChatGPTs Gegenlesung dazu. Über F₂ beweist der Test also nichts über die Kappe; er zeigt nur, dass F₂ zu wenige y-Punkte hat.
- **Die entscheidende Frage liegt jetzt über F₄:** Trägt der Kern m = 24, ℓ = 25 dort einen Konik-Rahmen? Wenn ja, ist das ein Verfahren der Länge 119 < 120 für ⟨3,2,24⟩ über F₄, also ein Gegenbeispiel zur Hopcroft–Kerr-Vermutung über diesem Körper (die geprüfte Schranke B-042 gibt dort nur ≥ 117). Wenn nein, schließt (KR) bzw. die volle Biorthogonalität die Lücke der Blockgleichungen.
- **Die Stichprobe über F₄ ist kein Hinweis in eine Richtung:** Sie kann nur zeigen, dass der Filter nicht greift.

**offen** — Existenz eines Rahmens über F₄.
