Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Kette im Zweig 28/36 (Satz 1, 1B, 1C, 2)

Auftragsnummer: `opus-gegenlesung-zweig-28-36`. Claude Code (Opus). Lesestand ist `305fb8f`, der erste Commit auf `main`, der den Auftrag enthält. Gelesen wurde auf `c713fda`. Zwischen beiden Commits hat sich unter `erkundung/moonshots/3213-fanokern/` nur der Auftrag selbst geändert (Korrektur der Profilzahl in `8d95c0a`). Alle gelesenen Berichte und Programme sind also auf beiden Ständen gleich.

Gelesen: `antigravity-ungesaettigte-profile.md` §§1–2 und §4, `antigravity-zweig-28-36-k5.md` vollständig, die Eingänge `chatgpt-3213-zweig-28-36.md`, `chatgpt-3213-ausgabequotient.md` und `chatgpt-3213-rand25-normalzeilen.md` §§1, 4, 5, dazu `zweig-28-36-pruefer/profile.csv`. Neons Programme `verify_28_36.py` und `verify_k5.py` habe ich ausgeführt. Ihre Ausgaben stimmen Zeichen für Zeichen mit den abgelegten `.txt`-Dateien überein. Mein eigenes Kontrollprogramm steht in `opus-gegenlesung-zweig-28-36/profilarithmetik.py`, seine Ausgabe in `profilarithmetik.txt`. Es rechnet nur ganze Zahlen.

Ich lese die Herleitungen. Damit setze ich keinen Status: Das ist keine Prüfung nach Abschnitt 5 des Protokolls.

## Teil 1: Urteil

| Gegenstand | Urteil | Stelle der Präzisierung |
|---|---|---|
| Satz 1 (d_j ≥ t + 2k_j) | **trägt mit Präzisierung** | Normalzeilen-Identität in Schritt 4 nicht begründet (P1) |
| Satz 1B, Punkte 1–6 | **trägt mit Präzisierung** | Dreifachzerlegung in Punkt 2 nur behauptet (P2); Voraussetzung g_j = 2k_j für 1–5 überflüssig; zweiter Spiegelstrich von Punkt 6 lückenhaft, aber durch 1C überholt (P3) |
| Satz 1C (u_z = 0) | **trägt** | Zitierte Teile von 1B stehen dort nicht wörtlich, folgen aber direkt (P4) |
| Satz 2 (Schnittschranke ≤ σ_i) | **trägt mit Präzisierung** | „derselbe Kern ker Φ ⊆ W_0" ist bei σ_i > 0 falsch; die Ungleichung bleibt richtig (P5) |
| Anwendung, Schritt A und Schritt B | **trägt mit Präzisierung** | „kein Normalgraph" bei K = 5 falsch zitiert, folgt aber aus Satz 1, Schritt 1 (P6) |
| Profilarithmetik | **stimmt** | eigenes Programm, siehe Punkt 6 |

Ich habe keine Lücke gefunden. Wenn die übernommenen Eingänge stimmen, sind damit alle 24 Profile mit K = 5 leer, außerdem 8 der 24 Profile mit K ≤ 4. Satz 1 allein leert 27 der 48 Profile.

Ich habe die Eingänge so benutzt, wie Neon sie in §1 wiedergibt, und mit den Quellen verglichen (siehe „Wiedergabe der Eingänge"). Die Programme bestätigen die Herleitungen kaum. In den expliziten Modellen mit G = H ⊗ U gilt bei Schlupf 0 immer N_Z = 0. In den Satz-2-Prüfungen ist immer r_Θ = 0 (`verify_k5.txt` Abschnitt 2). Die Sätze 1B, 1C und 2 werden dort also nur in ausgearteten Fällen geprüft. Das Urteil beruht auf dem Lesen der Herleitungen.

### Bezeichnungen und zwei Hilfsfakten

Alles Folgende steht unter den Annahmen von Neons §1 (exakte Außenspaltung, q-Regel, c_t Basis von W_j ⊇ N ⊗ Y_j, G = ⊕G_j = H ⊗ U direkt, e = 0). Zwei Hilfsfakten benutzt Neon, ohne sie zu begründen. Beide folgen direkt aus diesen Annahmen.

- **(H1) Die Eingabe ξ_j ⊗ z erreicht nur Gruppe j.** Für z ∈ Y_j = R_i ⊕ R_k gilt q_j(ξ_j ⊗ z) = p_i(z) + p_k(z) = z und q_i(ξ_j ⊗ z) = q_k(ξ_j ⊗ z) = p_j(z) = 0. Wähle A_N = a mit ⟨a, ξ_j⟩ = 1. Die Innenterme verschwinden auf L_N. Also gilt e_2 ⊗ z = Σ_{t∈T_j} β_t(z) c_t. Auf diese „Normalzeilen-Identität" stützen sich Satz 1, Schritt 4, und Satz 1B, Punkt 3.
- **(H2) ker(π_H|_{W_j}) = N ⊗ Y_j.** Es gilt N ⊗ Y_j ⊆ W_j, π_H(W_j) = G_j und dim W_j = d_j + g_j. Daraus folgt die Gleichheit.

### 1. Satz 1, Schritt 2: π_H(Z′_j) = G_j — trägt

Für A_H ∈ L_H^{(j)} mit A_N = 0 verschwinden alle t ∈ I_j, also gilt T_j(A_H, ·) ∈ Z′_j. Nimm B = ξ_i ⊗ u mit u ∈ U. Die Innenterme verschwinden, weil e = 0. Damit gilt T_out(A_H, B) = (A_H ξ_i) ⊗ u ∈ H ⊗ U = G. Der H-Anteil von Gruppe m liegt in G_m. Weil die Summe direkt ist, liefert Gruppe j genau π_{G_j}((A_H ξ_i) ⊗ u). Dabei ist π_{G_j} die Projektion von G auf G_j längs G_i ⊕ G_k.

ξ_i und ξ_j sind linear unabhängig. Deshalb sind die Bedingungen A_H ξ_j = 0 und A_H ξ_i = v unabhängig voneinander erfüllbar, und v durchläuft ganz H. Die Vektoren (A_H ξ_i) ⊗ u spannen also G auf, und es folgt G_j ⊆ π_H(Z′_j) ⊆ π_H(W_j) = G_j. Mit (H2) ergibt sich dim N_Z = |T_j \ I_j| − g_j = d_j − |I_j|.

Gebraucht werden G = H ⊗ U, die Direktheit und e = 0. F₂ wird hier nicht gebraucht.

### 2. Satz 1, Schritt 4: Φ und das Wegfallen von |I_j| — trägt (Präzisierung P1)

Einzeln nachvollzogen:

- **Wohldefiniertheit.** Für z ∈ Z_j^half und A_H ∈ L_H^{(j)} gilt T_j(A_H, z) ∈ Z′_j, und der H-Anteil verschwindet. Nach (H2) liegt T_j(A_H, z) also in N_Z.
- **Rangschranke.** Es gilt im Φ_0 ⊆ N_Z ∩ U_0. Auf ker Φ_0 ist β_t = 0 für alle t ∈ S_0, denn α_t(A^{(0)}) ≠ 0 und die c_t sind unabhängig. Daraus folgt Φ_1(ker Φ_0) ⊆ N_Z ∩ U_1. Wegen U_0 ∩ U_1 = 0 gilt dim(N_Z ∩ U_0) + dim(N_Z ∩ U_1) ≤ dim N_Z. Die Rangformel rk Φ = rk Φ_0 + rk(Φ_1|_{ker Φ_0}) ist richtig.
- **Kern.** Für t ∈ S_1 gilt α_t(A^{(1)}) ≠ 0, weil t ∉ I_j. Also bedeutet z ∈ ker Φ dasselbe wie β_t(z) = 0 für alle t ∉ I_j. Nach (H1) gilt dann e_2 ⊗ z = Σ_{t∈I_j} β_t(z) c_t ∈ X′_j ∩ (N ⊗ Y_j) = N_X. Die Abbildung z ↦ e_2 ⊗ z ist injektiv, also dim ker Φ ≤ dim N_X = |I_j| − dim π_H(X′_j).

Addiert man beide Schranken, fällt |I_j| tatsächlich heraus. Mit Schritt 1 (dim π_H(X′_j) ≥ 2k_j) und Schritt 3 (dim Z_j^half ≥ t) folgt t ≤ d_j − 2k_j.

Die Schritte 1 und 3 habe ich ebenfalls nachvollzogen. Die Direktheit von K_i ∩ K_k wird in Schritt 3 richtig benutzt. In Schritt 1 gilt die Gleichung T_j(A, u) = (Aξ_j) ⊗ u für alle A ∈ L, auch für gemischte. Für den Innenteil gilt nämlich α_s(A) = α_s(A_H) und β_s(ξ_j ⊗ u) = 0, weil e = 0.

**P1.** Neon nennt die Identität e_2 ⊗ z = Σ β_t(z) c_t, begründet sie aber nicht. Die Begründung ist (H1). In Neons Definition von I_j ist „A mit Aξ_j = 0" gleichwertig mit „A_H ∈ L_H^{(j)}", denn der L_N-Anteil der Linksform ist ⟨a, ξ_j⟩. Das sollte dastehen.

F₂ wird in Satz 1 nicht gebraucht. Unter den Voraussetzungen des Zweigs gilt der Satz über jedem Körper. Das stimmt mit Neons §4 überein.

### 3. Satz 1B: folgen die Punkte 1–6 aus der Gleichheit? — trägt mit Präzisierung (P2, P3)

Bei d_j = t + 2k_j ist jede Ungleichung der Kette eine Gleichung. Daraus folgt:

1. Z_j^half = W_j^half und dim π_H(X′_j) = 2k_j, also π_H(X′_j) = H ⊗ K_j. Ferner N_X = N ⊗ ker Φ, rk Φ = dim N_Z, und dim(N_Z ∩ U_0) + dim(N_Z ∩ U_1) = dim N_Z, also N_Z = (N_Z ∩ U_0) ⊕ (N_Z ∩ U_1). Die Voraussetzung g_j = 2k_j wird hier nicht gebraucht.
2. **Die Zerlegung N_Z = N_0 ⊕ N_1 ⊕ N_2 trägt, wird bei Neon aber nur behauptet (P2).** Ein Ergänzungsschritt fehlt. Wählt man A^{(0)} = v ≠ 0, so ist U_1 der Spann der einen Klasse a(v), deren Form auf v verschwindet, und U_0 = ⊕_{b≠a(v)} V_b. Aus Punkt 1 folgt N_Z = N_a ⊕ (N_Z ∩ ⊕_{b≠a} V_b) für jedes a.

   Ergänzung: Sei n ∈ N_Z ∩ (V_1 ⊕ V_2). Zerlege n nach a = 1 als n = m_1 + m′ mit m′ ∈ N_Z ∩ (V_0 ⊕ V_2). Die V_0-Komponente von m′ ist 0, also m′ ∈ N_2. Damit ist N_Z ∩ (V_1 ⊕ V_2) = N_1 ⊕ N_2, und mit a = 0 folgt die Behauptung. Zwei der drei Wahlen reichen.

   Dieselbe Rechnung, wiederholt angewandt, liefert über jedem Körper N_Z = ⊕_{a∈ℙ¹(F)} N_a. Neons Bemerkung zur Körperabhängigkeit stimmt also.
3. Φ_0 = b_0 + b_2 und Φ_1 = b_1 + b_2 benutzen, dass α_t auf L_H^{(j)} nur die Werte 0 und 1 annimmt, also F₂. Nach Punkt 2 sind die Komponenten eindeutig, daraus folgt b_a(z) ∈ N_a. Ferner x(z) ∈ N_X und dim(N_X ⊕ N_Z) = (|I_j| − 2k_j) + (d_j − |I_j|) = t. Das ist richtig.
4. Es gilt ker(π_H|_{V_a}) = V_a ∩ N_Z = N_a. Die Dimensionen der π_H(V_a) addieren sich zu dim π_H(Z′_j) = g_j, also ist die Summe direkt. Richtig, auch hier ohne g_j = 2k_j.
5. Θ = π_H ∘ π_{X′} bildet N ⊗ W_j^half auf 0 ab, denn N_X wird von π_H getötet und N_Z von π_{X′}. Andererseits bildet Θ den Vektor e_2 ⊗ y_{v,u} auf v ⊗ u ab. Die Abbildung (v, u) ↦ y_{v,u} ist bilinear, also gilt dim y(H, K_j) ≤ 2k_j. Damit ist Θ auf N ⊗ y(H, K_j) ein Isomorphismus auf H ⊗ K_j, und mit d_j = t + 2k_j folgt die direkte Zerlegung von Y_j. Richtig.

   Ergänzung: Der Vektor y_{v,u} hängt nicht davon ab, welche der beiden anderen Farben i oder k man nimmt. Für A_H ∈ L_H^{(j)} gilt A_H ξ_i = A_H ξ_k. Außerdem ist T_j(A_H, p_i(u)) + T_j(A_H, p_k(u)) = T_j(A_H, u) = (A_H ξ_j) ⊗ u = 0. Schritt A benutzt das stillschweigend.
6. Erster Spiegelstrich: Die Kongruenz modulo N ⊗ W_j^half folgt, weil ker Θ = N ⊗ W_j^half (Punkt 5). Richtig.

   Zweiter Spiegelstrich (s_j ≤ ⌊2Δ_j/3⌋), **P3**: Die Begründung „dim N_a + dim N_b ≥ s_j" setzt voraus, dass u_z nur von b(z) abhängt. Das stimmt, denn auf ker b ∩ Z_j^ker = ker Φ ∩ Z_j^ker ist x(z) = e_2 ⊗ z, also u_z = 0. Bei Neon steht es aber nicht. Der Punkt ist ohnehin durch Satz 1C (s_j = 0) überholt.

Der Spielzeugausschluss (m = 5) und die Grenzbetrachtung „2 ≤ 2" bei ID 19 sind nicht Gegenstand dieses Auftrags. Sie sind durch den zweiten Bericht überholt.

### 4. Satz 1C: Surjektivität von b und u_z = 0 — trägt (P4)

- **Surjektivität.** Φ = M ∘ b mit M(w_0, w_1, w_2) = (w_0 + w_2, w_1 + w_2). M ist auf V_0 ⊕ V_1 ⊕ V_2 injektiv. Also gilt rk b = rk Φ = dim N_Z = Σ dim N_a. Wegen K_j ⊆ ker Φ und W_j^half = K_j ⊕ Z_j^ker (das braucht K = t) ist schon b|_{Z_j^ker} surjektiv.
- **Komponentengleichung.** Der I_j-Anteil von T_j(A^{(w,0)}, z) ist T_j(A^{(w,0)}, u_z) + T_j(A^{(w,0)}, z′). Das folgt, weil u_z und z′ außerhalb von I_j verschwindende β haben und x(z) = e_2 ⊗ (u_z + z′) in der Basis c_t eindeutig ist. Der H-Anteil davon ist w ⊗ u_z (Satz 1, Schritt 1) plus 0, denn z′ ∈ Z_j^ker. B_a(w, z) hängt über die Diagonalskalierung mit α_t(A^{(w,0)}) linear nur von b_a(z) ab. Der Gesamt-H-Anteil ist 0. Weil G_j = ⊕ π_H(V_a) direkt ist, ergeben sich die sechs Komponentengleichungen.

  Auch die Definition der p_a ist schlüssig. Aus den drei Richtungen von L_H^{(j)} folgt π¹(e_0 ⊗ u) = π⁰(e_1 ⊗ u) = π²((e_0 + e_1) ⊗ u) = 0, und die sechs Werte passen zusammen. Das ist die Stelle, an der F₂ gebraucht wird: drei Richtungen und Koeffizienten 1.
- **u_z = 0.** Zu w_0 ∈ N_0 gibt es ein z mit b(z) = (w_0, 0, 0). Für dieses z gilt p_1(u_z) = p_2(u_z) = 0, also u_z = 0 und F_{0,e_0}(w_0) = 0. Ebenso folgt F_{1,e_1}|_{N_1} = 0 und F_{2,e_0}|_{N_2} = 0. Für beliebiges z gilt dann p_0(u_z) = F_{0,e_0}(b_0(z)) = 0, und ebenso für p_1 und p_2. Also ist u_z = 0.

  Danach gilt B_a(w, z) ∈ ker(π_H|_{V_a}) = N_a. Weil L_H = L_H^{(j)} ⊕ {A : Aξ_i = 0}, folgt T_j(A_H, z) ∈ N ⊗ W_j^half für alle A_H.

**P4.** Neon zitiert „rk Φ = Δ_j" und „K_j ⊆ ker Φ" als Satz 1B(1) und „W_j^half = K_j ⊕ Z_j^ker" aus `antigravity-ungesaettigte-profile.md` §§1–2. Wörtlich steht das dort nicht. Das erste folgt aus der Gleichheitskette, das zweite aus Satz 1, Schritt 1, das dritte aus U = K_1 ⊕ K_2 ⊕ K_3 bei K = t. Inhaltlich ist das kein Mangel.

Die Voraussetzung g_j = 2k_j wird in 1C nicht gebraucht. Gebraucht wird K = t.

### 5. Satz 2 und die Rechnung 4 + 2k ≤ 5 + k — trägt mit Präzisierung (P5)

- **Schritt 1.** Θ ist auf N ⊗ y(H, K_i) ein Isomorphismus auf H ⊗ K_i, wie in 1B(5). Diese Stelle braucht keinen Schlupf 0. Daraus folgt dim(y ∩ W^half) ≤ r_Θ. Richtig.
- **Schritt 2.** Es gilt Θ(e_2 ⊗ z) = π_H(x(z)) = π_H(b(z)), weil π_H(e_2 ⊗ z) = 0. Die Charakterisierung b(z) ∈ N_Z ⇔ b_a(z) ∈ N_a für alle a braucht die Charakteristik 2 und genau drei Summanden. Neons F₃-Beispiel habe ich von Hand nachgerechnet. Es zeigt nur, dass dieser Zwischenschritt über F₃ scheitert, nicht dass Satz 2 über F₃ falsch wäre. So formuliert Neon es auch. dim W_0 = t − r_Θ ist richtig.
- **Schritt 3.** Die direkte Summe (N_0 ⊕ N_1 ⊕ N_2) ⊕ Φ_0(Q) ⊕ Φ_1(Q) ⊆ N_Z habe ich komponentenweise nachgerechnet, sie stimmt. Ebenso dim N_Z = d_i − |I_i| (Satz 1, Schritt 2).

  **P5:** Neon schreibt, b|_{W_0} habe „denselben Kern ker Φ ⊆ W_0". Bei σ_i > 0 kann Z_i^half größer sein als W_i^half. Dann liegt ker Φ ⊆ Z_i^half nicht notwendig in W_0. Richtig ist: Der Kern ist ker Φ ∩ W_0, und seine Dimension ist höchstens dim ker Φ ≤ dim N_X. Die benutzte Ungleichung dim W_0 ≤ dim N_X + Σ dim N_a bleibt also richtig, und das Ergebnis r_Θ ≤ σ_i steht.

Satz 2 braucht weder K = t noch g_i = 2k_i. Er gilt für jede Farbe in jedem der 48 Profile, sofern G = H ⊗ U. Das stimmt mit Neons Reichweitenangabe überein.

**Schritt A.** Nach 1B(4) für c_1 gilt Y_{c_1} = W_{c_1}^half ⊕ y^{(c_1)}(H, K_{c_1}). Wegen R_{c_2} + W_{c_1}^half = R_{c_2} ⊕ p_{c_0}(U) überdecken die R_{c_0}-Komponenten von y^{(c_1)} den Quotienten R_{c_0}/p_{c_0}(U). Bei Eingabe ξ_{c_2} ⊗ u mit u ∈ K_{c_1} erhält Gruppe c_2 den Vektor p_{c_0}(u) ∈ Z_{c_2}^ker. Gruppe c_0 hat keinen Normalanteil in R_{c_0}. Die wahre Ausgabe v ⊗ u hat keinen Normalanteil.

Mit 1C für c_2 folgt y^{(c_1)}_{c_0}(v, u) ∈ p_{c_0}(U), also R_{c_0} = p_{c_0}(U) und r_{c_0} = 5 − k_{c_0}. Zusammen mit r_{c_0} + 2k_{c_0} = 7 ergibt das k_{c_0} = 2. Richtig, auch im Randfall k_{c_1} = 0.

**P6.** „Gruppe c_0 liefert nichts in R_{c_0}" braucht W_{c_0} = (N ⊗ Y_{c_0}) ⊕ (H ⊗ K_{c_0}), also keinen Normalgraphen. Neon zitiert das aus `chatgpt-3213-zweig-28-36.md` §1. Dort steht es in §2. Es folgt aber auch direkt: Nach Satz 1, Schritt 1 gilt H ⊗ K_j ⊆ W_j, und die Dimensionen addieren sich zu d_j + 2k_j = d_j + g_j. Diese Stelle gilt nur bei K = 5 und ist das Haupthindernis für eine Übertragung auf K ≤ 4 (Teil 2).

**Schritt B.** Bei Eingabe ξ_{c_1} ⊗ u mit u ∈ K_{c_0} erhält Gruppe c_1 den Vektor p_{c_2}(u) ∈ Z_{c_1}^ker = p_{c_2}(K_{c_0}) ⊕ p_{c_0}(K_{c_2}), und Gruppe c_2 erhält p_{c_1}(u) ∈ Z_{c_2}^ker. Mit 1C für beide Farben liegen y^{(c_0)}(H, K_{c_0}) und W_{c_0}^half in p_{c_1}(U) ⊕ p_{c_2}(U). Dieser Raum hat die Dimension (5 − k_{c_1}) + (5 − k_{c_2}) = 5 + k_{c_0}.

Satz 2 mit σ_{c_0} = 1 liefert dim ≥ t + 2k_{c_0} − 1 = 4 + 2k_{c_0}. Also gilt 4 + 2k_{c_0} ≤ 5 + k_{c_0}, das heißt k_{c_0} ≤ 1. Das widerspricht k_{c_0} = 2. Die Rechnung stimmt.

Allgemeiner zeigen Schritt A und Schritt B bei K = t mit zwei Farben vom Schlupf 0: r_{c_0} = t − k_{c_0} und k_{c_0} ≤ σ_{c_0}. Am einzigen passenden Modell in Neons Programm („m = 3 constructZ": t = 1, r = (0, 1, 2), k = (1, 0, 0), σ = (0, 1, 0)) ist beides erfüllt. Das ist eine kleine Gegenprobe ohne Widerspruch.

### 6. Profilarithmetik — stimmt

Gerechnet mit `opus-gegenlesung-zweig-28-36/profilarithmetik.py`, unabhängig von Neons Programmen:

- Die ganzzahligen Filter (5 − k_j ≤ r_j ≤ 13 − 3k_j, Σr_j = 13, 2 ≤ K ≤ 5) ergeben bis auf Permutation genau die 48 Profile aus `profile.csv`. Mit g_j ≥ 2k_j und Σg_j = 10 ergeben sich 220 Ausgabeprofile.
- Satz 1 leert 27 der 48 Profile und 66 der 220 Ausgabeprofile. Aufgeteilt nach K:

  | K | Profile | von Satz 1 geleert | offen nach Satz 1 |
  |---:|---:|---|---|
  | 5 | 24 | 19 (0–4, 6–8, 10, 11, 13–18, 20–22) | 5, 9, 12, 19, 23 |
  | 4 | 16 | 7 (24, 26, 27, 29, 31, 36, 37) | 25, 28, 30, 32, 33, 34, 35, 38, 39 |
  | 3 | 6 | 1 (41) | 40, 42, 43, 44, 45 |
  | 2 | 2 | 0 | 46, 47 |

  Bei K ≤ 4 werden also 8 von 24 geleert. Es bleiben 16 Profile, genau Neons Liste in `antigravity-zweig-28-36-k5.md` §5.
- Bei K = 5 ist der Gesamtschlupf Σ(d_j − 5 − 2k_j) = 26 − 25 = 1. Jedes Profil, das Satz 1 übersteht, hat daher das Schlupfmuster (0, 0, 1) und r_{c_0} + 2k_{c_0} = 7.
  - Schritt A leert ID 5, 9 und 19: dort ist r_{c_0} + k_{c_0} gleich 6, 6 und 7, nicht 5.
  - Schritt B leert ID 12 und 23: dort ist k_{c_0} = 2 > 1.

  Weil Schritt A k_{c_0} = 2 und Schritt B k_{c_0} ≤ 1 verlangt, fällt jedes solche Profil. Die Fallunterscheidung nach IDs ist gar nicht nötig.

### Wo F₂ gebraucht wird, und ob das zu Neons Angaben passt

| Stelle | F₂ gebraucht? | Neons Angabe |
|---|---|---|
| Eintritt in den dreifarbigen Zweig (Eingänge) | ja | passt; nicht Gegenstand dieses Auftrags |
| Satz 1 | nein, gilt über jedem Körper | passt |
| Satz 1B, Punkte 1, 2 (abstrakt), 4, 5 | nein | passt |
| Satz 1B, Punkt 3 (Φ_0 = b_0 + b_2) und Dreiteilung in Punkt 2 | ja: drei Klassen, Koeffizienten 1 | passt; Neon nennt nur die Dreizahl |
| Satz 1C (p_a-Zerlegung aus drei Richtungen, M injektiv) | ja | passt |
| Satz 2, Schritt 2 (Äquivalenz) | ja: Charakteristik 2 und drei Summanden | passt; das F₃-Beispiel trifft nur diesen Schritt |

Eine Formulierung in Neons F₂-Abschnitt ist zu stark: „ein 64er nutzt mindestens vier Normalrichtungen" (`antigravity-ungesaettigte-profile.md` §4, übernommen in `antigravity-zweig-28-36-k5.md` §4). Richtig ist schwächer: Über |F| ≥ 3 erzwingt die Zählung den dreifarbigen Zweig nicht mehr. Ob ein 64er dort mehr Richtungen nutzt, folgt daraus nicht. Neons Satz, über |F| ≥ 3 gebe es einen 64er, habe ich nicht geprüft. Das betrifft nur die Plausibilitätskontrolle, nicht die vier Sätze.

### Wiedergabe der Eingänge

Neon gibt die Eingänge richtig wieder und benutzt nur, was dort steht oder unmittelbar folgt:

- **Aus `chatgpt-3213-zweig-28-36.md` §1:** die q-Regel, |T_j| = d_j + g_j, G = H ⊗ U, U der Dimension 5 und die direkte Summe der K_j.
- **Aus `chatgpt-3213-ausgabequotient.md` §3:** W_j der Dimension d_j + g_j mit N ⊗ Y_j ⊆ W_j, die Ausgaben als Basis und die Direktheit der Teilräume.
- **Aus `chatgpt-3213-rand25-normalzeilen.md` §§1, 4:** e = 0 (die Innenterme verschwinden auf beiden Kopien von U), H ⊗ K_i ⊆ G_i, die Direktheit der G_i und d_i ≥ 3k_i.

Nicht wörtlich in den Quellen stehen (H1) und (H2). Beide folgen direkt. Daneben gibt es die Zitierungenauigkeiten P4 und P6. Satz 1 verschärft d_i ≥ 3k_i aus `chatgpt-3213-rand25-normalzeilen.md` §4 zu d_i ≥ 5 + 2k_i, denn t = 5 ≥ k_i. Das passt zusammen.

## Teil 2: Was sich ergibt (vermutet)

1. **Satz 1C mit Schlupf und ohne K = t.** Satz 2 gilt schon in allen 48 Profilen. Für die 16 offenen Profile mit K ≤ 4 fehlt eine Fassung von 1C, die Schlupf σ_j > 0, einen Anteil L = U/⊕K_j in W_j^half (Dimension t − K) und g_j > 2k_j zulässt. Vermutlich lässt sich dim{u_z} durch eine lineare Funktion von σ_j und g_j − 2k_j beschränken. Daraus entstünde ein ganzzahliges System aus verallgemeinerten Schritten A und B für die 16 Profile.

   Bei K = t liefern die beiden Schritte allgemein r_{c_0} = t − k_{c_0} und k_{c_0} ≤ σ_{c_0}. Das ist ein Muster, das man fortsetzen kann.
2. **Normalgraphen sind die eigentliche Hürde bei K ≤ 4.** Schritt A braucht, dass Gruppe c_0 nichts in R_{c_0} ausgibt (P6). Bei K ≤ 4 hat W_j einen Normalgraphen über G_j ⊖ H ⊗ K_j, dessen Dimension nach `chatgpt-3213-ausgabequotient.md` §3 insgesamt höchstens 10 − 2K ist. Jede Dimension des Graphen kann höchstens eine fremde Richtung in R_{c_0} schicken. Eine Zählung „Quotient R_{c_0}/p_{c_0}(U) ≤ Graphbudget + Schlupf" ist deshalb ein naheliegender nächster Filter.
3. **Nichttriviale Gegenproben bauen.** In Neons Modellen sind N_Z und r_Θ immer 0. Eine kleine Suche nach Außenmodellen mit G = H ⊗ U, K = t und N_Z ≠ 0 (etwa m ≤ 7, t = 2) würde Satz 1B(2), 1C und 2 erstmals an einem nicht ausgearteten Fall prüfen. Dazu käme die allgemeine Folgerung k_{c_0} ≤ σ_{c_0}, die man an solchen Modellen widerlegen könnte. Findet die Suche kein Modell mit N_Z ≠ 0, ist das selbst ein Hinweis auf eine stärkere Starrheit.
