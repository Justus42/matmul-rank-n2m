Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-globaler-starrheitssatz.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: der Bericht ganz (ChatGPT, eigener Forschungsangriff ohne Auftrag, Stand `3488bd5`). §§1–3 habe ich Schritt für Schritt nachvollzogen, §4 nur gelesen. Kein Rechnerlauf.

## Was der Bericht behauptet

**übernommen (Quelle)** — Im Rahmen u_Ω = 7, D = Fk führt eine globale Rangrechnung zu einem singulären Block von T (G1, G2). Er liegt in K und auf genau zwei nichtdefekten Ausnahmegeraden (G3–G6). Dann gilt e = 2, ρ = 3 und rk T = 16 (G7). Diesen Doppel-Ausnahme-Fall schließt eine verkürzte Fassung von DA1–DA6, ohne DA3, mit einem Bézout-Schluss (§4). Ergebnis: ein **konditionaler Ausschluss des ganzen u_Ω = 7-Rahmens**. Die dreizehn offenen Tripel, die Gruppen A, B, C und die ρ ≤ 2-Kette würden damit entfallen.

## Was ich nachgerechnet habe

**hergeleitet (Prosa)** —
- **G1:** In Charakteristik 2 ist l_L = λ_L(a⊗b + b⊗a)⊗ν_L. Das hat keine Diagonale; die Einträge außerhalb der Diagonale sind λ_L n_{L,k} n_{L,m}², neun verschiedene Kubikmonome (alle außer n₀n₁n₂). Mit der Unisolvenz spannen die zehn l_L den neundimensionalen Raum 𝒜. Trägt.
- **G2:** E/V hat Dimension 27 − 17 = 10. Koordinaten sind die neun antisymmetrischen Differenzen und die Spur. [b_L⊗q_L] hat die Koordinaten λ_L mal alle zehn Kubikmonome; der Spuranteil ist Σ a_i b_i n_i² = n₀n₁n₂, die Identität habe ich früher per Programm bestätigt. Also bilden diese Klassen eine Basis. dim((A⊗Q) ∩ V) = 3 dim Q − 10 ≥ 9 erzwingt dim Q = 7. Die z_L sind über I_A ⊗ J unabhängig, also hat T auf dem zehndimensionalen Raum Z mit Bild 𝒜 einen Kern. Trägt.
- **G3, Einerblöcke:** Bei T_P = 0 ist das charakteristische Polynom x² + N_P, mit doppelter Wurzel; die Begleitmatrix ist nicht skalar, also nicht diagonalisierbar. Trägt. **Zweierblöcke:** Eine gemeinsame invariante Gerade macht T_P dreieckig mit nichtnulligen Diagonaleinträgen (Einschränkung und Quotient bleiben diagonalisierbar). Trägt. Der Teil zu regulären Geraden stützt sich auf DQ; nur gelesen.
- **G4:** d mit dT = 0 annulliert 𝒜, also d(u) = Σ c_ij u_ii,j. In Charakteristik 2 ist d(z_L) = λ_L(a_Lᵀ C n_L)². Liegt P nicht in K, muss C n_L ∈ F n_L für mindestens sechs Normalen gelten. Eine nichtskalare 3×3-Matrix trägt höchstens fünf, eine skalare C macht d zur Spur, die auf V verschwindet. Trägt.
- **G5:** Der Kern der kubischen Auswertung ist genau {g R₀}, Dimension 30 − 27. Aus ℓF₂ = gR₀ folgt ℓ | g, weil ℓ nicht alle X_i² teilt. Trägt.
- **G6:** Läge P auf höchstens einer Ausnahmegeraden, läge der Träger von f(z_s) auf der Geraden durch P und [a_E]; G5 gibt den Widerspruch. Drei Ausnahmen brauchen mindestens 3·8 − 3·2 = 18 > 17 Blockdimensionen. Trägt.
- **G7:** C_i hat Dimension 1 + dim(𝒜 ∩ X_{E_i}) = 4. Die Deformation (a + tb)⊗(q + tp) = (I + tT + t²N)z gilt in Charakteristik 2. Kontraktion mit n_i gibt D_i C_i ⊆ R; aus den Dimensionen folgt Gleichheit. Also hat jede Paarrelation die Koordinaten E₁ und E₂ gleich null, der Kernvektor c ebenso, und z(c) ist proportional zu k_P. Trägt nach meinem Lesen.

## Einordnung

**hergeleitet (Prosa)** — §§1–3 halte ich nach eigener Rechnung für tragfähig. Der Kerngedanke ist elementar: In Charakteristik 2 hat der gemischte symmetrische Tensor keine Diagonale. Damit hängt l_L nur von n_L ab, und die Spur von b⊗q ist das fehlende Monom n₀n₁n₂. Denselben Gedanken hat Fable unabhängig in `fable-a9-strategie.md` (Ansatz 1, τ(n)) als ungenutzte Struktur benannt.

**offen** —
- §4 (Doppel-Ausnahme, Geometrie der drei äußeren Blöcke, (G8), Fallunterscheidung, Bézout mit Vielfachheiten an den Achsenpunkten) habe ich nicht nachgerechnet. Er ist der längste und fehleranfälligste Teil.
- Alles steht unter dem Rahmen der Brücke, dem Spektralbudget und dem Markierungsausschluss (DQ §2) sowie unter DQ (C8)–(C10) für die Dichotomie regulär/Ausnahme.
- Nötig sind zwei unabhängige Gegenlesungen durch Nicht-OpenAI-Modelle: §§1–3 mit Schwerpunkt G2, G4, G7; dann §4 getrennt.

## Nachtrag: Gegenlesungen durch Neon und Fable

**übernommen (Quelle)** —
- `neon-gegenlesung-a9-starrheitssatz.md` (Gemini 4 Neon): G2 und G4 tragen, beide ausführlich ausgeschrieben.
- `fable-gegenlesung-a9-starrheitssatz.md` (Claude Fable, Batch `claude:msgbatch_01Hx6RrpfeetnekS1tUZsZoJ`, rund 0,92 US-$): In §4 ist keine Lücke. Jeder Schritt trägt, an sechs Stellen mit kleinen Ergänzungen der Ausschrift: Spann der Markierungen in 4.1c, E_i nicht die Ferngerade in 4.1e, Fall „H durch Q“ und Körpererweiterung in 4.1g, „Koordinatenpunkte“ statt „Achsen“ in 4.2b, direkte Ausschrift der Vielfachheit ≥ 2 in 4.2d. DA3 ist entbehrlich, auch ohne G3 (über die direkte Summe der g_i). §4 braucht aus §§1–3 nur e = 2 (G6) und ρ = 3 (G7, nur in 4.1e).

**hergeleitet (Prosa)** — Stand je Schritt:

| Schritt | nachgerechnet im Begleitchat (Claude) | unabhängig gegengelesen |
|---|---|---|
| G1, G2 | ja | Neon (G2) |
| G3 | Einer- und Zweierblöcke ja; Teil zu regulären Geraden nur gelesen | — |
| G4 | ja | Neon |
| G5, G6 | ja | — |
| G7 | ja | — |
| §4 | nein | Fable |

**offen** — Für eine Gegenlesung außerhalb der Claude-Familie fehlen noch G3 (besonders der Teil zu regulären Geraden mit DQ (C8)–(C10)), G5, G6 und G7. Fable und der Begleitchat sind beide Claude-Modelle; nach den Regeln liest danach ein Nicht-Claude-Modell. Alles bleibt konditional auf Brücke, Spektralbudget und DQ §2 (D ≠ 0).

## Nachtrag zwei: Neon zu G3, G5, G6, G7

**übernommen (Quelle)** — `neon-gegenlesung-a9-starrheitssatz-teil2.md` (Gemini 4 Neon, zwei getrennte Chats): G3 (Einer- und Zweierblöcke), G5, G6 und G7 tragen, jeweils ausgeschrieben. Zu G7 bestätigt Neon dim C_i = 4 über X_{E_i} = V_{E_i} und 𝒜 ∩ X_{E_i} = F(a⊗b + b⊗a) ⊗ B₀, die Gleichheit D_i C_i = R über F(t) und das Verschwinden an E₁ und E₂.

**hergeleitet (Prosa)** — Damit ist jeder Schritt G1–G7 und §4 mindestens einmal außerhalb der Claude-Familie gegengelesen (G1 über G2 mit, §4 nur durch Fable), dazu G1–G7 im Begleitchat nachgerechnet. Nicht eigens gegengelesen ist der Teil von G3 zu regulären Geraden („ein singulärer Block liegt auf keinem Λ“). Er stützt sich auf DQ (C9)/(C10); denselben Spann der Markierungen hat Fable in 4.1c geprüft.

**offen** —
- Alles bleibt konditional auf die Eingänge: Rahmen der Brücke (Lean-belegt bis auf zwei gegengelesene Prosaschritte), Spektralbudget (Neon zu §1.1, §1.5), DQ §2 für D ≠ 0 und DQ (C8)–(C10) für die Dichotomie Λ/E. DQ wurde laut Lagebild von Claude Code gegengelesen (PR #544); eine Lesung außerhalb der Claude-Familie für DQ §2 und (C8)–(C10) ist nicht verzeichnet.
- Keine Prüfung nach Abschnitt 5, kein Lean.
