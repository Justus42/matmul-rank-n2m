Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): die Lücke K₁^Ω ⊂ P₁(z)K₀ in der 14.8-Kette schließen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Opus' Gegenlesung `erkundung/char2-allgemein/opus-gegenlesung-eingaenge-siebzig.md` (§1.1, §1.6) findet in deinem Bericht `chatgpt-14-8-d-vier.md` (DV) eine Lücke:

- DV §1.1, letzter Satz: „effektiv K₁ = P₁(z)K₀“. Aus T ∈ K₁ und T_Y = 0 folgt nur T ∈ K₁^Ω. An jeder Ω-Stelle gibt es Lösungen T_t(z) = ℓ_t(z) × n, die für n ∉ ⟨m₀, m₁⟩ nicht in P₁⟨N_t⟩ liegen („μ-Richtung“).
- Gerettet: dim K₁^Ω ≤ j(U) + b. Bei u ≤ 2 ist j(U) = 0, also (2,2,1) und (2,2,2) unberührt.
- **Offen:** (2,2,3) im Fall b = 0, j(U) = 1, und (2,2,4) bei b < j(U), insbesondere h = 7, 8. Betroffen: DV §1.1, §3.2 (Nullfarbensatz), §3.3, §4 erster Absatz, §§6.1, 6.2, 7.1; DVR §1 (Übernahme-Satz), §5.1, §§5.2–7.

Damit ist 14.8 für die 70 im Moment **nicht** lückenlos ausgeschlossen. Opus vermutet (Teil 2, Punkt 1): Bei u = 3, b = 0 leert der Ausgabelift (2) auch die Fälle mit einem μ-Element, wenn man in DVR §§5–7 die Form W_G = L_G T + M_G T′ + P_G k nimmt; bei u = 4 ist es schwerer, weil DV §4 erst wieder eine Schranke für h braucht. Punkt 2: Die Ω-Bedingung könnte auch bei u = 4, h = 7 entbehrlich sein, wie G1 für h = 6 zeigt.

## Ziel

Ein Ziel: **Schließe (2,2,3) bei b = 0, j(U) = 1 und (2,2,4) bei b < j(U), ohne die unbegründete Inklusion.** Die Wahl des Wegs liegt bei dir. Deine Werkzeuge vom 31.12. (Kubikpreis, Außenquotientenmoment, gegengelesene Sätze A2, B, P) dürfen helfen.

Andere Zweige der 70 gehören nicht zu diesem Auftrag.

Findest du ein Gegenmodell zu einem dieser Fälle, prüfe es getrennt an den übrigen 14.8-Voraussetzungen und melde es. Das ist ein gleichwertiges Ergebnis.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle mit einem kleinen Gegenmodell und hör auf.

## Lieferung

- Bericht `chatgpt-f2-14-8-luecke.md` als Datei, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, danach eine Tafel (Satz, Voraussetzungen, Geltungsbereich, Belegart und offene Teile). Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet. „geprüft“ nicht für eigene Rechnungen.
- Wenn es Rechnungen gibt, ein ZIP mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH, zwei Kerne, höchstens 30 Minuten, gemessene Laufzeit im Bericht), Referenzen als `.txt` und mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung. Keine Kopie von `CLAUDE.md` oder fremden Berichten.
