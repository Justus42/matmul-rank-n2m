Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket K (`erkundung/steigung-150-31/lean/paket-a9-k/`, PR #961)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code, der Diff des PR, die Satzköpfe von `exists_generic`, `exception_coords`, `defect_orbit` und `rho_three`, und der Stand der Actions.

**übernommen (Quelle)** — Zwei Lean-Dateien mit zusammen rund 980 Zeilen und 52 Sätzen, dazu ein Bericht.

- **`RigidSliceK.lean`, Nr. 23:** `exception_slice`, `deformed_relations`, `exception_coords`.
- **`RigidOrbitK.lean`, Nr. 24:** `defect_orbit` mit dem Satzkopf aus dem Bauplan, und `rho_three` als Export für L: ρk = 3 für jeden Erzeuger k₀ von D, dazu die Unabhängigkeit von k₀, T k₀, N k₀ und T k₀ ≠ 0.
- **Die beiden offenen Übergänge an Nr. 24** sind als eigene Sätze ausgeschrieben, ohne Restlücke.
  - G0 auf den übrigen acht Geraden: `zSum_mem_span_kP`.
  - Injektivität von π₀ auf X P: `eq_zero_of_pi0_Xblk`, `Xblk_inf_Vinf_eq_bot`.
- Die Modulliste ist nur am Ende um den Block „Paket K“ ergänzt.

**hergeleitet (Prosa)** — Was ich selbst nachgesehen habe:

- Beide Actions-Läufe auf dem PR-Kopf `0ec3f16` sind grün: „Build lean/“ und „Build listed packages“.
- Kein `sorry`, kein `admit`, kein eigenes `axiom` in den beiden Dateien (Textsuche).
- Die wichtigste Abweichung vom Bauplan: Statt in F(t) zu rechnen, wählt der Beweis ein generisches t ∈ F (`exists_generic`).
  - Das trägt: F ist unendlich (RatFunc k), und die Ausnahmemenge ist endlich (zwei Bildmengen über die 44 Stellen).
  - `exception_coords` hat kein t im Satzkopf. Die Aussage ist damit nicht schwächer als im Bauplan.
- Eine Prüfung sollte trotzdem nachsehen, ob `Generic M t` alle Nenner erfasst, die in `deformed_relations` vorkommen.

**Stand:** Fertig sind A bis K, also Nr. 1–24 ohne die entfallenen Nr. 13–14. Es fehlen L, M, N (Bézout) und O.
