Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Diagonalkern-Zeile (DK)

**übernommen (Quelle)**: Ich habe den Auftrag `erkundung/char2-allgemein/auftrag-opus-gegenlesung-diagonalkern.md` auf `main` gelesen, Commit `8af6749cb5a693f400303dde6812902898a57af1`. Gegenstand ist `erkundung/char2-allgemein/chatgpt-diagonalkern.md` (Blob `ddfcede5f4d1b3de4813a3bbb5c1fe45addffdb8`), im Folgenden DK. Außerdem gelesen: `CLAUDE.md`, `quadratisch/claudecode-606-char2.md` §2 (CC), `chatgpt-kernungleichung.md` §1 und §2 (KU), `quadratisch/chatgpt-grenzanalyse-steigung.md` §0 und §1.4 (GA), `versuche/V-Q1-diagonalkern-rang-drei.md` und `versuche/V-K1-koszul-kette-untere-schranke.md`. Keine gesperrte Datei geöffnet, kein Fremdmodell, keine Subagenten. Der einzige Rechenblock bestand aus wenigen Sekunden sympy für drei Identitäten (§3, §4).

**übernommen (Quelle)**: Wie DK übernehme ich die Rahmenlemmata (Br), T7, die Injektivität von Θ, Z ∩ K′ = 0, T-17′, Q12, die Konvention rk(u_i|_E) ≤ R und rk(u_i|_{H,Y}) ≤ ν sowie DK3. Ebenfalls übernommen ist K35a über F: Für 0 ≠ h ∈ H sind h, a₁h, a₂h linear unabhängig (KU §1.2, V-Q1). Ich prüfe diese Eingänge nicht.

## Ergebnis in Kürze

**hergeleitet (Prosa)**: Ich finde in der Herleitung von DK-a, DK-b und damit DK keine Lücke, die die Zeile bricht. Eine Begründung trägt aber nicht. Das zweite Argument in DK §1 soll zeigen, dass h, a₁h und a₂h für 0 ≠ h ∈ H linear unabhängig sind, auch nach Körpererweiterung. Diesem Argument fehlt ein Term. DK stützt sich darauf in §2.1 (dort ist y = 0) und in §3.1 (dort folgt Rang drei auf ker w). Beide Stellen lassen sich mit K35a über F und einem kurzen Trägerargument schließen (Kontrollpunkt 1). Alle anderen Formeln habe ich nachgerechnet, sie stimmen. Für (8), die Ω-Fassung von u_i und den Hasse-Schritt gibt es eine symbolische Kontrolle.

| Kontrollpunkt | Urteil |
|---|---|
| 1 Gestalt des Kerns | trägt mit Korrektur (y = 0 über K35a statt DK §1) |
| 2 Herkunft von B | trägt |
| 3 Rang drei auf ker w | trägt mit Korrektur (letzter Schritt über K35a und Trägerargument) |
| 4 konstanter Eingaberaum | trägt |
| 5 Hasse-Lift | trägt |
| 6 Kosten DK2, (15) | trägt |
| 7 DK4 | trägt |
| 8 DK5 | trägt (Anmerkung: u₂(h)|_Ω = 0 genügt) |
| 9 (18) | trägt |

## 0. Die Lücke in DK §1 und ihre Schließung

**hergeleitet (Prosa)**: DK §1 behauptet: Aus ℓh = 0 mit ℓ = λ₀ + λ₁a₁ + λ₂a₂ folgt durch lineare Anwendung von π und (2) die Gleichung (λ₁c₁ + λ₂c₂)h = λ₁u₁(h) + λ₂u₂(h). Das stimmt so nicht. Wendet man π auf Σλ_i a_i h = 0 an, erhält man mit (2)

  0 = ℓ·π(h) + λ₁u₁(h) + λ₂u₂(h) − (λ₁c₁ + λ₂c₂)h.

Der Term ℓ·π(h) fehlt in DK. Er verschwindet nicht von selbst, denn ℓ ist nur auf dem Träger von h null, π(h) = κ(h) + b₀h dagegen nicht. Modulo K′ hilft das auch nicht weiter. Wegen c_i j − a_iκ(j) ∈ K′ gilt ℓκ(h) ≡ (λ₁c₁ + λ₂c₂)h, und die Gleichung wird modulo K′ zu einer Tautologie. Für h ∈ E stimmt die DK-Gleichung zwar auf Ω, aber nur, wenn zusätzlich u_i(h)|_Y = 0 gilt, liegt die rechte Seite in K′. Das ist an den Einsatzstellen nicht gegeben.

**hergeleitet (Prosa)**: Ersatz. Die erste Aussage von DK §1 bleibt richtig: κ|_H ist injektiv (aus κ(h) = 0 folgt c_ih ∈ K′ ∩ Z = 0). Für die zweite Aussage genügt K35a über F zusammen mit folgendem Trägerargument. Sei F′ ⊃ F eine Erweiterung, 0 ≠ h ∈ H ⊗ F′ und ℓh = 0 mit λ ∈ F′³ ∖ 0. Die Bedingung „ℓ verschwindet auf supp h“ ist ein lineares System mit Koeffizienten a_{i,s} ∈ F. Es hat also eine Lösung λ′ ∈ F³ ∖ 0. Der Raum {g ∈ H : ℓ′g = 0} ist über F definiert, und seine Erweiterung enthält h ≠ 0. Also enthält er ein 0 ≠ g ∈ H mit ℓ′g = 0, im Widerspruch zu K35a. Damit gilt K35a auch über jeder Erweiterung. Das ist genau der Punkt, den V-Q1 offen ließ.

## 1. Kontrollpunkt 1: Gestalt des Kerns (DK §2.1)

**hergeleitet (Prosa)**: Gleichung (3) stimmt. Für t ∈ E gilt auf Ω u_l(t) = π(a_l t) + b_l t, wegen ψ(t) = 0 und 2 = 0. Mit t = a₂y bzw. a₁y ist

  u₁(a₂y) + u₂(a₁y) = 2π(a₁a₂y) + b₁a₂y + b₂a₁y = (c₁a₂ + c₂a₁)y + 2a₁a₂b₀y.

Beide Doppelterme fallen bei 2 = 0 weg. Auf Y ist c = 0, also gilt (c₁a₂ + c₂a₁)y = 0 auf ganz F^r. Weil a₂y, a₁y ∈ E ⊂ H, folgt aus der c-Paar-Injektivität a₂y = a₁y = 0. Der Schluss auf y = 0 trägt nicht über DK §1 (siehe §0), sondern direkt über K35a über F, denn y ist F-rational. Danach ist der Kern exakt (4). Das stimmt mit KU (8) überein.

**hergeleitet (Prosa)**: Woher der Unterschied zu CC §2.2 kommt: CC hat den Kern nur aus G(x) = 0 und der quadratischen Relation bestimmt. CCs Satz „Zeile 0 ist von selbst erfüllt“ betrifft die Zeile 0 von G, nicht die Zeugenkomponente e₀|_Ω. Diese stand zwar im Zeugen, CC hat sie aber nicht ausgewertet. Erst e₀|_Ω = 0 liefert (3) und damit y = 0. CCs Koszul-Anteil T_E ist also eine Überschätzung. CCs Schranke (D) bleibt als obere Schranke richtig, ist aber nicht scharf.

**Urteil**: trägt mit Korrektur. Der Verweis auf DK §1 für y = 0 wird durch K35a über F ersetzt.

## 2. Kontrollpunkt 2: Herkunft von B (DK §2.2)

**hergeleitet (Prosa)**: Für k = 0 ist Δ(f, g₁, 0) = (a₁f + a₂g₁, f, g₁) (bei 2 = 0). Daraus folgt a₁f₁, a₂f₂ ∈ H. Gleichung (2) mit ψ(f_i) = 0 und u_i(f_i)|_Ω = 0 aus (4) gibt ψ(a₁f₁ + a₂f₂) = c₁f₁ + c₂f₂. (5) stimmt also. Die c-Paar-Injektivität bestimmt f₁ und f₂, die Diagonalrelation bestimmt dann f₀. Damit ist dim 𝒟_red ≤ B. Die Kosten h* (Codimension von Δ(H³) in J³₀, nämlich ρ_J − 3n + s) und v (k ist modulo W wohldefiniert) stimmen. Ebenso stimmt die Variante f₁, f₂ ∈ W mit Kosten 2v.

**übernommen (Quelle)**: Die alten Kappen h* + v + B und 2v + B stehen in GA §1.4 in der Zeile P/two.

**hergeleitet (Prosa)**: Der B-Term dieser Kappen kommt genau aus (5). Der Zusatz min(B, t_E) in CC (D) gehört zum Koszul-Anteil, der nach Kontrollpunkt 1 verschwindet.

**Urteil**: trägt.

## 3. Kontrollpunkt 3: Voller Komponentenrang auf ker w (DK §3.1)

**hergeleitet (Prosa)**: Zu (6): Auf Ω gilt π(f₀) = b₀f₀ und π(a_if_i) = u_i(f_i) + b_if_i = b_if_i, also w|_Ω = Σ b_i² f_i. Nach T-17′ liegt w in S ∩ U, also verschwindet es auf Y. (6) stimmt.

**hergeleitet (Prosa)**: Zu (7): Der Frobenius ist additiv und injektiv. Deshalb sind a^{[2]} und b^{[2]} genau dann unabhängig, wenn a und b es sind, und ihr Kreuzprodukt ist (a × b)^{[2]}. (7) stimmt.

**hergeleitet (Prosa)**: Zu (8): Mit c_i = b_i − a_ib₀ wird n = a × b zu n₀ = a₁c₂ − a₂c₁, n₁ = −c₂, n₂ = c₁. Daraus folgt

  Σ n_ih_i = c₁(h₂ − a₂h₀) + c₂(a₁h₀ − h₁).

Diese Identität habe ich mit sympy symbolisch nachgerechnet. Die rechte Seite ist Θ der Syzygie (a₁h₂ − a₂h₁, h₂ − a₂h₀, a₁h₀ − h₁) ∈ J³. Die a₁a₂h₀-Terme heben sich auf, und a₁h₂, a₂h₁ ∈ J. Die Injektivität von Θ gibt dann h₁ = a₁h₀ und h₂ = a₂h₀, mit a_ih₀ ∈ H. Der Kern ist also {(w, a₁w, a₂w) : w ∈ W}. (8) stimmt, und zwar in jeder Charakteristik. Die Rechnung ist linear und überlebt daher jede Körpererweiterung.

**hergeleitet (Prosa)**: Zu den Quadratwurzeln: Aus Σλ_if_i = 0 und (7) folgt γ_ω(Σμ_in_{i,ω})² = 0. Also verschwindet (Σμ_in_i)f_j auf Ω, und auf Y ohnehin. Dafür genügt die Erweiterung F^{1/2}, der algebraische Abschluss ist nicht nötig. Der Fall μ₀ = 0 stimmt. Im anderen Fall gilt a_if_j = (μ_i/μ₀)f_j. Hier trägt DKs Verweis auf „(2) und §1“ nicht (siehe §0). Richtig ist: f_j ist F-rational und ungleich null. Also ist μ_i/μ₀ = a_{i,s} ∈ F für ein s ∈ supp f_j. Dann widerspricht die Gleichung direkt K35a über F. (9) folgt daraus durch Rang-Nullität.

**offen**: Die affine Nebenschranke max(0, dim E′ − 2) über den algebraischen Abschluss habe ich nicht geprüft. Sie wird für DK nicht benutzt.

**Urteil**: trägt mit Korrektur. Der letzte Schritt läuft über K35a über F und das Trägerargument, nicht über DK §1.

## 4. Kontrollpunkt 4: Konstanter fehlerfreier Eingaberaum (DK §3.2)

**hergeleitet (Prosa)**: Zu (10): D·ψ(q_zξ) = Dpξ + B₀(q_raw − zp)ξ = A₀pξ + B₀q_rawξ. Weil D wegen SC an jeder Stelle ungleich null ist, ist ψ(q_zξ) = 0 äquivalent zu (10). Die Koeffizienten A₀, B₀, p, q_raw sind konstant.

**hergeleitet (Prosa)**: Zur Wohldefiniertheit von F_Ω: Wegen SC ist (A₀, B₀)_ω ≠ (0, 0) an jeder Ω-Stelle. Die Lösung von A₀x + B₀y = 0 ist (x, y) = φ(B₀, A₀). Dabei ist φ entweder x/B₀ oder y/A₀, je nachdem, welche konstante Zahl ungleich null ist. Welche Formel gilt, hängt nur von der Stelle ab, nicht von ξ. Also ist F_Ω eine konstante lineare Abbildung, auch an Stellen mit A₀ = 0 oder B₀ = 0. Die Beziehung q_zξ = (A₀ − zB₀)φ = Dφ gilt bei 2 = 0.

**hergeleitet (Prosa)**: Zu (11): Bei 2 = 0 gilt c_i = (A₀B_i + A_iB₀)/D². Ich rechne

  u_i(h)|_Ω = pξ_i + [A_i(z)B₀ + A₀B_i + A_iB₀]φ/D = pξ_i + B_iφ.

Auch diese Identität ist mit sympy modulo 2 nachgerechnet. Die Ω-Bedingungen sind also pξ_i = B_iF_Ω(ξ) und, zusammen mit q_zξ_i = a_ih, q_rawξ_i = A_iF_Ω(ξ). Beide sind konstant.

**hergeleitet (Prosa)**: Zu (12): Auf Y ist a_i = α_i ∈ F₀ konstant, auch an Stellen mit A₀ = 0 oder A ≡ 0, und c_i = 0. Daher gilt u_i(h)|_Y = pξ_i − α_ipξ. Zusammen mit q_zξ_i = α_iq_zξ ergibt das genau (12). Die volle Fehlerfreiheit ist damit richtig übersetzt. Ω ∪ Y umfasst alle Stellen, denn eine Rang-null-Stelle würde SC verletzen.

**hergeleitet (Prosa)**: Das System für (ξ, ξ₁, ξ₂) ist also konstant, und G₀ ist die Projektion seiner Lösungen. Jedes Element von G₀ ⊗ F₀(z) hat die Form Σ g_kφ_k(z) mit konstanten g_k. Hasse-Ableitungen wirken nur auf die φ_k. Folglich liegt mit (ξ, ξ₁, ξ₂) auch das Tripel der zweiten Hasse-Ableitungen im Lösungsraum, und mit ξ auch ξ^{(2)} in G₀ ⊗ F.

**Urteil**: trägt.

## 5. Kontrollpunkt 5: Hasse-Lift (DK §3.3, DK1)

**hergeleitet (Prosa)**: Zu (13): Auf Ω ist f_i = Dφ_i mit φ_i = F_Ω(ξ_i). Die Gleichung Σ (A_i(z)²/D²)·Dφ_i = 0 wird nach Multiplikation mit D zu (13).

**hergeleitet (Prosa)**: Zu (14): Bei 2 = 0 ist A_i(z)² = A_i² + z²B_i². Die erste Hasse-Ableitung ist 0, die zweite ist B_i². Die Hasse-Leibniz-Regel D⁽²⁾(fg) = f⁽²⁾g + f⁽¹⁾g⁽¹⁾ + fg⁽²⁾ gibt dann (14). Außerdem ist φ_i⁽²⁾ = F_Ω(ξ_i⁽²⁾), weil F_Ω konstant ist. Mit w|_Ω = D⁻¹ΣB_i²φ_i und f_i^lift = q_zξ_i⁽²⁾ = Dφ_i⁽²⁾ auf Ω folgt w = Σa_i²f_i^lift auf Ω.

**hergeleitet (Prosa)**: Zu Y: Auf Y ist Θ(j) = b₀Σa_ij_i = 0. Alle drei Komponenten liegen in E₀, also ist π(a_if_i)|_Y = α_ipξ_i. Aus u_B = 0 folgt Σα_i²pξ_i = 0, und die Diagonalrelation gibt dann Σα_i²q_rawξ_i = 0. Beides sind konstante Gleichungen in ξ und überleben die Hasse-Ordnung zwei. Wichtig ist, dass f^lift als q_zξ⁽²⁾ definiert ist und nicht als Ableitung von f. So stimmt auch der Y-Teil, und es gilt w = Σa_i²f_i^lift ∈ E₀P₂ ∩ S ∩ U ⊂ HP₂ ∩ F^Ω.

**Urteil**: trägt.

## 6. Kontrollpunkt 6: Kosten des Übergangs zu 𝒟₀ (DK2, (15))

**hergeleitet (Prosa)**: Für die erste Komponente kostet der Übergang zu E₀ höchstens a_*. Die zweite Komponente liegt nach (4) schon in E₁′ = E ∩ ker(u₁|_Ω), und E₀ ⊂ E₁′ mit dim E₁′ = N − r₁^Ω. Also beträgt die Codimension a_* − r₁^Ω, analog für die dritte Komponente. Ein Urbild unter einer linearen Abbildung hat höchstens diese Codimension. Mit (9) für E′ = E₀ folgt

  δ_T ≤ N − a_* + rk(w|𝒟₀) + 3a_* − r₁^Ω − r₂^Ω.

Das ist DK2. Für (15) verwende ich a_* ≤ r₁ + r₂ ≤ 2R und r_i^Ω ≥ r_i − ν (der Y-Teil von u_i|_E hat Rang höchstens ν). Daraus folgt 2a_* − Σr_i^Ω ≤ r₁ + r₂ + 2ν ≤ 2R + 2ν und 2a_* − Σr_i^Ω ≤ 2a_* ≤ 4R.

**Urteil**: trägt. Die Konvention rk(u_i|_E) ≤ R für beide Koordinatenrichtungen ist übernommen (GA: EE ≤ 2R).

## 7. Kontrollpunkt 7: Überlappung (DK4)

**hergeleitet (Prosa)**: Für h ∈ H ∩ F^Ω ist κ(h)|_Y = π(h)|_Y ∈ V. Wegen b₀π(J) ⊂ K′ (aus (Br)) liegt auch b₀π(h)|_Y in V, also liegt π(h)|_Y in O_Y. Im Kern dieser Abbildung gilt κ(h) ∈ K′ ∩ F^Ω = U und ψ(h) = κ(h). ψ ist dort injektiv, weil κ|_H injektiv ist. Das ist die richtige erste Aussage von DK §1, die Lücke aus §0 betrifft sie nicht. Das Bild liegt in ψ(H) ∩ U. Rang-Nullität gibt DK4.

**Urteil**: trägt.

## 8. Kontrollpunkt 8: Drei Bilder modulo U (DK5, (16), (17))

**hergeleitet (Prosa)**: Zu den Kodimensionen in (16): Die Bedingung [a₂h] = 0 in H/W kostet höchstens v. Die Bedingung u₂|_T = 0 kostet höchstens R. Die beiden Y-Bedingungen kosten je höchstens ν, auch die Bedingung an a₂h, weil a₂h ∈ H und rk(u₁|_{H,Y}) ≤ ν.

**hergeleitet (Prosa)**: Zu (17): Die beiden benutzten Fehler u₁(h) und u₁(a₂h) liegen in K′ und haben verschwindenden Y-Teil, also liegen sie in U. Die zweite Zeile von (17) gilt exakt, und die dritte entsteht aus (2) an a₂h ∈ W. Anmerkung: Dafür genügt u₂(h)|_Ω = 0. Die volle Bedingung u₂(h) = 0 ist stärker als nötig, kostet aber ebenfalls höchstens R.

**hergeleitet (Prosa)**: Zur gemeinsamen Injektivität: c₁(h₁ + a₂h₃) + c₂(h₂ + a₁h₃) ∈ U ⊂ K′ mit beiden Klammern in H gibt h₁ = a₂h₃ und h₂ = a₁h₃. Wegen h₁ ∈ E folgt dann c₂h₃ = ψ(a₂h₃) = 0, also h₃ = 0. Damit ist 3·dim X ≤ dim ψ(H) − dim(ψ(H) ∩ U), und DK5 folgt mit dim X ≥ t − v − R − 2ν. Bei negativer rechter Seite bleibt DK5 trivial richtig. DK5′ stimmt analog.

**Urteil**: trägt.

## 9. Kontrollpunkt 9: Zusammensetzung (18)

**hergeleitet (Prosa)**: Die Projektion HP₂ → HP₂/H, eingeschränkt auf HP₂ ∩ F^Ω, hat den Kern H ∩ F^Ω und ein Bild der Dimension höchstens L − n. Also gilt dim(HP₂ ∩ F^Ω) ≤ L − n + dim(H ∩ F^Ω). Zur Kontrolle setze ich ein: N + min(4R, 2R + 2ν) + L − n + ℓ₀ + B − 3t + 3v + 3R + 6ν, mit N = n − B. Das ergibt DK-a (7R + 6ν) und DK-b (5R + 8ν). Ihr Mittel ist DK.

**Urteil**: trägt.

## 10. Was offen bleibt

**offen**: K35a über F, T-17′, DK3 und die Rahmenlemmata habe ich übernommen und nicht geprüft. Die Zeile DK hängt an ihnen. Nach der Korrektur in §0 kommt K35a als ausdrücklicher Eingang hinzu. DK nennt ihn in §1 und §3.1 nicht, weil es ihn durch das lückenhafte lineare Argument ersetzen wollte. Das LP und die Steigung 1347/278 waren nicht Teil dieses Auftrags. DK §§6–9 sind nicht gegengelesen.
