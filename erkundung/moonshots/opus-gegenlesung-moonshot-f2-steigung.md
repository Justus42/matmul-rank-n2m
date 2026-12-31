Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots zwei F₂-Moonshots zu Relationsstruktur und Steigung (212259/43405 und 16632/3401)

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/moonshots/auftrag-opus-gegenlesung-moonshot-f2-steigung.md`, Auftragsnummer `opus-gegenlesung-moonshot-f2-steigung`.
- **Lesestand:** `main` bei `ec99282e13e9e5fba8cf345d7bc59630808f4b2c` (Merge #2226). Der Auftrag und beide Gegenstände kamen mit `a00f6ea`, sie haben sich danach nicht geändert.
- **Gegenstände:**
  - `erkundung/moonshots/chatgpt-moonshot-f2-relationsfreiheit.md` mit Ordner (im Folgenden **Bericht I**);
  - `erkundung/moonshots/chatgpt-moonshot-f2-frobenius-kanalpreis.md` mit Ordner (**Bericht II**).
- **Gelesen:**
  - `CLAUDE.md`, `STATUS.md`, der Auftrag, beide Berichte ganz;
  - in den Ordnern `run.sh`, `SOURCES.md`, `newcheck.py`, `multicouple.py`, `verify.py` (Hauptteil) und `check.py` (Brent-Teil);
  - als Eingänge: `char2-allgemein/chatgpt-quadrikpreis-allgemein.md` ganz, `char2-allgemein/opus-gegenlesung-quadrikpreis.md` ganz, Lemma F in `a10-a12/opus-binaerer-schritt-m10-12.md` §§1–2;
  - für Teil 2: `lage-n2m.md` (Zeilen 40–170), `begleitchat-uebergabe.md` (Einträge ab 22.12.) und der Kopf von `moonshots/claude/fable-sechzehner-satz.md`.
- **Nicht gelesen:**
  - `PROTOKOLL.md` und `LOG.md`; der Auftrag liegt außerhalb der Stufen;
  - `versuche/`, weil ich keinen eigenen Ansatz beginne;
  - #1977 (Satz NS) und Fables Randtypsteigung im Wortlaut. Beide übernehme ich, wie der Auftrag sie nennt, über die Gegenlesung des Quadrikpreises.
- **Verbrauch:** Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean. Fünf Rechenblöcke, jeder unter einer Minute:
  1. beide `run.sh`;
  2. eine unabhängige Brent-Probe;
  3. die Zertifikate;
  4. die Zählung von U₀;
  5. die Brent-Probe der gespeicherten Zeugen.

  Die eigenen Skripte liegen nur im Notizordner der Sitzung, nicht im Repo.
- **Kennzeichnung:**
  - [H]: von mir Schritt für Schritt nachvollzogen oder hergeleitet;
  - [N]: von mir gerechnet oder neu ausgeführt;
  - [Ü]: übernommen aus der genannten Datei, von mir nicht neu hergeleitet;
  - [V]: vermutet.

  „Trägt“ heißt: Ich habe keinen Fehler gefunden. Das ist kein Status. Die Wörter „behauptet“ und „geprüft“ in Dots Berichten setzen keinen Status.

# Teil 1: Urteil

## 0. Übersicht

| Punkt | Urteil | Kern |
|---|---|---|
| (a) A1, A2 | **trägt** | (F) wird richtig über die Frobenius-Linearität ℓ(a)² = Σℓ_i²a_i² angewandt. (A1) ist exakt, weil x_i²P₁ formal direkt sind. Das Bild der xyz-Projektion auf ℛP₂ ist der Koeffizientenspann von ℛ und hat Rang 3ρ. |
| (b) B | **trägt** | Der Koszul-Schritt ist richtig und elementar. Die Hebung L ↦ L + xh landet in ℛ. (B2) bis (B4) und die Schranke für K₃/K₂P₁ folgen. |
| (c) C | **trägt** | Vollrang über A1 (Kreuzprodukt mit v gibt Koeffizientenrang ≤ 2), B1 und A2. Zeilenspann 8ρ + 3b₂ = 3K − ρ. |
| (d) D1–D3, Satz D | **trägt** | D2 über Θ-Injektivität und NS. Die Pivotzählung ist richtig: Jeder Punkt p ≠ 0 liegt auf genau drei der sieben binären Hyperebenen. |
| (e) QP1/QP2 vor η₀ | **trägt** | Beide stehen wörtlich in §3.2 und §3.3 des Quadrikpreises, vor dem Einsetzen von η₀ ≤ 3(u − ρ) − t. η₀ ≤ η gilt, weil b·E = a·E′ ∈ b·Za ∩ a·Zb. |
| (f) Satz P | **trägt** | Die lineare Hebung der alternierenden Differenz ist zulässig (Rechtsinverse von ψ, symmetrische Hebung). F = 0 auf den Matrizen w_i n_j folgt aus a·n = 0 und Σc_j n_j = b·n + b₀ a·n = 0. |
| (g) Satz M, Alt* | **trägt mit Präzisierung** | Die Moore-Normierung, die Kette W_j und τ ≥ 4B − 3P sind richtig. Alt* folgt. Präzisierung R: Alle Zeilen müssen in einem gemeinsamen Rahmen gelten (§7). |
| (h) QP2*, CV2, μ ≥ 2u − M | **trägt** | C_xy ⊆ xB_xy + yB_xy, xB ∩ yB ⊇ xyU. η = dim C_* ist GL₂-invariant. Für μ ist die Abbildung x ↦ x/(λλ′) ausgeschrieben, sie fehlt bei Dot. |
| (i) S1, 246er | **trägt mit Präzisierung** | S1 ist richtig. Der 246er ist ein echtes binäres Verfahren für ⟨3,2,32⟩ (unabhängige Brent-Probe). u = 3 ist rahmenfrei, ρ ≤ 2 folgt aus L ≤ 6. Für ρ ≥ 2 stütze ich mich auf Dots Konstruktion und Dots Rechnung. Der Zeuge trifft nur die unbedingte Aussage, denn r = 246 > 5m = 160. |
| (j) Prüferordner | **beide Läufe OK** | Rückgabecode 0, Laufzeit 1,2 s bzw. 1,6 s, Referenzvergleich OK, SHA256SUMS OK. Anders als im Auftrag angenommen laufen die meisten Generatoren in `run.sh` mit (§10). |

**Schlusszeile:** Relativ zu den gegengelesenen Eingängen tragen nach meinem Urteil **beide** Steigungen, 212259/43405 und 16632/3401. Dabei gilt die Präzisierung R. Lemma F bleibt wie in allen Vorgängern ein Erkundungseingang. Die stärkere Steigung 16632/3401 braucht Satz D nicht (§9).

## 1. Rahmen

[Ü] Ich übernehme die Bezeichnungen von Bericht I §1 und Bericht II §1:
- (B), Θ auf J³ injektiv, V = K′ ⊕ Θ(J³);
- Fables (P1), (P3) und der Paarraum 𝔻 mit D, u, μ und δ, wie in `opus-gegenlesung-quadrikpreis.md` §§1–2 nachvollzogen;
- NS aus #1977;
- Lemma F in der Form (F): J ⊗ span(x₀², x₁², x₂²) → V ist injektiv.

[H] Zwei Punkte zur Lesart, die beide Berichte stillschweigend benutzen:

- **J hängt nicht von λ ab.** Brent mit A = e_iψᵀ und B = w yᵀ gibt Γ₀(ℓ′_i J(y)) = (ψ·w) e_i yᵀ. Also ist Q(y) = J(y)/(ψ·w), und der Normierer kürzt sich. (F) gilt deshalb bei jeder Normierung mit λ ≠ 0: Man multipliziert Σ a_i² j_i = 0 mit λ² und verfährt wie in Lemma F. Nach Bericht I §1 überträgt sich (F) auf jede äußere Basis, weil a′_i² = Σ M_ji² a_j² und det(M_ji²) = (det M)². Das deckt sich mit der Ergänzung in der Gegenlesung des Quadrikpreises §2.3.
- **H hängt dagegen vom Normierer v ab.** Es ist H = {h : ℓ_i h/λ ∈ J}. Damit hängen auch n, ρ, K, g, d, e, D, μ und B von v ab. Nur die äußeren Zeilen 1 und 2 sind gleichgültig, weil H, U, 𝔻, D, μ, ψ und Ψ nur von span(a_i) und b₀ = (v·ℓ′)/λ abhängen. Das ist für (g) wichtig (§7).

## 2. (a) Satz A1 und Satz A2

**A1 [H].**
- Aus R = ℓh + ℓ′h′ mit ausgewertetem Nullwert folgt nach Multiplikation mit ℓ(a)ℓ′(a) die Gleichung ℓ(a)²·(ℓ′(a)h) + ℓ′(a)²·(ℓ(a)h′) = 0.
- Beide Klammern liegen in J, weil h, h′ ∈ H.
- In Charakteristik 2 ist ℓ(a)² = Σ_i ℓ_i² a_i². Also gibt (F) für jedes i: ℓ_i² j₁ + ℓ′_i² j₂ = 0.
- Die Vektoren (ℓ_i²) und (ℓ′_i²) sind unabhängig, denn jeder 2×2-Minor quadriert sich (Minor² ≠ 0, auch ohne Perfektheit). Daraus folgt j₁ = j₂ = 0.
- Injektivität von ℓ(a)· auf J: Aus ℓ(a)j = 0 folgt Σ ℓ_i² a_i² j = 0, also ℓ_i² j = 0 für jedes i, also j = 0.
- Damit ist h = h′ = 0.
- Der Rang-1-Fall geht ebenso.

Die Folgerung, dass ℛ ⊗ P_j → H ⊗ P_{j+1} injektiv ist, stimmt. ℛ → H, R ↦ [x₀]R, ist injektiv: Sonst hätte R Koeffizientenrang ≤ 2. Die Polynommatrix hat also bei (1, 0, 0) vollen Spaltenrang und damit auch über F(x).

**A2 und (A1) [H].**
- Die neun Monome von x₀²P₁ ⊕ x₁²P₁ ⊕ x₂²P₁ sind paarweise verschieden; es fehlt nur x₀x₁x₂. Die Zerlegung T = Σ x_i² L_i ist also eindeutig.
- Es ist L_i(a) = Σ_j a_j h_ij ∈ J. Aus Σ a_i² L_i(a) = 0 gibt (F) L_i(a) = 0, also L_i ∈ ℛ. Das ist (A1), mit Dimension 3ρ.
- Kern der xyz-Projektion auf ℛP₂ (Dimension 6ρ nach A1): Er ist ℛP₂ ∩ H⊗P₃,sq ⊆ K₃ ∩ H⊗P₃,sq = ℛ·span(x_i²) ⊆ ℛP₂. Der Kern hat also Dimension 3ρ, der Rang ist 3ρ.
- Bild: x₁x₂R liefert h₀, x₀x₂R liefert h₁, x₀x₁R liefert h₂; x_i²R liefert nichts. Das Bild ist also span{h_lj}.
- Daraus folgt (A2): Die 3ρ Vektoren h_lj sind unabhängig.

Insbesondere gilt 3ρ ≤ n. Die Gegenprobe 2 in Bericht I §6.2 (ρ = 2 bei n = 5) ist damit schon durch A2 ausgeschlossen, wie Dot schreibt.

## 3. (b) Satz B

**(B1) [H].** Sei Σ_i z(T_i)_i ∈ H_R.
- Die Kubik C = Σ x_i T_i liegt in K₃(H). Ihr xyz-Koeffizient ist genau Σ_i z(T_i)_i.
- Nach A2 gibt es B ∈ ℛP₂ mit demselben xyz-Koeffizienten. Mit (A1) folgt C + B ∈ ℛ·span(x_i²), also C ∈ ℛP₂.
- Dann ist C = Σ x_i S_i mit S_i ∈ ℛP₁, und U_i = T_i + S_i erfüllt formal Σ x_i U_i = 0.

Der Koszul-Schritt:
- Modulo x₀ ist x₁Ū₁ = x₂Ū₂ in F[x₁, x₂], ein faktorieller Ring. Also ist Ū₁ = x₂L̄₀ und Ū₂ = x₁L̄₀.
- Gehoben: U₁ = x₂L₀ + x₀L₂ und U₂ = x₁L₀ + x₀L₁. Einsetzen gibt x₀(U₀ + x₁L₂ + x₂L₁) = 0, also U = x × L. Das gilt in Charakteristik 2 ohne Vorzeichen und komponentenweise für Vektorkoeffizienten.

Auswerten:
- U_i(a) = 0, weil T_i und S_i in K₂ liegen. Also ist a × L(a) = 0.
- Weil a₀ = 1 überall nicht null ist, folgt L(a) = a·h mit h = L₀(a) ∈ J.
- Es ist a_i h = L_i(a) ∈ J, also h ∈ H.
- Mit L′ = L + xh bleibt x × L′ = x × L, und es gilt L′_i(a) = 0, also L′_i ∈ ℛ. Damit ist U_i ∈ ℛP₁ und T_i ∈ ℛP₁.

(B1) ist wohldefiniert, weil z(ℛP₁) ⊆ H_R³ (siehe §4). Der Schritt trägt.

**Folgerungen [H].**
- **(B2):** Es ist 3ρ + 3b₂ ≤ n, also 3K = 9ρ + 3b₂ ≤ n + 6ρ. Bei n − 3ρ ≤ 2 folgt b₂ = 0.
- **(B3):**
  - Ein Kernelement (T₀, T₁, T₂) von K₂ ⊗ P₁ → K₃ hat xyz-Koeffizient 0 ∈ H_R. Nach B1 liegen alle T_i in ℛP₁.
  - Der Kern von (ℛ⊗P₁)⊗P₁ → ℛ⊗P₂ hat Dimension 9ρ − 6ρ = 3ρ.
  - Also ist dim K₂P₁ = 3K − 3ρ.
  - K₂(H_R) = ℛP₁: z(T) ∈ H_R³, dann B1 auf (T, 0, 0).
  - K₃(H_R) = ℛP₂: Vertreter aus ℛP₂ abziehen, dann (A1).
- **(B4):** 9ρ − ρ = 8ρ, 18ρ − 3ρ = 15ρ und 30ρ − 6ρ = 24ρ.
- **Schranke dim K₃/K₂P₁ ≤ n − (3K − 6ρ):** Die Abbildung K₃ → H/(H_R + Σ_i z_i(K₂)) über den xyz-Koeffizienten hat den Kern K₂P₁. Der Rest liegt nach (A1) in ℛ·span(x_i²) ⊆ K₂P₁. Das Ziel hat Dimension n − 3ρ − 3b₂.

Diese Schranke hält Bericht II §6.1 an der Ecke als Gleichheit fest. Dort gilt dim C = 3m + d = 20457 und 10n − dim C = 2433 = 3K − 3ρ [N].

## 4. (c) Satz C

**Vollrang [H].**
- Nach (B) ist ΓΘ(j₀, j₁, j₂) die 3×m-Matrix mit den Zeilen Q⁻¹(j_i).
- Ist v ≠ 0 mit vᵀ·Matrix = 0, dann gilt v·(a × z) = a·(z × v) = 0.
- Die lineare Relation Σ_i x_i (z × v)_i hat Koeffizienten in H. Als Element von H ⊗ P₁ liegt sie in H ⊗ {Formen, die bei v verschwinden}, hat also Koeffizientenrang ≤ 2. A1 gibt z × v = 0, also z = v ⊗ h, Rang ≤ 1.
- **Fall T ∉ ℛP₁:** B1, angewandt auf (c₀T, c₁T, c₂T), gibt Rang 3 modulo H_R. Widerspruch.
- **Fall T = Σ_l ℓ_l R_l ∈ ℛP₁, T ≠ 0:**
  - Es ist z(T) = Σ_l w_l × h_l, mit w_l dem Koeffizientenvektor von ℓ_l.
  - Nach A2 sind die h_lj unabhängig. Der Rang ist also Σ_l rank[w_l]_× = 2·#{l : w_l ≠ 0} ≥ 2. Widerspruch.

**Zeilenspann [H].**
- Für ℓR ist a × (w × h) = w(a·h) − h(a·w) = ℓ(a)h, eine Identität über jedem kommutativen Ring.
- Die Zeilen von ℛP₁ spannen also H_R P₁ auf, mit dim = 9ρ − dim K₁(H_R) = 9ρ − ρ = 8ρ.
- Für die Quotientenquadriken T_k gilt: Liegt Σ_k v_k·(a × z(T_k)) = Σ_k a·(z(T_k) × v_k) in H_R P₁, dann entsteht nach Abzug einer Darstellung aus H_R ⊗ P₁ eine lineare Relation. Ihre Koeffizienten liegen in H_R. Also ist Σ_k z(T_k) × v_k ≡ 0 mod H_R.
- Nach B1 sind die 3b₂ Vektoren z(T_k)_i modulo H_R unabhängig. Die Koeffizientenmatrix jedes Blocks ist [v_k]_×, also v_k = 0.
- Damit ist der Zeilenspann 8ρ + 3b₂ = 3K − ρ.

## 5. (d) D1, D2, D3 und Satz D

**D1 [H].**
- dim Za = 3u − dim(Σ a_i U) = 3u − L. Der Kern von b· auf Za ist Za ∩ Zb. Also ist η ≤ dim b·Za = 3u − L − t.
- Es gilt b·Za ⊆ bU und a·Zb ⊆ aU, also η ≤ dim(aU ∩ bU) = 2L − M.
- Dafür braucht man dim bU = L. Es ist a_iU = λ⁻²(Aφ)_i U₀, und U₀ = ker Γ₀ ∩ F^Ω ist binär und rahmenfrei. Damit sind L(φ) und L(ψ) generische Ränge derselben in φ linearen Matrix. Für φ, ψ in der offenen Menge sind sie gleich.
- Das gilt auch im bewegten Rahmen: Der Rang ist skalierungsinvariant, und p + zq mit transzendentem z trifft jede Richtung von K² generisch.

**D2 [H].**
- φ^[2] = cφ + κψ mit κ ≠ 0, generisch. Es ist dieselbe Bedingung wie κ ≠ 0 in Lemma F.
- Weil A binär ist, gilt (Aφ)^[2] = Aφ^[2]. Also a_j² = (c a_j + κ b_j)/λ und λ·Frob(R) = κΘ(R).
- Für Σ_i ℓ_i λ Frob(R_i) ist die Γ₀-Ausgabe κ·ΓΘ(Σ_i a_i R_i).
- ΓΘ ist sogar auf ganz J³ injektiv. Aus Ausgabe null folgt Σ_i a_i h_{i,j} = 0 für jedes j, also Σ_i a_i Frob(R_i) = Σ_j a_j²(Σ_i a_i h_{i,j}) = 0. NS gibt R_i = 0.

Eine Einschränkung, die Dot nennt: Frob ist in der ursprünglichen binären Außenbasis zu nehmen. Das ist dort eingehalten. Bei einer nichtbinären Basis wäre Σ a_j² h_j nicht dasselbe Element.

**D3 [H].**
- Für jedes i ist span(ℓ_iU₀, ℓ′_iU₀) = span(A_i0U₀, A_i1U₀), weil (φ, ψ) invertierbar ist. Also ist dim B_all = M.
- Bφ = span ℓ_i ℱ₀ liegt in B_all, und Γ₀ ist darauf injektiv. Also gilt dim(B_all ∩ ker Γ₀) ≤ M − 3ρ.

**Satz D [H].**
- **Grundgrößen:** Auf Ω ist p_t = A_t c ≠ 0, weil A_t Rang 2 hat. Es gilt b_c ≤ L durch Spezialisierung des generischen Rangs und i_c ≤ M − 3ρ wegen B_c ⊆ B_all.
- **Dimensionen:** D_c und E_c sind die Bilder der dualen Abbildungen von U₀³ → F^Ω und U₀ × U₀³ → F^Ω. Ihre Dimensionen sind b_c und u + b_c − i_c. Der Kern der Projektion ist 1 ⊗ X₀ mit dim X₀ = u − i_c.
- **Träger von X₀:** Für binäres N ist p_t·N ∈ {0, 1}. Die N-Kontraktion gibt Σ_{p_t·N=1} c_t ξ_t = 0, also X₀ ⊆ span{ξ_t : p_t·N = 0}.
- **Rang der N-Kontraktion:** Mit einer Hilfsrichtung R ohne Nullstelle auf den p_t ist die R-Kontraktion von span{p_t ⊗ ξ_t : p_t·N = 0} surjektiv auf span{ξ_t : p_t·N = 0} ⊇ X₀. Dieser Teilraum liegt im Kern der N-Kontraktion. Also hat die N-Kontraktion Rang ≤ b_c − (u − i_c). Ihr Bild ist span{ξ_t : p_t·N = 1}, also der Rang der Einschränkung von U₀ auf S_N. Daraus folgt dim U_N ≥ 2u − b_c − i_c.
- **Pivotzählung:** Jeder Teilraum von U₀ hat seine Führungsstellen unter den Pivotstellen von U₀. Ein Teilraum mit Träger in Ω ∖ S_N hat also höchstens |Piv ∩ {p_t·N = 0}| Dimensionen. Für p ≠ 0 in F₂³ ist {N ≠ 0 : N·p = 0} ein zweidimensionaler Raum ohne Null, also genau drei Normalen. Damit Σ_N dim U_N ≤ 3u, also 7(2u − b_c − i_c) ≤ 3u und 7(b_c + i_c) ≥ 11u.
- **Schluss:** Mit b_c ≤ L und i_c ≤ M − 3ρ folgt (D).

[N] An den Zeugen aus dem Ordner ist (D) erfüllt, etwa bei (11, 87): 7·60 = 420 ≥ 88, und beim 246er: 84 ≥ 33. An Dots Ecke in Bericht I §7 gilt Gleichheit: 7·792 = 5544 = 11·504.

## 6. (e) QP1 und QP2 vor Einsetzen von η₀

[H] Beide Preise stehen so im Quadrikpreis.
- **§3.2:** K ≤ 6·codim H_* + 12t + (D − u) mit codim H_* ≤ χ + η₀ ≤ 2(D − u) + η₀. Das gibt 13(D − u) + 6η₀ + 12t.
- **§3.3:** K ≤ 6χ + (6u + 2t + 3η₀) + (D − u) ≤ 13(D − u) + 6u + 2t + 3η₀.
- Erst danach setzt der Quadrikpreis η₀ ≤ 3(u − ρ) − t ein. Beide Zwischenformen trägt die Gegenlesung des Quadrikpreises in §§3.1–3.2.

**Ersatz von η₀ durch η.** η₀ ist der Rang von h ↦ b·E(h) auf H_Y. Dort gilt E ∈ Za und E′ ∈ Zb, letzteres wegen b·E′ = 0 und E′ ∈ U³. Mit (2) des Quadrikpreises ist b·E = a·E′. Das Bild liegt also in b·Za ∩ a·Zb, und es gilt η₀ ≤ η.
- Beide Preise sind in η₀ monoton mit positivem Koeffizienten. QP1 und QP2 mit η tragen also.
- η ist unter der konstanten Basisänderung von §2.3 des Quadrikpreises invariant: Za und Zb gehen mit derselben Matrix mit.

## 7. (f) Satz P und (g) Satz M

**Detektion §2.1 [H].**
- Für eine beliebige volle Matrix T̃ mit Einträgen in H gilt (2): G + u_B = Σ_ij (a_i b_j + b_i a_j) T̃_ij = N·z(T), mit symmetrisierten Mischkoeffizienten. π(j_i) = Σ_j p_j(T̃_ij) hebt sich weg.
- Es ist G|Y = u_B|Y ∈ D₁|Y mit Dimension D − u.
- Aus G|Ω ∈ U und G|Y = 0 folgt G ∈ U ⊆ K′, also N·z ∈ K′ ∩ Θ(J³) = 0, also T = 0.

**Zerlegung (4), (5) [H].**
- (e_j, e′_j) ∈ 𝔻 mit δ = c_jψ|Ω habe ich nachgerechnet: b₀E₂ + E′₂ = (b₁ + a₁b₀)(p₀ + b₀h). Ebenso c₀ = b₀ + a₀b₀ = 0.
- Mit e₀ := 0 gilt p_j + b_j h = e_j + a_j ψ für alle j. Daraus folgt (5).
- Der Teil Σ_i a_i M₀ hat Rang ≤ 3μ.

**Satz P [H].**
- F(w_i n_j) = (Σ a_i w_i)(a·n) + Σ_i a_i E(w_i Σ_j c_j n_j) = 0. Jedes Argument c_j w_i n_j liegt in c_jΨ ⊆ δ(𝔻), also im Definitionsbereich der Sektion.
- Die Abbildung T_Ψ³ → Ψ ⊗ P₂, w ↦ (Σx_iw_i)(Σx_jn_j), ist injektiv: F[x] ist nullteilerfrei und n(t) ≠ 0.
- **Lineare Hebung:**
  - Wähle eine Sektion s von Sym: Ψ^{3×3} → Ψ ⊗ P₂, die auf dem 3τ-Raum die Matrix (w_i n_j) liefert, und setze sie linear fort.
  - Für T ∈ K₂(H) ist Δ = s(ψ(T)) − ψ(T^oben) symmetrisch mit Diagonale null, weil Sym(Δ) = 0 in Charakteristik 2.
  - Mit einer linearen Rechtsinversen ρ: Ψ → H von ψ|Ω ist Δ̃_ij = ρ(Δ_ij) wieder symmetrisch mit Diagonale null. Also ist Sym(Δ̃) = 0.
  - T̃ = T^oben + Δ̃ ist linear in T, hat Einträge in H, stellt T dar und hat die ψ-Matrix s(ψ(T)).
- Damit ist rank(F∘s) ≤ 6B − 3τ, und P folgt.

**Satz M [H].**
- **Moore-Rahmen:**
  - Zu einem Normierer v mit v, v^[1/2] unabhängig gibt es über dem perfekten Abschluss ein α ⊥ v, v^[1/2]. Eine Körpererweiterung ändert keinen Rang.
  - Die Koordinaten von α sind F₂-unabhängig, sobald span(v, v^[1/2]) keinen binären Vektor ≠ 0 enthält. Das ist generisch, zum Beispiel ist det(e₀, v, v^[1/2]) = v₁v₂^{1/2} + v₂v₁^{1/2} ≢ 0.
  - Die Moore-Matrix (α, α², α⁴) ist invertierbar; Dots Argument über den Grad ≤ 4 < 8 stimmt.
  - P = M^{−T} hat die erste Zeile v, und Normalen transformieren mit n′ = Mn. Für binäres n ist α^{2^i}·n = (α·n)^{2^i}. Also n′ = (r⁴/δ₀, r, r²) mit r = α·n ≠ 0.
  - Mit a₀ = 1 gilt c₁ = N₂ und c₂ = N₁, also c₁/c₂ = r.
- **Kette:** Die Kodimension von Ψ ∩ R⁻¹Ψ in Ψ ist dim(Ψ + RΨ) − B = s₁. R^{j−1} bildet W_{j−1} injektiv nach Ψ ab. Also verliert jeder Schritt höchstens s₁ Dimensionen.
- **Auswertung:** v′ ∈ W₃ gibt n′₁w = v′, n′₂w = Rv′ und n′₀w = R³v′/δ₀, alle in Ψ.
- Damit ist τ ≥ B − 3s₁ ≥ 4B − 3P.
- **Alt*:** Die Fallunterscheidung 4B ≤ 3P oder 4B ≥ 3P gibt 6B − 3τ ≤ 9P/2. Mit P = D + u − μ folgt 2K ≤ 11D + 7u − 3μ. Gegenüber Fables Alt (2K ≤ 14D + 10u − 6μ) ist das um 3P kleiner.

**Ergänzung [H]: τ hängt nicht von der Außenbasis ab.** Es ist span_F{n′₀, n′₁, n′₂} = span_F{n₀, n₁, n₂} als Stellenvektoren. Dot benutzt die Moore-Basis nur, um τ von unten abzuschätzen.

**Präzisierung R (Rahmen) [H].**
- Die Zeilen I1, I2 (DIM, q ≤ g + d), (F), NS, QP1/QP2, (D), P und M sind jeweils Aussagen in *einem* Rahmen. Die Moore-Normierung legt nur die äußeren Zeilen 1 und 2 fest; die sind gleichgültig (§1). Der Normierer v bleibt frei generisch.
- Die Schlussrechnung braucht aber, dass die Lean-Eingänge DIM und `qOm_le` im selben, generisch gewählten Rahmen gelten: generisches v, generische φ und ψ, ℓ mit q₀ ≠ 0, x und y ohne Nullstelle auf Ω.
- Keiner der beiden Berichte schreibt das aus. Die Eingänge in Fables Steigungsbericht und im Quadrikpreis stehen unter derselben stillen Annahme „generischer bewegter Rahmen“. Die Gegenlesung des Quadrikpreises (§5, „Rahmenwahl“) hat sie mitgetragen.
- Ich werte das darum als Präzisierung, nicht als Lücke. Für eine Formalisierung ist es aber ein eigener Schritt.

## 8. (h) QP2*, CV2 und μ ≥ 2u − M

**QP2* [H].**
- Jedes der sieben Monome von C_xy hat einen Faktor x oder y. Also gilt C_xy ⊆ xB_xy + yB_xy, mit B_xy ⊆ aU + bU, weil span(a′_i) = span(a_i).
- Sind x und y ohne Nullstelle auf Ω, so ist xB_xy ∩ yB_xy ⊇ xyU mit Dimension u. Also dim C_xy ≤ 2M − u.
- q₀U ⊆ C_xy, also hat der Quotient Dimension ≤ 2M − 2u.
- Die Zusatzwahl „x, y ohne Nullstelle“ ist eine endliche Bedingung an die konstante Basis und mit q₀ ≠ 0 verträglich. Der Rest von §3.3 bleibt unverändert.

**CV2 [H].**
- C_* ist binär definiert und liegt in jedem B_c, auch bei nichtbinärem c ≠ 0, weil (w, 0) und (0, w) beide im Bild liegen.
- dim C_* = η: Die Bedingung „w ⊗ F² ⊆ Bild“ ist GL₂-invariant. (ℓ·g, ℓ′·g) ist die GL₂-Transformierte von T(g) mit g = λf.
- **Schnitte:**
  - C_* ∩ U₀ ⊆ Bφ ∩ U₀ hat Dimension ≤ L − 3ρ.
  - dim(B_c ∩ B_d ∩ U₀) ≤ dim(B_c ∩ B_d) − η + dim(C_* ∩ U₀) ≤ (2L − M) − η + (L − 3ρ).
  - (B_c ∩ U₀) + (B_d ∩ U₀) ⊆ B_all ∩ U₀ gibt i_c + i_d ≤ 3L − η − 6ρ.
- Summe über die drei binären Farben, jedes Paar einmal: 7(3L + (9L − 3η − 18ρ)/2) ≥ 33u, also 35L − 7η − 42ρ ≥ 22u. Die Rechnung stimmt.

**μ ≥ 2u − M [H].** Dot schreibt nur „entspricht“; hier ist die Abbildung ausgeschrieben.
- Mit λ′ = v·Aψ gilt b₀ = λ′/λ. Für x = λg = λ′g′ in λU₀ ∩ λ′U₀ setze f = x/(λλ′).
- Dann ist λf = g′ ∈ U₀ und λ′f = g ∈ U₀, also f ∈ K′, auf Ω getragen, und b₀f ∈ K′.
- Die Abbildung ist injektiv. Also μ ≥ dim(λU₀ ∩ λ′U₀) ≥ 2u − M.

Beide Zeilen gehen in keines der Zertifikate ein [N, §9].

## 9. Die Zertifikate

[N] Beide Identitäten habe ich mit eigener Kodierung Koeffizient für Koeffizient nachgerechnet; es bleibt genau 4766m − 43405k bzw. 17904m − 163248k. Die Steigungen sind 5 − 4766/43405 = 212259/43405 und 5 − 17904/163248 = 16632/3401.

Welche Zeilen eingehen [N]:

| Zeile | Quelle | 212259/43405 | 16632/3401 |
|---|---|---|---|
| I1, I2 | DIM, HP₂ ⊆ S, HP₁ ⊆ J (Fable, gegengelesen) | ja | ja |
| P1, P2 | QP1, QP2 mit η, Punkt (e) | ja | ja |
| E1, E2 | D1, Punkt (d) | ja | ja |
| R0 = L − 3ρ | NS (ℱP₁ ⊆ Σa_iU, dim 3ρ) | ja | ja |
| CV | Satz D, Punkt (d) | ja | **nein** |
| P2* | QP2*, Punkt (h) | nein | ja |
| A* | Satz P + M, Punkte (f), (g) | nein | ja |
| D − u, g + d + q − D, g + d − q | Fable P1, `qOm_le` | ja | nur die letzten beiden |
| g, e, μ ≥ 0 | trivial | g, e | g, e, μ |

Die Steigung 16632/3401 hängt also an den Punkten (e), (f), (g), (h) und an D1, nicht an Satz D. Die Steigung 212259/43405 hängt an (d) und (e).

**Ecken [N].** Beide Gleichheitsecken erfüllen alle Zeilen ihres Zertifikats mit Gleichheit.
- Die Ecke von Bericht I verletzt P2* (−2448), A* (−1440), CV2 und μ ≥ 2u − M. Das passt dazu, dass Bericht II sie abschneidet.
- Die Ecke von Bericht II erfüllt CV (Schlupf 1530), CV2 und 3K ≤ n + 6ρ (2628 ≤ 2679).

## 10. (i) S1 und das Gegenbeispiel; (j) Prüferordner

**S1 [H].**
- Bφ ∩ U₀ = 0 nach D2.
- L = 3 heißt Σℓ_iU₀ = Bφ. Also gilt λh ∈ Bφ, und h ist im Träger I von f₀ getragen. I liegt in Ω.
- dim P = 3, weil ℓ_i f₀ unabhängig sind. 1 ∈ P wegen Σv_i a_i = 1. Damit rP ⊆ P.
- Lagrange gibt P = ⊕ 1_{I_j}P mit höchstens drei Klassen.
- In einer eindimensionalen Klasse sind die a_i konstant. Bei generischem s gibt (u + sv) × (u′ + sv′) = 0 die Gleichungen u × u′ = v × v′ = 0, also dasselbe binäre Label, und λ ist dort konstant.
- **Drei Klassen:** f₀ ∈ Bφ, Widerspruch.
- **Zwei Klassen:** (r₁ − r₂)1_{I₁}f₀ ∈ U₀ ∩ Bφ, Widerspruch.
- Also ist r konstant und u = 1. Der Satz trägt.

**Der 246er.**
- **Brent-Probe [N].** Eine eigene Prüfung über eine Dreifachschleife zählt alle Koeffizienten a_ij ⊗ b_jk ⊗ c_ik. Sie bestätigt ein Verfahren für ⟨3,2,32⟩ mit 246 von null verschiedenen Termen. Den Zeugen erzeugt `multicouple.py` beim Lauf neu; er ist nicht aus einer Datei gelesen. Ebenso bestehen s0 und s2 (79 Terme, m = 16) die Probe.
- **u = 3 [N, rahmenfrei].** U₀ = ker Γ₀ ∩ F^Ω ist binär und hängt von keinem Rahmen ab. Meine Zählung gibt |Ω| = 67 und u = 67 − rank(C|Ω) = 3.
- **L ≤ 6 [H].** U₀ wird von drei Gruppenindikatoren mit disjunktem Träger aufgespannt; auf jeder Gruppe ist die Normale N konstant. Auf einer Gruppe gilt Σ N_iℓ_i = 0, die ℓ_i spannen dort also höchstens zwei Funktionen auf. Damit L ≤ 6.
- **ρ ≤ 2 [H].** Aus 3ρ ≤ L folgt ρ ≤ 2.
- **ρ ≥ 2 [Ü/N].** Diese Schranke stammt aus Dots Konstruktion (zwei geplante Relationen auf sechs Vektoren in H) und aus Dots Rechnung an zwei GF(2¹⁶)-Rahmen. Dort steht die Behauptung (n, ρ, K, u, L, M, t, η) = (6, 2, 6, 3, 6, 12, 3, 0) als `assert`; ich habe sie nur neu ausgeführt. Ist ρ = 2, dann L = 6 = 3ρ und u = 3 > ρ.
- **Was der Zeuge trifft [H].** Es ist r = 246 > 5m = 160, also k = −86. Er trifft nur die unbedingte Aussage „L = 3ρ ⇒ u = ρ“, dazu „t ≤ u − ρ“ für beliebige Verfahren. Eine auf sparende oder minimale Verfahren beschränkte Fassung berührt der Zeuge nicht; das schreibt Dot selbst. Dasselbe gilt für FQ (16, 121) und FP (13, 100) aus Bericht I.

**(j) Läufe [N].**
- Python 3.13.18, NumPy 2.5.3. `sh run.sh` aus dem Ordner `moonshots/`:
  - Bericht I: Rückgabecode 0, 1,2 s, Referenzvergleich OK;
  - Bericht II: Rückgabecode 0, 1,6 s, Referenzvergleich OK.
- Vorher `sha256sum -c` mit allen Einträgen OK. Beide Läufe ändern keine Datei im Repo.
- **Zur Bemerkung im Auftrag:** Die Generatoren laufen in `run.sh` überwiegend mit.
  - `verify.py` erzeugt die Zeugen 16/121, 18/140, 32/242 und FQ 16/121 neu.
  - FP 13/100 baut `support_reduce` neu und vergleicht das Ergebnis mit `support_reduce_hit.json`.
  - Nur 11/87 und 14/124 (aus `subspace_hits.json`) und s0/s2 kommen aus Dateien.
  - `newcheck.py` erzeugt den 246er zweimal neu.
  - Alle Zeugen gehen vor der Auswertung durch `btest`, die volle Brent-Gleichung über F₂.
- Meine eigene Brent-Probe bestätigt dazu FP (13, 100), (11, 87) und (14, 124).

## 11. Nicht gegengelesen

Folgendes habe ich nicht gegengelesen und übernehme nichts daraus:
- Bericht I: §4.4 (6(L − u) ≥ u für Minimalverfahren), §6.3 (FP1) und die Konstruktionsbeschreibung §6.1;
- Bericht II: §6.2 (Blocksatz (P, Q, R)) und die Profiltafel von `profiles.py`. Die Tafel ist laut Dot eine grobe Relaxation, kein Register.

# Teil 2: Was sich ergibt (vermutet)

1. **[V] B2 und A2 als Vorfilter für die Restzweige bei 70.**
   - 3ρ ≤ n, 3K ≤ n + 6ρ und K = 3ρ bei n − 3ρ ≤ 2 gelten ohne k-, d- oder Minimalitätsannahme. Sie hängen nur an (F).
   - Bei k = 1 ist n = 3 + g + d + e klein. In jedem offenen Zweig von 14.3 (H6 bei θ = 2), der quadratische Relationen auf H mit kleinem n zählt, sollten sie Zeilen mit K > (n + 6ρ)/3 oder mit überlappenden Relationskoeffizienten (gemeinsamer Spann < 3ρ) ohne Aufzählung streichen.
   - Ob solche Zeilen dort noch offen sind, habe ich nicht nachgesehen. Vor einem Auftrag ist ein Abgleich der Hypothesen der H6-Zeilen mit (F) nötig.
   - Lean-seitig ist B der günstigste Kandidat: ein linearer Koeffizientensatz und ein kurzer Koszul-Schritt.
2. **[V] Satz C als Kapazitätstest.**
   - Wo ein Restprofil die Ausgabekapazität des quadratischen Bildes nach oben beschränkt, schließt v_Q < 3K − ρ ohne weitere Fallanalyse.
   - Bei 14.3 und den 15.x-Zeilen mit u ≤ 2 könnte das Fallunterscheidungen nach dem Typ der Quadrik ersetzen.
   - Ohne eine solche obere Kapazität gibt C nichts. Das sagt Dot selbst.
3. **[V] Der Sechzehner-Satz gewinnt aus P/M eher die Technik als die Zahl.**
   - m − 8k = h* + 2g + 3(d + e) ≥ 8k ist eine exakte Aussage für kleines k. Die Steigungszeilen sind dafür weit zu schwach: Sie geben nur m ≥ 9,11k bzw. m ≥ 9,12k (43405/4766 bzw. 3401/373), und beide Gleichheitsecken haben k ≈ m/9.
   - Brauchbar dürfte der polarisierte Kanalpreis sein, also die freie Matrixdarstellung, bei der alternierende Anteile nichts kosten und einen Normalenkanal ausbuchen. Bei Fables Preisbilanz ρ(Λ) ≥ 9 dim Λ (V-ρ) könnte dieselbe Idee bei d + e ≤ 2 einzelne Gruppengleichungen pro Normalentyp ausbuchen.
   - Der 246er zeigt zugleich: Eine Mehrrelationsaussage nach dem Muster „L = 3ρ ⇒ u = ρ“ muss dort Sparen oder Minimalität benutzen; unbedingt gilt sie nicht.
