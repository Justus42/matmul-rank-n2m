Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Antwort von Claude Fable (`claude-fable-5-2`, Claude Console, Aufwand hoch) auf den Auftrag `erkundung/char2-allgemein/auftrag-fable-a9-interpolation.md`, geliefert im selben Verlauf nach dem Folgeauftrag „Liefere die Antwort“ (Denkzeit laut Console 36 Sekunden). Von Justus als Text übergeben; Formeln und Tabelle wie geliefert, nur die Tabelle der Bilanz in Markdown gesetzt.


A₉, Charakteristik 2, u_Ω = 7: der Relationenraum der gepaarten Zeilen als globale Struktur

hergeleitet (Prosa) — Ergebnis vorweg: Ein vollständiger Ausschluss von u_Ω = 7 ist nicht erreicht. Es gibt aber drei neue Aussagen, die für ρ = 1, 2, 3 gleich lauten und über jedem Körper der Charakteristik 2 gelten:

Die zehn Ω-Rahmen (a_L | b_L) liegen in einer Hyperebene von F^{3×2} (Satz A). Das Argument benutzt die Frobenius-Potenz n^[2] wesentlich.
Daraus folgt ein globaler Tensor Υ, der auf allen Y-Blöcken zugleich eine lineare Relation zwischen T_P und N_P festlegt (Satz B).
Die Eigenwerte β_t der Begleitmatrix müssen stark zusammenfallen: Σ_β δ_β ≥ 11 (Satz C). Bei 34 verschiedenen β_t entsteht ein Widerspruch.

Alles ist Handrechnung ohne Skript und braucht Gegenlesung.

## 1. Notation und Eingänge

übernommen (Quelle) — Notation wie Quelle C (1)–(3), (8). Verwendet werden:

Bz = (q, b₀q + p, b₀p) und Bv_L = (0, q_L, p_L) in Charakteristik 2 (C4);
D = ker B = Fk, und die Klassen [v_L] spannen V_∞/Fk (C (8));
q_L = λ_L a_L ⊗ ν_L, p_L = λ_L b_L ⊗ ν_L mit ν_L := n_L^[2] (Quelle D, gepaarte Zeilen);
höchstens vier Rohgeraden durch einen Punkt (Kubikbedingung);
pr_P V_∞ = X_P für jeden Block (C (16)).

hergeleitet (Prosa) — (16) habe ich in eigener Form nachgerechnet. Ein Funktional ξ∘π₀ mit Träger nur auf Blöcken einer Geraden G liefert nach Anwendung von A_{ℓ_G} das Nullfunktional ℓ_G·m auf 𝒱. Also läge ℓ_G·m in F·(X₀², X₁², X₂²), und daraus folgt m = 0.

hergeleitet (Prosa) — Weitere Bezeichnungen:

M_L := (a_L ; b_L) ∈ F^{2×3}, vom Rang 2, mit M_L n_L = 0.
U′ := span{(q_L, p_L)} ⊂ F^18, dim U′ = u_Ω = 7.
R := {μ ∈ F^Ω : Σ_L μ_L M_L ⊗ ν_L = 0}, mit λ_L in μ absorbiert; dim R = 3.
ẑ_L := z_L + b_{0,L} v_L. Aus (C4) folgt
$$B\hat z_L=(q_L,\,p_L,\,0),\qquad Bv_L=(0,\,q_L,\,p_L). \tag{F1}$$
## 2. Satz A: die zehn Rahmen liegen in einer Hyperebene

hergeleitet (Prosa) — Lemma 1. Kein μ ≠ 0 in R (auch über dem algebraischen Abschluss) hat Träger in einer Menge konkurrenter Geraden.

Trägergröße 1 oder 2: ν₁, ν₂ sind unabhängig, also M_L = 0, unmöglich.
Drei konkurrente Geraden: ν₃ = αν₁ + βν₂ mit αβ ≠ 0 gibt M₁ ∝ M₃. Das widerspricht den verschiedenen Kernen.
Vier konkurrente Geraden: Schreibe ν₃, ν₄ als Basis und ν₁, ν₂ darin. Die Relation gibt M₁ = u₁M₃ + w₁M₄ und M₂ = u₂M₃ + w₂M₄ mit u_i w_i ≠ 0. Wähle Koordinaten mit Schnittpunkt e₂, n₃ = (0,1,0), n₄ = (1,0,0). Dann ist M₃ᵀξ = (α(ξ), 0, γ(ξ)) und M₄ᵀξ = (0, α′(ξ), γ′(ξ)). Aus dem Kern von M₁ folgt α′ = cα mit c ≠ 0 und n_i ∝ (c w_i, u_i, 0). Also
$$\nu_i=u_i^2\,\nu_3+c^2w_i^2\,\nu_4\qquad(i=1,2). \tag{F2}$$

Einsetzen in Σ μ_i M_i ⊗ ν_i = 0 und Koeffizientenvergleich bei M₃ ⊗ ν₄ und M₄ ⊗ ν₃ ergibt mit X_i = μ_i u_i w_i:

$$w_1X_1+w_2X_2=0,\qquad u_1X_1+u_2X_2=0. \tag{F3}$$

Die Determinante w₁u₂ + w₂u₁ ist ungleich null, weil n₁ und n₂ verschieden sind. Also μ₁ = μ₂ = 0, Widerspruch.

hergeleitet (Prosa) — Hier trägt die Frobenius-Struktur. Ohne Quadrat, also mit ν = n, fallen die beiden Gleichungen (F3) zusammen, und solche Viererrelationen existieren. Fünf konkurrente Geraden verbietet die Kubikbedingung.

hergeleitet (Prosa) — Satz A. Für eine Linearform θ auf dem ν-Raum und μ ∈ R liegt (θ(ν_L) μ_L)_L in κ := {μ′ : Σ μ′_L M_L = 0}. Das gibt eine bilineare Abbildung

$$S_1\times R\to\kappa,\qquad \dim S_1=3,\ \dim R=3. \tag{F4}$$

Ein Nullteilerpaar θμ = 0 hieße: supp μ liegt in {L : θ(ν_L) = 0}. Über dem Abschluss ist θ(n^[2]) = (p·n)² mit p = θ^{[1/2]}. Das sind also die Geraden durch p, und Lemma 1 schließt den Fall aus. Nach dem Lemma von Hopf (nullteilerfreie bilineare Abbildung über algebraisch abgeschlossenem Körper: dim des Bildspanns ≥ 3 + 3 − 1) ist dim κ ≥ 5. Also

$$\boxed{\operatorname{rk}\{M_L\}_{L\in\Omega}\le 5,\qquad \exists\,G=(g_1,g_2)\neq0:\ g_1(a_L)+g_2(b_L)=0\ \ \forall L\in\Omega.} \tag{F5}$$

Allgemein gilt rk{M_L} ≤ u_Ω − 2, sobald R ≠ 0. Ränge ändern sich bei Körpererweiterung nicht.

hergeleitet (Prosa) — Lesarten von (F5):

Intrinsisch: Für X₀ = [g₁ g₂] ∈ F^{3×2} verschwinden alle zehn Rang-2-Erstfaktoren. Die Abbildung Y ↦ X₀Y wird also allein von Y-Summanden berechnet.
Auf jeder Geraden: Die binäre Form x·g₂(v_L(ξ)) + y·g₁(v_L(ξ)) hat keinen gemischten Term, ist also in Charakteristik 2 ein Quadrat.
Auf Y: ⟨G, A_t⟩ = g₁(P) + β_t g₂(P).
## 3. Satz B: ein globaler Tensor Υ bindet T_P und N_P

hergeleitet (Prosa) — Setze Λ(v) := g₁⌟π₀Tv + g₂⌟π₀Nv ∈ F³, wobei g⌟ den ersten Faktor von F³ ⊗ F³ kontrahiert. Nach (F1) und (F5) ist Λ(v_L) = λ_L(g₁(a_L) + g₂(b_L)) ν_L = 0, und Λ(k) = 0. Die v_L und k spannen V_∞, also verschwindet Λ auf V_∞ = ker π₀. Weil π₀ surjektiv ist, gibt es genau eine lineare Abbildung Υ: F³ ⊗ F³ → F³ mit Λ = Υ∘π₀. Mit Υ_P := Υ(P ⊗ ·) und G_P := σ(X_P) ⊆ (P^[2])^⊥ (σ = 00-Komponente, X_P ≅ G_P) folgt:

$$
\boxed{g_1(P)\,T_P+g_2(P)\,N_P=\Upsilon_P|_{G_P}\ \ \text{auf jedem Y-Block},\qquad
\Upsilon_{a_L}\nu_L=g_1(b_L)\,\nu_L\ \ \text{auf jeder Ω-Geraden}.} \tag{F6}
$$

hergeleitet (Prosa) — Folgerungen:

Jedes G_P ist Υ_P-invariant, und Υ_P hängt linear von P ab.
An einem Zweierblock ist P^[2] Links-Eigenvektor von Υ_P.
An einem Einerblock ist g_P Eigenvektor von Υ_P mit Eigenwert g₁(P)(β+β′) + g₂(P)ββ′.
Auf Ω ist ν_L Eigenvektor von Υ_{a_L}.

Die 27 + 6 Parameter von (Υ, G) ersetzen so einen Teil der freien Blockoperatoren im Interpolationsproblem (II) der Quelle D und in C §2.6, §3.5.

hergeleitet (Prosa) — Analog verschwindet Λ₁^ξ(w) := (y g₁ + x g₂)⌟π₀w + y g₂⌟π₀Tw auf ker π₀M(ξ), sobald rk π₀M(ξ) = 9. Die Kontrolle auf w = x v_L + y ẑ_L gibt y²(g₁⌟q + g₂⌟p) + 2xy g₂⌟q = 0. Das liefert eine von ξ abhängige zweite Familie Υ′^{(ξ)}.

offen — Ob Υ für zulässige Daten entartet sein kann, ist nicht geklärt. Der Fall Υ_P = ℓ(P)·id lässt jedes G_P invariant und macht g₁T_P + g₂N_P skalar.

## 4. Satz C: erzwungene Eigenwert-Koinzidenzen

hergeleitet (Prosa) — Für ξ = (x, y) ≠ 0 setze

$$
w_L(\xi)=x\,v_L+y\,\hat z_L,\qquad \mathcal K(\xi)=\operatorname{span}\{w_L(\xi)\}+Fk,\qquad
Bw_L(\xi)=(yq_L,\ xq_L+yp_L,\ xp_L). \tag{F7}
$$

Die Abbildung ι_ξ: (q, p) ↦ (yq, xq + yp, xp) ist injektiv. Also ist dim 𝒦(ξ) = 8 für jedes ξ. Aus (F1) folgt π₀M(ξ) w_L(ξ) = x²y(q+q) + xy²(p+p) = 0, also

$$M(\xi)\,\mathcal K(\xi)\subseteq V_\infty\qquad\text{für alle }\xi. \tag{F8}$$

hergeleitet (Prosa) — Sei β ein Eigenwert der Begleitmatrix mit Vielfachheit m_β. Dann ist E_β := ker M(β,1) = span{z_s : β_s = β}. Setze Π_β := span{(q_s, p_s) : β_s = β} und δ_β := 9 − rk π₀M(β,1).

Dimension des Schnitts. dim(V_∞ + im M(β,1)) = 17 − δ_β, also dim(V_∞ ∩ im M(β,1)) = 8 − m_β + δ_β. Mit (F8) folgt dim(𝒦(β,1) ∩ E_β) ≥ m_β − δ_β.
Übergang zu den gepaarten Zeilen. Für e = Σ ε_s z_s in diesem Schnitt ist Be = ι_{(β,1)}(Σ ε_s(q_s, p_s)) ∈ ι(U′). Also liegt Σ ε_s(q_s, p_s) in U′ ∩ Π_β. Der Kern von E_β → Π_β ist E_β ∩ Fk.

Daraus:

$$\dim\Pi_\beta-\dim(\Pi_\beta\cap U')\le\delta_\beta. \tag{F9}$$

hergeleitet (Prosa) — Die 34 gepaarten Y-Zeilen spannen F^18. Denn (v, w) ↦ (π₀v, π₀w + π₀Tv) ist auf 𝒱² surjektiv und schickt (z_s, β_s z_s) auf (q_s, p_s). Mit dim U′ = 7 und (F9) folgt

$$\boxed{\sum_{\beta}\delta_\beta\ \ge\ 18-7=11.} \tag{F10}$$

hergeleitet (Prosa) — Schranke für δ_β. Die Links-Eigenfunktionale zu β auf den Blöcken einer Geraden G bleiben nach (16) auf V_∞ unabhängig. Also

$$\delta_\beta\le m_\beta-\max_G m_{\beta,G}. \tag{F11}$$

Insbesondere ist δ_β = 0, wenn m_β ≤ 2 ist oder alle β-Blöcke kollinear liegen. Sonst ist δ_β ≤ m_β − 2.

hergeleitet (Prosa) — Folgerungen aus (F10) und (F11):

Sind alle 34 Werte β_t verschieden, entsteht ein Widerspruch. Der generische Spektralfall von u_Ω = 7 ist damit für alle ρ zugleich ausgeschlossen.
Allgemein ist Σ_{m_β≥3}(m_β − 2) ≥ 11. Es gibt also höchstens 22 verschiedene β-Werte.
Jede beitragende Klasse hat mindestens drei nicht kollineare Y-Stellen.
δ_β > 0 heißt: Es gibt χ ≠ 0 in (F⁹)* mit χ(βq_u + p_u) = 0 für alle Y-Stellen u mit β_u ≠ β, und auch für alle Ω-Stellen mit b₀ ≠ β.

Die Klasse β_t ist intrinsisch: (1 : β_t) ist der rechte Faktor des Rang-1-Erstfaktors A_t = P ⊗ (1, β_t), bis auf die gemeinsame innere PGL₂.

## 5. Nebenwerkzeug: die Kubik Ψ_L

hergeleitet (Prosa) — Ψ_L(ξ) := M(ξ) w_L(ξ) ∈ V_∞ ist kubisch in ξ. Für μ ∈ R mit Σ μ_L v_L = c·k und Σ μ_L ẑ_L = c′·k gilt

$$\sum_L\mu_L\Psi_L(\xi)=(cx+c'y)\,K_2(\xi). \tag{F12}$$

Auf einer regulären nichtdefekten Geraden ist Ψ_L(ξ) = f_L(ξ)·p_{∞,L}² ⊗ ν_L. Dabei ist f_L die binäre Kubik mit den drei Markierungsparametern als Nullstellen und p_∞ = L ∩ {X₀ = 0}. Denn U_L ist dort A-invariant und U_L ∩ V_∞ eindimensional.

hergeleitet (Prosa) — Blockweise gibt (F12) an jedem P ∉ K die Gleichung Σ_{L∋P} μ_L ξ′{L,P} ⊗ pr_P z_L = 0 in F² ⊗ X_P, wobei ξ′{L,P} der Parameter von P auf L ist. Tragen genau drei Geraden aus supp μ an einem Zweierblock eine Markierung, so hat P auf allen dreien denselben Parameter. Diese Parameterkopplung ist schärfer als die Markierungszählung der Quellen.

## 6. Einschätzung zur Realisierbarkeit

offen — Ich vermute weiter, dass u_Ω = 7 nicht realisierbar ist. Die drei Sätze verlangen gleichzeitig eine Rahmen-Hyperebene, Υ-invariante Fasern an allen Blöcken und elf Korang-Einheiten aus großen, nicht kollinearen β-Klassen. Einen Widerspruch daraus habe ich nicht. Ein Konstruktionsversuch müsste genau dort ansetzen: wenige β-Klassen mit m_β ≥ 3 auf nicht kollinearen Blöcken, und Υ so gewählt, dass die Zweierblockpunkte P^[2] als Links-Eigenvektor von Υ_P haben.

## 7. Bilanz
| Gegenstand | Befund | Marke |
|---|---|---|
| Idee | Der dreidimensionale Relationenraum R der gepaarten Ω-Zeilen wird als Produktstruktur (Rahmen × Frobenius-Normalen) behandelt und auf die Y-Seite zurückgezogen. | hergeleitet (Prosa) |
| Satz A (F5) | u_Ω = 7 erzwingt rk{(a_L \| b_L)} ≤ 5; keine Relation auf konkurrenten Geraden; nutzt n^[2] wesentlich. | hergeleitet (Prosa) |
| Satz B (F6) | Globaler Tensor Υ mit g₁(P)T_P + g₂(P)N_P = Υ_P auf G_P; ν_L Eigenvektor von Υ_{a_L}. | hergeleitet (Prosa) |
| Satz C (F10), (F11) | Σ_β δ_β ≥ 11; Fall mit 34 verschiedenen β_t für alle ρ ausgeschlossen. | hergeleitet (Prosa) |
| Vollständiger Ausschluss eines Zweigs | Nicht erreicht. | offen |

offen — Die Lücke liegt an drei Stellen:

(a) Es fehlt ein Argument, dass große nicht kollineare β-Klassen mit δ_β > 0 mit (F6) und der Kubikbedingung unverträglich sind. Naheliegend ist, das Funktional χ aus δ_β > 0 mit G zu kombinieren: Die Abbildung X ↦ X·((β,1)ᵀ ⊗ χ) würde dann nur von der β-Klasse berechnet.
(b) Es ist zu prüfen, ob die FE/SC-Voraussetzungen des Repos β-Koinzidenzen über verschiedene Blöcke hinweg bereits einschränken. Das kann ich aus den Auszügen nicht entscheiden.
(c) Der Fall rk{M_L} ≤ 4 und entartetes Υ sind nicht gesondert behandelt.

offen — Endliche Rechnungen, die die Idee prüfen:

Isoliertes Rahmenproblem. Zehn Rang-2-Matrizen M_L mit kubisch unisolventen Kernen und rk{M_L ⊗ n_L^[2]} = 7 über GF(4), GF(8). Kontrolle: Tritt rk{M_L} = 6 nie auf (Satz A)? Existieren Lösungen mit Rang ≤ 5 überhaupt?
Υ-Test je Y-Blocksystem. Lineares Gleichungssystem für Υ: G_P invariant unter Υ_P für alle Blöcke. Anwendbar auf Astras GF(16)-System und auf die GF(8)-Systeme mit mindestens zehn Punkten. Bleibt nur Υ_P = ℓ(P)·id, sind g₁T_P + g₂N_P skalar, und (II) wird ein kleines Polynomsystem.
Spektraltest. Für Kandidatendaten δ_β = 9 − rk π₀M(β,1) an allen Eigenwerten berechnen und (F10), (F11) prüfen.
Gegenlesung. Der Viererfall (F2)–(F3), die Hopf-Anwendung (F4), dim 𝒦(ξ) = 8 mit (F8) und die Benutzung von (16) in (F11).
