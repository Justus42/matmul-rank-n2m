Außerhalb der Stufen, ungeprüft, kein Status.

# Nachrechnung der Konstruktion aus Astras Bericht (Begleitchat)

Gegenstand: `../openrouter/astra-steigung-n2m.md` §§1–2 (OpenAI GPT 6.3 Astra über OpenRouter, Batch `openrouter:batch-1797592367-ChHO77F8NZqYOZKT427Z`, 0,41 US-$).

**übernommen (Quelle).** Für P_d = homogene Polynome vom Grad d in np Variablen X_{ik}, N_d = dim P_d, und die Linearform a = Σ A_{ik} X_{ik} gilt mit D_i(f) = Σ_k ∂_{ik} f_k die Identität (AB)_i = D_i(a f_0, …, a f_{p−1}) − a·D_i(f). Die p Produkte a·f_k ∈ P_{d+1} und die n Produkte a·D_i(f) ∈ P_d werden über Auswertung an unisolventen Punktmengen und Interpolation berechnet. Daraus R(⟨n,p,N_d⟩) ≤ n·N_d + p·N_{d+1} über jedem Körper mit unisolventen Punktmengen (jeder unendliche Körper; endliche Körper mit q ≥ d + 2), und r/m = n + p + p(np − 1)/(d + 1) → n + p.

**gerechnet.** Das Programm `begleitchat-pruefe-konstruktion.py` baut die Zerlegung explizit (Terme der Klassen I und II, Ausgaben aus Lagrange-Basen) und vergleicht sie mit dem Matrixmultiplikationstensor, exakt modulo 1 000 003 mit Zufallspunkten:

| n | p | d | m = N_d | Terme | nm·p | Abweichungen |
|---|---|---|---|---|---|---|
| 2 | 2 | 1 | 4 | 28 | 16 | 0 |
| 3 | 2 | 1 | 6 | 60 | 36 | 0 |
| 4 | 2 | 1 | 8 | 104 | 64 | 0 |
| 2 | 2 | 2 | 10 | 60 | 40 | 0 |
| 3 | 3 | 1 | 9 | 162 | 81 | 0 |
| 4 | 2 | 2 | 36 | 384 | 288 | 0 |

Bei kleinem d ist die Konstruktion schlechter als die naive; sie gewinnt nur asymptotisch. Für ⟨4,2,m⟩ unterbietet sie 70/11 erst ab d ≥ 38 (m = C(45,7) ≈ 4,5 · 10⁷).

**hergeleitet (Einordnung, Begleitchat).** Zusammen mit den Untergrenzen der Steigung n + p (Yang für p = 2, n ≥ 4; B-044 für n ≥ 4, p ≥ 3 und ⟨3,3,m⟩) ergäbe das über jedem unendlichen Körper lim R(⟨n,p,m⟩)/m = n + p für alle diese Paare. Nach Gemini DR (`gemini-dr-m4-grenzsteigung.pdf`) ist der Grenzwert bisher nur für (2,2) bekannt. Ob die Konstruktion in der Literatur steht, ist ungeprüft.
