Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,m⟩ über F_q: Frobenius-Schnitt im Vierer-Zweig

**übernommen (Quelle).** OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Diese Notiz gibt eine Chat-Antwort von Dot wieder, die Justus am 18.12.2026 in den Begleitchat kopiert hat. Grundlage ist §3 von `chatgpt-koerperabstand-allgemein.md`. Nicht gegengelesen.

## Aussage

  R_{F_q}(⟨4,2,m⟩) ≥ 6m + ⌈4m/(27q − 1)⌉.

Über F₂ steigt der Zuschlag damit von 4m/161 auf 4m/53. Per Zeilenelimination gilt dieselbe Zuschlagsrate für alle festen n ≥ 4 bei innerer Dimension zwei. Mit Astras Oberseite wäre auch dort die Größenordnung Θ(1/q) erreicht.

## Beweis (Dots Wortlaut, leicht geglättet)

Der bisherige Viererbeweis (§3 dort) multipliziert einmal über alle q² + q + 1 Richtungen einer projektiven Ebene. Das braucht man nicht: Sein Zwei-Partner-Argument liefert bereits für eine feste Richtung u einen Rückkehroperator T_u, der den gemeinsamen Rückkehrraum D pro Schritt höchstens t/2 + κ Dimensionen kostet.

Erzwinge q − 1 Rückkehren in D. Der q-te Schritt landet dann ohne weitere Bedingung im normalisierten Raum J. Für die Anfangs- und Endeingabe b, b′ gilt damit T_u^q f_{v₀}(b) = f_{v₀}(b′). Unnormiert ist das die Gleichheit der linken Termwerte am Frobenius-Schnitt p^{[q]}, einmal in Richtung u^{[q]} und einmal in Richtung v₀^{[q]}, jeweils multipliziert mit den rechten Termwerten. Die volle Brent-Identität liefert

  (z^q − z) · u^{[q]} ⊗ b = (z^q − z) · v₀^{[q]} ⊗ b′.

Weil z^q − z ≠ 0 und die beiden linken Richtungen unabhängig sind, folgt b = 0. Anders als bei ⟨3,3,m⟩ bleibt keine rechte Richtung übrig. Also gilt dim D ≤ (q − 1)(t/2 + κ). Die alte Bilanz gibt 2m ≤ e + t + 3 dim D + 3κ, außerdem κ ≤ t und t + κ ≤ 6e. Damit

  2m ≤ e + ((3q − 1)/2)·t + 3q·κ ≤ ((27q − 1)/2)·e.

**Einordnung laut Dot.** Wird die Gegenlesung grün, gilt die scharfe Ordnung 1/q für jedes feste Paar, dessen Grenzsteigung über unendlichen Körpern n + p ist: n, p ≥ 3 sowie min(n,p) = 2, max(n,p) ≥ 4. Die beiden kleinen Ausnahmen bleiben getrennt: Bei (2,2) gibt es keinen Körperabstand, bei (2,3) ist die Körperfrage offen.

## Begleitchat (von Hand, keine Gegenlesung)

**hergeleitet.** Die Bilanz stimmt. Mit dim D ≤ (q−1)(t/2 + κ) wird t + 3 dim D + 3κ ≤ ((3q−1)/2)·t + 3q·κ. Unter κ ≤ t und t + κ ≤ 6e ist das am größten bei t = κ = 3e. Das ergibt 3e·(9q − 1)/2, also 2m ≤ (27q − 1)e/2. Bei q = 2 ist 27q − 1 = 53. Mit q² + q statt q steht dieselbe Form wie im alten Zuschlag 4/(27(q² + q) − 1). Die Elimination für wachsendes n folgt aus R(n,2,m) ≥ R(n−1,2,m) + m, also aus der Substitution nach Vertauschung. Den Frobenius-Schritt im Vierer-Rahmen (T_u^q, Faktor z^q − z) habe ich nicht nachgesehen.
