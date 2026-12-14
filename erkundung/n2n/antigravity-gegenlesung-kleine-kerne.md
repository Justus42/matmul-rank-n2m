Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der kleinen Kerne bei ⟨4, 2, 6⟩ und ⟨4, 2, 7⟩

## 0. Gesamturteil und Arbeitsgrenze

**[übernommen (Quelle: Auftrag, Lesestand 812e67dc8389bf00db2baaf5bc69b83a1ddfa413)]** Gegenstand der Prüfung sind ausschließlich der Ausschluss der fünf Profile mit dim D = 1 bei m = 6 und m = 7 sowie der Kettenschluss für m = 6 und m = 7 im Repository `Justus42/matmul-rank-n2m` am Lesestand `812e67dc8389bf00db2baaf5bc69b83a1ddfa413`. Gelesen wurden ausschließlich `erkundung/n2n/chatgpt-n4-kleine-kerne.md` (§§1 bis 4) und `erkundung/n2n/begleitchat-lesenotiz-n4-kleine-kerne.md` (Abschnitt „Kettenschluss für m = 6 und m = 7“).

**[hergeleitet]** Gesamturteil: Der Ausschluss der fünf Profile mit dim D = 1 bei Länge 6m + 1 und der Kettenschluss für m = 6 und m = 7 **tragen** (relativ zu den ausdrücklich übernommenen Eingängen und Ausschlüssen). Alle vier geprüften Punkte erhalten das Urteil **trägt**. Die Abbruchregel bei Punkt 1 greift nicht.

**[offen]** Außerhalb dieses Prüfauftrags und daher hier nicht neu hergeleitet sind die übernommenen Eingänge (SN), (Sy), (QS), (1), (S), (S_t), (MP), Yangs Satz 2 sowie die im Kettenschluss übernommenen Ausschlüsse δ ≤ 1, (K5) und dim D ≠ m − 5 für m ≥ 7 (ebenfalls nicht geprüft: Abgleich mit Obergrenzen in der Lesenotiz).

## 1. Punkt 1: §2.1 der ChatGPT-Datei (Lemma (Qmin), auch in Charakteristik 2)

**[hergeleitet] Urteil: trägt.**

**[übernommen (Quelle: chatgpt-n4-kleine-kerne.md §§1, 2.1)]** Über F = K(z) mit X = F^4, Y = F^m, Basis (x_0, x_1, x_2, x_3) von X, u = a(x_0) koordinatenweise invertierbar, J = u ⊙ b(Y) (dim J = m nach Injektivität von b), Q = ker W / J, F_x(y) = [a(x) ⊙ b(y)] und dim D = 1 wählt man 0 ≠ y ∈ D über F und setzt μ = b(y) ⊘ u, E = E_y: X → Y mit b(Ex) = μ ⊙ a(x), E x_0 = y, E injektiv (Sy). Nach (QS) ist die gewichtete Auswertung Sym^2 X → F^r, x x' ↦ μ ⊙ a(x) ⊙ a(x'), injektiv, auch in Charakteristik 2. Weiter sind w_i = π(E x_i) ∈ U = Y/D (i = 1, 2, 3) und U_* = ⟨w_1, w_2, w_3⟩ = π(EX).

**[hergeleitet]** Prüfung der Dimensionen und der Kopplung (C): Da E injektiv ist, hat EX Dimension 4; wegen dim D = 1 und 0 ≠ y = E x_0 ∈ D ∩ EX gilt D = F · E x_0 ⊆ EX, also dim U_* = dim(EX/D) = 3 und π(E x_0) = 0, sodass U_* = π(EX) = ⟨w_1, w_2, w_3⟩. Für 1 ≤ i, j ≤ 3 gilt nach (Sy) f_i w_j = F_i(E x_j) = [a(x_i) ⊙ b(E x_j)] = [μ ⊙ a(x_i) ⊙ a(x_j)] = f_j w_i in Q, also (C). In jeder Charakteristik (einschließlich Charakteristik 2) besitzt Sym^2 X die zehn Basismonome x_i x_j (0 ≤ i ≤ j ≤ 3); deren Bilder v_{ij} = μ ⊙ a(x_i) ⊙ a(x_j) sind nach (QS) linear unabhängig in F^r, sodass ihr Spann Q_frak = ⟨v_{ij} : 0 ≤ i ≤ j ≤ 3⟩ exakt Dimension 10 hat (und zugleich gleich ⟨μ ⊙ a(x) ⊙ a(x') : x, x' ∈ X⟩ ist).

**[hergeleitet]** Prüfung von (Qmin) dim(f_1(U_*) + f_2(U_*) + f_3(U_*)) ≥ 10 − m: Jedes v_{ij} = a(x_i) ⊙ (μ ⊙ a(x_j)) = a(x_i) ⊙ b(E x_j) liegt in ker W, also Q_frak ⊆ ker W. Unter der Quotientenabbildung q_proj: ker W → Q = ker W / J (mit ker q_proj = J) gilt für die vier Basisvektoren mit i = 0 (0 ≤ j ≤ 3): v_{0j} = a(x_0) ⊙ b(E x_j) = u ⊙ b(E x_j) ∈ u ⊙ b(Y) = J, also [v_{0j}] = 0 in Q. Die sechs übrigen Basisvektoren (1 ≤ i ≤ j ≤ 3) haben in Q genau die Klassen [v_{ij}] = f_i w_j; wegen f_i w_j = f_j w_i (C) stimmt ihr linearer Spann exakt mit ⟨f_i w_j : 1 ≤ i, j ≤ 3⟩ = f_1(U_*) + f_2(U_*) + f_3(U_*) überein. Folglich ist q_proj(Q_frak) = Σ_{i=1}^3 f_i(U_*). Die Dimensionsformel für q_proj|_{Q_frak} ergibt dim(Σ_{i=1}^3 f_i(U_*)) = dim Q_frak − dim(Q_frak ∩ J) = 10 − dim(Q_frak ∩ J) ≥ 10 − dim J = 10 − m. Kein Schritt erfordert eine Komplementannahme wie Q_frak + J = ker W oder Charakteristik ≠ 2; (Qmin) trägt vollständig, insbesondere auch in Charakteristik 2 (mit Zielwerten ≥ 4 für m = 6 und ≥ 3 für m = 7).

## 2. Punkt 2: §3 der ChatGPT-Datei (Ausschluss der vier Profile bei m = 6 und Basiswechsel in §3.2)

**[hergeleitet] Urteil: trägt.**

**[übernommen (Quelle: chatgpt-n4-kleine-kerne.md §§1, 2.2)]** Für alle fünf betrachteten Profile gilt δ = 1, dim D = 1 und m − ρ = 3, also dim U = m − 1 = ρ + 2, dim N_U = 2 und ∩_i ker f_i = 0. In der Blockform U = P ⊕ N_U (dim P = ρ), Q = I ⊕ Q' (I = im f_1 ≃ P via f_1|_P) gilt Z_2 = Z_3 = 0, C_i B_i = 0, C_i A_i B_i = 0 (MP), T = B_2(N_U) + B_3(N_U) ⊆ P hat Dimension δ = 1, und (B_2, B_3): N_U → T ⊕ T ist ein Isomorphismus, also im B_2 = im B_3 = T und C_2(T) = C_3(T) = 0 (T). Mit q = l − ρ = dim(R_2 + R_3) (R_i = im C_i), K_C = ker C_2 ∩ ker C_3, M = N_U ⊕ K_C = ker f̄_2 ∩ ker f̄_3 und t = rk(C_3, −C_2) = ρ − dim K_C gelten rk C_i ≤ t ≤ ρ − 1, q ≤ 2t (Bdim) sowie h ≥ 2ρ + 1 + t (S_t). Aus (C) folgt stets w_1 ∈ M; gelten zusätzlich R_2 ∩ R_3 = 0 und ker C_2 = ker C_3 = K_C, so liefert f̄_2 w_3 = f̄_3 w_2 ∈ R_2 ∩ R_3 = 0 auch w_2, w_3 ∈ M.

**[hergeleitet]** Prüfung von §3.1 (Profil (3, 5, 8, 1) bei m = 6): Hier ist ρ = 3, q = 5 − 3 = 2, h = 8. Aus (Bdim) folgt 2 = q ≤ 2t (also t ≥ 1) und aus (S_t) t ≤ 8 − (2·3 + 1) = 1, somit exakt t = 1. Wegen rk C_i ≤ t = 1 und 2 = q = rk C_2 + rk C_3 − dim(R_2 ∩ R_3) ≤ 2 müssen rk C_2 = rk C_3 = 1 und R_2 ∩ R_3 = 0 gelten. Wegen dim P = 3 haben K_C = ker C_2 ∩ ker C_3 (Dimension 3 − t = 2) sowie ker C_2 und ker C_3 (jeweils Dimension 3 − 1 = 2) dieselbe Dimension 2, also ker C_2 = ker C_3 = K_C. Nach §2.2 liegen daher w_1, w_2, w_3 in M, also U_* ⊆ M. Da alle unteren Blöcke auf M verschwinden (f_i(M) ⊆ I für i = 1, 2, 3), folgt dim(Σ_i f_i(U_*)) ≤ dim I = ρ = 3 < 4 = 10 − 6, im Widerspruch zu (Qmin).

**[hergeleitet]** Prüfung von §3.2 (Profile (3, 6, 9, 1), (3, 7, 9, 1), (3, 7, 10, 1) bei m = 6, einschließlich des Basiswechsels): Hier ist ρ = 3 und q = l − 3 ∈ {3, 4}. Wegen T ⊆ ker C_i (dim T = 1, dim P = 3) gilt rk C_i ≤ 2 für i = 2, 3; wegen q ≥ 3 muss mindestens eines der beiden C_i Rang 2 haben. Nach eventuellem Tausch der Indizes 2 und 3 gilt rk C_2 = 2. Ein nichtverschwindender 2-Minor von C_2 ergibt für C_2 + λ C_3 ein nichtnull Polynom in F[λ] vom Grad ≤ 2; da F = K(z) unendlich ist (auch über endlichem K und in Charakteristik 2), existiert λ ∈ F mit λ ≠ 0 und rk(C_2 + λ C_3) ≥ 2, wegen T ⊆ ker(C_2 + λ C_3) also exakt rk(C_2 + λ C_3) = 2. Der Basiswechsel x'_3 = x_2 + λ x_3 (bei festen x_0, x_1, x_2 und λ ≠ 0) lässt u, J, Q, F_1, F_2, N, ρ, I, P, Q', f_1|_P sowie D = ker F_1 ∩ ker F_2 ∩ ker(F_2 + λ F_3), N_U, T = B_2(N_U) + (B_2 + λ B_3)(N_U) und K_C = ker C_2 ∩ ker(C_2 + λ C_3) (damit auch M) unverändert. Da y ∈ D und E = E_y nur von D und x_0 abhängen und E linear ist, gilt w'_3 = w_2 + λ w_3, also bleibt U_* = ⟨w_1, w_2, w'_3⟩ unverändert, und wegen λ ≠ 0 bleibt ebenso der Bildspann f_1(U_*) + f_2(U_*) + (f_2 + λ f_3)(U_*) = Σ_i f_i(U_*) unverändert. Die gestapelte Abbildung (B_2, B'_3): N_U → T ⊕ T entsteht aus (B_2, B_3) durch die invertierbare Transformation (t_1, t_2) ↦ (t_1, t_1 + λ t_2) (Determinante λ ≠ 0) und bleibt ein Isomorphismus, sodass weiterhin im B_2 = im B'_3 = T gilt. Zudem gelten (C) in jeder Basisergänzung zu x_0 und (MP) für f_1 + μ f'_3, weil x_1 fest bleibt und rk(f_1 + μ f'_3) ≤ max_x rk F_x = ρ gilt.

**[hergeleitet]** Abschluss von §3.2 in der neuen Basis: Beide C_i haben Rang 2 auf dem dreidimensionalen Raum P und enthalten T im Kern, also gilt ker C_2 = ker C_3 = T, K_C = T und M = N_U ⊕ T. Aus C_i A_i B_i = 0 (MP) und im B_i = T folgt A_i(T) ⊆ ker C_i = T für i = 2, 3. Für T_I = f_1(T) ⊆ I (dim T_I = 1) und v = p + n ∈ M = T ⊕ N_U gilt f_1(v) = f_1(p) ∈ T_I sowie f_i(v) = (A_i p + B_i n, C_i p + 0) = (A_i p + B_i n, 0) ∈ T_I (i = 2, 3), und wegen ker f_1 = N_U ⊆ M gilt f_1^(−1)(T_I) = T ⊕ N_U = M. Da w_1 ∈ M nach §2.2 und f_1 w_i = f_i w_1 ∈ T_I nach (C), liegen auch w_2, w_3 in f_1^(−1)(T_I) = M, also U_* ⊆ M. Damit folgt dim(Σ_i f_i(U_*)) ≤ dim T_I = 1 < 4 = 10 − 6, im Widerspruch zu (Qmin). Alle drei Profile sind gleichzeitig und charakteristikfrei ausgeschlossen.

## 3. Punkt 3: §4 der ChatGPT-Datei (Stern-Invarianz-Lemma (SI) und Ausschluss von (4, 8, 11, 1) bei m = 7)

**[hergeleitet] Urteil: trägt.**

**[hergeleitet]** Prüfung von §4.1 (Profil (4, 8, 11, 1) bei m = 7): Hier sind ρ = 4, q = 8 − 4 = 4, h = 11, δ = 1, dim D = 1, dim P = 4, dim N_U = 2. Aus (Bdim) folgt 4 = q ≤ 2t (also t ≥ 2) und aus (S_t) t ≤ 11 − (2·4 + 1) = 2, somit exakt t = 2 und Gleichheit in (S_t): h = 11 = 2·4 + 1 + 2 = 2ρ + δ + t. Wegen rk C_i ≤ t = 2 und 4 = q = rk C_2 + rk C_3 − dim(R_2 ∩ R_3) ≤ 4 gelten rk C_2 = rk C_3 = 2 und R_2 ∩ R_3 = 0. Da dim K_C = ρ − t = 2 und dim ker C_i = 4 − 2 = 2 gilt, folgt ker C_2 = ker C_3 = K_C (Dimension 2). Nach §2.2 liegt daher U_* in M = N_U ⊕ K_C.

**[hergeleitet]** Prüfung des Stern-Invarianz-Lemmas (SI) (§4.2): Vorausgesetzt sind ker C_2 = ker C_3 = K_C, R_2 ∩ R_3 = 0 und h = 2ρ + δ + t in der Blockform aus §2.2 (mit Z_2 = Z_3 = 0). Die auf U^3 induzierte Abbildung H̃(v_1, v_2, v_3) = (f_2 v_1 + f_3 v_2, −f_1 v_1 + f_3 v_3, −f_1 v_2 − f_2 v_3) hat Rang h. Für das Sternbild S_H = H̃(U, U, 0) und die Projektion Π: Q^3 → (Q/I)^2 auf Komponenten 2 und 3 modulo I gilt S_H ⊆ im H̃ ∩ ker Π, dim S_H = 2ρ + δ und rk(Π|_{im H̃}) = t. Nach der Dimensionsformel hat im H̃ ∩ ker Π Dimension h − t; die vorausgesetzte Gleichheit h = 2ρ + δ + t erzwingt daher S_H = im H̃ ∩ ker Π (SE). Sei nun p ∈ K_C ⊆ P beliebig. Wegen C_2 p = C_3 p = 0 gilt f_2(p) = f_1(A_2 p) ∈ I und f_3(p) = f_1(A_3 p) ∈ I. Folglich liegt H̃(0, 0, p) = (0, f_3 p, −f_2 p) in im H̃ ∩ ker Π = S_H. Es existieren daher v_1, v_2 ∈ U mit (f_2 v_1 + f_3 v_2, −f_1 v_1, −f_1 v_2) = (0, f_3 p, −f_2 p). Schreibt man v_j = p_j + n_j mit p_j ∈ P, n_j ∈ N_U = ker f_1, so liefern die zweite und dritte Gleichung −f_1(p_1) = f_1(A_3 p) und −f_1(p_2) = −f_1(A_2 p). Weil f_1|_P: P → I ein Isomorphismus ist, folgt eindeutig p_1 = −A_3 p und p_2 = A_2 p (auch in Charakteristik 2, wo −1 = 1 gilt). Projiziert man nun die erste Gleichung f_2 v_1 + f_3 v_2 = 0 auf die Q'-Komponente (modulo I), so fallen die N_U-Anteile n_1, n_2 wegen Z_2 = Z_3 = 0 vollständig weg, und es bleibt C_2 p_1 + C_3 p_2 = −C_2 A_3 p + C_3 A_2 p = 0 in Q'. Da −C_2 A_3 p ∈ R_2 und C_3 A_2 p ∈ R_3 in der direkten Summe R_2 ⊕ R_3 ⊆ Q' (wegen R_2 ∩ R_3 = 0) liegen, verschwinden beide Summanden separat in jeder Charakteristik: C_2(A_3 p) = 0 und C_3(A_2 p) = 0. Mit ker C_2 = ker C_3 = K_C folgt A_3 p ∈ K_C und A_2 p ∈ K_C für alle p ∈ K_C, also A_2(K_C) ⊆ K_C und A_3(K_C) ⊆ K_C. (SI) trägt vollständig, auch in Charakteristik 2.

**[hergeleitet]** Prüfung von §4.3 (Dimensionswiderspruch für m = 7): Für v = p + n ∈ M = K_C ⊕ N_U (p ∈ K_C, n ∈ N_U) gilt f_1(v) = f_1(p) ∈ f_1(K_C). Für i = 2, 3 liefert die Blockdarstellung f_i(v) = (A_i p + B_i n, C_i p + 0) = (A_i p + B_i n, 0), wobei A_i p ∈ K_C nach (SI) und B_i n ∈ T ⊆ K_C nach (T) gilt; also liegt f_i(v) in f_1(K_C) für i = 1, 2, 3. Wegen U_* ⊆ M und der Injektivität von f_1|_P folgt dim(Σ_i f_i(U_*)) ≤ dim f_1(K_C) = dim K_C = 2 < 3 = 10 − 7, im Widerspruch zu (Qmin). Der Ausschluss trägt.

## 4. Punkt 4: Kettenschluss der Lesenotiz für m = 6 und m = 7

**[hergeleitet] Urteil: trägt.**

**[übernommen (Quelle: begleitchat-lesenotiz-n4-kleine-kerne.md, „Kettenschluss für m = 6 und m = 7“)]** Übernommen werden δ ≤ 1 (also δ ∈ {0, 1}), 3ρ + 2δ ≤ m + 7, l zwischen 3ρ + 2δ − 6 und min(3ρ − δ, m + 1), h zwischen ⌈(3ρ + l + 2δ)/2⌉ und l + 3, dim D ≥ m − ρ − 2δ (mit dim D = m − ρ bei δ = 0 sowie trivial dim D ≤ dim N = m − ρ), (K5) (dim D ≥ 2 ⇒ dim D ≤ m − 5) und der Ausschluss von dim D = m − 5 für m ≥ 7.

**[hergeleitet]** Vollständige Fallprüfung für m = 6 (m + 1 = 7, m + 7 = 13, m − 5 = 1): Nach (K5) erzwingt dim D ≥ 2 den Widerspruch dim D ≤ 1; es verbleibt daher nur dim D ≤ 1.
- Fall δ = 0: Aus 3ρ ≤ 13 folgt ρ ≤ 4, also dim D = 6 − ρ ≥ 2, ausgeschlossen durch (K5).
- Fall δ = 1: Aus 3ρ + 2 ≤ 13 folgt 3ρ ≤ 11, also ρ ≤ 3. Wäre ρ ≤ 2, so wäre dim D ≥ 6 − 2 − 2 = 2, bereits ausgeschlossen durch (K5) (so dass ρ = 3 sogar ohne Voraussetzung ρ ≥ 3 erzwungen ist). Für ρ = 3 gilt 1 = 6 − 3 − 2 ≤ dim D ≤ 6 − 3 = 3; wegen (K5) bleibt exakt dim D = 1 (dim D = 0 ist durch die Untergrenze 1 ausgeschlossen). Für l gilt 5 = 3·3 + 2·1 − 6 ≤ l ≤ min(3·3 − 1, 7) = 7, also l ∈ {5, 6, 7}, und für h gilt ⌈(11 + l)/2⌉ ≤ h ≤ l + 3:
  - l = 5: 8 ≤ h ≤ 8 ⇒ (3, 5, 8, 1);
  - l = 6: 9 ≤ h ≤ 9 ⇒ (3, 6, 9, 1);
  - l = 7: 9 ≤ h ≤ 10 ⇒ (3, 7, 9, 1) und (3, 7, 10, 1).

**[hergeleitet]** Damit sind die vier Profile mit dim D = 1 exakt und vollständig der Rest für m = 6.

**[hergeleitet]** Vollständige Fallprüfung für m = 7 (m + 1 = 8, m + 7 = 14, m − 5 = 2): Nach (K5) und dem übernommenen Ausschluss von dim D = m − 5 = 2 für m ≥ 7 ist dim D ≥ 2 insgesamt unmöglich (es verbleibt nur dim D ≤ 1).
- Fall δ = 0: Aus 3ρ ≤ 14 folgt ρ ≤ 4, also dim D = 7 − ρ ≥ 3 > 2 = m − 5, ausgeschlossen durch (K5).
- Fall δ = 1: Aus 3ρ + 2 ≤ 14 folgt 3ρ ≤ 12, also ρ ≤ 4. Für ρ ≤ 2 wäre dim D ≥ 7 − 2 − 2 = 3 > 2, ausgeschlossen durch (K5). Für ρ = 3 gilt dim D ≥ 7 − 3 − 2 = 2; mit (K5) folgt dim D = 2 = m − 5, ausgeschlossen (Gleichheitsfall). Für ρ = 4 gilt 1 = 7 − 4 − 2 ≤ dim D ≤ 7 − 4 = 3, also dim D ∈ {1, 2, 3}; (K5) schließt dim D = 3 aus, der Ausschluss von dim D = m − 5 schließt dim D = 2 aus, sodass exakt dim D = 1 verbleibt. Für l gilt 8 = 3·4 + 2·1 − 6 ≤ l ≤ min(3·4 − 1, 8) = 8, also l = 8, und für h gilt ⌈(12 + 8 + 2)/2⌉ = 11 ≤ h ≤ 8 + 3 = 11, also h = 11: einzig das Profil (4, 8, 11, 1) mit dim D = 1.

**[hergeleitet]** Damit sind die fünf Profile bei m = 6 und m = 7 exakt der vollständige Rest (mit 6·6 + 1 = 37 und 6·7 + 1 = 43 folgen relativ zu Yangs Satz 2 und den übernommenen Ausschlüssen R_K(⟨4, 2, 6⟩) ≥ 38 und R_K(⟨4, 2, 7⟩) ≥ 44).

## 5. Übersicht

**[hergeleitet]** Zusammenfassung der Einzelurteile:

| Punkt | Prüfgegenstand | Urteil | Begründung (Kurzfassung) |
|---|---|---|---|
| 1 | §2.1: Lemma (Qmin), dim Σ_i f_i(U_*) ≥ 10 − m (auch char 2) | trägt | Q_frak ⊆ ker W hat Dimension 10 aus (QS) (auch char 2); vier Basisprodukte liegen in J, sechs erzeugen Σ_i f_i(U_*); dim(q_proj(Q_frak)) = 10 − dim(Q_frak ∩ J) ≥ 10 − m |
| 2 | §3: vier Profile bei m = 6 inkl. Basiswechsel in §3.2 | trägt | (3,5,8,1): t = 1, U_* ⊆ M, Bildspann ≤ dim I = 3 < 4; (3,6,9,1), (3,7,9,1), (3,7,10,1): Basiswechsel x'_3 = x_2 + λ x_3 (λ ≠ 0) erhält D, N_U, T, K_C, U_*, Σ f_i(U_*), (C), (MP) und gibt Bildspann ≤ dim T_I = 1 < 4 |
| 3 | §4: (SI) und Ausschluss von (4, 8, 11, 1) bei m = 7 | trägt | t = 2, h = 2ρ + δ + t erzwingt S_H = im H̃ ∩ ker Π; für p ∈ K_C liefert H̃(0,0,p) ∈ S_H mit Z_i = 0 die Gleichung −C_2 A_3 p + C_3 A_2 p = 0 in R_2 ⊕ R_3, also A_i(K_C) ⊆ K_C (auch char 2); damit Σ f_i(U_*) ⊆ f_1(K_C), Dimension ≤ 2 < 3 |
| 4 | Lesenotiz: Kettenschluss für m = 6 und m = 7 | trägt | Vollständige Fallunterscheidung über δ ∈ {0, 1} und ρ ergibt exakt die vier Profile bei m = 6 und das eine Profil bei m = 7, jeweils mit dim D = 1 |

**[offen]** Geltungsvorbehalt: Alle Urteile gelten relativ zu den übernommenen Eingängen (SN), (Sy), (QS), (1), (S), (S_t), (MP), Yangs Satz 2 sowie den im Kettenschluss übernommenen Ausschlüssen δ ≤ 1, (K5) und dim D ≠ m − 5 für m ≥ 7 am Lesestand `812e67dc8389bf00db2baaf5bc69b83a1ddfa413`.
