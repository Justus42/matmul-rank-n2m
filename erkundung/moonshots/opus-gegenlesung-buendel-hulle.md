Außerhalb der Stufen, ungeprüft, kein Status.

| Punkt | Urteil | Begründung in einem Satz |
|---|---|---|
| 1 §1 Quotient Q, Inklusion Q ⊗ Kp ⊆ S(p), Budget drei auf Q ⊗ T* | trägt | Die Blockterme verschwinden auf V ⊗ Y₀ wegen S_I = V* ⊗ U*, Brent mit linker Eingabe xp gibt φ ⊗ p im Spann der Restzeilen, und Einschränkung plus Quotient tötet S′ ⊗ T* ganz, also bleibt höchstens rk M − 2j = B_* = 3. |
| 1 §2 Linksrang eins, a₀ ≤ E − M + 3z, c ≤ 1, E ≥ 11 und E = 11 ⇒ M = 11 | trägt | Jede Zählung lässt sich Schritt für Schritt nachrechnen; die drei Abzüge je Klasse kommen aus dem Block I_γ (Träger von φ_γ), nicht aus der ganzen Klasse, was am Ergebnis nichts ändert. |
| 1 §3 Widerspruch bei E = M = 11 | trägt | W ist konstant, jede Restzeile hat die Form q_i ⊗ p, jedes L_i ist surjektiv, Π(X* ⊗ U_i*) = K q_i, und elf Teilräume, von denen keiner im Spann der übrigen liegt, spannen mindestens elf Dimensionen; der letzte Schluss ist ein kurzes Lemma, das im Text nur angedeutet ist (unten ausgeschrieben). |
| 1 §4 konstanter Ausnahmedualraum gegen (MM) | trägt | Mit c = 2 auf E_γ = ker ℓ_γ ist dim D ≤ 18 + 3 und 30 ≤ 27 falsch; bei festen Stützstellen hebt sich die Diagonale aus Normierung und Konduktor auf, die Konstanz von x₀ wird dafür nicht gebraucht. |
| 2 Lineare Verschärfung für L5/L6 | trägt | Die Auffüllung I ⊆ I′ ist korrekt (Rang links höchstens c + t ≤ d, rechts genau r_I + t), daraus a k_ν ≤ d_ν bei ρ = d < am, dann a ψ ≤ Σ d_ν ≤ Σ j_ν = j und (RI) gibt (a − 1)j ≤ 0; relativ zur übernommenen Reduktion. |
| 3 Neons Ergänzung beim Profil u = 3 in L1 | trägt | B_* = 0 gibt nach (KZ) 2, 3, 5 ι = κ = 0 und D_R = D¹ ⊕ D² mit s^i = m − 3 ≥ 2, und das Argument von S1 (10) im Kanal gibt m ≥ s^i + 2d − 1 = m + 2. |

# Gebündelte Gegenlesung: Brent außerhalb der Hülle, lineare Verschärfung L5/L6, Profil u = 3 in L1

Autor: Claude (Opus, Claude Code), als Leser. Lesestand: `main` bei `62045686fe2180ba0bc6b39cdbe75fab16438255`. Auftrag: `erkundung/moonshots/auftrag-opus-gegenlesung-buendel-hulle.md`.

Gelesen: die drei Gegenstände; `erkundung/moonshots/opus-m3-rand-333.md` §§1–2, 4–6; `erkundung/format-npm/chatgpt-333-unter-16.md`, `chatgpt-333-schwelle-16.md`, `chatgpt-mehrschnitt-delta-eins.md`, `chatgpt-stapleton-plus-eins.md` §§3–5, `fable-critical-pairs.md` §§1, 2, 5, 6, `fable-delta-positiv.md` §2, `opus-ch-luecken.md` §§1, 3 und Anhang B (Zeilen zu L1), `opus-plus-zwei-ueberall.md` §3. In `versuche/` liegt nichts zu diesen Gegenständen.

Verbrauch: keine Subagenten, kein Fremdmodell, ein Rechenblock unter einer Sekunde (Kontrolle der ganzzahligen Fallunterscheidung in Punkt 1 §2). Kein Lean. Ins Projektgedächtnis wurde nichts geschrieben.

Alle Urteile gelten relativ zu den Eingängen, die die Gegenstände selbst als übernommen nennen. Diese Eingänge habe ich nicht neu geprüft. Für Punkt 1 sind das vor allem die Randdaten (t = 3, j = 22, b = 3, k = 5, 19 Klassen vom Gewicht eins), S_I = V* ⊗ U* aus `chatgpt-333-unter-16.md` §3, (Bü) |I| ≥ 14 + 2u, S1 (5) und (MM). Für Punkt 2 sind es die Reduktion auf das Restprofil (u, q, l, s) = (0, 0, d, 0), S2 (G+), S1 (2) und (4) sowie (BLOCK). Für Punkt 3 sind es (KZ) und die Zweikernbarriere S1 §5.2.

## Punkt 1: `chatgpt-333-brent-ausserhalb-huelle.md`

### §1: trägt

**Kürzung.** Nach (S) ist der Spann der rohen β_i mit i ∈ I genau V* ⊗ U*. Jedes dieser β_i verschwindet also auf V ⊗ Y₀ mit Y₀ = (U*)^⊥. Ebenso verschwindet S′_I ⊆ H₀ ⊗ F auf X ⊗ Y₀, weil H₀ den rechten Träger U* hat. Der gewöhnliche Teil von S′ ist konstant (MM §1, Gleichheit bei gewöhnlichen Blöcken) und schränkt sich auf D_F ein. Für q ≥ 30 − (19 − z) = 11 + z braucht man nur dim D ≤ 19 − z.

**Inklusion Q ⊗ Kp ⊆ S(p).** Für A = x ⊗ p und B ∈ V ⊗ Y₀ ist AB = x ⊗ pB. Für jede Form φ auf X ⊗ Y₀, fortgesetzt auf X ⊗ Y, gibt Brent
φ(x ⊗ pB) = Σ_i φ(C_i) L_i(p)(x) β_i(B).
Links steht als Tensor in X* ⊗ V* ⊗ Y₀* der Vektor φ ⊗ p, rechts eine Kombination der L_i(p) ⊗ β_i|, und die Terme aus I fallen weg. Das gilt schon vor dem Quotienten, also auch danach. Es gilt für jedes p, auch für p über K.

**Budget drei.** Der rohe Zeilenraum der Produktmatrix am generischen p ist span_i {L_i(p) ⊗ β_i|_{T⊗Y}}, denn die normierte Matrix unterscheidet sich davon nur um die invertierbare Zeilenskalierung 1/u_i. Er hat die Dimension rk M = b + l = 47 und enthält S′ ⊗ T* (Dimension 2j = 44) nach S1 (5). Die Abbildung „auf X ⊗ T ⊗ Y₀ einschränken, dann modulo D_F ⊗ T*“ tötet S′ ⊗ T* ganz, weil der Ausnahmeteil auf Y₀ verschwindet und der gewöhnliche Teil in D_F landet. Das Bild hat daher höchstens die Dimension 47 − 44 = 3. Dieses Bild ist genau die Einschränkung von S(p) auf Q ⊗ T*. Die Rechnung ist richtig.

### §2: trägt

**Linksrang eins.** Auf einer Klasse sind die q-Werte gleich. Am generischen p liegen deshalb alle L_i(p) der Klasse auf einer Geraden, bis auf die Faktoren u_i/u_{i′}. Brent mit φ_γ auf einem Block I_γ ⊆ γ und mit B = v ⊗ y, wobei pv = 1 und ψ_γ(y) ≠ 0, gibt eine Kombination dieser L_i(p), die gleich ℓ_γ mal einem Skalar ≠ 0 ist. Also ist die Gerade F ℓ_γ. Die 2×2-Minoren von (L_i(p), ℓ_γ) verschwinden generisch und damit identisch.

**Mindestens drei Terme je Klasse.** Das ist (RT) Schritt 2 (Fable §5.1) mit I = I_γ, dem Träger von φ_γ. Der Spann der β_i mit i ∈ I_γ enthält V* ⊗ K ψ_γ, also drei Dimensionen. Nach Kürzung bleibt dieser Raum dreidimensional, genau wenn ψ_γ|_{Y₀} ≠ 0 ist. Nach Multiplikation mit ℓ_γ liegt er in D ⊗ V* und wird im Quotienten getötet.

Anmerkung: Der Bericht spricht von „Klasse“, die drei Terme liegen aber im gewöhnlichen Block I_γ. Die Blöcke sind paarweise disjunkt und disjunkt zu I, und jeder Block liegt in einer Klasse (Fable §1). Für die Zählung ist das gleichwertig. Klassen, die Koordinaten aus I enthalten, stören nicht, denn Terme aus I gehen in die Zählung außerhalb von I nicht ein.

**a₀ ≤ E − M + 3z.** Ein Term mit Linksrang eins hat L_i = λ_i ⊗ ℓ_i. Sein Beitrag ist λ_i(p) mal dem konstanten Vektor w_i = [ℓ_i ⊗ β_i|] ∈ Q ⊗ V*. Je Block mit ψ_γ|_{Y₀} ≠ 0 bildet die lineare Abbildung β ↦ [ℓ_γ ⊗ β] den dreidimensionalen Teilraum V* ⊗ ψ_γ|_{Y₀} auf null ab. Der Spann der w_i dieses Blocks hat daher höchstens die Dimension n_γ − 3. Alle übrigen Rang-eins-Terme außerhalb von I zählen voll. Es gibt 92 − |I| − M Rang-eins-Terme außerhalb von I. Zieht man je nichtverschwindendem Block drei ab, also 3(19 − z), so ergibt sich E − M + 3z. Richtig.

**c ≤ 1.** Für generisches p gilt λ_i(p) ≠ 0, also A ⊆ S(p). Der Kern der Einschränkung Q ⊗ V* → Q ⊗ T* ist Q ⊗ Fp. Daraus folgt a₀ − c ≤ 3. Für drei Richtungen p₁, p₂, p₃ mit unabhängigen Unbestimmten ist jede für sich generisch über K und nimmt daher den generischen Wert c an. Wegen Q ⊗ V* = ⊕_k Q ⊗ p_k sind die drei Schnitte direkt, also 3c ≤ a₀. Zusammen folgt c ≤ 3/2, also c ≤ 1.

**M ≥ q − c und die Ganzzahlschlüsse.** Es gilt Q ⊗ p ⊆ A_F + span{Z_i(p) : rk L_i ≥ 2}, also M ≥ q − c. M ≤ E gilt, weil die M Terme außerhalb von I und außerhalb der 19 Blöcke liegen und die Blöcke 57 Terme haben. Der Bericht sagt das nicht ausdrücklich, braucht es aber für „M + ⌊(E − M)/3⌋ ≤ E“. Die Fallunterscheidung habe ich durch Aufzählung kontrolliert. Erlaubt sind alle ganzen (E, M, z, a₀, c) mit E ≤ 15, M ≤ E, a₀ ≤ E − M + 3z, 3c ≤ a₀, a₀ − c ≤ 3 und M ≥ 11 + z − c. Das kleinste zulässige E ist 11. Bei E = 11 bleiben genau (M, z, a₀, c) = (11, 0, 0, 0) und (11, 1, 3, 1).

### §3: trägt

- Aus E = M = 11 folgen c = z, q = 11 + z und a₀ = 3z. Die Gleichheiten sind richtig abgeleitet.
- **A = W ⊗ V*.** Bei Gleichheit gilt A = ⊕_k W_k ⊗ p_k mit dim W_k = z. Sei p₄ = Σ c_k p_k mit neuen Unbestimmten c_k. Dann ist p₄ generisch über K. Ein Element Σ w_k ⊗ p_k gleich w ⊗ p₄ erzwingt w_k = c_k w. Der Schnitt ist also (W₁ ∩ W₂ ∩ W₃) ⊗ p₄ und hat die Dimension z. Daraus folgt W₁ = W₂ = W₃. Richtig. Zusatz: Weil A ein K-Raum ist, ist W sogar über K definiert. Gebraucht wird das nicht.
- **Z̄_i(p) = q_i ⊗ p.** Elf Vektoren spannen einen Raum, der den elfdimensionalen Raum Q̄ ⊗ p enthält. Also liegt jeder von ihnen darin. Jede Komponente in einer Basis von Q̄ ist ein Endomorphismus von V*, der generisch jedes p auf ein Vielfaches von p abbildet. Die Minoren von (f(p), p) verschwinden dann identisch, jeder Vektor ist Eigenvektor, und f ist ein Skalar. Das gilt in jeder Charakteristik. Richtig.
- **Surjektivität von L_i und Π(X* ⊗ U_i*) = K q_i.** Eine Form λ auf Q̄ mit λ(q_i) ≠ 0 ergibt mit μ = λ ∘ Π eine Abbildung p ↦ g(L_i(p)) vom Rang drei, mit g : X* → V* linear. Also hat L_i den Rang drei. Schreibt man β_i| = Σ_k e_k* ⊗ ν_k, so wird der Koeffizientenvergleich zu Π(L_i(p) ⊗ ν_k) = p_k q_i. Weil L_i surjektiv ist, folgt Π(ξ ⊗ ν_k) ∈ K q_i für alle ξ und k. Richtig.
- **Elf Dimensionen in Y₀*.** Der Bericht schließt von „kein U_i* liegt im Spann der übrigen“ direkt auf mindestens elf Dimensionen. Das Lemma dazu fehlt im Text, ist aber kurz: Wähle u_i ∈ U_i* außerhalb von Σ_{j≠i} U_j*. Diese u_i sind linear unabhängig, denn aus Σ c_i u_i = 0 mit c_{i₀} ≠ 0 folgte u_{i₀} ∈ Σ_{j≠i₀} U_j*. Damit gilt dim Σ U_i* ≥ 11 > 10 = dim Y₀*. Der Schluss trägt.
- **Folgerung.** E ≥ 12, also |I| ≤ 92 − 57 − 12 = 23. Mit |I| ≥ 14 + 2u folgt u ≤ 4. Damit fallen u = 5 und u = 6. Mit (Bü) |I| ≤ 20 + u bleiben u = 3 mit 20 ≤ |I| ≤ 23 und u = 4 mit 22 ≤ |I| ≤ 23, wie im Bericht.

### §4: trägt

- **Konstanter S′_I.** (MM) mit c = 2 und E = ker ℓ_γ ist anwendbar, denn E ist konstant und zweidimensional. Die Klasse γ verschwindet auf E. Die 18 übrigen gewöhnlichen Formen kosten höchstens 18. Zwei gleiche Kopien des Ausnahmeraums kosten zusammen höchstens b = 3. Mit 2B_* = 6 ergibt sich 30 ≤ 27, ein Widerspruch.
- **Feste Stützstellen ⇒ S′_I konstant.** Bei α_i = ℓ_i ⊗ λ_i auf I gilt q_x|_I = (ℓ_i(x)/ℓ_i(x₀))_i. Nach (SÄT) (b) und Fable §2.1 ist D_I = D^∨ ∩ F^I = Cond(𝒜_I, 𝒦^⊥ ∩ F^I). Dabei ist 𝒦^⊥ ∩ F^I = δ · H_roh mit δ = diag(u|_I). Wegen der Kommutativität des Hadamard-Produkts gilt Cond(𝒜_I, δH) = δ · Cond(𝒜_I, H). Also ist G_I = δ · 𝒜_I Cond(𝒜_I, H_roh), und (Ŵ*)^{−1} entfernt das δ wieder. Richtig. Anmerkung: Auch die Abhängigkeit von x₀ ist nur ein Diagonalfaktor auf 𝒜_I und hebt sich ebenso auf. Die Voraussetzung „konstantes x₀“ ist daher entbehrlich.
- **Einordnung.** Das passt zu `opus-m3-rand-333.md` §6, Punkt 4. Dort ist von (MM) nur die Rangbedingung an die konstanten Teile modelliert, nicht die Gleichheit mit beweglichen Kopien. Das Opus-Modell (feste Stützstellen, K2/K4) verletzt nach §4 also eine nicht modellierte Bedingung. Das steht nicht im Widerspruch zu K4.

## Punkt 2: `chatgpt-rt-verschaerfung-l5-l6.md`: trägt

**Vorbemerkung zu den Grundlagen.** Der Auftrag nennt als Grundlage `opus-ch-luecken.md` §3. Dieser Abschnitt behandelt L4. Die Reduktion auf das Restprofil von L5/L6, auf die der Bericht sich stützt, steht in `opus-plus-zwei-ueberall.md` §3. Der Bericht verweist selbst richtig dorthin. Gelesen habe ich beide.

**Eingänge im Profil.** Mit q = l − ρ = 0 und l = d ist ρ = d. S1 (2) gibt h ≥ d(d − 1) + δ. Mit S1 (4) bei e = d folgt j ≥ m − d + δ ≥ 1 + δ, wegen m ≥ n = d + 1. Aus (G+) mit l = d folgt w ≤ 1 − a ≤ −1. Weiter ist Δ ≤ σ_w ≤ w + d − δ ≤ d − 1. Dafür genügen w ≤ −1 und δ ≥ 0; δ ≥ a wird hier nicht gebraucht.

**Schritt 1 (I ⊆ I′).** Die Koordinatenfunktionale spannen B*. Aus den Koordinaten außerhalb von I lassen sich daher b − r_I Stück wählen, die modulo der Funktionale aus I unabhängig sind. Damit ist r_{I′} = r_I + t genau. Links erhöht jede neue Koordinate den Rang um höchstens eins, also ist der Rang auf I′ höchstens c + t ≤ d < n. Es gibt also x ∈ X_F, x ≠ 0, mit q_x|_{I′} = 0. (RT) Schritt 1 braucht nur dieses x und (SN). Daraus folgt ρ ≥ min(b, r_I + d − c). Wegen b = am > d = ρ ist das Minimum nicht b, also r_I ≤ ρ − d + c. (RT) Schritt 2 braucht kein x, sondern nur die Koordinatenmenge I. Es gibt a k(I) ≤ r_I. Bei ρ = d und I = I_ν folgt a k_ν ≤ d_ν. Richtig.

**Schritt 2 (Blocksumme).** d_ν = n würde Δ ≥ d erzwingen, also gilt d_ν ≤ d für alle Blöcke. j_ν ≥ d_ν gilt aus drei Gründen:
- Ein Block mit G_ν ≠ 0 ist auf jeder seiner Koordinaten aktiv. Wäre G an einer Koordinate i null, so läge der Projektor 1_{i} im Stabilisator, und {i} wäre ein eigener Block mit G_ν = 0.
- D^∨ ist an dieser Koordinate nicht ganz null, wegen G = 𝒜D^∨. Ein v ∈ D^∨ mit voller Stütze auf I_ν existiert, weil F unendlich ist.
- 1_{I_ν}(q_x v) ∈ G_ν, und die Multiplikation mit v|_{I_ν} ist invertierbar.

R_ν ⊆ H₀(I_ν) ⊗ F gilt nach Fable §1. Also ist ψ ≤ Σ k_ν, und es folgt a ψ ≤ Σ d_ν ≤ j. Richtig.

**Schritt 3.** Es gilt b′ = a(m − ψ) ≥ am − j = (a − 1)m − w ≥ m + 1 ≥ d + 2. Das Minimum in (RI) ist daher d. Mit B_* = l − aw = d − aw ergibt sich −aw ≥ (a − 1)m − w, also (a − 1)(m + w) ≤ 0 und j ≤ 0. Das widerspricht j ≥ 1 + δ. Nachgerechnet, richtig.

**Reichweite.** Wie im Bericht selbst gesagt, gilt der Satz für ganz L6 nur relativ zur Vollständigkeit der L6-Reduktion in `opus-plus-zwei-ueberall.md` §3. Die Bemerkung zu ⟨3,3,15⟩ ist richtig: Dort ist l = 17 ≠ d und ρ ≠ d.

## Punkt 3: Neons Ergänzung (`antigravity-gegenlesung-buendel-1218.md`, Punkt 1): trägt

**Das Profil.** Das Profil (u, δ, q, l, k, h, w) = (3, 0, 0, 6, 6, 12, 3) steht in `opus-ch-luecken.md` Anhang B mit σ_w = 0, B_* = 0 und der Markierung „KZQ“ für m = 5..end. Es hat ρ = 6, also κ = 3 = d. Damit greift §5.3 von Fable nicht. Die Teilbarkeit aus (KZ) 5 streicht es auch nicht, denn ρ, l, k, δ, q und h sind gerade. Neons Feststellung, dass ohne Zusatz nur (KZ-Q) es streicht, ist richtig. Fable §5.4 verweist für u = 3 auf „(KZ) 5 und (KZ-Q)“. Davon wirkt hier nur (KZ-Q).

**Die Ergänzung.**
- Mit S′ = R ist t′ = B_* = 0. Nach (KZ) 2 folgt ι ≤ (a − 1)t′ = 0. Nach (KZ) 3 folgt κ ≤ dι = 0, also D_R = D¹ ⊕ D², und s = 2m − k = 2m − 6 = s¹ + s².
- Nach (KZ) 5 sind die Kanäle isomorph, also s^i = m − 3 ≥ 2 für m ≥ 5. Die Isomorphie wird eigentlich nicht gebraucht: Es genügt der Kanal mit dem größeren s^i ≥ m − 3.
- Für D^i gilt 𝒜B(D^i) ⊆ B^i mit dim B^i = m. Das folgt aus der Beschreibung von D^i in (KZ) 3 und aus 𝒜 = span{q₀ = 1, q₁, …, q_d}.
- Das Argument von S1 §5.2 läuft innerhalb von D^i unverändert:
  - Wähle s^i − 2 unabhängige Koordinatenzeilen von B(D^i). Wegen 1 ∈ 𝒜 bleiben sie auf 𝒜B(D^i) unabhängig.
  - Der gemeinsame Kern ist ein zweidimensionales D″ ⊆ D^i ⊆ D_R. Die Zweikernbarriere gilt für zwei unabhängige Vektoren aus D_R und liefert dim 𝒜B(D″) ≥ 2n − 1.
  - Zusammen gilt dim 𝒜B(D^i) ≥ s^i + 2n − 3 = s^i + 2d − 1.
- Daraus folgt m ≥ (m − 3) + 5 = m + 2, ein Widerspruch für jedes m ≥ 5.

**Einordnung.** Die Ergänzung ist der Kanalfall von (10), also die hier gebrauchte Instanz von (KZ-Q). Sie stützt sich auf (KZ) 2, 3 und 5 sowie auf S1 §5.2, nicht auf das ungeprüfte (KZ-Q) im Ganzen. Neons zweite Feststellung zur Zeilenzählung in Fable (Z. 307) gehört nicht zu diesem Auftrag. Ich habe sie nicht geprüft.

## Offenlegung

- Ich habe keine Prüfurteile oder Zwischenstände anderer eingeblendet bekommen, außer denen, die in den gelesenen Dateien selbst stehen. Neons Urteile in `antigravity-gegenlesung-buendel-1218.md` zu den Punkten 2 bis 5 habe ich gesehen, sie gehen hier aber nicht ein.
- Nicht geprüft habe ich die übernommenen Eingänge: die Randdaten, (S), (Bü), S1 (2), (4), (5), (10), §5.2, (MM), (SÄT), (BLOCK), (G+), (KZ) und die Reduktion in `opus-plus-zwei-ueberall.md` §3.
- Aus Punkt 1 folgt keine Senkung der Schwelle 16. Offen bleiben Δ = 1 mit u ∈ {3, 4} und der Zweig Δ = 0.
