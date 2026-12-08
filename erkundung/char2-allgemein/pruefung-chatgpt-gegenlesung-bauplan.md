Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-gegenlesung-bauplan.md`

Gegenlesung von `bauplan-rueckkehrkette.md` §1 und §2 durch ChatGPT, Auftrag `auftrag-chatgpt-gegenlesung-bauplan.md`. Abgelegt unverändert (SHA-256 beginnt mit `408942de7ae2a012`), Lesestand `640334a`. Keine Rechnungen.

## Ergebnis

**übernommen (Quelle)** —
1. **Teilfrage 1, Konstanz ohne Skalenerweiterung: trägt.** Schnittstelle für Lean ist (B1): q_z ξ ∈ E₀ genau dann, wenn es Liftzeugen η₁, η₂ gibt, sodass (ξ, η₁, η₂) das konstante System löst. Das System ist in §1.1 ausgeschrieben. F_Ω lässt sich durch die Wahl des Nenners je Stelle als Abbildung mit konstanter Matrix auf dem ganzen Eingaberaum definieren. Daraus folgt (B2): Mit q_z ξ ∈ E₀ liegt auch q_z ξ^[j] in E₀. Abgeleitet werden die Eingaben, nicht die Vektoren. Die Stellenprüfung (§1.2) findet keine Formel, die G₀ als Raum über dem Konstantenkörper braucht.
2. **Teilfrage 2, κ statt ∇: trägt.** q_z η′ ∈ J folgt direkt aus J = im q_z (B3). Damit gilt κ(w(f)) − w(f^♯) ∈ J punktweise (B4). Die Abbildung T(h) = [κ(h)] ist F-linear und nach KJ injektiv. Sie liefert nicht nur H2, sondern die ganze Abschätzung RET (11).
3. **Abgrenzung:** Die konstante Erweiterung bei der Richtungswahl in RET (21) ist eine andere Sache und bleibt. Die Ableitungsidentität vor H1 bleibt nötig, nur H1 als Aussage über Unterräume und die Leibnizregel entfallen.

## Nachgelesen

**hergeleitet (Prosa)** — Die Rechnung zu (B4) Zeile für Zeile: h′ = q_z η′ − pη wegen q_z′ = −p, und −pη + b₀h = −κ(h). Bei 2 = 0 fallen die Vorzeichen weg. Das Argument zu (12) mit A = E₀ ∩ W ist richtig.

## Einordnung

**hergeleitet (Prosa)** — Die Gegenlesung durch ein Nicht-Claude-Modell ist für §1 und §2 erfüllt. (B1) mit dem System aus §1.1 ist genau die Schnittstelle für Ziel 2 von Lean-Paket 21; (B3) bis (B5) sind die Vorlage für Paket C. §3 des Bauplans (𝒟′ statt 𝒟) ist durch Paket 20 schon in Lean umgesetzt.
