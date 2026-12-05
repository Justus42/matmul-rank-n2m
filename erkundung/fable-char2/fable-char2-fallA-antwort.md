Außerhalb der Stufen, ungeprüft, kein Status.

Charakteristik 2, ⟨3,2,9⟩, Profil A: Abgleich von §4, rahmenfreie Normalform, fehlende Aussage
0. Ergebnis

hergeleitet (Prosa). Der Ausschluss von Profil A gelingt mir nicht. Alle drei Wege enden ohne Widerspruch. Erreicht ist:

§4 der früheren Antwort stimmt mit den Lean-Definitionen überein, mit einer Korrektur (§1).
Aus dim 𝒳 = 10 und dem Profil folgt eine explizite Normalform aller 44 Summanden (§2).
Profil A ist damit gleichwertig zu einem endlichen Rangsystem (S) über GF(2) (§3). (S) ist lösbar genau dann, wenn es ein Verfahren der Länge 44 gibt. Aus den Brent-Gleichungen ist deshalb keine weitere Identität mehr zu gewinnen.

offen. Ich habe nichts gebaut und kein Skript laufen lassen. Die Definitionen von g, Kprime, Kpp, brentU, brentQ, Theta (SlopeDimensions, SlopeBrentMoving) liegen nicht im Material; ich habe sie aus den Verwendungen erschlossen.

1. Abgleich von §4 mit den Lean-Dateien

hergeleitet (Prosa). Ich habe die Aussagen unabhängig neu hergeleitet und mit den Definitionen verglichen. Schreibe τ(x) := π(x) + b₀x für x ∈ J.

Aussage aus §4	Lean-Stelle	Befund
(F-a) π(aᵢh) = aᵢπ(h) − cᵢh	uOnH_formula, first_direction_zero	stimmt, Vorzeichen passen
(F-b) τ(h) verschwindet auf Ω	psi, directional_d2, zero_brent_quadratic_budgets (bE = 0)	stimmt; daraus HE = H
Ort der 2 in T-42	symmSix (Diagonale 2 • x 0, 2 • x 3, 2 • x 5), quadratic_witness_injective (hTheta, h00, h11, h22)	stimmt: genau die drei Diagonaleinträge gehen verloren
K₁(H) = 0	c_comb_injective wie vorhanden	stimmt
Gestalt von K₂(H)	K2, quadWeight, quadraticEval	stimmt, braucht aber eine Variante von c_comb_injective (siehe unten)
κ = 1	HP2_le_S, J = H·P₁	stimmt: HP2 = S, 18 − 17 = 1
brentQ(R) = 0 ⇔ c₁²h₁₁ + c₂²h₂₂ = 0	brentQ_apply	stimmt; allgemein brentQ(j) = b₀·brentU(j) + c₁τ(j₁) + c₂τ(j₂)
ker 𝔾(z) von z unabhängig	jetValue, jetFirst, total_second	stimmt
dim 𝒳 = 6m − r + g	usp_le_g (unfold g)	stimmt, falls g = dim K′ − dim S und dim K′ = r − 3m; Definitionen nicht im Material

hergeleitet (Prosa). Korrektur zu §4: c_comb_injective verlangt h₁, h₂ ∈ H. Im Schritt zu K₂(H) liegen g₁ = h₁ + a₂h₁₂ und g₂ = h₂ + a₁h₁₂ nur in J. Der Lean-Beweis trägt wörtlich, wenn man h₁, h₂ ∈ J und a₁h₁ + a₂h₂ ∈ J voraussetzt. Das ist ein neues Lemma (§8) und steht nicht in den Dateien.

übernommen (gemini-13 2c §2; nachgerechnet). H = ⟨h₀, h₁₁, h₂₂⟩. Die Herleitung zieht Wurzeln in F^{1/2}. Das ist zulässig, weil K₁(H) = 0 und die Injektivität von Θ Kernaussagen sind und Körpererweiterung überstehen.

übernommen (gemini-13, A1 §1.1). |Ω| = 10, |Y| = 34, Θ(J³₀) = F^Ω.

2. Rahmenfreie Normalform

hergeleitet (Prosa). Voraussetzung ist ein einzelnes skaliertes Verfahren M über einem Körper F der Charakteristik 2 mit Profil A und brentU = brentQ = 0; der Parameter z wird nicht mehr gebraucht. Spalten von α_t sind a(t) = (1, a₁, a₂) und b(t), Zeilen von β_t sind p(t), q(t). Für x ∈ F³ sei x^{[2]} := (x₀², x₁², x₂²).

(N1) Duale Familie — hergeleitet (Prosa). Für Ξ ∈ 𝒳 ist α_tᵀ Ξ β_tᵀ = λ_t(Ξ)·1₂ mit λ(Ξ) = Θ(j). Also ist λ : 𝒳 → F^Ω bijektiv, und es gibt Ξ_ω ∈ 𝒳 mit α_tᵀ Ξ_ω β_tᵀ = δ_{tω}·1₂. Kontraktion der Brent-Gleichungen mit Ξ_ω gibt γ_ω = Ξ_ωᵀ und

(★)  β_t · γ_ω · α_t = δ_{tω} · 1₂     für alle t ∈ [44], ω ∈ Ω.

Das gilt in jeder Charakteristik, sobald brentU = brentQ = 0 und Θ(J³₀) = F^Ω.

(N2) Zerlegung von F⁹ — hergeleitet (Prosa). Wegen J = H ⊕ a₁H ⊕ a₂H gibt es eine Basis F⁹ = F³ ⊗ F³ mit q(t) = a(t) ⊗ h(t), h = (h₀, h₁₁, h₂₂). Darin ist

𝒳 = Alt²(F³) ⊗ F³  ⊕  F · (e₀⊗e₀⊗e₀ + e₁⊗e₁⊗e₁ + e₂⊗e₂⊗e₂)        (9 + 1 = 10).

(N3) Gestalt von p — hergeleitet (Prosa). G₁ = G₂ = 0 auf den Koszul-Elementen von 𝒳 gibt punktweise:

auf Ω: p(ω) = b(ω) ⊗ h(ω) (in allgemeiner Charakteristik −b ⊗ h);
auf Y: p(t) = a(t) ⊗ g(t) mit einem g(t) ∈ F³.

(N4) Frobenius-Bedingung — hergeleitet (Prosa). G₀ = G₁ = G₂ = 0 auf dem zehnten Element R gibt:

auf Y: ⟨h(t), a(t)^{[2]}⟩ = ⟨g(t), a(t)^{[2]}⟩ = 0;
auf Ω: h ⊥ a^{[2]}, b^{[2]}, also h(ω) = λ_ω · n_ω^{[2]} mit n_ω = a × b = (Δ, c₂, c₁) und λ_ω ≠ 0.

(N5) γ auf Ω — hergeleitet (Prosa). Unter Alt² ⊗ F³ ∋ ν ⊗ k ↦ n(ν)·n^{[2]}(k) und R ↦ n₀n₁n₂ ist Θ die Auswertung der zehn Kubiken in n an den Punkten n_ω. γ_ω ist also die Interpolationskubik zu n_ω in der dualen Ebene. Das ist rk Sym³(n) = 10 aus der Kette.

(N6) Zusammenfassung — hergeleitet (Prosa). Bis auf GL₉ hat jedes Verfahren im Profil A die Gestalt

t ∈ Y:  α_t = a ⊗ (1, b₀),   β_t = ( a ⊗ g ; a ⊗ h ),   g, h ⊥ a^{[2]}
ω ∈ Ω:  α_ω = ( a  b ),       β_ω = ( b ⊗ h ; a ⊗ h ),   h = λ·(a × b)^{[2]}

Als Produkte: auf Ω (A₀(a) + A₁(b))·(B₀ʰ(b) + B₁ʰ(a)), auf Y (A₀ + b₀A₁)(a)·(B₀ᵍ + B₁ʰ)(a). Das ist ein Winograd/Hopcroft–Kerr-Muster mit Frobenius-Kopplung zwischen F³ und dem dritten Faktor.

hergeleitet (Prosa). Deutung: Sei 𝒦 := ker(Γ²F³ ⊗ F³ → F, x⊗x⊗k ↦ ⟨x^{[2]}, k⟩), Dimension 17. Dann ist K′ ≅ 𝒦* = H⁰(ℙ², E(2)) mit E = Frob*(T_{ℙ²}(−1)). Dabei ist W_even = Frob*H⁰(T) ≅ pgl₃ (Dimension 8), und die zehn Ω-Summanden sind parametrisierte Geraden z ↦ a_ω + z·b_ω. Die Abbildungen M, L, N der Kette sind Wert, erste und zweite Hasse-Ableitung von z ↦ ⟨s(a_ω + z b_ω), n_ω^{[2]}⟩.

3. Weg 1: die Fassung über 𝒳 als endliches System

hergeleitet (Prosa). Für jeden Summanden sei w_t ∈ (F³⊗F³⊗F³) ⊗ F^{2×2}, Komponenten in der Reihenfolge (00), (01), (10), (11):

t ∈ Y:  w_t = a⊗a ⊗ ( g,  h,  b₀g,  b₀h )
ω ∈ Ω:  w_ω = ( a⊗b,  a⊗a,  b⊗b,  b⊗a ) ⊗ h

Sei w̄_t := (w₀₀ + w₁₁, w₀₁, w₁₀). Die Brent-Gleichungen sind gleichwertig zu:

(S)   rang (w̄_t)_{t ∈ [44]} = 17    und    rang (w_t)_{t ∈ [44]} = 44,

mit den Nebenbedingungen aus (N6). Alle w̄_t liegen in 𝒦³ (Dimension 51).

hergeleitet (Prosa). Gleichwertig in Operatorform: Es gibt L*, N* ∈ End(𝒦) und eine Zerlegung 𝒦 = ⊕_P X_P mit X_P ⊆ a_P^{⊗2} ⊗ (a_P^{[2]})^⊥ und dim X_P ∈ {1, 2}, so dass gilt:

L*, N* erhalten jedes X_P; die quadratischen Eigenprobleme (b² + bT_P + S_P)h = 0 haben je 2·dim X_P verschiedene Lösungen (b₀(t), h_t) in F. Das ist (V2).
Für die zehn ω: L*(a²⊗n^{[2]}) = (a⊗b + b⊗a)⊗n^{[2]} und N*(a²⊗n^{[2]}) = b²⊗n^{[2]}.
Die zehn n_ω stellen unabhängige Bedingungen an Kubiken.

übernommen (zero_d_isAModule, gemini-15 (V2)). Die Summe 𝒦 = ⊕ X_P ist direkt, weil K″ ein A-Modul ist.

hergeleitet (Prosa). Was dim 𝒳 = 10 erzwingt, ist genau (N1)–(N6). Ein Widerspruch folgt daraus nicht:

(S) ist lösbar über F ⇔ es gibt über F ein Verfahren der Länge 44 dieser Gestalt. Die Lean-Kette (Yang 44, nine_short_scaled_caseA, zero_d_brentU, zero_d_brentQ) führt jedes Verfahren der Länge 44 über einem unendlichen Körper der Charakteristik 2 auf diese Gestalt.
NoCaseA für alle Körper der Charakteristik 2 ist also gleichwertig zum Ziel selbst. Jede aus Brent und Rahmenwechsel gewonnene Identität ist in (S) enthalten.
(S) hat Koeffizienten in GF(2) und besteht aus Minorengleichungen und -ungleichungen. Nach dem Nullstellensatz ist (S) über irgendeinem Körper der Charakteristik 2 lösbar genau dann, wenn über F̄₂, also über einem GF(2^k).

hergeleitet (Prosa). Zählung, nur zur Orientierung:

In Tensorform: etwa 243 Parameter (nach PGL₃ × PGL₂ und Skalierungen) gegen Kodimension 27 · 34 = 918.
In Operatorform: etwa 124 Parameter gegen 340 Gleichungen.

Das System ist stark überbestimmt. Eine Zählung schließt aber spezielle Lagen nicht aus.

hergeleitet (Prosa). Dieser Weg scheitert als exakte Rechnung. Ein Einsideal-Test für (S) in über 100 Variablen ist außer Reichweite. Eine brauchbare Schichtung habe ich nicht gefunden, die über die der Kette (Normalformen von E*, N₂, Lagen) hinausgeht. Über GF(2) und GF(4) selbst ist (S) trivial leer, weil die Y-Punkte verschiedene F-rationale Punkte sein müssen (mindestens 13). Das hilft nicht, denn NoCaseA wird für RatFunc K gebraucht.

4. Weg 2: die Relation R, höhere Hasse-Ableitungen, S = H·P₂

hergeleitet (Prosa). Dieser Weg scheitert, aus drei Gründen:

𝔾(z) hat Grad 2, also 𝔾^{[n]} = 0 für n ≥ 3. ker 𝔾(z) = 𝒳 ⊗ F ist über k definiert und unter koeffizientenweisen Hasse-Ableitungen abgeschlossen. In D^{[n]}(𝔾ξ) = Σ_{i ≤ 2} 𝔾^{[i]} ξ^{[n−i]} verschwindet daher jeder Summand einzeln; es entsteht 0 = 0.
c₁²h₁₁ + c₂²h₂₂ = 0 ist in (N4) vollständig ausgewertet (h = λ n^{[2]}). Mehr enthält R nicht.
S = H·P₂ ≅ H⁰(E(2)) hat genau Dimension 17. Im Grad 3 gilt H·P₃ = K′ ⊕ F^Ω mit 27 = h⁰(E(3)), wieder mit Gleichheit. Ein Dimensionsargument nach Art von K52 gibt es in keinem Grad, den Brent erreicht.
5. Weg 3: was ich sonst versucht habe

hergeleitet (Prosa). Drei Versuche, alle ohne Abschluss:

Bewegte Rahmen in GL₃ oder GL₉: liefern nichts, weil (S) schon zu Brent gleichwertig und unter beiden Gruppen kovariant ist.
Gruppenartige Lösungen (1 + zL + z²N als Rückzug entlang 1 + zB, B ∈ gl₃): unmöglich. Sie erzwingen Bᵀn_ω = 0 für alle ω, also B = 0.
Gemeinsame Kerne: Für eine 1-dimensionale Faser {t, t′} liegt der duale Schnitt s_P in ker M_k ∩ ker M_{k′}. Dabei ist M_e : H⁰(E(2)) → F^Ω die Auswertung an den Punkten α_ω(e), und k, k′ ∈ ℙ¹ sind die Kernpunkte von α_t, α_{t′}. Zwei 7-dimensionale Räume in einem 17-dimensionalen schneiden sich erwartungsgemäß nicht (erwartete Dimension −3). Verlangt sind mindestens 9 solche Paare. Das ist ein Indiz, keine Herleitung eines Widerspruchs.

offen. Ob ein Schnittzahl- oder Klassenargument auf dem Bündel der ker M_e über ℙ¹ die mindestens 9 Doppelpunkte ausschließt, habe ich nicht entschieden.

6. Die genau fehlende Aussage

offen.

(A*) Über keinem Körper F der Charakteristik 2 (gleichwertig: über F̄₂) gibt es Daten
a_t ∈ {1} × F², b₀(t) ∈ F, g_t, h_t ∈ (a_t^{[2]})^⊥ ⊆ F³ für 34 Indizes t ∈ Y und
a_ω ∈ {1} × F², b_ω ∈ F³ mit a_ω × b_ω ≠ 0, h_ω = (a_ω × b_ω)^{[2]} für 10 Indizes ω ∈ Ω,
so dass die Vektoren w_t aus §3 Rang 44 und ihre Bilder w̄_t Rang 17 haben.

Aus (A*) folgt NoCaseA mit (N1)–(N6), und umgekehrt. λ_ω ist auf 1 normiert, weil Zeilenskalierung die Ränge nicht ändert.

7. Verhältnis zur Kette O3–O12

hergeleitet (Prosa). Überflüssig würde die Kette nur, wenn (A*) direkt entschieden wäre. Das leistet mein Ansatz nicht. Im Einzelnen:

O3 (Eingänge): Ein Teil folgt unmittelbar aus (N1)–(N6): h = λ(Δ², c₂², c₁²), die Geraden L_ω, rk Sym³(n) = 10, die Formeln für M, L, N samt Büschelidentität (Hilfssatz 0b), ker L = W_even mit Dimension 8, im L = V₉. Für diese Punkte ersetzt die Normalform die verstreuten Herleitungen und gibt ein Lean-taugliches Ziel. Nicht abgedeckt sind: Fünf-Typen-Klassifikation (nach gemini-13 2c ohnehin entbehrlich), H_{K′} = J, r₀ ∈ {7, 8}, (R4), (R1)–(R9).
O4 bis O12: bleiben nötig. Die Vandermonde-Dichotomie ist in der Sprache von §2 die Zerlegung E(2)|_L = O(2) ⊕ O(4). An der Fallarbeit ändert das nichts.
O8 (Zweig D): unverändert der Kern der Lücke. Aus §3 folgt nur: Die Kette kann nicht an einer vergessenen Brent-Gleichung scheitern, denn (R1)–(R9) samt Fasergeometrie müssen zusammen zu (S) gleichwertig sein. Ob die Kette (S) vollständig ausschöpft, lässt sich an (N6) prüfen.

offen. Den Abgleich der Kette mit (S) habe ich nicht geführt. Eine Lösung von (S) über einem GF(2^k) wäre ein Verfahren der Länge 44 und würde das Ziel in Charakteristik 2 widerlegen. Ich halte das wegen der Überbestimmtheit für unwahrscheinlich, kann es aber nicht ausschließen.

8. Lean-Seite

hergeleitet (Prosa). Vorgeschlagene Köpfe, nicht elaboriert; Namen aus den vorliegenden Dateien. Sie halten §1 und (N1), (N3), (N4) fest und brauchen nur Vorhandenes.

-- Variante von T-80 mit Einträgen in J (Korrektur zu §4)
theorem c_comb_injective' (hs : Scaled M) {h₁ h₂ : V}
    (hh₁ : h₁ ∈ J M) (hh₂ : h₂ ∈ J M)
    (hsum : aVec M 1 * h₁ + aVec M 2 * h₂ ∈ J M)
    (hz : cVec M 1 * h₁ + cVec M 2 * h₂ = 0) : h₁ = 0 ∧ h₂ = 0

theorem zero_d_psi (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) : psi M = 0

-- K₁(H) = 0
theorem zero_d_K1 (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M) (hd : d M = 0)
    (g : Fin 3 → H M)
    (hg : (g 0 : V) + aVec M 1 * (g 1 : V) + aVec M 2 * (g 2 : V) = 0) : g = 0

-- Gestalt von K₂ und die Ω-Gleichung, Charakteristik 2
theorem zero_d_K2_shape [CharP (RatFunc k) 2] (hm : Moves alg M) (hs : Scaled M)
    (hf : FiberProp M) (hd : d M = 0) (x : K2 M) :
    x.1 1 = 0 ∧ x.1 2 = 0 ∧ x.1 4 = 0

theorem zero_d_K2_omega [CharP (RatFunc k) 2] (hm : Moves alg M) (hs : Scaled M)
    (hf : FiberProp M) (hd : d M = 0) (x : K2 M) :
    cVec M 1 * cVec M 1 * heInAmbient M (x.1 3) +
      cVec M 2 * cVec M 2 * heInAmbient M (x.1 5) = 0

-- (N1) ohne γ: α_tᵀ Ξ β_tᵀ ist skalar, mit Skalar Θ(j)
theorem zero_d_sandwich (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) (j : J30 M) (ξ : Fin 3 → Fin m → RatFunc k)
    (hξ : ∀ i, Q alg (ξ i) = (j : Fin 3 → V) i) :
    (∑ i, aVec M i * pLinear alg (ξ i)) = Theta M j ∧
    (∑ i, bVec M i * pLinear alg (ξ i)) = 0

-- (N3): π auf Ω und auf Y
theorem zero_d_pi_omega (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) (i : Fin 3) (h : H M) {t : Fin r} (ht : t ∈ Om M) :
    piJ M (alphaInJ M hs i h) t = -(bVec M i t * (h : V) t)

theorem zero_d_pi_Y (hm : Moves alg M) (hs : Scaled M) (hf : FiberProp M)
    (hd : d M = 0) (i : Fin 3) (h : H M) {t : Fin r} (ht : t ∈ Yset M) :
    piJ M (alphaInJ M hs i h) t = aVec M i t * R328.piN M h t

hergeleitet (Prosa). Für (A*) schlage ich eine Definition CaseASystem F : Prop vor (Existenz der Daten aus §6 mit den beiden Rangbedingungen als Matrix.rank) und

theorem noCaseA_of_no_system (K : Type u) [Field K] [CharP K 2]
    (h : ¬ CaseASystem (RatFunc (RatFunc K))) : NoCaseA (RatFunc K)

Aufwand nach dem Maßstab der Restbilanz: die Köpfe oben klein bis mittel; noCaseA_of_no_system mittel, weil die Basiswahl F⁹ = F³ ⊗ F³ und der GL₉-Wechsel formalisiert werden müssen. Am Status von NoCaseA ändert das nichts. Es ersetzt die offene Aussage durch eine rahmenfreie, die zum Ziel gleichwertig ist.

9. Was zuerst zu prüfen ist

offen.

(N3) und (N4) von einem anderen Modell nachrechnen lassen. Die Fehlerquelle ist die Indexführung in G₁, G₂ auf den Koszul-Elementen und auf R.
Die Gleichwertigkeit „(S) ⇔ Brent in Gestalt (N6)" gegenlesen, besonders den Schritt „Rang 44 ⇔ Y-Vollständigkeit und Kubikenbedingung".
c_comb_injective' und zero_d_K2_shape in Lean bauen. Erst danach zählt §4 als mehr als Prosa.
Die Kette (R1)–(R9) mit (S) vergleichen: Stehen dort alle Gleichungen der Operatorform aus §3, oder fehlt eine Kopplung?