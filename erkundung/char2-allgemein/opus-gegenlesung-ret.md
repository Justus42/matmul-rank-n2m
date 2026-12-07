Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Rückkehrzeile RET

**übernommen (Quelle)**: Ich habe den Auftrag `erkundung/char2-allgemein/auftrag-opus-gegenlesung-ret.md` auf `main` gelesen, Commit `3758ab199999c20ff002a77aa4abee8d9fcab67c`. Gegenstand ist `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` (Blob `b6e601de27077ed8a4542b0765b27a37b2eb5695`), im Folgenden DK2. Außerdem gelesen: `CLAUDE.md`, `chatgpt-diagonalkern.md` §1 bis §4 (DK), meine Gegenlesung `opus-gegenlesung-diagonalkern.md` (OG) sowie `quadratisch/chatgpt-grenzanalyse-steigung.md` §0 und §1.4 (GA). Ich habe keine gesperrte Datei geöffnet und keine Fremdmodelle oder Subagenten benutzt. Der einzige Rechenblock bestand aus wenigen Sekunden sympy für drei Identitäten (siehe Kontrollpunkte 1, 2 und 6).

**übernommen (Quelle)**: Ungeprüft übernommen sind die Rahmenlemmata (Br), T7, die Injektivität von Θ, Z ∩ K′ = 0, T-17′, Q12 und GA-Zeilen wie LPQ. Ebenso übernommen ist der konstante Eingaberaum G₀ und der Lift DK1, die ich in OG §4 und §5 nachgerechnet habe. Außerdem übernehme ich die Konvention, dass R der maximale Rang von u_λ|_E über alle konstanten Richtungen λ ist. Diese Konvention steht so in GA §0 („maximaler gerichteter Rang auf E“).

## Ergebnis in Kürze

**hergeleitet (Prosa)**: Bei allen acht Kontrollpunkten habe ich keine Lücke gefunden. Die Zeilen RET-c und RET-v folgen aus den übernommenen Eingängen. Mit sympy nachgerechnet habe ich drei Identitäten: a_i′ = c_i, D′/D = b₀ und, modulo 2, b₀²a_i² + b_i² = c_i².

| Kontrollpunkt | Urteil |
|---|---|
| 1 K35a durch Ableiten | trägt |
| 2 Ableitungsstabilität H1 | trägt |
| 3 KJ und (10), (11) | trägt |
| 4 H2, (12) | trägt |
| 5 Rückkehr (15)–(17) | trägt |
| 6 Diagonaltripel (18) | trägt |
| 7 Fehlerkosten (21), (22) | trägt (setzt die R-Konvention voraus) |
| 8 Zusammensetzung | trägt |

## Kontrollpunkt 1: K35a durch Ableiten (DK2 §1.2)

**hergeleitet (Prosa)**: Für λ_i ∈ F und eine Stelle s im Träger von h ist ℓ_s = λ₀ + λ₁a_{1,s} + λ₂a_{2,s} ein Element von F, und zwar die Null. Man darf es also nach z ableiten. Die Formel a_i′ = c_i gilt in jeder Charakteristik. Nach Multiplikation mit h erhält man die Gleichung von DK2 auf dem Träger, außerhalb des Trägers gilt sie trivial.

Die Terme λ_j′a_jh liegen in J, und J liegt in K′, weil Γ(a_iq_zξ) = 0 auch für a₀ = 1 gilt. Der Rest ist c₁(λ₁h) + c₂(λ₂h) mit λ_ih ∈ H, also ein Element von Z. Wegen Z ∩ K′ = 0 und der c-Paar-Injektivität folgt λ₁h = λ₂h = 0, also λ₁ = λ₂ = 0, und danach λ₀ = 0.

Das Argument braucht die Ableitung auf F = F₀(z). Für Erweiterungskörper trägt das Trägerargument aus OG §0, das DK2 richtig übernimmt.

**Urteil**: trägt. Damit ist K35a über F nicht mehr nur übernommen, sondern in Prosa hergeleitet.

## Kontrollpunkt 2: Ableitungsstabilität H1 (§2.1)

**hergeleitet (Prosa)**: Ich prüfe zuerst, dass (4) und (5) den Raum 𝒟₀ vollständig beschreiben, wenn ξ_i ∈ G₀ ⊗ F. Auf Ω gilt für E₀-Komponenten π(a_jf_j) = b_jf_j. Damit stimmen Σa_jπ(j_j) und Θ(j) überein, und u_B|_Ω = 0 gilt automatisch. Auf Y gilt π(a_jf_j) = α_jpξ_j und Θ = 0. Daher ist (5) äquivalent zu „u_B|_Y = 0 und Diagonalrelation auf Y“.

Die erste Hasse-Ableitung von (4) ist ΣA_i(z)²φ_i^{[1]} = 0, denn (A_i(z)²)′ = 0 bei 2 = 0. Ferner gilt φ_i^{[1]} = F_Ω(ξ_i^{[1]}). Die Gleichungen (5) sind konstant und überleben die Ableitung. Außerdem liegt ξ_i^{[1]} in G₀ ⊗ F. Also gilt f♯ ∈ 𝒟₀.

Auf Ω ist D·w(f) = ΣB_i²φ_i. Ableiten ergibt (Dw(f))′ = Dw(f♯), und auf Y sind beide Seiten null. Wegen D′/D = b₀ ist ∇w(f) = w(f♯) ∈ 𝓜. Jedes Element von 𝓜 hat die Form w(f), also gilt ∇𝓜 ⊂ 𝓜.

**Urteil**: trägt.

## Kontrollpunkt 3: KJ und die Quotientenabbildung (10)

**hergeleitet (Prosa)**: Zu (9): Für h = q_zη gilt ∇h = q_zη′ + q_z′η + b₀h = q_zη′ − pη + b₀h = q_zη′ − κ(h). Bei 2 = 0 stimmt also (9).

Zu KJ: Aus κ(h) ∈ J folgt a_iκ(h) ∈ a_iJ ⊂ K′. Mit c_ih − a_iκ(h) ∈ K′ folgt c_ih ∈ K′ ∩ Z = 0, also h = 0.

Zu (10): Es gilt ∇(λh) = λ′h + λ∇h, und λ′h liegt für h ∈ 𝓜 ∩ H in 𝓜 ∩ J. Die Abbildung ist also F-linear. Sie ist injektiv: Aus ∇h ∈ J folgt κ(h) = ∇h − q_zη′ ∈ J, mit KJ also h = 0.

Zu (11): Wegen 𝓜 ∩ J ⊇ 𝓜 ∩ H gilt die rechte Ungleichung. Die Schranke r_w − r_H ≤ L − n folgt, weil 𝓜/(𝓜 ∩ H) injektiv in HP₂/H abbildet.

**Urteil**: trägt.

## Kontrollpunkt 4: H2 (§2.3, (12))

**hergeleitet (Prosa)**: E₀ liegt in J. Für f ∈ E₀ ∩ W ist a_if ∈ H, also a_i²f ∈ J. Der Quotient 𝒬₀/(𝒬₀ ∩ J) wird daher von a₁²E₀ und a₂²E₀ erzeugt. Beide Anteile faktorisieren über E₀/(E₀ ∩ W), und dieser Raum hat Dimension α. Das ergibt (12).

Wegen (8) gilt 𝓜 ⊂ 𝒬₀ und 𝓜 ∩ J = 𝓜 ∩ (𝒬₀ ∩ J). Also bildet 𝓜/(𝓜 ∩ J) injektiv in 𝒬₀/(𝒬₀ ∩ J) ab, und mit (10) folgt H2.

Zur Schranke für α: E₀ und T sind Unterräume von E, also gilt dim(E₀ ∩ T) ≥ N₀ + t − N und damit α ≤ N − t. Die Codimension von T in E ist höchstens die von W in H, also N − t ≤ v.

**Urteil**: trägt. Die Nebenschranke r_w ≤ 4α + 2v ist nur dann richtig, wenn man die Bedingung a_if ∈ W für jedes i getrennt stellt; so ist DK2 auch zu lesen. Sie wird nicht verwendet.

## Kontrollpunkt 5: Rückkehr (§3.1)

**hergeleitet (Prosa)**: Zu (15): Die Diagonalauswertung E₀³ → 𝒬₀ ist surjektiv, und ihr Kern enthält 𝒟₀.

Zu (16): Es gilt 𝓜 ⊂ 𝒬₀. Daher ist (𝒬₀ ∩ H) ∩ 𝓜 = 𝓜 ∩ H, und dim((𝒬₀ ∩ H) + 𝓜) = dim(𝒬₀ ∩ H) + r_w − r_H ≤ dim 𝒬₀. Außerdem gilt E₀ ⊂ 𝒬₀ ∩ H.

Zu den Kosten v: Auf E₀ ∩ W, einem Raum der Dimension N₀ − α, ist f ↦ [a_if] ∈ H/W eine lineare Abbildung. Die Bedingung a_if ∈ W kostet also höchstens v. Für f ∈ F_i liegt a_i²f = a_i(a_if) in H, weil a_if ∈ W.

Zum Kern: Der Kern von F_i → (𝒬₀ ∩ H)/E₀ besteht genau aus den f mit a_i²f ∈ E₀, ist also M_i.

Zu (17): Rang-Nullität und Einsetzen von (16) und (15) ergeben (17) Zeile für Zeile.

**Urteil**: trägt.

## Kontrollpunkt 6: Diagonaltripel (§3.2, (18))

**hergeleitet (Prosa)**: F(f) hat alle Komponenten in E₀. Die Diagonalrelation lautet 2a_i²f = 0. Damit liegt j(F(f)) in J³₀, und die Ω-Fehler sind null. Nach Kontrollpunkt 2 ist auch u_B|_Ω = 0. Die Abbildung f ↦ u_B(j(F(f)))|_Y faktorisiert über J³₀ und hat daher Rang höchstens q_Y. Nach diesem Abzug gilt F(f) ∈ 𝒟 ∩ E₀³ = 𝒟₀.

Auf Ω gilt w(F(f)) = (b₀²a_i² + b_i²)f = c_i²f (sympy, modulo 2). Auf Y sind beide Seiten null.

Zur Injektivität: Aus c_i²h = 0 folgt Stelle für Stelle c_ih = 0, mit der c-Paar-Injektivität also h = 0. Somit bildet f ↦ c_i²f den Raum M_i⁰ injektiv in 𝓜 ab.

Zu (19): r_w steht auf beiden Seiten mit Koeffizient eins und hebt sich korrekt auf.

**Urteil**: trägt.

## Kontrollpunkt 7: Fehlerkosten (§3.3, (21), (22))

**hergeleitet (Prosa)**: Zu den Dimensionen: Es gilt dim A₁₂ = N − dim E₀ = a_*, und dim(I₁ ∩ I₂) = r₁ + r₂ − EE, mit EE = dim(I₁ + I₂).

Zum Rang: Für konstante λ ist u_λ = λ₁u₁ + λ₂u₂, denn π ist F-linear. Das Bild von (x, y) ↦ λ₁x + λ₂y ist also u_λ(E) und hat Rang höchstens R.

Zum Kern: Aus λ₁x + λ₂y = 0 folgt y ∈ I₂ ∩ I₁. Die Projektion auf y ist injektiv, weil λ₁ ≠ 0. Das ergibt (21).

Zu (22): 2a_* − r₁^Ω − r₂^Ω ≤ 2R + r₁ + r₂ − 2EE + 2ν ≤ 4R − 2EE + 2ν, mit r_i^Ω ≥ r_i − ν und r_i ≤ R.

**offen**: (21) setzt voraus, dass R jeden gerichteten Rang auf E beschränkt, auch den einer Richtung mit λ₁λ₂ ≠ 0. Das ist die übernommene Konvention aus GA §0. Bezeichnet R in einer Quelle nur den Rang einer einzelnen festen Richtung, muss man (21) mit diesem λ lesen. Dann muss diese Richtung beide Koeffizienten ungleich null haben.

**Urteil**: trägt, unter der genannten Konvention.

## Kontrollpunkt 8: Zusammensetzung

**hergeleitet (Prosa)**: (20) habe ich in OG §6 nachgerechnet. Ich setze RET0 ein, also k ≤ N − a_* + 3α + v + q_Y, und erhalte

  δ_T ≤ N + 3α + v + q_Y + 2a_* − r₁^Ω − r₂^Ω ≤ N + 3α + v + q_Y + 4R − 2EE + 2ν.

Mit α ≤ N − t folgt RET-c, mit α ≤ v folgt RET-v. Die Schranke α ≤ N − t ≤ v steht in Kontrollpunkt 4.

**Urteil**: trägt.

## Was offen bleibt

**offen**: Die übernommenen Eingänge habe ich nicht geprüft, darunter T-17′, (Br), die Injektivität von Θ und die R-Konvention. Ebenfalls ungeprüft sind die nicht im Auftrag genannten Teile: §2.4, die Zeile SQ, das LP mit dem Zertifikat Z63 sowie §5 und §6. Bei SQ habe ich nur den Schritt dim(E₀ ∩ F^Ω) ≤ ℓ₀ überflogen; er folgt aus DK4, weil ψ = 0 auf E₀.
