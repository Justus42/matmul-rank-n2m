Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu PR 441 (GPT 6.2 Sol: Tupel (4,0,1,0,0,4,0) bei m = 11)

Gegenstand: `erkundung/sol-m11-zwei/herleitung.md` und `bericht.md` (Codex, GPT 6.2 Sol, Reasoning high, Prompt vom Chat), Stand des PR `53a09ee`, Quellstand main `3e676ff`. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** Kein Fehler gefunden. Laut Text entfallen beide Nullzweige t_all = 0, das Tupel bleibt offen. Es verbleiben die Profile (R, t_all, t_λ, ε_H, ρ) = (1,1,0,1,ρ) mit bewegter Rohnormale und (1,1,1,1,ρ) mit fester oder bewegter Rohnormale, jeweils ρ ∈ {1,2}. Die Rechnung stützt sich auf mehrere Eingänge, die ich nur gelesen habe (Liste unten). Eine unabhängige Zweitlesung steht aus.

## Fehler im Auftrag des Chats

Der Auftrag nannte das Repo nicht. Justus hat es nachgetragen.

Der Auftrag fragte, ob u_μ(H) = 0 im festen Block mit ε_H ≥ 1 verträglich ist. Die Antwort im Text: Ja, weil μ die spezielle Nullrichtung der Rohnormalen ist und nicht an die Stelle der generischen Richtung (1,T) treten darf. Eine Abkürzung gibt es dort also nicht.

## Nachgerechnet

- DIM1: x = v + g + 2d + 2e + h* = 6, also 5r = 270 und r = 54.
- Dimensionen: dim J = 11 aus J = HP₁ ⊕ G mit dim G = ρ − 1. dim K″ = 21 + 12 + 1 = 34. Die Koszul-Abbildung J³ → K′³ hat Kern H, also Rang 33 − 4 = 29 = 3·21 − 34.
- Richtungsabschluss („Rahmen“, dritter Absatz): Aus D_{a_γ}(H) = 0 folgen H_γ = H und D_{a_γ}(K′) = J. Ich habe die Komponentenrechnung mit den drei Koszul-Familien selbst ausgeführt. Sie gilt für jede Richtung, auch für spezielle. Vorausgesetzt ist, dass die Familien auf H ganz J³₀ erzeugen (h* = 0, Dimension 12).
- Kubische Kernbeschreibung für ρ ∈ {1,2}: Kerndimensionen 3ρ und 6ρ, Primitivität der Relationsspalten, Unabhängigkeit über dem Quotientenkörper, Unabhängigkeit modulo jeder Linearform D über die Zweierminoren. Folgerung: Kein x ≠ 0 in K′ wird von einer nichtnulligen affinen Linearform annulliert.
- Fester Block: Ausschluss von ε_H = 2 über einen Eigenvektor von m₀ in E. Bei ε_H = 1 die Schritte B(p) ≠ 0, t_λ = 1, 0 ≠ (m₀ − t_*)p ∈ L, p|_Y ≠ 0, H_e = C. Die Schranke 3ρ − 6 ≤ dim K₂(C) ≤ q_Y ≤ 2 gibt ρ ≤ 2.
- Bewegter Block: u_μ(H) = 0 widerspricht t_all = 1, also u_μ(H) = L. Dann L ∩ U = 0, u_λ|_H = φp, u_μ|_H = φv₀, ε_H = 1, ψ(C) = 0, H_e = C und wieder ρ ≤ 2.
- Nullzweige: Bei unabhängigen φ_i liegt der Träger von v₀ auf einer a-Faser, und der Schluss über δ mit c_δ|_I = 0, T7 und K35a trägt. Bei abhängigen φ_i ist die Fallunterscheidung ψ(C) ≠ 0 und ψ(C) = 0 vollständig. Im zweiten Fall gibt Q17 mit q_Y ≤ 1 die Schranke ρ ≤ 2, und die kubische Kernbeschreibung verbietet den Eigenvektor v₀.
- Verbleibende Zweige: dim K₂(C) = 0 bei ρ = 1 und = 1 bei ρ = 2. Höchstens zwei Richtungen δ mit D_{a_δ}(H) ≠ 0 (Rang-eins-Tensoren in einem Raum der Dimension ρ). Die Kopplung (m₀ − t_* + 1/b)p = (ℓ + τ₀)v₀ in der zweiten Tabellenzeile.

## Nur gelesen, nicht nachgerechnet

- Die Übertragung von (1)–(8) aus `erkundung/sol-m11/herleitung.md` auf g = 0, h* = 0, s = 0, samt den Eingängen aus C19, C20 und C21.
- D2*, L4, T7, T17, P1, P2, Q17 mit dem Y-Zeugen, R3 und das Trägerlemma aus C19 §2.2. Ich habe nur nachgesehen, dass sie so benutzt werden wie in der Vorlage.
- FE in der Form „c₁, c₂ sind auf einer a-Faser in Ω konstant“. Der Text nennt FE an dieser Stelle nur knapp. Die Vorlage benutzt dieselbe Aussage beim alten Tupel (3,0,1,0,1,4,1).
- Die Formel (c₁,c₂) = (Δ₁,Δ₂)/(A₀+zB₀)² für den bezüglich z konstanten Vertreter von δ.
- Den Absatz zur bezüglich z konstanten Eingabebasis von C und zum Y-Zeugen bei ρ = 2.

## Anmerkungen

- Die Marke K35a steht nicht in chatgpt-4, auf das der Text verweist. Dort steht K35, und K35a ist der Fall D = 1 (h ∈ J, h ≠ 0 ⇒ dim hP₁ = 3). Die Landkarte nennt als Fundstelle chatgpt-7. Die benutzte Aussage stimmt damit überein.
- „Damit p|_Y ≠ 0, und auch v₀|_Y ≠ 0“ im festen Block: Die zweite Aussage folgt nicht aus der ersten, sondern direkt aus dem Trägerlemma. Wäre v₀|_Y = 0, läge v₀ in L ∩ U und verschwände auf B_*. Das Ergebnis bleibt.
- Eigene Anmerkung, nicht weiterverfolgt: In der Tabellenzeile zur festen Rohnormale liegen p und m₀p in K′. Mit D_{m₀}(K′) = J folgt p ∈ J. Der Text nennt das nicht. Ob daraus mit der Herkunft von p als erstem Fehler ein Verbot folgt, ist offen.

## Formales

Der PR enthält genau die zwei beauftragten Dateien, beide mit Statuszeile. Titel und Zweigname enthalten keine Zahlen und kein Urteil. Die SHA-256 der Herleitung, der Vorlage, von chatgpt-15 und des Berichts habe ich neu berechnet. Sie stimmen mit dem Bericht und der PR-Beschreibung überein. Das Prüfskript aus dem Bericht habe ich nicht wiederholt, weil es den vorgemerkten Diff abfragt. Die Dateiliste habe ich stattdessen über die API gelesen.
