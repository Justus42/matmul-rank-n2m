Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a11-operatorstarrheit.md` (Globale Operatorstarrheit III, A₁₁)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: der Text ganz. AF und GO nur, soweit sie hier zitiert werden. Kein Rechnerlauf.

## Inhalt

**übernommen (Quelle)** — ChatGPT, eigener Forschungsangriff. Im A₁₁-Frobeniusrahmen (L = 17, Charakteristik 2) wird der Zweig mit rationalem Rang eins der Ergänzungsmatrix ℓ ausgeschlossen, und zwar für alle u_Ω, ohne Spektralbudget, Q0/Q7 und A₉-Endsatz (Satz A11-R1). Der neue Hebel ist der Tangentensatz A11-3: An einem Punkt, an dem mindestens vier aktive Ω-Geraden zusammenlaufen, verschwindet das ganze Differential der Vektorquintik Δ = κ × X^[2]. Für den Rang-zwei-Typ mit u = 8 gibt es nur Filter (A11-5 bis A11-7), keinen Ausschluss. A₁₁ insgesamt bleibt offen.

## Im Begleitchat nachgerechnet

**hergeleitet (Prosa)** — Die Herleitungen in §2 und §3 tragen beim Nachrechnen, unter den Eingängen AF und A11-1:

- **κ ∉ F[X]₁R₀:** In l₂R₁ + l₁R₂ hebt sich der G-Teil auf, denn 2 l₁l₂ g₁* = 0 in Charakteristik 2. Es bleibt (κ, 0). Aus κ = g X^[2] folgte also eine lineare Syzygie l₂R₁ + l₁R₂ + gR₀ = 0, im Widerspruch zu AF (6). Ebenso gilt κ(v)·h = 2 l₁l₂ c(v) = 0 auf L. Die Charakteristik 2 wird hier zweimal gebraucht; der Text sagt das nur indirekt.
- **Δ(P) = 0:** Liegen u und w in ν^⊥, so liegt u × w in Fν (nicht ausgeartete Punktform). Zwei verschiedene aktive Geraden haben unabhängige ν, weil Frobenius auf Punkten injektiv ist.
- **A11-3:** Das Bild von dΔ_P liegt in (P^[2])^⊥, weil d(X^[2]) = 0 ist. Die Tangentenrichtung jeder Geraden geht nach F n_L^[2]. Über v ↦ P × v entsteht eine lineare Abbildung M von P^⊥ nach (P^[2])^⊥ mit M(z) ∈ F z^[2] an den Normalen.
  - Rang eins scheitert schon bei drei Geraden. Höchstens eine Richtung liegt im Kern, und zwei verschiedene ν können nicht in derselben Bildgeraden liegen.
  - Rang zwei scheitert bei vier Geraden: Das Kreuzverhältnis c erfüllt c² = c, ist also 0 oder 1. Bei drei Geraden ist Rang zwei möglich, daher die Schwelle vier.
  - Die Basis e₁^[2], e₂^[2] des Zielraums ist auch über einem nicht perfekten Körper unabhängig (Wurzeln im algebraischen Abschluss).
- **Büschelschranken:**
  - Sieben Normalen auf einer Geraden ergäben einen Rang von höchstens 4 + 5 = 9 < 10.
  - Zwei Sechsergeraden enthielten mindestens elf Normalen. Auf ihrer Vereinigung ist der Kubikrang 10 − 3 = 7, dazu höchstens ein Punkt außerhalb, zusammen höchstens 8.
  - Daher ist μ ≤ 6, und es gibt höchstens einen Sechserpunkt. Mindestens sechs Geraden laufen nicht durch ihn.
- **Zählung (A11-4):** Die Rechnung Σ(μ_P − 1) = 11 nutzt, dass sich zwei verschiedene projektive Geraden genau einmal schneiden. Die Ungleichung μ − 1 ≤ 2w gilt für μ = 2, 3, 4, 5, also ist Σw ≥ 6 > 5. Es folgt Δ|L = 0 auf sechs Geraden. Ein Polynom vom Grad fünf, das auf sechs verschiedenen Geraden verschwindet, ist null. Aus Δ = 0 folgt κ = g X^[2] mit einer polynomialen Linearform g, im Widerspruch zum ersten Punkt.

## Nicht nachgerechnet

**offen** — Die übrigen Stellen hat der Begleitchat nicht nachgerechnet:

- die Eingänge AF (6), (10)–(15), insbesondere die Unsichtbarkeit des unbenutzten Kanals;
- in A11-1 die Eindeutigkeit von g₁ und die Proportionalität der Quotientenklassen bei gleicher Rohgerade. Den Schritt über die alternierende Form habe ich nur auf Plausibilität gelesen. Er trägt den ganzen Satz, denn ohne „zwölf verschiedene aktive Geraden“ greift §3 nicht.
- A11-5 bis A11-7, insbesondere die Anwendung von GO (Q3) in A11-6.

Gegenlesung außerhalb der Claude-Familie steht aus. Der Autor ist ein OpenAI-Modell. Vorschlag: Gemini 4 Neon in der App, schrittweise.

## Einordnung

**hergeleitet (Prosa)** — A11-3 ist der erste Hebel in dieser Linie, der Vielfachheiten an Mehrfachpunkten für alle Geraden zugleich nutzt, weil er aus einer einzigen globalen Quintik kommt. Er hängt an der reinen Frobeniusrelation R₀ und an der linearen Ergänzungssyzygie (Rang eins). Für L = 18 und für Rang zwei trägt er laut Text nicht unverändert. Für A₉ hat er keine Wirkung. Ideensammlung: der Tangentensatz als Kandidat für A₁₀ mit L = 17, falls dort ebenfalls eine reine Kubik κ entsteht. Das ist offen.
