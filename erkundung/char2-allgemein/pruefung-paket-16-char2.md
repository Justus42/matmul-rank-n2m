Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu Paket 16 in Charakteristik 2 (PR #531, Auftrag `auftrag-lean-c16-char2.md`)

**übernommen (Quelle)** — Claude Code (Opus 5.5, ein Block ab 14:04 UTC) meldet `SlopeSixteenCharTwo.lean` auf dem Zweig von PR #531, letzter Commit `751ca67`:
- **Ziel 1, erreicht:** die drei offenen Ungleichungen.
  - ν + σ ≤ g + 2d steht schon in Paket 14 und braucht c_λ ≠ 0 auf Ω; ohne diese Voraussetzung gilt ν + σ ≤ g + d + q.
  - R ≤ a_U + ν und die Ungleichungen mit p brauchen keine Voraussetzung.
- **Ziel 2, teilweise:**
  - `c16_B3_branch_any` gilt in jeder Charakteristik.
  - (30), also E ∩ h₀P₂ = Quadrat-Ebene, gilt für ν = 0 (`c16_B3_square_plane`), über einen Gradientensatz für Charakteristik 2 (`quad_gradient_two`) statt über das δ_T-Budget.
  - **w = 0 bleibt offen:** Der Ausschluss braucht das δ_T-Budget und das Normalformlemma (§4.3 der Vorarbeit). Beides fehlt in Lean, und `chatgpt-c16.md` behandelt w = 0 bei B = 3 nicht.
- **Ziel 3, für ν = 0 erreicht:** `c16_R0_nu0_false` schließt w = 1, B = 3, R = 0, ν = 0 in Charakteristik 2 aus. Daraus folgt `c16_B3_branch_two`: Bei w = 1 bleiben (ν, R) = (1, 0) und (0, 1). ν = 1 (§4.2) ist offen, weil (24) nur für ν = 0 hergeleitet ist.
- **Ziel 4 (§5, R = 1) und Ziel 5 (Hauptsatz über jedem Körper) offen.** §5 braucht ein Lemma, dass die Werte der guten Richtung für fast alle Richtungen gelten (Halbstetigkeit der Ränge).
- **Prüfungen:**
  - Der Bau endet mit Exitcode 0.
  - Es gibt 24 `#print axioms`-Zeilen, alle nur mit den Standardaxiomen.
  - Die Probe über ZMod 2 belegt, dass (2 : RatFunc (ZMod 2)) = 0 gilt.
  - `lean/` ist unverändert.
- Kein Prosaschritt hat sich als falsch erwiesen.

**hergeleitet (Prosa)** — Vom Chat nachgesehen, ohne eigenen Lean-Lauf:
- `SlopeSixteenCharTwo.lean` hat 1143 Zeilen; die SHA-256 beginnt mit `8b4b2ffc` und endet mit `4eda`, wie gemeldet.
- Es gibt keine `sorry`, `admit`, `native_decide`, `axiom` oder `opaque` außerhalb von `#print axioms`, dafür 24 `#print axioms`-Zeilen.
- Die Sätze `c16_B3_branch_any`, `quad_gradient_two`, `c16_B3_square_plane`, `c16_R0_nu0_false` und `c16_B3_branch_two` stehen in der Datei, die vier letzten mit der Voraussetzung (2 : F) = 0 bzw. (2 : K) = 0.
- PR #531 ändert nur Dateien unter `paket-16/`.

**offen** — Für m = 16 in Charakteristik 2 fehlen in Lean drei Teile: w = 0 bei B = 3, ν = 1 bei R = 0 (§4.2) und R = 1 (§5). Für w = 0 liegt die Prosa nach Claude Code nur in der Vorarbeit `chatgpt-restprofile-15-16.md` (δ_T-Budget, Normalformlemma), nicht in `chatgpt-c16.md`. Dass die Charakteristik-2-Seite von m = 16 in Prosa vollständig ist, hängt also an dieser älteren Datei. Kein eigener Build, keine Gegenlesung durch ein Nicht-Claude-Modell.
