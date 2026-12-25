Außerhalb der Stufen, ungeprüft, kein Status.

# θ = 2 im nichtbinären Typ (3,1): Wo die Länge eingeht, und warum drei Wege sie nicht greifen

Auftrag: `erkundung/moonshots/auftrag-opus-theta-zwei-laenge.md`. Ausgangspunkt ist Fables Bericht `erkundung/moonshots/claude/fable-theta-zwei.md` (im Folgenden FTZ) mit der Versuchsdatei `versuche/V-FTZ-theta-zwei-laenge.md`.

Kennzeichnung: **[H]** hergeleitet (von mir, ungeprüft), **[Ü]** übernommen (mit Quelle, nicht nachgeprüft), **[N]** nachgerechnet (Programm im Ordner `opus-theta-zwei-laenge/`), **[V]** vermutet.

---

## 0. Ergebnis in Kürze

**Der Typ (3,1) bei θ = 2 ist nicht ausgeschlossen.** Weder H4 außen noch H5 bei θ = 2 wird geschlossen. Nach der Abbruchregel des Auftrags (drei Ansätze ohne Fortschritt) benenne ich die Hängestelle (§7) und lege die Ansätze in `versuche/V-OTZL-theta-zwei-laenge.md` ab.

Was trotzdem trägt:
1. **Kreuzidentität [H]** (§2.1): s∘Π = (id ⊗ ℰ)∘χ mit χ(b) = p ⊗ y + q ⊗ x. Der Kreuzwert jedes Produkts ist ein Element von 𝒰.
2. **Satz P wird zur Gleichung [H]** (§2.2): Bei ω_L = 0, K₂ = 0, θ = 2 gilt 𝒰 + 𝔗 = Ξ := S ⊗ N + 𝔗 (Dimension 34) und genau δ + dim(𝒰 ∩ 𝔗) = 1. Dabei ist δ = Σ_c dim U_c − dim 𝒰 der Überlapp der drei Farbhüllen. Bei ω_L ≥ 1 gilt δ + dim(𝒰 ∩ 𝔗) ≤ 1 + ω_L.
3. **Labelisomorphismus [H]** (§2.3): κ∘s induziert einen Isomorphismus V/B → (a₀ ∧ A) ⊗ J\*. Daraus folgt s(V) ∩ S ⊗ N = s(B). Die Labels sind starr: Punkttyp-Ω tragen drei von null verschiedene Labels, Geradentyp-Ω die Labels {0, λ, λ}.
4. **Paketgeometrie und Registertrennung [H], [N]** (§3): Gleiche Paketpunkte erzwingen a₀ = P. Bei verschiedenen Paketpunkten erzwingt Typ (3,1) γ = equal mit binären δ, und dann ist a₀ = (δ₂, δ₁, 1) festgelegt. Von den 1 040 nichtbinären Masken in Dots H4-Register (`chatgpt-14-3-h4/ref/rest.jsonl`) sind 888 mit Typ (3,1) verträglich; 152 sind es nicht (δ neu).
5. **Lemma S mit Schlupf [H]** (§5): In jedem Verfahren der Länge 69 ist für jeden Teilraum U′ ⊆ X mit 3 ≤ dim U′ ≤ 11 der Schnitt R ∩ A² ⊗ U′² **nicht** von den in ihm liegenden Basisprodukten erzeugt.

Was nicht trägt:
- **Verdrehter Punktpreis (§4):** Er verliert pro Punkt bis zu drei Dimensionen. Selbst die verlustfreie Schranke |Ω| ≤ 2 min_c dim D_c träfe nur Masken mit min β_c = 6: 236 der 1 040 nichtbinären Masken, 208 der 888 verträglichen.
- **Lemma S (§5):** Es liefert nur, dass ein Schlupf da sein muss. Es sagt nicht, dass er zu groß ist.
- **Eingeschränkter Rang durch lokale Suche (§6):** Die Suche liegt schon bei den ausgerichteten Typen 1 bis 3 über dem Optimum. Beim verdrehten Analogon (0,1) mit m = 5 findet sie 26 gegen die Untergrenze 25. Für die eigentliche Frage (69 gegen 70 bei m = 14) ist sie viel zu grob.

---

## 1. Rahmen und Bezeichnungen

**[Ü]** Aus FTZ §§1–7 sowie H4 (`erkundung/char2-allgemein/chatgpt-14-3-h4.md`), TZ (`erkundung/moonshots/claude/opus-theta-zwei-allgemein.md`) und KA (`erkundung/moonshots/claude/opus-kartierung-allgemein.md`):
- A = F₂³, X = F₂¹⁴. Ein Produkt ist b = (p, q) ⊗ (x, y) mit den vier Blöcken p⊗x, p⊗y, q⊗x, q⊗y. τ(a ⊗ x′) hat die Blöcke (0, a⊗x′, a⊗x′, 0), und (R1) heißt τ(A ⊗ X) ⊆ R.
- V = Π(R) ≅ R/τ(A ⊗ X) mit dim V = 69 − 42 = 27. Π(b) = (p⊗x, q⊗y, (p+q)⊗(x+y)). D_c sind die Farbprojektionen von V, und es gilt Σ_c dim D_c = 27 + θ.
- H4: 69 = 46 Paarglieder + 6 Paket-Y + 17 Ω. B ⊆ V ist der Raum der reinen Pfade, dim B = β = 23. Es gilt dim D_c = β_c + 2 (H4 §5, Ansatz 2), und V/B ist der Raum der Nullsummen-Labeltupel mit Dimension 2θ.
- Typ (3,1): N = N₀ ⊕ J\* mit N₀ = F₂³ und J\* = ⟨s, t⟩, also h = 5. ℰ: X → A ⊗ N ist injektiv, und U = ℰ(X). Bei K₂ = 0 ist U = ker η eine Hyperebene mit η₁ ≠ 0. In H4 ist s_σ = 3 erzwungen.
- Normalform (FTZ Satz G2, §2.3): Ein Ω hat ℰ(x) = p⊗ν + ñ⊗t und ℰ(y) = q⊗ν + ñ⊗s. Ein Y an P hat ℰ(x) = P⊗ν_x + m⊗t und ℰ(y) = P⊗ν_y + m⊗s.
- Keilpunkt (FTZ Lemma S1): ñ ∈ ⟨a₀⟩, falls a₀ nicht auf ⟨p, q⟩ liegt (Punkttyp); sonst ñ ∈ ⟨p, q⟩ (Geradentyp). Für Y gilt m ∈ ⟨P, a₀⟩. σ: T → a₀ ∧ A ist ein Isomorphismus (Lemma S1.4).
- Satz P (FTZ §6) mit U_c = (id ⊗ ℰ)(D_c), 𝒰 = U₀ + U₁ + U₂ und 𝔗 = A ⊗ a₀ ⊗ J\* (Dimension 6). κ: A ⊗ A ⊗ N → Λ²A ⊗ N ist der Keil, mit Kern S ⊗ N, wobei S der symmetrische Teil von A ⊗ A ist (Dimension 6). ω_L ist die Zahl der Geradentyp-Ω mit Ñ ∉ a₀ ⊗ J\*. Im Typ (3,1) gilt 27 + θ ≥ 28 − ω_L.
- Satz M (FTZ §7): Das Maximalmodell erfüllt alles außer der Länge.

---

## 2. Die fast direkte Lage genau

### 2.1 Kreuzidentität

Setze s(v) := Σ_c (id ⊗ ℰ)(v_c) ∈ A ⊗ A ⊗ N für v = (v₀, v₁, v₂) ∈ V, und χ(b) := p ⊗ y + q ⊗ x ∈ A ⊗ X.

**Satz 2.1 [H].** s∘Π = (id ⊗ ℰ)∘χ. Für ein Ω in Normalform ist

  s(Π b) = p ⊗ ℰ(y) + q ⊗ ℰ(x) = (p⊗q + q⊗p) ⊗ ν + p ⊗ ñ ⊗ s + q ⊗ ñ ⊗ t.

*Herleitung.* p⊗ℰ(x) + q⊗ℰ(y) + (p+q)⊗ℰ(x+y) = p⊗ℰ(y) + q⊗ℰ(x). Die zweite Formel ist die Normalform eingesetzt. ∎

Folgerungen [H]:
- s(V) ⊆ 𝒰.
- Der Kern von s auf V ist {v ∈ V : v₀ + v₁ + v₂ = 0 in A ⊗ X}, weil id ⊗ ℰ injektiv ist.
- Der Kreuzwert ist genau der Ausdruck, den FTZ im Beweis von Satz P als „Normale“ des Ω benutzt.

### 2.2 Satz P als Gleichung

**Satz 2.2 [H].** Typ (3,1), K₂ = 0, θ = 2, ω_L = 0. Dann gilt

  𝒰 + 𝔗 = Ξ := S ⊗ N + 𝔗,  dim Ξ = 34,  δ + dim(𝒰 ∩ 𝔗) = 1,

mit δ := Σ_c dim U_c − dim 𝒰. Bei ω_L ≥ 1 gilt δ + dim(𝒰 ∩ 𝔗) ≤ 1 + ω_L.

*Herleitung.*
- Nach (KP) liegt κ(𝒰) in (a₀ ∧ A) ⊗ J\*, und κ(𝔗) ist dieser ganze Raum. Also ist 𝒰 ⊆ κ⁻¹((a₀ ∧ A) ⊗ J\*) = S ⊗ N + 𝔗 = Ξ.
- dim Ξ = dim(S ⊗ N) + dim 𝔗 − dim(a₀ ⊗ a₀ ⊗ J\*) = 30 + 6 − 2 = 34.
- Der Beweis von Satz P gibt dim(𝒰 + 𝔗) ≥ 4 + 15 + 15 − ω_L = 34 − ω_L. Bei ω_L = 0 folgt 𝒰 + 𝔗 = Ξ.
- dim 𝒰 = dim(𝒰 + 𝔗) − 6 + dim(𝒰 ∩ 𝔗) ≥ 28 − ω_L + dim(𝒰 ∩ 𝔗).
- Bei K₂ = 0 ist id ⊗ ℰ auf D_c injektiv, also Σ_c dim U_c = Σ_c dim D_c = 29 und dim 𝒰 = 29 − δ.
- Zusammen ergibt sich δ + dim(𝒰 ∩ 𝔗) ≤ 1 + ω_L. Bei ω_L = 0 gilt auch „≥“, weil dim(𝒰 + 𝔗) ≤ 34 ist. ∎

FTZ schreibt dim(𝒰 ∩ 𝔗) ≤ 1. Neu ist hier nur die Kopplung: **Entweder überlappen die Farbhüllen in genau einer Dimension, oder 𝒰 trifft 𝔗 in genau einer Dimension, und nicht beides.**

### 2.3 Labels

**Satz 2.3 [H].** Typ (3,1), θ = 2, ℰ nichtbinär (also σ: T → a₀ ∧ A ein Isomorphismus). Dann ist

  κ∘s: V/B → (a₀ ∧ A) ⊗ J\*,  (t₀, t₁) ↦ σ(t₀) ⊗ s + σ(t₁) ⊗ t

wohldefiniert und ein Isomorphismus. Insbesondere gilt s(V) ∩ S ⊗ N = s(B).

*Herleitung.*
- Reine Pfade haben ausgerichtete Komponenten, also gilt κ(s(B)) = 0, und κ∘s faktorisiert über V/B.
- Für eine Komponente ℓ ⊗ ρ ist κ(ℓ ⊗ ℰ(ρ)) = ℓ ∧ Ñ′ = W_c, und nach Lemma S1.2 ist das σ(t_c) in der passenden J\*-Koordinate. Summiert über die Farben, mit t₂ = t₀ + t₁, ergibt das die angegebene Formel.
- Beide Seiten haben Dimension 4 (2θ = 4 und 2 · 2 = 4). Die Abbildung ist injektiv, weil σ injektiv ist.
- Der Kern von κ auf s(V) ist also s(B). ∎

**[H] Starre Labels.** Das Label einer Komponente ist t_c = σ⁻¹(ℓ_c ∧ ñ).
- Ein aktives Ω vom Punkttyp hat ñ = a₀ und die drei Labels (φ(p̄), φ(q̄), φ(p̄ + q̄)) mit φ := σ⁻¹(· ∧ a₀) auf A/⟨a₀⟩. Alle drei sind ≠ 0.
- Ein Ω vom Geradentyp hat eine keilfreie Farbe und zwei Farben mit demselben Label λ, dem Label der Geraden. Seine Labels sind also {0, λ, λ}.

Die Labels sind damit durch die linken Werte bestimmt. Es bleibt keine freie Labelwahl.

---

## 3. Paketgeometrie und Trennung des H4-Registers

**[H]** In Dots Normierung (`chatgpt-14-3-h4/keil.py`, `allowed_keil`) sind die Paketpunkte P = e₁ und Q = e₁ oder e₂. Die Keilvektoren sind s₁ = (0, g₁, δ₁) und s₂ = (0, g₂, δ₂) bei P = Q, sonst s₂ = (g₂, 0, δ₂). Im Typ (3,1) ist ihr Spann der binäre Raum a₀ ∧ A ≅ a₀^⊥ (Lemma S1.2 und S1.4).
- **Gleiche Paketpunkte:** Der Spann liegt in e₁^⊥, also gilt a₀ = P. Das verträgt sich mit allen drei γ-Typen only1, only2, equal, die dort auftreten.
- **Verschiedene Paketpunkte, γ = equal (g₁ = g₂ = 1):** Der Spann ist {(x, y, z) : z = δ₂x + δ₁y}. Er ist genau dann binär zweidimensional, wenn δ₁, δ₂ ∈ {0, 1} im Spann von γ liegen. Dann ist a₀ = (δ₂, δ₁, 1), und a₀ liegt nicht auf der Geraden P₁P₂.
- **δ neu (Werte 2, 3 in Dots Kodierung):** Der Keilspann enthält eine zweite, nichtbinäre Richtung. Das ist mit σ(T) = a₀ ∧ A nicht verträglich, also nicht Typ (3,1).
- Den Fall a₀ ∈ {P₁, P₂} mit only1 oder only2 bei verschiedenen Punkten führt das Register nicht.
- Dots Keilbedingung `ndot(l_c, S[t_c]) = 0` ist die Labelstarre aus §2.3. Sie ist im Register also schon verbraucht und gibt keinen neuen Filter.

**[N]** `register.py` (Ausgabe in `referenz.txt`): 3 148 Zeilen, davon 1 040 nichtbinär.

| Lage | Masken | Typ (3,1) | a₀ |
|---|---:|---|---|
| gleiche Punkte (only1, only2, equal; je 48) | 144 | verträglich | P |
| verschiedene Punkte, equal, δ ∈ {0,1}² | 4 · 186 = 744 | verträglich | (δ₂, δ₁, 1) |
| verschiedene Punkte, equal, δ neu | 152 | nicht verträglich | — |

Die nach min_c β_c aufgeteilten Zahlen braucht §4: min β_c = 6 bei 236 von 1 040 Masken und bei 208 von 888 verträglichen Masken.

Das H5-Register (nonbin-1 und nonbin-2) habe ich nicht so aufgeteilt. Die Normierung in `pencil.py` ist eine andere; ich habe sie nur angelesen.

---

## 4. Ansatz 1: Punktpreis in der verdrehten Normalform

**Idee.** In der binären Kette ist Satz B **[Ü]** (KA §2, Eintrag „Satz B“) ein Injektivitätsschluss: Für jeden Punkt p einer Farbe ist ⊕_q Z_{p,q} → p^⊥ ⊗ M_{c,p} injektiv, also gilt O ≤ 2 min_c Σ_R dim M_{c,R}. Satz 2.2 macht die Hüllen fast direkt. Ich wollte den Schluss auf die verdrehte Normalform übertragen.

**[H] Was geht.** Sei Ω_p die Menge der Ω mit Farbe-0-Punkt p, sei g_b := s(Π b) und e_p := dim M_{0,p} (Rechte der Farbe 0 an p).
- *Bild modulo p:* (π_p ⊗ id)(g_b) = q̄_b ⊗ ℰ(x_b) liegt in (A/⟨p⟩) ⊗ ℰ(M_{0,p}), einem Raum der Dimension 2e_p.
- *Rest:* Liegt Σ c_b g_b im Kern von π_p ⊗ id, so gilt Σ c_b q_b ⊗ ν_b ∈ p ⊗ N₀. Der N₀-Teil von Σ c_b g_b ist dann p⊗p⊗ν′ + p⊗p⊗ν′ = 0 (Charakteristik 2). Der Rest liegt in 𝒰 ∩ (p ⊗ ⟨p, a₀⟩ ⊗ J\*). Davon liegt p ⊗ a₀ ⊗ J\* in 𝔗. Mit Satz 2.2 bleibt r_p ≤ 2 + dim(𝒰 ∩ 𝔗) ≤ 3 für p ≠ a₀ und r_p ≤ 1 für p = a₀.
- *Pfadkern:* Eine Relation Σ c_b g_b = 0 zerfällt nach Koordinaten. Fasst man nach q zusammen (ñ_q := Σ_{q_b = q} c_b ñ_b), so heißt sie: Der ν-Teil verschwindet, Σ_q ñ_q = 0 und Σ_q q ⊗ ñ_q = 0. Dabei muss ñ_q ⊗ J\* ⊆ U gelten. Das ist der Pfadkern F_p.
- Zusammen gilt |Ω_p| ≤ 2e_p + r_p + dim F_p.

**Scheitern [H].**
1. Summiert man über p, so steht 2 Σ_p e_p + Σ_p r_p + Σ_p dim F_p gegen |Ω| = 17. Wegen D₀ ⊆ ⊕_p p ⊗ M_{0,p} ist Σ_p e_p ≥ dim D₀ = β₀ + 2 ≥ 8. Schon der erste Term ist ≥ 16. Die Twist-Reste r_p (bis zu drei je Punkt) zerstören jeden Spielraum.
2. Selbst die verlustfreie Form |Ω| ≤ 2 min_c dim D_c = 2(min β_c + 2), die im binären Fall gilt, ergäbe nur bei min β_c = 6 den Widerspruch 16 < 17. Bei β = (7,7,9) oder (7,8,8) ergibt sie 18 ≥ 17. Nach §3 träfe das 208 der 888 verträglichen Masken; die übrigen 680 haben min β_c = 7.
3. Grund: Im binären Fall bestimmt die Rechte einer Farbe den Kreuzwert. Hier nicht: Beim Geradentyp ist ñ ∈ ⟨p, q⟩ frei (ein ν_t-Bit), und der Rest des Kreuzwerts liegt in p ⊗ A ⊗ J\*, außerhalb jeder Farbhülle.

**Bewertung.** Ein Punktpreis kann bei θ = 2 und |Ω| = 17 höchstens die Masken mit min β_c = 6 treffen. Für (7,7,9) und (7,8,8) braucht man einen anderen Eingang.

---

## 5. Ansatz 2: Lemma S mit Schlupf

**[Ü]** Lemma S (KA R4, nach `a10-a12/fable-beweisarchitektur.md` §3): Für U′ ⊆ X mit dim U′ = j gilt dim(V ∩ (A ⊗ U′)³) ≤ r − 3j − R₂(⟨3,2,14 − j⟩). **[H]** Wegen τ(A ⊗ U′) ⊆ R ∩ A² ⊗ U′² ist das gleichbedeutend mit dim(R ∩ A² ⊗ U′²) ≤ 69 − R₂(14 − j). **[Ü]** Die Induktionsannahme (IH₁₄) setzt R₂(j) = 5j für 3 ≤ j ≤ 13 (obere Schranke nach Hopcroft–Kerr). Damit gilt R₂(j) + R₂(14 − j) = 70 für 3 ≤ j ≤ 11. Satz 5.1 hängt an dieser Annahme.

**Satz 5.1 [H].** Sei 𝔅′ die Menge der Basisprodukte in A² ⊗ U′², und k(U′) := dim(R ∩ A² ⊗ U′²) − |𝔅′|. In jedem Verfahren der Länge 69 gilt für jedes U′ mit 3 ≤ dim U′ ≤ 11:

  k(U′) ≥ 1  und  |𝔅′| ≤ 5j − 2.

*Herleitung.* τ(A ⊗ U′) liegt in R ∩ A² ⊗ U′². Wäre k = 0, so spannten die |𝔅′| Produkte einen Raum, der τ(A ⊗ U′) enthält, und es wäre |𝔅′| ≥ R₂(j) = 5j. Zugleich gilt |𝔅′| + k ≤ 69 − 5(14 − j) = 5j − 1. ∎

**Anwendung.** Das gilt insbesondere für U′ = X_σ (j = 5) und U′ = C = X ∩ A ⊗ N₀ (j = 9). Bei η₀ = 0 ist X = C ⊕ X_σ, und beide Schnitte haben Schlupf.

**Scheitern [H].** Satz 5.1 ist kein Widerspruch. Er sagt nur, dass ein 69-Verfahren in jeder Teilraumrichtung „verschränkt“ sein muss. Um daraus etwas zu machen, bräuchte man eine Aussage der Form „R ∩ A² ⊗ U′² wird von Produkten erzeugt“ für ein passendes U′, oder eine Schranke für k(U′) nach oben. Beides sehe ich nicht. Die Schwierigkeit ist die alte: Zwei Produkte mit gemeinsamem linkem Faktor können in Summe ein Element von A² ⊗ U′² ergeben, ohne einzeln darin zu liegen. Hier hilft auch die Normalform nicht, weil der Twist-Teil m ⊗ t, m ⊗ s mit m ∈ ⟨P, a₀⟩ gerade solche Summen erlaubt.

---

## 6. Ansatz 3: eingeschränkter Rang, gerechnet

**Frage (FTZ §7.4.3).** Gibt es zu U_η 69 normalförmige Produkte, deren Spann τ(A ⊗ U_η) enthält? Ich definiere den eingeschränkten Rang

  ρ(n₀, n₁; η, a₀) := min { dim R : R = Σ_L L ⊗ R_L ⊇ τ(A ⊗ U_η), R_L ⊆ W_L }.

Dabei läuft L über die 63 linken Lagen (42 Ω-Lagen (p, q) und je drei Y-Lagen (P,P), (P,0), (0,P)). W_L ist der Raum der normalförmigen rechten Paare mit x, y ∈ U_η, verfeinert durch a₀ nach Lemma S1.3. **[H]** Für feste Lage ist das Produkt linear in (x, y). Daher ist L ⊗ R_L von Produkten erzeugt, und dim R ist die Länge eines Verfahrens.

**[H] Direkte Summe.** Bei η₀ = 0 zerfällt U_η = A ⊗ N₀ ⊕ ker(η₁). Also gilt ρ(3,1; η) ≤ ρ(3,0) + ρ(0,1; η₁) ≤ 45 + ρ(0,1; η₁). Ist ρ(0,1; η₁) = 25 = R₂(5), so hat das eingeschränkte Modell ein Verfahren der Länge 70. Die Frage 69 gegen 70 entscheidet sich also an einer einzigen Einheit.

**Programm [N].** `modell.py` baut die Familien W_L; `suche.py` sucht lokal. Ein Zug ersetzt R_L durch eine Hyperebene, die den Kern von R_L → Umgebung/(R_rest + T) enthält. Dann fällt dim R, und T bleibt in R. Sonst wird eine in R redundante Richtung entfernt. Zwischen den Zügen kommen zufällige Störungen hinzu.

Kontrolle der Maximalmodelle (alle mit T ⊆ R_max):

| Typ | η | a₀ | m | dim R_max |
|---|---|---|---:|---:|
| (1,0) | – | – | 3 | 27 |
| (2,0) | – | – | 6 | 54 |
| (3,0) | – | – | 9 | 81 |
| (0,1) | 7 | – | 5 | 48 |
| (0,1) | 1 | 1 | 5 | 46 |
| (3,1) | – | – | 15 | 141 (= FTZ Satz M, 24h + 3(n₀ + 4n₁)) |

Suchläufe (beste gefundene Länge, jeweils mit T ⊆ R am Ende):

| Typ | m | Lauf | gefunden | Optimum oder Untergrenze |
|---|---:|---|---:|---:|
| (1,0) | 3 | 2 000 Runden, Startwerte 1–3 | 15 | 15 = R₂(3) |
| (2,0) | 6 | 3 000 Runden | 31 | 30 (direkte Summe) |
| (3,0) | 9 | 10 000 Runden | 48 | 45 (direkte Summe) |
| (0,1), η = 1, a₀ = 1 | 5 | 40 000 Runden, Startwerte 11–13 | 26, 27, 26 | ≥ 25 = R₂(5) |
| (0,1), η = 10, a₀ = 1 | 5 | 40 000 Runden, Startwerte 21–22 | 28, 27 | ≥ 25 |
| (0,1), η = 1, frei | 5 | 3 000 Runden | 33 | ≥ 25 |

**[N]** In `run.sh` sind davon nur die Zeilen (1,0) mit 300 Runden und Startwert 1 (15) sowie (0,1), η = 1, a₀ = 1 mit 6 000 Runden und Startwert 11 (26) fest nachgerechnet. Die übrigen Zeilen stammen aus Einzelläufen mit `probe.py` und sind nicht in der Referenz.

Ein Fallstrick: Bei (0,1), η = 1, a₀ = 2 liegt a₀ ⊗ J\* in U. Dann enthält schon das verfeinerte Maximalmodell T nicht, und das Ergebnis 26 ist ungültig. Jede Suche muss die Überdeckung am Start prüfen. `lauf.py` tut das.

**Scheitern [H].** Die Suche liegt schon bei den ausgerichteten Typen mit bekanntem Optimum 1 bis 3 darüber. Bei m = 14 müsste sie 69 gegen 70 auflösen, also eine einzelne Einheit bei dreimal größerem Raum. Eine Heuristik kann das nicht, und eine vollständige Suche ist bei 63 Familien mit Räumen bis Dimension 10 nicht machbar. Dass das freie Modell bei (0,1) schlechter abschneidet als das verfeinerte (33 gegen 26), obwohl es mehr Produkte erlaubt, zeigt die Schwäche der Suche zusätzlich. **[V]** Ich vermute ρ(0,1; η₁, a₀) = 25 für die η₁ mit selbstverträglichem Modell. Dann wäre das Modell bei η₀ = 0 genau bei 70. Gezeigt ist das nicht.

---

## 7. Hängestelle und Wiedereinstieg

**[H] Hängestelle.** Alle drei Wege brauchen eine **Untergrenze für einen Teilraum von R, der nicht von Produkten erzeugt ist**:
- Der Punktpreis braucht sie für den Kreuzwertraum s(V) ⊆ 𝒰. Dessen Teil in p ⊗ A ⊗ J\* ist nicht farbweise bestimmt.
- Lemma S braucht sie für R ∩ A² ⊗ U′², das nach Satz 5.1 gerade nicht von Produkten erzeugt ist.
- Der eingeschränkte Rang braucht sie als exakte Untergrenze ρ ≥ 70, und dafür gibt es kein Werkzeug außer vollständiger Suche.

Die Länge geht in Satz P und Satz 2.2 ein, aber nur als Bilanz von Dimensionen. Diese Bilanz lässt genau eine Einheit frei (δ + dim(𝒰 ∩ 𝔗) = 1), und keiner der drei Wege kann diese Einheit einer bestimmten Stelle zuordnen.

**[V] Wiedereinstiege.**
1. **Fallunterscheidung nach Satz 2.2.** Entweder δ = 1 und 𝒰 ∩ 𝔗 = 0, oder δ = 0 und dim(𝒰 ∩ 𝔗) = 1. Im zweiten Fall sind die drei Farbhüllen direkt. Dann gilt der binäre Injektivitätsschluss von Satz B **farbweise**, und es bleibt nur der Twist-Rest r_p. Ein Punktpreis mit „direkten Hüllen und einer Twist-Dimension“ ist ein sauberes, endliches Teilproblem.
2. **Nur min β_c = 6.** Die 208 verträglichen Masken mit min β_c = 6 sind das einzige Gebiet, in dem ein Punktpreis überhaupt greifen kann (§4). Ein Test, ob dort |Ω| ≤ 2 min_c dim D_c + Σ r_p mit den Registerdaten verträglich ist, wäre klein.
3. **Gekoppelter eingeschränkter Rang.** Bei m = 5 sind die Familien klein (Räume bis Dimension 4). Eine vollständige Bestimmung von ρ(0,1; η₁, a₀) wäre vielleicht machbar; sie zeigte aber nur, ob das Modell bei η₀ = 0 genau 70 erreicht. Die eigentliche Frage ist gekoppelt: Können Ω, deren rechte Paare C und X_σ mischen, gegenüber der direkten Summe eine Einheit sparen? Das ist ein Problem in A ⊗ F₂⁵ mit festen Lagen und kleiner als ⟨3,2,14⟩ selbst.
4. **Fables Weg (b),** die vollständige Aufzählung der Teilräume der Kodimension ≥ 2 bis auf Symmetrie, habe ich nicht angefasst. Er betrifft K₂ ≠ 0, nicht den Fall hier.

**Nicht bearbeitet:** die übrigen Typen, θ = 3, Erzeuger vom Grad ≥ 2, das H5-Register, der binäre Teil (geht an Dot).

---

## 8. Nachrechnung

**[N]** Ordner `opus-theta-zwei-laenge/`, nur Python-Standardbibliothek, englischer Code:
- `f2.py`: lineare Algebra über F₂ mit ganzen Zahlen als Bitvektoren.
- `modell.py`: die normalförmigen Familien (Ω, Y) mit Keilpunkt-Verfeinerung und Einschränkung auf ker η; `falsch=True` ist die absichtlich verfälschte Fassung.
- `suche.py`: die lokale Suche aus §6.
- `lauf.py`: Kalibrierung der Maximalmodelle, zwei Suchläufe mit festem Startwert, Gegenprobe.
- `register.py`: die Trennung des H4-Registers aus §3; liest `erkundung/char2-allgemein/chatgpt-14-3-h4/ref/rest.jsonl`.
- `probe.py`: Einzelläufe mit Kommandozeilenparametern (nicht Teil von `run.sh`).
- `run.sh` (POSIX): leert PIP_TARGET, PIP_PREFIX, PIP_USER, PYTHONPATH und PYTHONHOME, ruft `python3 -I -B` auf, vergleicht die Ausgabe zeichengleich mit `referenz.txt` und endet bei Erfolg mit Code 0. Es installiert nichts. Laufzeit hier etwa 11 Sekunden auf einem Kern.
- **Gegenprobe:** Mit `falsch=True` wird τ(a ⊗ w) durch den einzelnen Block (0, a⊗w, 0, 0) ersetzt. Dann enthält schon R_max das Ziel nicht. `run.sh` verlangt, dass `lauf.py gegenprobe` mit einem Fehler endet, und bricht ab, wenn die Verfälschung unbemerkt bliebe.

Die Herleitungen der §§2, 4, 5 sind nicht durch Programme gestützt.

---

## 9. Offenlegung und Verbrauch

- **Gelesen:** `CLAUDE.md`, `PROTOKOLL.md` (Kopf und §5), der Auftrag, `versuche/V-FTZ-theta-zwei-laenge.md`, `erkundung/moonshots/claude/fable-theta-zwei.md` (ganz) mit Teilen von `modell.py` und `referenz.txt` im Ordner, `opus-theta-zwei-allgemein.md`, `erkundung/char2-allgemein/chatgpt-14-3-h4.md` mit `keil.py`, `README.md` und `ref/rest.jsonl`, `opus-14-3-normalen.md` §§1–8, `chatgpt-14-3-acht.md` §§1–5, Teile von `opus-kartierung-allgemein.md`, Teile von `chatgpt-14-3-h5.md` mit `README.md` und dem Anfang von `pencil.py`. `STATUS.md` und `LOG.md` habe ich nicht gelesen.
- **Projektgedächtnis:** Mir wurde nichts eingeblendet.
- **Code:** Alles selbst geschrieben, nur Standardbibliothek. Kein fremder Code übernommen.
- **Verbrauch:** eine Sitzung, keine Subagenten, keine Fremdmodelle. Rechenzeit insgesamt unter einer Stunde, Einzelblöcke unter 30 Minuten; die längsten Suchläufe dauerten je etwa 70 Sekunden.
