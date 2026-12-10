Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-sieben-eins-zwei.md` (A₉, u_Ω = 7, dim D = 1, ρ = 3, Charakteristik 2)

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-eins-zwei.md` (kurz SZ). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-sieben-eins-zwei.md`. Kürzel wie in SZ (Pfade relativ zu `erkundung/char2-allgemein/`): DQ = `chatgpt-a9-uomega7-defektgerade.md`, OL = `claude/opus-gegenlesung-a9-lambda-rho3.md`, RE = `claude/chatgpt-a9-rho3-ersatz.md` (nicht gelesen, nur über SZ benutzt).

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. SZ5: Kosten acht, j₀ ≤ 2, Außenbudget 1 + j₀ | trägt | Keine Korrektur. d_E = 8 folgt aus DQ (C10) mit dim(U_E ∩ X_E) = 3 und k_E ≥ 6. Der Satz ist ρ-frei. Für das Budget genügt d_E ≥ 8. |
| 2. SZ6: Einerblock ≤ 1, Zweierblock ≤ 4 | trägt | Ergänzen (Einerblock): Aus n_L^[2] = c·n_M^[2] folgt n_L ∝ n_M über jedem Körper der Charakteristik 2, denn c ist von selbst ein Quadrat. Ein vollkommener Körper wird nicht gebraucht. Ergänzen (Zweierblock): Dort ist G_P = (P^[2])^⊥, also ist jede Ω-Gerade durch P an P markiert. Die Kapazität ist die Zahl der Ω-Geraden durch P. |
| 3. SZ7: drei Markierungen, höchstens eine je Ausnahmegerade, gemeinsamer Punkt | trägt | Keine Korrektur. Λ-Geraden sind von E₁ und E₂ verschieden und schneiden jede in genau einem projektiven Punkt. Geht L durch E₁ ∩ E₂, fallen beide Schnitte zusammen. Mindestens eine Markierung liegt außerhalb, also 7 > 5. |
| 4. SZ8 und Tabelle §2 | trägt | Keine Korrektur. r ≤ 1, 4, 5 für j₀ = 0, 1, 2. Bei ρ = 3 fallen von den 24 Tripeln aus OL §6 genau (7,1,2) und (6,2,2) weg, 22 bleiben. SZ8 benutzt weder ρ noch t. Das Argument steht schon in DQ §2 (Nachrechnung von Astras Zählung). |
| 5. SZ4 (nur kurz) | schlüssig im übernommenen Rahmen | Kein Schlussfehler gefunden. Drei übernommene Eingänge habe ich nicht nachgeprüft: FE ([a_E] kein Y-Punkt), RE1 (τ_{E,P} paarweise verschieden, F_{E,P} kein Nullpolynom) und FL/EI (alle drei markierten Komponenten einer Λ-Geraden sind nicht null). Der Ausschluss SZ7 hängt nicht von SZ4 ab. |

**hergeleitet (Prosa)** — Gesamturteil: Teilfrage 1 schließt durch SZ5 bis SZ7. Dafür braucht es nur die DQ-Tabelle (Zeilen „nichtdefekt“, ρ-frei), die innere direkte Blockzerlegung mit dim 𝒱 = 17, die Frobeniusinjektivität und die kubische Unisolvenz. Die drei Einheitsrelationen, LR10 und AS werden für den Widerspruch nicht gebraucht. Das sagt SZ selbst so, und es stimmt. Teilfrage 2 (SZ8) ist richtig und vollständig: Bei zwei nichtdefekten Ausnahmegeraden gilt r ≤ 5. Mehr schließt das Argument nicht aus.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — `main` bei Commit `09a8f5453794674a7f7f7258033f14be4c97f56b`. Gelesen: `CLAUDE.md`, der Auftrag (Blob `a1b0ec72`), SZ ganz (Blob `c04f9ae8`), DQ §2, §3 (mit §3.1, §3.2) und §5 (Blob `d4f2451e`), OL Übersicht und §6, dazu §0 und §7 beim Durchblättern (Blob `e2528595`). SZ nennt Commit `88f56944` als seine Lesebasis. Die DQ- und OL-Blobs dort stimmen mit meinen überein.

**hergeleitet (Prosa)** — Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, RE, LR, OR, AS. Kein Subagent, kein Fremdmodell, kein Rechenblock. Außer `CLAUDE.md` wurde mir kein Projektgedächtnis und kein Prüfvermerk eingeblendet.

## 1. Kontrollpunkt 1: SZ5

**übernommen (Quelle)** — DQ (C9), (C10) und Tabelle §3. Für jede Gerade gilt d_L = m_L + k_L und dim(U_L ∩ X_L) = d_L − min(5, k_L). Bei einer nichtdefekten Geraden ist die linke Seite 3. Ausnahme bedeutet k_L > 5.

**hergeleitet (Prosa)** — Aus 3 = d_E − 5 folgt d_E = 8 für jede nichtdefekte Ausnahmegerade. Das gilt unabhängig von ρ. Bei ρ = 3 ist jede Ausnahmegerade nichtdefekt, denn defekte Ausnahmegeraden sind dort unmöglich (DQ-Tabelle, letzte Zeile). Die beiden Normalen sind verschieden (kubische Unisolvenz), also auch E₁ ≠ E₂. Sie schneiden sich in genau einem projektiven Punkt Q. Wegen 𝒱 = ⊕_P X_P (innere direkte Summe) ist X_{E₁} ∩ X_{E₂} = X_Q, falls Q ein Y-Punkt ist, und sonst 0. Daraus folgt j₀ = dim X_Q ∈ {0, 1, 2}; ein Punkt im Unendlichen ist kein Y-Punkt, dann ist j₀ = 0. Weiter dim(X_{E₁} + X_{E₂}) = 16 − j₀, und für die Blöcke außerhalb der Vereinigung bleibt D_out = 17 − 16 + j₀ = 1 + j₀. Für diese obere Schranke genügt d_E ≥ 8.

**hergeleitet (Prosa)** — **Charakteristik 2:** X_P ⊆ P² ⊗ (P^[2])^⊥ ist die Diagonalbedingung in 𝒱 (DQ C7). Für P ∈ L gilt ν_L ∈ (P^[2])^⊥, weil ⟨P^[2], n_L^[2]⟩ = ⟨P, n_L⟩² ist. Auf dieser Identität ruhen C9 und C10, und damit „kostet acht“.

**Urteil:** trägt.

## 2. Kontrollpunkt 2: SZ6

**hergeleitet (Prosa)** — Einerblock, X_P = P² ⊗ Fg. Markiert für L heißt ν_L ∈ Fg. Zwei markierende Geraden L ≠ M hätten n_L^[2] = c·n_M^[2] mit c ≠ 0. Wähle i mit n_{M,i} ≠ 0. Dann ist c = (n_{L,i}/n_{M,i})² ein Quadrat, also n_L = (n_{L,i}/n_{M,i})·n_M, weil das Quadrieren in Charakteristik 2 injektiv ist. Das widerspricht der Verschiedenheit der zehn Normalen. Also trägt ein Einerblock höchstens eine Markierung. **Charakteristik 2:** Frobeniusinjektivität. Ein vollkommener Grundkörper ist nicht nötig.

**hergeleitet (Prosa)** — Zweierblock: G_P ist zweidimensional in (P^[2])^⊥, also gleich (P^[2])^⊥. Jede Ω-Gerade durch P hat ν_L ∈ G_P und ist dort markiert (DQ §2: „Ein Zweierblock ist stets markiert“). Fünf Ω-Geraden durch P hätten fünf Normalen auf der dualen Geraden P^⊥. Ihre Auswertungen auf ternären Kubiken faktorisieren über die Einschränkung auf binäre Kubiken (Dimension 4) und wären abhängig. Das widerspricht der kubischen Unisolvenz (DQ §2). Also trägt ein Zweierblock höchstens vier Markierungen.

**hergeleitet (Prosa)** — Für D_out = 1, 2, 3 ist die beste Aufteilung ein Einerblock (1), ein Zweierblock (4, besser als zwei Einerblöcke mit 2) und Zweier- plus Einerblock (5, besser als drei Einerblöcke mit 3). Das ist 4⌊D_out/2⌋ + (D_out mod 2) = 1, 4, 5. Die Kapazität zählt Paare (L, P) über alle Ω-Geraden. Λ-Markierungen bilden eine Teilmenge davon.

**Urteil:** trägt.

## 3. Kontrollpunkt 3: SZ7

**übernommen (Quelle)** — DQ-Tabelle, Zeile „nichtdefekt, regulär“: m_L = 3. m_L zählt Punkte P ∈ L, die markiert sind, also drei verschiedene Punkte.

**hergeleitet (Prosa)** — Jede Λ-Gerade L ist regulär und damit von E₁ und E₂ verschieden. L ∩ E_j ist genau ein projektiver Punkt, also liegt höchstens eine Markierung von L auf E_j. Geht L durch Q = E₁ ∩ E₂, so ist L ∩ (E₁ ∪ E₂) = {Q} und höchstens eine Markierung liegt auf der Vereinigung. Sonst sind es höchstens zwei. In beiden Fällen bleibt mindestens eine der drei verschiedenen Markierungen außerhalb E₁ ∪ E₂. Gezählt werden Paare (L, P), wie in SZ6. Also gilt 7 ≤ C_out ≤ 5, ein Widerspruch. Gebraucht wird nur, dass die drei Markierungen verschiedene Punkte sind. Dass die Komponenten z_{L,P} nicht null sind, wird nicht gebraucht.

**hergeleitet (Prosa)** — Auf der defekten Geraden H wird nichts verlangt. Bei ρ = 3 hat H keine Markierung, ihre Blöcke liegen irgendwo und verkleinern D_out höchstens. Die Lage von H spielt also keine Rolle, wie SZ sagt.

**Urteil:** trägt.

## 4. Kontrollpunkt 4: SZ8 und die Tabelle in §2

**hergeleitet (Prosa)** — SZ5 bis SZ7 benutzen nur e = 2 (zwei nichtdefekte Ausnahmegeraden) und r Geraden mit drei Markierungen. Also gilt r ≤ C_out = 1, 4, 5 für j₀ = 0, 1, 2. Der Satz ist ρ-frei und t-frei, solange e die nichtdefekten Ausnahmegeraden zählt. Bei ρ = 3 sind das alle Ausnahmegeraden. Das ist die Zählung aus DQ §2 („Zwei kosten mindestens 14 …, also höchstens fünf Markierungen“), nur mit r statt acht.

**übernommen (Quelle)** — OL §6: Bei ρ = 3 bleiben die 24 Tripel (r, t, e) mit r ≤ 7, t ≥ 1, e ≤ 2 und r + t + e = 10.

**hergeleitet (Prosa)** — Mit r ≤ 5 bei e = 2 fallen genau (7,1,2) und (6,2,2) weg. Es bleiben 22 Tripel:

- e = 2: (r, 8 − r, 2) für r = 0, …, 5 (sechs Tripel);
- e = 1: (r, 9 − r, 1) für r = 0, …, 7 (acht Tripel);
- e = 0: (r, 10 − r, 0) für r = 0, …, 7 (acht Tripel).

Die Tabelle in SZ §2 enthält dieselben 22 Tripel, nur anders gruppiert ((7,2,1) und (7,3,0) in der Zeile r = 7). Zähle ich nach: 2 + 6 + 7 + 7 = 22. Mit t = 1 bleibt bei ρ = 3 kein Tripel mehr.

**hergeleitet (Prosa)** — Die Bemerkungen zu e = 1 und e = 0 stimmen. Bei e = 1 sind außerhalb neun Dimensionen, mit Kapazität höchstens 4·4 + 1 = 17. Gebraucht werden mindestens 2r ≤ 14, kein Widerspruch. Zum Gleichheitsfall r = 5, j₀ = 2 eine Beobachtung, die SZ nicht benutzt: Bei ρ = 3 hat eine defekte Gerade keine Markierung. Ein Zweierblock markiert aber jede Gerade durch ihn (§2 oben). Also geht keine defekte Gerade durch einen Zweierblock, auch nicht durch Q und nicht durch den äußeren Zweierblock. Ob das den Fall ausschließt, habe ich nicht untersucht.

**Urteil:** trägt.

## 5. Kontrollpunkt 5: SZ4 (kurz)

**hergeleitet (Prosa)** — Schritt (a), mindestens sechs projizierte Komponenten: z_E = λ_E a_E² ⊗ ν_E liegt in X_E. Projiziert man den letzten Faktor modulo Fν_E, wird z_E zu null. Jeder Block P ∈ E hat ein höchstens eindimensionales Bild, die quartische Auswertungsrichtung bei P (DQ C9, C10). In Koordinaten P = (s, t, 0) ergibt P² ⊗ (t², s²) die Einträge s²t², s⁴, st³, s³t, t⁴, s²t². Alle fünf Monome kommen vor, also ist das ein injektives lineares Bild des Veronese-Vektors vom Grad 4. Auswertungen an höchstens fünf verschiedenen Punkten sind daher unabhängig. Also gibt es keine oder mindestens sechs Komponenten mit nichtnulliger Projektion. Das trägt. **Charakteristik 2:** Das Urbild von (P^[2])^⊥ modulo ν_E ist (t², s²) ohne Vorzeichen.

**hergeleitet (Prosa)** — Schritt (b), der Fall null: Dann liegt z_E in der Summe der Markierungslinien P² ⊗ Fν_E, und davon gibt es höchstens zwei (DQ-Tabelle). Aus a_E ⊗ a_E = c_P P⊗P + c_Q Q⊗Q mit P ≠ Q projektiv und c_P c_Q ≠ 0 folgt ein Widerspruch: rechts steht in der Basis P, Q eine Matrix vom Rang 2, links eine vom Rang 1. Also ist [a_E] ein Y-Punkt, gegen FE. **Charakteristik 2:** Das Argument findet in F³ ⊗ F³ statt, also in Γ², der dividierten Konvention von DQ C7. In der Quotientenkonvention Sym² wäre der gemischte Anteil 2PQ = 0 und das Argument fiele weg. SZ formuliert es richtig („gemischter Tensoranteil“). FE übernommen, nicht nachgeprüft.

**hergeleitet (Prosa)** — Schritt (c), höchstens eine ungedeckte Komponente: Ist P ∈ E ohne aktive Λ-Markierung, so ist C_P(c; x) = 0. Die Begründung: z_{L,P} ≠ 0 nur an den drei Markierungen von L (FL/EI, übernommen). SZ3 gibt dann F_{E,P}(x) z_{E,P} = d_c(x) k_P. Bei P ∉ K wäre die linke Seite null, also F_{E,P} = 0 oder z_{E,P} = 0. Beides ist ausgeschlossen. Also P ∈ K, z_{E,P} ∝ k_P und d_c ∝ x + τ_{E,P} mit d_c ≠ 0. Eine zweite ungedeckte Komponente P′ würde τ_{E,P} = τ_{E,P′} erzwingen. Das widerspricht P ≠ P′, wenn τ ↦ P injektiv ist (RE1, übernommen; P ∝ τa_E + b_E mit a_E kein Y-Punkt). Jede Λ-Gerade trifft E in höchstens einem Punkt. Also braucht es mindestens 6 − 1 = 5 aktive Λ-Geraden, und bei d_c ≡ 0 mindestens 6. Das trägt.

**offen** — Nicht nachgeprüft habe ich die Blockgleichung SZ1 selbst (feste Lifts, Linearität von d_c, Form von F_{L,P}). Sie stammt aus RE1 und RE6 in der Fassung OR §4, und beide habe ich nicht gelesen. Ohne SZ1 ist SZ4 nicht schlüssig. Kein Urteil über SZ2; das ist kein Kontrollpunkt.

**Urteil:** schlüssig, wenn SZ1, FE, RE1 und FL/EI gelten. Der Ausschluss (7,1,2) hängt nicht davon ab.

## 6. Charakteristik-2-Stellen (Zusammenfassung)

**hergeleitet (Prosa)** —
- ⟨P^[2], n^[2]⟩ = ⟨P, n⟩²: ν_L ∈ (P^[2])^⊥ für P ∈ L (SZ5 über C9, C10; SZ6 Zweierblock; SZ4 (a)).
- Frobeniusinjektivität, auch über nicht vollkommenen Körpern (SZ6 Einerblock; SZ3 Richtungsunabhängigkeit).
- Vorzeichenfreie Koordinaten (t², s²) der projizierten Richtung (SZ4 (a)).
- Γ² statt Sym²: Der gemischte Anteil P⊗Q + Q⊗P ist nicht null (SZ4 (b)).
- Das Pluszeichen in x + τ beim Umstellen von SZ1 (SZ2, SZ3, SZ4 (c)). Es ist nur Schreibweise.
