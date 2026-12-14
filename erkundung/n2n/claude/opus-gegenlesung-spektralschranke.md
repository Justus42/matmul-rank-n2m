Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Spektralschranke für ⟨n,2,m⟩ über festen endlichen Körpern

**Gegenstand.** Die Aussage

R_{F_q}(⟨n,2,m⟩) ≥ ⌈(n+2+ε_{n,q})·m⌉ für m ≥ n ≥ 4, mit ε_{n,q} = (n−3)/((n−1)q³) für n ≥ 5 und ε_{4,q} = 2/(18q³+19),

aus `erkundung/n2n/chatgpt-spektralschranke-reichweite.md` (im Folgenden „Reichweite“), gestützt auf §§1, 3, 4 von `erkundung/n2n/chatgpt-n6-steigung-kernstabilitaet.md` („Vorarbeit“) und auf Jason Yang, arXiv:2609.14393v3 („Yang“).

**Kurzantwort.** Alle vier Punkte tragen. Ich habe keine Lücke gefunden, die eine Reparatur verlangt. Es gibt einige Präzisierungen (§6). Die stärkste davon: Die Maximalrangwahl von x₁ trägt den n=4-Fall wirklich. Ohne sie bricht (10) im Spielzeugmodell nachweislich (§5, Skript D, Kontrolllauf). Die Reichweite trifft diese Wahl aber ausdrücklich. Diese Gegenlesung ist keine Prüfung nach Abschnitt 5 des Protokolls und setzt keinen Status.

| Punkt | Gegenstand | Ergebnis |
|---|---|---|
| 1 | Spektralkettenlemma (12), Zählung q³+1, ursprüngliche Koeffizienten | trägt |
| 2 | generischer Minorenübergang ρ ≥ k_pair; simultane Wahl x₀, x₁ mit festem Paar (n=4) | trägt |
| 3 | n=4: κ ≤ 2δ, (9)–(10), Spektralkette auf D, Elimination | trägt |
| 4 | n ≥ 5: Bilanz (5), Nichtnegativität | trägt |

## 0. Lesestand und Offenlegung

- `CLAUDE.md` auf `main` @ `513cecd2f71d953ef165190b31ed83064e0a4144`.
- Vorarbeit: `erkundung/n2n/chatgpt-n6-steigung-kernstabilitaet.md` auf `main` @ `513cecd2`, gelesen §0, §1 (mit 1.1–1.3), §3, §4.
- Reichweite: Die Datei liegt **nicht** auf `main`. Ich habe sie vom Zweig `begleitchat-spektralschranke-ablage` @ `6682cbf3770c3ffbad7d9236e66d6455ffb788e2` gelesen, vollständig.
- Yang: arXiv:2609.14393v3 (12.10.2026), HTML- und PDF-Fassung, abgerufen am 14.12.2026. Die HTML-Umwandlung schneidet Formeln nach „<“ ab. Für Lemmata 10–15 und §4 habe ich deshalb den PDF-Text benutzt. Gelesen: §§1–4, insbesondere Satz 2, Lemmata 6, 8, 9, 10, 11, 13, 14, 15 und Gl. (1)–(2).
- **Eingeblendet, nicht benutzt (Regel 12):** Die Reichweite nennt in §1.2 einen Eintrag aus `STATUS.md` (B-043) samt dessen Status und einen Lean-Satz. Die Auflistung von `erkundung/n2n/` hat mir Dateinamen von Lesenotizen gezeigt, darunter eine zur Reichweite und eine zu einer früheren Opus-Gegenlesung. Ich habe keine davon geöffnet. Nichts davon geht in die Punkte 1–4 ein.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit der Skripte insgesamt unter fünf Minuten.

## 1. Abgleich der Normalform mit Yang

Die Reichweite übernimmt die Vorarbeit. K = F_q, F = K(z), X = F^n, Y = F^m, p = (1,z), v = (−z,1)ᵀ, a(x)_t = α_t(xp), B(y)_t = β_t(v yᵀ), Ψ(x,y) = a(x) ⊙ B(y). Mit S = (x₀,…,x_{n−1}) und T = [[1,−z],[0,1]] geht Yangs Basiswechsel e_{i,0} ↦ S e_{i,0} T⁻¹ = x_i p und (0; yᵀ) ↦ T(0; yᵀ) = v yᵀ. Yangs f_i(u) = D(e_{i,0})ℬ(u) auf U ist also genau Ψ(x_i, y). Die transformierte Zerlegung ist eine Zerlegung über F derselben Länge r, und Yangs Lemmata 10, 11, 13, 14 gelten für sie. Yangs Lemma 9 (algebraisch abgeschlossen) wird nirgends gebraucht. An seine Stelle tritt das Spektralkettenlemma.

Die starke Normalisierung mit dem **festen** p = (1,z) (statt Yangs generischem p) habe ich nachvollzogen. Für jeden Träger S eines β-Bildes eines nichtnull B ∈ F^{2×m} ist ein n×n-Minor von (α_t(x q))_{t∈S} ein homogenes Polynom vom Grad n in q = (q₁,q₂). Seine Koeffizienten liegen in K, weil die α_t über K definiert sind. Es ist nicht null, weil es an einem q₀ mit q₀B ≠ 0 nicht verschwindet. Ein nichtnull homogenes Polynom Σ c_j q₁^{n−j} q₂^j über K bleibt bei (1,z) nichtnull, nämlich Σ c_j z^j ≠ 0. Es gibt nur endlich viele Träger. Also gilt Ψ(x,y) ≠ 0 für x, y ≠ 0, sogar Yangs volles Lemma 6 für alle B. Diese Eigenschaft hängt nicht von der Wahl der x_i ab. Die Vollträgerbedingung a(x₀)_t ≠ 0 ist erfüllbar, weil jede a_t eine nichtnull Linearform ist: Wäre α_t(e_i p) = α_t(E_{i0}) + z α_t(E_{i1}) = 0 für alle i, dann wäre α_t = 0. Das schließt die Minimalität aus.

## 2. Punkt 1: Spektralkettenlemma (12) und Zählung q³+1

**Lemma (12).** Der Beweis stimmt.

- V₁ = V ∩ T⁻¹V ist der Kern von V → (V+TV)/V, v ↦ Tv mod V. Diese Abbildung ist surjektiv, also ist codim_V V₁ = k exakt.
- V_j ist das Urbild von V₁ unter V_{j−1} → V, v ↦ T^{j−1}v. Die Kodimension wächst je Schritt also höchstens um k.
- Ist dim V > (s−1)k, so gibt es w ≠ 0 mit w, …, T^{s₀−1}w ∈ V (s₀ ≤ s ist die tatsächliche Zahl verschiedener Diagonalwerte). Das Minimalpolynom ∏(X−λ_i) hat Grad s₀, also ist Z = ⟨w,…,T^{s₀−1}w⟩ ⊆ V invariant und nicht null.
- Das Minimalpolynom von T|_Z teilt ∏(X−λ_i) und hat deshalb eine Nullstelle λ ∈ F mit ker(T|_Z − λ) ≠ 0. Das gibt einen Eigenvektor in V, Widerspruch.

Das Lemma braucht weder Invertierbarkeit noch eine Annahme über die Charakteristik. Die Fälle k = 0 und s = 1 sind enthalten. **Das Lemma ist scharf:** Summen von c Krylov-Ketten w, Tw, …, T^{s−2}w (w mit Anteilen in allen s Eigenräumen) haben dim V = (s−1)c und k = c und enthalten keinen Eigenvektor. Skript B testet über GF(2), GF(3), GF(5) und GF(101) zusammen 4232 zulässige Fälle. Es findet keine Verletzung, und das Höchstverhältnis dim V/((s−1)k) ist genau 1.

**Anwendung (4).** τ schließt je t ∈ S höchstens einen Wert aus, und F ist unendlich. V = Ψ(u_*,U')|_S ist injektiv in U', weil Ψ(u_*,·) injektiv ist und auf S getragen wird. TV = Ψ(u₁,U')|_S. Ein Eigenvektor Tv = λv gäbe Ψ(u₁ − λu_*, y) = 0 mit y ≠ 0 und u₁ − λu_* = −λu₀ + (1−λτ)u₁ ≠ 0, im Widerspruch zu §1. Wegen der Bilinearität ist Ψ(u_*,U') + Ψ(u₁,U') = Ψ(u₀,U') + Ψ(u₁,U'). (4) gilt also für **jeden** Unterraum U' ⊆ Y. Das braucht Punkt 3.

**Zählung.** Für u ∈ Kⁿ ist a(u)_t = α_t(u e₀ᵀ) + z·α_t(u e₁ᵀ) ∈ K[z] vom Grad ≤ 1. Die Eigenwerte λ_t = a(u₁)_t / a(u_*)_t gehen aus dem Punkt [a(u₀)_t : a(u₁)_t] ∈ P¹(F) durch eine injektive Möbiustransformation hervor. Es gibt also höchstens so viele verschiedene Eigenwerte wie Klassen von Paaren (P₀,P₁) ≠ (0,0) linearer Polynome über F_q unter P₀P₁' = P₁P₀'. Die Reichweite gibt dafür (q+1) + q(q²−1) = q³+1 an. Ich habe das auf zwei Wegen nachgerechnet:
- Von Hand: Proportionale Paare ergeben einen Punkt von P¹(F_q). Unabhängige Paare sind teilerfremd (zwei unabhängige Polynome vom Grad ≤ 1 haben keine gemeinsame Nullstelle), und ein Skalierungsfaktor aus F muss in F_q^* liegen. Das gibt |GL₂(F_q)|/(q−1) Klassen. Gegenprobe: |P³(F_q)| − |P¹×P¹| + (q+1) = q³ + q² + q + 1 − (q+1)² + (q+1) = q³+1.
- Mit Skript A, das ohne diese Herleitung zählt, durch Äquivalenzklassen per Kreuzprodukttest über F₂, F₃, F₄ (echte Arithmetik in GF(4)), F₅ und F₇: genau 9, 28, 65, 126 und 344 Klassen, also q³+1.

Damit ist s − 1 ≤ q³.

**Teilfrage: ursprüngliche Koeffizienten und Yangs Normalform.** Ja, die Standardbasisvektoren beziehen sich auf die ursprünglichen Koeffizienten. Das bleibt nach der Normalform gültig. Gründe:
1. Ψ ist als Bilinearform auf X × Y über die **ursprünglichen** α_t, β_t erklärt. Yangs Normalform wählt nur eine Basis x₀,…,x_{n−1} von X (und die festen Vektoren p, v). Ψ selbst ändert sie nicht: f_i = Ψ(x_i,·). Ψ(u₀,·) und Ψ(u₁,·) sind deshalb von der Basiswahl unabhängig, und die Gradschranke ≤ 1 in z gilt für sie.
2. In die Eigenwerte von T gehen nur die linken Auswertungen a(u₀), a(u₁) ein. Die rechte Transformation (v = (−z,1)ᵀ) beeinflusst die Zählung nicht.
3. Was **nicht** gilt: Die Zählung ist nicht auf Paare (x_i, x_j) der Normalform anwendbar. Die x_i sind generisch über F gewählt, und a(x_i) sind dann rationale Funktionen höheren Grades. Die Verbindung zwischen festem Paar und Normalform muss eigens hergestellt werden: für n ≥ 5 durch den Minorenübergang (Punkt 2a), für n = 4 durch x₂ = u₀, x₃ = u₁ (Punkt 2b). Beide Berichte tun das. Die Vorarbeit sagt es in §3.3 ausdrücklich („Der generische Minorenübergang ist notwendig“).
4. Statt Standardbasisvektoren genügt jedes über K linear unabhängige Paar aus Kⁿ. Die Standardbasis ist nur eine bequeme Wahl.

**Ergebnis Punkt 1: trägt.**

## 3. Punkt 2: Minorenübergang und simultane Wahl

**(a) ρ ≥ k_pair (n ≥ 5, auch allgemein).**
- Die Matrix [Ψ(x,Y) | Ψ(u₁,Y)] (Größe r × 2m) hat im linken Block Einträge a(x)_t B(e_j)_t, die linear in x sind. Bei x = u₀ hat sie den Rang m + k_pair. Ein (m+k_pair)-Minor ist also ein nichtnull Polynom in x über F.
- Sein Produkt mit ∏_t a_t(x) ist nicht null. Weil F unendlich ist, gibt es ein x₀ mit vollem Träger, an dem das Produkt nicht verschwindet. Dann gilt dim(J + Ψ(u₁,Y)) ≥ m + k_pair, also rk(Ψ(u₁,·) mod J) ≥ k_pair.
- Für u₁ = c₀x₀ + Σc_i x_i ist Ψ(u₁,·) mod J = Σ_{i≥1} c_i F_i, eine Linearkombination der F_i. Also ρ ≥ k_pair.
- ρ ist das Maximum über alle x und hängt nur von x₀ ab, nicht von der Ergänzung x₁, …. Die anschließende Wahl von x₁ mit rk F₁ = ρ ändert deshalb nichts.
- Lemma 10 braucht nur den vollen Träger von x₀, die starke Normalisierung gilt unabhängig von x₀ (§1). Die Genericitätsbedingung verträgt sich also mit allem, was die Kette benutzt.
- Mit (4) für U' = Y folgt m ≤ q³·k_pair und damit ρ ≥ m/q³.

**(b) Simultane Wahl für n = 4 (Reichweite §2.3).**
- x₀: voller Träger und x₀ ∉ span(u₀,u₁). Das sind zwei offene Bedingungen, ∏a_t(x) ≠ 0 und eine Koordinate außerhalb der beiden Indizes von u₀, u₁ ist ≠ 0. Ihr Produkt ist ein nichtnull Polynom.
- x₁: Quotientenrang ρ (ein ρ-Minor ≠ 0, nichtnull Polynom, weil ρ als Maximum angenommen wird) und x₁ ∉ span(x₀,u₀,u₁) (eine nichtnull Linearform). Auch hier ist das Produkt nicht null.
- Damit ist (x₀, x₁, u₀, u₁) eine Basis mit vollem Träger in x₀ und rk F₁ = ρ ≥ rk F₂, rk F₃. Dabei ist F₂ = Ψ(u₀,·) mod J und F₃ = Ψ(u₁,·) mod J.
- Die Zählung aus Punkt 1 gilt für das Paar (x₂,x₃) = (u₀,u₁) unverändert.

Warum das feste Paar **selbst** Basisvektor sein muss (bzw. in span(x₀,x₂,x₃) liegen muss): Hätte u₀ einen x₁-Anteil, u₀ = x₂ + c x₁, dann wäre F₁(E_{u₀}y) = F₁(E₂y) + c·F₁(E₁y). Der zweite Summand liegt nur in I₁, und die Inklusion in I₁ ∩ (I₂+I₃) ginge verloren. Ein x₀-Anteil stört dagegen nicht: Für y ∈ D ist F₁(y) = 0. Die Wahl der Reichweite (x₂ = u₀, x₃ = u₁) ist also richtig und hinreichend. Die schwächere Bedingung u₀, u₁ ∈ span(x₀,x₂,x₃) würde ebenfalls genügen.

**Tragend ist die Maximalrangwahl von x₁:** Sie liefert rk F₂, rk F₃ ≤ ρ und damit t ≥ 0 und dim I₁∩(I₂+I₃) ≤ t. Im Kontrolllauf von Skript D wird x₁ nicht maximal gewählt. Dort scheitert in 9 von 22 Instanzen „Überlappung ≤ t“, in 3 davon auch (10) und in 2 sogar (11). Die Reichweite wählt x₁ ausdrücklich maximal. Das ist also keine Lücke, aber eine Stelle, an der eine Formalisierung nicht abkürzen darf.

**Ergebnis Punkt 2: trägt.**

## 4. Punkt 3: der Fall n = 4

**Grundlage (7).**
- (1) ist Yangs Gl. (1). Sie folgt aus Lemma 10 ohne Gleichheitsannahme: (n−1)e ≥ h − l mit e = r − (n+2)m und dim Q = dim(ker W/J) = m + e.
- (2): Für das Sternbild H(Γ) = {(Σ_{j≥2}F_j u_j, −F₁u₂, …, −F₁u_{n−1})} gilt exakt dim H(Γ) = (n−2)·rk F₁ + δ. Die Projektion auf die letzten n−2 Komponenten hat das Bild I^{n−2}. Ihr Kern im Sternbild ist {(Σ F_j u_j, 0, …) : u_j ∈ N}.
- π: Komponenten 2, …, n−1 modulo I tötet H(Γ). Deshalb gilt dim im H ≥ dim H(Γ) + rk(π∘H). π∘H hängt nur vom unteren (n−2)×(n−2)-Block ab. Es ist die alternierende Augmentation von L̄ mit rk L̄ = l − rk F₁, und Lemma 11 (d = n−2) gibt rk(π∘H) ≥ (n−3)(l−ρ)/2.
- Zusammen: h − l ≥ (n−3)ρ + δ + (n−5)(l−ρ)/2. Diese Ungleichung gilt mit ρ := rk F₁ in **jeder** Basis. Die Maximalität braucht erst t ≥ 0.
- Yangs eigene Fassung von Lemma 13 ist in der Notation unsauber: 𝑊 wird doppelt belegt, und „H(c) := [H(c+Γ)_i]“ ist als Quotient zu lesen. Die Projektionsfassung oben ist die korrekte Lesart. Sie liefert sogar den zusätzlichen Term δ.
- Lemma 11 in Charakteristik 2: Die Abbildung μ: (V^{∧d})² → (V^d)^{d−1} ist bijektiv. Skript C bestätigt das über GF(2) und GF(3) für d = 2…6. Die Sternformel und (2) bestehen 400 Zufallsfälle über GF(2), GF(3) und GF(5) mit n = 4…7 ohne Verletzung, dim H(Γ) dabei jeweils exakt.
- Für n = 4: h − l ≥ ρ + δ − (l−ρ)/2 = t/2 + δ mit t = 3ρ − l. Mit 3e ≥ h − l folgt t + 2δ ≤ 6e. **(7) stimmt.** Das Vorzeichen von e wird nicht benutzt.

**κ ≤ 2δ (8).** κ = codim_N D ist der Rang von N → Q², y ↦ (F₂y, F₃y). Das Bild liegt in F₂(N) × F₃(N), also κ ≤ dim F₂(N) + dim F₃(N) ≤ 2δ. Ferner ist d = dim N − κ = m − ρ − κ und t + κ ≤ t + 2δ ≤ 6e. **Stimmt.**

**(9).**
- D ist der gemeinsame Kern, also Ψ(x_i,y) ∈ J für y ∈ D. Weil Ψ(x₀,·) injektiv ist, ist E_i: D → Y wohldefiniert und linear.
- Aus a(x₀) ⊙ B(E_i y) = a(x_i) ⊙ B(y) und dem vollen Träger von a(x₀) folgt B(E_i y) = (a(x_i)/a(x₀)) ⊙ B(y).
- Damit ist Ψ(x_j, E_i y) = (a(x_i)a(x_j)/a(x₀)) ⊙ B(y) symmetrisch in i, j. Modulo J folgt F_j(E_i y) = F_i(E_j y). Dass E_i y nicht in D liegen muss, stört nicht, denn F_j ist auf ganz Y erklärt. **Stimmt.**

**Inklusion und (10).**
- F₁(E₂y) = F₂(E₁y) ∈ I₂ und F₁(E₃y) = F₃(E₁y) ∈ I₃. Also F₁(E₂D + E₃D) ⊆ (I₁∩I₂) + (I₁∩I₃) ⊆ I₁ ∩ (I₂+I₃).
- dim I₁∩(I₂+I₃) = ρ + dim(I₂+I₃) − l ≤ 3ρ − l = t. Das braucht rk F₂, rk F₃ ≤ ρ, also die Maximalität.
- Das Urbild unter F₁ hat Dimension ≤ (m−ρ) + t.
- E₂ und E₃ sind injektiv, weil E_i y = 0 die Gleichung Ψ(x_i,y) = 0 erzwingt. Also dim(E₂D + E₃D) − d ≤ m − ρ + t − d = t + κ.
- Mit x₂ = u₀, x₃ = u₁ gilt Ψ(u₀,D) + Ψ(u₁,D) = Ψ(x₀, E₂D + E₃D), und diese Summe hat wegen der Injektivität von Ψ(x₀,·) dieselbe Dimension. **(10) stimmt.**

**Spektralkette auf D (11).** (4) gilt für jedes U' (Punkt 1), also auch für U' = D. Die Eigenwertzahl s ≤ q³+1 hängt nur vom Paar ab, nicht von U'. Ein Eigenvektor in Ψ(u_*,D)|_S widerspräche der starken Normalisierung wie in Punkt 1. Also d ≤ q³(t+κ). Für D = 0 ist das trivial, für t + κ = 0 folgt d = 0. **Stimmt.**

**Elimination.**
- Aus l = 3ρ − t ≤ m + e und ρ = m − d − κ folgt 2m ≤ e + t + 3d + 3κ.
- Mit (11) und t + 3κ ≤ 3(t+κ) folgt 2m ≤ e + 3(q³+1)(t+κ).
- Mit (8) folgt 2m ≤ (18q³+19)e, also r ≥ 6m + 2m/(18q³+19). Wegen der Ganzzahligkeit gilt die Aufrundung.
- Skript E bestätigt die Kette exakt: Das Maximum von m/e unter den benutzten Ungleichungen (t, κ, d ≥ 0, t + κ ≤ 6e, d ≤ q³(t+κ), 2m ≤ e + t + 3d + 3κ) ist genau (18q³+19)/2 für q = 2, 3, 4, 5. Es wird bei t = 0, κ = 6e angenommen, also bei δ = 3e und κ = 2δ.
- Die Konstante ist damit für diese Ungleichungen exakt, es gibt keinen Rechenfehler und keinen verschenkten Faktor. Eine Verbesserung bräuchte bessere Struktureingaben, etwa eine schärfere Schranke für κ als 2δ.
- Tabelle der Reichweite für n = 4: 2/163, 2/505, 2/1171. Stimmt.

**Spielzeugmodell (Skript D).**
- Aufbau: Ψ(x_i,y) = a(x_i) ⊙ B(y) über GF(10007) mit a(x₀) = 1. Der Raum B(Y) wird von Monomen in drei kommutierenden Diagonalen erzeugt, und a(x₃)/a(x₂) nimmt nur s Werte an. Die Rolle von ker W/J übernimmt F^r/J. (8)–(11) brauchen W nicht, (7) und die Elimination brauchen (1) und sind deshalb im Modell nicht testbar.
- Mit maximal gewähltem x₁ gelten in allen 22 Instanzen κ ≤ 2δ, d = m − ρ − κ, Überlappung ≤ t, (9), die Inklusion und (10).
- In den 18 Instanzen ohne Eigenvektor gilt auch (11). In den 4 Instanzen mit Eigenvektor (dort verletzt das Modell die starke Normalisierung) wird (11) nicht beansprucht. Dort scheitert in drei Fällen sogar d ≤ (s−1)k. Das zeigt, dass die Voraussetzung „kein Eigenvektor“ nötig ist.
- Einschränkung: Mit maximalem x₁ hat das Modell stets δ = κ = 0. Der Fall κ > 0 wird hier also nur in der trivialen Abschätzung κ ≤ 2δ selbst getestet, nicht im Zusammenspiel.

**Ergebnis Punkt 3: trägt.**

## 5. Punkt 4: n ≥ 5, Bilanz (5)

- Mit e = n − 3 + b, u = (n−1)e − (h−l) und w = h − l − (n−3)ρ − δ − (n−5)(l−ρ)/2 ist (5) eine Identität. Skript E bestätigt sie an 2000 rationalen Zufallsbelegungen.
- Nichtnegativität:
  - u ≥ 0 nach (1), w ≥ 0 nach (2) (§4).
  - ρ ≥ n−1 nach Yangs Lemma 14 (braucht m ≥ n und Korollar 7, das hier aus §1 folgt).
  - δ ≥ 0.
  - (n−5)/2 ≥ 0 für n ≥ 5, und l ≥ ρ, weil im F₁ ⊆ im L. Bei n = 5 fällt der Term weg.
- Für die Steigung wird die Bilanz gar nicht gebraucht. Es genügt (n−1)e ≥ h − l ≥ (n−3)ρ, nach Weglassen der nichtnegativen Terme δ und (n−5)(l−ρ)/2.
- Mit ρ ≥ k_pair ≥ m/q³ (Punkt 2a) folgt e ≥ (n−3)m/((n−1)q³). b ≥ 0 (Satz 2) wird dafür nicht benutzt, nur für die Lesart als Defektbilanz.
- n = 6 gibt 3/(5q³) wie in der Vorarbeit. Die Tabellenwerte der Reichweite für n = 5…8 und q = 2, 3, 4 stimmen mit Skript E überein.
- Die Kombination mit Yangs additiver Schranke als Maximum, nicht als Summe, ist richtig.

**Ergebnis Punkt 4: trägt.**

## 6. Präzisierungen (keine Reparatur nötig)

1. **Feste innere Zeile.** Der Ersatz von Yangs generischem p und algebraischem Abschluss durch p = (1,z) über K(z) braucht, dass die α_t über K = F_q definiert sind. Das ist gerade die Voraussetzung „Zerlegung über F_q“. Auf dieser Stelle beruht die Gradschranke ≤ 1 und damit die ganze Zählung. Eine Formalisierung sollte das als eigenen Hilfssatz führen.
2. **Ort der Maximalität.** (2) gilt mit ρ := rk F₁ in jeder Basis. Die Maximalrangwahl ist nur für t ≥ 0 und die Überlappungsschranke (n = 4) sowie für ρ ≥ k_pair (n ≥ 5) nötig. Bei n = 4 ist sie tragend (Kontrolllauf Skript D).
3. **Bedingung an das Paar bei n = 4.** u₀, u₁ ∈ span(x₀,x₂,x₃) genügt. Ein x₁-Anteil zerstört die Inklusion (§3b).
4. **Yangs Lemma 13** ist in der Notation unsauber (doppeltes 𝑊, Quotient nur implizit). Die Projektionsfassung der Vorarbeit (§1.2) und der Reichweite (§1.1) ist die richtige.
5. **Schärfe.** Lemma (12) ist scharf (Krylov-Ketten), und die n=4-Elimination ist für die benutzten Ungleichungen exakt. Bessere Konstanten verlangen neue Struktureingaben, keine bessere Rechnung.

## 7. Rechenkontrollen

Alle Skripte stehen im Anhang. Sie brauchen nur Python 3 und numpy und rechnen mit Primkörper-Arithmetik (GF(4) in Skript A von Hand).

| Skript | Inhalt | Ausgabe |
|---|---|---|
| A `a_zaehlung.py` | Klassen [P₀:P₁] linearer Polynome über F_q | q = 2, 3, 4, 5, 7: 9, 28, 65, 126, 344 = q³+1 |
| B `b_spektral.py` | Lemma (12), Zufall und Krylov-Ketten | 535/879/1305/1513 zulässige Fälle (p = 2/3/5/101), 0 Verletzungen, Höchstverhältnis 1,000 |
| C `c_stern.py` | Lemma 11 in Charakteristik 2 und 3, Sternformel, (2) | μ bijektiv für d = 2…6; 400 Fälle, 0 Verletzungen |
| D `d_n4_kette.py` | Spielzeugmodell (8)–(11) | maximal: alle Prüfungen erfüllt (4 Instanzen mit Eigenvektor ohne Anspruch auf (11)); `nomax`: Überlappung scheitert 9-mal, (10) 3-mal, (11) 2-mal |
| E `e_elimination.py` | Optimum der Elimination, Bilanz (5), ε-Tabelle | max m/e = (18q³+19)/2; Identität gilt; Tabelle stimmt |

## Anhang: Skripte

### `ff.py`

```python
# minimal linear algebra over GF(p), p prime; matrices as numpy int64 arrays
import numpy as np
def rref(A,p):
    A=np.array(A,dtype=np.int64)%p; R,C=A.shape; piv=[]; r=0
    for c in range(C):
        if r==R: break
        nz=np.nonzero(A[r:,c])[0]
        if len(nz)==0: continue
        i=r+nz[0]; A[[r,i]]=A[[i,r]]
        A[r]=(A[r]*pow(int(A[r,c]),p-2,p))%p
        for j in range(R):
            if j!=r and A[j,c]: A[j]=(A[j]-A[j,c]*A[r])%p
        piv.append(c); r+=1
    return A[:r],piv
def rank(A,p):
    A=np.atleast_2d(A)
    if A.size==0: return 0
    return len(rref(A,p)[1])
def colspace(A,p):  # basis of column space as columns
    A=np.atleast_2d(A)
    if A.shape[1]==0: return np.zeros((A.shape[0],0),dtype=np.int64)
    R,_=rref(A.T,p); return R.T.copy()
def nullspace(A,p):  # basis of {x: A x = 0} as columns
    A=np.atleast_2d(np.array(A,dtype=np.int64)); C=A.shape[1]
    if A.shape[0]==0: return np.eye(C,dtype=np.int64)
    R,piv=rref(A,p); free=[c for c in range(C) if c not in piv]
    N=np.zeros((C,len(free)),dtype=np.int64)
    for k,f in enumerate(free):
        N[f,k]=1
        for i,c in enumerate(piv): N[c,k]=(-R[i,f])%p
    return N
def dim_sum(*Ms,p): return rank(np.hstack(Ms),p) if Ms else 0
def intersect(A,B,p):  # column spaces
    if A.shape[1]==0 or B.shape[1]==0: return np.zeros((A.shape[0],0),dtype=np.int64)
    N=nullspace(np.hstack([A,(-B)%p]),p)
    return colspace((A@N[:A.shape[1]])%p,p)
```

### `a_zaehlung.py`

```python
# Count classes of pairs (P0,P1), P_j = c_j0 + c_j1 z over F_q, (P0,P1) != (0,0),
# under [P0:P1] = [P0':P1'] in P^1(F_q(z))  <=>  P0*P1' - P1*P0' = 0 in F_q[z].
import itertools
def field(q):
    if q in (2,3,5,7):
        return list(range(q)), (lambda a,b:(a+b)%q), (lambda a,b:(a*b)%q), (lambda a:(-a)%q)
    if q==4:  # GF(4)=F2[w]/(w^2+w+1), elements 0,1,w=2,w+1=3 as bit pairs
        def mul(a,b):
            r=0
            for i in range(2):
                if (b>>i)&1: r^=a<<i
            if r&4: r^=0b111
            return r
        return [0,1,2,3], (lambda a,b:a^b), mul, (lambda a:a)
def count(q):
    E,add,mul,neg=field(q)
    polys=list(itertools.product(E,repeat=2))   # (c0,c1) = c0 + c1 z
    pairs=[(P0,P1) for P0 in polys for P1 in polys if P0!=(0,0) or P1!=(0,0)]
    def pmul(P,Q):  # deg<=2
        return (mul(P[0],Q[0]), add(mul(P[0],Q[1]),mul(P[1],Q[0])), mul(P[1],Q[1]))
    def psub(A,B): return tuple(add(a,neg(b)) for a,b in zip(A,B))
    reps=[]
    for pr in pairs:
        if not any(psub(pmul(pr[0],r[1]),pmul(pr[1],r[0]))==(0,0,0) for r in reps):
            reps.append(pr)
    return len(reps)
for q in (2,3,4,5,7):
    c=count(q); print(q, c, q**3+1, c==q**3+1)
```

### `b_spektral.py`

```python
# Spectral chain lemma: T diagonal with s distinct eigenvalues, V without eigenvector,
# k = dim(V+TV)-dim V  ==>  dim V <= (s-1) k.  Random + Krylov-structured tests over GF(p).
import numpy as np, sys
sys.path.insert(0,'.'); from ff import *
rng=np.random.default_rng(1)
def has_eigvec(V,diag,p):
    for lam in set(diag.tolist()):
        E=np.eye(len(diag),dtype=np.int64)[:,diag==lam]          # eigenspace
        if intersect(V,E,p).shape[1]>0: return True
    return False
def test(p,trials):
    worst=0; n_ok=0; viol=0
    for _ in range(trials):
        s=int(rng.integers(1,min(6,p+1))); R=int(rng.integers(s,14))
        vals=rng.choice(p,size=s,replace=False)
        diag=vals[np.r_[np.arange(s),rng.integers(0,s,R-s)]]       # all s values occur
        mode=rng.integers(0,3)
        if mode==0: V=rng.integers(0,p,(R,int(rng.integers(1,R+1))))
        else:   # sums of Krylov chains of length <= s-1, plus optional noise
            cols=[]
            for _c in range(int(rng.integers(1,4))):
                w=rng.integers(0,p,R); L=int(rng.integers(1,max(2,s)))
                for j in range(L): cols.append(w.copy()); w=(diag*w)%p
            if mode==2: cols.append(rng.integers(0,p,R))
            V=np.array(cols).T
        V=colspace(V%p,p); v=V.shape[1]
        if v==0 or has_eigvec(V,diag,p): continue
        k=dim_sum(V,(diag[:,None]*V)%p,p=p)-v
        n_ok+=1
        if v>(s-1)*k: viol+=1
        if k>0: worst=max(worst,v/((s-1)*k))
    return n_ok,viol,worst
for p in (2,3,5,101):
    print('p=%d tested=%d violations=%d max dimV/((s-1)k)=%.3f'%((p,)+test(p,3000)))
```

### `c_stern.py`

```python
# (i) Yang Lemma 11: mu:(V^{wedge d})^2 -> (V^d)^{d-1} bijective (dim V = 1), char 2 and 3.
# (ii) star formula: dim H(Gamma) = (n-2)rho + delta and
#      h - l >= (n-3)rho + delta + (n-5)/2 (l-rho), rho = rk F1, on random low-rank F_i.
import numpy as np, itertools, sys
sys.path.insert(0,'.'); from ff import *
rng=np.random.default_rng(2)
def mu_matrix(d):
    pairs=[(i,j) for i in range(d) for j in range(i+1,d)]
    cols=[]
    for which in (0,1):
        for (i,j) in pairs:
            c=np.zeros((d,d),dtype=np.int64); c[i,j]=1; c[j,i]=-1
            z=np.zeros((d,d),dtype=np.int64)
            cc,cp=(c,z) if which==0 else (z,c)
            out=np.concatenate([cc[a,:]+cp[a+1,:] for a in range(d-1)])
            cols.append(out)
    return np.array(cols).T if cols else np.zeros((0,0),dtype=np.int64)
for p in (2,3):
    print('Lemma 11, p=%d:'%p, [ (d, mu_matrix(d).shape, rank(mu_matrix(d),p)) for d in range(2,7)])
def skew_aug_matrix(Fs,p):   # Fs: list of (dimQ x m) matrices; H on U^{wedge d}, d=len(Fs)
    d=len(Fs); Qd,m=Fs[0].shape; cols=[]
    for i in range(d):
        for j in range(i+1,d):
            for a in range(m):
                out=np.zeros((d,Qd),dtype=np.int64)
                out[i]+=Fs[j][:,a]; out[j]-=Fs[i][:,a]   # c_ij = e_a, c_ji = -e_a
                cols.append(out.reshape(-1)%p)
    return np.array(cols).T
viol=0; tested=0
for trial in range(400):
    p=int(rng.choice([2,3,5])); n=int(rng.integers(4,8)); d=n-1
    m=int(rng.integers(2,6)); Qd=int(rng.integers(2,8))
    Fs=[]
    for i in range(d):
        rk=int(rng.integers(0,min(m,Qd)+1))
        Fs.append((rng.integers(0,p,(Qd,rk))@rng.integers(0,p,(rk,m)))%p)
    if rng.random()<0.5:   # shared images to create overlaps
        B=rng.integers(0,p,(Qd,2)); Fs=[(B@rng.integers(0,p,(2,m))+F)%p if rng.random()<0.5 else F for F in Fs]
    rho=rank(Fs[0],p); N=nullspace(Fs[0],p)
    delta=dim_sum(*[(F@N)%p for F in Fs[1:]],p=p)
    l=dim_sum(*Fs,p=p); h=rank(skew_aug_matrix(Fs,p),p)
    # H(Gamma): star with first row/col free
    G=[]
    for j in range(1,d):
        for a in range(m):
            out=np.zeros((d,Qd),dtype=np.int64); out[0]+=Fs[j][:,a]; out[j]-=Fs[0][:,a]
            G.append(out.reshape(-1)%p)
    hG=rank(np.array(G).T,p)
    tested+=1
    ok1 = hG==(n-2)*rho+delta
    ok2 = 2*(h-l) >= 2*(n-3)*rho+2*delta+(n-5)*(l-rho)
    if not(ok1 and ok2): viol+=1; print('VIOL',p,n,rho,delta,l,h,hG)
print('star tests:',tested,'violations:',viol)
```

### `d_n4_kette.py`

```python
# Toy model for the n=4 chain (8)-(11): Psi(x_i,y) = a(x_i) * B(y) coordinatewise, a(x0)=1,
# B(Y) = span of monomials in commuting diagonals P1,P2,P3 applied to w (+ optional noise).
# a(x3)/a(x2) takes only s distinct values. Ambient quotient = F^r / J (no W needed for (8)-(11)).
import numpy as np, sys
sys.path.insert(0,'.'); from ff import *
p=10007; rng=np.random.default_rng(3)
MAXRANK = 'nomax' not in sys.argv   # control run: x1 NOT chosen with maximal quotient rank
def solve_in(Bm,v):   # find y with Bm y = v (v in colspace)
    A=np.hstack([Bm,v[:,None]]); N=nullspace(A,p)
    col=N[:,np.nonzero(N[-1])[0][0]]; col=(col*pow(int(col[-1]),p-2,p))%p
    return (-col[:-1])%p
def run(r,s,K,noise,KC=99,pairs=0):
    a1=rng.integers(1,p,r); a2=rng.integers(1,p,r)
    cls=rng.integers(0,s,r); cls[:s]=np.arange(s); c=rng.choice(np.arange(1,p),s,replace=False)
    a3=(c[cls]*a2)%p; P=[None,a1,a2,a3]
    w=rng.integers(0,p,r); cols=[]
    for i in range(K+1):
        for j in range(K+1-i):
            for k in range(min(K+1-i-j, KC)):
                v=w.copy()
                for _ in range(i): v=(a1*v)%p
                for _ in range(j): v=(a2*v)%p
                for _ in range(k): v=(a3*v)%p
                cols.append(v)
    for _ in range(noise): cols.append(rng.integers(0,p,r))
    for _ in range(pairs):            # y in ker F1 with F2 y, F3 y != 0: makes delta, kappa > 0
        v=rng.integers(0,p,r); cols.append(v); cols.append((a1*v)%p)
    Bm=colspace(np.array(cols).T,p); m=Bm.shape[1]
    if MAXRANK:
        g=rng.integers(1,p,2); a1=(a1+g[0]*a2+g[1]*a3)%p; P[1]=a1   # x1 := generic, i.e. maximal quotient rank
    Pi=nullspace(Bm.T,p).T                         # rows annihilate J = col(Bm)
    F=[None]+[(Pi@((P[i][:,None]*Bm)%p))%p for i in (1,2,3)]
    rk=[rank(F[i],p) for i in (1,2,3)]; rho=rk[0]
    gen=max(rank(sum(int(g)*F[i] for g,i in zip(rng.integers(0,p,3),(1,2,3)))%p,p) for _ in range(5))
    l=dim_sum(F[1],F[2],F[3],p=p); t=3*rho-l
    N=nullspace(F[1],p); delta=dim_sum((F[2]@N)%p,(F[3]@N)%p,p=p)
    kappa=rank(np.vstack([F[2]@N,F[3]@N])%p,p)
    D=nullspace(np.vstack([F[1],F[2],F[3]]),p); d=D.shape[1]
    I=[None]+[colspace(F[i],p) for i in (1,2,3)]
    ov=intersect(I[1],colspace(np.hstack([I[2],I[3]]),p),p)
    res=dict(m=m,rk=rk,generic_rank=gen,l=l,t=t,delta=delta,kappa=kappa,d=d,ov=ov.shape[1])
    checks={'rho max':gen<=rho and max(rk)==rho,'kappa<=2delta':kappa<=2*delta,
            'd=m-rho-kappa':d==m-rho-kappa,'dim overlap<=t':ov.shape[1]<=t}
    if d>0:
        E={i:np.array([solve_in(Bm,(P[i]*(Bm@D[:,k]))%p) for k in range(d)]).T for i in (1,2,3)}
        # (9): F_j(E_i y) = F_i(E_j y)
        checks['(9)']=all(np.array_equal((F[j]@E[i])%p,(F[i]@E[j])%p) for i in (1,2,3) for j in (1,2,3))
        S=np.hstack([(F[1]@E[2])%p,(F[1]@E[3])%p])
        checks['F1(E2D+E3D) in overlap']=dim_sum(S,ov,p=p)==ov.shape[1]
        V=(a2[:,None]*(Bm@D))%p; TV=(a3[:,None]*(Bm@D))%p     # Psi(u0,D), Psi(u1,D)
        k=dim_sum(V,TV,p=p)-d; res['k_D']=k
        checks['(10) k<=t+kappa']=k<=t+kappa
        Tdiag=(a3*np.array([pow(int(x),p-2,p) for x in a2]))%p
        eig=any(intersect(V,np.eye(r,dtype=np.int64)[:,Tdiag==lam],p).shape[1]>0 for lam in set(Tdiag.tolist()))
        checks['no eigvec']=not eig
        checks['(11) d<=(s-1)(t+kappa)']=d<=(s-1)*(t+kappa)
        res['spectral d<=(s-1)k']=d<=(s-1)*k
    return res,checks
allok=True
cfgs=[(60,2,2,0,99),(60,3,2,0,99),(80,3,3,0,99),(80,4,3,2,99),(70,2,3,5,99),(90,5,3,0,99),(50,3,2,8,99),
      (80,3,4,0,2),(90,4,4,0,3),(100,5,4,3,4),(80,3,3,0,2),(70,4,3,4,3),(120,6,4,0,5)]
cfgs=[c+(0,) for c in cfgs]+[(80,3,3,0,2,2),(90,4,3,0,3,3),(100,5,3,0,4,4),(120,4,4,0,3,3),(80,3,2,0,2,4),(60,3,2,0,2,6),(60,2,2,0,99,5),(70,3,1,0,2,8),(50,2,1,0,2,10)]
nsn=0
for (r,s,K,noise,KC,pr) in cfgs:
    res,ch=run(r,s,K,noise,KC,pr)
    if ch.get('no eigvec',True) is False:
        nsn+=1; ch.pop('no eigvec'); ch.pop('(11) d<=(s-1)(t+kappa)')   # spectral hypothesis fails: (11) not claimed
    allok&=all(ch.values())
    print((r,s,K,noise,KC,pr),{k:res[k] for k in ('m','rk','t','delta','kappa','d') if k in res},'ALL OK' if all(ch.values()) else [k for k,v in ch.items() if not v])
print('all ok:',allok,' instances violating SN (eigenvector in V, spectral lemma not applicable):',nsn)
```

### `e_elimination.py`

```python
# (a) n=4 elimination: maximize m subject to the derived constraints (exact, vertex enumeration).
# (b) n>=5 balance (5): algebraic identity check on random rationals.
# (c) table of eps values.
from fractions import Fraction as Fr
import itertools, random
def lp_max_m(Q,e=Fr(1)):
    # vars t,kappa,d >= 0 ; constraints  t+kappa <= 6e ; d <= Q(t+kappa) ; m <= (e+t+3d+3kappa)/2
    # (from 3*rho - t = l <= m+e, rho = m-d-kappa). m is maximized at a vertex of the (t,kappa) triangle
    best=None
    for (t,k) in [(0,0),(6*e,0),(0,6*e)]:
        d=Q*(t+k); m=(e+t+3*d+3*k)/2
        best=m if best is None or m>best else best
    return best
for q in (2,3,4,5):
    Q=q**3; mx=lp_max_m(Q)
    print('q=%d  max m/e = %s  (18q^3+19)/2 = %s  equal: %s'%(q,mx,Fr(18*Q+19,2),mx==Fr(18*Q+19,2)))
random.seed(0); ok=True
for _ in range(2000):
    n=random.randint(5,12); b=Fr(random.randint(0,50)); e=n-3+b
    rho,delta,l=(Fr(random.randint(0,100)) for _ in range(3)); hl=Fr(random.randint(-50,300))
    u=(n-1)*e-hl; w=hl-(n-3)*rho-delta-Fr(n-5,2)*(l-rho)
    ok&=((n-1)*b==(n-3)*(rho-(n-1))+delta+Fr(n-5,2)*(l-rho)+u+w)
print('balance (5) identity holds:',ok)
print('eps table:')
for n in range(4,9):
    print(n,[ (str(Fr(2,18*q**3+19)) if n==4 else str(Fr(n-3,(n-1)*q**3))) for q in (2,3,4)])
```

