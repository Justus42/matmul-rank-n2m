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

## Nachtrag 18.12.: Gegenlesung (Opus) und Literaturwache (ChatGPT)

**übernommen (Quelle).** Opus (`opus-gegenlesung-astra-konstruktion.md`, Pull Request 1580): Die Konstruktion trägt. Über F_q genügt q ≥ d + 1 statt q ≥ d + 2, an elf Fällen exakt nachgerechnet. §§3–7 tragen relativ zu den übernommenen Yang-Eingängen, §6 nur von Hand gelesen. Der Fehler in Dots κ₀-Bericht (§7) trifft zu und betrifft keinen späteren Bericht.

**übernommen (Quelle).** ChatGPT (`chatgpt-literaturwache-konstruktion.md`, maßgebliche Wache): Für die Konstruktion und die allgemeine Schranke (n+p)m + o(m) fand die Wache keinen Vorläufer. Das ist kein Neuheitsnachweis. Die einschlägigen Kapitel von Bürgisser–Clausen–Shokrollahi (polynomiale Arithmetik, Differentialmethoden, bilineare Komplexität) waren nicht im Volltext zugänglich. Für ein späteres Manuskript empfiehlt die Wache nur die Formulierung „not located in the literature“.

**hergeleitet (Korrektur am Absatz oben, Begleitchat von Hand nachgeprüft).** Die Untergrenze für den Grenzwert braucht B-044 nur für (3,3). Die Wache gibt in §4.2 eine elementare Substitution an: R(n,p,m) ≥ R(n,p−1,m) + m. Man wählt m Terme, deren rechte Formen auf der letzten Zeile von B unabhängig sind, legt diese Zeile so fest, dass die m Formen verschwinden, und setzt die letzte Spalte von A null. Mit Yang (R(n,2,m) ≥ (n+2)m für n ≥ 4) und der Symmetrie der drei Dimensionen folgt daraus R ≥ (n+p)m für max(n,p) ≥ 4 und min(n,p) ≥ 2. Zusammen mit Astra ergibt sich lim R/m = n + p über jedem unendlichen Körper für diese Paare. Für (3,3) braucht man zusätzlich 6m − o(m) von unten (B-044: 6m + 2; Stapleton behauptet 6m + 1). Für (2,3) ist der Grenzwert offen.

**übernommen (Quelle, nicht nachgeprüft).** Die Wache gibt zwei weitere eigene Ableitungen an. Erstens ist in Charakteristik ℓ > 0 der Grenzrang höchstens (n+p)m + O(1), über die Algebra K[X]/(X_i^ℓ) und eine Degeneration aus ℓ^{np} Punkten. Zweitens fällt ein allgemeiner Übergang vom Grenzrang zum Rang mit additivem o(m): Für ⟨2,2,3k⟩ ist der Grenzrang höchstens 10k, der Rang nach Shitov ⌈21k/2⌉.
