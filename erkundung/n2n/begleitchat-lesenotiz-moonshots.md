Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: die beiden Moonshots vom 14.12.2026

Gelesen: `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` und `erkundung/n2n/chatgpt-moonshot-525.md` (beide ChatGPT, Lesestand `f1bb8151…`). Daneben der Bericht von Fable zur Gesamtlesung (PR #1183, beim Schreiben dieser Notiz noch nicht gemergt), soweit Justus ihn im Chat weitergegeben hat.

## 1. ⟨4,2,m⟩ für alle m ≥ 10

**Behauptung des Berichts.** R_K(⟨4,2,m⟩) ≥ 6m + 2 für jeden Körper und jedes m ≥ 10, relativ zu den Eingängen der Beweisfassung: Normalform und Yangs Gleichung (1), Sternabschätzung (S_t), Kopplung (C), Rückkehrspann (Gdim) mit (P_s), Matrixbüschel (MP, MPmix) und δ ≤ 1.

**Nachgerechnet, Schritt für Schritt, ohne Lücke:**

- (Z): 3ρ + 2δ ≤ m + 7 folgt aus (S) und h ≤ l + 3 mit l ≤ m + 1; j ≤ 2δ aus der Injektivität von (B₂, B₃): N_U → T². Daraus s ≥ (2m − 7 − 4δ)/3.
- (P5): Der Spann aller E_y x mit y ∈ D ist b⁻¹(𝒜 ⊙ b(D)) und enthält D (x = x₀); also dim U_* = dim(𝒜 ⊙ b(D)) − s ≥ 5 nach (P_s), sobald s ≥ 2.
- Lemma 1: Der Relationsraum {(v, w) ∈ V² : c₃v = c₂w} hat Dimension 2t − q, weil das Bild von (v, w) ↦ c₃v − c₂w genau L-Bild modulo I ist. Er enthält (g₂y, g₃y) für y ∈ D, und g₁ = 0 wegen f̄ᵢG₁ = 0. Damit p_* − (k − t) ≤ 2(2t − q). Mit (Qlo) folgt t ≥ 2ρ + 2δ − k + p_* − 6, mit k = ρ + j und p_* ≥ 5 also t ≥ ρ + 2δ − j − 1.
- δ = 0: j = 0, also D = N. Jede maximalrangige Richtung x hat ker F_x = D (Dimensionsvergleich); in einer Basis mit x als erster Sternrichtung ist der Defekt wieder null. (S_t) braucht nur den Maximalrang (das bestätigt auch Fable), l und h sind basisunabhängig, (C) ist symmetrisch in beliebigen Richtungspaaren. Also dim M_x ≤ 1 und G_x(D) ⊆ M_x. Drei maximalrangige Richtungen mit x₀ als Basis geben dim U_* ≤ 3. Widerspruch zu (P5).
- δ = 1, Lemma 2: T ⊆ K_C in beiden Fällen (beide Bᵢ ≠ 0 oder eines null, dann über MPmix). Also t ≤ ρ − 1, mit (SSj) j = 2, K_C = T, q = 2ρ − 3 und dabei sogar p_* = 5.
- δ = 1, Schluss: Eines der Cᵢ hat Rang ρ − 1; nach x₃ ↦ x₂ + λx₃ beide. (B₂, B₃): N_U → T² ist ein Isomorphismus, also jedes Bᵢ surjektiv auf T; CᵢAᵢBᵢ = 0 gibt Aᵢ(T) ⊆ ker Cᵢ = T. Dann fᵢ(M) ⊆ f₁(T) und f₁⁻¹(f₁(T)) = M = N_U ⊕ T, also U_* ⊆ M mit dim M = 3. Widerspruch zu (P5).

**Urteil des Begleitchats:** keine Lücke gefunden. Das Argument ist kurz, und es verbraucht nichts außer den Eingängen der Beweisfassung, die Fable gerade als „trägt“ gelesen hat.

**Reichweite, nachgerechnet.** Der Bericht beansprucht m ≥ 10, das Argument braucht aber nur s ≥ 2:

- δ = 0: s ≥ (2m − 7)/3 ≥ 2 schon ab m = 6. Der ganze Zweig δ = 0 fällt damit für alle m ≥ 6 auf einem zweiten Weg.
- δ = 1: s ≥ (2m − 11)/3, also s ≥ 2 ab m = 8. Für m = 8 und 9 ist das ein unabhängiger zweiter Beweis neben der Kette; für m = 6 und 7 bleibt der Fall s = 1 bei der Kette (kleine Kerne).

**Folge, wenn es trägt.** Mit B-034 (m = 4), dem Prosa-Beweis für m = 5 und der Kette für m = 6 bis 9 gälte Yang + 1 für ⟨4,2,m⟩ bei allen m ≥ 4, zusammen mit Strang 5 also für alle m ≥ n ≥ 4. Alles außer B-034 ist Prosa bzw. Lean in der Erkundung.

**Offen:** eine Gegenlesung durch ein anderes Modell als ChatGPT. Auftrag: `erkundung/n2n/auftrag-gegenlesung-n4-alle-m.md`.

## 2. ⟨5,2,5⟩ bei Länge 38

**Ergebnis des Berichts:** Teilresultat und Abbruch nach der Abbruchregel. Das Dreifachbüschel (MP3, MPmix3), die Dreifach-Defektbilanz (Def3), die Schranke (Kappa) und die Vernichtung (Tann) schließen 10 der 45 T-Profile aus. Mit Q (25 Profile, über (QS), jetzt auch von ChatGPT bestätigt) sind 35 von 82 Profilen ausgeschlossen, 47 bleiben (35 aus T, 12 aus V). R ≥ 39 ist nicht bewiesen.

**Nachgerechnet:**

- Die Gruppengrößen 20, 15, 10 und die ID-Zuordnung: Kappa entfernt 20, 34, 62 (T1), 24, 38, 66 (T2), 27, 41, 69 (T3), Tann zusätzlich 70. Alle IDs stimmen mit der Tabelle in `chatgpt-525-r38-sternprofile.md` überein; in T3 bleiben 13, 14, 28, 42, 55, 56.
- (S3), (HC), (Kappa): Arithmetik stimmt, auch dass bei e ≥ 1 Kappa nichts weiter entfernt.
- Das Modell (Ex) numerisch gebaut (δ = 1, 2, 3): l = 7, h = 16, 17, 18, Maximalrang 4, gemeinsamer Kern 0, δ wie verlangt. Es erfüllt also die abstrakten Bedingungen bei den Profilen 48, 52, 55.

**Einordnung.** (Ex) zeigt, dass Büschel und Defektbilanz allein T nicht schließen. Es fehlt eine Bedingung aus der Produktform selbst (Brent-Gleichungen, koordinatenweises Produkt), wie sie bei n = 4 die Rückkehridentität lieferte. In T ist aber D = 0, sodass (R) und (QS) dort nichts geben. Der Strang bleibt geparkt; ein nächster Versuch braucht ein neues Werkzeug, kein weiteres Büschel.

## Verbrauch

Zwei ChatGPT-Läufe im Abo, eine numerische Prüfung des Begleitchats; keine Bridge-Anfrage.
