Außerhalb der Stufen, ungeprüft, kein Status.

# Schlupf und Punktdirektheit bei Ersparnis eins über F₂: was sich erzwingen lässt und wo es hängt

**Auftragsnummer:** `opus-sechzehner-schlupf` (`erkundung/moonshots/auftrag-opus-sechzehner-schlupf.md`). **Autor:** Claude Code (Opus), eine Sitzung, keine Subagenten, keine Fremdmodelle. **Datum:** 24.12.2026. **Lesestand:** `main` bei `b6a7b44b102a1ab1170b045083d0e3a7be65e033`. Den Parallelauftrag `opus-sechzehner-keimpaare` (straff, punktdirekt, m = 14, 15) berühre ich nicht.

## Tafel

**Das Ziel des Auftrags ist nicht erreicht.** Weder ist gezeigt, dass Punktdirektheit erzwungen ist, noch dass Schlupf bei k = 1 unterhalb von m = 16 unmöglich ist. Erreicht sind Teilsätze, die beide Lücken aus `fable-sechzehner-satz.md` §8.2 und §8.3 auf benannte Restfälle verkleinern. Belegarten wie bei Fable: *hergeleitet* (eigene Herleitung hier), *nachgerechnet* (Programm im Ordner `opus-sechzehner-schlupf/`), *übernommen (Fundstelle)*, *vermutet*. Nichts ist gegengelesen, kein Lean.

„Unter (IH_m)“ heißt: R₂(j) ≥ 5j für alle 3 ≤ j < m, dazu R(⟨3,2,1⟩) = 6 und R(⟨3,2,2⟩) = 11. Das ist die Lage in der **kleinsten Breite m₀, in der überhaupt gespart wird**. Es ist eine Induktionsvoraussetzung, kein Eingang: Die Werte R₂(m) = 5m für m ≥ 10 und die Fallanalysen dahinter benutze ich nicht.

| Nr. | Aussage | Geltung | Belegart |
|---|---|---|---|
| S1 | **Schlupfidentitäten.** θ = (σ₁ + σ₂ − σ₃)/2 und **\|Ω\| = m + k + θ + σ₃**. Ferner σ₂ = θ + g − e₀ mit e₀ = dim V₀ − (dim V − g) ≥ 0, also **σ₂ ≤ θ + g**. σ₂, θ, g und σ₁ − σ₃ hängen nur vom Produktspann ab. | jedes binäre Verfahren mit unabhängigen Produkten, jede Ersparnis k = 5m − r | hergeleitet (§2), nachgerechnet (8 Katalogverfahren, 60 aufgefüllte Spanne) |
| S2 | Ist g = 0, so gilt in **jeder** Basis σ₁ ≥ θ + σ₃, und **σ₁ = 0 erzwingt Straffheit** (σ₂ = σ₃ = θ = 0). | jedes binäre Verfahren mit g = 0 | hergeleitet (§2) |
| S3 | **Paarbasis ohne Rahmenbrücke.** Ist θ = g = 0, so hat der Produktspann eine straffe Basis derselben Länge. | jedes binäre Verfahren | hergeleitet (§3); nachgerechnet an 15 aufgefüllten Spannen mit σ₁ = σ₃ = 1 |
| S4 | **Lücke 2 bei k = 1.** Für k = 1 und m ≤ 15 ist g = 0. Also: Entweder der Produktspann hat eine straffe Basis, oder θ ≥ 1, und dann hat jede Basis σ₁ ≥ θ ≥ 1 und \|Ω\| ≥ m + 2. | binär, k = 1, m ≤ 15 | hergeleitet aus S1–S3 und übernommenen Eingängen (2g ≤ d + e; m − 8k = h\* + 2g + 3(d + e)) |
| P1 | **Defekträume.** Ein einzelner Defekt einer Farbe hat einen von drei Typen (Lin, Aff3, Aff4) mit r′ − w′ = 3, 2, 2. Ein **zweidimensionaler** Defektraum ohne linearen Defekt, mit S2, erzwingt **r_c − w_c ≥ 4**. | eine Farbe eines straffen Verfahrens mit S2 | nachgerechnet (vollständig: alle 417 199 Teilräume von F₂⁸, 1512 zulässig) |
| P2 | **e_tot ≤ 1.** Unter (IH_m) hat ein straffes Verfahren der Länge 5m − 1 mit m ≤ 16 höchstens eine Farbe mit Defekt, und dort ist e_c ≤ 1. Für m ∈ {10, 12} ist es punktdirekt. | straff, k = 1, m ≤ 16, unter (IH_m) | hergeleitet (§5) aus P1, Lemma P (übernommen) und Astras Zählung (in §5 hergeleitet) |
| P3 | **Lokale Kerne.** Unter (IH_m), straff, k = 1, e_tot ≥ 1 bleiben für 10 ≤ m ≤ 15 genau: **m = 13** ein Profil mit b = 1; **m = 14** ein Profil mit b = 1; **m = 15** fünf Profile: eines mit b = 1, drei mit b ∈ {1, 2}, eines mit b = 2. Für m ∈ {10, 11, 12} kein Profil. | wie P2 | hergeleitet (§6), Tafel nachgerechnet (`tafel.py`); Eingang (L) übernommen |
| P4 | **Struktur der Einrelationenfälle.** Bei b = 1 ist die Stellenabbildung surjektiv auf den Summenkern, jede lineare Abhängigkeit der rechten Werte ist Summe lokaler, die einzige Relation T trifft die Defektfarbe in genau drei Punkten und ist in sich punktdirekt; Fables Aussage E gilt für T (mindestens zehn Gruppen). Ferner b_Ω = b = 1. | P3, Fälle mit b = 1 | hergeleitet (§7); E übernommen (`fable-sechzehner-satz.md` §5) |
| P5 | **Zusammen mit Fables Satz G:** Unter (IH_m) hat ein straffes Verfahren der Länge 5m − 1 mit m ≤ 13 notwendig m = 13, e_tot = 1, das Profil (r, w) = (10, 8 \| 8, 8 \| 7, 7) und genau eine Ω-Relation. | straff, k = 1, m ≤ 13 | hergeleitet aus P3 und Satz G (übernommen, `fable-sechzehner-satz.md` §6) |

Vermutungen stelle ich keine neuen auf.

**Benutzte Eingänge.**
- Wörterbuch (W0)–(W3), Zählidentität (Satz 1), Satz 1′ (T1–T4), Lemma S, Folgerungen S1 und S2, Lemma H, Lemma P, (G), (L): `a10-a12/fable-beweisarchitektur.md` §§1–5 (übernommen; (L) dort von Astra übernommen).
- Astras Zählung m + 1 ≤ 3w_c − r_c: `codex-astra-a11-a12-f2.md` §3, über Fable §4 (übernommen). Ich leite sie in §5 neu her.
- Satz I, Farbhülle θ, (H4): `moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §§3–4 (übernommen; die Rahmenbrücke aus (H5) benutze ich nicht, §3).
- m − 8k = h\* + 2g + 3(d + e) mit s = 0: `moonshots/claude/fable-ersparnis-und-steigung.md` (3) mit Lemma F aus `a10-a12/opus-binaerer-schritt-m10-12.md` §1 (übernommen). 2g ≤ d + e: `char2-allgemein/chatgpt-m15-frobenius-koszul.md` (übernommen; die Herleitung hat Fable in `fable-beweisarchitektur-m13.md` §2 nachvollzogen).
- Aussagen C, E und Satz G aus `moonshots/claude/fable-sechzehner-satz.md` §§3, 5, 6 (übernommen).
- R₂(j) = 5j für 3 ≤ j ≤ 9, R(⟨3,2,1⟩) = 6, R(⟨3,2,2⟩) = 11 (übernommen, wie bei Fable).
- **Nicht benutzt:** R₂(m) = 5m für m ≥ 10 und die Fallanalysen dahinter. Wo ein kleinerer Rang nötig ist, steht (IH_m) dabei.

**Wo es hängt (kurz).** Lücke 2: die Klasse g = 0, θ ≥ 1 (§4). Lücke 1: die Einrelationenfälle b = 1 bei m = 13, 14, 15 und die übrigen vier Profile bei m = 15 mit b ∈ {1, 2} (§§6–7). Nach je drei Wegen ohne Fortschritt habe ich abgebrochen. Die Wege stehen in `versuche/V-SS-sechzehner-schlupf.md`.

---

**Schreibweise** wie in `fable-sechzehner-satz.md`: Farben v₁ = e₁, v₂ = e₂, v₃ = e₁ + e₂; ℓ_c(t) = A_t v_c, ρ_c(t) = B_tᵀJv_c; E = F₂³ ⊗ X mit X = F₂^m; z(t) = (ℓ_c(t)ρ_c(t)ᵀ)_c; V = Spann der z(t); D_c die Farbspanne; V₀ = ΣD_c; Ω die Stellen mit linkem Rang zwei; Y_c die Stellen mit ℓ_c = 0. σ₁ = |Ω| − codim V₀, σ₂ = Σ dim D_c − dim V₀, σ₃ = Σ_c (dim V − dim D_c − |Y_c|), θ = Σ dim D_c − dim V. g = dim V − (Rang der Auswertung an einer generischen Richtung), wie in Fables Satz I. G_{P,c}, r_c, w_c, e_c, φ, Λ, b, l, X′ wie in `fable-beweisarchitektur.md` §§4–5. k = 5m − r.

## 1. Die Frage und die Antwort in Kürze

Fables Satz G schließt straffe, punktdirekte Verfahren der Länge 5m − 1 bis m = 13. Offen blieben (a) fehlende Punktdirektheit und (b) Schlupf.

Zu (b): Der Schlupf zerfällt in einen Teil, der nur an der Basis liegt, und einen Teil, der am Spann liegt. Der Basisteil lässt sich wegtauschen (S3). Der Spannteil ist θ, und bei k = 1, m ≤ 15 ist er das Einzige, was bleibt (S4). In jeder Basis eines solchen Spanns ist σ₁ ≥ θ, die Klassen der Ω-Stellen sind also abhängig. Genau das zerstört Fables Aussage C. „σ₁ = 0“ lässt sich also nicht erzwingen, aber es reicht: σ₁ = 0 heißt straff.

Zu (a): In der kleinsten Breite mit Ersparnis gibt es höchstens einen Defekt, in einer Farbe, und die lokale Zählung lässt bis m = 15 nur eine Handvoll Profile übrig. Bis m = 13 bleibt ein einziges, mit genau einer Ω-Relation. An dieser Einrelationenlage, wie beim offenen Rest 15.1, hängt es.

## 2. Schlupfidentitäten

**Hergeleitet (S1).** Es seien die Produkte linear unabhängig, also dim V = r − 3m (W1). Aus den Definitionen:

- σ₁ + σ₂ = |Ω| − 3m + Σ dim D_c, also **Σ dim D_c = 3m − |Ω| + σ₁ + σ₂**.
- θ = Σ dim D_c − dim V = 6m − r − |Ω| + σ₁ + σ₂. Nach der Zählidentität (Satz 1) ist 6m − r − |Ω| = −(σ₁ + σ₂ + σ₃)/2. Also **θ = (σ₁ + σ₂ − σ₃)/2**.
- Einsetzen in Satz 1: |Ω| = 6m − r + (σ₁ + σ₂ + σ₃)/2 = m + k + (2θ + 2σ₃)/2, also **|Ω| = m + k + θ + σ₃**.
- Die Auswertung z ↦ Σ_c λ_c(v) z_c bildet V in V₀ ⊗ K ab, denn jede Komponente z_c liegt in D_c ⊆ V₀. Ihr Rang ist dim V − g. Also ist **e₀ := dim V₀ − (dim V − g) ≥ 0**, und σ₂ = Σ dim D_c − dim V₀ = θ + dim V − dim V₀ = **θ + g − e₀ ≤ θ + g**.
- D_c ist die Projektion von V auf die Farbe c, hängt also nur von V und damit nur von R ab (V = Π(R), W1). Also hängen V₀, σ₂ und θ nur von R ab, g nach Satz I ebenfalls. Nur |Ω| und die |Y_c| hängen an der Basis, und σ₁ − σ₃ = 2θ − σ₂ wieder nicht.

Fable hat e₀ ≥ 0 in `fable-beweisarchitektur-m13.md` §4 aus einer Gradidentität gewonnen. Die Einbettung ins Bild V₀ ⊗ K gibt es direkt.

**Hergeleitet (S2).** Bei g = 0 ist σ₂ ≤ θ, also σ₁ = 2θ − σ₂ + σ₃ ≥ θ + σ₃. Ist σ₁ = 0, so folgt θ = σ₃ = 0 und dann σ₂ ≤ 0. Das Verfahren ist straff.

**Nachgerechnet** (`schlupf.py`). An den vier binären Sparblöcken und den vier Hopcroft–Kerr-Verfahren ist σ = θ = g = e₀ = 0. Dazu 60 aufgefüllte Spanne: Hopcroft–Kerr m = 5 bis 8 und der 79er, jeweils plus ein reines Paarprodukt, ein zufälliges Produkt mit linkem Rang eins, ein beliebiges oder zwei beliebige zufällige Produkte (feste Saat). Sie haben θ ∈ {0, …, 4}, σ₂ ∈ {0, 1, 2}, g = 0. An allen 68 gelten die Identitäten (I1)–(I4) des Programms. Einen Spann mit g ≥ 1 habe ich nicht erzeugt; der Fall σ₂ > θ ist deshalb nicht belegt.

## 3. Paarbasis ohne Rahmenbrücke

**Hergeleitet (S3).** Es sei θ = g = 0. Nach S1 ist σ₂ ≤ 0, also V₀ = D₁ ⊕ D₂ ⊕ D₃ und dim V₀ = dim V. Wegen θ = 0 ist V = D₁ × D₂ × D₃.

- Zu jedem reinen Tensor P ⊗ y ∈ D_c gibt es genau zwei Rang-eins-Produkte mit Pfadvektor „P ⊗ y im Kanal c, null sonst“: ein Y-Produkt jeder der beiden anderen Klassen c′, c″. (Linker Faktor P aᵀ mit a·v_{c′} = 0, rechter Faktor mit ρ_c = y und ρ_{c″} = 0.) Ihr Pfadvektor liegt in V, sie liegen also in R = Π⁻¹(V).
- Man nimmt in jedem D_c eine Basis aus reinen Tensoren ℓ_c(t)ρ_c(t)ᵀ, dazu die beiden Produkte. Das sind 2 dim V Produkte.
- Dazu nimmt man codim V₀ Ω-Stellen der gegebenen Basis, deren Klassen [ℓ₁(t)ρ₂(t)ᵀ] eine Basis von E/V₀ sind ((W3)).
- Die Länge ist 2 dim V + 3m − dim V = r. Die Familie ist unabhängig und spannt R: Ihr Pfadbild ist V. Die Pfadrelationen haben die Klassen N(x) = P ⊗ y-artig in V₀ (Differenz der beiden Produkte eines reinen Tensors; diese N durchlaufen eine Basis von V₀ = ⊕D_c) und, für jede gewählte Ω-Stelle, ein N ≡ [ℓ₁(t)ρ₂(t)ᵀ] modulo V₀ (die gekreuzten Tensoren der Paarprodukte liegen in V₀). Also N(Rel) = E, und der Spann hat Dimension dim V + 3m = r.
- In dieser Basis ist |Ω| = codim V₀ = 3m − dim V = 6m − r, also σ₁ = 0. Nach S2 ist sie straff.

Das ist (H4) und (H5) aus `fable-beweisarchitektur-m13.md` §4. Fable schließt „|Ω| = 6m − r“ dort über die Rahmenbrücke. Hier folgt es aus der Zählidentität allein.

**Nachgerechnet** (`schlupf.py`). Die 15 aufgefüllten Spanne mit einem reinen Paarprodukt haben θ = g = 0 und in der gegebenen Basis σ = (1, 0, 1). Die Paarbasis hat jeweils dieselbe Länge, denselben Spann, ist unabhängig und hat σ = (0, 0, 0) und |Ω| = 6m − r.

## 4. Lücke 2 bei k = 1: nur θ bleibt

**Übernommen.** m − 8k = h\* + 2g + 3(d + e) mit h\* ≥ 0, und 2g ≤ d + e, für jedes binäre Verfahren.

**Hergeleitet (S4).** Bei g ≥ 1 ist d + e ≥ 2g, also m − 8 ≥ 2g + 6g ≥ 8 und m ≥ 16. Für k = 1, m ≤ 15 ist also g = 0. Nach S3 hat R eine straffe Basis, wenn θ = 0 ist. Sonst ist θ ≥ 1, und nach S2 hat jede Basis σ₁ ≥ θ ≥ 1, nach S1 also |Ω| = m + 1 + θ + σ₃ ≥ m + 2.

**Einordnung.** Fable kommt in `fable-beweisarchitektur-m13.md` §9 für 14.3 und 15.3 zum selben Schnitt: Der Zweig θ = 0 ist der straffe Typ. S4 sagt dasselbe für **alle** Profile mit k = 1 und m ≤ 15, ohne Profilliste: Jedes nicht straffe Verfahren dieser Länge, dessen Spann eine straffe Basis hat, ist durch sie ersetzbar. Damit fällt Lücke 2 auf die Klasse g = 0, θ ≥ 1 zusammen. Fable hat sie bei m = 13 in §6 seines Berichts beschrieben ((K1)–(K8), (A1)–(A6)); bei m = 14, 15 braucht sein Gerüst nach seinem §9 zwei Eingänge, die (IH_m) liefert: den Rang der Breite m − 1 für das Einsetzen und (K5), also den straffen Typ derselben Breite.

**Wo es hängt.** In der Klasse θ ≥ 1 sind die Ω-Klassen in jeder Basis abhängig (σ₁ ≥ θ). Fables Aussage C braucht ihre Unabhängigkeit (T2) an genau der Stelle, an der aus „Koszul-Syzygie senkrecht auf N(x)“ die Schranke h\* ≥ b folgt. Ich habe drei Wege versucht (§8). Keiner liefert eine Schranke an θ oder einen Ersatz für C.

## 5. Punktdirektheit: höchstens ein Defekt

Durchweg: straff, r = 5m − 1, unter (IH_m). Dann gelten S1 und S2 aus `fable-beweisarchitektur.md` §3 (κ(j) := 5j − R₂(j) ≤ 0 für j < m, κ(1) = κ(2) = −1).

**Hergeleitet (kein linearer Defekt).** Ein Defekt der Farbe c ist eine Familie w_P ∈ G_{P,c} mit Σ_P P ⊗ w_P = 0, nach Lemma H w_P = x(P) + x₀, nach Lemma P (Beweis) mit injektivem x. Ist x₀ = 0, so liegen die sieben Tensoren P ⊗ x(P) in D_c ∩ F₂³ ⊗ im x und spannen dort sechs Dimensionen. Lemma S mit U′ = im x (j = 3) erlaubt höchstens 2·3 − 1 + κ(m − 3) ≤ 5.

**Hergeleitet (Monotonie).** Für jede Familie von Punkträumen G_P ⊆ X sei r = dim Σ P ⊗ G_P und w = dim Σ G_P. Nimmt man einen Vektor y zu einem G_P hinzu, so wächst w nur, wenn y ∉ Σ G_Q; dann ist auch P ⊗ y ∉ F₂³ ⊗ Σ G_Q, und r wächst ebenfalls. Also ist r − w monoton, insbesondere w ≤ r, und r_c − w_c ist mindestens der Wert der Teilfamilie, die ein Defektraum aufspannt.

**Hergeleitet (Astras Zählung).** Für eine Ω-Stelle ist ℓ_aρ_bᵀ + ℓ_bρ_aᵀ = ℓ_aρ_aᵀ + ℓ_bρ_bᵀ + ℓ_{a+b}ρ_{a+b}ᵀ ∈ V₀. Die Klasse [t] ist also [ℓ_{c′}(t)ρ_c(t)ᵀ] für jedes c′ ≠ c, und ρ_c(t) ∈ W_c := Σ_P G_{P,c}. Damit ist E = V₀ + F₂³ ⊗ W_c, also dim(V₀ ∩ F₂³ ⊗ W_c) = 3w_c − m − 1 ≥ r_c. Das ist Astras m + 1 ≤ 3w_c − r_c.

**Nachgerechnet (P1, `defekt.py`).**
- Einzelner Defekt: Lin (x₀ = 0): sieben Werte, Spann 3, r′ = 6, r′ − w′ = 3. Aff3 (x₀ = x(P₁)): sechs Werte, Spann 3, r′ = 5, r′ − w′ = 2. Aff4 (x₀ ∉ im x): sieben Werte, Spann 4, r′ = 6, r′ − w′ = 2. Andere Fälle gibt es nicht (alle injektiven affinen Familien in F₂⁴).
- Zweidimensionaler Defektraum 𝒜 = ⟨a, b⟩: Er ist durch acht Erzeuger x_a(e₁), x_a(e₂), x_a(e₃), x₀^a, x_b(…), x₀^b und den Raum K ⊆ F₂⁸ ihrer linearen Relationen bestimmt. Alle 417 199 Teilräume K. Bedingungen: Für a, b und a + b ist der lineare Teil injektiv und die Verschiebung ≠ 0; die Räume G′_P = ⟨a(P), b(P)⟩ schneiden sich paarweise in 0 (S2: ein Vektor u in G_{P,c} ∩ G_{Q,c} gäbe zwei Paare mit P uᵀ, Q uᵀ ∈ D_c). Ergebnis: 1512 zulässige K; r′ − w′ ∈ {4, 5, 6, 7}, **Minimum 4**. Rechenzeit 3 s.

**Hergeleitet (P2).** Lemma P und P1 mit Monotonie: e_c = 1 erzwingt r_c − w_c ≥ 2, e_c ≥ 2 erzwingt r_c − w_c ≥ 4. Astras Zählung gibt r_c − w_c ≤ (2r_c − m − 1)/3 und, mit w ≤ r, r_c ≥ ⌈(m + 1)/2⌉ für jede Farbe. Mit Σ_c r_c ≤ dim V₀ = 2m − 1:
- e_c ≥ 2 braucht r_c ≥ ⌈(m + 13)/2⌉. Zusammen mit den beiden anderen Farben: ⌈(m+13)/2⌉ + 2⌈(m+1)/2⌉ > 2m − 1 für alle m ≤ 16. **Also e_c ≤ 1.**
- e_c = 1 braucht r_c ≥ ⌈(m + 7)/2⌉. Zwei Farben mit Defekt: 2⌈(m+7)/2⌉ + ⌈(m+1)/2⌉ > 2m − 1 für alle m ≤ 16. **Also höchstens eine Farbe mit Defekt.** Bei m ∈ {10, 12} schon eine nicht (9 + 6 + 6 > 19, 10 + 7 + 7 > 23).

Das ersetzt bei m = 11 die von Astra übernommene Schranke e_c ≤ 1 im Ausnahmefall (`fable-beweisarchitektur.md` §4) durch eine Rechnung: Dort ist r_c − w_c ≤ 2.

## 6. Lokale Kerne

**Hergeleitet.** Es sei φ_c: F₂^Ω → ⊕_P G_{P,c} der Farbanteil von φ. Jede Stelle liegt in Farbe c an genau einem Punkt, also zerfällt φ_c nach Punkten, ist punktweise surjektiv, und

  ker φ_c = ⊕_P K_{P,c},  δ_c := dim ker φ_c = |Ω| − Σ_P dim G_{P,c} = m + 1 − r_c − e_c.

Λ = ⋂_c ker φ_c. Nach (L) trifft jedes T ∈ Λ ∖ 0 mindestens sechs Geraden, in jeder Farbe also mindestens drei Punkte (zwei Punkte liegen auf höchstens fünf Geraden). Die Anteile von T an diesen Punkten sind unabhängige Elemente von ker φ_c. Λ ist also ein Code in ⊕_P K_{P,c}, dessen Wörter mindestens drei Blöcke treffen. Streicht man zwei getroffene Blöcke, bleibt die Projektion injektiv:

  **b ≥ 1 ⇒ b ≤ δ_c − 2 für jede Farbe c.**   (Singleton)

Von unten: Das Bild von φ liegt im Kern K_Σ der Summation ⊕_{P,c} G_{P,c} → X′, dim K_Σ = Σ_c (r_c + e_c) − (m − l). Also

  **b ≥ 2m + 1 − l − Σ_c r_c − e_tot**   (≥ 2 + 2l − e_tot wegen Σ r_c ≤ 2m − 1 − 3l).

**Nachgerechnet (P3, `tafel.py`, 22 s).** Alle Farbprofile (r_c, w_c, e_c) mit den Bedingungen aus §5, Σ r_c ≤ 2m − 1 − 3l, e_tot ≥ 1 und den beiden Schranken für b. Es bleiben:

| m | Profil (Defektfarbe zuerst) | δ | b |
|---|---|---|---|
| 10, 11, 12 | keines | – | – |
| 13 | (10, 8, e = 1) (8, 8) (7, 7) | 3, 6, 7 | 1 |
| 14 | (11, 9, e = 1) (8, 8) (8, 8) | 3, 7, 7 | 1 |
| 15 | (12, 10, e = 1) (9, 9) (8, 8) | 3, 7, 8 | 1 |
| 15 | (11, 9, e = 1) (10, 10) (8, 8) | 4, 6, 8 | 1 oder 2 |
| 15 | (11, 9, e = 1) (10, 9) (8, 8) | 4, 6, 8 | 1 oder 2 |
| 15 | (11, 9, e = 1) (9, 9) (9, 9) | 4, 7, 7 | 1 oder 2 |
| 15 | (11, 9, e = 1) (9, 9) (8, 8) | 4, 7, 8 | 2 |

Überall ist l = 0. Zur Kontrolle listet das Programm auch m = 16 (fünf Profile). Dort gibt es straffe Verfahren der Länge 5m − 1; die beiden bekannten 79er sind punktdirekt (e_tot = 0 nach Fables `straff.py`), fallen also nicht in diese Tafel.

Bei m = 11 fällt der Ausnahmefall (9, 7): δ_c = 12 − 9 − 1 = 2 < 3, aber b ≥ 23 − 21 − 1 = 1. Das ist Fables Argument aus `fable-beweisarchitektur.md` §4, jetzt ohne die übernommene Schranke.

## 7. Die Einrelationenfälle

**Hergeleitet (P4).** In den drei Profilen mit b = 1 (m = 13, 14 und das erste bei m = 15) gilt:

1. Gleichheit in der unteren Schranke: φ ist surjektiv auf K_Σ und Σ_c r_c = 2m − 1. Gleichwertig: Der Raum aller linearen Abhängigkeiten der 2|Ω| rechten Werte (Dimension 2|Ω| − m = m + 2) ist das Bild von ⊕_c ker φ_c (Dimension Σ δ_c − b = m + 2). **Jede Abhängigkeit der rechten Werte ist eine Summe lokaler, also solcher an einem Punkt in einer Farbe.**
2. In der Defektfarbe ist δ_c = 3. Die einzige Relation T trifft dort mindestens drei Punkte, also genau drei, und an jedem ist K_{P,c} eindimensional und von T erzeugt.
3. Die Teilfamilie von T ist punktdirekt: Ein Defekt in ihr wäre nach Lemma H affin mit injektivem x, hätte also mindestens sechs Punkte in einer Farbe. In der Defektfarbe hat T nur drei, in den anderen ist e = 0. Also gelten für T (G), (L) und (S), und Fables Aussage E ist anwendbar: **T hat mindestens zehn Gruppen.** Nach Fables Aufzählung (`atome.py`) haben der Keim und die vier Typen mit elf Gruppen eine Farbe mit genau drei Punkten; das schließt nichts aus.
4. Der Defekt d ∈ ⊕_P G_{P,c} liegt nicht in K_Σ: Σ_P w_P = x(Σ_P P) + 7x₀ = x₀ ≠ 0. Die Ω-getragenen Verfahrensrelationen sind φ⁻¹(⊕_c Def_c) (gruppenweise Summen bilden einen Defekt), also **b_Ω = b = 1**. Aussage C gibt h\* ≥ 1; bei m = 13 bleiben (n, h\*) ∈ {(3, 5), (4, 2)}.
5. Für jeden binären Vektor v ≠ 0 ist ((v·P) w_P)_P im Summenkern, denn die vier Punkte mit v·P = 1 summieren zu null. Nach 1. gibt es also eine Stellenmenge S_v mit Gruppensummen (v·P) w_P in der Defektfarbe und null sonst. Das sind die drei „binären Teilrelationen“ aus Fables Wiedereinstieg (b) in `versuche/V-SZ-sechzehner-satz.md`. Sie existieren, aber sie sind keine Verfahrensrelationen: Ihr Pfadbild ist im Kanal c der Rang-zwei-Tensor Σ_{v·P=1} P ⊗ x(P) ≠ 0.

**Wo es hängt.** Die Bilanz aus Fables §4 kann hier keinen Widerspruch geben: Nach 1. ist der Rang aller Gruppengleichungen höchstens m + 2, und mehr verlangt sie nicht. Ein Widerspruch muss also aus der Lage kommen, nicht aus Zählen: aus (S) für Teilfamilien, die den Defekt enthalten, oder aus einer Aufzählung. Die Aufzählung wäre endlich: T vom Keimtyp oder mit mindestens elf Gruppen, drei Punkte in der Defektfarbe, dazu ein affiner Defekt vom Typ Aff3 oder Aff4 an mindestens sechs Punkten derselben Farbe, getragen von den höchstens m + 1 − |T| ≤ 5 übrigen Stellen und den drei Gruppen von T. Ich habe sie nicht gerechnet. Sie ist das Gegenstück zu Fables Paket P4 bei 13.3.

## 8. Was nicht trägt

Ausführlich in `versuche/V-SS-sechzehner-schlupf.md`. Kurz:

- **Lücke 2:** (1) Aussage C auf θ ≥ 1 übertragen: scheitert an σ₁ ≥ θ (§2), die Klassen sind abhängig. (2) Zur Hülle R̂ übergehen: Sie hat die Länge r + θ ≥ 5m, also keine Ersparnis; die straffe Maschine sagt über sie nichts. (3) Eine Basis mit kleinerem σ₁ suchen: σ₁ ≥ θ gilt in jeder Basis.
- **Lücke 1, b = 1:** (1) Die verdrehte Realisierung (Teil 5 in §7): Sie folgt aus der Surjektivität und gibt nichts Neues. (2) Zählen mit Gruppen- und Defektgleichungen: Alle Abhängigkeiten sind lokal (Teil 1), die Bilanz ist eine Gleichung. (3) Singleton in den anderen Farben: δ = 6 bis 8, keine Schranke.

## 9. Programme

Ordner `opus-sechzehner-schlupf/`, nur Python-Standardbibliothek. `sh run.sh` ruft die drei Programme auf, vergleicht mit `referenz.txt` und endet mit Rückgabecode 0, auch mit `PYTHONSAFEPATH=1` (geprüft). Gesamtdauer etwa 25 s.

- `gf2.py`: Lineare Algebra über F₂ und GF(2¹⁶), Laden der Verfahren. Der F₂-Teil und der Lader folgen `fable-sechzehner-satz/gf2.py` (dasselbe Repository).
- `schlupf.py` (unter 1 s): §§2–3. Brent für die acht Katalogverfahren, σ, θ, g, e₀ für alle 68 Spanne, die Paarbasis für die 15 Spanne mit θ = g = 0.
- `defekt.py` (3 s): §5, P1.
- `tafel.py` (22 s): §6, P3.

## 10. Verbrauch und Offenlegung

Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, Rechenzeit unter einer Minute je Lauf. Aus dem Projektgedächtnis ist mir nichts eingeblendet worden, das Prüfurteile oder Zwischenstände enthielt.
