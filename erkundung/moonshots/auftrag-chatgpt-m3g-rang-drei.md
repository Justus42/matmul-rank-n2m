Außerhalb der Stufen, ungeprüft, kein Status.

# M3g, Auftrag an ChatGPT (Dot): die Rang-drei-Terme im Typ 63 + 29 koppeln

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Nenne den Commit.

**Ein Ziel.** Nach M3f (`erkundung/moonshots/chatgpt-m3f-gesaettigt.md`) bleibt bei ⟨3,3,15⟩, Δ = 0: 92 = 21 · 3 + 29, höchstens ein gemischter Term mit Linksrang zwei, mindestens 28 mit Linksrang drei, höchstens zwei reine Abbildungen, fester Kern Θ(Q) der Dimension 24, fünf Restdimensionen. Koppel die Faktorisierungen der Rang-drei-Terme über mehrere rechte Richtungen v und schließe den Typ aus, oder benenne den Rest.

**Lage:** M3f §§1–4, M3e §§2–4, M3d (Methode, von Opus gegengelesen), `chatgpt-333-unter-16.md` §§1–2, (MM).

**Teilfragen:**
1. Für Rang-drei-Terme ist f_i(x) = v(L_i^{-1}x) linear in v. Was erzwingen die Bedingungen aus M3f §2 (d = 14: alle ψ_γ meiden S_v; d = 15: gemeinsamer Träger J_w), wenn man sie für zwei oder drei unabhängige v gleichzeitig verlangt?
2. Wie verträgt sich das mit dem beweglichen Zehnerraum R(v) und dem festen Kern Θ(Q)? Etwa: Ein Rang-drei-Term trägt bei v^⊥ genau zwei Zeilen in R(v); was folgt aus der Bilinearität in (p, v) für die 28 oder 29 Terme zusammen?
3. Falls nicht: der genaueste überlebende Typ.

**Erfolg:** Der Typ fällt, dann R(⟨3,3,15⟩) ≥ 93 relativ zu den Eingängen; oder ein klar benannter Rest.

**Nicht verfolgen:** Lean; m < 15; numerische Suche.

**Abbruchregel:** Bleibt nach Teilfrage 2 ein Fall stehen, benenne ihn und hör auf.

**Form:** Markdown-Datei `chatgpt-m3g-rang-drei.md`, wie gehabt (erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Tabelle zuerst, Belegarten, Lesestand, Autor OpenAI ChatGPT, dot assistant; genaue Modellversion nicht verifiziert).
