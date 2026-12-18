Außerhalb der Stufen, ungeprüft, kein Status.

# A sharp finite-field gap in the asymptotic rank of rectangular matrix multiplication

**Palomar-Einseiter, redigierte Fassung des Begleitchats** vom 18.12.2026. Die Vorlage stammt von OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert, `chatgpt-palomar-einseiter-koerperabstand.md`). Eingearbeitet sind Geminis Hinweise (`gemini-gegenlesung-einseiter.md`) und Dots Antwort darauf. Das hier ist keine Einreichung. Die Lean-Formalisierung ist nicht begonnen.

**Änderungen gegenüber der Vorlage:**
1. Abstract: Die Existenz des Grenzwerts ist begründet („which exists by subadditivity“).
2. Abstract: Der Abstand ist ausdrücklich als Θ_{n,p}(1/q) geschrieben, also mit Schranken in beide Richtungen.
3. Abstract: „polynomial product rule“ ist durch „Leibniz rule for formal derivatives“ ersetzt, denn Astras Konstruktion benutzt (AB)_i = D_i(af) − a·D_i(f).
4. Zeile 4: Die Obergrenze ist symmetrisiert auf n + p + min(n,p)(np−1)/q. Das folgt aus R(⟨n,p,m⟩) = R(⟨p,n,m⟩) (S₃-Symmetrie des Matrixmultiplikationstensors), der Zusatzterm sinkt um den Faktor min(n,p)/p.
5. Abgrenzung: Die Ausnahmen sind symmetrisch benannt.
6. Satztabelle: Ein Satz zu Fekete erklärt, warum die Untergrenzen für jedes m ≥ 1 gelten.

## Abstract (English)

Fix n, p, and let L_K(n,p) be the limit of the ordinary tensor rank of ⟨n,p,m⟩ divided by m as m → ∞, which exists by subadditivity. For n, p ≥ 3, and for min(n,p) = 2 with max(n,p) ≥ 4, we show that L_K(n,p) = n + p over every infinite field. Over 𝔽_q, the difference L_{𝔽_q}(n,p) − (n+p) is positive and of exact order Θ_{n,p}(1/q) as q grows, with n, p fixed. The upper bounds come from exact bilinear algorithms obtained by combining the Leibniz rule for formal derivatives with interpolation. The lower bounds over finite fields use Frobenius in the Brent identities to limit the length of return chains. For example, L_{𝔽̄₂}(3,3) = 6, whereas L_{𝔽₂}(3,3) ≥ 6 + 1/13. The separation is thus within the same characteristic and concerns ordinary tensor rank, not border rank.

## Satztabelle und Beweiskarte

R_K(n,p,m) bezeichnet den gewöhnlichen Tensorrang.
- **Grenzwert:** Er existiert nach Fekete, weil sich zwei Spaltenblöcke mit der Summe ihrer Ränge multiplizieren lassen. Es gilt L_K = inf_{m ≥ 1} R_K(n,p,m)/m.
- **Untergrenzen für jedes m:** Jede Untergrenze für L_K gilt daher für jede Breite m ≥ 1, mit Aufrundung beim ganzzahligen Rang.
- **Symmetrie:** R_K(⟨n,p,m⟩) = R_K(⟨p,n,m⟩) wegen der S₃-Symmetrie des Tensors.

| Aussage | Geltungsbereich | Eingang und Prüfstand |
|---|---|---|
| L_K(n,p) = n + p | K unendlich; n, p ≥ 3 oder min(n,p) = 2, max(n,p) ≥ 4 | Obere Seite: Astra §§1–2 (`erkundung/moonshots/openrouter/astra-steigung-n2m.md`) liefert R_K(n,p,N_d) ≤ n·N_d + p·N_{d+1} für N_d = C(d+np−1, np−1). Opus (#1580, `opus-gegenlesung-astra-konstruktion.md`) hat Konstruktion und Termzahl geprüft. Untere Seite: Yang (arXiv:2609.14393) plus Substitution, für (3,3) B-044; siehe Literaturwache §4.2. |
| R_{𝔽_q}(n,p,m) ≥ (n+p)m + ⌈m/(8q−3)⌉ | n, p ≥ 3, jede Primzahlpotenz q, m ≥ 1 | Dot: `chatgpt-333-koerperabstand-frobenius.md` mit Fables Rückkehrbilanz. Gegengelesen von Opus (#1618) und Helium (#1617, Frobenius-Schritt). Transfer durch Substitution. |
| R_{𝔽_q}(n,p,m) ≥ (n+p)m + ⌈4m/(27q−1)⌉ | min(n,p) = 2, max(n,p) ≥ 4, jede Primzahlpotenz q, m ≥ 1 | Dot: `chatgpt-42m-koerperabstand-frobenius.md`. Gegengelesen von Opus (#1623) und Helium (#1621, Frobenius-Schritt). Transfer durch Substitution und Symmetrie. |
| L_{𝔽_q}(n,p) ≤ n + p + min(n,p)(np−1)/q; damit ist der Abstand Θ_{n,p}(1/q) in beiden Bereichen | feste n, p; q variiert | Gleiche Konstruktion mit Opus' korrigierter Interpolationsschwelle d + 1 ≤ q: Man setzt d = q − 1 und wiederholt den Block. Das Minimum folgt aus der Symmetrie. Eine Optimalität der Konstanten ist nicht behauptet. |

**Abgrenzung:**
- min(n,p) = 1 ist trivial mit L = max(n,p).
- {n,p} = {2,2} hat L = 7/2 über jedem Körper nach Shitov.
- {n,p} = {2,3}, also (2,3) wie (3,2), ist offen, sowohl die exakte Steigung als auch die Körperabhängigkeit.
- Keine Aussage über gleichzeitig wachsende n, p, über praktische Laufzeit, kleine exakte Ränge oder historische Priorität.

**Für die Einreichung offen:** der Einreichungscommit, die formalisierten Deklarationen und ihre Prüfläufe, eindeutig einander zugeordnet (Lean ab 20.12.2026). B-044 bleibt ein getrennter Eingang. Pappus-Katalogwerte und die Spaltenschnitte gehören nicht in diese Story.
