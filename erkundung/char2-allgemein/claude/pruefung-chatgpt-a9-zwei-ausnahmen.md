Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-zwei-ausnahmen.md`

ChatGPT zum Auftrag `auftrag-chatgpt-a9-zwei-ausnahmen.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `d3426517a1c3d925`), Lesestand `b94cbb2`. Gelesen ganz. Keine Rechnung.

## Ergebnis

**übernommen (Quelle)** — Die ganze Gruppe e = 2 entfällt konditional: (5,3,2), (4,4,2), (3,5,2), (2,6,2), (1,7,2), (0,8,2).
1. **DA1:**
   - W_{E₁} ∩ W_{E₂} = Q² ⊗ (Q^[2])⊥ ist zweidimensional. Damit ist Q = E₁ ∩ E₂ ein tatsächlicher affiner Zweierblock, und außerhalb E₁ ∪ E₂ bleiben genau drei Dimensionen.
   - Die gemischte Projektion C (Koeffizient von U₁⊗U₂ + U₂⊗U₁) hat Kern W_{E₁} + W_{E₂} und ist auf der äußeren Blocksumme bijektiv.
2. **DA2:**
   - Jeder äußere Block wird von k_P aufgespannt, sonst verschwände die Kubik n(Q)·n(P)·l(n) auf allen zehn Normalen.
   - Also gibt es drei äußere Einerblöcke in K. Jede Λ braucht einen davon, daher r ≤ 3. (5,3,2) und (4,4,2) entfallen hier.
3. **DA3:** Gemeinsame Werte γ₁ ≠ γ₂ für alle H; an allen äußeren Blöcken ist M_P = (x+γ₁)(x+γ₂). Jede Λ hat genau eine Außenmarkierung.
4. **DA4:** In Koordinaten x_i mit n^[2] = Σ x_i² g_i gilt für jede H-Normale x₁²L₁ = x₂²L₂ = x₃²L₃ ≠ 0. Die Λ-Normalen sind Koordinatenachsen.
5. **DA5:** Bei kollinearen Außenpunkten liegen alle acht Ω-Normalen außer E₁, E₂ auf einer Quadrik, gegen die kubische Unisolvenz.
6. **DA6:** Sonst sind F₁ = f₁+f₂ und F₂ = f₁+f₃ zwei teilerfremde Kubiken. Die drei Achsen sind Schnittpunkte mit Multiplizität mindestens zwei. Nach Bézout bleiben höchstens drei weitere Schnittpunkte, gebraucht werden t ≥ 5.

## Einordnung

**hergeleitet (Prosa)** —
- Der stärkste Einzelschritt der letzten Tage: sechs Tripel auf einmal, ohne RE1, ohne Einheitsrelation, ohne ES2 und DB6. Die gemeinsame Bedingung ist dieselbe wie zuvor: ein k und dieselben zehn Normalen. Hier wirkt sie über eine einzige Projektion C statt über Relationskoeffizienten.
- Vom Chat nachgelesen (nur Plausibilität, keine Gegenlesung):
  - DA1: Dimensionen 8 + 8 − 2 = 14, ker C = W_{E₁} + W_{E₂} durch Dimensionsvergleich.
  - DA2: Für eine H durch den Block P greift die Alternative n(P) = 0.
  - DA4: C(z_H) einmal als λ_H a_{H,1} a_{H,2} ν_H, einmal blockweise über s_H k_{P_i}/n_H(P_i).
  - DA5: Quadrat der Quadrik.
  - DA6: Am Achsenpunkt e_j sind beide Gradienten gleich ∇L_j, die Kurven berühren sich also. Daraus folgt Multiplizität mindestens zwei.
  - Ich finde keine Lücke.
- Prüfstellen für die Gegenlesung:
  - In DA1: dim X_Q = 2 und die Lage von Q (affin), sowie Surjektivität und Kern von C.
  - In DA2: die Wahl von ℓ in beiden Fällen (dim G_P = 2 oder k_P = 0) und die Körpererweiterung.
  - In DA3: das EI-Argument für eine Λ durch Q.
  - In DA6: Teilerfremdheit, Bézout und die Fälle r < 3, in denen nicht alle Achsen Λ-Normalen sind.
- Für die Gruppe e = 1 bietet sich die Frage an, ob eine Projektion quer zu einer einzigen gesättigten Ausnahme mit einem Kubikargument wie in DA2 ebenfalls trägt.

**offen** — Gegenlesung von DA1–DA6 durch Opus (Auftrag `auftrag-opus-gegenlesung-a9-zwei-ausnahmen.md`); Gruppe e = 1 (Auftrag `auftrag-chatgpt-a9-eine-ausnahme.md`); Gruppe e = 0; VN6.
