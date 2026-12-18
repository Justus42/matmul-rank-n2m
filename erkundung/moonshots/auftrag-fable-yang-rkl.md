Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable (Claude-App, Denkstufe hoch): Steigung über n + 2 für ⟨n,2,m⟩ über rk(L)?

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Nenne den Commit.

## Die Lage

Yang (arXiv:2609.14393v3, §4) beweist für jede Zerlegung von ⟨n,2,m⟩ vom Rang r, nach Normalisierung:
- (2) r ≥ (n+2)m + (rk H − rk L)/(n−1),
- Lemma 11: rk H ≥ (n−2)/2 · rk L, verschärft in Lemma 13 zu rk H ≥ (n−1)/2 · ρ + (n−3)/2 · rk L,
- also r ≥ (n+2)m + (n−4)/(2(n−1)) · rk L, mit positivem Koeffizienten ab n = 5.

Bewiesen ist nur rk L ≥ n − 1 (Lemma 8) und ρ ≥ n − 1 (Lemma 14). Wüchse rk L (oder ρ) linear in m, stiege die Steigung echt über n + 2 = n + p. Nach unserem Literaturstand (`erkundung/moonshots/gemini-dr-m4-grenzsteigung.pdf`) gibt es für keinen exakten Rang eine Steigung über n + p.

Die Nachlese der Gemini-App (`erkundung/moonshots/gemini-app-yang-rkl.md`) bestätigt diese Ungleichungen am Text und bringt zwei Beobachtungen, beide ungeprüft:
- Ein Krylov-Modell (J = span{v, Pv, …, P^{m−1}v}, P_i = P^i diagonal) erfüllt alle Normalisierungslemmata mit rk L = ρ = n − 1. Aus der Normalisierung allein folgt also kein Wachstum.
- Eine direkte Summe von Blöcken hat rk L = Θ(m). Eine kurze Zerlegung mit rk L = O(1) müsste alle Spalten global koppeln.

Unsere eigenen Erfahrungen (Moonshots M1, M3, Dots Hülle) zeigen: Zählungen und Ränge allein bleiben bei n + p stehen. Fortschritt kam erst durch die volle Brent-Identität außerhalb der normalisierten Teilräume (`erkundung/moonshots/chatgpt-333-brent-ausserhalb-huelle.md`, von Opus gegengelesen).

## Die Frage

Lässt sich für ⟨n,2,m⟩ mit n ≥ 5 zeigen, dass rk L (oder ρ, oder eine verwandte Größe in Yangs Rahmen) mit m wachsen muss, wenn r nahe an (n+2)m liegt? Oder gibt es einen Grund, warum das scheitert, etwa eine Familie echter Zerlegungen oder ein Teilmodell, das auch die Brent-Gleichungen mit g und D(e_{i,1}) erfüllt?

Du hast freie Hand beim Weg: Yangs Rahmen weiterdenken, unsere Werkzeuge aus `erkundung/format-npm/` (S1, (RT)/(RI), (MM)) übertragen, eine andere Größe finden. Auch ein Ergebnis für ein einzelnes n (z. B. n = 5) oder eine Steigung n + 2 + ε zählt. Ein sauber benanntes Hindernis zählt ebenfalls.

## Form

Ein Markdown-Bericht `fable-yang-rkl.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis oben als Tabelle (Aussage, Belegart, fehlender Schritt). Absätze als „hergeleitet“, „übernommen (Quelle)“, „gerechnet“ oder „offen“. Lesestand und Autor. Kein Lean.
