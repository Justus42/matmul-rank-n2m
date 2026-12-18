Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Literaturwache zur Konstruktion R(⟨n,p,m⟩) ≤ (n+p)m + o(m)

Maßgebliche Wache (sie kann über die nächste Einreichung entscheiden). Ein Ziel, Ergebnis als Markdown-Datei an Justus.

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Gegenstand: `erkundung/moonshots/openrouter/astra-steigung-n2m.md` §§1–2 und die Nachrechnung `erkundung/moonshots/astra-konstruktion/begleitchat-pruefung.md`.

## Die Aussage

Für homogene Polynome vom Grad d in np Variablen, N_d = dim P_d: R(⟨n,p,N_d⟩) ≤ n·N_d + p·N_{d+1} über jedem unendlichen Körper (Produktregel (AB)_i = D_i(a f) − a·D_i(f), Auswertung und Interpolation). Folgerung: lim R(⟨n,p,m⟩)/m ≤ n + p über unendlichen Körpern; mit den Untergrenzen (Yang für p = 2, n ≥ 4; B-044 für n ≥ 4, p ≥ 3) wäre der Grenzwert genau n + p.

## Fragen

1. Steht diese Konstruktion oder die Schranke R(⟨n,p,m⟩) ≤ (n+p)m + o(m) (für feste n, p, wachsende m, über unendlichen Körpern) in der Literatur? Auch in anderer Sprache: Polynommultiplikation mit Ableitungen, „asymptotic rank per column“, Grenzrang ⟨n,p,m⟩ ≤ (n+p)m und Übergang vom Grenzrang zum Rang bei direkten Summen, Strassen/Schönhage/Bini/Pan, Bläser-Survey, Bürgisser–Clausen–Shokrollahi.
2. Ist bekannt, dass der Grenzrang von ⟨n,p,m⟩ höchstens (n+p)m + O(1) ist, und dass sich das für wachsendes m mit sublinearem Aufschlag in Rang verwandeln lässt?
3. Ist der Grenzwert lim R(⟨n,p,m⟩)/m für irgendein Paar außer (2,2) und (1,p) irgendwo bestimmt?
4. Verträgt sich die Aussage mit den bekannten Katalogwerten und Untergrenzen (z. B. ⟨3,2,m⟩: 24/5 ≤ L ≤ 54/11 < 5; ⟨2,2,m⟩: 7/2 < 4)?

Für jede Fundstelle: Link, genaue Stelle, Körper, gelesen oder nur Snippet. Ein Nichtfund ist kein Neuheitsnachweis. Erfinde keine Fundstellen.

**Form:** Markdown-Datei `chatgpt-literaturwache-konstruktion.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, oben eine Tabelle (Frage, Befund, Quelle, Lesetiefe). Autor: OpenAI ChatGPT (genaue Modellversion nicht verifiziert).
