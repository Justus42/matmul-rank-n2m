Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung von Astras Konstruktion und Nebenbehauptungen

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit.

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15). Du bist Leser, nicht Autor. Du bekommst kein erwünschtes Ergebnis. Urteile je Punkt: „trägt“, „trägt mit Reparatur (welche)“, „Lücke (wo)“.

## Gegenstand

`erkundung/moonshots/openrouter/astra-steigung-n2m.md` (OpenAI GPT 6.3 Astra über OpenRouter). Die Nachrechnung des Begleitchats (`erkundung/moonshots/astra-konstruktion/begleitchat-pruefung.md`, Programm daneben) deckt nur sechs kleine Fälle ab, nicht den allgemeinen Beweis.

## Punkte

1. **Konstruktion (§§1–2):** die Identität (AB)_i = D_i(a f_0, …, a f_{p−1}) − a·D_i(f) für homogene Polynome; die Berechnung der p Produkte a·f_k ∈ P_{d+1} und der n Produkte a·D_i(f) ∈ P_d über Auswertung an unisolventen Punktmengen und Interpolation; die Termzahl n·N_d + p·N_{d+1}; dass dies eine exakte bilineare Zerlegung von ⟨n,p,N_d⟩ ist (Format, Identifikation von Y mit P_d, Bilinearität jedes Terms). Für welche Körper genau (unendliche; endliche ab welchem q)?
2. **Folgerung:** r/m → n + p; ab welchem d für ⟨4,2,m⟩ unter 70/11 und unter 108/17.
3. **§§3–5:** κ₀ und rk L in der Familie; die Aussage zu minimalen Zerlegungen.
4. **§6:** die behauptete echt größere Steigung über festem F_q.
5. **§7:** der behauptete Fehler in Dots Bericht `erkundung/moonshots/chatgpt-kappa0.md` (unzulässige Identifikation). Trifft er zu, und betrifft er auch spätere Berichte, die die gleiche Projektion benutzen?

Ein Rechenblock bis 30 Minuten ist erlaubt (etwa die Konstruktion für weitere (n, p, d) oder über einem endlichen Körper).

## Form

Eine Datei `erkundung/moonshots/astra-konstruktion/opus-gegenlesung-astra-konstruktion.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, oben eine Tabelle (Punkt, Urteil, Begründung in einem Satz). Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen.
