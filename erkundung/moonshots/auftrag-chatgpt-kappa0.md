Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): eine obere Schranke für κ₀ bei ⟨n,2,m⟩

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Nenne den Commit.

**Ein Ziel.** Fable (`erkundung/moonshots/fable-yang-rkl.md`) führt eine Steigung über n + 2 für ⟨n,2,m⟩, n ≥ 5, auf eine einzige fehlende Ungleichung zurück:
- K_const = { t ∈ F^{n×m} : A_r^T t B_r^T ∈ F · I₂ für alle Terme r }, κ₀ = dim K_const;
- (R) r ≥ (n+2)m + (n−4)/(7n−4) · ((n−2)m − κ₀);
- gesucht: κ₀ ≤ (n−2−ε)m für Zerlegungen mit r nahe (n+2)m.

Bekannt ist nur κ₀ ≤ (n−1)(m−1) (K_const enthält keine Matrix vom Rang eins, Fable §4). Fable vermutet, dass ein Argument im Stil unserer S1-Normalform oder von (MM) hilft, kannte diese Werkzeuge aber nicht.

**Lage:**
- Fables Bericht, besonders §§3–4, §7 (zwei Wege) und die drei Relationen in Yangs Schreibweise am Ende von §3;
- Yang in der Nachlese `erkundung/moonshots/gemini-app-yang-rkl.md`;
- deine Werkzeuge: S1 `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`, (MM) `chatgpt-mehrschnitt-delta-eins.md`, und die Methode „ungekürztes Brent im Quotienten“ aus M3c/M3d (`erkundung/moonshots/chatgpt-m3d-restfaelle.md`).

**Teilfragen:**
1. Was erzwingt Brent zusammen mit der Termzahl r ≈ (n+2)m über K_const? Etwa: Wie viele Terme brauchen beidseitig Rang zwei (Fable §3, letzter Absatz), und was folgt daraus mit S1 (5) oder einem Quotienten wie in M3d?
2. Lässt sich eine Schranke κ₀ ≤ (n−2−ε)m für ein festes n (z. B. n = 5) zeigen, auch mit kleinem ε?
3. Falls nicht: ein Teilmodell nach Fable §7, zweiter Weg, oder der genaue Grund, warum die Werkzeuge nicht greifen.

**Erfolg:** eine Schranke für κ₀ mit linearem Abstand zu (n−2)m (dann folgt mit (R) eine Steigung über n + 2); oder ein klar benanntes Hindernis.

**Nicht verfolgen:** Lean; ⟨3,3,m⟩; numerische Suche.

**Abbruchregel:** Trägt Teilfrage 1 nicht über eine Konstante hinaus, benenne die Stelle und hör auf.

**Form:** Markdown-Datei `chatgpt-kappa0.md`, wie gehabt (erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Tabelle zuerst, Belegarten, Lesestand, Autor OpenAI ChatGPT, dot assistant; genaue Modellversion nicht verifiziert).
