Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung des Sieben-Faser-Tests (AT)

Auftrag: `erkundung/steigung-150-31/auftrag-opus-gegenlesung-atomtest.md`. Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-rangschranke.md` (AT), gelesen auf `main` am 07.12.2026. Eine Sitzung, keine Subagenten, keine Fremdmodelle, ein Rechenblock (unter einer Sekunde; dafür `sympy` 1.14.0 per `pip` nachinstalliert).

**übernommen (Quelle)** — Bezeichnungen wie in AT §1, Fable §1 bis §2.4, R8 B.1 bis B.4.1 und AG §1. Abkürzungen: Fable = `fable-rangschranke.md`, R8 = `chatgpt-8-rangschranke.md`, AG = `antigravity-rangschranke.md`, AG-Kurz = `antigravity-kurzverfahren-tlambda.md`.

## Ergebnis vorab

**hergeleitet (Prosa)** — Alle acht Kontrollpunkte tragen, zwei davon mit kleiner Korrektur. Ich habe keine Lücke gefunden, die die Implikation t_λ > 0 ⇒ N_E ≥ 7 (AT7) oder die Zählungen (AT9) angreift. An zwei Stellen fehlt ein kurzer Satz, der sich ohne neue Idee ergänzen lässt (Kontrollpunkt 4: warum der Ausnahmeblock der einzige Block mit Beitrag ist; Kontrollpunkt 6: dass die Ebene a_μ = θ mit der Nullgeraden von ρ(z) zusammenfällt). Die Frage t_λ = 0 selbst bleibt **offen**; sie war nicht Gegenstand.

| Kontrollpunkt | Urteil |
|---|---|
| 1 (Br), (AT1a), (AT1b) | trägt |
| 2 (AT1c), T_i, C_i, ψ, (AT2) | trägt |
| 3 (AT3), Unabhängigkeit von h, Kh, K²h | trägt |
| 4 (AT4), L, e_θ, (AT5) | trägt mit Korrektur (ein fehlender Satz zum Blockbeitrag) |
| 5 §3.1, §3.2 | trägt |
| 6 §3.3, (AT9) | trägt mit Korrektur (eine stillschweigende Identifikation) |
| 7 §4, Charakteristik 2 und AG §5 | trägt |
| 8 Skript §6.1 | trägt, Ausgabe gleich §6.2 |

## Kontrollpunkt 1: (Br), (AT1a), (AT1b)

**hergeleitet (Prosa)** — Aus W_out(A_iqξ) = 0, W_out(B_ipξ) = 0 und W_out(A_ipξ) = W_out(B_iqξ) folgen A_iq ⊂ C, B_ip ⊂ C und B_iq − A_ip ⊂ C. Dann ist A_i(z)q_z = A_iq + z(B_iq − A_ip) − z²B_ip ⊂ C, also a_iJ ⊂ K′. Weiter ist B_iq_zξ − A_i(z)pξ = (B_iq − A_ip)ξ − 2zB_ipξ ∈ C; der Term mit 2 liegt einzeln in C, die Inklusion braucht 2 ≠ 0 also nicht. B_ip ⊂ C gibt b_iπ(J) ⊂ K′. Mit i = 0 und a₀ = 1 folgt κ(j) ∈ K′. (AT1a) ist die Identität c_ij − a_iκ(j) = b_ij − a_iπ(j), die ich nachgerechnet habe. Für (AT1b) gilt c_λπ(j) = b_λπ(j) − ℓ·b₀π(j) ∈ K′ + ℓK′ ⊂ K″, also P(c_λκ(j)) = P(c_λπ(j)) − P(b₀c_λj) = −P(b₀c_λj). Das ist eine reine Inklusionsrechnung ohne Ableitung. Auf H_λ stimmt sie mit Fables Formel t_λ = rk(h ↦ P(c_λκ(h))) (Fable §2.3) und mit AG §1 (4c) überein. Die dritte Inklusion b_iπ(J) ⊂ K′ wird tatsächlich gebraucht, und zwar für b_λπ(j) und für b₀π(j).

**Urteil:** trägt.

## Kontrollpunkt 2: (AT1c), Formen, (AT2)

**hergeleitet (Prosa)** — (AT1c): (−ℓh, h, Th) ist eine Syzygie mit Θ-Bild b_λh − b₀ℓh = c_λh ∈ Z. (AT1a) in Richtung λ gibt ℓκ(h) ∈ K′ + Z. Mit a_iK′ ⊂ K″ und a_iZ ⊂ K″ (A_l(z)v = Σ_i Δ_li q_zξ_i, hier nachgerechnet; die z-Terme heben sich auf) folgt ℓ²κ(h) ∈ K″.

**hergeleitet (Prosa)** — Wohldefiniertheit: C_i(j) ∈ M_Ω/(U ⊕ Z), weil c_ij ∈ K′ + a_iK′ und c_i|_Y = 0. T_i ist wohldefiniert wegen a_i(U ⊕ Z) ⊂ K″. AT lässt T_i in F^r/K″ statt in W_d = F^Ω/M_Ω abbilden. Das ist gleichwertig, denn F^Ω/M_Ω → F^r/K″ ist injektiv. Die Einbettung V_d → K″/(K′ ⊕ Z) ist injektiv, weil (K′ + Z) ∩ F^Ω = U + Z (Z ⊂ F^Ω). Aus t_λ > 0 folgen über (AT1b) und κ(h) = j₀ + a₁j₁ + a₂j₂ mit P(a_kc_λj_k) = T_λC_k(j_k) sowohl T_λ ≠ 0 als auch, dass ein C_k ≠ 0 ist. Bei dim V_d = 1 folgen aus der Symmetrie T_i[ω] = τ_iw und C_i = τ_iφ. Zu ψ: Ist q_ik(j) der ω-Anteil von a_ia_kj, so ist q_ik(j)τ_l symmetrisch in (l, i, k). Mit etwa τ₁ ≠ 0 folgt q_ik = q₁₁τ_iτ_k/τ₁², also ψ = q₁₁/τ₁². Ist ψ = 0, so liegt JP₂ = K″ (wegen g = 0) in K′ ⊕ Z, im Widerspruch zu d = 1. (AT1a) modulo K′ ⊕ Z gelesen ergibt τ_iφ(j) = τ_iψ(Kj), also gilt (AT2) für jede lineare Hebung.

**hergeleitet (Prosa)** — Zusatz: Die Unabhängigkeit von der Hebung lässt sich auch direkt sehen. Zwei Hebungen unterscheiden sich um eine Syzygie (j₀′, j₁′, j₂′). Daraus folgt [c₁j₁′ + c₂j₂′] = 0, also φ(τ₁j₁′ + τ₂j₂′) = 0. Somit ist φ∘K auf ganz J von der Hebung unabhängig, nicht nur auf H_λ.

**Urteil:** trägt.

## Kontrollpunkt 3: (AT3)

**hergeleitet (Prosa)** — Für h ∈ H_λ liegt ℓ²h = ℓ(ℓh) in ℓJ ⊂ K′. Der ω-Anteil von ℓ²h ist τ_λ²ψ(h), also gilt ψ(h) = 0. Aus c_λh ∈ Z folgt τ_λφ(h) = 0. Mit (AT2) gilt ψ(Kh) = 0. Für κ(h) = j₀ + Σa_kj_k ist P(c_λκ(h)) = Σ_k T_kC_λ(j_k) = τ_λφ(Kh)w, und nach (AT1b) gilt P(b₀c_λh) = −τ_λφ(Kh)w = −τ_λψ(K²h)w. Wegen τ_λ ≠ 0 und w ≠ 0 ist t_λ = 0 genau dann, wenn ψ(K²h) = φ(Kh) für alle h ∈ H_λ verschwindet. Die Gleichwertigkeit ist also genau. Unabhängigkeit: Aus αh + βKh + γK²h = 0 folgt nach Anwendung von ψ, dass γ = 0 ist. Ist β ≠ 0, so gilt Kh = μh, also K²h = μ²h (K ist eine feste lineare Abbildung) und ψ(K²h) = 0, ein Widerspruch. Also ist β = 0 und, wegen h ≠ 0, auch α = 0.

**Urteil:** trägt.

## Kontrollpunkt 4: (AT4), (AT5)

**hergeleitet (Prosa)** — (AT4): Wegen a_μK′ ⊂ K″, a_μZ ⊂ K″ und P(a_μω) = (μ₁τ₁ + μ₂τ₂)w = 0 gilt a_μK″ ⊂ K″ auf ganz K″ = K′ + Z + Fω. Insbesondere stabilisiert a_μ auch M_Ω, liegt also in 𝒜_M (R8 B.3) und ist auf jedem Stabilisatorblock konstant. Der Wert θ auf B ist deshalb wohldefiniert.

**hergeleitet (Prosa)** — Existenz von L_B. AT begründet nur kurz, dass b₀c_λh₀ auf den anderen Blöcken in M_{B′} liegt. Der fehlende Satz lautet: Nach FP4 ist B der einzige Block mit δ_B = 1, alle anderen haben δ_{B′} = 0. Dann ist N̂_{B′} = M_{B′}, also a_iM_{B′} ⊂ M_{B′}. Weil b₀ auf Ω faserkonstant ist, ist es auf B′ ein Polynom in einer trennenden Linearform. Mit Z_{B′} ⊂ M_{B′} folgt χ_{B′}b₀c_λh₀ ∈ M_{B′}. Da M_Ω = ⊕_B M_B gilt, liegt (b₀c_λh₀)|_B nicht in M_B. Eine Form L_B, die M_B annulliert und auf diesem Vektor nicht null ist, existiert also. Fortgesetzt mit null annulliert sie M_Ω.

**hergeleitet (Prosa)** — Fortsetzung auf F^r (vom Auftrag besonders verlangt). Weil M_Ω = K″ ∩ F^Ω gilt, ist F^Ω/M_Ω → F^r/K″ injektiv mit Bild P(F^Ω). L_Ω induziert eine Form auf P(F^Ω). Diese lässt sich auf F^r/K″ fortsetzen, und L := (Fortsetzung)∘P erfüllt L(K″) = 0 und L|_{F^Ω} = L_Ω. Die Y-Werte von L sind dabei beliebig. Das ist reine lineare Algebra und trägt. e_θ entsteht durch Lagrange-Interpolation über die endlich vielen Werte von a_μ auf allen r Stellen, ist also ein Polynom in a_μ und erhält K″. Für L∘e_θ gilt: Auf Ω-Stellen außerhalb von B ist L bereits null. Auf B ist e_θ die Identität. Auf Y bleiben nur Stellen mit a_μ = θ übrig. Damit stimmen der Träger, der Wert auf b₀c_λh₀ und L(K″) = 0 in (AT5). Weil P(b₀c_λh₀) ein von null verschiedenes Vielfaches von w ist, folgt L(w) ≠ 0. Die affine Darstellung a_i = r_i + s_ix mit s = τ/τ_λ erfüllt μ·s = 0 und λ·s = 1 und ist damit richtig.

**Urteil:** trägt mit Korrektur. Der Satz zu den Blöcken mit δ_{B′} = 0 ist zu ergänzen; er folgt aus R8 B.3/B.4 und FE ohne neue Idee.

## Kontrollpunkt 5: §3.1 und §3.2

**hergeleitet (Prosa)** — Für k ≤ 2 gilt x^kJ ⊂ JP₂ = K″, ebenso cJ ⊂ K″. Damit verschwinden die Momente bis Grad zwei und das c-Moment. M₃ ≠ 0 folgt aus M₃ = τ_λ³L(w)ψ. Zur Kontrolle: x²j ≡ τ_λ²ψ(j)ω modulo K′ ⊕ Z, und x(K′ ⊕ Z) ⊂ K″. Auf dem Träger von L gilt κ(h₀) = j₀′ + xj₁′ mit j₀′, j₁′ ∈ J, denn r_i und s_i sind Skalare. Aus ℓ²κ(h₀) ∈ K″ (AT1c) folgt M₃(j₁′) = 0. Aus (AT1b) und L(cj₀′) = 0 folgt M_xc(j₁′) = −L(bch₀) ≠ 0. Also sind M₃ und M_xc unabhängig. Benutzt wird dafür die tatsächliche Hebung von κ(h₀) (über (AT1c) und (AT1b)), nicht ein beliebiger Vektor aus S/J.

**hergeleitet (Prosa)** — §3.2: L(fv) = Σ_e f(e)G(v)_e gilt für jede auf E wohldefinierte Faserfunktion f. Die Zeilen 1, x, x², c annullieren G(J). Wären auf E weniger als drei x-Werte vorhanden, wäre M₃ = 0. Läge c in F[x]_{≤2}, wäre M_xc = α₂M₃. Also sind die vier Zeilen unabhängig, und mit x³, xc sind es sechs unabhängige Zeilen. Für u = G(h₀) gilt xu = G(ℓh₀) ∈ G(J), weil ℓh₀ ∈ J. Daraus folgen ⟨x³, u⟩ = ⟨x², xu⟩ = 0 und ⟨xc, u⟩ = ⟨c, xu⟩ = 0, aber ⟨bc, u⟩ ≠ 0. Damit gibt es sieben unabhängige Funktionen auf E, also |E| ≥ 7. bc ist auf Y-Fasern wohldefiniert, weil dort c = 0 gilt. Keine Division durch 2.

**Urteil:** trägt.

## Kontrollpunkt 6: §3.3 und (AT9)

**hergeleitet (Prosa)** — AT setzt stillschweigend voraus, dass die Ebene {a_μ = θ} projektiv dieselbe Gerade ist wie {v : ρ(z)ᵗv = 0}. Das gilt: Die B-Punkte liegen auf beiden Geraden, und B hat mindestens zwei (nach FP4 sogar drei) verschiedene Fasern. Ein Y-Punkt hat eine konstante projektive Klasse [y] mit y ∈ F₀³, denn Y-Summanden haben Rang eins und sind nicht null. Liegt er auf der Geraden, so folgen aus ρ₀ᵗy + zρ₁ᵗy = 0 und der Transzendenz von z die Gleichungen ρ₀ᵗy = ρ₁ᵗy = 0. Bei Grad eins sind ρ₀ und ρ₁ unabhängig, sonst wäre ρ ein Vielfaches eines konstanten Vektors und nicht primitiv vom Grad eins. Es gibt also höchstens eine Y-Faser auf der Geraden. Mit N_E ≤ b_B + b_Y folgen (AT9), im Grad 1 b_B ≥ 6 und im Grad 0 bei b_B = 3 die Bedingung b_Y ≥ 4. Gegenprobe der Zählung im Grad 0: Y-Spalten haben die Form (1, x, x², x³, 0, 0, 0) und spannen höchstens vier Dimensionen. Die c-Zeilen leben nur auf B. Bei b_B = 3 sind die drei c-Zeilen genau dann unabhängig, wenn b₀ auf B nicht affin in x ist, was FP4 verlangt. Die Schranke b_Y ≥ 4 ist für diese Zählung also scharf.

**Urteil:** trägt mit Korrektur. Die Identifikation der Ausnahmegeraden mit der Nullgeraden von ρ(z) ist in einem Satz zu ergänzen.

## Kontrollpunkt 7: §4

**hergeleitet (Prosa)** — Die Tabelle in AT §4 stimmt mit AG-Kurz §3.2 überein: Profile #3, #6, #8 und #16, Häufigkeiten, m, r, n, dim H_λ, t_λ = 0 und die vier Kennungen. Bedingt ist in AT nur die Folgerung aus t_λ > 0. (AT0) bis (AT1c) gelten ohne diese Annahme und brauchen weder H_λ = 0 noch n > 0. Die vier Profile mit H_λ ≠ 0 und t_λ = 0 können also keinem Schritt widersprechen. Nach (AT3) müssen sie ψ(K²h) = 0 auf H_λ erfüllen; das kann ich ohne die Verfahrensdaten nicht nachrechnen.

**hergeleitet (Prosa)** — Kritik an AG §5. (i) Nach Fable §1 ist dim K″ = 3m + g + d, also 3m + 1. AGs eigene Zahlen bestätigen das (31 bei m = 10, 46 bei m = 15). Die Rangbedingung „3m + 1 + r − 3m + …“ in AG §5 ist damit unstimmig. (ii) AG schließt U_B = 0 aus dim N̂_B = 1 und Z_B = N̂_B. Daraus folgt aber nur χ_BU ⊂ N̂_B = χ_BZ. Aus U ∩ Z = 0 folgt nicht χ_BU ∩ χ_BZ = 0, denn u ∈ U und ζ ∈ Z dürfen auf B übereinstimmen und außerhalb verschieden sein. Die Kritik trägt.

**offen** — Ob χ_BU = 0 auf anderem Weg folgt, habe ich nicht untersucht. Die in AG §5 daraus gezogene Folgerung (Unabhängigkeit von γ₁, γ₂, γ₃ auf B) steht ohne diesen Schritt nicht.

**Urteil:** trägt.

## Kontrollpunkt 8: Skript §6.1

**hergeleitet (Prosa)** — Ich habe das Skript aus AT §6.1 zeichengleich übernommen und mit Python 3 und sympy 1.14.0 ausgeführt (`python3 -I`, 0,3 s). Die Ausgabe stimmt Zeile für Zeile mit §6.2 überein. Der einzige Unterschied sind Leerzeichen am Zeilenende in den ersten beiden Zeilen (Folge von `print(..., '\n...')`). Rohausgabe:

```text
x = [0, 1, 2, 3, 4, 5, 6] 
c = [1, 2, 17, 82, 257, 626, 1297] 
b0 = [0, 1, 4, 9, 16, 25, 36]
rank M = 4 rank M6 = 6 rank R = 7 det R = 24883200
h = [1, -6, 15, -20, 15, -6, 1] R*h = [0, 0, 0, 0, 0, 0, 720]
M*diag(x)*h = [0, 0, 0, 0]
j* = [6, -30, 60, -60, 30, -6, 0] R*j* = [0, 0, 0, 0, 0, -720, -10800]
M*j* = [0, 0, 0, 0] c(xj*) + (b0c)h = 0
```

**hergeleitet (Prosa)** — Gegenprobe von Hand: det R = 1!·2!·…·6! = 24883200, die Vandermonde-Determinante zu 0, …, 6. Das passt zur unitriangulären Umformung der Monome. Der Minor 1·(t³ + t⁴ + 1) − t·t² = 1 + t⁴ ist richtig. Das Testobjekt belegt, wie AT selbst sagt, nur, dass FE und die Momentenbedingungen allein den Test nicht ausschließen. Es ist kein Verfahren.

**Urteil:** trägt.

## Offenlegung

**hergeleitet (Prosa)** — Gelesen: `CLAUDE.md`, der Auftrag, AT ganz, Fable §0 bis §2.4 (bis Zeile 293 ausgegeben, also auch §2.5 bis §5.2; §2.5 bis §5.2 habe ich nicht verwendet), R8 B.1 bis B.4.1, AG Überblick, §1 und §5, AG-Kurz §3 sowie §4 und der Anfang von §5 (im selben Ausschnitt ausgegeben, nicht verwendet). Für die Abschnittsgrenzen habe ich die Überschriften der vier Quelldateien aufgelistet. Keine Datei der Sperrliste geöffnet, `PROTOKOLL.md` nicht gelesen. Kein Projektgedächtnis eingeblendet.
