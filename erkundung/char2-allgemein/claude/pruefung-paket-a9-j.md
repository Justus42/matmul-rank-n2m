Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket J (`erkundung/steigung-150-31/lean/paket-a9-j/`, PR #956)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code und der Stand der Actions.

**übernommen (Quelle)** — Drei Dateien mit rund 800 Zeilen und 32 Sätzen, ohne `sorry`, nur Standardaxiome:

- **`RigidLineJ.lean`, Nr. 21 (`no_line_support`, G5):** S ⊓ KOn(sitesOn ℓ) = ⊥ für ℓ ≠ 0, über alle 44 Stellen. Der Teilbarkeitsschritt läuft über Auswertung auf der Geraden und die Unabhängigkeit der fᵢ.
- **`RigidCountJ.lean`:** höchstens zwei nichtdefekte Ausnahmen, mit Gewicht nach Blockdimension. Neu aufgebaut, weil `not_three_exc` aus G nur bei D = ⊥ greift.
- **`RigidMeetJ.lean`, Nr. 22 (G6):** `two_exceptions` (genau zwei Ausnahmen, genau ein singulärer Punkt) und `singular_intersection` (P liegt auf beiden Ausnahmen und ist der einzige solche Blockpunkt, ker T ≤ X P, dim ker T = 1).

Abweichungen:

- „Nichtdefekte Ausnahme“ ist neu definiert über U_L ≤ X_L und j_L > 5. Die Definition nur über dim X_L = 8 wäre falsch.
- „P = meet E₁ E₂“ steht als Inzidenzaussage, nicht als Gleichung.

G5 und G6 brauchen die Aussage über Erweiterungskörper aus G3 nicht.

**hergeleitet (Prosa)** — Beide Actions-Läufe sind grün. Fertig sind A bis J, also Nr. 1–22 ohne die entfallenen Nr. 13–14. Es fehlen K (Deformation und ρk = 3, Nr. 23–24, mit der Lücke an Nr. 24), L, M, N (Bézout) und O.
