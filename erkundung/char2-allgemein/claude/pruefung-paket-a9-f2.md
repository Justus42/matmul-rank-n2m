Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket F′ (`erkundung/steigung-150-31/lean/paket-a9-f2/`, PR #943)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code und der Stand der Actions. Den Lean-Code habe ich nicht gelesen.

**übernommen (Quelle)** — Neue Datei `RigidQuotF2.lean` (498 Zeilen) mit 29 Sätzen, ohne `sorry`, mit höchstens den drei Standardaxiomen.

- **G2a, `quot_basis` bzw. `quotBasis`:** Die zehn Klassen [b_L ⊗ q_L] bilden eine Basis von E/V und stimmen mit [a_L ⊗ p_L] überein. Der Beweis geht direkt über die Kubikkoordinaten, mit Unisolvenz und λ ≠ 0 aus Paket C.
- **Q2, `finrank_Ssl`, `pair_rank_ge_seven`:** dim S_sl + 20 = 3u, also u ≥ 7.
- **Folgerungen:** dim D ≤ 1, und `defect_eq_one`: Aus D ≠ ⊥ folgen dim D = 1 und u = 7.

Laut Bericht gehen Nr. 13–16 der Wegdatei nicht ein. G2a braucht nur Nr. 1–8.

**hergeleitet (Prosa)** — Beide Actions-Läufe des PR sind grün. Damit ist die Kürzung aus `chatgpt-a9-q2-abhaengigkeit.md` in Lean umgesetzt: Spektralschnitt und Brent-Budget, also Nr. 13–14 und das alte Paket F mit 280–460 geschätzten Zeilen, entfallen. Für u = 7 fehlt nur noch D ≠ ⊥, also Nr. 15 in Paket G.
