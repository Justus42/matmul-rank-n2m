> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 12.12.2026, 08:32
> - Batch: Auftrag claude:msgbatch_01R2dsqzGHSeqoaicvYw3rer, abgegeben 12.12.2026, 08:05, fertig 12.12.2026, 08:17
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 78.417 · Ausgabe 119.262 (davon Denken 110.024)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,70 US-$ (Eingabe 78.417 × 4 $/M, Ausgabe inkl. Denken 119.262 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Fächer und B-Defekt: Satz T ohne (U)

## 0. Ergebnis in Kürze

- **Die Lücke ist nicht geschlossen.** Eine Schranke s + θ − ℓ ≤ c·Δ_B mit fester Konstante habe ich nicht hergeleitet.
- **hergeleitet (Prosa):** Ein Ausschluss von Fächern bei Δ_B = 0 ist falsch. §2 gibt einen Kern mit einem Fächer (ℓ = 3, m = 5), der sich zu einem Verfahren mit Δ_A = Δ_B = 0 ergänzen lässt. Ein einzelner Fächer ist kostenfrei, weil er neben der W-Relation auch eine Relation zwischen den Zeilenräumen liefert.
- **hergeleitet (Prosa):** Die passende Zählgröße ist ε = ℓ + dim R_Ω − dim W₀, also W-Relationen minus R-Relationen. Es gilt ℓ ≤ m + ε/2. Das ist nur (I) in anderer Schreibweise. Neu ist die Struktur dahinter (§3):
  - Beim Hinzufügen eines Terms wächst ε nur, wenn er ganz im Spann der übrigen liegt.
  - Ein minimaler Teilkern mit ε > 0 ist daher „total redundant“.
  - ε ≤ ν(ψ), wobei ν(ψ) die Abhängigkeiten der Konikelemente mit linkem Punkt in einer Ebene zählt (Lemma H).
- **hergeleitet (Prosa), benutzt den Y-Teil:** Drei-Punkte-Lemma (§4). Hat ein exakter A-Split nur drei innere A-Punkte, so sind W_{p₁}, W_{p₂}, W_{p₃} unabhängig. Allgemein ist der Defekt χ einer Punkttripel höchstens die Zahl der Y-Terme mit A-Punkt außerhalb des Tripels.
  - Relationen zwischen verschiedenen inneren Punkten zahlen also mit Y-Termen an weiteren Punkten, nicht mit B-Defekt.
  - Im Drei-Punkte-Fall (insbesondere über F₂) ist Δ_B gar keine Zahlstelle: Jeder dort A-exakt ergänzbare Kern ist auch mit Δ_B = 0 ergänzbar.
  - Am Kern 24 greift das: χ = 12, also keine Ergänzung über F₂ und über jedem Oberkörper mindestens 12 Y-Terme an nicht-F₂-Punkten.
- **hergeleitet (Prosa):** Auf der B-Seite erhalte ich nur eine schwache Aussage (§5). Die Abweichung von (P1) hat Rang ≤ Δ_B, daraus dim T ≤ (1 + σ₁)·Δ_B mit σ₁ = Zahl der benutzten orientierten Sekanten. Am Kern 24 gibt das nur Δ_B ≥ 1.
- **offen:** Frage (Q) in §6. Sie ist für n = 3 die verbleibende Form von Mauer 1 im Drei-Punkte-Fall.
- **Abbruchregel:** Die Schranke für ℓ ist eine Umformulierung. Über die Blockgleichungen hinaus gehen nur §4 und §5, und sie schließen die Lücke nicht. Ich höre nach dem Messauftrag auf.

## 1. Rahmen

**übernommen (Quelle)** — Bezeichnungen aus `fable-n3-zutat.md`: H_t, R_t, T_t, W_t, q_t, X, W₀, (F), (Z3), (I). Aus M2 §1 nehme ich: Im exakten A-Split ist R·L_A die Identität auf dem Quotienten. Ausgeschrieben heißt das A_{t′}B_tC_{t′}A_t = δ_{tt′}A_t für alle Terme.

**hergeleitet (Prosa)** — Folgerungen für die Y-Terme A_s = x_sα_s (α_s Zeile, a_s = ker α_s ∈ P¹):

- Δ_B = |Y₂|, wobei Y₂ die Y-Terme mit rk B_s = 2 sind und Y₁ die mit B_s = β_sη_s (b_s = Kβ_s). Aus α_sB_sC_sx_s = 1 folgt a_s ≠ b_s.
- **A-Rahmen:** Die Abbildungen [x_s⊗B_s]: w ↦ x_s⊗wB_s bilden eine Basis von K²⊗X, d = dim X = 3m − ℓ, |Y| = 2d. Die duale Basis ist d_s = α_s⊗c̄_s mit c̄_s = c_s|_X.
- Für t ∈ Ω ist Q_{ts} := B_tC_sA_t = a_sλ_{ts} mit einer Zeile λ_{ts}. Also c_s(A_tMB_t) = λ_{ts}Ma_s.
- Für einen inneren Punkt p sei N_p = p·p^⊥ das nilpotente Element und κ_t[p] = A_tN_pB_t, W_p = span_t κ_t[p]. Das ist W_y aus den Kern-24-Berichten. Es gilt c̄_s ⊥ W_{a_s}.
- Für je drei verschiedene Punkte ist W₀ = W_{p₁} + W_{p₂} + W_{p₃}.

## 2. Ein Fächer bei Δ_A = Δ_B = 0

**hergeleitet (Prosa)** — Dreiecks-Normalform mit p₁ = e₁, p₂ = e₂, p₃ = e₁+e₂. Die Eckelemente sind g⊗σ, h⊗ρ, (g+h)⊗(ρ−σ). Daten in K³ (Basis E_i) und K⁵ (Basis e_j):

| t | g_t | h_t | ρ_t | σ_t |
|---|---|---|---|---|
| 1 | E₁ | E₂ | e₁ | e₄ |
| 2 | E₁ | E₃ | e₂ | e₅ |
| 3 | E₁ | E₂+E₃ | e₃ | −e₄−e₅ |

- **Fächer:** E₁⊗σ₁ + E₁⊗σ₂ + E₁⊗σ₃ = 0. Die R_t schneiden sich paarweise nur in 0, also s = 0, θ = 1, und (U) ist verletzt.
- **Unabhängigkeit:** Die elf Elemente aus P₁ (2), P₂ (3), P₃ (3), Q (3) sind unabhängig.
  - Die fünf Elemente mit linkem Faktor E₁ spannen E₁⊗K⁵.
  - Modulo E₁⊗K⁵ bleiben, als Paare (Zeile E₂, Zeile E₃): (e₁,0), (0,e₂), (e₃,e₃), (e₄,0), (0,e₅), (e₄+e₅, e₄+e₅). Diese sechs sind unabhängig.
- **Ergänzung:** Nach der Umkehrung aus `fable-n3-zutat.md` §1 ergänzt man mit vier Rang-eins-Matrizen zu einem Verfahren für ⟨3,2,5⟩ der Länge 27. Alle Y-Terme haben Rang-eins-B, also Δ_B = 0.
- **Zahlen:** dim W₀ = 8, dim R_Ω = 5, ε = 0.

Folgerung: (U) folgt nicht aus beidseitiger Exaktheit. Ein Fächer mit gemeinsamem innerem Punkt verhält sich wie eine Baumkante. Er senkt dim W₀ und dim R_Ω je um eins.

## 3. Satz T ohne (U): der ε-Kalkül

**hergeleitet (Prosa)** — Nur Blockgleichungen, jedes n. Für Ω′ ⊂ Ω sei m′ = dim R_{Ω′}, ℓ′ = |Ω′| und

$$\varepsilon(\Omega')=\ell'+m'-\dim W_{\Omega'},\qquad \sigma(\Omega')=n\,m'-\dim W_{\Omega'}-\ell'\ \ge 0 .$$

- ε = ρ_W − ρ_R mit ρ_W = 3ℓ′ − dim W (W-Relationen) und ρ_R = 2ℓ′ − m′ (R-Relationen).
- σ ≥ 0 ist (I). Es gilt σ = (n−1)m′ − 2ℓ′ + ε.
- Für n = 3: **ℓ′ = m′ + (ε − σ)/2**.
- Bezug zur Codex-Bilanz: s + θ − ℓ = ε + (ℓ − m′).

| Objekt | ε | σ |
|---|---:|---:|
| HK | 0 | 0 |
| Fächerbeispiel §2 | 0 | 4 |
| Sechserkern | 1 | 1 |
| Kern 24 | 2 | 0 |
| ⟨4,2,5⟩ (n = 4) | 1 | 0 |

**Schrittlemma.** Kommt u zu Ω′ hinzu, mit a = dim(R_u ∩ R_{Ω′}) und b = dim(W_u ∩ W_{Ω′}), so ist Δε = b − a.

- Es gilt W_u ∩ W_{Ω′} ⊂ W_u ∩ (H_u ⊗ (R_u ∩ R_{Ω′})). Also b = 0 bei a = 0 und b ≤ 1 bei a = 1.
- Daher Δε ≤ 1, mit Gleichheit genau bei (a,b) = (2,3): R_u ⊂ R_{Ω′} und W_u ⊂ W_{Ω′}.

**Satz T′.**

1. ε(Ω) ist höchstens die Zahl der (2,3)-Schritte in jeder Reihenfolge.
2. Gibt es ein Ω′ mit ε > 0, so hat ein minimales solches Ω* genau ε = 1, und jeder Term ist total redundant: W_u ⊂ Σ_{t≠u} W_t und R_u ⊂ Σ_{t≠u} R_t. Für n = 3 ist außerdem |Ω*| ≤ dim R_{Ω*}.
3. Gilt (E0): ε(Ω′) ≤ 0 für alle Ω′, dann ist ℓ ≤ (n−1)m/2, für n = 3 also ℓ ≤ m − σ/2.
4. Unter (U) und n = 3 gilt (E0). Totale Redundanz verlangt drei geteilte Elemente je Term, also einen Teilgraphen mit Mindestgrad 3. Den verbietet Satz T.

*Beweis.* Punkt 1 ist das Schrittlemma. Zu Punkt 2: Für jedes u ∈ Ω* ist ε(Ω*∖u) ≤ 0 und der letzte Schritt bringt höchstens 1. Punkt 3 folgt aus σ ≥ 0. ∎

Lesart der Kontrollen:

- **⟨4,2,5⟩:** dreiregulär mit (U), also jeder Term total redundant, ε = 1. Bei n = 4 erlaubt σ = 3m′ − 2ℓ + ε das.
- **Kern 24:**
  - Die vier Kopien haben zusammen ε = 4, σ = 4.
  - Der Zusatzterm hat (a,b) = (2,0), also Δε = −2 und Δσ = −4.
  - Ergebnis: ε = 2, σ = 0, ℓ − m = 1.
  - Der Überschuss entsteht also aus dem Schlupf σ = 1 jeder Kopie und nicht aus dem Zusatzterm.
- **Sechserkern:** ρ_W = 7, ρ_R = 6. Die sieben von Kanten und Fächern erzeugten R-Relationen haben genau eine Abhängigkeit.

**Lemma H (Hyperebenenschnitt).** Sei ψ ∈ (K^n)* mit ψA_t ≠ 0 für alle t, und Π = ker ψ. Dann hat jeder Term genau ein Konikelement mit linkem Punkt in Π: κ_t^ψ = (H_t ∩ Π) ⊗ ψA_tB_t. Mit ν(ψ) = ℓ − dim span{κ_t^ψ} gilt

$$\varepsilon(\Omega)\le\nu(\psi),\qquad \ell\le\frac{(n-1)\,m+\nu(\psi)}{2}.$$

*Beweis.* Linksmultiplikation mit ψ bildet W₀ surjektiv auf R_Ω ab, und die κ_t^ψ liegen im Kern. Direkter: Σ_t (H_t∩Π)⊗R_t liegt in Π⊗R_Ω und hat Dimension 2ℓ − ν, weil die q_t modulo X unabhängig sind. ∎

- ν ist monoton in Ω. Also folgt aus ν(ψ) = 0 für ein ψ schon (E0).
- Für n = 3 mit Koordinate ξ_t des Punkts H_t∩Π auf der Geraden P(Π): ν(ψ) = dim{(r_t) ∈ ⊕R_t : Σ r_t = 0, Σ ξ_t r_t = 0}.
- Vorhersagen: ν ≥ 1 für alle ψ am Sechserkern und am ⟨4,2,5⟩-Verfahren, ν ≥ 4 am Kern 24. Bei HK erwarte ich ν = 0 für generisches ψ. Das habe ich nur für den Kreis mit Dreiecksrahmen überschlagen.

## 4. Der Y-Teil: Drei-Punkte-Lemma

**hergeleitet (Prosa)** — Sei der A-Split exakt. Für ein Tripel verschiedener Punkte p₁, p₂, p₃ sei

- f_i = Zahl der Y-Terme mit a_s = p_i,
- F_rest = 2d − f₁ − f₂ − f₃,
- χ(p₁,p₂,p₃) = Σ_i dim W_{p_i} − dim W₀.

**Lemma D.** χ(p₁,p₂,p₃) ≤ F_rest. Ist F_rest = 0, so ist X = X₁⁰ ⊕ X₂⁰ ⊕ X₃⁰ mit W_{p_i} ⊂ X_i⁰, und W₀ = W_{p₁} ⊕ W_{p₂} ⊕ W_{p₃}.

*Beweis.* Sei C_i = span{c̄_s : a_s = p_i} ⊂ X*, dim C_i = f_i, und X_i⁰ = C_i^⊥ ⊇ W_{p_i}.

- Skaliere α₃ = α₁ + α₂.
- Die d_s sind unabhängig. Also ist (c₁,c₂,c₃) ↦ α₁⊗(c₁+c₃) + α₂⊗(c₂+c₃) injektiv, und C₁∩C₂∩C₃ = 0.
- Damit ist X₁⁰ + X₂⁰ + X₃⁰ = X. Die Summenabbildung ⊕X_i⁰ → X hat einen Kern der Dimension 3d − Σf_i − d = F_rest.
- Eingeschränkt auf ⊕W_{p_i} → W₀ hat der Kern die Dimension χ. ∎

**Folgerung (Äquivalenz im Drei-Punkte-Fall).** Für einen Kern (A_t, B_t) und ein Tripel sind gleichwertig:

- (i) Ergänzung zu einem Verfahren mit Δ_A = 0, dessen A-Punkte im Tripel liegen;
- (ii) Q ist unabhängig modulo W₀, und W_{p₁}, W_{p₂}, W_{p₃} sind unabhängig;
- (iii) Ergänzung mit Δ_A = Δ_B = 0.

(i)⇒(ii) ist Lemma D, (ii)⇒(iii) die Umkehrung aus §2. Im Drei-Punkte-Fall kostet also nichts B-Defekt. Über F₂ gibt es nur drei Punkte.

**Kontrollen (hergeleitet aus den Zahlen der Berichte).**

- **HK4, HK5:** dim W_p an den F₂-Punkten 2,2,4 und 3,3,4, Summe 2ℓ = dim W₀. χ = 0, passend zum F₂-Rahmen.
- **Sechserkern:** 5 + 4 + 5 − 11 = 3. Keine A-exakte Ergänzung über F₂. Über F₄ ist χ für jedes Tripel positiv (3 bis 6).
- **Kern 24:** 21 + 17 + 21 − 47 = 12.
  - Über F₂ gibt es keine A-exakte Ergänzung. Das deckt sich mit PR #768.
  - Über jedem Oberkörper liegen mindestens 12 Y-Terme an nicht-F₂-Punkten.
  - Über F₄ gilt: f₁₂+f₁₃ ≥ 12, f₁₀+f₁₁ ≥ 24, f₀₁+f₁₀ ≥ 24, f₀₁+f₁₁ ≥ 20, f₁₁+f₁₃ ≥ 16, f₁₀+f₁₃ ≥ 20, f₀₁+f₁₃ ≥ 16. Mit 12 statt 13 gelten dieselben Schranken.
  - Diese Ungleichungen sind mit Σf = 94 und f_y ≤ q_y verträglich, etwa f = (20, 22, 20, 16, 16). Sie sind schärfer als Σ dim K_y an den beiden Punkten (8).
- **Drei-Punkte-Ergänzungen der Kerne:** Ein Schnitt T ≠ 0 über allen Paaren erzwingt χ > 0 für jedes Tripel. Nach dem Paartest haben die Sechserkerne und der Kern 24 über F₄, F₁₆ und F₆₄ also keine Drei-Punkte-Ergänzung.

## 5. B-Seite: Abweichung von (P1) hat Rang ≤ Δ_B

**hergeleitet (Prosa)** — Sei Δ_A = 0. Auf ⊕_t R_t (Dimension 6m + Δ_B) ist G = R·L_B idempotent vom Rang 6m. Also hat I − G den Rang Δ_B. Der Block von Ω nach Y ist φ ↦ (Σ_t (φ_t a_s) λ_{ts} B_s)_s.

**Lemma B.** Die Abbildung Λ^β: ⊕_Ω (K²)* → K^{Y₁}, φ ↦ (c_s(Σ_t A_tβ_sφ_tB_t))_s, hat Rang ≤ Δ_B. Bei Δ_B = 0 ist sie null, also c̄_s ⊥ W_{a_s} + W_{b_s}. Das ist (P1).

**Folgerung.** Sei T = ∩ (W_a + W_b) über alle Paare und σ₁ die Zahl der orientierten Paare (a_s, b_s), s ∈ Y₁. Dann ist dim T ≤ (1 + σ₁)·Δ_B.

*Beweis.* Die Auswertung v ↦ (c̄_s(v))_s ist auf X injektiv.

- Die Y₂-Koordinaten tragen höchstens Δ_B bei.
- Für s mit (a_s, b_s) = (a, b) schreibe v = w_a + w_b. Dann ist c_s(v) = c_s(w_b), bis auf Skalare die s-Koordinate eines Bildvektors von Λ^β.
- Je orientiertem Paar ist der Beitrag also höchstens Δ_B. ∎

- **Kern 24:** dim T = 8 über F₄ und F₁₆ (Paartest). Daraus folgt Δ_B ≥ 1 für jede A-exakte Ergänzung über diesen Körpern. Das ist verträglich mit Δ_B ≥ 6 aus M2 §2.4, aber schwächer.
- **Sechserkern:** dim T = 2 über F₄, F₁₆, F₆₄, also dort keine Ergänzung mit Δ_B = 0. Zusammen mit §4 (keine über F₂) beantwortet das die Fortsetzungsfrage für diese Körper mit nein.
- Die Konstante hängt an σ₁, über F_q höchstens q(q+1). Eine gleichmäßige Konstante habe ich nicht.

**offen** — Die Kreuzzeilen M2.1–M2.4 und die transponierte Faserschranke habe ich angesehen. Eine Zahlstelle für Fächer fand ich dort nicht. Fächer sind genau die Stellen, an denen span{η_t : t ∈ Ω^x} kleiner als |Ω^x| ist. Die transponierte Schranke begrenzt das nicht.

## 6. Wo die Lücke jetzt liegt

**offen** — Frage (Q), n = 3: Seien (A_t, B_t) mit lösbaren Blockgleichungen und unabhängigen W_{p₁}, W_{p₂}, W_{p₃}. Kann ein Teilkern total redundant sein, mit ε = 1?

- Unter der Unabhängigkeit heißt das: Jedes der drei Eckelemente jedes Terms liegt im Spann der gleichfarbigen Eckelemente der übrigen.
- Bei „nein“ folgt ℓ ≤ m für alle exakten Drei-Punkte-Splits, ohne (U).
- **übernommen (HK71, nicht nachgelesen):** Über F₂ ist r ≥ 5m bekannt. Dort kann also kein solcher Teilkern mit ε > σ gestapelt werden.
- Für mehr als drei Punkte fehlt auch der Ersatz für Lemma D. Die Sekantenzerlegung lässt bei disjunkten Sekanten Relationen zwischen verschiedenen Punkten zu.

## 7. Messauftrag für Codex

Daten wie bisher: HK3–HK8, die 30 Sechserkerne, Kern 24, ⟨4,2,5⟩. Vor jeder Messung Brent- bzw. Blockkontrolle.

- **C1, ε-Kalkül.**
  - Je Objekt ε, σ, ρ_W, ρ_R.
  - Je Term (a_u, b_u) gegen den Rest.
  - An den Sechserkernen alle 64 Teilmengen: Welche ist minimal mit ε > 0, und ist sie total redundant?
  - Prüfen: Die sieben R-Relationen aus Kanten und Fächern haben Rang 6.
- **C2, ν(ψ).**
  - 20 zufällige zulässige ψ, über F₁₀₁ (HK, ⟨4,2,5⟩) und F₆₄ (Kerne).
  - Ausgabe: ν(ψ) und dim(W₀ ∩ Π⊗K^m) − rk{κ_t^ψ}.
  - Gegen die Vorhersagen aus §3 halten.
- **C3, innere Punkte der Relationen.** Für jede Kante und jeden Fächer der Kerne: an welchen inneren Punkten liegen die beteiligten Konikelemente? χ für alle Tripel über F₄.
- **C4, Lemma D an echten Rahmen.** Am HK5-Rahmen und am F₄-Rahmen von HK4 (`claudecode-kern-24-f4_rahmen-hk4-F2.txt`): f_a je Punkt, χ ≤ F_rest für alle Tripel, c̄_s ⊥ W_{a_s}.
- **C5, Fächerbeispiel.** Das Verfahren aus §2 bauen (27 Terme) über F₂, F₃, F₁₀₁. Brent, Δ_A = Δ_B = 0, s = 0, θ = 1, (U) verletzt.
- **C6, Sechserkern über F₄ mit Δ_B > 0.**
  - Die SAT-Instanz (n = 24) mit den χ-Ungleichungen als Zusatzbedingungen.
  - Bei Erfolg die Zahl der Rang-zwei-B_s minimieren.
  - Das misst, welches Δ_B ein Sechserkern wirklich braucht.
- **C7, Frage (Q).**
  - Suche über F₂, F₃, F₄ nach (g_t, h_t, ρ_t, σ_t) mit ℓ ≤ 9, n = 3.
  - Bedingungen: P₁⊕P₂⊕P₃⊕Q direkt und ε ≥ 1.
  - Startkandidaten: Inzidenzkonfigurationen mit drei Punkten je Gerade, mindestens drei Geraden je Punkt und einer Dreifärbung der Punkte, bei der jede Gerade alle Farben trägt (etwa Pappus).

## 8. Schlusszeile

**Mauer 1:** hergeleitet ist, dass Fächer bei Δ_B = 0 vorkommen und dass im Drei-Punkte-Fall nicht Δ_B, sondern die Unabhängigkeit der W_p die Kerne ausschließt; ℓ ≤ m im beidseitig exakten Split bleibt offen und hängt an (Q). **Steigung:** gerechnet nichts, abgeschätzt nichts, keine neue Zeile.
