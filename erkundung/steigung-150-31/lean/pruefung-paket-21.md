Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket 21 (Pull Request 716)

Bericht `paket-21/bericht-21.md` von Claude Code (Opus 5.5), Auftrag `auftrag-lean-paket-21-konstante-eingaben.md`. Gelesen auf dem Zweig `claude/zen-thompson-ltlgft`: Abweichungen, G₀, Aufwand, Offenes. Lean nicht gebaut; in `SlopeConstantInputs.lean` kein `sorry`, kein `axiom`.

## Ergebnis

**übernommen (Quelle)** —
1. **Probe bestanden:** Ziel 2 schloss im ersten Block. `mem_E0V_iff`: q_z ξ ∈ E₀ genau dann, wenn ξ das konstante System `LiftSys` löst. Das gilt über jedem Körper, die Vorzeichen bleiben stehen. Kein G₀, kein Tensorprodukt, keine Zählung über k.
2. **Ziele 3 und 4:** `sharp_mem_D0` (f^♯ ∈ 𝒟₀ bei 2 = 0), `w_formula` und `w_mem_Q0V` (w(f) ∈ 𝒬₀), `nabla_w` (w(f)^[1] + b₀·w(f) = w(f^♯) an jeder Stelle).
3. **Abweichungen:** (8) über `second_hasse_relation` statt über (6); 𝒟₀ = `DEprime` ∩ E₀³ statt 𝒟 ∩ E₀³ (gleiche Elemente); fünf private Hilfssätze aus `SlopeHasse.lean` kopiert.
4. **Bau:** lokal; die Datei importiert `DEprime` aus Paket 20.

## Einordnung

**hergeleitet (Prosa)** — Der größte Posten der Kette ist erledigt. Den offenen Punkt des Berichts, ob RET §2.3 bis §6 G₀ als Raum über k braucht, beantwortet die Stellenprüfung in `char2-allgemein/chatgpt-gegenlesung-bauplan.md` §1.2: nein, für die Abschnitte bis RET §3.3. Für Paket C fehlt als Rechnung nur noch (9); die Vorlage ist (B3) bis (B5) dort.

**hergeleitet (Prosa)** — Die kopierten privaten Hilfssätze aus den Paketen 20 und 21 sollten bei der Portierung zusammengelegt werden. Das entscheidet der Portierungsauftrag.

**offen** — Die Sätze sind ungeprüft. Den lokalen Bau hat der Begleitchat nicht nachvollzogen.
