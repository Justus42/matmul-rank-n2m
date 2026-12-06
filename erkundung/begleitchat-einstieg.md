Außerhalb der Stufen, ungeprüft, kein Status.

# Einstieg für den Begleitchat: Begriffe, Gedankengang, Prüfpraxis (Stand 06.12.2026)

Ergänzt `begleitchat-uebergabe.md` (Regeln, Werkzeuge) und `lage-n2m.md` (Stand). Hier steht, was man zum **Lesen** der Mathe-Dateien braucht. Die Definitionen sind knapp gehalten. Maßgeblich sind die genannten Quelldateien, vor allem §0 von `char2-allgemein/chatgpt-restprofile-9-11.md` (Notation, Profilzahlen).

## 1. Der Gedankengang in fünf Sätzen

1. Gesucht ist R(⟨3,2,m⟩) ≥ 5m. Yang + 1, also 24m + 7 ≤ 5R, liefert für m = 9, 10, 11 genau 5m. Man nimmt also ein hypothetisches Verfahren der **kritischen Länge r = 5m − 1** an und führt es zum Widerspruch.
2. Ein solches Verfahren wird in einen generischen „bewegten Rahmen“ über F = k(z) gebracht (Normierungen SC/FE). Jedes Produkt t hat Faktoren α_t (3×2), β_t (2×m), γ_t (m×3). **Ω** sind die Stellen mit rk α_t = 2, **Y** die mit rk α_t = 1.
3. Aus Dimensionsgleichungen entsteht ein **Profil** (v,g,d,e,h*,n,s) aus Defektzahlen, Definitionen in Restprofile §0. Ganzzahlige Filter (Abzählskripte) lassen für m = 9–11 nur wenige **Restprofile** übrig: A₉, A₁₀, A₁₁, B₁₀, B₁₁, C₁₁, E₁₁. Jedes Profil zerfällt weiter in **Hilfstupel** (k_H, L, B, R, ν, u, …).
4. Jedes Restprofil wird mit algebraischen Werkzeugen (§2) einzeln ausgeschlossen, meist in Prosa durch ChatGPT. Danach kommen Gegenlesung und Lean.
5. Die Charakteristik 2 ist der harte Teil, weil man dort nicht durch 2 teilen kann. Die meisten Fälle für 2 ≠ 0 sind erledigt.

## 2. Begriffe

- **V = F^r**: Vektoren über den Produkten, Produkte von Vektoren koordinatenweise. a = (1, a₁, a₂) und b sind die Spalten der α_t als Vektoren in V; c_i = b_i − a_i b₀.
- **J, K′, S, C, H, V₀ = W, A, U**: Unterräume von V. K′ ist der Kern der Ausgabeabbildung, S = J·P₁, C = K′·P₁ (P_d sind Formen vom Grad d in a). Genaue Definitionen in Restprofile §0. **K35a**: Ein Nichtnullvektor in J hat drei unabhängige lineare Vielfache. Das ist das Standardwerkzeug gegen „Annullatoren“.
- **Θ**: bildet Syzygien J³₀ injektiv nach F^Ω ab. Injektivität von Θ ist der häufigste Schlussstein („… also Θ(·) = 0, also null“).
- **Brent-Fehler u_i, w_i, u_B, w_B**: Abweichungen in den gerichteten Brent-Identitäten; ψ ist der Fehler auf H (B = dim ψ(H)).
- **Split Flattening, Überschuss Δ_A** = Σ rk α_t − 6m = r + |Ω| − 6m ≥ 0. Formel: Δ_A = g + u + d_Ω + q. Bei Δ_A = 0 (A-Familie) ist alles gesättigt; das erfüllt aber auch Hopcroft–Kerr (`char2-fallA/suche/hk45.json`), also kein Widerspruch allein daraus.
- **Gram-Form** (nach Tomar): Π = I − Y_Aᵀ𝒫⁻¹X_A ist ein Idempotent vom Rang Δ_A. Es gilt β_sγ_ωα_s = δ_{sω}I₂ − U_ω M_sᵀ. Der **Paarraum** 𝒟 = {(f,w) ∈ K′×K′ : w|_Y = b₀f|_Y} hat Dimension 2u + ℓ₀ = Δ_A, und alle Brent-Fehlerpaare liegen darin. Bei kleinem Δ_A gibt es also nur 1–2 Fehlerrichtungen. Das hat E₁₁ (Δ_A = 1) und B₁₀/B₁₁ (Δ_A = 2) zu Fall gebracht. Fables (★) ist der Fall Δ_A = 0.
- **Annullatorverbot**: kein 0 ≠ f ∈ K′ mit D(a)f = 0 für eine Linearform D ≠ 0 (bei k_H ≥ 10; Restprofile (25), Beweis auch in `chatgpt-e11-deltaA-eins-gram.md` §5.1).
- **Diagonalkern** (Charakteristik 2): Fehlerfreie quadratische Relationen sind rein diagonal, (e₀,e₁,e₂) ∝ n_ω^[2] auf Ω mit n_ω = a_ω × b_ω. Ein Raum solcher Tripel hat Dimension ≤ 1, weil alle Nichtnullelemente invertierbare 3×3-Matrizen sind.
- **Ratio-Sättigung**: Ein Defektraum, der unter c_μ/c_λ invariant ist, zerfällt in Klassen mit konstantem Verhältnis (B₁₀/B₁₁-Datei §3).
- **A-Familie** (3,0,0,0,m−8,3,0), m = 9, 10, 11; **Fall A** = A₉ in Charakteristik 2.
  - **Fables Normalform** (`fable-char2/fable-char2-fallA-antwort.md`): zehn Ω-Stellen mit h_ω = λ_ω n_ω^[2]; die zehn Kubiken der Normalen haben vollen Rang.
  - **Blocksystem** (`chatgpt-a-familie-9-11.md` §3): 𝓥 der Dimension 2m − 1 zerfällt in Blöcke X_P über den Y-Punkten P. Je Block wirken zwei Operatoren T_P, N_P, und die Begleitmatrix muss diagonalisierbar sein.
  - **Astras Rangtest**: u_Ω ≤ m − 1. Bei Gleichheit gilt vollständige Inzidenz; für A₉ ist das ausgeschlossen. Offen ist die nichtinzidente Kopplung.

## 3. Prüfpraxis des Begleitchats (bisher)

- **Jedes Skript** einer Antwort wird ausgeführt und die Ausgabe mit dem Bericht verglichen (bisher immer identisch).
- Dazu ein oder zwei **tragende Schritte** von Hand nachgerechnet, meist Dimensionsformeln und der eigentliche Widerspruchsschluss. Den Rest nicht.
- Die Lesenotiz trennt sauber: „übernommen (Quelle)“ für das, was die Antwort sagt; „hergeleitet (Prosa)“ für das, was der Chat nachgerechnet hat; „offen“ für das, was nicht nachgerechnet ist. Behauptungen wie „scharf“ übernimmt die Notiz als Aussage der Quelle, nicht als eigenes Urteil.
- **Gegenlesung** immer durch eine andere Modellfamilie als der Autor: ChatGPT und Astra sind OpenAI, gegengelesen wird mit Antigravity (Gemini). Für Fable und Claude Code liest ein Nicht-Claude-Modell gegen.
- Was eine Antwort selbst als offen markiert, wird in Lagebild und Übergabe übernommen, nicht weggelassen. Ein Beispiel: B₁₀/B₁₁ sind nur bei Δ_A = 2 ausgeschlossen, nicht als ganze Profile.

## 4. Nützliche Dateien zum Einlesen, in dieser Reihenfolge

1. `char2-allgemein/chatgpt-restprofile-9-11.md` §0–§2 und §9: Notation, Profile, Abzählung.
2. `char2-allgemein/chatgpt-e11-deltaA-eins-gram.md` §1–§4: das kürzeste vollständige Ausschlussargument, die Gram-Form im Original.
3. `char2-allgemein/chatgpt-a-familie-9-11.md` §3: das Blocksystem.
4. `char2-allgemein/openrouter/astra-a-familie.md` §1: der Stand bei A₉.
5. Die Lesenotizen `char2-allgemein/pruefung-*.md` der letzten Tage zeigen Format und Tiefe der Kontrollen.
