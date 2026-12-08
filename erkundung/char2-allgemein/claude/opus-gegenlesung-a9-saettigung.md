Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-saettigung.md` (A₉, u_Ω = 7, Charakteristik 2)

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` (kurz SÄ). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-saettigung.md`.

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. (S1)–(S3) | trägt | keine; Unabhängigkeit, c_s ≠ 0 und (S2) folgen aus der Invertierbarkeit der 3×3-Matrix (c_s P_s(·)), (S3) ist die Gleichung βq+p = P⊗Th in Charakteristik 2 |
| 2. Typen I–III, (S4)–(S6) | trägt | Fallunterscheidung vollständig; Matrizen und (S6) symbolisch nachgerechnet; Nichtkommutativität sogar direkt: Eintrag (1,1) von [T,N] ist βt+v ≠ 0. Präzisierung: (G8) gilt an Typ II in der Linkszeilenform η(g₁T+g₂N) = ((β+γ)g₁+βγg₂)η, nicht über einen gemeinsamen rechten Eigenvektor |
| 3. (S7)–(S9) | trägt | (S7) benutzt stillschweigend die Normierung a_{L,0} = 1 aus C2–C3 (q_L = π₀z_L = λ_L a_L⊗ν_L); bitte ausdrücklich nennen |
| 4. (S10)–(S12) | trägt | keine; Monomliste von (S10) und Koeffizientenvergleich des Determinantentests symbolisch nachgerechnet |
| 5. (S13)–(S15), Zusatz §2.2 | trägt | keine; im Zusatz wird l = g₁+g₂A statt r(βI+A) benutzt, weil r(βI+A) dort wegen rA = βr null ist. Das ist richtig, sollte aber gesagt werden |
| 6. Zählung (S16)–(S18) | trägt | keine; Kapazität ≤ 4 an der Viererklasse und ≤ 4 Stellen an Q richtig (an einem Einerblock Q sogar ≤ 2, ohne Einfluss auf das Ergebnis); b ≥ 5 bzw. b ≥ 6, mindestens zwei Typ-III-Blöcke und Υ_P\|G_P nichtskalar folgen |
| 7. (S19), (S20), §4 | trägt | keine; (S20) einschließlich der Ableitung in Charakteristik 2 nachgerechnet; §4 gibt sogar mindestens sieben nichtgute Klassen, falls β₀ gesättigt ist (SÄ sagt mindestens sechs, das ist richtig, aber nicht scharf) |

**hergeleitet (Prosa)** — Gesamturteil: Die Herleitung trägt im gemeinsamen SC/FE-Rahmen und unter den übernommenen Eingängen (Sätze A und B, (G1)–(G7), C2–C16). Ich habe keinen Rechen- oder Schlussfehler gefunden. Die Korrekturen in der Tabelle betreffen Darstellung und eine stillschweigende Normierung. Der Ausschluss des skalaren Υ-Falls für das Profil 10×(1,3)+1×(1,4) ist nur so belastbar wie diese Eingänge. Die nichtskalare Restfrage in SÄ §5 bleibt offen, wie SÄ selbst sagt.

## 0. Lesestand

**übernommen (Quelle)** — Gelesen auf `main` bei `a8bf282c6adde739b29b7a9adb5c4d531b5199a2`:

| Datei | Blob-SHA | Umfang |
|---|---|---|
| `CLAUDE.md` | `a50ce44b9114b81d01f26ba003c4298376d18aed` | ganz (eingeblendet) |
| `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-saettigung.md` | `87c0abc66e8e22eef6c9b3c263fcdb998682834d` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` | `026c8970021446e595dd2b32d5dc31be536c565b` | ganz |
| `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9.md` | `5e6a84342bad7e80c04e8821693cb99d847af1b2` | §1 (ganz), §3–§6 |
| `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` | `b8ede3f5482e1b877c857161c2857d42aac18402` | ganz |
| `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` | `d4f2451e9edb890d0c46014a56a4eabbe23e25d6` | §0 bis (C18) |

**hergeleitet (Prosa)** — Offenlegung: Von der Gegenlesung habe ich mehr gelesen als §1.4–1.6 und §6, nämlich §1.1–1.3 und §3–§5. Von Fable habe ich auch §6–§7 gelesen. Beides lag im Ausgabefenster derselben Leseaufrufe. Ein Verzeichnislisting von `erkundung/char2-allgemein/claude/` zeigte die Dateinamen `pruefung-*.md`. Keine dieser Dateien wurde geöffnet, ebenso wenig `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md` und `erkundung/begleitchat-uebergabe.md`. Die Commit-Betreffzeile der letzten Änderung an SÄ war sichtbar („zweiter Fable-Lauf zu S“). Ich habe sie nicht als mathematischen Eingang benutzt. Kein Fremdmodell, kein Subagent. Ein Rechenblock mit `python3 -I -B` (sympy), Laufzeit unter einer Minute, Code und Rohausgabe im Anhang.

**übernommen (Quelle)** — Bezeichnungen wie in SÄ §0: dim V = 17, W = F³⊗F³, X_P = P²⊗G_P, P₀ = 1, π₀(P²⊗h) = P⊗h, π_j(P²⊗h) = P_j P⊗h, M(x,y) = x²I+xyT+y²N, Bz_s = (q_s, βq_s+p_s, βp_s) für s ∈ Y_β, Bv_L = (0,q_L,p_L), q_L = λ_L a_L⊗ν_L, p_L = λ_L b_L⊗ν_L.

## 1. Kontrollpunkt 1: (S1)–(S3)

**übernommen (Quelle)** — (G4) der Gegenlesung: für alle X ∈ F^{3×2} gilt (X(1,β)ᵀ)⊗χ = Σ_{s∈Y_β} ⟨P_s, X(1,β)ᵀ⟩ c_s Γ_s mit c_s = χ(βq_s+p_s).

**hergeleitet (Prosa)** — Da X(1,β)ᵀ ganz F³ durchläuft, ist das (S1). Schreibe C: F³ → F³, u ↦ (c_s P_s(u))_s, und J: F³ → F^{3×9}, e_s ↦ Γ_s. (S1) lautet JC = R mit R(u) = u⊗χ. R ist injektiv, weil χ ≠ 0. Also ist C injektiv, als 3×3-Matrix invertierbar. Ihre Zeilen sind c_s P_sᵀ. Daher sind alle c_s ≠ 0 und die drei P_s linear unabhängig. Mit P₀ = 1 sind das drei verschiedene, nicht kollineare Blockpunkte, und kein Block trägt zwei β-Stellen. Aus J = RC⁻¹ und C⁻¹e_i = c_i⁻¹D_i (⟨P_j, D_i⟩ = δ_ij) folgt Γ_i = c_i⁻¹ D_i⊗χ. Das ist (S2), zwingend und eindeutig.

**hergeleitet (Prosa)** — (S3): Für z_i = P_i²⊗h_i ist q_i = P_i⊗h_i und π₀Tz_i = P_i⊗T h_i = βq_i + p_i. Also p_i = P_i⊗(βI+T)h_i, und in Charakteristik 2 ist βq_i+p_i = P_i⊗T h_i. Damit c_i = χ(P_i⊗T h_i) = η_i(T_i h_i), denn T_i h_i ∈ G_{P_i}. Die Nullzeilengleichung η_P M_P(β,1) = 0 folgt aus χπ₀M(β,1) = 0 durch Einschränkung auf X_P. Außerhalb des Dreiecks ist M_P(β,1) invertierbar, weil die Begleitmatrix diagonalisierbar ist und dort keine β-Stelle liegt. Im Dreieck ist die lokale Nullität eins, die linke also auch. (S3) ist richtig.

**hergeleitet (Prosa)** — Die Bemerkung zu (G7) stimmt: Einsetzen von (S2) in (G7) gibt g_β⊗χ = Σ g_β(P_i)D_i⊗χ, also nur die Entwicklung von g_β in der Dualbasis, ohne neue Inzidenz.

**Urteil: trägt.**

## 2. Kontrollpunkt 2: Typen I–III

**hergeleitet (Prosa)** — Vollständigkeit: Ein Block hat dim G_P ∈ {1,2}. Bei dim 1 sind T_P, N_P Skalare (Typ I). Bei dim 2 ist die linke Nullzeile η von M_P(β,1) eindimensional. Entweder ist sie linker Eigenvektor von T_P (Typ II) oder nicht (Typ III). Weitere Fälle gibt es nicht.

**hergeleitet (Prosa)** — Typ I: Die 2×2-Begleitmatrix von X²+tX+n ist diagonalisierbar. Bei doppelter Wurzel wäre sie nicht skalar, also nicht diagonalisierbar. Daher zwei verschiedene F-rationale Wurzeln β, γ mit t = β+γ ≠ 0 und n = βγ. Das stimmt.

**hergeleitet (Prosa)** — Typ II: In der Basis (h/η(h), Kernvektor von η) ist die erste Zeile von T gleich (t,0) und die von N gleich (β²+βt)(1,0) = βγ(1,0). Aus M(β,1)h = 0 folgt die erste Spalte von N. Die Rechnung im Anhang bestätigt: M(β,1) = diag(0, Q(β)) und det M(X,1) = (X+β)(X+γ)Q(X). Ferner gilt M(γ,1) = [[0,0],[(β+γ)r, Q(γ)]]. Eine doppelte Wurzel δ von Q mit δ ∉ {β,γ} hat Rang M(δ,1) ≥ 1, weil der Eintrag (1,1) gleich (δ+β)(δ+γ) ≠ 0 ist. Sie ist also nicht halbeinfach. Ist γ Wurzel von Q, verlangt die Halbeinfachheit M(γ,1) = 0, also r = 0. Die Aussagen in SÄ §1.3 zu Typ II sind damit richtig.

**hergeleitet (Prosa)** — Typ III: In der Basis dual zu (η, ηT) ist ηT = (0,1). Aus ηM(β,1) = 0 folgt ηN = β²η + βηT = (β², β). Das gibt die Matrizen in (S5). Die Rechnung im Anhang gibt M(β,1) = [[0,0],[βt+v, β²+βu+w]], ηTh = c und die Kerngleichung aus (S5). Rang eins und c ≠ 0 erzwingen βt+v ≠ 0. (S6) stimmt als Polynomidentität. Der kubische Faktor hat bei β den Wert βt+v ≠ 0. Der Eintrag (1,2) von M(X,1) ist X+β. Deshalb hat jede andere Wurzel Rang mindestens eins und muss einfach sein. Nichtkommutativität: Das Argument in SÄ ist richtig. Direkter: Der Kommutator [T,N] hat den Eintrag (1,1) gleich βt+v, und der ist ungleich null.

**hergeleitet (Prosa)** — Präzisierung zu SÄ §1.3, letzter Absatz: (G8) ist in der Gegenlesung für einen gemeinsamen lokalen Eigenvektor formuliert. An Typ II mit r ≠ 0 ist h kein gemeinsamer rechter Eigenvektor. Die Gleichung (G8) gilt trotzdem: Ist Υ_P|G_P = ℓ(P)I, so gibt Anwenden von η von links ℓ(P) = (β+γ)g₁(P) + βγ g₂(P). Die Aussage zu Typ III (skalares U_i erzwingt g₁(P_i) = g₂(P_i) = 0) ist richtig. Ist g₂ ≠ 0, so ist N affin in T. Ist g₂ = 0 und g₁ ≠ 0, so ist T skalar. Beides gibt Kommutativität.

**Urteil: trägt** (mit der Präzisierung zu (G8)).

## 3. Kontrollpunkt 3: (S7)–(S9)

**übernommen (Quelle)** — C2–C3: Für Ω-Stellen ist z_L = a_L⊗q_L mit a_{L,0} = 1 (A₀ = I, Bz = (q, b₀q+p, b₀p)). Ferner Tz_L = b_L⊗q_L + a_L⊗p_L und Nz_L = b_L⊗p_L in Charakteristik 2, mit π_j = π₀A_j.

**hergeleitet (Prosa)** — Daraus folgt π_j z_L = a_{L,j} q_L, π_j Tz_L = b_{L,j} q_L + a_{L,j} p_L und π_j Nz_L = b_{L,j} p_L. Anwenden von χ und (G1), also χ(p_L) = βd_L, gibt die Vektoren a_L d_L, (b_L+βa_L)d_L und βb_L d_L. Auf der Blockseite gilt χπ_j(P²⊗g) = P_j η_P(g), und η_P verschwindet außerhalb des Dreiecks. Der Vektor ist daher Σ_i P_i η_i(pr_{P_i}·). Koeffizientenvergleich in der Basis P_i gibt (S7). Die Normierung a_{L,0} = 1 wird dabei gebraucht. SÄ nennt sie nicht; sie steckt in q_L = π₀z_L. Ich empfehle, sie ausdrücklich zu nennen.

**hergeleitet (Prosa)** — (S8): An einer gemeinsamen Zeile ist η_iT_i = t_iη_i. Die zweite Zeile von (S7) wird zu t_iD_i(a_L)d_L = D_i(b_L+βa_L)d_L. Für d_L ≠ 0 folgt D_i(b_L) = (β+t_i)D_i(a_L). Die dritte Zeile ist damit verträglich (ηN = βγη). Richtig.

**hergeleitet (Prosa)** — (S9): Für n = a×b und einen Kovektor w gilt (a×b)×w = b·w(a) + a·w(b) in Charakteristik 2 (Anhang, symbolisch). Mit w = χ^{ν_L} ist w(b_L) = χ(p_L)/λ_L = β w(a_L). Also C_χ(n_L) = w(a_L)(βa_L+b_L). Weil a_L, b_L unabhängig sind, ist C_χ(n_L) ≠ 0 genau dann, wenn w(a_L) = d_L/λ_L ≠ 0, also wenn L aktiv ist. Ein Wechsel der Volumenform oder der Normierung von n_L ändert nur nichtnullige Faktoren. Richtig.

**Urteil: trägt** (Normierung a_{L,0} = 1 nennen).

## 4. Kontrollpunkt 4: (S10)–(S12)

**hergeleitet (Prosa)** — (S10)(i): l(C_χ(n)) = det(n, χ^{n^[2]}, l) bis auf einen Volumenfaktor, also eine ternäre Kubik. Verschwindet sie an den zehn kubisch unisolventen Normalen, verschwindet sie identisch. Mit l = e₃* ist sie n₁w₂ + n₂w₁ mit w_k = Σ_j χ_{kj}n_j². Die Anhangsrechnung zeigt sechs verschiedene Monome mit den Koeffizienten χ_{0j}, χ_{1j} (Indizes ab null), jedes genau einmal. Also verschwinden die beiden Zeilen, und im χ ⊆ Fl. Daraus folgt (S10). Ohne aktive Gerade ginge das für jedes l, also χ = 0. Richtig.

**hergeleitet (Prosa)** — (S10)(ii): Für χ = r⊗t ist C_χ(n) = t(n^[2])·(n×r). Über dem algebraischen Abschluss ist t(n^[2]) = τ(n)². Die zehn Normalen bleiben dort kubisch unisolvent. Höchstens vier liegen auf einer Geraden: Fünf wären auf binären Kubiken abhängig. Höchstens eine fällt mit [r] zusammen. Also sind mindestens fünf aktiv. Konsistenz mit (S9): Für t(ν) ≠ 0 ist r(b) = βr(a), also n×r = r(a)(βa+b). Damit gilt n ∝ r genau dann, wenn r(a) = 0. Richtig.

**hergeleitet (Prosa)** — (S11), (S12): Mit AP_i = γ_iP_i gibt (S8) b_L = Aa_L für aktive L. Für χ = r⊗t ist l = r(βI+A) ≠ 0, weil β+γ_i ≠ 0. Aktiv bedeutet r(a_L)t(ν_L) ≠ 0. Aus (G1) folgt r(b_L) = βr(a_L), also l(a_L) = 0. Die drei Kovektoren n_L, n_LA, l verschwinden alle auf a_L, also ist Q_A(n_L) = 0. Bei n = r ist die dritte Zeile rA+βr, und die Determinante ist null (Anhang). Die übrigen inaktiven Normalen liegen auf τ = 0. Also verschwindet τQ_A an allen zehn Normalen und damit identisch. Da τ ≠ 0, ist Q_A = 0.

**hergeleitet (Prosa)** — Determinantentest: Mit l = e₃* hat det(n, nA, l) die Monomkoeffizienten A₁₂, A₂₁, A₃₁, A₃₂ und A₁₁+A₂₂ (Anhang). Die Determinante verschwindet also genau dann identisch, wenn A = αI + v·l. Die Rückrichtung ist ebenfalls nachgerechnet. Ein solches A ist auf ker l skalar. Aktive a_L liegen in ker l, also b_L = αa_L, ein Widerspruch zum Rang zwei. (S12) ist richtig und braucht weder skalare Υ noch Rang X₀ = 2.

**Urteil: trägt.**

## 5. Kontrollpunkt 5: (S13)–(S15)

**hergeleitet (Prosa)** — (S13): Für l = (g₁+g₂A)(βI+A)⁻¹ und aktive L gilt l(C_χ(n_L)) = w(a_L)(g₁(a_L)+g₂(Aa_L)) = w(a_L)(g₁(a_L)+g₂(b_L)) = 0 nach Satz A. Bei inaktiven L ist C = 0. Nach (S12) ist Rang χ ≥ 2, nach (S10) also l = 0. Auswerten an P_i gibt (S13). Richtig.

**hergeleitet (Prosa)** — Zusatz in SÄ §2.2 (genau eine nichtgemeinsame Zeile, Rang eins): Die dritte Zeile von A ist durch rA = βr eindeutig bestimmt, weil r(P_k) ≠ 0 ist (η_k = r(P_k)·t|G ≠ 0). Für aktive L hat b_L − Aa_L verschwindende D_i-Komponenten für i ≠ k. Außerdem gilt r(b_L − Aa_L) = βr(a_L) − βr(a_L) = 0. Also b_L = Aa_L. SÄ nimmt hier l = g₁+g₂A. Das ist nötig, denn r(βI+A) ist jetzt null. Mit diesem l gilt l(a_L) = 0 für aktive L (Satz A) und det(r, rA, l) = det(r, βr, l) = 0. Der Schluss auf g₁+g₂A = 0 ist richtig. Den Wechsel von l sollte SÄ ausdrücklich nennen.

**hergeleitet (Prosa)** — (S15): Für P_i ≠ Q mit gemeinsamer Zeile ist l(P_i)D_i(βa+b) = (g₁(P_i)+γ_ig₂(P_i))D_i(a) = g₁(P_i)D_i(a) + g₂(P_i)D_i(b). Für P_i = Q verschwinden beide Seiten wegen g₁(Q) = g₂(Q) = 0. Summiert ergibt das g₁(a_L)+g₂(b_L) = 0. Die Fallunterscheidung nach Rang χ ist vollständig. Bei Rang ≥ 2 greift (S10). Bei Rang eins mit Q im Dreieck ist l ∈ Fr, l(Q) = 0 und r(Q) ≠ 0, also l = 0. Bei Rang eins ohne Q sind alle Zeilen gemeinsam, und (S12) schließt das aus. Die Skalarform von Υ wird nicht benutzt. Richtig.

**Urteil: trägt.**

## 6. Kontrollpunkt 6: Zählung (S16)–(S18)

**hergeleitet (Prosa)** — Partner: Für eine gemeinsame Zeile η mit ηT = tη, ηN = βγη und γ = β+t gilt ηM(γ,1) = γ(γ+t+β)η = 0 (Anhang, Typ II). Also ist γ ≠ β lokaler Eigenwert an P, und es gibt dort eine γ-Stelle. Im Profil 10×(1,3)+1×(1,4) ist Σm = 34. Alle Stellen liegen also in den elf Klassen, und γ ist gesättigt oder gleich β_*. Ist γ gesättigt, so ist seine lokale Nullzeile eindimensional und enthält η. Sie ist also gemeinsam mit Partner β. Zwei gute Klassen β ≠ γ an P ≠ Q geben g_γ(P) = g_β(P) = 0, also P = Q. Richtig.

**hergeleitet (Prosa)** — Kapazität: An einer gesättigten Zielstelle ist die Nullzeile eindeutig, ihr T-Eigenwert legt den Ursprung fest. Höchstens ein Ursprung, und nur bei gemeinsamer Zielzeile. Eine nichtgute Klasse hat an einem Punkt ≠ Q eine nichtgemeinsame Zeile, also höchstens zwei Zielplätze. Viererklasse: An einem Block mit lokaler β_*-Vielfachheit eins gilt dieselbe Eindeutigkeit. Bei Vielfachheit zwei liegen am Block nur 4−2 = 2 weitere Stellen. Jeder Ursprung ist eine solche Stelle. Höchstens zwei Ursprünge also, insgesamt höchstens Σ_P m_P(β_*) = 4. An Q liegen höchstens 2·dim G_Q ≤ 4 Stellen. An einem Einerblock Q sind es nur zwei; das verschärft, ändert aber nichts. Ursprünge liegen nur an Punkten ≠ Q, Ziele am selben Punkt. Die Abbildung Ursprung → Ziel ist injektiv.

**hergeleitet (Prosa)** — Ungleichungen: 3(10−b)−4 ≤ 2b+4 gibt 5b ≥ 22, also b ≥ 5. Ohne Q-Block: 3(10−b) ≤ 2b+4 gibt 5b ≥ 26, also b ≥ 6 (Anhang, Aufzählung). Jede nichtgute Klasse hat eine nichtgemeinsame Zeile an P ≠ Q. Typ I und II sind gemeinsam, also ist sie vom Typ III. Ein Zweierblock trägt vier Stellen verschiedener Eigenwerte, also höchstens vier Klassen. ⌈5/4⌉ = 2 Blöcke. An P ≠ Q sind g₁(P), g₂(P) nicht beide null. Wäre Υ_P|G_P skalar, kommutierten T_P und N_P (Kontrollpunkt 2), ein Widerspruch. (S18) und der Ausschluss des skalaren Υ-Falls für dieses Profil bei Rang X₀ = 2 folgen. Die Aussage ist unabhängig von ρ.

**Urteil: trägt.**

## 7. Kontrollpunkt 7: (S19), (S20), §4

**hergeleitet (Prosa)** — (S19): R = (u ↦ u⊗χ_*) ist injektiv, also ist C: F³ → F⁴ injektiv vom Rang drei. Die Zeilen c_sP_sᵀ spannen F³*. Also gibt es mindestens drei Stellen mit c_s ≠ 0, nicht kollinear. Die Lösungsmenge von JC = R ist RC⁻ + {J : J|_{im C} = 0} = RC⁻ + {Δ⊗α}. Richtig.

**hergeleitet (Prosa)** — (S20): Die sieben gewählten v_j und k sind eine Basis von V_∞: Bv_j = (0,q_j,p_j) sind unabhängig und Bk = 0. Die Vektoren xv_j+ẑ_j und k spannen 𝒦(x,1). B bildet sie auf eine Basis von ι(U') ab, mit Kern Fk ⊆ 𝒦. π₀M(x,1)(xv+ẑ) verschwindet als Polynom in x. Daher liegt jeder Koeffizient in V_∞, und 𝒟(x) ist eine Polynommatrix in dieser Basis. Leitkoeffizientenmatrix [v₁,…,v₇,k] = I, also monisch vom Grad 23. Nach (G3) ist der Korang bei β gleich m_β−δ_β: zwei an den gesättigten Klassen, drei an β_*. Ein Korang r gibt den Teiler (x+β)^r. 10·2+3 = 23 erzwingt (S20). Die Ableitung ist in Charakteristik 2 (x+β_*)·S² ↦ S² mit S = ∏(x+β) (Anhang, symbolisch an vier Faktoren). E_β∩Fk = 0, weil π₀z_i = P_i⊗h_i unabhängig sind. Die Ebene Σc_ix_i = 0 ist genau 𝒦∩E_β: Notwendig wegen f_{β,χ}|_{U'} = 0. Hinreichend wegen (U')^⊥ = ⊕A_γ, weil f_γ für γ ≠ β ohnehin Π_β annulliert, und wegen k ∈ 𝒦. Richtig.

**hergeleitet (Prosa)** — §4 (Rang X₀ = 1): g₁ = c·g, g₂ = d·g mit g ≠ 0. Der Nullort ist die Gerade Q₀ = {g = 0}, und g_β = (c+βd)g verschwindet höchstens für β₀ = c/d. Das Analogon von (S15) überträgt sich wörtlich. Punkte auf Q₀ tragen auf beiden Seiten null bei. Bei Rang eins mit einem Dreieckspunkt auf Q₀ ist l = 0. Ohne einen solchen Punkt greift (S12). An einem gemeinsamen Punkt P ∉ Q₀ folgt (c+γd)g(P) = 0, also γ = β₀. Ist β₀ gesättigt, ist es selbst nicht gut. Jede gute Klasse braucht einen eigenen Zielplatz in β₀, höchstens m_{β₀} ≤ 4. Höchstens vier gute Klassen, also mindestens sechs nichtgute. Ist β₀ gesättigt, sind es höchstens drei gute unter den neun übrigen und damit mindestens sieben nichtgute. Ohne β₀ sind alle zehn nichtgut. ⌈6/4⌉ = 2, ⌈10/4⌉ = 3. An P ∉ Q₀ ist (g₁(P),g₂(P)) = g(P)(c,d) ≠ 0, also ist Υ_P|G_P an jedem Typ-III-Block nichtskalar. Richtig.

**Urteil: trägt.**

## 8. Nebenbemerkungen

**hergeleitet (Prosa)** — Darstellung: In SÄ sind Buchstaben doppelt belegt. Q steht für den Nullpunkt von g₁, g₂ und für das Polynom Q(X) bei Typ II. t steht für den T-Eigenwert, für den Eintrag in (S5) und für den Faktor von χ = r⊗t. a steht für a_L und für die Koordinate von h in (S5). u, v, w kommen in (S5) und (S14) vor, l als Linearform in mehreren Bedeutungen. Mathematisch entsteht daraus kein Fehler, das Lesen wird aber erschwert.

**hergeleitet (Prosa)** — Reichweite: SÄ übernimmt die Sätze A und B, (G1)–(G7) und C2–C16. Diese Gegenlesung prüft sie nicht erneut. Der Ausschluss des skalaren Υ-Falls hängt an ihnen.

**offen** — Die in SÄ §5 genannte Restfrage bleibt offen: ob das System mit mindestens zwei nichtkommutierenden Typ-III-Zweierblöcken außerhalb Q (bzw. Q₀) realisierbar ist. Die Gegenlesung liefert dazu nichts Neues.

## Anhang: Code und Rohausgabe

Aufruf: `python3 -I -B kontrolle_saettigung.py` (sympy 1.14.0).

```python
# Symbolic checks for chatgpt-a9-saettigung.md (characteristic 2).
# All polynomial identities are computed over Z and reduced mod 2.
import itertools
from sympy import symbols, Matrix, expand, Poly, eye, zeros

def mod2(e, gens):
    p = Poly(expand(e), *gens)
    return Poly({m: c % 2 for m, c in p.terms() if c % 2}, *gens).as_expr() if any(c % 2 for _, c in p.terms()) else 0

X, be, ga, t, r, s, n, u, v, w, a, c = symbols('X beta gamma t r s n u v w a c')
G = (X, be, ga, t, r, s, n, u, v, w, a, c)

def M(T, N, x):
    return x**2 * eye(2) + x * T + N

print("== Typ II (S4) ==")
T2 = Matrix([[be + ga, 0], [r, s]])          # t = beta + gamma
N2 = Matrix([[be * ga, 0], [be * r, n]])
eta = Matrix([[1, 0]])
print("eta*M(beta,1) =", [mod2(e, G) for e in eta * M(T2, N2, be)])
print("eta*M(gamma,1) (partner) =", [mod2(e, G) for e in eta * M(T2, N2, ga)])
print("M(beta,1) =", [mod2(e, G) for e in M(T2, N2, be)])
print("M(gamma,1) =", [mod2(e, G) for e in M(T2, N2, ga)])
d2 = M(T2, N2, X).det()
print("det M(X,1) + (X+b)(X+g)(X^2+sX+n) =", mod2(d2 - (X + be) * (X + ga) * (X**2 + s * X + n), G))

print("== Typ III (S5),(S6) ==")
T3 = Matrix([[0, 1], [t, u]])
N3 = Matrix([[be**2, be], [v, w]])
print("eta*T =", list(eta * T3), " (eta, eta T) dual basis")
print("eta*M(beta,1) =", [mod2(e, G) for e in eta * M(T3, N3, be)])
Mb = M(T3, N3, be)
print("M(beta,1) =", [mod2(e, G) for e in Mb])
h = Matrix([a, c])
print("eta*T*h =", (eta * T3 * h)[0])
print("M(beta,1)h, 2nd entry =", mod2((Mb * h)[1], G))
d3 = M(T3, N3, X).det()
print("det M(X,1) + (S6) =", mod2(d3 - (X + be) * ((X + be) * (X**2 + u * X + w) + t * X + v), G))
cub = (X + be) * (X**2 + u * X + w) + t * X + v
print("cubic factor at X=beta =", mod2(cub.subs(X, be), G))
print("M(X,1)[0,1] =", mod2(M(T3, N3, X)[0, 1], G))
comm = T3 * N3 - N3 * T3
print("[T,N] =", [mod2(e, G) for e in comm])

print("== (S9) Vektorkubik ==")
a1, a2, b0, b1, b2 = symbols('a1 a2 b0 b1 b2')
w0, w1, w2 = symbols('w0 w1 w2')
H = (a1, a2, b0, b1, b2, w0, w1, w2, be)
av = Matrix([1, a1, a2]); bv = Matrix([b0, b1, b2]); wv = Matrix([w0, w1, w2])
nv = av.cross(bv)
lhs = nv.cross(wv)
wa = (wv.T * av)[0]; wb = (wv.T * bv)[0]
# n x w = b w(a) + a w(b) (char 2); with w(b)=beta w(a): = w(a)(beta a + b)
print("n x w + b w(a) + a w(b) =", [mod2(e, H) for e in lhs - bv * wa - av * wb])
print("difference to w(a)(beta a+b) equals a*(w(b)+beta w(a)):",
      [mod2(e, H) for e in lhs - wa * (be * av + bv) - av * (wb + be * wa)])

print("== Kubiktest (S10), l = e3 ==")
n1, n2, n3 = symbols('n1 n2 n3')
chi = Matrix(3, 3, lambda i, j: symbols(f'x{i}{j}'))
nn = Matrix([n1, n2, n3]); nsq = Matrix([n1**2, n2**2, n3**2])
wch = chi * nsq            # w_k = chi(e_k (x) n^[2])
expr = (nn.cross(wch))[2]
P = Poly(expand(expr), n1, n2, n3)
print("monomials -> coefficients:")
for m, co in sorted(P.terms()):
    print("  ", m, co)

print("== Determinantentest det(n, nA, l), l = e3 ==")
A = Matrix(3, 3, lambda i, j: symbols(f'A{i+1}{j+1}'))
row = nn.T
detq = Matrix.vstack(row, row * A, Matrix([[0, 0, 1]])).det()
P = Poly(expand(detq), n1, n2, n3)
for m, co in sorted(P.terms()):
    print("  ", m, co)
al, v1, v2, v3 = symbols('alpha v1 v2 v3')
Af = al * eye(3) + Matrix([v1, v2, v3]) * Matrix([[0, 0, 1]])
print("A = alpha I + v l gives det =", expand(Matrix.vstack(row, row * Af, Matrix([[0, 0, 1]])).det()))

print("== Rang eins, Quadrik bei n = r ==")
rr = Matrix([[symbols('r1'), symbols('r2'), symbols('r3')]])
print("det(r, rA, rA + beta r) =", expand(Matrix.vstack(rr, rr * A, rr * A + be * rr).det()))

print("== (S20) Ableitung in Char. 2 ==")
bs = symbols('c0 c1 c2 c3')
det = (X + bs[0])**3 * (X + bs[1])**2 * (X + bs[2])**2 * (X + bs[3])**2
der = det.diff(X)
target = (X + bs[0])**2 * (X + bs[1])**2 * (X + bs[2])**2 * (X + bs[3])**2
print("det' + prod(x+b)^2 mod 2 =", mod2(der - target, (X,) + bs))

print("== Zaehlung (S16),(S17), Par. 4 ==")
print("b with 3(10-b)-4 <= 2b+4:", [b for b in range(11) if 3 * (10 - b) - 4 <= 2 * b + 4])
print("b with 3(10-b)   <= 2b+4:", [b for b in range(11) if 3 * (10 - b) <= 2 * b + 4])
print("blocks needed ceil(b/4) for b=5,6,10:", [(-(-b // 4)) for b in (5, 6, 10)])
```

Rohausgabe:

```
== Typ II (S4) ==
eta*M(beta,1) = [0, 0]
eta*M(gamma,1) (partner) = [0, 0]
M(beta,1) = [0, 0, 0, beta**2 + beta*s + n]
M(gamma,1) = [0, 0, beta*r + gamma*r, gamma**2 + gamma*s + n]
det M(X,1) + (X+b)(X+g)(X^2+sX+n) = 0
== Typ III (S5),(S6) ==
eta*T = [0, 1]  (eta, eta T) dual basis
eta*M(beta,1) = [0, 0]
M(beta,1) = [0, 0, beta*t + v, beta**2 + beta*u + w]
eta*T*h = c
M(beta,1)h, 2nd entry = a*beta*t + a*v + beta**2*c + beta*c*u + c*w
det M(X,1) + (S6) = 0
cubic factor at X=beta = beta*t + v
M(X,1)[0,1] = X + beta
[T,N] = [beta*t + v, beta**2 + beta*u + w, beta**2*t + t*w + u*v, beta*t + v]
== (S9) Vektorkubik ==
n x w + b w(a) + a w(b) = [0, 0, 0]
difference to w(a)(beta a+b) equals a*(w(b)+beta w(a)): [0, 0, 0]
== Kubiktest (S10), l = e3 ==
monomials -> coefficients:
   (0, 1, 2) -x02
   (0, 3, 0) -x01
   (1, 0, 2) x12
   (1, 2, 0) x11
   (2, 1, 0) -x00
   (3, 0, 0) x10
== Determinantentest det(n, nA, l), l = e3 ==
   (0, 1, 1) -A31
   (0, 2, 0) -A21
   (1, 0, 1) A32
   (1, 1, 0) -A11 + A22
   (2, 0, 0) A12
A = alpha I + v l gives det = 0
== Rang eins, Quadrik bei n = r ==
det(r, rA, rA + beta r) = 0
== (S20) Ableitung in Char. 2 ==
det' + prod(x+b)^2 mod 2 = 0
== Zaehlung (S16),(S17), Par. 4 ==
b with 3(10-b)-4 <= 2b+4: [5, 6, 7, 8, 9, 10]
b with 3(10-b)   <= 2b+4: [6, 7, 8, 9, 10]
blocks needed ceil(b/4) for b=5,6,10: [2, 2, 3]
```

**hergeleitet (Prosa)** — Lesehinweis zur Rohausgabe: Die Kubik- und Determinantenkoeffizienten sind über ℤ ausgegeben. Die Vorzeichen spielen in Charakteristik 2 keine Rolle. Im Kubiktest sind die Indizes ab null gezählt; l = e₃* entspricht Index 2. Es verschwinden also die Zeilen 0 und 1 von χ.
