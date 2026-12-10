Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-basis-j.md` §2 durch Gemini 4 Neon (Gemini-App)

**übernommen (Quelle)** — Antwort von Gemini 4 Neon in der Gemini-App, 10.12.2026, von Justus in den Begleitchat kopiert; unverändert. Frage: Folgt aus dim ker E₂ = 1 die Injektivität von E₁? Angehängt war nur `chatgpt-a9-basis-j.md`.

---

Trägt. Aus dim ker E₂ = 1 (sogar schon aus dim ker E₂ < 3) folgt die Injektivität von E₁ charakteristikfrei und ohne Zusatzannahmen an a₀, a₁, a₂:
 * E₂(X_i L) = a_i E₁(L): Auf jedem Basistensor X_j ⊗ h ∈ P₁ ⊗_F H ist die Multiplikation mit X_i durch X_i (X_j ⊗ h) = (X_i X_j) ⊗ h ∈ P₂ ⊗_F H wohldefiniert. Die Auswertung ergibt E₂((X_i X_j) ⊗ h) = (a_i a_j) h = a_i (a_j h) = a_i E₁(X_j ⊗ h), weil die punktweise Multiplikation in F^44 kommutativ und assoziativ ist (für i ≠ j hängen weder X_i X_j = X_j X_i noch a_i a_j = a_j a_i von der Reihenfolge ab; für i = j ergibt X_i² ⊗ h gerade a_i² h = a_i (a_i h)). Da sowohl L ↦ E₂(X_i L) als auch L ↦ a_i E₁(L) F-linear sind, gilt E₂(X_i L) = a_i E₁(L) für alle L ∈ P₁ ⊗_F H. Aus L ∈ ker E₁ folgt damit unmittelbar X₀L, X₁L, X₂L ∈ ker E₂.
 * Formale lineare Unabhängigkeit von X₀L, X₁L, X₂L für L ≠ 0: Wähle eine F-Basis (h₀, h₁, h₂) von H und schreibe L = L₀ ⊗ h₀ + L₁ ⊗ h₁ + L₂ ⊗ h₂ mit L_l ∈ P₁ = F[X₀, X₁, X₂]₁. Wegen L ≠ 0 existiert ein Index l mit L_l ≠ 0. Eine F-lineare Relation c₀(X₀L) + c₁(X₁L) + c₂(X₂L) = 0 in P₂ ⊗_F H schreibt sich per Bilinearität als (c₀X₀ + c₁X₁ + c₂X₂)L = sum_k ((c₀X₀ + c₁X₁ + c₂X₂) L_k) ⊗ h_k = 0. Da (h₀, h₁, h₂) eine F-Basis von H ist, verschwindet jede Polynomkoordinate einzeln in P₂ ⊂ F[X₀, X₁, X₂], insbesondere also (c₀X₀ + c₁X₁ + c₂X₂) L_l = 0. Weil F ein Körper ist, ist F[X₀, X₁, X₂] in jeder Charakteristik nullteilerfrei; mit L_l ≠ 0 folgt c₀X₀ + c₁X₁ + c₂X₂ = 0 und wegen der formalen Unabhängigkeit der Unbestimmten X₀, X₁, X₂ (unabhängig von der Normierung a₀ = 1) schließlich c₀ = c₁ = c₂ = 0.
 * Schluss: Jedes L ∈ ker E₁ mit L ≠ 0 erzeugt drei F-linear unabhängige Elemente X₀L, X₁L, X₂L ∈ ker E₂, also dim ker E₂ ≥ 3, im Widerspruch zu dim ker E₂ = 1.
