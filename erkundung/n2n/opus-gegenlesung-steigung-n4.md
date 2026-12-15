Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung Zweitschnitt (§2) und höherer Abschluss (§4.1) im Moonshot „Steigung über 6 für ⟨4,2,m⟩“

Gegenlesung von `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` nach dem Auftrag `erkundung/n2n/auftrag-opus-gegenlesung-steigung-n4.md`. Im Folgenden heißt die Datei kurz „Bericht“. Die Marken „hergeleitet“, „übernommen“ und „offen“ sagen, woher eine Aussage kommt. Sie sagen nicht, dass sie stimmt. Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls.

## 0. Urteile

**Teil 1, §2 (Zweitschnitt): trägt.** (20), die Definition von D_* über k samt der Konstanz der E_x darauf, (21), das Lemma in §2.2, die Rangrechnung (22) und (ZW) stimmen. (STAB) folgt aus (ZW), (ZS) und Δ ≤ 3e mit den angegebenen Konstanten 2/283 und, bei stabilem H^∨, 2/67. Ich habe keine Stelle gefunden, an der ein Schritt fehlt. Drei Schritte sind im Bericht nur angedeutet. Ich schreibe sie in §2.6 aus. Keiner davon ändert eine Aussage.

**Teil 2, §4.1 (höherer Abschluss) und (K1): trägt.** (R_k) gilt ohne Division in jeder Charakteristik. Die Induktion mit dem Abstieg auf eine p-te Wurzel ist richtig, ebenso (26). Damit gilt (K1) im Stratum δ = 0 über jedem Körper. Auch hier habe ich keine fehlende Stelle gefunden. Präzisierungen stehen in §3.5.

**hergeleitet.** Nebenbefund zu §0 des Berichts: Der Satz „Ist Δ=0 …, so sogar r≥(6+2/67)m“ braucht keine eigene Stabilitätsannahme. Aus Δ = 0 folgt nämlich D^∨ = AD^∨ = H^∨ (siehe §2.5). Dann ist H^∨ stabil.

## 1. Lesestand und Gelesenes

**übernommen (Quelle: Git).** Lesestand ist `7ad65da71dd4988837ddc8dc197b711a521561c6` („Ablage Moonshot Steigung n4, Werkzeugregister, zwei Auftraege“). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält. Er kam mit dem Merge `2195f7f925670076bea252b407eebea8a410e5a5` (PR #1230) nach `main`. Dieser Merge war beim Start der Lesung die Spitze von `main`. Auf beiden Ständen sind die gelesenen Dateien zeichengleich, mit diesen Blobs:

- `erkundung/n2n/chatgpt-moonshot-steigung-n4.md`: `cf93420f`
- `erkundung/n2n/opus-gegenlesung-ds.md`: `f76ac6ce`
- `erkundung/fable-grundfragen.md`: `5e3750b1`
- `erkundung/n2n/chatgpt-produktvariante.md`: `8a318b4c`
- `erkundung/n2n/chatgpt-moonshot-4210.md`: `e793f4ea`

**Gelesen.** `CLAUDE.md` und die Auftragsdatei. Vom Bericht §§0–2 und §4.1–4.2 ganz, dazu §§3, 4.3 und 5 zur Orientierung. Diese Abschnitte habe ich nicht gegengelesen. `opus-gegenlesung-ds.md` ganz, `fable-grundfragen.md` ganz (Schwerpunkt §§2.5, 3.1–3.5) und `chatgpt-produktvariante.md` ganz (Schwerpunkt §§1.1, 2.1–2.5). Von `chatgpt-moonshot-4210.md` habe ich §§1–4 gelesen. Das ist die Quelle von (B4), (N) und (ZS). Für die Rechnung kam `verfahren/4x2x4-r26-s001.json` hinzu.

**Rahmen.** Ein Rechenblock von wenigen Minuten (§4). Keine Fremdmodelle, keine Subagenten, kein Lean. Im Projektgedächtnis steht aus dieser Sitzung nichts. Eingeblendet wurde mir dort nichts.

**übernommen (Quelle: Bericht §1, Opus-Gegenlesung DS §1).** Bezeichnungen wie im Bericht: F = k(z) mit unendlichem k, a_z = a_0 + z a_1, b_z = b_0 + z b_1 mit konstanten Koeffizienten in konstanten Koordinaten, W konstant mit (B4). x_0 ist konstant, u = a_z(x_0) hat keine Nullkoordinate und auf jeder bewegten linken Zeile den Grad eins. Ferner q_x = a_z(x)/u, c_x = a_1(x)/u, Ŵ = W diag(u), Ψ_z = a_z ⊙ b_z, ℒ_z = ker Ψ_z und b_mov = rk(Ψ_w|ℒ_z). Für y ∈ D ist E_x y durch q_x b_z(y) = b_z(E_x y) erklärt, und G_x = E_x mod D.

## 2. Teil 1: §2 des Berichts

### 2.1 Die Kodimensionsschranke (20)

**hergeleitet.** Nach Voraussetzung sind α_t^0, α_t^1, β_t^0, β_t^1 konstant. Deshalb ist Ψ_z = Ψ^(0) + zΨ^(1) + z²Ψ^(2) mit Matrizen über k, und ℒ_* = ∩ ker Ψ^(i) ist über k definiert. Seien z, w, v algebraisch unabhängig über k, und sei ζ ∈ k(z,w,v)^{4m} mit Ψ_zζ = Ψ_wζ = Ψ_vζ = 0. Die Vandermonde-Matrix zu (z,w,v) hat die Determinante (w−z)(v−z)(v−w) ≠ 0, in jeder Charakteristik. Also gilt Ψ^(i)ζ = 0 für i = 0, 1, 2. Damit ist ℒ_z ∩ ℒ_w ∩ ℒ_v = ℒ_* ⊗ k(z,w,v).

**hergeleitet.** Innerhalb von ℒ_z ist ℒ_z ∩ ℒ_w der Kern von Ψ_w|ℒ_z. Seine Kodimension ist also b_mov. Für ℒ_z ∩ ℒ_v ist sie rk(Ψ_v|ℒ_z). Der k(z)-Isomorphismus k(z,w) → k(z,v), w ↦ v, führt Ψ_w in Ψ_v über und lässt ℒ_z fest. Deshalb ist auch diese Kodimension b_mov. Kodimensionen von Schnitten addieren sich höchstens, also ist codim_{ℒ_z} ℒ_* ≤ 2b_mov. Dimensionen und Ränge ändern sich bei Körpererweiterung nicht. Ableitungen kommen nicht vor. **(20) stimmt.**

### 2.2 D_*, Konstanz der E_x und (21)

**hergeleitet.** Für y ∈ D gilt Ψ_z(x_i⊗y) = u·q_{x_i}b_z(y) = u·b_z(E_{x_i}y) = Ψ_z(x_0⊗E_{x_i}y). Also liegt ℓ_i(y) in ℒ_z.

**hergeleitet (Präzisierung P1).** Betrachte das konstante Gleichungssystem in (y, y_1, y_2, y_3) ∈ F^{4m}, nämlich x_i⊗y − x_0⊗y_i ∈ ℒ_* für i = 1, 2, 3. Der Bericht sagt, D_* sei die Projektion seiner Lösungsmenge auf y. Dazu gehört noch ein Satz. Für eine Lösung gilt nach Anwenden von Ψ_z: a_z(x_i)b_z(y) = u·b_z(y_i). Also ist q_{x_i}b_z(y) ∈ b_z(Y) für i = 1, 2, 3, und für x_0 gilt das trivial. Weil F_x linear in x ist, folgt y ∈ D. Weiter ist y_i = E_{x_i}y, weil b_z injektiv und u voll getragen ist. Damit ist die Projektion genau D_*. Das System hat Koeffizienten in k, also ist sein Lösungsraum der F-Spann seiner k-Punkte. Die Projektion vertauscht mit der Grundkörpererweiterung, also ist D_* über k definiert. Für konstantes y ∈ D_* gibt es eine Lösung über k. Wegen der Eindeutigkeit über F ist E_{x_i}y konstant. Für konstantes x ist E_x = ξ_0·id + Σξ_iE_{x_i} mit ξ ∈ k, denn E_{x_0} = id. Also bildet E_x die k-Punkte von D_* in k^m ab. **Die Aussagen des Berichts zu D_* und zur Konstanz der E_x stimmen.**

**hergeleitet.** D_* ist der Kern der F-linearen Abbildung D → (ℒ_z/ℒ_*)³, y ↦ (ℓ_i(y) mod ℒ_*)_i. Ihr Rang ist höchstens 3·codim_{ℒ_z}ℒ_* ≤ 6b_mov. **(21) stimmt.**

### 2.3 Das Lemma in §2.2

**hergeleitet (Präzisierung P2).** Der Bericht beginnt mit „Es genügt, konstante y … zu betrachten“. Das ist richtig, weil D_{*,1} über k definiert ist. D_{*,1} ist der Kern der Abbildung D_* → (F^m/D_*)³, y ↦ (E_{x_i}y mod D_*)_i, und diese Abbildung ist nach §2.2 über k definiert. Für i = 1, 2, 3 genügt, weil E_x linear in x ist und E_{x_0} = id gilt.

**hergeleitet. Teilbarkeit.** Sei y ∈ D_* konstant und x konstant. Dann ist E_x y konstant. In jeder Koordinate t gilt u_t·b_t(E_x y) = a_t(x)·b_t(y). Das ist eine Gleichung in k[z], und beide b-Ausdrücke haben höchstens Grad eins. Sei t bewegt. Dann sind α_t^0, α_t^1 unabhängig, also ist x ↦ (α_t^0(x), α_t^1(x)) surjektiv auf k². Man kann x daher so wählen, dass a_t(x) = 1 ist. Daraus folgt u_t | b_t(y), und wegen deg u_t = 1 ist b_t(y) = γ_t(y)·u_t mit γ_t(y) ∈ k. Das stimmt mit der schon gelesenen Beobachtung in `chatgpt-moonshot-4210.md` §4.3 überein. Dort war sie auf υ = 0 beschränkt, hier gilt sie für D_*.

**hergeleitet. Rückkehr in D_*.** Sei y ∈ D_{*,1} konstant. Dann ist E_x y ∈ D_* konstant. Einsetzen in die Gleichung oben und Kürzen durch u_t gibt γ_t(E_x y)·u_t = γ_t(y)·a_t(x). Mit a_t(x) = 1 folgt γ_t(y) = 0, denn links steht ein Vielfaches eines Polynoms vom Grad eins, rechts eine Konstante. Also verschwindet b_t(y) auf jeder bewegten Zeile.

**hergeleitet. Statische Zeilen.** Auf einer statischen Zeile ist a_t(x) = (λ_0 + zλ_1)·φ(x) mit konstantem φ und φ(x_0) ≠ 0. Dann ist c_x(t) = λ_1φ(x)/u_t und q_x(t)c_{x_0}(t) = (φ(x)/φ(x_0))·λ_1φ(x_0)/u_t. Beide Seiten sind gleich, also gilt c_x − q_x c_{x_0} = 0 auf statischen Zeilen. Zusammen gilt (c_x − q_xc_{x_0})⊙b_z(y) = 0 in jeder Koordinate.

**hergeleitet. Widerspruch über die erste gemischte Gleichung.** Es ist Ŵ(c_xb_z(y)) = W(a_1(x)b_z(y)) = x⊗y. Mit der Rückkehridentität gilt Ŵ(q_xc_{x_0}b_z(y)) = Ŵ(c_{x_0}b_z(E_xy)) = x_0⊗E_xy. Also ist x⊗y = x_0⊗E_xy. Für x unabhängig von x_0 folgt y = 0. **Das Lemma stimmt.** Gebraucht werden (B4) Gleichungen 1 und 2, die Linearität beider Pencils in z, der Grad eins von u auf bewegten Zeilen und die Konstanz aus §2.2. Die vierte Gleichung wird nicht gebraucht, wie der Bericht sagt.

### 2.4 Die Rangrechnung (22) und (ZW)

**übernommen (Quelle: Produktvariante §§2.1–2.5, Fable §§2.5, 3.1).** Die Budgets (BUD) stammen von diesen Stellen:

- 3s = 3m − l − τ − 3κ = 2m + λ − e − τ − 3κ. Das folgt aus d = m − ρ − κ (Produktvariante (12)), τ = 3ρ − l und λ = m + e − l. Es ist Fables (B3a). Mit λ ≥ 0 folgt 2m ≤ e + τ + 3κ + 3s, das ist Produktvariante (17).
- τ + κ ≤ 6e folgt aus Produktvariante (11) und (12), also aus τ + 2δ ≤ 6e und κ ≤ 2δ.
- κ ≤ τ steht in Produktvariante §2.5.
- rk G_x ≤ τ + κ gilt für jedes x ∉ Fx_0. Das ist der Beweis von Produktvariante (14), und Fable (B3c) weist darauf hin, dass er nur die Unabhängigkeit modulo x_0 braucht. Ich habe das nachgelesen. Der Partner w mit rk F_w = ρ und w ∉ ⟨x_0, u⟩ existiert über jedem unendlichen F. Die Bilder I_u, I_w, I_{v′} spannen zusammen das Bild von L auf, weil F_x nur von x mod x_0 abhängt. Die Endlichkeit von K geht in (14) nicht ein. Die konstante Basis x_1, x_2, x_3 aus §2.1 des Berichts ist also zulässig.

**hergeleitet.** Es ist D_* ⊂ D, und D/D_* hat Dimension c. Die Abbildung D_* → Y/D_* aus E_{x_i}, gefolgt von Y/D_* → Y/D, ist G_{x_i}|D_*, mit Rang höchstens τ + κ. Der Kern von Y/D_* → Y/D hat Dimension c, also hat E_{x_i}: D_* → Y/D_* höchstens Rang τ + κ + c. Der Schnitt der drei Kerne hat deshalb mindestens Dimension (s − c) − 3(τ + κ + c). Dieser Schnitt ist {y ∈ D_* : E_{x_i}y ∈ D_* für i = 1, 2, 3}, und das ist nach P2 genau D_{*,1}. Nach dem Lemma ist er null. Es folgt s ≤ 3(τ+κ) + 4c ≤ 3(τ+κ) + 24b_mov. **(22) stimmt.**

**hergeleitet.** Einsetzen: 2m ≤ e + τ + 3κ + 3s ≤ e + 10τ + 12κ + 72b_mov. Wegen κ ≤ τ ist 10τ + 12κ ≤ 11(τ+κ), und mit τ + κ ≤ 6e folgt 2m ≤ 67e + 72b_mov. **(ZW) stimmt.** Auch die Folgerungen in §0 des Berichts stimmen nach. Bei b_mov ≤ Ce gilt r ≥ (6 + 2/(67+72C))m. Bei e = o(m) muss b_mov ≥ m/36 − 67e/72 sein.

### 2.5 (STAB)

**übernommen (Quelle: Opus-Gegenlesung DS §§2.4, 3.2; Produktvariante (11)).** Ist D^∨ oder H^∨ unter A stabil, so gilt rk(M_w|ker M_z) ≤ Δ. Bei stabilem H^∨ ist der Rang null. Es ist M_w = diag(u(w))^{−1}Ψ_w, also ist dieser Rang gleich b_mov. Außerdem gilt Δ ≤ υ nach (SB), und υ = 3e − (h − l) ≤ 3e wegen h − l ≥ τ/2 + δ ≥ 0, nach Produktvariante (11).

**hergeleitet.** Aus (ZW) folgt 2m ≤ 67e + 72·3e = 283e, also r ≥ (6 + 2/283)m. Bei stabilem H^∨ folgt 2m ≤ 67e, also r ≥ (6 + 2/67)m. **(STAB) folgt, soweit der Auftrag fragt.**

**hergeleitet (Präzisierung P3).** Aus Δ = 0 folgt dim D^∨ = dim H^∨. Mit D^∨ ⊂ AD^∨ ⊂ H^∨ aus (N) ergibt sich D^∨ = AD^∨ = H^∨. Damit ist H^∨ stabil, ohne weitere Annahme. Die Opus-Gegenlesung DS §2.4 führt diesen Schluss für υ = 0 aus. Er gilt wörtlich für Δ = 0. Die Aussage „Ist Δ=0, so sogar r≥(6+2/67)m“ in §0 des Berichts gilt deshalb für jede Zerlegung mit Δ = 0, nicht nur in der Klasse der stabilen Fälle.

### 2.6 Zusammenfassung der Präzisierungen zu Teil 1

**hergeleitet.** Keine dieser Präzisierungen ändert eine Aussage.

1. **P1 (§2.1 des Berichts, Satz „Der Raum ist über k definiert“).** Zur Äquivalenz gehört der Satz, dass jede Lösung des konstanten Systems y ∈ D und y_i = E_{x_i}y erzwingt. Siehe §2.2 oben.
2. **P2 (§2.2 des Berichts, erster Satz des Beweises, und §2.3, „Nach dem Lemma ist dieser Schnitt null“).** D_{*,1} ist über k definiert. Der Schnitt der drei Kerne ist D_{*,1}, weil E_x linear in x ist und E_{x_0} = id gilt.
3. **P3 (§0 des Berichts).** Die Konstante 2/67 bei Δ = 0 gilt ohne Stabilitätsannahme. Siehe §2.5.

## 3. Teil 2: §4.1 und (K1)

### 3.1 Herleitung von (R_k) ohne Division

**hergeleitet.** Sei y ∈ D_{k−1} und p ∈ Sym^kX mit Koeffizienten in k, bezüglich der konstanten Basis x_0, …, x_3. Sei x konstant und ν = b_z(y)/u^k. Leite b_z(ε_k(p)) = ν·p(a_z) koordinatenweise nach z ab. Weil b_0, b_1 konstant sind, ist die linke Seite b_1(ε_kp) + b_z((ε_kp)′). Weil p konstante Koeffizienten hat und a_z(x_i)′ = a_1(x_i) gilt, ist die rechte Seite ν′·p(a_z) + Σ_i ν·(∂_ip)(a_z)·a_1(x_i). Das ist nur die Leibnizregel für die Derivation d/dz auf k(z). Sie verschwindet auf k und braucht keine Charakteristikannahme. Multipliziere mit a_z(x) und wende W an:

- Links: W(a_z(x)b_1(ε_kp)) = −x⊗ε_k(p) nach der dritten Gleichung, und W(a_z(x)b_z(·)) = 0 nach der ersten.
- Rechts: a_z(x)p(a_z) = (xp)(a_z). Weiter ist ν(∂_ip)(a_z)a_z(x) = ν(x∂_ip)(a_z) = b_z(ε_k(x∂_ip)), weil x∂_ip ∈ Sym^kX. Die zweite Gleichung gibt dann x_i⊗ε_k(x∂_ip).

Es folgt W(ν′(xp)(a_z)) = −x⊗ε_k(p) − Σ_i x_i⊗ε_k(x∂_ip). Für c = Σ_j x_jp_j mit konstanten p_j summiert man und benutzt ∂_ic = p_i + Σ_j x_j∂_ip_j. Diese Produktregel für formale Ableitungen gilt in jeder Charakteristik. Man erhält (R_k) für konstante c. Beide Seiten sind F-linear in c, also gilt (R_k) auf ganz Sym^{k+1}X. Nirgends wird durch k + 1 geteilt. **Die Herleitung stimmt.** Sie stimmt mit Fable §3.3 überein. Fable hatte die Charakteristik nur im Euler-Schritt danach gebraucht, nicht in (R_k).

**hergeleitet.** ε_k ist wohldefiniert. Zu Monomen existiert es durch die Rekursion über E_{x^(1)}y ∈ D_{k−2}. Es ist eindeutig, weil b_z injektiv ist, und deshalb linear fortsetzbar. Im Bericht steht das nicht ausdrücklich, Fable §3.3 führt es aus.

### 3.2 Induktion und Abstieg auf die p-te Wurzel

**hergeleitet. Aussage S(k).** Für jedes 0 ≠ y ∈ D_{k−1} ist c ↦ b_z(y)⊙c(a_z) auf Sym^{k+1}X injektiv. Bei k = 0 genügt y ∈ Y. Ist zusätzlich y ∈ D_k, so ist ε_{k+1} injektiv. Der zweite Teil folgt sofort aus dem ersten, wegen b_z(ε_{k+1}(c)) = b_z(y)c(a_z)/u^{k+1}.

**hergeleitet. Anfang.** Sei a_z(c)⊙b_z(y) = 0. In jeder Koordinate ist dann ν_t = 0 in F, also auch ν_t′ = 0, oder es ist a_z(c)_t = 0. Also ist ν′⊙a_z(c) = 0, und (R_0) gibt c⊗y = 0. Mit y ≠ 0 folgt c = 0.

**hergeleitet. Schritt (starke Induktion, Präzisierung Q1).** Sei k ≥ 1, und S(k′) gelte für alle k′ < k. Sei 0 ≠ y ∈ D_{k−1} und ν⊙c(a_z) = 0. Wie oben ist ν′⊙c(a_z) = 0. Nach (R_k) ist Σ_i x_i⊗ε_k(∂_ic) = 0. Nach S(k−1), zweiter Teil, ist ε_k injektiv, denn y ∈ D_{k−1}. Also ist ∂_ic = 0 für alle i. Ist c ≠ 0, so ist jeder Exponent jedes vorkommenden Monoms durch p teilbar, denn ∂_i bildet verschiedene Monome auf verschiedene Monome ab. Dann teilt p den Grad k + 1. Über F′ = F(c_α^{1/p}) ist c = g^p mit g ≠ 0 homogen vom Grad j = (k+1)/p ≤ k. Es gilt c(a_z) = g(a_z)^p in F′^r. Auf dem Träger von b_z(y) verschwindet daher g(a_z), also ist b_z(y)⊙g(a_z) = 0 über F′. Das widerspricht S(j−1) für dasselbe y. S(j−1) ist anwendbar, weil j − 1 < k und y ∈ D_{k−1} ⊂ D_{j−2}. Die Injektivität der F-linearen Abbildung Sym^jX → F^r bleibt beim Übergang zu F′ erhalten. Die Ableitung wird nur über F benutzt, vor dem Abstieg. **Der Induktionsschritt stimmt.** Der Bericht drückt die starke Induktion mit dem Satz „bei einem festen y aus einer tieferen Schicht stehen sämtliche Aussagen niedrigeren Grades … zur Verfügung“ aus. Gemeint ist genau die Inklusion D_{k−1} ⊂ D_{j−2}.

### 3.3 Folgerung (26)

**hergeleitet.** Ist 0 ≠ y ∈ D_j, so ist ε_{j+1}: Sym^{j+1}X → Y nach S(j) injektiv. Also gilt C(4+j, 3) = dim Sym^{j+1}F^4 ≤ m. **(26) stimmt**, in jeder Charakteristik. Damit ist auch Fables (B4) ohne die dortige Charakteristikbedingung bewiesen, soweit diese Lesung trägt.

### 3.4 (K1) in §4.2

**hergeleitet.** Ich habe Fables Lemma (Eine Richtung) aus §3.4 nachgelesen. Teil (a) folgt aus F_x(E_{x′}y) = F_{x′}(E_xy), Produktvariante (13). Teil (b) ist eine Induktion. Dort sind E_xE_{x′}y und E_{x′}E_xy beide definiert, weil E_{x′}y ∈ D_{j−1} ⊂ D und E_xy ∈ D_j ⊂ D. Sie sind gleich, weil b_z injektiv ist und q_xq_{x′} = q_{x′}q_x. Teil (c) folgt aus (b). Nichts davon hängt an der Charakteristik.

**hergeleitet.** Bei δ = 0 ist κ ≤ 2δ = 0. Eine Richtung x_1 maximalen Rangs hat dann ker F_{x_1} = N = D. Nach (26) ist D_{J_0} = 0, also s = Σ_{j=1}^{J_0} c_j. Nach dem Lemma ist c_j nicht zunehmend, und c_1 = rk G_{x_1} ≤ τ + κ = τ. Also ist s ≤ J_0τ. Mit (BUD) bei κ = 0 folgt 2m ≤ e + τ + 3s ≤ e + (3J_0+1)τ ≤ (18J_0+7)e, weil τ ≤ 6e. **(K1) stimmt, über jedem Körper.** Das ist Fables (B6) ohne die Charakteristikbedingung.

### 3.5 Präzisierungen zu Teil 2

**hergeleitet.** Keine dieser Präzisierungen ändert eine Aussage.

1. **Q1 (§4.1 des Berichts, Induktionsbeweis).** Die Induktion ist stark. Für j = (k+1)/p wird S(j−1) für dasselbe y benutzt, mit D_{k−1} ⊂ D_{j−2}. Siehe §3.2.
2. **Q2 (§4.1, „Zur Kontrolle“).** Konstante Basis und konstante Koeffizienten von p sind nötig, damit die Ableitung von p(a_z) nur Σ(∂_ip)(a_z)a_1(x_i) gibt. Erst danach wird F-linear fortgesetzt. Der Bericht verfährt so.
3. **Q3 (§4.2, „Einrichtungslemma“).** Gemeint ist Fables Lemma (Eine Richtung). Es ist charakteristikfrei. Damit gilt (K1) über jedem Körper, ohne die Bedingung „Charakteristik 0 oder größer als J_0 + 1“ aus Fables (B6).

## 4. Kontrollrechnung

**hergeleitet.** Ein Rechenblock von wenigen Minuten. Python 3 ohne Zusatzpakete. Ränge habe ich modulo p = 2³¹ − 1 an Zufallsstellen gerechnet. (R_1) und die Teilbarkeit habe ich exakt über ℚ geprüft. Getestet wurden die beiden Zerlegungen von ⟨4,2,4⟩ der Länge 26 aus der Opus-Gegenlesung DS §4: (a) `verfahren/4x2x4-r26-s001.json` und (b) `zf4.json` aus dem dortigen Hilfsskript `zf.py`. Beide haben m = 4, e = 2. Die Zahlen sind klein, und die Rechnung prüft vor allem, dass die Begriffe stimmen. Einen Beweis ersetzt sie nicht. Für (a) und (b) gelten die vier Gleichungen von (B4) exakt an zwei z-Werten.

```text
(b) zf4.json, Samen 1 und 2 (gleiche Zahlen):
m 4 e 2 dim L_z 6 dim L_* 6 b_mov 0 (20): True
s 1 dim D_* 1 c 0 (21): True
dim D_{*,1} 0 (Lemma 2.2 predicts 0)
static rows 20 of 26
l 6 rho 3 kappa 0 tau 3 (22): True  (ZW) 2m<=67e+72b_mov: True
(a) 4x2x4-r26-s001.json, Samen 1 und 2 (gleiche Zahlen):
m 4 e 2 dim L_z 6 dim L_* 6 b_mov 0 (20): True
s 0 dim D_* 0 c 0 (21): True
dim D_{*,1} 0 (Lemma 2.2 predicts 0)
l 6 rho 4 kappa 0 tau 6 (22): True  (ZW) 2m<=67e+72b_mov: True
(b) exakt über Q, y in D_* konstant:
z = 2, -5/7, 11/3: rank of c -> b(y)c(a) on Sym^2: 10 of 10
(R_1) holds exactly at three z values: True
moving rows: 6  b_t(y) = gamma_t u_t on all of them: True
```

**hergeleitet.** Auswertung:

- In beiden Fällen ist ℒ_z = ℒ_* konstant, also b_mov = 0. Das passt zu rk(M_w|ker M_z) = 0 in der Opus-Gegenlesung DS §4.
- In (b) ist D eindimensional und konstant. Die Rückkehr verlässt D, also ist D_{*,1} = 0, wie das Lemma sagt. Auf allen sechs bewegten Zeilen gilt b_t(y) = γ_t·u_t. Das ist die erste Hälfte des Lemmabeweises.
- (R_1) gilt in (b) für alle zehn Monome von Sym² an drei z-Werten exakt. Die Auswertung c ↦ b(y)c(a) auf Sym² hat vollen Rang 10.

**offen.** Kein getestetes Beispiel hat D_1 ≠ 0 oder b_mov > 0. Die Charakteristik-p-Fälle von §4.1 sind an keiner Zerlegung geprüft. Die Formel `zf.py` teilt durch Differenzen 1, 2, 3 und gilt daher weder in Charakteristik 2 noch in Charakteristik 3.

Skripte. `zw_check.py` (Aufruf `python3 zw_check.py <json> <seed>`) prüft (B4), (20), (21), das Lemma und (22):

```python
# Sanity check for Moonshot "Steigung n4" sec. 2 ((20),(21),(22), Lemma 2.2) and sec. 4.1 ((R_1), (AS) degree 2)
# on a decomposition of <4,2,m> in the JSON format of verfahren/. Ranks mod p at random points; (R_1) exactly over Q.
import json, sys, random
from fractions import Fraction as Fr
p = 2**31 - 1
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
d = json.load(open(sys.argv[1])); n, m, r = d['n'], d['m'], d['rank']; e = r - 6*m
def fq(s):
    s = str(s)
    if '/' in s: a, b = s.split('/'); return Fr(int(a), int(b))
    return Fr(int(s))
U = [[[fq(c) for c in row] for row in P['u']] for P in d['products']]
V = [[[fq(c) for c in row] for row in P['v']] for P in d['products']]
Wt = [[[fq(c) for c in row] for row in P['w']] for P in d['products']]
# pencils: a_z(x)_t = sum_i x_i (U0 + z U1), b_z(y)_t = sum_j y_j (V1 - z V0)
A0 = [[U[t][i][0] for i in range(n)] for t in range(r)]; A1 = [[U[t][i][1] for i in range(n)] for t in range(r)]
B0 = [[V[t][1][j] for j in range(m)] for t in range(r)]; B1 = [[-V[t][0][j] for j in range(m)] for t in range(r)]
dot = lambda row, v: sum(a*b for a, b in zip(row, v))
def az(z, x): return [dot(A0[t], x) + z*dot(A1[t], x) for t in range(r)]
def a1(x): return [dot(A1[t], x) for t in range(r)]
def bz(z, y): return [dot(B0[t], y) + z*dot(B1[t], y) for t in range(r)]
def b1(y): return [dot(B1[t], y) for t in range(r)]
def Wap(c, tr):
    out = [Fr(0)]*(n*m)
    for t in range(r):
        if c[t]:
            for i in range(n):
                for j in range(m):
                    out[i*m+j] += c[t]*(Wt[t][j][i] if tr else Wt[t][i][j])
    return out
E = lambda N, i: [1 if k == i else 0 for k in range(N)]
mul = lambda x, y: [a*b for a, b in zip(x, y)]
z0 = Fr(7, 3)
for tr in (False, True):
    if all(Wap(mul(a1(E(n, i)), bz(z0, E(m, j))), tr) == [Fr(v) for v in E(n*m, i*m+j)] for i in range(n) for j in range(m)): break
else: sys.exit('no W orientation')
# exact check of (B4) at two z values
for zz in (Fr(2), Fr(-5, 7)):
    for i in range(n):
        for j in range(m):
            x, y = E(n, i), E(m, j)
            assert Wap(mul(az(zz, x), bz(zz, y)), tr) == [0]*(n*m)
            assert Wap(mul(a1(x), bz(zz, y)), tr) == E(n*m, i*m+j)
            assert Wap(mul(az(zz, x), b1(y)), tr) == [-v for v in E(n*m, i*m+j)]
            assert Wap(mul(a1(x), b1(y)), tr) == [0]*(n*m)
# ---------- mod p linear algebra
md = lambda v: (v.numerator * pow(v.denominator, p-2, p)) % p if isinstance(v, Fr) else v % p
def rref(rows, ncol):
    rows = [[md(x) for x in v] for v in rows]; piv = []; rk = 0
    for c in range(ncol):
        pr = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if pr is None: continue
        rows[rk], rows[pr] = rows[pr], rows[rk]; iv = pow(rows[rk][c], p-2, p); rows[rk] = [x*iv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [(x-f*y) % p for x, y in zip(rows[i], rows[rk])]
        piv.append(c); rk += 1
    return rows[:rk], piv
def rank(rows, ncol): return len(rref(rows, ncol)[0]) if rows else 0
def nullspace(rows, ncol):
    R, piv = rref(rows, ncol); free = [c for c in range(ncol) if c not in piv]; ker = []
    for fc in free:
        v = [0]*ncol; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = (-R[i][fc]) % p
        ker.append(v)
    return ker
# Psi_z as r x (n m) matrix, column (i,j) = a_z(e_i) b_z(e_j)
def Psi(z): return [[md(az(z, E(n, i))[t]*bz(z, E(m, j))[t]) for i in range(n) for j in range(m)] for t in range(r)]
def Psi_coef(k):  # constant coefficient matrices Psi^(k)
    out = []
    for t in range(r):
        row = []
        for i in range(n):
            for j in range(m):
                a0, a_1, bb0, bb1 = A0[t][i], A1[t][i], B0[t][j], B1[t][j]
                row.append(md([a0*bb0, a0*bb1 + a_1*bb0, a_1*bb1][k]))
        out.append(row)
    return out
N = n*m
Lstar = nullspace(Psi_coef(0) + Psi_coef(1) + Psi_coef(2), N)
zr, wr = random.randrange(2, p), random.randrange(2, p)
Pz, Pw = Psi(zr), Psi(wr)
Lz = nullspace(Pz, N)
img = [[sum(Pw[t][c]*v[c] for c in range(N)) % p for t in range(r)] for v in Lz]
bmov = rank(img, r)
print('m', m, 'e', e, 'dim L_z', len(Lz), 'dim L_*', len(Lstar), 'b_mov', bmov, '(20):', len(Lz)-len(Lstar) <= 2*bmov)
# constant x0 with u fully supported and degree one on moving rows; basis x1..x3 = standard vectors e1..e3
static = [rank([[md(v) for v in A0[t]], [md(v) for v in A1[t]]], n) <= 1 for t in range(r)]
while True:
    x0 = [random.randint(-9, 9) for _ in range(n)]
    if x0[0] == 0: continue
    if all(dot(A1[t], x0) != 0 for t in range(r) if not static[t]) and \
       all(dot(A0[t], x0) != 0 or dot(A1[t], x0) != 0 for t in range(r)):
        break
xs = [x0, E(n, 1), E(n, 2), E(n, 3)]
# D at section z (mod p): y with q_{x_i} b(y) in b(Y) <=> a(x_i) b(y) = u b(y_i)
def solve_D(constraint_rows_fn):
    # unknowns (y, y1, y2, y3) in F^{4m}; returns basis of the y-projection
    rows = constraint_rows_fn()
    ker = nullspace(rows, 4*m)
    proj = [v[:m] for v in ker]
    return [v for v in rref(proj, m)[0]] if proj else [], ker
def D_rows_section(z):
    u = [md(v) for v in az(z, x0)]; rows = []
    for i in range(1, 4):
        ai = [md(v) for v in az(z, xs[i])]
        for t in range(r):
            row = [0]*(4*m)
            for j in range(m):
                row[j] = ai[t]*md(bz(z, E(m, j))[t]) % p
                row[i*m+j] = (-u[t]*md(bz(z, E(m, j))[t])) % p
            rows.append(row)
    return rows
D, _ = solve_D(lambda: D_rows_section(zr))
s = len(D)
# D_*: x_i (x) y - x0 (x) y_i in L_*  <=>  orthogonal to (L_*)^perp ; L_* = nullspace of stacked coefficient matrices
Cst = Psi_coef(0) + Psi_coef(1) + Psi_coef(2)
def Dstar_rows():
    rows = []
    for i in range(1, 4):
        for crow in Cst:
            row = [0]*(4*m)
            for j in range(m):
                # coefficient of y_j in Cst . (x_i (x) e_j) and of y_i,j in -Cst . (x0 (x) e_j)
                row[j] = sum(crow[a*m+j]*md(xs[i][a]) for a in range(n)) % p
                row[i*m+j] = (-sum(crow[a*m+j]*md(x0[a]) for a in range(n))) % p
            rows.append(row)
    return rows
Dst, kerst = solve_D(Dstar_rows)
c = s - len(Dst)
print('s', s, 'dim D_*', len(Dst), 'c', c, '(21):', 0 <= c <= 6*bmov)
# D_{*,1}: y in D_* with E_{x_i} y in D_* for i=1..3 ; E_{x_i} y read off from kerst (unique)
# kerst basis vectors (y, y1, y2, y3); impose y_i in span(D_*) via projection onto complement
Dst_perp = nullspace(Dst, m) if Dst else [E(m, j) for j in range(m)]  # vectors orthogonal to D_* (standard pairing)
# parametrize: coefficients lambda over kerst; conditions: <perp, y_i> = 0
M = []
for i in range(1, 4):
    for w in Dst_perp:
        M.append([sum(w[j]*v[i*m+j] for j in range(m)) % p for v in kerst])
lam = nullspace(M, len(kerst)) if kerst else []
Dst1 = [[sum(l[k]*kerst[k][j] for k in range(len(kerst))) % p for j in range(m)] for l in lam]
print('dim D_{*,1}', rank(Dst1, m) if Dst1 else 0, '(Lemma 2.2 predicts 0)')
print('static rows', sum(static), 'of', r, 'x0', x0)
json.dump(dict(x0=x0, tr=tr), open(sys.argv[1] + '.meta', 'w'))
# profile numbers at section zr: l, rho, kappa, tau, and check (22)
u = [md(v) for v in az(zr, x0)]; ui = [pow(v, p-2, p) for v in u]
Bm = [[md(v) for v in bz(zr, E(m, j))] for j in range(m)]
qx = lambda x: [md(a)*b % p for a, b in zip(az(zr, x), ui)]
Pspan = [[a*b % p for a, b in zip(qx(E(n, i)), Bm[j])] for i in range(n) for j in range(m)]
l = rank(Pspan, r) - m
xr = [random.randrange(p) for _ in range(n)]
rho = rank(Bm + [[a*b % p for a, b in zip(qx(xr), Bm[j])] for j in range(m)], r) - m
kappa = m - s - rho; tau = 3*rho - l
print('l', l, 'rho', rho, 'kappa', kappa, 'tau', tau, '(22):', s <= 3*(tau+kappa) + 4*c, ' (ZW) 2m<=67e+72b_mov:', 2*m <= 67*e + 72*bmov)
```

`rk_check.py` (Aufruf nach `zw_check.py` mit derselben Datei: `python3 rk_check.py zf4.json`) prüft (R_1) und (AS) im Grad 2 exakt über ℚ:

```python
# exact check of (R_1) and (AS) degree 2 on zf4.json (needs zw_check.py run first for x0 / W orientation)
import json, sys, itertools
from fractions import Fraction as Fr
sys.argv = [sys.argv[0], sys.argv[1]]
src = open('zw_check.py').read().split('# ---------- mod p linear algebra')[0]
exec(src)
meta = json.load(open(sys.argv[1] + '.meta')); x0 = meta['x0']; tr = meta['tr']
xs = [x0, E(n, 1), E(n, 2), E(n, 3)]
def rref_q(rows, ncol):
    rows = [list(v) for v in rows]; piv = []; rk = 0
    for c in range(ncol):
        pr = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if pr is None: continue
        rows[rk], rows[pr] = rows[pr], rows[rk]; iv = 1/rows[rk][c]; rows[rk] = [x*iv for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c]; rows[i] = [x-f*y for x, y in zip(rows[i], rows[rk])]
        piv.append(c); rk += 1
    return rows[:rk], piv
def null_q(rows, ncol):
    R, piv = rref_q(rows, ncol); out = []
    for fc in [c for c in range(ncol) if c not in piv]:
        v = [Fr(0)]*ncol; v[fc] = Fr(1)
        for i, pc in enumerate(piv): v[pc] = -R[i][fc]
        out.append(v)
    return out
# constant coefficient matrices of Psi_z, stacked
Cst = []
for k in range(3):
    for t in range(r):
        Cst.append([[A0[t][i]*B0[t][j], A0[t][i]*B1[t][j] + A1[t][i]*B0[t][j], A1[t][i]*B1[t][j]][k] for i in range(n) for j in range(m)])
rows = []
for i in range(1, 4):
    for crow in Cst:
        row = [Fr(0)]*(4*m)
        for j in range(m):
            row[j] = sum(crow[a*m+j]*xs[i][a] for a in range(n))
            row[i*m+j] = -sum(crow[a*m+j]*x0[a] for a in range(n))
        rows.append(row)
ker = null_q(rows, 4*m)
assert len(ker) >= 1
v = ker[0]; y = v[:m]; Ey = [y] + [v[i*m:(i+1)*m] for i in range(1, 4)]   # E_{x_0} y = y
print('y in D_* (constant):', y, ' E_{x_i}y:', Ey[1:])
def eps1(coeffs):  # eps_1 of linear form sum_b coeffs[b] X_b
    return [sum(coeffs[b]*Ey[b][j] for b in range(4)) for j in range(m)]
ok = True
for zz in (Fr(2), Fr(-5, 7), Fr(11, 3)):
    u = az(zz, x0); du = a1(x0); by = bz(zz, y); dby = b1(y)
    nup = [(dby[t]*u[t] - by[t]*du[t])/(u[t]**2) for t in range(r)]
    ax = [az(zz, xs[i]) for i in range(4)]
    for a_, b_ in itertools.combinations_with_replacement(range(4), 2):
        cval = [ax[a_][t]*ax[b_][t] for t in range(r)]
        lhs = Wap([nup[t]*cval[t] for t in range(r)], tr)
        rhs = [Fr(0)]*(n*m)
        for i in range(4):
            dc = [Fr(0)]*4
            if a_ == i: dc[b_] += 1
            if b_ == i: dc[a_] += 1
            e1 = eps1(dc)
            for a in range(n):
                for j in range(m):
                    rhs[a*m+j] -= xs[i][a]*e1[j]
        ok &= (lhs == rhs)
    # (AS) degree 2: c -> b(y) c(a) injective on Sym^2 (10-dim)
    vecs = [[by[t]*ax[a_][t]*ax[b_][t] for t in range(r)] for a_, b_ in itertools.combinations_with_replacement(range(4), 2)]
    print('z =', zz, ' rank of c -> b(y)c(a) on Sym^2:', len(rref_q(vecs, r)[0]), 'of 10')
print('(R_1) holds exactly at three z values:', ok)
```

`div_check.py` (Aufruf `python3 div_check.py zf4.json`) prüft die Teilbarkeit b_t(y) = γ_t u_t auf bewegten Zeilen:

```python
# Lemma 2.2, first half: for constant y in D_* and moving row t, b_t(z)(y) = gamma_t(y) u_t(z) with gamma_t in k
import sys
exec(open('rk_check.py').read().split("ok = True")[0])
static = [len(rref_q([A0[t], A1[t]], n)[0]) <= 1 for t in range(r)]
res = []
for t in range(r):
    if static[t]: continue
    u0, u1 = dot(A0[t], x0), dot(A1[t], x0); b0_, b1_ = dot(B0[t], y), dot(B1[t], y)
    res.append(b0_*u1 - b1_*u0 == 0)   # (b0 + z b1) proportional to (u0 + z u1)
print('moving rows:', len(res), ' b_t(y) = gamma_t u_t on all of them:', all(res))
```

`zf.py` ist wörtlich das Hilfsskript aus `erkundung/n2n/opus-gegenlesung-ds.md` §4 und wird hier nicht wiederholt.

## 5. Grenzen

- Eine Sitzung, ein Modell. Gegengelesen habe ich §2 bis einschließlich (STAB) sowie §4.1 und (K1) in §4.2. Nicht Gegenstand waren §3, §4.3, (23) für n ≥ 5 und der Zweirichtungsfall in §4.2. Dazu urteile ich nicht.
- Die Eingänge (KW), (DS), (SB), (N) und (ZS) habe ich nach der Opus-Gegenlesung DS übernommen. Die Budgets habe ich an den in §2.4 genannten Stellen der Produktvariante und von Fable nachgelesen, aber nicht neu gegengelesen. Ausgenommen ist rk G_x ≤ τ + κ für beliebiges x ∉ Fx_0: diesen Schritt habe ich nachvollzogen, weil das Urteil zu (22) an ihm hängt.
- Yangs Lemmata 10 und 11, die in (11) der Produktvariante eingehen, habe ich nicht gelesen.
- Die Rechnung deckt nur kleine Fälle mit b_mov = 0 und D_1 = 0 ab.
