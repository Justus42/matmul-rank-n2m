Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `chatgpt-gegenlesung-r43.md`

**übernommen (Quelle)** — ChatGPT hat `claudecode-606-char2.md` gegengelesen (Auftrag `auftrag-chatgpt-gegenlesung-r43.md`, Lesestand `aedfa6a`):
- **R43 trägt** in jeder Charakteristik. Eine direkte Elimination ohne LP ergibt die gewichtete Form (C1): 18m + 35v + 15g + 160e + 65h* + 20ν + 10R ≤ 83x. Daraus folgt 402m ≤ 83·R_K(⟨3,2,m⟩) über jedem Körper.
- **(D) trägt mit Korrektur.** Claudes Einwand gegen den rein diagonalen Restkern trägt nicht. Im vollständigen Dreieckszeugen erzwingt f₀ = 0 zusammen mit zwei Lifts und der c-Paar-Injektivität y = 0. Die alten Kappen der Restprofile gelten also, und es gilt δ_T ≤ min(h* + v + B, 2v + B, 2N) (C2). Die Kappen für s = 1 und s = 2 sind profilspezifisch und werden für B₁₀/B₁₁ und C₁₁ einzeln hergeleitet.
- **Der Ersatz von Q19 trägt** charakteristikfrei.
- **Das LP:** Die acht Optima stimmen (unabhängiger Zertifikatscheck). Zusätzlich gilt ohne R43 in Charakteristik 2 die Steigung 1806/373 aus C2 (C9). Die S4-Ecke ist kein echtes Profil: K39b (s ≥ 2 ⇒ v ≥ 3) und ein neuer affiner Schnitt C11 aus δ_T ≤ 2N − 1 schließen sie aus. Eine homogene Steigung über 402/83 folgt daraus nicht.
- Mitgeliefert ist ein Lean-Bauplan für 402/83 (R43, C8/C1, Rangbrücke aus Paket 14). Die Dreieckszeugen liegen dabei nicht auf dem kritischen Pfad.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- ChatGPTs Prüfskript (Anhang A) ausgeführt; die Ausgabe ist zeichengleich.
- **Elimination zu (C1):**
  - R43 mit κ ≤ B + D_EE − 2t gibt s ≤ 3B + 3D_EE − 5t + 4ν. Mit t ≥ s − B folgt 6s ≤ 8B + 3D_EE + 4ν.
  - Q19 gibt B ≤ 2g + 4d − ν − R, und es gilt D_EE ≤ 2R. Daraus folgt 3s ≤ 8g + 16d − 2ν − R.
  - Mit DIM2 (mal 3) folgt 9m ≤ 24x + 10g + 35d − 45e − 15h* − 10ν − 5R.
  - Verdoppeln und 2d = x − v − g − 2e − h* einsetzen gibt (C1). Stimmt.
- **Der Schritt y = 0 in §2.2:**
  - f₀ = (u₁(a₂y) + u₂(a₁y))|_Ω.
  - Beide Lifts von a₁a₂y ∈ J ergeben mit ψ(a_i y) = 0 die Gleichung u₁(a₂y)|_Ω − c₁a₂y = u₂(a₁y)|_Ω − c₂a₁y.
  - Bei 2 = 0 und f₀ = 0 folgt c₁a₂y + c₂a₁y = 0, mit a₁y, a₂y ∈ H. Die c-Paar-Injektivität gibt a₁y = a₂y = 0, also y = 0 (K35a). Stimmt.

**offen** — Nicht nachgerechnet:
- die Herleitung der Kappen 2v + B und 2N in §3.1;
- die profilspezifischen Kappen in §3.2 und §3.3;
- (C9) und (C10)/(C11);
- die Zuordnung der LP-Zeilen zu den Sätzen aus Paket 14.

Die Lean-Sätze sind nur aus dem Bericht übernommen. Für 402/83 liegen jetzt zwei Lesungen aus verschiedenen Familien vor (Claude Code als Autor, ChatGPT als Gegenleser). Die Formalisierung in Lean ist der nächste Schritt. Die Korrektur zu Claudes Einwand hebt den Befund in `pruefung-claudecode-606-char2.md` auf, demzufolge die alten Kappen bei C₁₁ fraglich sein könnten.
