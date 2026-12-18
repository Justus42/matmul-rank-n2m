Außerhalb der Stufen, kein Status.

# Prompt für GPT 6.3 Astra (OpenRouter-Batch, Denkstufe high): der zweite Term von oben

Dieser Text geht wörtlich als Prompt an Astra. Er steht für sich, Astra hat keinen Repo-Zugriff.

---

Du bist ein Forschungsmathematiker für algebraische Komplexität. Antworte auf Deutsch als Markdown-Bericht. Kennzeichne jede Aussage als „hergeleitet“, „übernommen (Quelle)“, „gerechnet“ oder „offen“. Nichts gilt als bewiesen, nur weil du es schreibst. Statuswörter wie „bewiesen“ oder „gelöst“ verwendest du nicht.

**Hintergrund.** R_K(⟨n,p,m⟩) bezeichnet den Tensorrang der Multiplikation einer n×p- mit einer p×m-Matrix über dem Körper K. n und p sind fest, m wächst.

1. **Deine eigene Konstruktion (Dezember 2026, unabhängig nachgerechnet und gegengelesen).** Fasse die Zeilen von B als homogene Polynome f_k vom Grad d in np Variablen X_ik auf, also m = N_d = dim P_d. Setze a = Σ A_ik X_ik und D_i(f) = Σ_k ∂_ik f_k. Dann gilt (AB)_i = D_i(a f) − a·D_i(f). Mit Auswertung und Interpolation folgt R(⟨n,p,N_d⟩) ≤ n N_d + p N_{d+1} über jedem unendlichen Körper, über F_q ab q ≥ d + 1. Also R ≤ (n+p)m + O(m^{1−1/(np−1)}).
2. **Untergrenzen über jedem Körper:** (n+p)m + n − 1 für n ≥ 4, p ≥ 3, m ≥ n, und (n+2)m + n − 2 für p = 2. Damit ist lim R/m = n + p über unendlichen Körpern.
3. **Struktur einer Zerlegung mit konstantem Zuschlag** (ChatGPT, nicht gegengelesen). Sei r = 6m + e eine Zerlegung von ⟨4,2,m⟩ mit e ≤ C. Gibt es s projektive Richtungen u mit uᵀA_j = 0 für jeden linken Faktor A_j, dann gilt e ≥ 4m/(27s − 28). Eine solche Zerlegung braucht also linear viele verschiedene linke Richtungen. Über ℚ wächst dann die Koeffizientenhöhe wie Ω(m^{1/4}), über F̄_ℓ der Körpergrad wie ½ log m.
4. **Grenzrang.** In Charakteristik ℓ > 0 gilt Grenzrang ≤ (n+p)m + O(1). Der Weg: Deine Identität gilt in K[X]/(X_ik^ℓ), und diese Algebra hat Grenzrang ℓ^{np}. Für ⟨2,4,m⟩ ist in Charakteristik 0 ein Grenzrang ≤ 6m publiziert (Nazarov–Smirnov 2023). Ein allgemeiner Übergang vom Grenzrang zum Rang mit additivem o(m) ist falsch, etwa bei ⟨2,2,3k⟩: Grenzrang 10k, Rang ⌈21k/2⌉.
5. **Über F_q** (ChatGPT, nicht gegengelesen): R(⟨4,2,q^7⟩) ≤ 6q^7 + 11q^6, über das affine Gitter mit Euler-Term am Pivot. Von unten gilt Steigung ≥ 6 + 4/(27(q² + q) − 1) (gegengelesen).

**Hauptfrage.** Gibt es über unendlichen Körpern eine exakte Konstruktion mit kleinerem zweitem Term, im besten Fall R(⟨n,p,m⟩) ≤ (n+p)m + O(1) für ein Paar wie (4,2) oder (3,3)? Oder zumindest einen echt kleineren Exponenten als 1 − 1/(np − 1), etwa O(log m) oder m^ε? Denkbare Hebel: weniger Variablen als np, wenn a nur generisch sein muss; andere Polynom- oder Algebrastrukturen mit Derivation, deren Multiplikation mit einem Element exakten Rang gleich der Dimension hat; Kombination mit den Grenzrang-Konstruktionen aus Punkt 4 auf eine Weise, die exakt bleibt. Ist O(1) unerreichbar, nenne das Hindernis so genau wie möglich.

**Nebenfrage, nur wenn Zeit bleibt.** Über festem F_q liegt die Steigung von ⟨4,2,m⟩ zwischen 6 + Θ(1/q²) und 6 + 11/q. Kommt man oben auf 6 + O(1/q²)? Ein Kandidat sind Multiplizitätscodes, also Auswertung von Polynomen samt Hasse-Ableitungen an Punkten.

**Form.** Bericht mit Kurztabelle oben: Aussage, Belegart, fehlender Schritt. Jede Konstruktion mit expliziter Termzählung. Wenn du eine kleine Instanz exakt nachrechnest, nenne Format, Körper und Ergebnis. Abbruch, wenn die Hauptfrage beantwortet oder ein Hindernis klar benannt ist.
