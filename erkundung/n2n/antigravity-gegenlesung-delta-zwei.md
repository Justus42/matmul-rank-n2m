Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von δ = 2, Kettenschluss für m = 8, 9 und Mehrkernschranke (P_s)

## 0. Gesamturteil und Arbeitsgrenze

**[übernommen (Quelle: Auftrag, Lesestand b32be3ca7369f6f32ef480d1afa28cfb6d3e86c8)]** Gegenstand der Prüfung sind ausschließlich der Ausschluss von δ = 2 bei Länge 6m + 1, der Kettenschluss für m = 8 und m = 9 sowie die Mehrkernschranke (P_s) im Repository `Justus42/matmul-rank-n2m` am Lesestand `b32be3ca7369f6f32ef480d1afa28cfb6d3e86c8`. Gelesen wurden ausschließlich `erkundung/n2n/chatgpt-n4-delta-zwei.md` (§§1 bis 3), `erkundung/n2n/begleitchat-lesenotiz-n4-delta-zwei.md` (Abschnitt „Kettenschluss für m = 8 und m = 9“) und `erkundung/n2n/chatgpt-n4-mehrkern.md` (§§1 und 2).

**[hergeleitet]** Gesamturteil: Der Ausschluss von δ = 2 bei Länge 6m + 1, die Fallunterscheidung des Kettenschlusses für m = 8 und m = 9 sowie der Beweis der Mehrkernschranke (P_s) **tragen** (jeweils relativ zu den ausdrücklich übernommenen Eingängen). Alle vier geprüften Punkte erhalten das Urteil **trägt**. Die Abbruchregel bei Punkt 1 greift nicht.

**[offen]** Außerhalb dieses Prüfauftrags und daher hier nicht neu hergeleitet bleiben die übernommenen Eingänge (1), (S), (SN), (S_y), (QS), (I1), (P7), Yangs Satz 2 sowie die im Kettenschluss übernommenen Einzelausschlüsse (K5), Gleichheitsfamilie, Gleichheitsfall δ ≥ 1 und Fast-Gleichheit (und §3 der Mehrkern-Datei).

## 1. Punkt 1: §1 und §3.2 der Datei zu δ = 2 ((MP) für g = f_2 + f_3 und C_2 B_3 + C_3 B_2 = 0)

**[hergeleitet] Urteil: trägt.**

**[übernommen (Quelle: chatgpt-n4-delta-zwei.md §1)]** Über F = K(z) mit X = F^4, Y = F^m, Basis (x_0, x_1, x_2, x_3) von X mit F_{x_0} = 0 und maximalrangigem F_1 (ρ = rk F_1 = max_{x ∈ X} rk F_x), N = ker F_1, D = ∩_{i=1}^3 ker F_i und U = Y/D (Surjektion π: Y → U, F_i = f_i ∘ π, N_U = N/D = ker f_1, I = im f_1) wählt man Komplemente U = P ⊕ N_U (dim P = ρ) und Q = I ⊕ Q' und identifiziert I mittels f_1|_P mit P. In dieser festen Blockzerlegung lauten f_1 = [[1_P, 0], [0, 0]] und f_i = [[A_i, B_i], [C_i, Z_i]] für i = 2, 3, wobei bereits Z_i = 0 und C_i B_i = 0 aus (MP) bekannt sind.

**[hergeleitet]** Prüfung von (MP) für g = f_2 + f_3: Für jedes λ ∈ F gilt wegen der F-Linearität von x ↦ F_x die Identität (f_1 + λ g) ∘ π = F_1 + λ F_2 + λ F_3 = F_{x_1 + λ(x_2 + x_3)}. Da π surjektiv ist, folgt rk(f_1 + λ g) = rk(F_{x_1 + λ(x_2 + x_3)}) ≤ max_{x ∈ X} rk F_x = ρ für alle λ ∈ F; eine Maximalrang- oder Generizitätsannahme an g selbst ist nicht erforderlich. Wegen der festen Zerlegungen U = P ⊕ N_U und Q = I ⊕ Q' ≃ P ⊕ Q' ist die Zuordnung der vier Blöcke linear, also A_g = A_2 + A_3, B_g = B_2 + B_3, C_g = C_2 + C_3 und Z_g = Z_2 + Z_3. Jeder (ρ + 1)-Minor von f_1 + λ g ist ein Polynom in F[λ], das an allen Punkten des unendlichen Körpers F = K(z) verschwindet (auch bei endlichem K und in Charakteristik 2), also das Nullpolynom in F[λ] ist. Somit gilt rk_{F(λ)}(f_1 + λ g) ≤ ρ. Da det(1_P + λ A_g) konstanten Term 1 ≠ 0 besitzt, ist 1_P + λ A_g sowohl über F(λ) als auch über dem formalen Potenzreihenring F[[λ]] invertierbar (mit Inverser Σ_{k ≥ 0} (−1)^k λ^k A_g^k). Block-Gauß-Elimination über F(λ) reduziert f_1 + λ g auf diag(1_P + λ A_g, S_g(λ)) mit dem Schurkomplement S_g(λ) = λ Z_g − λ^2 C_g (1_P + λ A_g)^(−1) B_g. Wegen rk(1_P + λ A_g) = ρ und Gesamtrang ≤ ρ verschwindet S_g(λ) identisch über F(λ) und damit in Hom(N_U, Q')[[λ]]. Die Koeffizienten von λ^1 und λ^2 liefern Z_g = 0 und −C_g B_g = 0, also C_g B_g = 0 in jeder Charakteristik (in Charakteristik 2 lautet der λ^2-Koeffizient direkt C_g B_g = 0) und ohne Annahme an dim D (auch bei D = 0, N_U = 0 oder Q' = 0).

**[hergeleitet]** Prüfung der Folgerung C_2 B_3 + C_3 B_2 = 0 (MPmix): Aus C_g B_g = 0 folgt durch Einsetzen von C_g = C_2 + C_3 und B_g = B_2 + B_3 die Gleichung 0 = (C_2 + C_3)(B_2 + B_3) = C_2 B_2 + C_2 B_3 + C_3 B_2 + C_3 B_3. Nach (MP) für f_2 und f_3 getrennt gilt C_2 B_2 = 0 und C_3 B_3 = 0. Es verbleibt C_2 B_3 + C_3 B_2 = 0. Der Schritt nutzt nur Distributivität und Subtraktion der beiden Diagonalprodukte, keine Division durch 2, und gilt in jeder Charakteristik.

## 2. Punkt 2: §3.1 und Schluss in §3.2 der Datei zu δ = 2 (Defektbilanz, (E), Widerspruch 2 = δ = 0)

**[hergeleitet] Urteil: trägt.**

**[hergeleitet]** Prüfung der Defektbilanz und von (E) (§3.1): Setze T_i = im B_i ⊆ P (b_i = dim T_i) und R_i = im C_i ⊆ Q' (c_i = dim R_i) für i = 2, 3. Wegen Z_2 = Z_3 = 0 gilt δ = dim(T_2 + T_3) (unter der Identifikation I ≃ P) und q = l − ρ = dim(R_2 + R_3) (durch Projektion auf Q' ≃ Q/I). Aus C_i B_i = 0 folgt T_i ⊆ ker C_i, also wegen dim P = ρ die Nichtnegativität von ε_i = ρ − b_i − c_i = dim ker C_i − dim T_i ≥ 0 für i = 2, 3. Mit e_T = dim(T_2 ∩ T_3) ≥ 0 und e_R = dim(R_2 ∩ R_3) ≥ 0 gelten δ = b_2 + b_3 − e_T und q = c_2 + c_3 − e_R, sodass identisch ε_2 + ε_3 + e_T + e_R = (ρ − b_2 − c_2) + (ρ − b_3 − c_3) + e_T + e_R = 2ρ − (b_2 + b_3 − e_T) − (c_2 + c_3 − e_R) = 2ρ − δ − q gilt. Insbesondere folgt q ≤ 2ρ − δ und l = ρ + q ≤ 3ρ − δ (BS). Für δ = 2 liefert (BS) l ≤ 3ρ − 2, während (1) (2h ≤ 2l + 6) und (S) (3ρ + l + 4 ≤ 2h) die Gegenrichtung l ≥ 3ρ − 2 ergeben; somit l = 3ρ − 2, q = 2ρ − 2 und 2h = 6ρ + 2, also h = 3ρ + 1. Einsetzen in die Defektbilanz gibt 2ρ − δ − q = 2ρ − 2 − (2ρ − 2) = 0. Da alle vier Summanden nichtnegative ganze Zahlen sind, gilt ε_2 = ε_3 = e_T = e_R = 0. Aus T_i ⊆ ker C_i und dim ker C_i − dim T_i = ε_i = 0 folgt durch Dimensionsgleichheit ker C_i = T_i (auch wenn T_i = 0 oder R_i = 0 sein sollte), und aus e_T = e_R = 0 folgen T_2 ∩ T_3 = 0 und R_2 ∩ R_3 = 0. Damit ist (E) vollständig bewiesen.

**[hergeleitet]** Prüfung des Schlusses in §3.2 (Widerspruch 2 = δ = 0): Nach (MPmix) gilt C_2 B_3 n + C_3 B_2 n = 0 in Q' für jedes n ∈ N_U. Dabei liegt C_2 B_3 n in R_2 = im C_2 ⊆ Q' und C_3 B_2 n in R_3 = im C_3 ⊆ Q' (beide im selben Zielraum Q'). Weil R_2 ∩ R_3 = 0 nach (E) eine direkte Summe R_2 ⊕ R_3 ⊆ Q' bedeutet, verschwinden beide Summanden separat in jeder Charakteristik (einschließlich Charakteristik 2): C_2 B_3 n = 0 und C_3 B_2 n = 0 für alle n ∈ N_U, also C_2 B_3 = 0 und C_3 B_2 = 0. Mit den exakten Kernen aus (E) folgt T_3 = im B_3 ⊆ ker C_2 = T_2 und T_2 = im B_2 ⊆ ker C_3 = T_3. Wegen T_2 ∩ T_3 = 0 nach (E) gilt daher T_2 = T_2 ∩ T_3 = 0 und T_3 = T_3 ∩ T_2 = 0. Dies liefert den Widerspruch 2 = δ = dim(T_2 + T_3) = 0, gültig für jedes m (insbesondere alle m ≥ 6), unabhängig von dim D und in jeder Charakteristik.

## 3. Punkt 3: Kettenschluss der Lesenotiz für m = 8 und m = 9

**[hergeleitet] Urteil: trägt.**

**[übernommen (Quelle: begleitchat-lesenotiz-n4-delta-zwei.md, „Kettenschluss für m = 8 und m = 9“)]** Übernommen werden die genannten Ausschlüsse bei Länge 6m + 1: (K5) dim D ≥ 2 ⇒ dim D ≤ m − 5; Gleichheitsfamilie (ρ = 5, δ = 0 für m ≥ 8) und Gleichheitsfall δ ≥ 1 (dim D = m − 5, δ ≥ 1 für m ≥ 7), also für m ≥ 8 insbesondere dim D ≠ m − 5; Fast-Gleichheit (dim D ≠ m − 6 für m ≥ 8); sowie δ ≤ 1 (aus Büschelschranke und Ausschluss von δ = 2).

**[hergeleitet]** Prüfung der Zählfakten und des zulässigen Bereichs von dim D: Aus dim N = dim ker F_1 = m − ρ und D = ker(N → (F_2(N) + F_3(N))^2, y ↦ (F_2 y, F_3 y)) folgt mit dim(F_2(N) + F_3(N)) = δ unmittelbar dim D ≥ dim N − 2δ = m − ρ − 2δ, und bei δ = 0 gilt F_2(N) = F_3(N) = 0, also D = N und dim D = m − ρ. Aus (1) (2h ≤ 2l + 6, l ≤ m + 1) und (S) (3ρ + l + 2δ ≤ 2h) folgt 3ρ + 2δ ≤ l + 6 ≤ m + 7. Für m ≥ 8 schließen (K5), dim D ≠ m − 5 und dim D ≠ m − 6 jeden Wert dim D ≥ m − 6 unter der Bedingung dim D ≥ 2 aus (Anmerkung zur Formulierung „dim D ≠ m − 5 für m ≥ 7“ in der Lesenotiz: Für m = 7, δ = 0 hätte dim D = 2 den Wert ρ = 5, was bereits 3ρ ≤ m + 7 = 14 widerspricht; für den Kettenschluss selbst wird ohnehin nur m ≥ 8 benutzt). Folglich verbleibt für m ≥ 8 ausschließlich dim D ≤ 1 oder 2 ≤ dim D ≤ m − 7, und wegen 0 ≤ δ ≤ 1 sind die einzigen Fälle δ = 0 und δ = 1.

**[hergeleitet]** Prüfung der Vollständigkeit und Zahlen für m = 8: Hier gilt 3ρ + 2δ ≤ 8 + 7 = 15, und die Bedingung 2 ≤ dim D ≤ m − 7 = 1 ist leer, sodass dim D ≥ 2 für m = 8 insgesamt unmöglich ist (es bliebe nur dim D ≤ 1).
- Fall δ = 0: 3ρ ≤ 15 erzwingt ρ ≤ 5 (mit ρ ≥ 3 also ρ ∈ {3, 4, 5}). Damit gilt dim D = 8 − ρ ≥ 3 (mit ρ ≥ 3 genau dim D ∈ {3, 4, 5}). Jeder dieser Werte erfüllt dim D ≥ 3 = m − 5 (und dim D ≥ 2) und ist daher ausgeschlossen (dim D = 3 durch die Gleichheitsfamilie, dim D ≥ 4 durch (K5)).
- Fall δ = 1: 3ρ + 2 ≤ 15 gibt 3ρ ≤ 13, also ganzzahlig ρ ≤ 4. Damit gilt dim D ≥ 8 − ρ − 2 = 6 − ρ ≥ 6 − 4 = 2. Dies widerspricht dim D ≤ 1 (bzw. 2 ≤ dim D ≤ m − 7 = 1).

**[hergeleitet]** Prüfung der Vollständigkeit und Zahlen für m = 9: Hier gilt 3ρ + 2δ ≤ 9 + 7 = 16, und wegen m − 7 = 2 verbleibt nur dim D ≤ 1 oder dim D = 2 (also dim D ≤ 2).
- Fall δ = 0: 3ρ ≤ 16 erzwingt ganzzahlig ρ ≤ 5. Damit gilt dim D = 9 − ρ ≥ 4 = m − 5 (und dim D ≥ 2), ausgeschlossen durch Gleichheitsfamilie (dim D = 4) bzw. (K5) (dim D ≥ 5).
- Fall δ = 1: 3ρ + 2 ≤ 16 gibt 3ρ ≤ 14, also ganzzahlig ρ ≤ 4. Damit gilt dim D ≥ 9 − ρ − 2 = 7 − ρ ≥ 7 − 4 = 3 > 2 = m − 7 (und dim D ≥ 2), ebenfalls unmöglich.

**[hergeleitet]** Da δ ∈ {0, 1} alle möglichen Werte von δ erschöpft und eine Untergrenze an ρ nicht einmal zur Vollständigkeit der Fallunterscheidung erforderlich ist (kleineres ρ vergrößert m − ρ − 2δ nur weiter), ist die Fallunterscheidung für m = 8 und m = 9 vollständig und rechnerisch fehlerfrei. Mit 6·8 + 1 = 49 und 6·9 + 1 = 55 folgen (relativ zu Yangs Satz 2 und den übernommenen Ausschlüssen) R_K(⟨4, 2, 8⟩) ≥ 50 und R_K(⟨4, 2, 9⟩) ≥ 56.

## 4. Punkt 4: §2 der Mehrkern-Datei (Beweis von dim(A ⊙ b(D)) ≥ s + 5)

**[hergeleitet] Urteil: trägt.**

**[übernommen (Quelle: chatgpt-n4-mehrkern.md §1)]** Für einen s-dimensionalen Teilkern D ⊆ Y mit s ≥ 2 und U = b(D), V_D = A ⊙ U = A ⊙ b(D) (mit A = a(X) ⊘ u, 1 ∈ A) gilt nach (SN) die Injektivität von b, also dim U = s, sowie nach (P7) die Schranke dim(A ⊙ b(D')) ≥ 7 für jeden zweidimensionalen F-Unterraum D' ⊆ D (aus (I1) und der Linearität von y ↦ E_y).

**[hergeleitet]** Prüfung des Verkürzungsbeweises in §2:
- Koordinatenwahl Z: Da dim U = s ≥ 2 ist, hat eine r × s-Matrix einer Basis von U Spaltenrang und damit Zeilenrang s; sie besitzt s linear unabhängige Zeilen, aus denen sich s − 2 Zeilen auswählen lassen (für s = 2 ist Z leer, F^0 = {0}). Die zugehörige Koordinatenprojektion π_Z: F^r → F^(s − 2) ist daher auf U surjektiv.
- Konstruktion von D': Da b|_D: D → U ein Isomorphismus über F ist, ist die F-lineare Abbildung π_Z ∘ b|_D: D → F^(s − 2) surjektiv vom Rang s − 2. Ihr Kern D' = ker(π_Z ∘ b|_D) ⊆ D ist daher ein F-Unterraum der Dimension s − (s − 2) = 2.
- Surjektivität auf V_D: Wegen 1 = a(x_0) ⊘ u ∈ A gilt U = 1 ⊙ U ⊆ A ⊙ U = V_D. Aus der Surjektivität von π_Z|_U folgt daher die Surjektivität von π_Z|_{V_D}: V_D → F^(s − 2), und die Dimensionsformel ergibt dim ker(π_Z|_{V_D}) = dim V_D − (s − 2).
- Inklusion des Produkts im Projektionskern: Für jedes a' ∈ A und jedes y ∈ D' liegt a' ⊙ b(y) einerseits in A ⊙ U = V_D (da D' ⊆ D) und verschwindet andererseits auf jeder Koordinate t ∈ Z, weil b(y)_t = 0 für t ∈ Z gilt (a'_t · 0 = 0). Da ker(π_Z|_{V_D}) ein Unterraum von V_D ist, folgt für den linearen Spann die Inklusion A ⊙ b(D') ⊆ ker(π_Z|_{V_D}).
- Anwendung von (P7): Weil D' ein zweidimensionaler F-Unterraum von D ist, liefert (P7) die Ungleichung 7 ≤ dim(A ⊙ b(D')) ≤ dim ker(π_Z|_{V_D}) = dim V_D − (s − 2), also dim V_D ≥ s + 5.

**[hergeleitet]** Der Beweis von (P_s) in §2 ist vollständig, charakteristikfrei (auch für Charakteristik 2) und fehlerfrei. Auch die Bemerkung zur Differenz (s + 5) − (3s + 7)/2 = (3 − s)/2 und die Ableitung von (K5) aus V_D ⊆ B stimmen exakt.

## 5. Übersicht

**[hergeleitet]** Zusammenfassung der Einzelurteile:

| Punkt | Prüfgegenstand | Urteil | Begründung (Kurzfassung) |
|---|---|---|---|
| 1 | δ = 2 (§1, §3.2): (MP) für g = f_2 + f_3 und C_2 B_3 + C_3 B_2 = 0 | trägt | rk(f_1 + λ(f_2 + f_3)) ≤ ρ über unendlichem F = K(z) liefert C_g B_g = 0 auch in char 2; mit C_2 B_2 = C_3 B_3 = 0 folgt C_2 B_3 + C_3 B_2 = 0 ohne Division durch 2 |
| 2 | δ = 2 (§3.1, §3.2): Defektbilanz, (E) und Widerspruch 2 = δ = 0 | trägt | 2ρ − δ − q = ε_2 + ε_3 + e_T + e_R = 0 erzwingt ker C_i = T_i, T_2 ∩ T_3 = 0, R_2 ∩ R_3 = 0; (MPmix) trennt sich in R_2 ⊕ R_3 zu C_2 B_3 = C_3 B_2 = 0, also T_2 = T_3 = 0, Widerspruch zu δ = 2 |
| 3 | Lesenotiz: Kettenschluss für m = 8 und m = 9 | trägt | Zählfakten dim D ≥ m − ρ − 2δ und 3ρ + 2δ ≤ m + 7 sowie δ ∈ {0, 1} schließen alle Fälle bei m = 8 und m = 9 lückenlos und rechnerisch exakt aus |
| 4 | Mehrkern (§2): Beweis von dim(A ⊙ b(D)) ≥ s + 5 | trägt | Verkürzung von U = b(D) an s − 2 unabhängigen Koordinaten liefert 2-dim. F-Unterraum D' ⊆ D mit A ⊙ b(D') ⊆ ker(π_Z|_{V_D}); mit (P7) folgt dim V_D ≥ 7 + (s − 2) = s + 5 |

**[offen]** Geltungsvorbehalt: Alle Urteile gelten relativ zu den in den drei gelesenen Dokumenten übernommenen Eingängen (1), (S), (SN), (S_y), (QS), (I1), (P7), Yangs Satz 2 sowie (für Punkt 3) den übernommenen Einzelausschlüssen (K5), Gleichheitsfamilie, Gleichheitsfall δ ≥ 1 und Fast-Gleichheit am Lesestand `b32be3ca7369f6f32ef480d1afa28cfb6d3e86c8`.
