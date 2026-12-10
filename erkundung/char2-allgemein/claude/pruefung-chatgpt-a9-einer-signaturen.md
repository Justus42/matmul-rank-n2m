Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-einer-signaturen.md`

ChatGPT zum Auftrag `auftrag-chatgpt-a9-einer-signaturen.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `f534aef1ded4c87c`), Lesestand `892ca12`. Gelesen ganz. Keine Rechnung.

## Ergebnis

**übernommen (Quelle)** —
1. **ES1:** KK3 gilt auch mit einem eigenen Punkt. Nach TC4 ist M_P(β) = 0 außer an P_β. Damit wäre K₂(β) auf einem einzigen Block getragen und als Fernvektor null, also ist γ_H ≠ β. Ein Zentrum mit nichtkonstanten Zielen erzwingt γ_H ∈ r_X.
2. **β = u:** Beide Zentren haben nichtkonstante Ziele, sonst gäbe es einen zweiten häufigen Wert. Damit ist γ_H = u = β, Widerspruch.
3. **ES2, u-Kernsperre:** Neu gegenüber KK. Aus M_Y(u)k_Y = 0 am anderen Außenende eines Slots mit Komplement u folgt, dass der k_Y-Koeffizient in dieser Richtung null ist. Das gilt für k selbst, nicht nur für die Relationskoeffizienten.
4. **ES3, β = w:** Am A-Stern bleiben nach der u-Sperre höchstens zwei Koordinaten. Das widerspricht der A-Injektivität aus KK2.
5. **ES4, ES5, β = v:**
   - Die Kontraktion von π₀K₂(v) mit A^[2] legt k_B auf die AB-Richtung. Die abweichende B-Kante mit Komplement u fällt dabei über ES2 weg; das ersetzt die Vollkollision aus KR4.
   - Der Rest mit Komplement w schließt über die Restklasse κ (κ_P ≠ 0 bzw. κ_Q ≠ 0) und KK2.
6. **ES6, (4) mit β = v:** Die Doppelbelegung am P_v wird über pr_E zurückgehoben, K₂(v) = θ w_{L_B}. Komplement u fällt mit ES2, Komplement w mit KK1.

## Einordnung

**hergeleitet (Prosa)** —
- Damit wären in K₂ (3+2), K₃ (2+1+0) und K₄−e mit Blatt an A alle Häufigkeitstypen erfasst: Vollkollisionen, D₈ (KK) und die Einer-Signaturen (ES). Mindestens drei häufige Werte verwirft TK3. Die drei Formen wären geschlossen, konditional auf die Eingänge.
- KK ist inzwischen von Opus gegengelesen (PR #866 für BM, PR #869 für KK); ES baut auf KK auf, ohne die Gegenlesung zu kennen.
- Vom Chat nachgelesen (nur Plausibilität, keine Gegenlesung): ES1 und ES2. ES2 folgt direkt aus K₂(u) ∈ X_E, also M_Y(u)k_Y = 0 außerhalb E. Die Wurzeln des EI-Polynoms in Richtung L sind von u verschieden. Das Muster ist sauber.
- Prüfstellen für die Gegenlesung:
  - die Kontraktion in ES4: Sind wirklich alle Außenanteile von K₂(v) außer B und P_v durch A^[2] annihiliert oder null, auch an gemischten Grad-2-Blöcken und an Blöcken von K ohne Λ-Markierung?
  - die Zählung zu β = u (beide Zentren nichtkonstant);
  - die Fallteilung in ES5.
- **Nebenpunkt:** KK §0 setzt ausdrücklich nichts über die Skalarität von C und D voraus. Falls das trägt, wäre der bisher getrennt geführte offene Punkt „nichtskalares C“ in K₃ (2+1+0) schon mit erfasst. Die Gegenlesung soll das bestätigen oder verneinen.
- ES2 braucht E nur zur Gewinnung des gemeinsamen Werts u. Für (6,4,0) fehlt genau diese Auswertung, wie ChatGPT selbst schreibt.

**offen** — Gegenlesung von ES1–ES6 durch Opus (Auftrag `auftrag-opus-gegenlesung-a9-einer-signaturen.md`). In (6,3,1) offen: K₃ mit drei Blättern (1+1+1), dazu nichtskalares C, falls die Gegenlesung es nicht bestätigt. Ferner (6,4,0) und die übrigen Tripel mit r ≤ 6.
