Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-22 (m = 10, Fall 1: drei Haushalte)

Gegenstand: `chatgpt-22-m10-fall1-haushalte.md` (ChatGPT-Chat, Auftrag vom Chat außerhalb des Projekts, Lesestand main `bb65a32`). Von Hand gelesen am 03.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In den nachgerechneten Schritten habe ich keinen Fehler gefunden. Kein Haushalt wird ausgeschlossen. Der Text liefert neue Schranken, drei bedingte Ausschlüsse bei lauter eindimensionalen Fasern und eine konstante Fassung des Suchsystems.

## Nachgerechnet

- **(22.1) bis (22.3).**
  - Auf einer Geraden L durch P gilt F_{2,u}|L = ℓ G. Daraus folgt dF(P)(X) = ℓ(P) G(X) + G(P) ℓ(X), also stimmt (22.1) auf L mit G überein.
  - Die Zusatzspalte ½(ℓ(B)G(A) − ℓ(A)G(B)) habe ich in die Summe über i < j umgeformt. Sie ist bilinear in (u, n), für festes P also eine lineare Funktion von u ⊗ n.
  - Wegen n(P) = 0 liegt u ⊗ n in F³ ⊗ P^⊥, einem Raum der Dimension 6. Daraus folgt die Schranke 6.
  - Ist κ₀(P) ≠ 0, so gilt κ₀,u|L = ℓ′ℓG − ℓℓ′G = 0, also u ⊥ κ₀(P). Daraus folgt die Schranke 4.
  - (22.3) folgt auf dieselbe Weise mit u ∈ E_P.
- **(22.4).** Der Koeffizientenblock ist eine untere Dreiecksmatrix mit Diagonale (1, 1, −1), seine Determinante ist −1.
- **(22.5) bis (22.8).**
  - Teilerfremdheit: rP_{2−g} + sP_{2−g} hat die Dimension 6 − 2g. Das ist die Dimension der binären Formen vom Grad 5 − 2g. Daraus folgen die Vandermonde-Schranke 7 − 2g und für g = 0 der Rang 6, also dim W_L ≥ 9.
  - (22.5) habe ich nur über die Erzeugung W = JP₁ und die Ersetzung von j*ℓ, j*ℓ′ durch F₂, F′₂ nachvollzogen.
- **Bedingte Ausschlüsse A und B und der Zusatz bei Rang zwei (§1.3).**
  - Gleiche Klasse auf derselben Geraden ist ausgeschlossen. Bei rk κ₀ = 3 trägt eine Klasse höchstens drei Geraden.
  - Vereinigungen: 3m − C(m,2) ≥ 2m, also mindestens 22 Punkte bei Σd_P = 19.
  - B: drei Geraden mit je 9 Punkten bräuchten 24 Punkte. Bei zwei solchen Geraden bleiben höchstens 2 freie Punkte mit je 2 Inzidenzen, dazu P* mit 3. Das gibt höchstens 5, nötig wären 9.
  - Zusatz: m = 4, 5 bei Kapazität 2 ergibt 20 > 19.
  - Bei B nutzt der Text (17.6) richtig: Hat die Restriktion Rang 2, so ist dim D_L ≤ 1.
- **Ganzzahlbeispiel (§1.3)** mit `python3 -I -B` nachgezählt: 11 Blöcke, 33 Paare, alle verschieden, Punktgrade (4,3,3,3,4,4,4,3,3,2) wie angegeben. Es zeigt nur, dass reine Kapazitätszählung bei zweidimensionalen Fasern nicht mehr reicht.
- **(22.13)** aus den drei Gleichungen (R₀+zR₁)X = 0, (R₀+zR₁)(C₁+2zC₂) = q − zp und (R₀+zR₁)C₂ = −p koeffizientenweise nachgerechnet. Die Einträge R₁C₁ = p und R₁C₀ = −q sind konsistent mit R₀C₂ + R₁C₁ = 0.
- **(22.15).** Zwei Hyperebenen diag(θ)K und diag(η)K in F^{I_P} sind gleich oder spannen den ganzen Raum. Gleich sind sie genau dann, wenn θ : η auf supp λ_P konstant ist.
  - Die Schranke 2 für die Vereinigung folgt wie in C17 §3.3 aus der Kerndimension 3t − 22 = 2.
- **(22.16), (22.17).**
  - (φ_j X_j(h))_j steht senkrecht auf {1, τ}, ist also proportional zu λ.
  - Die j*-Werte bilden eine Linearform G_v. Die Differenzen F_{2,v} − ℓG_v sind Quadriken mit drei Nullstellen und verschwinden daher. Also gilt v ∈ D_{L_φ}.
- **(22.18), (22.19).**
  - ℱ_ω verschwindet auf n_ω·P₁(L_φ), ist nicht null und daher proportional zur Auswertung in X_ω = L_φ ∩ L_ω.
  - Mit der Lagrangeform f_X folgt (22.19), also E_φ = F u_ω.
  - Der Faktorfilter bei rk κ₀ = 3 stimmt: L_φ und L_ω sind Faktoren derselben Kubik.

## Nicht nachgerechnet

- Das konstante Modell (22.9) bis (22.12) habe ich nur in der Struktur gelesen: Substitution (s,t′) = (−B₀, A₀), Rang 2d und Auswertungsisomorphismus. Die Koeffizientengleichungen (22.12) für die dritte und vierte Brent-Gruppe sind nicht im Einzelnen nachgerechnet.
- §3.2 und die Formel für R₀, R₁ in §3.4 sind aus (17.8) übernommen und nicht neu gerechnet.
- Die Suchlisten §1.5, §2.5 und §3.4 habe ich nicht auf Vollständigkeit geprüft.

## Hinweise

- **Korrektur zu meinem Auftrag.** Ich hatte den dünnen Kernfilter pauschal mit |I_*| ≤ 2 angegeben. Nach C17 §3.3 ist die Schranke im Haushalt t = 9 aber 5, im Zweig dim(im ρ / V) = 1 ebenfalls 5. ChatGPTs Präzisierung in §0.1 stimmt, der Fehler lag in meinem Auftrag und nicht in C17 selbst.
- **Grenze der Zählung.** Alle drei Ausschlüsse in §1.3 setzen voraus, dass jede Faser die Dimension 1 hat. Das Ganzzahlbeispiel zeigt: Sobald zweidimensionale Fasern vorkommen, braucht es die Moment- und Spektralgleichungen auf diesen Blöcken. Dort liegt der eigentliche offene Kern aller drei Haushalte.
- **Suchsystem.** Es hat 11 Ω-Zeilen, 19 Y-Dimensionen und dazu Quadriken. Ein erschöpfender Lauf ist auch über kleinen Körpern unrealistisch. Eine Rechnersuche wäre nur als gezielte Suche nach Gegenbeispielen in festen Inzidenzmustern sinnvoll.
