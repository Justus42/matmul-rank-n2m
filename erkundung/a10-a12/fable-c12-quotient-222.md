Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ über F₂: die Stellen im Träger von U – zwei Ansatzpunkte und die Koordinaten von 𝒟

**Autor:** Claude Code (Fable). **Auftrag:** `erkundung/a10-a12/auftrag-fable-c12-quotient-222.md` (Auftragsnummer `fable-c12-quotient-222`).

**Lesestand:** Der Auftrag entstand in `b19ea40499d430ea1e935ce66f3338c8a84f3c4e`. Der erste Commit auf der ersten Elternlinie von `main`, der ihn enthält, ist `5d7c215` (Merge von Pull Request #1761). An diesem Stand habe ich gearbeitet.

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: mit einem Programm aus `fable-c12-quotient-222/` selbst gerechnet. *übernommen (Quelle)*: aus der genannten Datei, nicht nachgeprüft. *vermutet*: nicht belegt. Eine Kennzeichnung gilt bis zur nächsten. Nichts hier ist gegengelesen. Kein Lean-Lauf.

---

## Kurzantwort

**Kein Ausschluss.** Keiner der beiden Ansatzpunkte wird zu einem Widerspruch, für keinen Rest und für keinen der Fälle e = 0, e = 1. Es gibt aber zwei neue Aussagen für den Rest Nr. 3, beide auf einem dritten Weg gewonnen.

1. **Ansatzpunkt 1 (ker ζ) trägt nicht** (hergeleitet, §1). In Nr. 3, 4 und 6 hat jede Stelle im Träger von U in mindestens zwei Farbkanälen einen Endpunkt außerhalb des Farbraums, bei e = 0 wie bei e = 1. Deshalb ist ker ζ nie ein Produkt reiner Teile, und seine reinen Teile sind dieselben wie die von V_Y. Die Maschine aus §3 des Vorberichts gewinnt auf ker ζ keine einzige Stelle hinzu.
2. **Ansatzpunkt 2 (Quotient nach d) trägt nicht** (hergeleitet, §2).
   - Für jeden Punkt P gilt ohne Shitovs Rang: Auf den vier Geraden, die P meiden, liegen mindestens 1 + dim(V ∩ (P ⊗ X)³) Ω-Stellen.
   - Shitovs Rang 42 (übernommen) sagt darüber hinaus nur dim(V ∩ (P ⊗ X)³) ≤ 5. In Nr. 3 verbietet das genau eine Zahlenkombination.
   - Der Quotient hat Länge 47 − δ gegen den Rang 42. Er ist nicht annähernd straff, und für ⟨2,2,m⟩ gibt es keine Relationenzählung, die bei dieser Lücke greift.
3. **Dritter Weg: das Verfahren in den Koordinaten von 𝒟** (hergeleitet, §§3–5). Im Rest Nr. 3 bettet 𝒟 den rechten Raum X in F₂³ ⊗ Λ ein, mit Λ = 𝒟* = F₂⁵. Daraus:
   - **Satz E:** |Ω₀| ≤ 9 + s mit s ≤ 1. Also liegen mindestens **sieben** der 17 Ω-Stellen im Träger von U, ohne isolierte Rechtsform mindestens acht. (Der Vorbericht hatte fünf, mit Punktzerfall sechs.)
   - **Satz F (nachgerechnet):** X enthält einen binären dreidimensionalen Teilraum Z = F₂³ ⊗ λ₁, auf dem jede Abbildung aus 𝒟 als Vielfaches einer festen Bijektion Z → F₂³ wirkt. Ohne isolierte Rechtsform liegt Z an genau sechs der sieben Punkte „richtig“ im Y-Raum des Punktes.
   - Die Positivkontrolle an neun bekannten Verfahren besteht; dort gilt die Schranke aus Satz E mit Gleichheit (§6).
4. **Die Hängestelle ist jetzt eine endliche Frage** (hergeleitet, §7). In den Koordinaten von 𝒟 ist ein Verfahren aus Nr. 3 ein Datensatz in F₂⁵: 21 Teilräume und 17 Stellen. Jeder solche Datensatz, der die beiden Rangbedingungen erfüllt, wäre ein Verfahren der Länge 59. Ich habe ihn nicht durchsucht; auf der Ebene der Relationen allein bleiben Zehntausende Fälle.
5. **F₂ wird gebraucht** (§8) bei der Diagonale (P_i² = P_i macht die Diagonale von PPᵀ linear), bei Σ_P PPᵀ = 0 über die sieben Punkte und bei der Aufzählung in Satz F.

Gescheiterte Ansätze: `versuche/V-C12-quotient-222.md`.

---

## 0. Eingänge

**Übernommen (`fable-c12-neuer-ansatz.md` §§1–4; dort hergeleitet, nicht gegengelesen).** Satz A, der Datensatz (B1)–(B5), Satz C, die Bezeichnungen V_Y, B_c, B, W_{P,c}, Ω₀, Signatur, U^⊥, Klassen. In den Resten mit u = 2 ist m = 12, r = 59, |Ω| = 17, dim B = 21, und die Klassenabbildung U^⊥ → E/B ist bijektiv.

**Übernommen (`opus-moonshot-c12.md` §1, §3; `chatgpt-c12-lemma-b.md` §§1–3; `chatgpt-c12-f2-e11-hebel.md` §2, §4).**
- (E1) Punktzerfall: B_c = ⊕_P P ⊗ W_{P,c}, W_P = ⊕_c W_{P,c}, Σ_P dim W_P = 21.
- (E2) 𝒟 = {T: X → F₂³ : T(W_P) ⊆ ⟨P⟩ für alle P} ist binär, und H ⊆ 𝒟_F.
- (E3) dim 𝒟 = 5 in Nr. 3, Nr. 4 und in Nr. 6 ohne linearen Annullator von U.
- (LB) Lemma B: G_T = c(T)·V₀ mit e ∈ {0, 1}, r = rk c ≥ 2 im offenen Fall. Lokale Formeln: bei e = 0 an aktiven Stellen T(q) = η a + c₀ b, T(p) = (η + c₁) b + c₂ a; bei e = 1 T(Q(v)) = η A(v) + c(T)(v) d_t mit d_t ≠ 0. Aktiv heißt Signatur ≠ 0.
- (e0) Bei e = 0 liegen die aktiven Stellen auf den drei Geraden durch einen binären Punkt d, und die Signatur ist durch die Gerade bestimmt.
- (K) K35a; in Nr. 3 ist k_H = 12, es gibt keine lineare H-Relation; z_d ≤ 1; höchstens eine isolierte binäre Rechtsform.

**Übernommen (Auftrag; `erkundung/stufe18/s18-02-literaturwache.md`, dort nach Shitov 2026; im Repo nicht geprüft).** R(⟨2,2,m⟩) = ⌈7m/2⌉ über jedem Körper, also 42 bei m = 12. Benutzt nur in §2, zweiter Absatz.

**Farben.** Wie in den Vorberichten: Farbe 1 ist (a, q), Farbe 2 ist (b, p), Farbe 3 ist (a + b, p + q). Für eine Ω-Stelle ist N_t = ℓ₁ × ℓ₂ die Normale ihrer Geraden.

## 1. Ansatzpunkt 1: ker ζ

**Hergeleitet (aus (LB), in Nr. 3, 4, 6).** Es sei γ_c(T) = c(T)(v_c) der Wert der Form c(T) an der Farbe c. Für eine aktive Stelle t und T ∈ 𝒟 gilt

- bei e = 0: T(ρ_c(t)) ≡ γ_c(T)·ℓ′ modulo ⟨ℓ_c(t)⟩, mit einem zweiten Punkt ℓ′ der Geraden von t;
- bei e = 1: T(ρ_c(t)) ≡ γ_c(T)·d_t modulo ⟨ℓ_c(t)⟩.

(Koeffizientenvergleich in den lokalen Formeln; bei e = 0 ist (γ₁, γ₂, γ₃) = (c₀, c₂, c₀ + c₁ + c₂).)

Liegt der Endpunkt ℓ_c ⊗ ρ_c im Farbraum B_c, so ist ρ_c ∈ W_{ℓ_c,c} und T(ρ_c) ∈ ⟨ℓ_c⟩ für jedes T ∈ 𝒟. Also liegt der Endpunkt der Farbe c außerhalb von B_c, sobald γ_c ≠ 0 ist und (bei e = 1) d_t nicht der Punkt ℓ_c(t) ist.

- Wegen r ≥ 2 sind mindestens zwei der drei Funktionale γ_c ungleich null. Bei e = 1 sind es alle drei, denn c(𝒟) ist der volle Raum der Linearformen.
- Bei e = 1 ist d_t höchstens einer der drei Punkte ℓ_c(t).

**Folgerung.** Jede aktive Stelle hat in mindestens zwei Kanälen einen Endpunkt außerhalb des Farbraums.

**Warum der Ansatz damit endet.** Für ζ ∈ U, ζ ≠ 0, ist ker ζ = V_Y ⊕ ⟨z(t_s)⟩ mit einer aktiven Stelle t_s. Jedes Element von ker ζ außerhalb von V_Y hat modulo ∏ B_c dieselben Reste wie z(t_s), also Reste in mindestens zwei Kanälen. Es ist nie rein. Die reinen Teile von ker ζ sind daher genau B₁, B₂, B₃, und ker ζ ist kein Produkt reiner Teile. Die Maschine des Vorberichts braucht aber Endpunkte in Farbräumen. Sie sieht auf ker ζ dieselben Stellen wie auf V_Y.

Die Abschwächung „höchstens eine Klassenabhängigkeit“ hilft nicht: Sie setzt voraus, dass die zusätzlichen Stellen überhaupt in den Datensatz passen.

## 2. Ansatzpunkt 2: der Quotient nach einem Punkt

**Hergeleitet (für jedes binäre Verfahren der Länge 59, ohne Shitov).** Das binäre Wörterbuch gilt für ⟨2,2,m⟩ wörtlich, mit E′ = F₂² ⊗ X: dim V′ = r′ − 2m, |Y′_c| ≤ dim V′ − dim D′_c, codim V₀′ ≤ |Ω′|. Aufsummieren gibt

  |Ω′| ≥ 4m − r′.

Für einen Punkt P sei δ_P = dim(V ∩ (P ⊗ X)³). Die Bilder der Produkte modulo P spannen einen Raum der Dimension 59 − 12 − δ_P auf (Lemma S der Beweisarchitektur, Zeilenfassung). Eine Basis daraus ist ein Verfahren für ⟨2,2,12⟩. Linken Rang zwei behalten nur Ω-Stellen, deren Gerade P meidet.

**Lemma Q.** Auf den vier Geraden, die P meiden, liegen mindestens 1 + δ_P Ω-Stellen. Dabei ist δ_P ≥ Σ_c dim W_{P,c}.

**Mit Shitovs Rang (übernommen).** 47 − δ_P ≥ 42, also δ_P ≤ 5. In Nr. 3 ist ohnehin dim W_P ≤ 4 (§3, (D3)), und δ_P ≤ dim W_P + 2. Shitovs Rang verbietet dort nur dim W_P = 4 zusammen mit zwei Signaturrichtungen in V ∩ (P ⊗ X)³.

**Der Fall e = 0 und P = d (hergeleitet aus (LB), (e0)).** Für T ∈ 𝒟 und n ∈ F₂³ ist M = [n]_× T ein Funktional auf E, das auf B verschwindet. (W0) gibt für jedes Farbpaar c ≠ c′

  [n]_× T = Σ_{t ∈ Ω} η̃_t(T) (n·N_t) C_t,

mit η̃_t = η_t an inaktiven Stellen. Für n = d fallen alle Stellen auf Geraden durch d weg, also alle aktiven:

  [d]_× T = Σ_{t meidet d} η_t(T) (d·N_t) C_t.

Die linke Seite verschwindet nur für Abbildungen mit Bild in ⟨d⟩. Also liegen auf den vier Geraden, die d meiden, mindestens 5 − z_d ≥ 4 Stellen, alle inaktiv. Das ist Dots Zählbedingung (`chatgpt-c12-lemma-b.md` §3), hier ohne Θ gewonnen. Mit Lemma Q zusammen: mindestens max(5 − z_d, 1 + δ_d).

**Wo der Ansatz hängt.**
- Die untere Schranke für die inaktiven Stellen (vier oder fünf) und die obere aus §4 (neun oder zehn) widersprechen sich nicht.
- Der Quotient hat Länge 47 − δ_d. Bis zum Rang 42 fehlen 5 − δ_d. Die Zählidentität hat dort den Fehlbetrag σ′ = 2(|Ω′| − 1 − δ_d), und nichts zwingt ihn zu null. Eine „straffe Maschine“ für ⟨2,2,12⟩ bräuchte δ_d = 5.
- Die beiden Geraden, auf denen ein binäres Element von U trägt, werden im Quotienten zu Punkten. Die aktiven Stellen werden dort zu Stellen vom linken Rang eins. Ihre Signatur bleibt als Funktional auf V′ nur erhalten, wenn es auf V ∩ (d ⊗ X)³ verschwindet. Ich habe keine Aussage gefunden, die das erzwingt oder verbietet.

## 3. Das Verfahren in den Koordinaten von 𝒟

**Hergeleitet.** Es sei Λ = 𝒟* und Ŷ: X → F₂³ ⊗ Λ die Abbildung x ↦ (T ↦ T x). Für w ∈ W_P ist Ŷ(w) = P ⊗ λ_w. Setze Λ_P = {λ_w : w ∈ W_P}. Weiter sei Φ: E → F₂³ ⊗ F₂³ ⊗ Λ, P ⊗ x ↦ P ⊗ Ŷ(x). Sym ist der Raum der symmetrischen 3×3-Matrizen (Dimension 6), Alt₀ darin der Teil mit Diagonale null (Dimension 3), und alt die Projektion F₂³ ⊗ F₂³ → Λ²F₂³ modulo Sym. Ψ = alt ∘ Φ.

**Satz D (Rest Nr. 3).**
- (D1) Ŷ ist injektiv. X ist ein zwölfdimensionaler Teilraum von F₂³ ⊗ Λ, und es gibt einen dreidimensionalen Raum ℛ ⊆ F₂³ ⊗ 𝒟 von Relationen R = (R₁, R₂, R₃) mit Σ_i (R_i x)_i = 0.
- (D2) Φ(B) = ⊕_P PPᵀ ⊗ Λ_P ⊆ Sym ⊗ Λ, Dimension 21. Für jedes n und T ∈ 𝒟 verschwindet [n]_× T auf B.
- (D3) dim Λ_P ≤ 5 − rank_P ≤ 4, mit rank_P = dim{PᵀR : R ∈ ℛ} ≥ 1.
- (D4) Für t ∈ Ω₀ gibt es η_t ∈ Λ mit Ŷ(ρ_c(t)) = ℓ_c(t) ⊗ η_t für alle drei Farben, und η_t liegt in Λ_{ℓ_c(t),c} für jede Farbe. Die Klasse von t geht unter Ψ auf N_t ⊗ η_t.
- (D5) Der Kern von Ψ auf E/B hat die Dimension s := dim{(T₁, T₂, T₃) ∈ 𝒟³ : (T_i x)_j = (T_j x)_i}. Es ist s ≤ 1, und s = 1 genau dann, wenn es eine isolierte binäre Rechtsform gibt.

*Beweis.*
- (D1): H ⊆ 𝒟_F und k_H = 12 heißt, dass schon die Abbildungen aus H keinen gemeinsamen Kern in X_F haben. dim(F₂³ ⊗ Λ) = 15.
- (D2): Φ(P ⊗ w) = PPᵀ ⊗ λ_w. Φ ist injektiv und dim B = 21. Für das Funktional: Pᵀ [n]_× P = 0.
- (D3): P ⊗ λ liegt genau dann in X, wenn alle (PᵀR)(λ) verschwinden. Wäre rank_P = 0, so läge P ⊗ λ für jedes λ in X_F, auch für das λ, das auf H verschwindet. Das widerspricht (D1) für H.
- (D4): Für t ∈ Ω₀ liegt der Endpunkt ℓ_c ⊗ ρ_c in B_c, also ρ_c ∈ W_{ℓ_c,c} und T ρ_c = η_c(T) ℓ_c. Aus ρ₃ = ρ₁ + ρ₂ und ℓ₃ = ℓ₁ + ℓ₂ folgt η₁ = η₂ = η₃. Die Klasse ist ℓ₁ ⊗ ρ₂, ihr Bild ℓ₁ℓ₂ᵀ ⊗ η_t.
- (D5): Ψ ist auf E die Paarung mit den Funktionalen [n]_× T. Der Kern von Alt ⊗ 𝒟 → B^⊥ sind die symmetrischen Tripel; beide Räume haben Dimension 15. Zu einem symmetrischen Tripel M ≠ 0 sei μ(n) = M(·)n ∈ 𝒟.
  - Rang 3: Das Urbild von H unter μ_F ist mindestens zweidimensional. Für unabhängige n, n′ mit μ(n) = T_h, μ(n′) = T_{h′} gibt die Symmetrie (n′·a) h = (n·a) h′. Das ist eine lineare H-Relation oder ein Verstoß gegen K35a.
  - Rang 2: Alle Werte liegen in der Ebene senkrecht zum Kern n₀. Das Bild von μ_F trifft H in einem h ≠ 0, und (n₀·a) h = 0 verstößt gegen K35a.
  - Rang 1: M(x) = f(x) vvᵀ mit einer bei v isolierten Rechtsform f. Zwei solche an verschiedenen Punkten ergäben Rang 2; am selben Punkt gibt es höchstens eine (übernommen, (K)). ∎

**Gestalt der aktiven Stellen (hergeleitet aus (LB)).** Bei e = 0 ist an einer aktiven Stelle
  Ŷ(ρ₁) = ℓ₁ ⊗ η_t + ℓ₂ ⊗ c₀, Ŷ(ρ₂) = ℓ₂ ⊗ (η_t + c₁) + ℓ₁ ⊗ c₂,
mit den festen Vektoren c₀, c₁, c₂ ∈ Λ. Bei e = 1 ist Ŷ(ρ₁) = ℓ₁ ⊗ η_t + d_t ⊗ c_s, Ŷ(ρ₂) = ℓ₂ ⊗ η_t + d_t ⊗ c_t. Der nichtsymmetrische Teil des Pfadwerts im Kanal c ist N_t ⊗ γ_c bzw. (ℓ_c ∧ d_t) ⊗ γ_c. Das ist §1 in Koordinaten.

## 4. Satz E: höchstens neun oder zehn Stellen außerhalb des Trägers von U

**Hergeleitet.** Es sei 𝒦 = Φ(B) ∩ (Alt₀ ⊗ Λ).

**Lemma E1.** dim 𝒦 = 9, und 𝒦 ist der Raum der linearen Abbildungen x: F₂³ → Λ, zu denen es ein x₀ gibt mit x(P) + x₀ ∈ Λ_P für alle sieben Punkte.

*Beweis.* Die Diagonale ist auf Sym linear, und diag(PPᵀ) = P, weil P_i² = P_i ist. Also ist diag(Φ(P ⊗ w)) = Ŷ(w), und diag bildet Φ(B) auf Ŷ(X) ab. Der Kern hat Dimension 21 − 12. Für die Beschreibung: Σ_P P_k PPᵀ = [e_k]_× und Σ_P PPᵀ = 0 über die sieben Punkte. ∎

**Satz E (Rest Nr. 3).** |Ω₀| ≤ 9 + s ≤ 10. Im Träger von U liegen mindestens sieben Ω-Stellen, ohne isolierte Rechtsform mindestens acht. Ist s = 0, so gibt es unter den Stellen von Ω₀ keine Relation (b₀ = 0).

*Beweis.* Für t ∈ Ω₀ ist die Summe der drei Pfadkanäle ℓ₁ρ₂ᵀ + ℓ₂ρ₁ᵀ ein Element von B (Vorbericht, (B5)). Ihr Bild unter Φ ist (ℓ₁ℓ₂ᵀ + ℓ₂ℓ₁ᵀ) ⊗ η_t, also der Vektor N_t ⊗ η_t in Alt₀ ⊗ Λ. Er liegt in 𝒦. Andererseits sind die Klassen der Stellen aus Ω₀ modulo B unabhängig, und Ψ bildet sie auf dieselben Vektoren N_t ⊗ η_t ab, mit einem Kern der Dimension s. Also |Ω₀| − s ≤ dim 𝒦 = 9. Eine Relation unter den Stellen von Ω₀ hätte Kanalsumme null, also Σ N_t ⊗ η_t = 0; bei s = 0 widerspricht das der Unabhängigkeit der Klassen. ∎

**Verhältnis zu Satz C.** Satz C zählt Relationen und braucht das Einsetzen. Satz E braucht kein Einsetzen, dafür k_H = 12 und K35a. Bei |Ω₀| = 10 verlangt Satz C (Tabelle im Vorbericht) b₀ ≥ 1 für l = 0 und l = 2; Satz E erlaubt b₀ ≤ s ≤ 1. Jede Relation gibt eine eigene Richtung im Kern von Ψ. Bei |Ω₀| = 10 ist also s = 1, und für l = 0 und l = 2 ist b₀ = 1 genau.

**Nr. 4 und Nr. 6 (hergeleitet, unvollständig).** Dort ist k_H = 11, Ŷ hat einen Kern der Dimension höchstens eins, und dim 𝒦 ≤ 10. Für s fehlt die Schranke: Der Fall Rang 3 in (D5) benutzt, dass es keine lineare H-Relation gibt. Es bleibt |Ω₀| ≤ 10 + s mit unbekanntem s.

## 5. Satz F: der konstante Teil

**Hergeleitet.** Die Abbildung ℛ ⊗ F₂³ → 𝒟, R ⊗ P ↦ PᵀR, habe das Bild 𝒟_ℛ und den Kern 𝒲 (ein Raum von 3×3-Matrizen). Es sei Λ₀ der Annullator von 𝒟_ℛ in Λ. Das ist die Menge der λ mit F₂³ ⊗ λ ⊆ X. Mit l₀ = dim Λ₀ ist dim 𝒲 = 4 + l₀. Für N_P = {R : PᵀR = 0} gilt N_P = {R : R ⊗ P ∈ 𝒲} und dim Λ_P ≤ 2 + dim N_P. Aus Σ_P dim Λ_P = 21 folgt Σ_P dim N_P ≥ 7.

**Nachgerechnet** (`konstanter_teil.py`, Ausgabe `lauf-konstanter-teil.txt`). Unter allen vierdimensionalen Teilräumen 𝒲 von F₂⁹, die kein R ⊗ F₂³ enthalten, ist Σ_P dim N_P höchstens 6.

**Satz F (Rest Nr. 3).**
- (F1) Λ₀ ≠ 0. Es gibt λ₀ ≠ 0 und eine binäre lineare Injektion x: F₂³ → X mit T(x(v)) = λ₀(T)·v für alle T ∈ 𝒟 und alle v. Der binäre Hyperraum 𝒟₀ = ker λ₀ von 𝒟 verschwindet auf Z = x(F₂³), und H₀ = H ∩ 𝒟₀ hat Dimension drei.
- (F2) Für λ ∈ Λ₀, λ ≠ 0, sei S(λ) die Menge der Punkte P mit x_λ(P) ∈ W_P. Dann ist S(λ) nie die Menge aller sieben Punkte.
- (F3) Ist s = 0, so gibt es λ₁ ∈ Λ₀, für das S(λ₁) aus genau sechs Punkten besteht. Für jedes λ ∈ Λ₀, λ ≠ 0, ist |S(λ)| ≥ 7 − l₀ ≥ 4.

*Beweis.*
- (F1): Bei l₀ = 0 wäre dim 𝒲 = 4 und Σ dim N_P ≤ 6. Der Rest ist die Definition von Λ₀.
- (F2): Φ(P ⊗ x(P)) = PPᵀ ⊗ λ, und Σ_P PPᵀ = 0. Also Σ_P P ⊗ x(P) = 0. Lägen alle x(P) in W_P, wäre das eine Relation in ⊕_P P ⊗ W_P. Die Summe ist direkt nach (E1).
- (F3): Die sieben Elemente P ⊗ x(P) haben symmetrisches Bild, liegen also im Kern von Ψ. Bei s = 0 ist das B. Also ist P ⊗ x(P) = Σ_Q Q ⊗ w_Q mit w_Q ∈ W_Q, und unter Φ folgt: Es gibt κ_P ∈ Λ mit κ_P ∈ Λ_Q für Q ≠ P und λ + κ_P ∈ Λ_P. Dann liegt F₂³ ⊗ κ_P in X, also κ_P ∈ Λ₀. Für P ∉ S(λ) ist κ_P ≠ 0, und S(κ_P) enthält alle Punkte außer P; nach (F2) ist es genau diese Menge. Die Abbildung a ↦ κ_a auf F₂⁷ hat den Kern F₂^{S(λ)} und Bild in Λ₀. ∎

**Was Satz F nicht gibt.** Aus (F3) folgte ein Widerspruch zum Einsetzen, wenn die sechs Vektoren x(Q) farbrein wären: Dann enthielte F₂³ ⊗ Z sechs reine Tensoren aus Farbräumen, erlaubt sind fünf (Vorbericht, (B4) mit j = 3). x(Q) liegt aber nur in W_Q = ⊕_c W_{Q,c} und kann über die Farben gemischt sein. Ich habe keinen Grund gefunden, der die Mischung verbietet.

**Weitere Zahlen (nachgerechnet).** Für l₀ = 1, 2, 3 gibt es Teilräume 𝒲 mit Σ dim N_P ≥ 7, die auch die Schranken dim Λ_P ≤ 4 und höchstens 11 je Gerade zulassen; die Anzahlen stehen in `lauf-konstanter-teil.txt`. Auf der Ebene von ℛ allein fällt also nur l₀ = 0. Drei weitere Filter (s ≤ 1; höchstens eine Abbildung mit n ∘ T = 0 je n; die Determinante zu k_H = 12 nicht identisch null) habe ich in einer Nebenrechnung angewandt; sie streichen wenige Prozent und stehen nicht im Lauf.

## 6. Positivkontrolle

**Nachgerechnet** (`kontrolle_d.py`, Ausgabe `lauf-kontrolle.txt`). An neun bekannten binären Verfahren (Hopcroft–Kerr für m = 5 bis 8, zwei Blöcke für m = 10 und 12, die Katalogverfahren für m = 16, 17, 18) berechnet das Programm 𝒟 aus den Y-Stellen und prüft:
- Jedes T ∈ 𝒟 wirkt auf jede Ω-Stelle als Skalar (alle Stellen sind dort inaktiv).
- [n]_× T verschwindet auf B, und sein Wert auf der Klasse von t ist η_t(T)(n·N_t).
- Der Rang der Vektoren N_t ⊗ η_t ist mindestens |Ω| − s* und höchstens dim 𝒦, mit s* = dim E/B − rk(Alt ⊗ 𝒟 → B^⊥).

In allen neun Fällen gilt beides **mit Gleichheit**: rk = |Ω| − s* = dim 𝒦. Bei den zwei Blöcken für m = 12 ist dim 𝒟 = 4, der gemeinsame Kern null, s* = 0 und dim 𝒦 = 12 = |Ω|. Für ein Verfahren der Länge 59 aus Nr. 3 ist dim 𝒦 = 9 bei 17 Stellen; die Lücke füllen die aktiven Stellen.

**Grenze der Kontrolle.** Kein Kontrollverfahren hat aktive Stellen, und keines hat u > 0. Satz F ist an keinem Verfahren geprüft (dim 𝒟 = 5 mit gemeinsamem Kern null kommt im Bestand nicht vor).

## 7. Wo es hängt, und was als Nächstes entscheidbar wäre

**Hergeleitet.** In Nr. 3 ist ein Verfahren in den Koordinaten von 𝒟 der folgende Datensatz in Λ = F₂⁵:
- 21 Teilräume Λ_{P,c} mit Dimensionssumme 21; X = Σ_P P ⊗ Λ_P hat Dimension 12;
- höchstens zehn inaktive Stellen (Rahmen, η_t ∈ ∩_c Λ_{ℓ_c,c});
- mindestens sieben aktive Stellen mit der Gestalt aus §3 und den festen Vektoren c₀, c₁, c₂ bzw. c_s, c_t;
- Bedingungen: die Signaturen spannen genau zwei Dimensionen auf, und die Klassenabbildung U^⊥ → E/B ist bijektiv.

Die Y-Stellen sind durch die Λ_{P,c} bis auf Basiswahl bestimmt. Nach Astras Kriterium (`codex-astra-e11-c12-f2.md` §7, übernommen) sind Produktrang 59 und Pfadrang 23 hinreichend. **Jeder solche Datensatz wäre also ein Verfahren der Länge 59 für ⟨3,2,12⟩.** Umgekehrt hat jedes Verfahren aus Nr. 3 diese Gestalt, soweit die übernommenen Eingänge tragen. Der Ausschluss von Nr. 3 ist damit gleichwertig zur Unlösbarkeit eines Systems mit rund 300 Bit Unbekannten und großer Symmetrie (GL₅(F₂) auf Λ, die Kollineationen, die Farbvertauschungen).

Die offenen Stellen im Einzelnen:

| Ansatz | hängt an |
|---|---|
| ker ζ (§1) | aktive Stellen haben in zwei Kanälen Endpunkte außerhalb der Farbräume |
| Quotient nach d (§2) | Länge 47 − δ gegen Rang 42; keine Straffheit; Signatur überlebt den Quotienten nicht nachweisbar |
| Satz E (§4) | zählt nur inaktive Stellen; für aktive gibt es keinen Raum wie 𝒦, weil ihre Kanalsumme nicht in Alt₀ ⊗ Λ liegt |
| Satz F (§5) | die sechs Vektoren x(Q) können farbgemischt sein |
| Nr. 4, 6 | s unbeschränkt, weil die lineare H-Relation den Rang-3-Fall offen lässt |
| Nr. 5, Nr. 6 mit Annullator | dim 𝒟 > 5 möglich; nicht untersucht |

**Vermutet.** Der kürzeste Weg zu einer Entscheidung für Nr. 3 ist die erschöpfende Suche nach dem Datensatz, gestuft: zuerst ℛ mit l₀ ≥ 1 bis auf Symmetrie, dann die Λ_P, dann die Farbzerlegung mit dem Einsetzen als Filter, zuletzt die Stellen. Ob sie in vertretbarer Zeit endet, weiß ich nicht.

## 8. Kontrolle: Wo F₂ gebraucht wird

**Hergeleitet.**
- **Lemma E1:** diag(PPᵀ) = P gilt, weil P_i² = P_i ist. Über F₄ ist die Diagonale von PPᵀ nur semilinear in P, und diag ∘ Φ ist nicht Ŷ. Ebenso ist Σ_P PPᵀ = 0 eine Aussage über die sieben binären Punkte.
- **Satz E** braucht außerdem Satz B des Vorberichts (drei Farben) und, dass 𝒟 und die W_P binär sind (Lemma F über (E1), (E2)).
- **Satz F:** Die Aufzählung läuft über binäre Teilräume und zählt binäre Punkte. Über F₄ gäbe es 21 Punkte und andere Summen.
- **Lemma Q** gilt über jedem Körper mit drei Farben, also nur über F₂ in dieser Form; Shitovs Rang ist körperunabhängig.
- **§1** ist körperunabhängig, soweit Lemma B es ist, und verbietet nichts.

Kein Schritt, der etwas verbietet, ist körperunabhängig. Da nichts ausgeschlossen wird, löst die Kontrolle keinen Verdacht aus.

## 9. Prüfstellen und Grenzen

**Hergeleitet.** Tragende Stellen für eine Gegenlesung:

1. **(D5).** Die Gleichsetzung „Kern von Ψ auf E/B = symmetrische Tripel“ und die drei Rangfälle. Der Fall Rang 1 stützt sich auf Dots „höchstens eine isolierte Rechtsform“.
2. **Satz E.** Dass die Klasse ℓ₁ρ₂ᵀ (in Λ² ⊗ Λ) und die Kanalsumme (in Alt₀ ⊗ Λ) derselbe Vektor N_t ⊗ η_t sind, unter der festen Identifikation beider Räume mit F₂³ ⊗ Λ.
3. **Satz F.** Die Übersetzung von ℛ in den Kern 𝒲 und N_P = {R : R ⊗ P ∈ 𝒲}; die Bedingung „kein R ⊗ F₂³ in 𝒲“.
4. **§1.** Die Reste modulo ⟨ℓ_c⟩ aus den lokalen Formeln; bei e = 1 stützt sich die Aussage auf Dots Formel (1).
5. **Die übernommenen Eingänge** (E1)–(E3), (LB), (e0), (K) und der ganze Vorbericht. Keiner davon ist meines Wissens gegengelesen.

**Grenzen.**
- Kein Ausschluss, für keinen Rest und keinen Fall.
- Sätze D, E, F gelten nur für Nr. 3. Für Nr. 4 und 6 steht nur die unvollständige Fassung in §4. Nr. 5 und die Reste mit ℓ₀ > 0 sind nicht behandelt.
- Die Suche aus §7 ist nicht begonnen.

## 10. Läufe, Gelesenes, Offenlegung, Verbrauch

**Läufe (nachgerechnet).** `fable-c12-quotient-222/run.sh`, Python 3, nur Standardbibliothek, zusammen etwa vier Minuten. Nur Eingabefaktoren werden gelesen.

- `kontrolle_d.py` → `lauf-kontrolle.txt`: die Positivkontrolle aus §6.
- `konstanter_teil.py` → `lauf-konstanter-teil.txt`: die Aufzählung zu Satz F.
- `datensatz.py`, `gf2.py`: Hilfsfunktionen (Kopien aus `fable-c12-neuer-ansatz/`; `datensatz.py` wird nur als Modul geladen).

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag, die Liste von `versuche/` und die C₁₂-Notizen (aus der vorigen Sitzung, dazu `V-C12-neuer-ansatz-global.md`). Ganz: mein Vorbericht, `opus-moonshot-c12.md`, `chatgpt-c12-lemma-b.md`, `codex-astra-e11-c12-f2.md`. In Teilen: `chatgpt-c12-f2-e11-hebel.md` (§§1–5). Nicht gelesen: `erkundung/stufe18/s18-02-literaturwache.md` (Shitovs Rang nur aus dem Auftrag), `antigravity-c12-reste.md`, `codex-astra-e11-u2-luecke.md`, `opus-c12-resttest.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`.

**Offenlegung.** Aus dem Projektgedächtnis war nichts eingeblendet. Zwei Rechenfehler unterwegs, beide behoben: In `kontrolle_d.py` war Φ zuerst nicht als Tensorprodukt codiert (dim 𝒦 kam zu klein heraus). Die Nebenrechnung mit den drei weiteren Filtern liegt nicht im Repo.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau. Rechenblöcke: der längste etwa vier Minuten.

**Gescheiterte Ansätze.** `versuche/V-C12-quotient-222.md`.
