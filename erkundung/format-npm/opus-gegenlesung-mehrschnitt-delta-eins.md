Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Mehrschnitt mit beweglichen Dualräumen, Δ ≥ 1 (Leser 1)

Auftrag: `erkundung/format-npm/auftrag-gegenlesung-mehrschnitt-delta-eins.md`, Abschnitt „Leser 1“. Leser: Claude Code (Opus 5.5). Lesestand: `main` bei Commit `8cfc4c866603b3c53e21180e441f55e80c3466e6`. (hergeleitet)

**Gelesen.** `CLAUDE.md`; aus `PROTOKOLL.md` Abschnitt 5; den Auftrag; M2 = `chatgpt-mehrschnitt-delta-eins.md` ganz; den Vorgänger `chatgpt-l2-restprofile.md` ganz, also (MS4); `auftrag-chatgpt-mehrschnitt-delta-eins.md` wegen der Profilliste, die M2 einsetzt; aus `opus-gegenlesung-l4-ms4.md` das Urteil und §8. Die Restliste habe ich in `opus-ch-luecken.md` gelesen: §§1–2, §§4–8 und die Anhänge A und B. Aus der Grundlage nach Bedarf: S1 = `chatgpt-stapleton-plus-eins.md` ganz; `antigravity-stapleton-potential.md` §2.1 bis §2.1.2. `antigravity-gegenlesung-ms4.md` habe ich nicht geöffnet. Alle Pfade liegen unter `erkundung/format-npm/`. Die Antwort von Leser 2 habe ich nicht gesehen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. (hergeleitet)

**Verbrauch.** Zwei Rechenblöcke von je unter einer Minute: 17:19 UTC (Schwellen auf der Restliste) und 17:20 UTC (Skript aus Anhang A der Restliste neu ausgeführt und mit Anhang B verglichen). Keine Subagenten, keine Fremdmodelle, kein Lean. (hergeleitet)

## Urteil

| Punkt | Gegenstand | Urteil |
|---|---|---|
| 1 | Blöcke, M2 §1 | **trägt.** Σ(d_ν − 1) ≤ Δ ≤ σ_w und b_ν ≥ d_ν sind (BLOCK) und die Definition von σ_w. S′_ν ⊆ H_ν ⊗ F folgt aus Ŵ* = diag(u₀)W₀*. Bei d_ν = 1 gilt Gleichheit, also ist S_ord konstant mit Dimension j − Σ_außergewöhnlich b_ν. |
| 2 | Konstanter Annullator E_ν, M2 §1 | **trägt.** Die Brent-Identität am Paar (P₀, v₀) gibt φ(x⊗y) = 0 für x ∈ N_ν und φ ∈ H_ν ⊗ F. E_ν ist der gemeinsame Kern von Formen, die über K definiert sind. Deshalb gilt E_ν ⊗ F ⊇ N_ν und dim_K E_ν ≥ n − d_ν. |
| 3 | (MM), M2 §2 | **trägt.** Beide Abbildungen K(z₁, z₂) → L sind Körpereinbettungen, die K festhalten. Dabei gehen P₀ auf p₁ bzw. p₂ und S1 (5) samt Rang 2j + B_* unverändert mit. Modulo D tötet jeder Schnitt seine eigene Kopie. Mit p₀ = (0, 0, 1) erzeugt der Spur-1-Schnitt ganz Q, bei c = 2 über die produktweise Verschiebung, bei c = 1 über die Gerade E*. |
| 4 | Blockpreis (M), M2 §2 | **trägt.** Gewöhnliche Blöcke liegen in beiden Kopien im selben Raum H_ν ⊗ L, Blöcke in J verschwinden auf E⊗Y, alle übrigen Blöcke kosten pro Kopie höchstens b_ν. |
| 5 | Blockfälle, M2 §3 | **trägt.** Alle drei Rechnungen sind nachgerechnet. Die Hilfsschranke b_I ≤ w + B_* folgt aus dem Einschnitt mit E ⊆ E_I, dim E = 1. Die Fallunterscheidung ist für 1 ≤ Δ ≤ 2 vollständig. |
| 6 | Tabelle und Schwelle, M2 §3 | **trägt.** Alle 13 Zeilen (21 Profile) sind nachgerechnet, auch w, σ_w und B_* aus den Profilen. Das Maximum der Obergrenzen ist 11, also fällt der Teilfall Δ ≥ 1 ab m = 12, in L3 schon ab m = 10. |
| 7 | Zusammensetzung | **trägt, relativ** zu S1 (einschließlich §7.3/§7.4), (BLOCK), (MS4) bei a = 2 und der Restliste. Ich habe die Schwellen auf allen Restprofilen nachgerechnet. Ab m = 13 fällt jedes Restprofil von L1, ab m = 14 jedes von L3. Daraus folgen R_K(⟨4,3,m⟩) ≥ 7m + 4 für m ≥ 13 und R_K(⟨5,3,m⟩) ≥ 8m + 5 für m ≥ 14. Die Zusammensetzung braucht weder (KZ-Q) noch (KZ) 5. |

Kein Punkt trägt nicht, und keiner trägt mit Lücke. Die Abbruchregel kam nicht zur Anwendung. Kleinere Anmerkungen ohne Einfluss auf das Urteil stehen in Abschnitt 8. (hergeleitet)

## 1. Blöcke (M2 §1)

**übernommen (S1 §§3, 4.3; AG §2.1.1).** Es ist D^∨ = (𝒜𝒦)^⊥, G = 𝒜D^∨ ⊆ 𝒦^⊥ = im Ŵ*, Ŵ = W diag(u) mit dem konstanten W (dort W, in M2 W₀) und u = A_{x₀}. Nach AG §2.1.1 Schritt 1 ist Stab(G) ⊆ F^S, S = supp D^∨, eine unitale Unteralgebra mit Projektorbasis 1_{I_ν}. Also gilt G = ⊕ G_ν mit G_ν = G ∩ F^{I_ν}. Schritt 2, (BLOCK) mit Mirandola–Zémor Thm. 3.3, gibt dim G_ν ≥ d_ν + dim D_ν − 1 mit D_ν = 1_{I_ν}D^∨ ≠ 0 und Σ(d_ν − 1) ≤ Δ. Δ ≤ σ_w steht in der Definition von σ_w (AG §2.1). (übernommen)

**hergeleitet.** Aus D_ν ≠ 0 folgt b_ν ≥ d_ν. Das ist genau die Lesart von M2. „Die Projektion erzeugt G_ν“ heißt G_ν = 𝒜_ν D_ν, und G_ν ≠ 0, weil I_ν ⊆ S.

**hergeleitet.** S′_ν ⊆ H_ν ⊗ F: Sei φ ∈ S′_ν. Dann ist Ŵ*φ ∈ G_ν auf I_ν getragen. Wegen Ŵ* = diag(u₀)W₀* und u₀ ∈ (F^×)^r ist W₀*φ ebenfalls auf I_ν getragen. Zugleich liegt W₀*φ in im W₀* ⊗ F = (ker W₀)^⊥ ⊗ F. Der Schnitt mit einem Koordinatenraum vertauscht mit der Skalarerweiterung. Also ist W₀*φ ∈ ((ker W₀)^⊥ ∩ K^{I_ν}) ⊗ F und φ ∈ H_ν ⊗ F. W₀* ist injektiv, weil W₀ surjektiv ist (S1 §3), also ist H_ν wohldefiniert.

**hergeleitet.** Gleichheit bei d_ν = 1: Wegen 1 ∈ 𝒜 ist 𝒜_ν = F·1_{I_ν}, jedes q_x ist auf I_ν ein Skalar c_x. Sei φ ∈ H_ν ⊗ F und g = Ŵ*φ. Dann ist g ∈ 𝒦^⊥ und auf I_ν getragen. Für q ∈ 𝒜 und κ ∈ 𝒦 gilt ⟨g, qκ⟩ = c_q⟨g, κ⟩ = 0. Also ist g ∈ D^∨ ⊆ G und damit g ∈ G ∩ F^{I_ν} = G_ν. Das gibt H_ν ⊗ F ⊆ S′_ν, mit dem vorigen Absatz Gleichheit und dim_K H_ν = b_ν. Sind alle Blöcke gewöhnlich, so ist G = ⊕G_ν ⊆ D^∨, also Δ = 0. Die H_ν haben unter W₀* disjunkte Träger, ihre Summe ist direkt. S_ord = ⊕_gewöhnlich H_ν hat Dimension Σ_gewöhnlich b_ν = j − Σ_außergewöhnlich b_ν.

**hergeleitet.** Folgerung für später: Bei Δ ≥ 1 gibt es mindestens einen außergewöhnlichen Block. Das braucht Punkt 5.

## 2. Konstanter Annullator E_ν (M2 §1)

**hergeleitet.** N_ν := {x ∈ X_F : α_t(xP₀) = 0 für alle t ∈ I_ν}. Die Abbildung x ↦ (α_t(xP₀))_{t∈I_ν} unterscheidet sich von x ↦ 1_{I_ν}q_x nur um die invertierbare Diagonale diag(u)|_{I_ν}. Ihr Bild hat Dimension d_ν = dim 𝒜_ν, also gilt dim N_ν = n − d_ν. Das ist der Raum K_ν aus AG §2.1.1 Schritt 3.

**hergeleitet.** Brent am Paar (P₀, v₀) mit P₀v₀ = 1: Für x ∈ X_F und y ∈ Y_F gilt x⊗y = Σ_t α_t(xP₀)β_t(v₀yᵀ)O_t. Das ist die Identität Ŵ(q_xD_y) = x⊗y aus S1 §4.3, vor der Normierung. Sei φ ∈ H_ν ⊗ F. Dann ist φ(O_t) = (W₀*φ)_t, und das verschwindet außerhalb von I_ν. Auf I_ν verschwindet α_t(xP₀) für x ∈ N_ν. Also ist φ(x⊗y) = 0. Das ist dieselbe Rechnung wie AG §2.1.1 Schritt 3, nur mit H_ν ⊗ F statt R_ν.

**hergeleitet.** Abstieg nach K: Wähle K-Basen φ₁, …, φ_b von H_ν und y₁, …, y_m von Y_K. E_ν ist der gemeinsame Kern der endlich vielen K-linearen Formen x ↦ φ_a(x⊗y_c). Jede Form x ↦ φ(x⊗y) mit φ ∈ H_ν ⊗ F, y ∈ Y_F ist eine F-Linearkombination davon. Der gemeinsame Kern eines über K definierten linearen Systems vertauscht mit der Skalarerweiterung. Also ist E_ν ⊗ F gleich dem gemeinsamen Kern aller dieser Formen über F, und N_ν ⊆ E_ν ⊗ F. Damit gilt dim_K E_ν = dim_F(E_ν ⊗ F) ≥ n − d_ν. Die Nullrichtungen N_ν selbst müssen nicht über K definiert sein. Das sagt M2 richtig.

## 3. (MM) (M2 §2)

**hergeleitet.** Generizität: Es ist v = (s, t, 1)ᵀ, p₁ = (1, z, −s−tz), p₂ = (1, z′, −s−tz′). Die Elemente z und −s−tz sind algebraisch unabhängig über K, denn s kommt nur im zweiten vor. Ebenso z′ und −s−tz′. Also sind φ_j: K(z₁, z₂) → L mit φ_j(P₀) = p_j Körpereinbettungen, die K festhalten. Es gilt p_jv = 0. p₁ und p₂ sind unabhängig, denn beide haben erste Koordinate 1, und p₁ − p₂ = (0, z − z′, −t(z − z′)) ≠ 0. Also bilden sie eine Basis von v^⊥ (Dimension 2, weil V = K³).

**hergeleitet.** Transport: Alles in S1 §§3–4.3 ist über F = K(z₁, z₂) gebaut: die Wahl von x₀, u, 𝒜, 𝒦, D^∨, G, die Blockpartition, S′ und der Zeilenraum 𝓡 von M. Die Daten α_t, β_t, O_t sind über K. Eine Körpereinbettung erhält lineare Inklusionen, Dimensionen und Ränge. Nach Skalarerweiterung auf L gelten also an p_j: S′_j^{⊕2} ⊆ 𝓡_j, dim S′_j = j, dim 𝓡_j = 2j + B_*, mit T_j = ker p_j und der Basis v_i^{(j)} = e_i − φ_j(z_i)e₀. Die Blockpartition ist eine Partition der Indexmenge. Sie ist an beiden Punkten dieselbe, ebenso b_ν und d_ν. Die H_ν sind über K definiert, also unverändert. Das ist M2s Punkt (i) aus dem Abschnitt „offen“.

**hergeleitet.** Restbudget an p_j: Für v ∈ T_j schreibe v = Σ_i c_i v_i^{(j)}. Sei π_v: (X⊗Y)^{*⊕2} → (X⊗Y)*, (ψ₁, ψ₂) ↦ c₁ψ₁ + c₂ψ₂, die Einschränkung längs x⊗y ↦ x⊗(c₁y, c₂y). Die normierte Zeile t von M geht unter π_v auf u_t⁻¹·[L_t(p_j) ⊗ B_t(v)]. Es gilt π_v(S′_j^{⊕2}) = S′_j, und das liegt nach Einschränkung auf E⊗Y in D. Also hat das Bild von 𝓡_j in Q höchstens die Dimension dim 𝓡_j − 2j = B_*. Die Skalare u_t ≠ 0 ändern den Spann nicht. Also gilt dim span_t [A_t(p_j)⊗B_t(v)] mod D ≤ B_*. Damit sind Zeilenrauminklusion und Restbudget an beiden Punkten gezeigt. Das ist zugleich eine knappere Fassung des Schritts „Q_E⊗T* und dann Auswertung“ aus M2 und (MS4).

**hergeleitet.** Erzeugung bei c = 2: Setze p₀ = (0, 0, 1), dann ist p₀v = 1. Brent bei A = xp₀, B = vyᵀ gibt x⊗y = Σ_t α_t(xp₀)β_t(vyᵀ)O_t. Für jede Form ψ auf X⊗Y gilt also ψ = Σ_t ψ(O_t)·[L_t(p₀)⊗B_t(v)]. Jede Form auf E⊗Y setzt sich auf X⊗Y fort. Also spannen die A_t(p₀)⊗B_t(v) ganz (E⊗Y)* und damit Q. A_t: V* → E* geht von Dimension 3 nach 2 und hat einen Kernvektor κ_t ≠ 0 über K. κ_t(v) = κ_{t,0}s + κ_{t,1}t + κ_{t,2} ist nicht null. p′_t = p₀ − κ_t/κ_t(v) liegt in v^⊥, und A_t(p′_t) = A_t(p₀). Mit p′_t = λ_tp₁ + μ_tp₂ ist A_t(p₀)⊗B_t(v) = λ_t A_t(p₁)⊗B_t(v) + μ_t A_t(p₂)⊗B_t(v). Es werden nur die beiden Schranken an p₁ und p₂ addiert. Für p′_t wird keine Schranke benutzt. Also gilt dim Q ≤ 2B_*.

**hergeleitet.** Erzeugung bei c = 1: E* ist eine Gerade. Ist A_t ≠ 0, so ist A_t(p₁) = A_t((1, z, −s−tz)) ≠ 0, denn 1, z und −s−tz sind über K linear unabhängig. Dann ist A_t(p₀) ein L-Vielfaches von A_t(p₁), und die Zeile t des Spur-1-Schnitts liegt im Spann des Schnitts p₁. Ist A_t = 0, so trägt die Zeile nichts bei. Also gilt m − dim D ≤ B_*.

**hergeleitet.** Die Spur-1-Zeilen gehen nur in die Erzeugung ein, nicht in ein Budget. Q und D sind über L definiert und müssen nicht über K konstant sein. Das genügt, weil beide Budgets und die Erzeugung im selben Raum Q stattfinden. (MM) trägt.

## 4. Blockpreis (M) (M2 §2)

**hergeleitet.** An beiden Punkten ist S′_j = ⊕_ν S′_{ν,j} mit S′_{ν,j} ⊆ H_ν ⊗ L, nach Punkt 1, transportiert. Zerlege D = Σ_j S′_j|_{E⊗Y} blockweise:

- Gewöhnliche ν: S′_{ν,j} = H_ν ⊗ L an beiden Punkten. Zusammen tragen sie höchstens dim S_ord = j − Σ_außergewöhnlich b_ν bei.
- ν außergewöhnlich, ν ∈ J: H_ν verschwindet auf E⊗Y_K, also auch H_ν ⊗ L auf E_L⊗Y_L. Beitrag null.
- ν außergewöhnlich, ν ∉ J: Jede Kopie hat Dimension b_ν, also höchstens c·b_ν zusammen.

Das ist (M). Für J wird nur H_ν|_{E⊗Y} = 0 gebraucht, und das gilt bei E ⊆ E_ν nach Definition von E_ν. Eine kleine konstante Hülle eines außergewöhnlichen Blocks wird nicht benutzt.

## 5. Blockfälle (M2 §3)

**hergeleitet.** Vollständigkeit: Nach Punkt 1 gibt es bei Δ ≥ 1 einen außergewöhnlichen Block, und es gilt Σ(d_ν − 1) ≤ Δ. Bei Δ = 1 ist das genau ein Block mit d = 2. Bei Δ = 2 bleiben ein Zweierblock, zwei Zweierblöcke oder ein Dreierblock. Alle übrigen Blöcke sind gewöhnlich. Die Fallunterscheidung ist für Δ ≤ 2 vollständig.

**hergeleitet.** Ein Zweierblock: dim E_I ≥ n − 2 ≥ 2, also gibt es E ⊆ E_I mit dim E = 2. Mit c = 2 und J = {I} geben (MM) und (M) 2m ≤ (j − b_I) + 2B_* = m + w − b_I + 2B_*. Mit b_I ≥ 2 folgt m ≤ w + 2B_* − 2.

**hergeleitet.** Zwei Zweierblöcke mit b₁ ≥ b₂: E ⊆ E₁, dim E = 2, J = {1}. Es gilt dim D ≤ j − b₁ − b₂ + 2b₂ = j − (b₁ − b₂) ≤ j, also 2m ≤ j + 2B_* und m ≤ w + 2B_*. Das ist richtig, wenn auch nicht scharf (es fehlt der Abzug b₁ − b₂).

**hergeleitet.** Dreierblock: dim E_I ≥ n − 3 ≥ 1. Mit c = 1, E ⊆ E_I, J = {I} folgt m ≤ (j − b_I) + B_*, also b_I ≤ w + B_*. Mit c = 2, einem beliebigen konstanten Zweierraum E und J = ∅ folgt 2m ≤ j + b_I + 2B_*, also m ≤ w + b_I + 2B_* ≤ 2w + 3B_*. b_I ist in beiden Rechnungen dieselbe Zahl, denn sie ist die Dimension desselben Blocks G_I über F. Der Transport erhält sie. Dass die beiden Hilfsschnitte verschiedene E und verschiedene Körper L benutzen, schadet nicht.

## 6. Tabelle und Schwelle (M2 §3)

**hergeleitet (Rechnung).** Aus den Profilen (u, δ, q, l, k, h, w) habe ich nachgerechnet: B_* = l − 2w, und σ_w = w − (h − de) mit de = 9 (L1) bzw. 16 (L3). Alle Werte stimmen mit dem Auftrag und mit Anhang B der Restliste überein. Die Spalte Δ = 1 ist w + 2B_* − 2, die Spalte Δ = 2 (nur bei σ_w = 2) ist max(w + 2B_* − 2, w + 2B_*, 2w + 3B_*).

| Lücke | Profil (kurz) | w, σ_w, B_* | Δ = 1: m ≤ | Δ = 2: m ≤ |
|---|---|---|---:|---:|
| L1 | (0,1,1,4,5,8,0) | 0, 1, 4 | 6 | – |
| L1 | (0,1,2,5,5,8,0) | 0, 1, 5 | 8 | – |
| L1 | (0,1,2,5,5,8,1) | 1, 2, 3 | 5 | max(5, 7, 11) = 11 |
| L1 | (0,1,2,5,5,9,1) | 1, 1, 3 | 5 | – |
| L1 | (0,2,2,5,k,9,1), k = 5, 6, 7 | 1, 1, 3 | 5 | – |
| L1 | (0,2,4,7,k,10,2), k = 5, 6, 7 | 2, 1, 3 | 6 | – |
| L1 | (0,2,6,9,k,11,3), k = 6, 7 | 3, 1, 3 | 7 | – |
| L1 | (1,1,2,6,k,10,2), k = 5, 6 | 2, 1, 2 | 4 | – |
| L1 | (1,1,4,8,6,11,3) | 3, 1, 2 | 5 | – |
| L1 | (1,1,6,10,6,12,4) | 4, 1, 2 | 6 | – |
| L3 | (0,1,3,7,7,16,1) | 1, 1, 5 | 9 | – |
| L3 | (0,1,4,8,7,17,2) | 2, 1, 4 | 8 | – |
| L3 | (0,2,2,6,k,16,1), k = 8, 9, 10 | 1, 1, 4 | 7 | – |

**hergeleitet.** Das sind 16 Profile in L1 und 5 in L3, wie in M2. Das Maximum ist 11, also fällt der Teilfall Δ ≥ 1 für alle 21 Profile ab m = 12. In L3 allein ist das Maximum 9 (Schwelle 10), in L1 bei Δ = 1 allein 8 (Schwelle 9). Die Tabelle von M2 stimmt Zeile für Zeile. Nicht gezeigt ist, dass 12 optimal ist. Das sagt M2 auch nicht.

## 7. Zusammensetzung

**übernommen (`opus-gegenlesung-l4-ms4.md` §8).** (MS4) gilt bei a = 2, dim E = 2, für Profile mit Δ = 0 als 2m − j ≤ 2B_*, also m ≤ w + 2B_*. (übernommen)

**hergeleitet.** Unabhängige Bestätigung aus M2: Bei Δ = 0 sind alle Blöcke gewöhnlich. (M) mit c = 2 und beliebigem konstantem Zweierraum E gibt dim D ≤ j, und (MM) liefert dieselbe Ungleichung. M2 enthält (MS4) bei a = 2 also als Spezialfall. Die Zusammensetzung hängt deshalb nicht allein an der älteren Lesung.

**hergeleitet (Rechnung).** Schwellen auf der Restliste. Gezählt habe ich alle Zeilen von Anhang B mit Bereich „…end“ und Markierung „rest“, „KZQ“, „KZQ/rest“ oder „KZ5“, also auch die Profile, die (KZ-Q) oder (KZ) 5 streichen. Für jedes Profil ist die Schwelle das kleinste m, ab dem jedes zulässige Δ ∈ {0, …, σ_w} ausgeschlossen ist: Δ = 0 über m ≤ w + 2B_*, Δ ≥ 1 über Punkt 5. Ergebnis:

| Lücke | σ_w = 0, Δ = 0 | σ_w ≥ 1, Δ = 0 | σ_w ≥ 1, Δ ≥ 1 | Gesamt | Profile, die die Schwelle bestimmen |
|---|---:|---:|---:|---:|---|
| L1 | 13 | 11 | 12 | **13** | (0,2,6,9,k,11,2; σ_w 0, B_* 5), k = 6, 7: m ≤ 2 + 10 = 12 |
| L3 | 14 | 12 | 10 | **14** | (0,1,4,8,7,17,1; σ_w 0, B_* 6): m ≤ 1 + 12 = 13 |

Die Zahlen 13 und 14 für die σ_w = 0-Profile stimmen mit der Nachzählung des Begleitchats überein, die im Auftrag an ChatGPT steht.

**hergeleitet (Rechnung).** Vollständigkeit der Restliste: Die Zeilen mit σ_w ≥ 1, „rest“ und Bereich bis „end“ sind genau die 21 Profile aus dem Auftrag an ChatGPT. Daneben gibt es nur zwei Profile mit σ_w ≥ 1 und „rest“, nämlich (1,1,4,8,5,11,3) und (2,0,2,7,5,11,3). Beide treten nur bei m = 5 auf. Das Skript aus Anhang A der Restliste habe ich aus dem Berichtstext neu ausgeführt. Seine Ausgabe stimmt mit Anhang B überein, bis auf eine Leerzeile. Nach §2 der Restliste hängt die Profilmenge ab M* = 21 (L1) bzw. 41 (L3) nicht mehr von m ab, und das Skript zählt bis m = 150. „end“ heißt also alle m.

**hergeleitet.** Grenzen der Abhängigkeit:

- (KZ-Q) wird nicht gebraucht. Die drei Profile, die es streicht, haben σ_w = 0 und fallen nach (MS4): (3,0,0,6,6,12,3) ab m = 5, (2,1,2,7,6,12,3) ab m = 6, (2,1,4,9,6,13,4) ab m = 7.
- (KZ) 5 wird nicht gebraucht. (3,0,2,8,6,13,4) hat B_* = 0 und fällt nach (MS4) für jedes m ≥ 5.
- S1 §7.3/§7.4 wird gebraucht. Die acht Profile mit Markierung „S1par7“ und Bereich bis „end“ fielen ohne S1 §7 nach (MS4) und Punkt 5 erst später: (0,1,4,7,5,9,0; σ_w 0, B_* 7) ab m = 15, (0,1,4,7,5,9,2; σ_w 2, B_* 3) ab m = 14, alle übrigen spätestens ab m = 13. S1 ist Grundlage, also ist das zulässig. Ohne S1 §7 würde die Schwelle in L1 aber auf 15 steigen.

**hergeleitet.** Folgerung: Kürzere Längen schließt (S+1) aus (S1 §0, n = 4 bzw. 5, p = 3, m ≥ 4). Bei Länge 7m + 3 (L1) und 8m + 4 (L3) fällt ab m = 13 bzw. m = 14 jedes Restprofil in jedem zulässigen Δ. Daraus folgen R_K(⟨4,3,m⟩) ≥ 7m + 4 für m ≥ 13 und R_K(⟨5,3,m⟩) ≥ 8m + 5 für m ≥ 14, für jeden Körper K. Das gilt relativ zu S1 (mit §7), (BLOCK), (KD)/(K-DG), (KZ)/(CH), den S2-Filtern der Restliste und der Restliste selbst. Keine dieser Dateien hat Status geprüft. (hergeleitet)

## 8. Kleinere Anmerkungen ohne Einfluss auf das Urteil

1. **hergeleitet.** In M2 §2 steht „Wähle p₀ mit p₀v = 1“ ohne Angabe des Körpers. p₀ = (0, 0, 1) ist über K definiert und genügt.
2. **hergeleitet.** Bei zwei Zweierblöcken lässt M2 den Abzug b₁ − b₂ ≥ 0 fallen. Bei n ≥ 6 könnte man E ⊆ E₁ ∩ E₂ wählen. Für die Tabelle ist das ohne Belang, weil der Dreierblock die Schwelle 12 bestimmt.
3. **hergeleitet.** M2 §1 schreibt „H_ν ist über K definiert“. Dafür muss nur die Indexmenge I_ν feststehen. Die Partition wird über F bestimmt, ist aber eine Partition der endlichen Indexmenge. Sie entsteht aus der Projektorbasis von Stab(G) (AG §2.1.1 Schritt 1), also nicht aus den Konstanzklassen von 𝒜 wie in (MS4) §1. Bei Δ = 0 fallen beide Beschreibungen zusammen. M2 benutzt nur die erste.
4. **offen.** M2 nennt die Schwelle 12 hinreichend, nicht optimal. Für die Zusammensetzung spielt das keine Rolle, weil die Profile mit σ_w = 0 die Schwellen 13 und 14 setzen. Eine Verbesserung bei Δ ≥ 1 senkt die Gesamtschwellen nicht.
5. **offen.** Wie M2 selbst sagt, wird für Δ ≥ 3 nichts behauptet. Auf der Restliste kommt Δ ≥ 3 nicht vor, weil σ_w ≤ 2 ist.
