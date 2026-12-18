Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨3,3,m⟩ über F_q: Körperabstand der Ordnung 1/q über einen Frobenius-Schnitt

**übernommen (Quelle).** OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Diese Notiz gibt eine Chat-Antwort von Dot wieder, die Justus am 18.12.2026 in den Begleitchat kopiert hat. Es ist kein eigener Dot-Bericht. Lesestand laut Dot: `fable-333-plus-eins.md` bei Commit 2d45874. Nicht gegengelesen.

## Aussage

Für jede Primzahlpotenz q gilt

  R_{F_q}(⟨3,3,m⟩) ≥ 6m + ⌈m/(8q − 3)⌉.

Über F₂ ergibt das 6m + ⌈m/13⌉ statt 6m + ⌈9m/1511⌉ aus dem Dickson-Ansatz. Zusammen mit Astras Oberseite über F_q (Grenzsteigung ≤ 6 + 24/q) ist der Zuschlag damit Θ(1/q). Über Zeilen- und Spaltenelimination überträgt sich die Untergrenze auf jedes feste n, p ≥ 3. Für die Familien mit innerer Dimension zwei liefert dieser Transfer nichts.

## Beweis (Dots Wortlaut, leicht gekürzt)

**1. Nur eine Richtung verfolgen.** In Fables Rückkehrkette (`erkundung/fable-333-plus-eins.md` §§3–4) sei s = dim C₀ und g ≤ 4e für r = 6m + e. Wähle einen Multiplikator f = a(x₁)/u mit u = a(x₀) und unabhängigen x₀, x₁. Setze D_j = {w : f^i w ∈ C₀ für 0 ≤ i ≤ j}. Weil C₁ ⊆ D₁, kostet der erste Schritt höchstens g Dimensionen. Multiplikation mit f injiziert D_j/D_{j+1} in D_{j−1}/D_j: Ist fw schon in D_j, so ist w in D_{j+1}. Jede weitere Stufe kostet also ebenfalls höchstens g. Insbesondere gilt dim D_{q−1} ≥ s − (q−1)g.

**2. Der Frobenius-Schnitt beschränkt den ganzen Raum zugleich.** Für w ∈ D_{q−1} liegen w und f^q w in J; schreibe sie als u·b(η) und u·b(η′). Der zweite Vektor liegt in J, weil f^{q−1}w ∈ C₀. Mit p = (1, z₁, z₂) und p′ = p^{[q]} gilt koordinatenweise

  a_{p′}(x₀^{[q]}) · b(η′) = a_{p′}(x₁^{[q]}) · b(η).

Hier wird nur benutzt, dass die ursprünglichen linken Faktoren über F_q definiert sind. Wendet man auf beide Seiten die ungekürzte Brent-Identität an, folgt x₀^{[q]} ⊗ p′η′ = x₁^{[q]} ⊗ p′η. Die beiden linken Vektoren sind unabhängig, also p′η = 0. Schon vorher galt pη = 0. Weil p und p′ unabhängig sind, bleiben für η nur m Dimensionen. Somit gilt s − (q−1)g ≤ m. Fables Bilanz 3m ≤ 2s + e + g ergibt jetzt m ≤ e + (2q−1)g ≤ (8q−3)e.

**Schärfe.** Astras Produktregel-Konstruktion liefert über F_q die Grenzoberseite 6 + 24/q, mit Polynomen der Grade q − 1 und q. Die Auswertung auf dem vollen Gitter ist auch im homogenen Grad q injektiv, denn bei der Reduktion X_i^q ↦ X_i bleiben die Monome paarweise verschieden. Die Größenordnung ist also scharf, die Konstante nicht.

**Prüfstellen laut Dot.** Die Injektion der Kettenquotienten und der Frobenius-Wechsel in der vollen Brent-Identität.

## Begleitchat (von Hand, keine Gegenlesung)

**hergeleitet.** Die Endrechnung stimmt: Aus 3m ≤ 2s + e + g und s ≤ m + (q−1)g folgt m ≤ e + (2q−1)g, mit g ≤ 4e also m ≤ (8q−3)e; bei q = 2 ist 8q − 3 = 13. Die Abbildung w ↦ fw bildet D_j nach D_{j−1} und D_{j+1} nach D_j ab. Die induzierte Abbildung der Quotienten ist injektiv nach der genannten Implikation, unabhängig davon, ob f Nullkoordinaten hat. Den Frobenius-Schritt habe ich nicht nachgesehen.
