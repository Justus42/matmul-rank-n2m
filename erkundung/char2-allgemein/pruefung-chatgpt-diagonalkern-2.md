Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zum Diagonalkern, zweite Stufe

Gegenstand: `chatgpt-diagonalkern-2.md` (ChatGPT, Auftrag `auftrag-chatgpt-diagonalkern-2.md`, Lesestand `main` bei `46ce862`, SHA-256 der Datei beginnt mit `2a38082ce2035d10`). Von Justus übergeben, unverändert abgelegt.

**übernommen (Quelle)** — Urteil von ChatGPT:
- **Opus' Korrektur trägt:** ChatGPT bestätigt sie. K35a über F wird hier direkt hergeleitet, durch einmaliges Ableiten nach z auf dem Träger von h (a_i′ = c_i) und die c-Paar-Injektivität, in jeder Charakteristik. Opus' Trägerargument überträgt das auf Erweiterungen.
- **Neue Zeile in Charakteristik 2:**
  - RET-c: δ_T ≤ 4N − 3t + v + q_Y + 4R − 2EE + 2ν;
  - wegen N − t ≤ v folgt RET-v: δ_T ≤ N + 4v + q_Y + 4R − 2EE + 2ν.
- **Steigung:** Im GA-LP gibt RET-v allein über jedem Körper 63/13 ≈ 4,84615, mit dem kurzen Zertifikat 78x ≥ 18m + 5v + 150e + 60h* + 5a″_S + 5ℓ. Bisher stand dort 1347/278.
- **Mechanismus:**
  - H1: Der Raum des zweiten Fehlers 𝓜 = w(𝒟₀) ist unter der Verbindung ∇ = D⁻¹(D·)′ stabil, weil der fehlerfreie Eingaberaum konstant ist.
  - KJ: H → F^r/J, h ↦ [κ(h)] ist injektiv.
  - Daraus folgt (11): Der Rückkehrteil r_H = dim(𝓜 ∩ H) ist durch den Rest r_w − r_H beschränkt, mit (12) durch 2α.
  - Quadratische Rückkehr (§3): Für f mit a_i²f ∈ E₀ ist (a_i²f, f an Stelle i) ein Diagonaltripel mit zweitem Fehler c_i²f. Daraus folgt eine gemeinsame Rangrechnung, in der r_w auf beiden Seiten wegfällt.
- **Offen:** δ_T ≤ N, d, 2v, h* + v und damit 606/125 über jedem Körper. Am neuen LP-Punkt ist der zweite Fehler bereits null, der Engpass ist der normalentragende Kern selbst.

**hergeleitet (Prosa)** — Vom Chat nachgesehen, Schritt für Schritt auf Prosaebene:
- **(9):** Mit D′ = B₀ und q_z′ = −p gilt ∇h = b₀h − π(h) + q_zη′ = q_zη′ − κ(h). In Charakteristik 2 ist das (9). Stimmt.
- **KJ:** κ(h) ∈ J gibt a_iκ(h) ∈ a_iJ ⊂ K′, also c_ih ∈ K′ ∩ Z = 0. Stimmt.
- **(10), (11):** Der Leibniz-Zusatz λ′h liegt in 𝓜 ∩ H ⊂ J. Deshalb ist die Abbildung in den Quotienten 𝓜/(𝓜 ∩ J) F-linear und nach KJ injektiv. Stimmt.
- **(12) und H2:** E₀ ⊂ J. Für f ∈ E₀ ∩ W ist a_i²f ∈ J. Der Quotient 𝒬₀/(𝒬₀ ∩ J) wird also von a_i²·(E₀/(E₀ ∩ W)) erzeugt, mit Dimension höchstens 2α. Stimmt.
- **H1:** Die erste Hasse-Ableitung von (4) gibt wieder (4), weil (A_i²)^[1] = 0 in Charakteristik 2. Die Y-Bedingungen sind konstant. Also liegt f♯ in 𝒟₀, und (Dw(f))′ = Σ B_i²φ_i^[1] = Dw(f♯). Stimmt, unter dem schon von Opus gegengelesenen konstanten Eingaberaum (DK §3.2).
- **(16), (17), (19), RET0:**
  - (𝒬₀ ∩ H) + 𝓜 ⊂ 𝒬₀ und 𝓜 ∩ H = 𝓜 ∩ 𝒬₀ ∩ H geben (16).
  - dim F_i ≥ N₀ − α − v und dim 𝒬₀ ≤ 3N₀ − k geben (17).
  - Zusammen mit (18) fällt r_w weg, es folgt k ≤ N₀ + α + v + q_Y + r_H. Mit H2 ergibt das RET0.
  - Stimmt.
- **(18):** Das Tripel F(f) erfüllt die Diagonalrelation, weil a_0²a_i²f + a_i²f = 2a_i²f = 0 ist. Sein zweiter Fehler ist (b₀a_i + b_i)²f = c_i²f, als Quadrat in Charakteristik 2. Stimmt.
- **Übergang zu 𝒟 und RET-c, RET-v:**
  - Die Kostenrechnung (20) ist die von Opus geprüfte aus DK2.
  - Mit (21), (22) und α ≤ N − t ≤ v ergeben sich RET-c und RET-v genau.
  - Die neue Fehlerkappe (21), a_* ≤ R + r₁ + r₂ − EE, ist nicht nachgerechnet.
- **Skript aus Anhang A** in Claude Science neu ausgeführt: Ausgabe identisch mit Anhang B, einschließlich des unabhängigen Zertifikats für 78x.

**hergeleitet (Prosa)** — Einordnung:
- **Stand:** Die Prosa-Grenze über jedem Körper steigt in zwei Schritten am selben Tag, von 591/122 über 1347/278 auf 63/13 ≈ 4,8462. Bis zum ungeraden Wert 606/125 = 4,848 fehlen noch 0,0018.
- **Kritischste Stellen für eine Gegenlesung:**
  - H1, das Zusammenspiel von Hasse-Ableitung und konstantem Eingaberaum für die Ableitung erster Ordnung;
  - (18), ob F(f) mit den Kosten q_Y wirklich in 𝒟₀ liegt;
  - die neue Fehlerkappe (21).
- **Beim kurzen Zertifikat** ist N0 ein wesentlicher Eingang (§4). N0 stammt aus der GA und ist selbst Prosa.

**offen** — Nicht nachgelesen:
- §1.2: die neue Herleitung von K35a durch Ableiten. Sie ist plausibel; zu prüfen ist, ob l auf dem Träger als rationale Funktion identisch null ist.
- §2.4: Hasse-Ordnung vier.
- (SQ).
- §6.
