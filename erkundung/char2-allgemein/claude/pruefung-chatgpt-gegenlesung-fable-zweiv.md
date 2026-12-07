Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-gegenlesung-fable-zweiv.md`

Gegenlesung von ChatGPT zu `fable-zweiv.md` §3.3 bis §3.5, nach dem Auftrag `auftrag-chatgpt-gegenlesung-fable-zweiv.md`. Abgelegt unverändert (SHA-256 beginnt mit `f6f4a0337112c8a0`), Lesestand `d097081`. Es gab keine Rechnungen, also auch nichts nachzurechnen.

## Ergebnis

1. **FR (S ⇒ 2t ≤ N + 2R) trägt bedingt auf S.** Ebenso trägt die Variante 2t ≤ N + 3R − EE.
   - Die Begründung ist reine Dimensionsarithmetik: T/T₀ ↪ E/E₀ und a* ≤ r₁ + r₂ ≤ 2R.
   - Charakteristik 2 geht nur über die Beschreibung von E₀ und über S selbst ein.
   - Dabei hat ChatGPT die RET-Kappe a* ≤ R + r₁ + r₂ − EE nochmals direkt nachvollzogen.
2. **Eine Korrektur:** Die Fassung bei den festen Scherwerten 0 und ∞ (Fable §3.5) ist für S nur hinreichend, nicht äquivalent. In Fable §6 heißt es „äquivalent“; dort muss „hinreichend unter den Zusatzannahmen“ stehen. Auf die generische Reduktion hat das keinen Einfluss.
3. **FE trägt:** E(z) ∩ H(z′) = E(z) ∩ E(z′) = G₀ ⊗ K, ohne Zusatzgenerizität. Die Stellen, die Charakteristik 2 benutzen, sind markiert.
4. **FP trägt unter (G1)/(G2):** Basisfall, Induktion, Gradschranke und die Folgerungen (a) bis (d).
   - Bemerkenswert: Das Residuenargument in der kürzeren Fassung aus `chatgpt-zweiv-2.md` §2.3 ist innerhalb des rohen Brent-Rahmens unabhängig von der Charakteristik.
5. **Offen bleibt die Rahmenfrage:** Darf man die erste linke Zeile im SC/FE-Rahmen so wählen, dass (G1)/(G2) gelten, ohne die Profilgrößen zu verändern? Dieselbe Frage hat die Fable-Sitzung als Teilfrage (b).

## Einordnung

- **Die Kette zu 1392/287 hängt jetzt an zwei Punkten:** am Schritt S und, falls S FP benutzt, an der Rahmenfrage. Alles dazwischen hat eine Gegenlesung außerhalb von Claude bestanden.
- Die ChatGPT-Gegenlesung ist keine Prüfung nach Abschnitt 5. Für eine Stufe bräuchte es dort eigene Prüfer.
- Die Korrektur zu §6 gehört in den nächsten Fable-Bericht, nicht in eine Änderung von `fable-zweiv.md`.
