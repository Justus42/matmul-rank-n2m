> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 18.12.2026, 16:48
> - Batch: Auftrag claude:msgbatch_01V5m6SCKRvSYpJnSC5EeQhG, abgegeben 18.12.2026, 16:17, fertig 18.12.2026, 16:40
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 191.390 · Ausgabe 9.844 (davon Denken 1.634)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,96 US-$ (Eingabe 191.390 × 4 $/M, Ausgabe inkl. Denken 9.844 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 191.373 Tokens (Ursprung: Eingabe 63.373, Ausgabe 128.000), gemeldet 191.390
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Zweiter Term bei ⟨n,p,m⟩: Kurven als Lücke der Hindernisse, zwei Klassenaussagen, keine neue Schranke

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Die Hauptfrage bleibt unentschieden: Ich habe weder eine exakte Konstruktion mit e = o(m^{6/7}) noch eine Untergrenze e(m) → ∞ für den uneingeschränkten Rang. | offen | Siehe §7. |
| Astras Kommutator-Lemma (§4 dort) hält meiner Nachrechnung stand. Es ist aber echt zweidimensional: Mit einer einzigen Koordinate S ist [D,S] = I − (Rang 1) erreichbar. | gerechnet (§2) | Unabhängige Gegenlesung. |
| Kurvenschema: Gibt es N = n+p Blätter x^c(t) in K^{n×p} und Differentialoperator-Matrizen W, V mit polynomialen Koeffizienten und W∘x_A∘V = A, dann ist R ≤ (n+p)m + O(1). Keines der angehängten Hindernisse schließt das aus. | hergeleitet (§3), bedingte Konstruktion mit Termzählung | Existenz einer solchen Lösung. |
| Aussage K1: Eine Kurve mit gemeinsamer Parametrisierung auf allen Blättern, beliebige Ordnung, variable Koeffizienten, beliebige Zeilenmischung, jet-lokal. Dann ist N ≥ np. Diese Variante bringt also nichts gegenüber dem Schulverfahren. | hergeleitet (§4.1) | Gegenlesung; ob die Annahme „jet-lokal“ entbehrlich ist. |
| Aussage K2: Erste Ordnung, getrennte Blätter, N < np. Dann müssen die N Blattpunkte x^1(t),…,x^N(t) über K(t) linear abhängig sein. | hergeleitet (§4.2) | Ob abhängige Blätter tatsächlich eine Lösung tragen. |
| Aussage J: Translationsinvariantes Jet-Schema in δ Variablen mit beliebiger Jet-Ordnung und Zeilenmischung. Stets gilt N ≥ n+p. Bei N = n+p hat die Jacobi-Matrix von y ↦ (x_jk(y)) überall Rang np, also δ ≥ np. Höhere Ableitungen sparen dort keine Variable. | hergeleitet (§5) | Gegenlesung; Übertragung auf variable Koeffizienten (dort ist δ = np−1 das Ziel). |
| Für n ≥ 5, p = 2 und jede Zerlegung mit r = (n+2)m + e gilt für jedes v ≠ 0: dim span{β_r : vᵀA_r = 0} ≤ 4(n−1)e/(n−4). | hergeleitet aus übernommenen, nicht gegengelesenen Bausteinen (§6) | Prüfung von Astras (17) und der Yang-Ungleichung (13). |

## 1. Einordnung

**hergeleitet.** Der Ertrag ist eine Eingrenzung, keine Antwort. Die drei angehängten Hindernisse lassen genau eine Sorte von Konstruktionen unberührt: Zerlegungen, deren linke Faktoren auf einer Kurve liegen und deren rechte und Ausgabefaktoren Zeilen mischen. Dort wäre der Zuschlag O(1). Zwei naheliegende Varianten dieser Sorte schließe ich aus (K1, J), eine dritte grenze ich ein (K2). Ob die verbleibende Variante existiert, weiß ich nicht.

**hergeleitet.** Arbeitsform für alles Folgende: Eine Zerlegung der Länge r ist dasselbe wie eine endliche Punktmenge Z ⊂ K^{n×p} mit |Z| = r (die linken Faktoren) samt linearen Abbildungen V_k : K^m → K^Z für k ≤ p und W_i : K^Z → K^m für i ≤ n. Mit X_jk als Multiplikation mit der Koordinate x_jk auf K^Z lautet Brent

$$W_i\,X_{jk}\,V_{k'}=\delta_{ij}\,\delta_{kk'}\,I_m \qquad\text{für alle } i,j,k,k'.$$

Zu beachten sind auch die Gleichungen mit k ≠ k'.

**hergeleitet (heuristisch).** In allen bekannten Auswertungsschemata ist der Zuschlag ein Randterm. Liegt Z auf einer Varietät der Dimension δ, so ist e ≈ m^{1−1/δ}. Astra hat δ = np−1 (projektiv). Ein kleinerer Exponent verlangt also einen niedrigerdimensionalen Träger, δ = 1 gäbe O(1).

## 2. Prüfung der angehängten Hindernisse

**gerechnet.** Astras Kommutator-Lemma habe ich Schritt für Schritt nachvollzogen und keinen Fehler gefunden:
- Formel (5) ist die Leibniz-Regel für Kommutatoren.
- In (7) liegen die S-Fehler im Spaltenraum U und die T-Fehler im Zeilenraum V, jeweils mit Dimension ≤ 2dρ.
- Der J×J-Block von [D_j, P(S,T)] verschwindet, weil P(S,T) diagonal ist und auf J null.
- (8) folgt so: Die Diagonalmatrix Δ mit Träger I induziert die Nullabbildung V_J^⊥ → K^J/U_J. Ihr Rang ist aber mindestens |I| − (dim V_J − dim V_{J'}) − dim(U_J ∩ K^I), und dim(U_J ∩ K^I) = dim U_J − dim U_{J'}.
- Die Summe teleskopiert zu m ≤ 4dρ.

**gerechnet.** Das Lemma braucht zwei Koordinaten. Mit einer ist es falsch. Sei g normiert vom Grad m mit m verschiedenen Nullstellen, S die Multiplikation mit t auf K[t]/(g) in der Basis 1,…,t^{m−1}, und D = d/dt auf K[t]_{<m}. Für f mit Leitkoeffizient c_f bei t^{m−1} gilt Sf = tf − c_f·g, also

$$[D,S]f=f-c_f\,g'.$$

S ist diagonalisierbar und der Fehler hat Rang 1. In Charakteristik null ist das wegen der Spur optimal.

**gerechnet.** Die Loomis–Whitney-Rechnung (Astra §3.2) stimmt: Verschiedene Leitmonome S ∪ ⋃(S+e_j) geben lineare Unabhängigkeit, und jede nichtleere Faser liefert ein neues Monom. Sie setzt aber voraus, dass die Produkte a·f_k vollständig rekonstruiert werden.

**gerechnet.** Dots Höhenschluss ist arithmetisch richtig: (10H+1)^4 > (80H²+1)², s ≤ (20H+1)^4 − 1. Die Ungleichung e ≥ 4m/(27s−28) selbst habe ich nicht nachgerechnet.

**hergeleitet.** Punkte auf einer nichtentarteten Kurve erfüllen alle drei Hindernisse:
- Dot: Es gibt m verschiedene Richtungen, die Höhen wachsen polynomial in m, und die Annullatorgeraden bilden eine Regelfläche ohne kleine Überdeckung.
- Astra §4: Es gibt nur eine unabhängige Koordinate.
- Astra §5: Die Nichtkonzentration ist erfüllt. Ausgeschlossen werden dort nur zeilenweise Gruppen, also muss ein Kurvenschema Zeilen in V und W mischen.

**offen.** Astras §5 (Normalisierung (10)–(17)) habe ich nicht vollständig geprüft. Die dort selbst benannte Lücke beim Transport auf Dualräumen besteht fort.

## 3. Das Kurvenschema (bedingte Konstruktion)

**hergeleitet.** Daten: N Blätter, auf Blatt c Polynome x^c_jk(t) vom Grad ≤ g, dazu Matrizen W ∈ 𝔇^{n×N} und V ∈ 𝔇^{N×p} von Differentialoperatoren mit polynomialen Koeffizienten (allgemeiner Bandmatrizen in der Monombasis). Mit X_A = diag_c(Σ A_jk x^c_jk) sei

$$W\circ X_A\circ V=A\quad\text{auf }K[t]^p .$$

**hergeleitet (Termzählung).** Sei F = K[t]_{<m} und V erhöhe den Grad um höchstens c_V.

| Schritt | Terme |
|---|---:|
| u_c = (Vf)_c mit Grad < m + c_V | 0 (linear) |
| x^c_A · u_c mit Grad < m + c_V + g, je Blatt Auswertung an m + c_V + g Punkten | N(m + c_V + g) |
| Interpolation und Anwendung von W | 0 (linear) |
| **Summe** | **Nm + N(c_V + g)** |

Bei N = n+p wäre also e = (n+p)(c_V+g) = O(1). Die Zählung ist nur so viel wert wie die Existenz der Daten.

**offen.** Die Existenz für N = n+p und np > n+p ist ungeklärt. In kommutativer Näherung ist sie unmöglich, denn das wäre eine Rang-N-Zerlegung der Identität auf K^{n×p}. Die Leitsymbole müssen sich also wie bei der Produktregel wegheben.

## 4. Zwei Aussagen zum Kurvenschema

### 4.1 Aussage K1: gemeinsame Parametrisierung

**hergeleitet.** Voraussetzungen: char K = 0, L = K(t), 𝔇 = L[∂]. Alle Blätter tragen dieselben Funktionen x_jk ∈ L. Es gelte W∘x_A∘V = A, und W∘g∘V sei für jedes g ∈ K[t] ein Multiplikationsoperator („jet-lokal“). Behauptung: N ≥ np.

**hergeleitet.** Schritt 1. Schreibe W_ic = Σ_a (−1)^a ∂^a∘w^a_ic und V_ck = Σ_b v^b_ck ∂^b. Setze H^{ab} = Σ_c w^a_{·c} v^b_{c·} ∈ L^{n×p}. Die Blockmatrix H mit Zeilen (i,a) und Spalten (k,b) hat Rang ≤ N, und

$$W g V=\sum_{a,b}(-1)^a\,\partial^a\circ(gH^{ab})\circ\partial^b .$$

Schritt 2. H ist durch die Abbildung g ↦ WgV bestimmt. Entwickelt man nach g^{(c)}, so enthält der Koeffizient zum größten a nur Σ_b H^{a,b}∂^b. Einsetzen von g = 1, t, t², … und Induktion geben H = 0, wenn die Abbildung null ist.

Schritt 3. Jet-lokal heißt WgV = Σ_{l≤ω} g^{(l)} τ^l mit τ^l ∈ L^{n×p} und τ^ω ≠ 0. Wegen

$$\sum_{a+b=s}(-1)^a\tbinom sa\,\partial^a\circ u\circ\partial^b=(-1)^s u^{(s)}$$

leistet H^{ab} = C(a+b,a)·m_{a+b} dasselbe, wobei die m_s durch τ^l = Σ_{s≥l} (−1)^s C(s,l) m_s^{(s−l)} festgelegt sind. Insbesondere ist m_ω = (−1)^ω τ^ω und m_s = 0 für s > ω. Nach Schritt 2 ist dies das H aus Schritt 1.

Schritt 4. Nach Skalierung der Zeilen mit a! und der Spalten mit b! ist H die Block-Hankel-Matrix [(a+b)!·m_{a+b}] mit a,b ≤ ω. Sie ist block-antidreieckig mit ω+1 Antidiagonalblöcken ω!·m_ω. Also N ≥ rk H ≥ (ω+1)·rk τ^ω ≥ ω+1.

Schritt 5. Aus Σ_l x_jk^{(l)} τ^l_{ik'} = δ_ij δ_kk' folgt, dass die np Jets (x_jk, x_jk', …, x_jk^{(ω)}) ∈ L^{ω+1} linear unabhängig sind. Also ω+1 ≥ np und damit N ≥ np.

**gerechnet (Kontrolle).** Für g ↦ g'' ist ad_∂²(g) = ∂²g − 2∂g∂ + g∂² mit N = 3 = ω+1. Die Produktregel ∂g − g∂ = g' hat H^{10} = H^{01} = −1 = m_1.

**offen.** Ohne „jet-lokal“ dürfen die T^l = W^{[l]}V Operatoren positiver Ordnung sein, die auf den Jets der x_jk verschwinden. Dann fehlt die Hankel-Struktur. Bei ω+1 = np ist die Annahme automatisch erfüllt.

### 4.2 Aussage K2: getrennte Blätter, erste Ordnung

**hergeleitet.** Schreibe W = ∂∘α + β̃ und V = γ∂ + ε mit α, β̃ ∈ L^{n×N} und γ, ε ∈ L^{N×p}. Für X = X_A zerfällt W X V = A nach Ordnung in

$$\alpha X\gamma=0,\qquad \alpha X\varepsilon+\tilde\beta X\gamma=0,\qquad (\alpha X\varepsilon)'+\tilde\beta X\varepsilon=A .$$

Die ersten beiden Gleichungen sind L-linear in X. Spannen die np Diagonalen X_jk über L alle Diagonalmatrizen auf, so gilt je Blatt c: α_ic γ_ck = 0 und α_ic ε_ck + β̃_ic γ_ck = 0. Daraus folgt für jedes Blatt, das von W und V benutzt wird, α_c = 0 und γ_c = 0. Übrig bleibt Σ_c x^c_A β̃_c ε_c^T = A. Bei generischem t ist das eine Darstellung der Identität auf K^{n×p} durch N Rang-1-Abbildungen, also N ≥ np.

**hergeleitet.** Folgerung: Bei N < np müssen die Blattpunkte x^1(t),…,x^N(t) für jedes t linear abhängig sein. Astras Schema ist der Extremfall, in dem alle Blätter gleich sind.

**offen.** Eine Dimensionszählung im abhängigen Fall gibt nur N ≥ np/2 und entscheidet nichts.

## 5. Das Jet-Schema in δ Variablen

**hergeleitet (Konstruktion).** Sei char K = 0 und Q = K^N. Gegeben seien kommutierende nilpotente T_1,…,T_δ ∈ End(Q), ferner e : K^p → Q, h : Q → K^n und Polynome x_jk ∈ K[y_1,…,y_δ] vom Grad ≤ g. Setze

$$V=e^{-T\cdot\partial}\,e,\qquad W=h\,e^{T\cdot\partial}.$$

Dann ist WgV = h·g(y+T)·e (Taylor-Verschiebung). Das Schema rechnet richtig genau dann, wenn h·x_A(y+T)·e = A identisch in y gilt. Astras Schema ist der Fall Q = K^p ⊕ K^n, T_jk = E_jk im Block Hom(K^p,K^n), x_jk = y_jk. Zeilenmischung ist für beliebige T, e, h erlaubt.

**hergeleitet (Termzählung).** Sei F der Raum der Polynome vom Grad ≤ d, also m = C(d+δ,δ). (Vf)_c hat Grad ≤ d, das Produkt mit x_A Grad ≤ d+g.

| Schritt | Terme |
|---|---:|
| N Blätter, je Auswertung an C(d+g+δ,δ) Punkten | N·C(d+g+δ,δ) |
| e^{±T∂}, Interpolation, h | 0 |
| **Summe für g = 1** | **Nm + Nδ·m/(d+1)** |

Der Zuschlag ist Θ(m^{1−1/δ}). Bei homogener Einschränkung wird daraus effektiv δ−1, wie bei Astra.

**hergeleitet (Aussage J).** Es gilt stets N ≥ n+p. Ist N = n+p und np ≥ 2, so ist A ↦ ∇x_A(y_0) für jedes y_0 injektiv. Insbesondere ist δ ≥ np, und das Bild von x liegt dicht in K^{np}.

Herleitung:
1. Ableiten der Identität nach y gibt h·(∂^λ x_A)(y+T)·e = 0 für |λ| ≥ 1. Ein nichtkonstantes x_A existiert, und seine höchste Ableitung ist eine Konstante ≠ 0. Also he = 0.
2. Weil jedes A von der Form h(…)e ist, ist h surjektiv und e injektiv. Mit he = 0 folgt im e ⊂ ker h, also N ≥ n+p. Bei Gleichheit ist Q' := im e = ker h.
3. 𝔅 := {G : GQ' ⊂ Q'} ist eine Unteralgebra, und hGe = 0 gilt genau für G ∈ 𝔅.
4. Fixiere y_0, setze z = y − y_0 und 𝔟 := {f ∈ K[z] : f(T) ∈ 𝔅}. Das ist eine Unteralgebra, die die Konstanten und alle ∂^λ x_A mit |λ| ≥ 1 enthält. Sei R der Raum der Linearformen in 𝔟. Absteigend in t ≥ 2 zeigt man, dass der homogene Anteil x_A^{[t]} in K[R] liegt: Für |λ| = t−1 ist ∂^λ x_A die Summe aus einer Konstanten, der Linearform ∂^λ x_A^{[t]} und Termen aus K[R] (Induktion; K[R] ist ableitungsstabil). Also liegt ∂^λ x_A^{[t]} in R. Eine Form, deren sämtliche (t−1)-ten Ableitungen in R liegen, ist ein Polynom in R.
5. Damit ist x_A(y_0+T) = x_A(y_0) + Σ_ν ∂_ν x_A(y_0)·T_ν + G mit G ∈ 𝔅, also

$$A=\sum_\nu \partial_\nu x_A(y_0)\;h\,T_\nu\,e .$$

**hergeleitet.** Für variable Koeffizienten gilt die Schranke δ ≥ np nicht mehr (Euler-Trick, δ = np−1). Die erwartete Aussage dort ist δ ≥ np−1. Sie ist **offen**.

## 6. Erzwungene Nichtkonzentration bei kleinem e

**übernommen (Quelle: Astra, `astra-steigung-n2m.md` §6.1–6.2 und (13)).** Für generisches x, y ⊥ x, J = M_{v_0}(x)·ℬ(y⊗K^m) und jede Informationsmenge I von J gilt rk L ≥ |{r ∈ I : vᵀA_r = 0}|. Ferner ist e ≥ c_n·rk L mit c_n = (n−4)/(2(n−1)) für n ≥ 5.

**hergeleitet.** Die Schritte §6.1–6.2 brauchen den endlichen Körper nicht, solange nur ein v betrachtet wird: x muss dann nur endlich viele Geraden meiden. Wählt man I so, dass es eine maximale J-unabhängige Teilmenge aller Terme mit vᵀA_r = 0 enthält, folgt

$$\dim\operatorname{span}\{\beta_r|_{y\otimes K^m}: v^TA_r=0\}\le \operatorname{rk}L\le e/c_n .$$

Zwei generische y geben für die vollen rechten Faktoren die Schranke 2e/c_n = 4(n−1)e/(n−4).

**hergeleitet.** Lesart: Bei kleinem e können Terme, deren linker Faktor einen gemeinsamen Linksannullator hat, rechts nur wenig aufspannen. Das ist ein Stück von Astras Nichtkonzentrationsannahme, das nahe am Optimum automatisch gilt. Die Vierzyklus-Koordinatenräume aus Astra §5.5 erfasst es nicht. Über unendlichen Körpern folgt daraus kein Wachstum von e, weil die Mittelung fehlt.

## 7. Was offen bleibt und was ich als Nächstes tun würde

**offen.** Unverändert offen sind e(m) → ∞ für den uneingeschränkten Rang und jede Konstruktion unter m^{6/7}. Offen ist auch, ob der Grenzrang in Charakteristik null (n+p)m + O(1) ist.

**offen.** Die schärfste verbleibende Frage ist das Kurvenschema mit getrennten, aber linear abhängigen Blättern (§3, §4.2). Ein Ja gäbe e = O(1). Ein Nein wäre zusammen mit K1 und J ein Hindernis für alle Differentialschemata auf Kurven.

**offen.** Vorgeschlagener Test: ⟨3,2,m⟩ mit N = 5 Blättern. Dort verbietet keine Untergrenze die Existenz, denn die bekannte Steigung 54/11 liegt unter 5. Anzusetzen wären die Gleichungen aus §4.2, zuerst in erster, dann in zweiter Ordnung, mit polynomialen Ansätzen kleinen Grades, symbolisch oder über 𝔽_p. Findet sich dort nichts, lohnt der Versuch, K1 ohne „jet-lokal“ und K2 für abhängige Blätter herzuleiten. Findet sich etwas, ist ⟨4,2,m⟩ mit N = 6 der nächste Ansatz.
