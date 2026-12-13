> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 13.12.2026, 10:13
> - Batch: Auftrag claude:msgbatch_01LMjUXV1GKCYgWdSmXvWcv8, abgegeben 13.12.2026, 09:38, fertig 13.12.2026, 09:48
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 92.770 · Ausgabe 98.442 (davon Denken 80.814)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,34 US-$ (Eingabe 92.770 × 4 $/M, Ausgabe inkl. Denken 98.442 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Kernsatz für Pappus-Blöcke: x = 0 genügt, und die Netzkerne tragen über jedem Körper mit mindestens drei Elementen

## 0. Ergebnis

**hergeleitet (Prosa)** — Vier Sätze, jeder mit vollständiger Herleitung von Hand:

- **Satz A (Ergänzung, §2).** Aus ℓ Kerntermen (g_t, h_t, ρ_t, s_t) mit g_t, h_t ∈ K³ und ρ_t, s_t ∈ K^m entsteht ein Verfahren für ⟨3,2,m⟩ mit 6m − ℓ Produkten, sobald die Matrizen Q_t = g_t ρ_tᵀ modulo der drei Eckräume unabhängig sind und die drei Eckräume eine direkte Summe bilden. Die Korrektheit ist eine Identität je Basisvektor, keine Brent-Rechnung.
- **Satz B (Kernsatz, §3).** Für jeden Kern gilt rk Ψ + D ≤ 3·rk R. Bei Gleichheit (das ist x = 0) liefert er ein Verfahren für ⟨3,2,m⟩ mit m = 2ℓ − rk R und r = 6m − ℓ. R ist die Relationsmatrix, Ψ die Schlupfmatrix, D die Summe der lokalen Gewichtsränge. σ_f = 0, direkte Farben und N ∩ F_c = N_c sind keine Voraussetzungen.
- **Folgerung B′.** Ist Ψ injektiv und 2D ≤ 2ℓ + 3e, dann ist m = ℓ − e/2 und r = 5ℓ − 3e = 5m − e/2.
- **Satz C (§4).** Ein Abschälkriterium für die Injektivität von Ψ, das ohne Skalierungen der Rahmen auskommt.
- **Satz F (Netzfamilie, §5).** Jedes gepaarte System aus n_T Dreiecksatomen und n_S Punktatomen auf dem Neun-Geraden-Netz liefert über jedem Körper mit mindestens drei Elementen ein Verfahren für ⟨3,2,m⟩ mit m = (11n_T + 13n_S)/2 und r = 27n_T + 32n_S. Das enthält F27 (123 bei m = 25), F40 (182 bei m = 37) und F108 (486 bei m = 99), auch über GF(3) und in Charakteristik 2 ab GF(4), mit einer einzigen Realisierung und ohne Lifts.

**hergeleitet (Prosa)** — Zwei Punkte gehen über den bisherigen Rahmen hinaus:

- Die Sterne dürfen nach Marken statt nach geometrischen Orten gebildet werden. Zusammenfallende Zusatzpunkte, auch gleicher Farbe, stören dann nicht.
- Von der Geometrie wird nur gebraucht, dass die neun Netzpunkte und neun Netzgeraden genau die 27 Netzinzidenzen haben. Das erklärt Codex' Befund über GF(3).

**offen** — Nichts davon ist maschinell geprüft oder gegengelesen. Die Sätze ersetzen die Zertifikatsprüfungen erst, wenn sie in Lean stehen.

## 1. Bezeichnungen

**hergeleitet (Prosa)** — K ist ein Körper. Für A ∈ K^{3×2} seien α₁, α₂ ∈ K³ die Spalten, für B ∈ K^{2×m} seien β₁, β₂ ∈ K^m die Zeilen. ⟨X, Y⟩ = Σ X_{ij} Y_{ij} ist die Eintragspaarung gleich großer Matrizen. Ein *Verfahren der Länge r* für ⟨3,2,m⟩ sind Matrizen U_i ∈ K^{3×2}, V_i ∈ K^{2×m}, W_i ∈ K^{3×m} mit AB = Σ_i ⟨U_i, A⟩⟨V_i, B⟩ W_i für alle A, B. Das ist gleichwertig zu den Brent-Gleichungen.

**hergeleitet (Prosa)** — Für X ∈ K^{3×m} und c, d ∈ {1, 2} sei die *Schlitzform* [X]_{cd}(A, B) = α_cᵀ X β_dᵀ. Sie ist linear in X und bilinear in (A, B). Es gilt:

- (1) ⟨X, AB⟩ = [X]₁₁ + [X]₂₂.
- (2) Für X = a bᵀ und u, v ∈ K² ist ⟨a uᵀ, A⟩ · ⟨v bᵀ, B⟩ = Σ_{c,d} u_c v_d [X]_{cd}. Jede solche Kombination von Schlitzformen einer Rang-1-Matrix ist also ein einziges Produkt.

**hergeleitet (Prosa)** — Je Farbe k ∈ {1, 2, 3} definiere ich zwei in X lineare Formen σᵏ, τᵏ mit σᵏ(X) + τᵏ(X) = ⟨X, AB⟩ und ein Vorzeichen ε_k:

| k | σᵏ(X) | τᵏ(X) | (u; v) für σᵏ | (u; v) für τᵏ | ε_k |
|---|---|---|---|---|---:|
| 1 | [X]₁₁ + [X]₁₂ | [X]₂₂ − [X]₁₂ | (1,0); (1,1) | (−1,1); (0,1) | +1 |
| 2 | [X]₁₁ − [X]₂₁ | [X]₂₁ + [X]₂₂ | (1,−1); (1,0) | (0,1); (1,1) | −1 |
| 3 | [X]₁₁ | [X]₂₂ | (1,0); (1,0) | (0,1); (0,1) | +1 |

**übernommen (Quelle)** — Die Paare (u; v) sind die Faktoren S und R aus `chatgpt-f27-zertifikat.md` §3. Die Eckzeilen s, −ρ, ρ − s der drei Farben stammen aus §2 desselben Berichts.

**hergeleitet (Prosa)** — Ein *Kernterm* besteht aus g, h ∈ K³ und ρ, s ∈ K^m. Sein Produkt ist π(A, B) = ⟨[g h], A⟩ · ⟨[ρ; s], B⟩ = (g·α₁ + h·α₂)(β₁·ρ + β₂·s). Setze Q = g ρᵀ, W¹ = g sᵀ, W² = h ρᵀ, W³ = (g + h)(ρ − s)ᵀ. Dann ist h sᵀ = Q − W¹ + W² − W³, und Ausmultiplizieren gibt

(3) π = ⟨Q, AB⟩ − τ¹(W¹) + τ²(W²) − τ³(W³).

Nachrechnung: π = [Q]₁₁ + [W¹]₁₂ + [W²]₂₁ + [Q − W¹ + W² − W³]₂₂; nach Schlitzen sortiert ist das die rechte Seite.

## 2. Satz A (Ergänzung)

**hergeleitet (Prosa)** — **Satz A.** Gegeben seien Kernterme (g_t, h_t, ρ_t, s_t) für t ∈ T mit |T| = ℓ, ohne weitere Bedingung. Dazu eine endliche Familie von Rang-1-Matrizen X_j = a_j b_jᵀ ∈ K^{3×m} (j ∈ J), jede mit einer Farbe k(j). Es gelte:

- (A1) Die Q_t (t ∈ T) und die X_j (j ∈ J) bilden zusammen eine Basis von K^{3×m}. Dann ist |J| = 3m − ℓ.
- (A2) Für jedes t und k ist Wᵏ_t = Σ_{j: k(j)=k} cᵏ_{tj} X_j.

Sei (Q_t*, X_j*) die bezüglich ⟨·,·⟩ duale Basis. Dann ist das folgende ein Verfahren der Länge ℓ + 2|J| = 6m − ℓ:

- π_t mit Ausgabe Q_t*,
- σ_j = σ^{k(j)}(X_j) mit Ausgabe X_j*,
- τ_j = τ^{k(j)}(X_j) mit Ausgabe X_j* + ε_{k(j)} Σ_t c_{tj} Q_t*.

**hergeleitet (Prosa)** — Herleitung. Aus (1), (2) und der Tabelle folgt ⟨X_j, AB⟩ = σ_j + τ_j, und σ_j, τ_j sind einzelne Produkte. Aus (3), (A2) und der Linearität von τᵏ folgt ⟨Q_t, AB⟩ = π_t + Σ_j ε_{k(j)} c_{tj} τ_j. Jede Matrix C ist Σ_t ⟨Q_t, C⟩ Q_t* + Σ_j ⟨X_j, C⟩ X_j*. Einsetzen von C = AB und Sortieren nach Produkten gibt die Behauptung. ∎

**hergeleitet (Prosa)** — **Folgerung A′.** Seien P_k = span{Wᵏ_t : t ∈ T} die drei Eckräume. Es gelte:

- (Z1) Die Q_t sind linear unabhängig modulo P₁ + P₂ + P₃.
- (Z2) Die Summe P₁ + P₂ + P₃ ist direkt.

Dann existieren Daten wie in Satz A, und ⟨3,2,m⟩ hat ein Verfahren mit 6m − ℓ Produkten. Herleitung: Wähle je Farbe eine Basis von P_k aus den Erzeugern Wᵏ_t; die sind vom Rang 1. Ergänze durch Matrixeinheiten zu einer Basis von K^{3×m} und gib ihnen eine beliebige Farbe mit Koeffizienten null. (A2) gilt wegen (Z2). ∎

**hergeleitet (Prosa)** — Das ist der Weg ohne „Quotient und Ergänzung“ im Korrektheitsargument: Jede der 3m Koordinaten von AB ist ausdrücklich eine Kombination der Produkte. Eine inverse Matrix braucht man nur zum Hinschreiben der Ausgaben, nicht für die Begründung.

## 3. Satz B (Kernsatz)

**hergeleitet (Prosa)** — **Definition (Kern).** Ein Kern über K besteht aus:

- einer endlichen Termmenge T mit |T| = ℓ;
- je Term linear unabhängigen g_t, h_t ∈ K³. Die Ecken sind p_{t,1} = g_t, p_{t,2} = h_t, p_{t,3} = g_t + h_t, die Normale ist η_t = g_t × h_t ≠ 0;
- je Term einem Gewicht a_t ∈ Kⁿ;
- einer *Sternzerlegung*: je Farbe k eine Zerlegung 𝒞_k von T, sodass in jedem Block die Ecken p_{t,k} paarweise proportional sind. 𝒞 ist die disjunkte Vereinigung der drei Zerlegungen; die Farbe gehört zum Stern. Die gröbste Wahl sind die geometrischen farbigen Punkte, jede Verfeinerung ist zulässig.

**hergeleitet (Prosa)** — **Kenngrößen.**

- e = Rang der Gewichtsmatrix (a_t)_{t∈T}.
- k_c = Rang von (a_t)_{t∈c} für jeden Stern c, und D = Σ_c k_c.
- **Relationsmatrix R**: Zeilen (c, i) mit c ∈ 𝒞 und i ≤ n, Spalten (t, ρ) und (t, s). Für t ∈ c stehen in Zeile (c, i) die Einträge der Tabelle, sonst null.

| Farbe von c | Spalte (t, ρ) | Spalte (t, s) |
|---|---:|---:|
| 1 | 0 | a_t[i] |
| 2 | −a_t[i] | 0 |
| 3 | a_t[i] | −a_t[i] |

- **Schlupfmatrix Ψ**: Zeilen (c, i, j) mit j ≤ 3, dieselben Spalten, Ψ[(c,i,j), (t,∗)] = R[(c,i), (t,∗)] · η_t[j]. Jede Spalte von R wird also mit der Normale ihres Terms tensoriert.
- x = 3·rk R − D − rk Ψ.

**hergeleitet (Prosa)** — Der Kern von Ψ ist der Raum der Paare (x_t, y_t)_{t∈T}, für die an jedem Stern c gilt: Σ_{t∈c} λ_{t,c} a_t ⊗ η_t = 0. Dabei ist λ_{t,1} = y_t, λ_{t,2} = −x_t, λ_{t,3} = x_t − y_t, also Σ_k λ_{t,k} = 0. Das sind die Schlupfformen des bisherigen Rahmens.

**hergeleitet (Prosa)** — **Satz B.** Für jeden Kern gilt:

- (i) rk R ≤ D − e.
- (ii) x ≥ 0.
- (iii) Sei x = 0. Setze m = 2ℓ − rk R. Sei Φ ∈ K^{m×2ℓ} eine Matrix, deren Zeilen eine Basis von {z : Rz = 0} bilden, und seien ρ_t, s_t ∈ K^m ihre Spalten (t, ρ) und (t, s). Dann erfüllen die Kernterme (g_t, h_t, ρ_t, s_t) die Bedingungen (Z1) und (Z2). Also hat ⟨3,2,m⟩ ein Verfahren mit r = 6m − ℓ = 11ℓ − 6·rk R Produkten, und 5m − r = rk R − ℓ.

**hergeleitet (Prosa)** — Herleitung von (i). Der Zeilenraum des Blocks von R zum Stern c ist das Bild des Zeilenraums von (a_t)_{t∈c} unter einer injektiven Abbildung, hat also Dimension k_c. Für festes i ist die Summe der Zeilen (c, i) über alle Sterne Σ_t a_t[i]·(s − ρ + ρ − s) = 0. Genauer: Jede Zeile β des Zeilenraums der ganzen Gewichtsmatrix gibt durch Einschränken auf die Sterne ein Element von ⊕_c Zeilenraum((a_t)_{t∈c}), das auf null abgebildet wird. Die Einschränkung ist injektiv, weil jeder Term in einem Stern liegt. Also rk R ≤ D − e. ∎

**hergeleitet (Prosa)** — Herleitung von (ii) und (iii). Sei U ⊆ K^{3×m} der Spann aller Q_t und Wᵏ_t.

- *Schritt 1: dim U = 3m − (2ℓ − rk Ψ).*
  - Sei Θ ∈ K^{3×m} orthogonal zu U. Die Matrix Ξ = ΘΦ ∈ K^{3×2ℓ} hat die Spalten ξ_t = Θρ_t und υ_t = Θs_t.
  - Orthogonalität zu Q_t, W¹_t, W²_t, W³_t heißt g_t·ξ_t = 0, g_t·υ_t = 0, h_t·ξ_t = 0, (g_t + h_t)·(ξ_t − υ_t) = 0. Das ist gleichwertig zu ξ_t = x_t η_t und υ_t = y_t η_t.
  - Wegen RΦᵀ = 0 ist ΞRᵀ = 0. Umgekehrt hat jedes Ξ mit ΞRᵀ = 0 Zeilen im Zeilenraum von Φ, also Ξ = ΘΦ mit eindeutigem Θ, weil Φ vollen Zeilenrang hat.
  - Für Ξ mit Spalten x_t η_t, y_t η_t ist ΞRᵀ = 0 genau die Gleichung Ψ(x, y) = 0. Also ist das orthogonale Komplement von U isomorph zu ker Ψ.
- *Schritt 2: dim P_k ≤ Σ_{c∈𝒞_k} (|c| − k_c).*
  - Für Farbe 1 ist P₁ = Σ_c p_c ⊗ span{s_t : t ∈ c}, weil die Ecken im Stern proportional sind.
  - Die Zeilen (c, i) von R geben Σ_{t∈c} a_t[i] s_t = 0. Das sind k_c unabhängige Relationen unter |c| Vektoren.
  - Die Farben 2 und 3 gehen genauso, mit ρ_t und ρ_t − s_t.
  - Summiert: dim P₁ + dim P₂ + dim P₃ ≤ 3ℓ − D.
- *Schritt 3.* dim U ≤ ℓ + Σ_k dim P_k ≤ 4ℓ − D. Mit Schritt 1 und m = 2ℓ − rk R ist das rk Ψ + D ≤ 3·rk R, also (ii).
- *Schritt 4.* Bei x = 0 sind beide Ungleichungen in Schritt 3 Gleichungen. Die erste Gleichung besagt genau (Z1) und (Z2). Folgerung A′ liefert das Verfahren. ∎

**hergeleitet (Prosa)** — **Folgerung B′ (ausgeglichener Fall).** Sei rk Ψ = 2ℓ und 2D ≤ 2ℓ + 3e. Dann ist rk R = D − e, x = 0, 2D = 2ℓ + 3e, m = ℓ − e/2 und r = 5ℓ − 3e = 5m − e/2. Herleitung: Aus (ii) und (i) folgt 2ℓ + D ≤ 3·rk R ≤ 3D − 3e, also 2ℓ + 3e ≤ 2D. Mit der Voraussetzung sind alle Ungleichungen Gleichungen. ∎

**hergeleitet (Prosa)** — Wörterbuch zum bisherigen Rahmen: N ist der Zeilenraum von R, s = 2ℓ − rk Ψ, dim U = 3m − s, σ_f = 2ℓ − 2D + 3e, und x = 4ℓ − D − dim U stimmt mit der obigen Definition überein. Probe an den Berichten: F27 hat rk R = 29, D = 33, rk Ψ = 54, also x = 0. Der gekoppelte 27er hat rk R = 29, D = 33, dim U = 74, also rk Ψ = 53 und x = 1.

## 4. Satz C (Kriterium für rk Ψ = 2ℓ)

**hergeleitet (Prosa)** — Zerlege T in *Geraden*: t und t′ liegen in derselben Geraden, wenn η_t und η_t′ proportional sind. Je Gerade τ sei η_τ fest gewählt und η_t = μ_t η_τ mit μ_t ≠ 0. Für einen Stern c und eine Gerade τ sei W_{τ,c} = span{a_t : t ∈ τ ∩ c}. Der Stern c *trifft* τ, wenn τ ∩ c nicht leer ist. Ein Stern heißt *starr*, wenn die Vektoren a_t ⊗ η_t (t ∈ c) linear unabhängig sind.

**hergeleitet (Prosa)** — **Satz C.** Es gelte:

- (C1) Auf jeder Geraden τ sind die Gewichte (a_t)_{t∈τ} linear unabhängig.
- (C2) Jeder Stern ist starr oder trifft höchstens drei Geraden.
- (C3) Für nicht starre Sterne mit genau drei Geraden sei I_c der Schnitt der drei W_{τ,c}; sonst sei I_c = 0. Es gebe eine Basis (e_v) von Kⁿ, in der alle I_c Koordinatenräume sind. Setze Cov_v = {c : e_v ∈ I_c}.
- (C4) Jede nichtleere Teilmenge S eines Cov_v enthält einen Stern c und eine Gerade τ, die c trifft und keinen anderen Stern aus S.

Dann ist rk Ψ = 2ℓ.

**hergeleitet (Prosa)** — Herleitung. Sei (x, y) ∈ ker Ψ mit den zugehörigen λ_{t,k}. Setze w_{c,τ} = Σ_{t∈τ∩c} λ_{t,c} μ_t a_t ∈ W_{τ,c}.

- *Geradengleichung.* Σ_c w_{c,τ} = Σ_{t∈τ} μ_t a_t Σ_k λ_{t,k} = 0 für jede Gerade τ.
- *Sterngleichung.* Σ_τ w_{c,τ} ⊗ η_τ = 0 für jeden Stern c. Das ist die Zeile von Ψ, nach Geraden sortiert. Die Skalare μ_t sind in w aufgegangen.
- *Starre Sterne.* Dort ist λ_{t,c} = 0, also w_{c,τ} = 0.
- *Sterne mit ein oder zwei Geraden.* Die Normalen sind unabhängig, also w_{c,τ} = 0.
- *Sterne mit drei Geraden.* Alle drei Normalen verschwinden auf dem gemeinsamen Eckpunkt, liegen also in einem zweidimensionalen Raum, und sind paarweise unabhängig. Also η₃ = αη₁ + βη₂ mit α, β ≠ 0. Die Sterngleichung gibt w₁ = −αw₃ und w₂ = −βw₃. Mit z_c = w₃ ∈ I_c ist w_{c,τ} = κ_{c,τ} z_c und alle κ ≠ 0.
- *Abschälen.* Die Geradengleichung wird Σ_{c trifft τ} κ_{c,τ} z_c = 0. In der Koordinate v bleibt die Summe über c ∈ Cov_v. Sei S = {c ∈ Cov_v : z_c^v ≠ 0}. Wäre S nicht leer, gäbe (C4) eine Gerade, in deren Gleichung nur ein Summand steht, also z_c^v = 0. Widerspruch. Also sind alle z_c = 0 und alle w_{c,τ} = 0.
- *Schluss.* Mit (C1) folgt λ_{t,c} μ_t = 0, also λ = 0 und (x, y) = 0. ∎

**hergeleitet (Prosa)** — Satz C ist die skalierungsfeste Fassung von Fables Satz R mit Abschneidelemma. Neu ist, dass die Rahmenskalare μ_t ausdrücklich behandelt sind: Sie verschwinden wegen (C1). In Fables Text fehlten sie.

## 5. Satz F (Netzfamilie) mit F27, F40, F108

### 5.1 Netz, Atome, Paarung

**übernommen (Quelle)** — Das Netz hat die Punkte A_i, B_j, C_k (i, j, k ∈ {1,2,3}) und die neun Geraden ℓ_ik = {A_i, B_j, C_k} mit j ≡ k − i + 1 (mod 3), wie in `begleitchat-f40-f108-bau.py`. Dreiecksatome, Punktatome, Kreuzpaare und Flips stammen aus `claude/fable-umleitung.md` §2 und §5.

**hergeleitet (Prosa)** — Benutzt wird nur (N): Jede Gerade hat einen Punkt je Farbe; zwei Punkte verschiedener Farbe liegen auf genau einer Geraden, zwei gleicher Farbe auf keiner; jeder Punkt liegt auf drei Geraden. Zwei Geraden heißen *disjunkt*, wenn sie keinen Netzpunkt teilen.

**hergeleitet (Prosa)** — **Atome.**

- Ein *Punktatom* v hat einen Fehlpunkt x_v und eine Gerade s_v durch x_v. Es ist *rein* auf den sechs Geraden, die x_v nicht enthalten. Es hat eine *Umleitung*: auf s_v um x_v.
- Ein *Dreiecksatom* v hat ein Tripel Z_v = (a, b, c), je ein Punkt pro Farbe, das keine Gerade ist. Es ist rein auf den drei Geraden, die Z_v nicht treffen. Es hat drei Umleitungen: je Farbe auf der Geraden durch seinen Punkt dieser Farbe, die keinen weiteren Punkt von Z_v enthält, um diesen Punkt. Die drei Umleitungsgeraden sind verschieden.

**hergeleitet (Prosa)** — **Paarung.** Die Menge aller Umleitungen ist in Paare zerlegt. Ein Paar besteht aus Umleitungen (v auf σ) und (v′ auf σ′) derselben Farbe X mit: σ und σ′ disjunkt, v′ rein auf σ, v rein auf σ′.

**hergeleitet (Prosa)** — **Treue Realisierung.** Vektoren P_x ∈ K³ für die neun Punkte und Normalen η_τ ∈ K³ für die neun Geraden mit: η_τ · P_x = 0 genau dann, wenn x auf τ liegt.

**hergeleitet (Prosa)** — **Der Kern.** Zu Atomen, Paarung und treuer Realisierung gehört folgender Kern mit n = Anzahl der Atome:

- Für jedes Atom v und jede Gerade τ = ℓ_ik, auf der v rein ist: ein Term mit den Ecken (A_i, B_j, C_k) und dem Gewicht e_v.
- Für jedes Paar (v auf σ, v′ auf σ′) der Farbe X: zwei Terme mit Gewicht e_v + e_v′. Der eine liegt auf σ, der andere auf σ′. Die X-Ecke ist jeweils z = η_σ × η_σ′, die beiden anderen Ecken sind die Netzpunkte der Geraden.
- Rahmen: Die ersten beiden Eckvektoren werden so skaliert, dass ihre Summe proportional zur dritten Ecke ist.
- Sterne nach Marken: je Netzpunkt der Farbe X alle Terme mit dieser X-Ecke; je Paar seine beiden Terme.

### 5.2 Der Satz

**hergeleitet (Prosa)** — **Satz F.** Für n_T Dreiecksatome, n_S Punktatome, eine Paarung und eine treue Realisierung über K gilt für den Kern:

- e = n_T + n_S, ℓ = 6n_T + 7n_S, D = 9e − (3n_T + n_S)/2, also 2D = 2ℓ + 3e;
- rk Ψ = 2ℓ.

Nach Folgerung B′ hat ⟨3,2,m⟩ über K ein Verfahren mit m = ℓ − e/2 = (11n_T + 13n_S)/2 und r = 5ℓ − 3e = 27n_T + 32n_S Produkten.

**hergeleitet (Prosa)** — Herleitung, Teil 1 (der Kern ist wohldefiniert).

- Zwei Netzpunkte x ≠ y einer Geraden sind nicht proportional. Sonst läge P_x auf allen drei Geraden durch y, und nur eine davon enthält x.
- Die neun Geraden sind paarweise verschieden. Sonst lägen die Punkte der einen auf der anderen.
- Für disjunkte σ, σ′ ist z = η_σ × η_σ′ ≠ 0 und liegt auf beiden. z ist zu keinem Netzpunkt y von σ proportional, sonst läge y auf σ′.
- Also hat jeder Term drei paarweise nicht proportionale kollineare Ecken, und die Rahmen existieren. Die Sterne nach Marken sind zulässig.

**hergeleitet (Prosa)** — Herleitung, Teil 2 (Voraussetzungen von Satz C). Die Geraden im Sinn von §4 sind die neun Netzgeraden.

- *(C1).* Auf τ liegen die Gewichte e_u der dort reinen Atome und e_v + e_v′ für die Umleitungen auf τ. Dabei ist v′ rein auf τ und v nicht. Verschiedene Umleitungen auf τ haben verschiedene v. Die Koordinaten der umgeleiteten v zeigen die Unabhängigkeit.
- *(C2).* Ein Paarstern hat zwei Terme mit gleichem Gewicht auf zwei verschiedenen Geraden und ist damit starr. Ein Netzstern trifft nur die drei Geraden durch seinen Punkt.
- *(C3).* Für einen Netzpunkt p auf τ ist W_{τ,p} der Koordinatenraum der Atome, die auf τ *durch p laufen*: rein auf τ oder auf τ um einen Punkt ≠ p umgeleitet. Der Partner ist rein, deshalb liegt mit e_v + e_v′ auch e_v im Spann. Also ist I_p ein Koordinatenraum, und Cov_v ist die Menge der Netzpunkte, durch die v auf allen drei Geraden läuft.
- *Größe von Cov_v.*
  - Für ein Dreiecksatom gehören die drei Punkte von Z_v nicht dazu: Auf zwei der Geraden durch a fehlt v, auf der dritten ist v um a umgeleitet.
  - Ebenso wenig gehören die drei dritten Punkte der Geraden durch je zwei Punkte von Z_v dazu, denn auf diesen Geraden hat v keinen Term.
  - Diese sechs Punkte sind verschieden, also |Cov_v| ≤ 3.
  - Für ein Punktatom gehören x_v und die vier weiteren Punkte der beiden Geraden durch x_v außer s_v nicht dazu, also |Cov_v| ≤ 4.
- *(C4).* Sei S eine nichtleere Menge von höchstens vier Netzpunkten. Bei |S| ≤ 3 wähle p ∈ S beliebig; bei |S| = 4 wähle p so, dass ein weiterer Punkt von S dieselbe Farbe hat. Die übrigen Punkte von S besetzen höchstens zwei der drei Geraden durch p, weil jeder auf höchstens einer liegt und der gleichfarbige auf keiner. Die dritte Gerade trifft aus S nur p.

**hergeleitet (Prosa)** — Herleitung, Teil 3 (Kenngrößen).

- Jedes Atom hat reine Terme, also e = n_T + n_S.
- Terme: 3 reine und 3 umgeleitete je Dreiecksatom, 6 und 1 je Punktatom, also ℓ = 6n_T + 7n_S.
- Am Netzpunkt p ist V_p der Koordinatenraum der Atome, die auf irgendeiner Geraden durch p laufen. Das sind genau die Atome, deren Fehlmenge p nicht enthält: Durch jeden anderen Punkt geht eine Gerade, auf der das Atom rein ist. Also k_p = e − (Anzahl der Atome mit p in der Fehlmenge), und Σ_p k_p = 9e − (3n_T + n_S).
- Es gibt (3n_T + n_S)/2 Paarsterne vom Rang 1. Also D = 9e − (3n_T + n_S)/2 und 2D = 15n_T + 17n_S = 2ℓ + 3e. ∎

### 5.3 Realisierungen

**hergeleitet (Prosa)** — **Lemma (Zweiparameterfamilie).** Die Punkte aus `chatgpt-f27-char3.md` §2,

A1 = (1,0,0), A2 = (0,0,1), A3 = (b, b + t(b−1), t), B1 = (0,1,0), B2 = (b,1,−1), B3 = (1,1,t), C1 = (1,1,0), C2 = (0,1,−1), C3 = (b,1,t),

bilden mit den folgenden Normalen genau dann eine treue Realisierung, wenn b ∉ {0, 1} und t ∉ {0, −1}. Die 27 Inzidenzen verschwinden identisch in b und t. Die 54 übrigen Werte stehen in der Tabelle.

| Gerade | Normale | Werte an den sechs fremden Punkten |
|---|---|---|
| ℓ11 (A1,B1,C1) | (0,0,1) | A2: 1; A3: t; B2: −1; B3: t; C2: −1; C3: t |
| ℓ12 (A1,B2,C2) | (0,1,1) | A2: 1; A3: b(t+1); B1: 1; B3: t+1; C1: 1; C3: t+1 |
| ℓ13 (A1,B3,C3) | (0,t,−1) | A2: −1; A3: t(b−1)(t+1); B1: t; B2: t+1; C1: t; C2: t+1 |
| ℓ21 (A2,B3,C1) | (1,−1,0) | A1: 1; A3: −t(b−1); B1: −1; B2: b−1; C2: −1; C3: b−1 |
| ℓ22 (A2,B1,C2) | (1,0,0) | A1: 1; A3: b; B2: b; B3: 1; C1: 1; C3: b |
| ℓ23 (A2,B2,C3) | (1,−b,0) | A1: 1; A3: −b(b−1)(t+1); B1: −b; B3: 1−b; C1: 1−b; C2: −b |
| ℓ31 (A3,B2,C1) | (1,−1,b−1) | A1: 1; A2: b−1; B1: −1; B3: t(b−1); C2: −b; C3: (b−1)(t+1) |
| ℓ32 (A3,B3,C2) | (−1−t,1,1) | A1: −(t+1); A2: 1; B1: 1; B2: −b(t+1); C1: −t; C3: −(b−1)(t+1) |
| ℓ33 (A3,B1,C3) | (t,0,−b) | A1: t; A2: −b; B2: b(t+1); B3: −t(b−1); C1: t; C2: b |

**hergeleitet (Prosa)** — Folgen:

- Jeder Körper mit mindestens drei Elementen hat eine treue Realisierung. Beispiele: (b, t) = (2, 2) über ℚ und in jeder Charakteristik ≥ 5; (2, 1) über GF(3); (ω, ω) über GF(4); b = t ∉ F₂ über jedem größeren Körper der Charakteristik 2.
- Über F₂ gibt es keine, weil die Ebene nur sieben Geraden hat.
- Die Bedingungen „Zusatzpunkte paarweise verschieden“ und „Klassen nicht konkurrent“ aus den strengen Realisierungen kommen nicht vor.

**übernommen (Quelle)** — Codex' affine Realisierung über GF(3) (A_i = (1,0,i), B_j = (1,1,j), C_k = (1,2,−k), Fernpunkte H_d) ist ebenfalls treu: Die neun nicht senkrechten affinen Geraden enthalten je genau ihre drei Netzpunkte.

**hergeleitet (Prosa)** — Zu Codex' zusammengelegten Sternen: Fasst man bei F108 die drei Paarsterne einer Farbe an H_d zu einem Stern zusammen, so haben die drei Paargewichte e_v + e_w disjunkte Träger, weil der Flip einer Farbe eine Involution ist. Der zusammengelegte Stern hat also Rang 3, und seine Relationen spannen dieselben drei Paarrelationen auf. R hat denselben Zeilenraum, D bleibt gleich. Satz F braucht das nicht, es erklärt nur Codex' Vergleich der Zeilenstufenformen.

### 5.4 Die Spezialfälle

**hergeleitet (Prosa)** — Die Prüfung von X besteht je Kern nur darin, Atome und Paare anzugeben und die drei Paarbedingungen nachzusehen:

| Kern | Atome | Paare (v auf σ ∣ v′ auf σ′) | n_T, n_S |
|---|---|---|---|
| S + S | x mit (A1, ℓ12); y mit (A2, ℓ21) | A: x auf ℓ12 ∣ y auf ℓ21 | 0, 2 |
| F27 | e₀ = (A2,B1,C3); e_A mit (A1, ℓ12); e_B mit (B3, ℓ32); e_C mit (C1, ℓ31) | A: e₀ auf ℓ21 ∣ e_A auf ℓ12; B: e₀ auf ℓ11 ∣ e_B auf ℓ32; C: e₀ auf ℓ13 ∣ e_C auf ℓ31 | 1, 3 |
| F40 | e₀ = (A2,B1,C3); e₁ = (A1,B1,C3); e₂ mit (B3, ℓ32); e₃ mit (B2, ℓ31); e₄ mit (C1, ℓ31); e₅ mit (C2, ℓ32) | A: e₀ auf ℓ21 ∣ e₁ auf ℓ12; B: e₀ auf ℓ11 ∣ e₂ auf ℓ32; C: e₀ auf ℓ13 ∣ e₄ auf ℓ31; B: e₁ auf ℓ22 ∣ e₃ auf ℓ31; C: e₁ auf ℓ23 ∣ e₅ auf ℓ32 | 2, 4 |
| F108 | alle 18 Dreiecke | je Farbe: Z mit seinem Flip-Partner | 18, 0 |

**hergeleitet (Prosa)** — Prüfung von Hand:

- Bei F27 und F40 habe ich jede Paarzeile einzeln nachgesehen (disjunkte Geraden, Partner rein).
- Die entstehenden Termlisten habe ich mit `begleitchat-f27-bau.py` im Modus `coord` und mit der Tabelle in `claude/fable-umleitung.md` §4 verglichen. Sie stimmen überein.
- Bei F108 genügt ein allgemeines Argument. Sei Z = (a, b, c) und Z′ = (a′, b, c) der A-Flip, σ und σ′ die A-Umleitungsgeraden.
  - Die B-Punkte der drei Geraden durch a sind b, der B-Punkt b° der Geraden ac, und ein dritter; der dritte gehört zu σ.
  - Für a′ sind es b, der B-Punkt b°′ der Geraden a′c, und ein dritter auf σ′.
  - b°, b°′ und b sind paarweise verschieden. Also hat σ den B-Punkt b°′ und σ′ den B-Punkt b°.
  - Für C gilt dasselbe. Also sind σ und σ′ disjunkt, Z′ trifft σ nicht und Z trifft σ′ nicht.
  - Der Flip je Farbe ist eine fixpunktfreie Involution. Die 54 Umleitungen zerfallen so in 27 Paare.

**hergeleitet (Prosa)** — Mit Satz F folgt für jeden Körper K mit mindestens drei Elementen:

| Kern | e | ℓ | D | m | r | 5m − r |
|---|---:|---:|---:|---:|---:|---:|
| S + S | 2 | 14 | 17 | 13 | 64 | 1 |
| F27 | 4 | 27 | 33 | 25 | 123 | 2 |
| F40 | 6 | 40 | 49 | 37 | 182 | 3 |
| F108 | 18 | 108 | 135 | 99 | 486 | 9 |

Die Werte e, ℓ, D, m stimmen mit den gerechneten Profilen der Berichte überein. Dass S + S dasselbe Verfahren ist wie der gespeicherte 64er, behaupte ich nicht.

**hergeleitet (Prosa)** — In der Familie ist r/m = 2(27n_T + 32n_S)/(11n_T + 13n_S). Das liegt zwischen 54/11 (nur Dreiecke) und 64/13 (nur Punktatome).

## 6. Was fehlt

**offen** — Schwächste Voraussetzung. x = 0 ist hinreichend für (Z1) und (Z2), aber nicht notwendig. Die genaue Bedingung ist dim U = ℓ + Σ_c (|c| − dim(N ∩ F_c)). Sie weicht von x = 0 ab, wenn an einem Stern mehr Relationen gelten als die lokalen (N ∩ F_c ⊋ N_c). Für solche Kerne, etwa die GF(3)-Blöcke bei m = 15 und 16, greift Satz A direkt, Satz B nur nach Vergrößern der Sternrelationen. Das habe ich nicht ausgearbeitet.

**offen** — Reichweite von Satz C. Er deckt starre Sterne und Sterne mit höchstens drei Geraden ab, bei Koordinatenräumen I_c. Sterne mit vier und mehr Geraden (Fables Satz R′) und nicht koordinatenweise I_c (Kriterium T) fehlen. Für solche Kerne bleibt x = 0 eine Rangrechnung an R und Ψ.

**offen** — F₂. Satz F hat dort keine Realisierung. Ob die binären Blöcke Satz B erfüllen, habe ich nicht geprüft.

**offen** — Prüfstand. Alles ist Handarbeit eines Laufs. Am fehleranfälligsten sind die 54 Tabellenwerte in §5.3, die Vorzeichen in §1 (gegen die Tabelle der Berichte gelesen, nicht gerechnet) und der Abgleich der F40-Termliste. Eine Gegenlesung durch ein Nicht-Claude-Modell steht aus. Über untere Schranken und Optimalität sagt nichts hiervon etwas.

## Plan für Lean

**hergeleitet (Prosa)** — Leitlinie: keine Tensorprodukte. K³ ⊗ K^m ist `Matrix (Fin 3) (Fin m) K`, Rang-1-Elemente sind `Matrix.vecMulVec a b`, Normalen sind `crossProduct`. Die Lean-Dateien des Repos habe ich nicht gesehen. Alle Namen sind Vorschläge, und die Mathlib-Namen stammen aus der Erinnerung.

**hergeleitet (Prosa)** — Stufe 1: Verfahren und Schlitzformen (reine Algebra).

1. `Verfahren K m r`: Familien U, V, W mit `A * B = ∑ i, pair (U i) A * pair (V i) B • W i`. Falls das Repo schon eine Brent-Definition hat, dazu ein Äquivalenzlemma.
2. `pair X Y := ∑ i j, X i j * Y i j` und `slot X c d A B := ∑ i j, A i c * X i j * B d j`.
3. `pair_mul`: Gleichung (1). `slot_vecMulVec` und `prod_rank_one`: Gleichung (2).
4. `sigma k`, `tau k` als lineare Abbildungen in X; `sigma_add_tau`; sechs Lemmata „σᵏ bzw. τᵏ einer Rang-1-Matrix ist ein Produkt“ nach der Tabelle in §1.
5. `kern_prod`: Gleichung (3), ein `ring`-Beweis nach Auffalten.
6. `verfahren_of_basis`: Ist (X_κ) eine Basis von `Matrix (Fin 3) (Fin m) K` und jedes `pair (X κ) (A * B)` eine feste Linearkombination von r Produkten, dann existiert ein `Verfahren K m r`. Dafür: `pair` ist nicht ausgeartet, also ist C ↦ (pair (X κ) C)_κ eine lineare Äquivalenz.

**hergeleitet (Prosa)** — Stufe 2: Satz A.

7. `satzA`: aus (A1), (A2) und Schritt 6.
8. `rank_one_span`: Die Matrixeinheiten sind `vecMulVec` von Einheitsvektoren und spannen auf.
9. `satzA'`: aus (Z1), (Z2). Basiswahl in den Erzeugern mit `exists_linearIndependent_extension` oder `Basis.extend`. Zählung |J| = 3m − ℓ über `Module.finrank`.

**hergeleitet (Prosa)** — Zwischenstufe mit sofortigem Nutzen: Satz A lässt sich schon je Zertifikat einsetzen. Statt aller Brent-Gleichungen (352 836 bei F108) prüft man dann eine Basisbedingung durch Angabe der inversen 3m×3m-Matrix und die 3ℓ Entwicklungen (A2). Das ist weiter eine Rechnung je Zertifikat, aber eine kleinere.

**hergeleitet (Prosa)** — Stufe 3: Kern und Satz B.

10. `structure Kern K`: `T` mit `Fintype`, `n`, `g h : T → Fin 3 → K`, `a : T → Fin n → K`, `stern : Fin 3 → T → σ`, Unabhängigkeit von g t und h t, Proportionalität der Ecken im Stern.
11. `relMatrix`, `schlupfMatrix` nach §3; `D`, `e`, `x` mit `Matrix.rank`.
12. `rank_rel_le`: Satz B (i), über die Einschränkungsabbildung des Zeilenraums.
13. `exists_Phi`: Matrix mit m = 2ℓ − rank R unabhängigen Zeilen, R * Φᵀ = 0, und „jede Zeile im Kern von R ist Kombination der Zeilen von Φ“ (Rangsatz `LinearMap.finrank_range_add_finrank_ker`).
14. `ann_iso_ker`: Schritt 1. Enthält das Lemma „ξ ⟂ g, ξ ⟂ h, g und h unabhängig ⟹ ξ ∈ K·(g × h)“.
15. `eckraum_le`: Schritt 2, je Stern eine Rangabschätzung.
16. `x_nonneg` und `satzB`: Schritte 3 und 4; `satzB'`.

**hergeleitet (Prosa)** — Stufe 4: Netz. Satz C empfehle ich nur in der Netzfassung zu formalisieren.

17. Netz über `Fin 3 × Fin 3` mit `decide`-baren Lemmata: (N), das Abschällemma für höchstens vier Punkte, die Schranken für |Cov_v|, die Flip-Eigenschaften.
18. `TreueRealisierung K` und `familie_treu (b t)` mit b ≠ 0, b ≠ 1, t ≠ 0, t ≠ −1: 27 Gleichungen mit `ring`, 54 Ungleichungen aus den Faktoren der Tabelle.
19. `netzKern`: der Kern aus §5.1; Wohldefiniertheit nach Teil 1.
20. `zwei_geraden`, `drei_geraden`: die lokalen Schlüsse aus §4. `schlupf_injektiv`: Teil 2.
21. `kenngroessen`: Teil 3. `satzF`. Folgerungen `R(⟨3,2,25⟩) ≤ 123`, `≤ 182` bei m = 37, `≤ 486` bei m = 99 für `∃ a : K, a ≠ 0 ∧ a ≠ 1`.

**offen** — Aufwand und Risiko. Stufen 1 und 2 sind kurz und unabhängig vom Rest. In Stufe 3 liegt die Arbeit in der Buchhaltung der Indexmengen und in Schritt 13. In Stufe 4 ist Schritt 20 der schwierigste Teil, weil er die Geradenklassen und die Skalare μ_t braucht. Ob Schritt 21 die bisherige Voraussetzung ∃ a ∉ {0, 1, −1} der Lean-Fassung in PR #1046 ohne Weiteres ersetzt, hängt davon ab, wie die dortigen Sätze formuliert sind. Das habe ich nicht gesehen.
