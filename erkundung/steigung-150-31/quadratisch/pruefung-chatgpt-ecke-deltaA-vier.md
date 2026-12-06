Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zur Ecke bei 402/83 und zur Schicht Δ_A = 4

Gegenstand: `chatgpt-ecke-deltaA-vier.md` (ChatGPT, Auftrag `../auftrag-chatgpt-ecke-deltaA-vier.md`). Vom Begleitchat abgelegt.

**übernommen (Quelle)** — Kernaussagen von ChatGPT:

- **Fables Steigungsprogramm.** Jede Zeile hat eine Fundstelle. Die vier Bezugswerte kommen exakt heraus. Die alte Ecke bei 402/83 ist rational bestätigt.
- **Die Schicht Δ_A = 4.** Hier gilt u = 2, d_Ω = q = 1, ν = 0. Fables Aussage „B + R ≤ 3“ stimmt nur für B₁₀ und B₁₁. E₁₁ hat in jeder Charakteristik acht voll gesättigte Hilfstupel.
- **K2** trägt, ohne Annahme an die Charakteristik.
- **Neu ist ein linearer Schnitt** aus dem gemeinsamen Paarraum 𝒟_S:
  - (N0): 2s + B + R + 2a″_S ≤ 3D_S + u_S + 3ν
  - (N1): 2s + B + 3R ≤ 3g + 4u_S + 3d_Ω + 3q + 3ν

  Zusammen mit der bestehenden Kette ergibt sich die Steigung **1647/340 ≈ 4,84412** über jedem Körper, auch ohne das Quadrikbudget LPQ. Zum Vergleich: 402/83 ≈ 4,84337. Die kleinen Profile der Schicht Δ_A = 4 schließt der Schnitt nicht. Alle 438 Hilfstupel in Charakteristik 2 bestehen ihn.

**hergeleitet (Prosa)** — Nachrechnung durch den Chat:

- **Die beiden Skripte** aus Anhang A und B liefen hier ohne Fehler.
  - **Anhang B** gibt eine zeichengleiche Ausgabe.
  - **Anhang A** gibt dieselben Optimalwerte und Primalpunkte für alle elf Modelle. Die dualen Multiplikatoren weichen bei vier Modellen ab, darunter dem neuen. Das Dual ist dort nicht eindeutig. Die Gleitkomma-Stütze aus HiGHS wählt je nach Version eine andere Basis. Jede Basis wird im Skript exakt geprüft, die `assert`-Zeilen liefen durch.
- **Das ganzzahlige Zertifikat (23)** ist symbolisch nachgerechnet. Die gewichtete Summe aus §5.5 ergibt genau 136x − 30m − 56v − 262e − 106h* − 26R. Mit x = 5r − 24m folgt 680r ≥ 3294m, also 1647m ≤ 340r.
- **Das alte Zertifikat (3)** ist ebenfalls exakt bestätigt.
- **Von Hand gelesen: §5.2 bis §5.3**, also (10) bis (19).
  - **Vorzeichen in (14):** Mit c₁ψ(h_f) = b₀f, c₂ψ(h_f) = b₀g_f − w_f und m(h_f) = a₁g_f − a₂f stimmt (14).
  - **Inklusion (15):** Jeder Summand liegt im angegebenen Raum.
    - δ(m, w) liegt in 𝓜, weil das globale Paar in 𝒟_S liegt.
    - b₀m liegt in 𝓜, weil m in U_S liegt und (m, 0) zu 𝒟_S gehört.
    - a₁w_f liegt in a₁𝓜.
  - **Lift (17):** Er folgt aus ψ(a₁h) = a₁ψ(h) + u₁(h)|_Ω − c₁h (Paket 14, `psi_liftH_eq`). Die vier ψ-Terme liegen nach Multiplikation mit c_i in 𝓜.
  - **Dimension 2s links in (18):** Sie folgt aus der c-Paar-Injektivität und daraus, dass c₁ auf Ω nicht verschwindet.

  Ich habe in diesen Schritten keinen Fehler gefunden.

**offen** — Drei Eingänge sind übernommen und vom Chat nicht unabhängig gelesen:

1. **Die S-Wertigkeit der ersten Fehler im bewegten Rahmen**, gerichtet und global (GR §0). Ohne sie bleibt nach ChatGPT nur 155/32.
2. **Zwei unabhängige gute Richtungen mit derselben Y-Rangschranke ν.** Sie werden für die Hebekosten (13) gebraucht. In Lean verlangt `GoodDirection` nur Dominanz gegenüber den Koordinatenrichtungen. Für einen Lean-Bau muss die zweite Richtung eigens hergestellt werden.
3. **a″_S ≥ R.**

Eine Gegenlesung durch eine andere Modellfamilie als ChatGPT steht aus. Gegenstand wären vor allem (8), (13) und (19).
