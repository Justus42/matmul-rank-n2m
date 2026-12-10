Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-lean-bruecke.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: der Bericht ganz; zum Abgleich `notiz-a9-uomega-kleiner-sieben.md`. Lean-Satzköpfe nicht nachgeschlagen, kein Lean-Lauf.

## Was der Bericht liefert

**übernommen (Quelle)** —
- **Wörterbuch** Lean ↔ Prosa für alle Rahmenobjekte. Die meisten Prosaobjekte haben kein eigenes Lean-Gegenstück. Sie entstehen durch Dualisierung: 𝒱* ≅ K′ über die Auswertung an den z-Zeilen. Die Namensfallen (ρ, D, V, V0, M, B) sind aufgelöst.
- **Herleitung des Rahmens** aus Lean-Satzköpfen (§2.1–§2.4): Profil, |Ω| = 10, U = 0, Z = F^Ω, Fehler null, eine rein diagonale quadratische Relation, 𝒱 = ker tr (dim 17), Y-Blöcke X_P = P² ⊗ G_P, T und N blocktreu, Begleitmatrix diagonalisierbar.
- **Kubische Unisolvenz hergeleitet, nicht angenommen** (§2.2 (iii)–(iv)): Die drei f_i bilden eine Basis (Argument über eine Körpererweiterung mit Quadratwurzeln, Rangerhaltung). Die zehn Θ-Spalten sind dann sämtliche kubischen Monome in n; Θ ist bijektiv, also sind alle λ_ω ≠ 0 und die zehn Normalen kubisch unisolvent.
- **Herkunft der Defektgleichung** (§2.5): B A_n z_L = 0 für jede Ω-Stelle, weil n_L(a) = n_L(b) = 0. Das ist eine lineare Identität. Sie gilt für jedes u_Ω und braucht weder K52 noch eine Defektannahme. Die skalare Form A_n z_H = s_H k ist erst die Spezialisierung bei dim D = 1. Dazu D ⊆ ker π₀ mit dim ker π₀ = 8, also u_Ω ≤ 8 − dim D (DQ (C5)).

## Was ich nachgerechnet habe

**hergeleitet (Prosa)** —
- §2.2 (iii): Aus λ_ω (e·n_ω)² = 0 folgt (e·n_ω) f_j(ω) = 0 auch bei λ_ω = 0, weil dann f_j(ω) = 0. Der Koeffiziententensor e ⊗ c_j ist nicht null. Der Schritt trägt.
- §2.5, Normierung P₀ = 1: Die Wahl braucht P₀ ≠ 0 an allen Blockpunkten, also einen generischen Koordinatenwechsel. In Charakteristik 2 bleibt die Diagonalform Σ a_i² f_i = 0 dabei erhalten, weil Quadrieren linear ist. Ohne Normierung reicht A_i = Σ (P_i/P₀) pr_P. Kein Einwand.

## Offene Punkte

**offen** —
1. **Hypothesen von `split_operators`** (§2.4): nur behauptet, nicht mit dem Satzkopf abgeglichen. Ebenso die Θ-Auswertung `K327Defs:184`, die §2.2 (iii) trägt.
2. **u_Ω ≤ 6.** Der Bericht findet in seiner Lesebasis keinen Ausschluss. Laut `notiz-a9-uomega-kleiner-sieben.md` gibt es einen Weg: das Spektralbudget Σδ_β = 2m − u_Ω mit m_β ≥ 3δ_β ergibt 3u_Ω − 20 ≥ 0, also u_Ω ≥ 7. Für A₉ steht davon aber nur Fables einzeiliger Übertrag aus A₁₀ (dort 2 ≠ 0). Seit der Brücke liegt der ganze Rahmen dafür ausgeschrieben vor (Blöcke, T, N, Begleitmatrix, B, D ⊆ ker π₀). Damit lässt sich der Übertrag jetzt direkt ausschreiben. Er ist der nächste Auftrag.
3. **ν_L, h_L(x), dim D⁺ = 3, Träger K:** noch ohne Abgleich mit der späteren Prosa.
4. Der Bericht vermerkt, dass ihm früherer Gesprächskontext eingeblendet war. Die Herleitung stützt er nach eigener Angabe nur auf die Lesebasis.

## Einordnung

**hergeleitet (Prosa)** — Damit verlagert sich das schwächste Glied der Kette. Unsicher ist nicht mehr der Rahmen, sondern die Verzweigung nach u_Ω: u_Ω = 8 ist durch DQ ausgeschlossen, u_Ω ≤ 6 fehlt noch. Erst danach ist der Zweig u_Ω = 7 mit dim D = 1 der einzige. Gegenlesung durch eine andere Modellfamilie empfohlen, vor allem für §2.2 (iii)–(iv), §2.4 und §2.5.
