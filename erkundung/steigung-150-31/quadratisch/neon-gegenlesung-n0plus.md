Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von N0+ (`chatgpt-paarraumzeile.md` §2.2) durch Gemini 4 Neon (Gemini-App)

**übernommen (Quelle)** — Antwort von Gemini 4 Neon in der Gemini-App vom 11.12.2026, in drei Schritten. Justus hat sie in den Begleitchat kopiert; sie ist unverändert. Angehängt war die Gesamtdatei aus PZ und EV, gefragt wurde nach dem Drei-Schritte-Prompt des Begleitchats.

---

## Schritt 1

trägt

* Nach EV §1 gilt W = {h ∈ H : a₁h, a₂h ∈ H} ⊆ H, also c₁W + c₂W ⊆ c₁H + c₂H = Z_H.
* Für h₁, h₂ ∈ H liegt j = (-a₁h₁ - a₂h₂, h₁, h₂) in J³₀ ⊆ J³; nach EV (4) ist Θ(j) = b₀(-a₁h₁ - a₂h₂) + b₁h₁ + b₂h₂ = c₁h₁ + c₂h₂, also Z_H ⊆ Θ(J³₀) ⊆ Θ(J³).
* Nach EV §1 gilt U_S = S ∩ U ⊆ K′ ∩ F^Ω ⊆ K′.
* Alle Räume liegen im selben Umgebungsraum V = F^r; wegen c_i|_Y = 0 und U = K′ ∩ F^Ω liegen c₁W + c₂W und U_S per Nullfortsetzung auf Y in F^Ω ⊆ V.
* Die Wahl zweier unabhängiger guter Richtungen als Koordinaten 1, 2 in EV §5.1 ist ein invertierbarer Basiswechsel in diesen beiden Richtungen bei festem b₀ und lässt H, W, K′, U_S, c₁H + c₂H sowie Θ(J³₀) unverändert.
* Aus K′ ⊕ Θ(J³) folgt Θ(J³) ∩ K′ = 0 und damit (c₁W + c₂W) ∩ U_S ⊆ Θ(J³) ∩ K′ = 0.

Hinweis: T7 (K′ ⊕ Θ(J³)) steht nicht in der Eingangsliste EV §5.1 (i)–(vi), gehört aber zum selben Rahmen (vgl. K′ ⊕ Z in EV §1); die in PZ §2.2 mitgenannte kombinierte c-Injektivität wird für diesen Disjunktheitsschritt noch nicht benötigt.

## Schritt 2

trägt

* Alle Elemente von c₁W + c₂W und U_S sind auf Ω getragen (c_i|_Y = 0, U_S ⊆ F^Ω). Da c₁ auf Ω überall ungleich null ist, ist Multiplikation mit c₁ auf F^Ω injektiv.
* Damit überträgt sich (c₁W + c₂W) ∩ U_S = 0 aus Schritt 1 direkt auf c₁(c₁W + c₂W) ∩ c₁U_S = (c₁²W + c₁c₂W) ∩ c₁U_S = 0; dieselbe Injektivität liefert exakt dim(c₁U_S) = dim(U_S) = u_S.
* Wegen X = 𝓜 + a₁𝓜 + c₁U_S (EV §5.2) liegt c₁U_S in X und damit in 𝒬 = X + c₂U_S + c₁V₃ + c₂V₃.
* Mit c₂U_S ⊆ X + c₂L₂ (EV (15)–(16)) gilt 𝒬 = 𝓜 + a₁𝓜 + c₁U_S + c₂L₂ + c₁V₃ + c₂V₃.
* In der Gesamtschranke 2(D_S − a″_S) + u_S + ζ + 3ν (EV (16) mit 1ν plus 2ν aus c₁V₃ + c₂V₃, also EV (19) / PZ (1)) stammt der Term u_S genau einmal aus c₁U_S; c₂U_S trägt nur über c₂L₂ höchstens ζ + ν bei.
* Aus (c₁²W + c₁c₂W) ⊕ c₁U_S ⊆ 𝒬 und dim(c₁²W + c₁c₂W) = 2s (EV §5.3) folgt 2s + u_S ≤ dim 𝒬 ≤ 2(D_S − a″_S) + u_S + ζ + 3ν.
* Das Kürzen von u_S ist exakt und kein Doppelabzug: Äquivalent injiziert c₁²W + c₁c₂W in 𝒬 / c₁U_S, das von 𝓜, a₁𝓜, c₂L₂, c₁V₃, c₂V₃ mit Gesamtdimension höchstens 2(D_S − a″_S) + ζ + 3ν erzeugt wird.

## Schritt 3

trägt

* Aus Schritt 2 folgt 2s + u_S ≤ 2(D_S − a″_S) + u_S + ζ + 3ν, wobei dim(c₁²W + c₁c₂W) = 2s aus EV §5.3 und dim(c₁U_S) = u_S aus der Injektivität der Multiplikation mit c₁ auf Ω stammt.
* Subtraktion von u_S auf beiden Seiten ergibt 2s ≤ 2D_S − 2a″_S + ζ + 3ν.
* Einsetzen von ζ = D_S − B − R (EV (9)) liefert 2s ≤ 3D_S − B − R − 2a″_S + 3ν.
* Umstellen ergibt exakt N0+: 2s + B + R + 2a″_S ≤ 3D_S + 3ν (PZ §2.2).
* Die gesamte Ableitung bleibt charakteristikfrei (keine Division durch 2, keine Symmetrisierung) und im gemeinsamen Rahmen von EV §5.1, ergänzt um den Rahmeneingang T7 (K′ ⊕ Θ(J³)).

Gesamturteil: trägt — die Verschärfung N0+ in PZ §2.1–2.2 folgt schlüssig, ohne Doppelabzug und charakteristikfrei aus EV §5.1–5.3 zusammen mit T7.
