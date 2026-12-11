Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-paarraumzeile.md` (N0+ und 354/73)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Antwort ganz. Die Quelle `chatgpt-ecke-deltaA-vier.md` §5 habe ich nicht neu gelesen.

## Inhalt

**übernommen (Quelle)** — ChatGPT verschärft die Paarraumzeile N0 zu

N0+: 2s + B + R + 2a″_S ≤ 3D_S + 3ν,

also ohne den Summanden u_S auf der rechten Seite. Der Beweis ergänzt N0 um einen einzigen Schritt. Nach der Brent-Direktsumme T7 gilt (c₁W + c₂W) ∩ U_S = 0. Weil c₁ auf Ω injektiv ist, folgt (c₁²W + c₁c₂W) ∩ c₁U_S = 0. Der Raum 𝒬 aus (16)/(18) enthält beide, also die direkte Summe der Dimension 2s + u_S. In der oberen Schranke für dim 𝒬 kommt u_S schon vor, und es kürzt sich heraus.

Am Extremalprofil von 63/13 ist N0+ um 3m/13 verletzt. Das LP mit allen charakteristikfreien Zeilen der Grenzanalyse ohne GA §1.5 gibt mit N0+ die Untergrenze

**R(⟨3,2,m⟩) ≥ ⌈354m/73⌉,  354/73 ≈ 4,8493,**

charakteristikfrei. Das liegt über 63/13 ≈ 4,8462 und über 606/125 = 4,848 (nur bei 2 ≠ 0).

## Im Begleitchat nachgerechnet

**gerechnet (Programm)** — Ich habe das ganzzahlige duale Zertifikat aus §2.5 mit exakten Brüchen nachgerechnet (`begleitchat-zertifikat-n0plus.py`, liest die Zeilen aus dem Codeblock in Anhang A). Die gewichtete Summe der Gleichungen minus der Ungleichungen ergibt genau

73x − 140e − 55h* − 5a″_S mit der Konstante 18.

Daraus folgt 73x ≥ 18m + 140e + 55h* + 5a″_S, und mit x = 5r − 24m die Ungleichung 73r ≥ 354m. Das Zertifikat stimmt **unter den verwendeten Zeilen**. Kein LP-Löser ist dafür nötig.

**hergeleitet (Prosa)** — Der neue Schritt in §2.2 ist kurz und plausibel. Aber an genau drei Stellen hängt alles:

1. Folgt (c₁W + c₂W) ∩ U_S = 0 wirklich aus T7 und U_S ⊆ K′, im selben bewegten Rahmen wie N0?
2. Ist c₁ auf dem ganzen Raum (c₁W + c₂W) + U_S injektiv, nicht nur auf jedem Summanden einzeln? Nur dann überträgt sich die Disjunktheit nach Multiplikation mit c₁.
3. Liegt c₁U_S wirklich in 𝒬, und zählt die Schranke (1) es mit voller Dimension u_S? Wenn ja, ist der Abzug korrekt und kein Doppelabzug.

Das Zertifikat benutzt außer N0+ zwei Zeilen, die im alten 63/13-Zertifikat nicht vorkamen: `eps-nu-us` (ε ≤ ν + u_S) und `DS-u-us-ell0` (D_S ≤ u + u_S + ℓ₀). Beide stehen in der charakteristikfreien FULL-Tabelle der Grenzanalyse außerhalb von §1.5. Ob sie dort hergeleitet und gegengelesen sind, habe ich nicht geprüft.

## Offen

**offen** — Gegenlesung von §2.2 an den drei Stellen, dazu ein Abgleich der beiden zusätzlichen Zeilen mit ihren Quellen. Trägt alles, ist 354/73 eine neue charakteristikfreie Steigung über 63/13, und ein Lean-Paket wäre der nächste Schritt.
