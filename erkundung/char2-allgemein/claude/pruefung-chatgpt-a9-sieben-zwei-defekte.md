Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-sieben-zwei-defekte.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-a9-sieben-zwei-defekte.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `3fff553e055fbe33`), Lesestand `09a8f54`. Gelesen ganz. Keine Rechnungen; §1.1 und SD3 hat der Chat in den Dimensionen nachvollzogen, §1.3 und §1.4 nur überflogen.

## Ergebnis

**übernommen (Quelle)** —
1. **Teilfrage 1 ((7,3,0)) schließt nicht ganz, reduziert aber stark.** Auf jeder defekten Geraden H liegen sieben übertragene Richtungen u_{H,L} (tatsächliche Blockrichtungen für die d_H markierenden Λ-Geraden, sonst A_{n_H}^{−1} w_L) in W_H; der Schnitt mit U_H ist zweidimensional und isomorph zu J = D⁺ ∩ ⟨w_L⟩ (SD3). Die Quartikprojektion gibt p_H ∈ {5, 6, 7} verschiedene Schnittpunkte.
2. **Fallreduktion (§1.3, §1.4):** Zwei Geraden mit p = 7 unmöglich (duale Quadrik durch sechs Normalen und zwei Zentren gegen kubische Unisolvenz); p = 6 mit p = 7 unverträglich; drei mit p = 6 gäben fünf Geraden durch einen Punkt. Mit dem Aktivitätsfilter SD4 bleibt nur SD6: J = ⟨w_{L₁}, w_{L₂}⟩, p_{H_j} = 5 für alle j, je zwei aktive markierte Partner, d_{H_j} ≥ 2. **Jede leere defekte Gerade ist damit ausgeschlossen.**
3. **Rest (§2):** gemeinsame Parameter α₁ ≠ α₂ mit K₂(α_i) ∈ F^× w_{L_i} (SD7), keine gemeinsame Defektwurzel; jeder aktive Partner außerhalb S markiert beide α_i (SD8). Kleinster offener Kostentyp: d_{H_j} = 2 für alle j, vier Partner, zwei Doppelkonkurrenzen.
4. **Fehlender Satz:** Im Typ SD6 können die Kompensationspolynome aus SD1 auf K nicht gleichzeitig realisiert werden. Ein endliches symbolisches System für ein festes Blockmuster ist beschrieben, nicht gerechnet.
5. Teilfrage 2 ((7,2,1)) nicht begonnen.

## Einordnung

**hergeleitet (Prosa)** —
- **Echter Fortschritt** gegenüber RE11: Der Fall ist von „dim R ≤ 2“ auf einen konkreten Inzidenztyp mit zwei festen Fernvektoren in D⁺ eingeengt. Der Hebel ist derselbe wie bei LR (Übertrag auf die defekte Gerade), jetzt an drei Geraden zugleich.
- **Dichteste Stellen für die Gegenlesung:** die Surjektivität in §1.1 (Projektion von V∞ auf X_H hat Rang d_H), SD3 mit der Unterscheidung der Koordinatenfunktionale, die duale Quadrik in §1.3, SD4 an gemeinsamen Schnittblöcken, die Fallreduktion §1.4, SD7 und SD8. Auftrag an Opus: `auftrag-opus-gegenlesung-a9-sieben-zwei-defekte.md`.
- Das endliche System aus §2 ist ein Kandidat für Claude Code, aber erst nach der Gegenlesung.

**offen** — Gegenlesung; der fehlende Satz zu SD6; (7,2,1).
