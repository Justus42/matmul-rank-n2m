Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Antigravity zur langen Ausnahmegeraden

Gegenstand: `antigravity-ausnahmegerade.md` mit fünf Skripten (Antigravity, Gemini 4 Neon, Auftrag `../auftrag-antigravity-ausnahmegerade.md`, Pull Request #663).

**übernommen (Quelle)** — Antigravitys Urteil: Im Profil d = d_Ω = 1, g = d_Y = 0 hat jedes geprüfte Verfahren t_λ = 0, kein Verstoß gegen (9). Geprüft wurden 60 Handkonstruktionen und 1 561 Suchzustände im Zielprofil, über F₅, F₇, zwei großen Primkörpern und Charakteristik 2.
- **Rang 7 auf der Geraden reicht nicht:** Die Familien `4Om+…` bis m = 10, r = 51 haben FP5-Grad 0, IT7 = 4 und Rang (AT) = 7 auf der ganzen Geraden. Trotzdem gilt t_λ = 0.
  - Der Grund: Die duale Form L lässt sich durch null auf die Y-Fasern fortsetzen. Auf ihrem Träger E(L) hat (AT) nur Rang 4.
  - Außerdem gilt dim G(S) = 2 < 5 (IT13).
  - In Charakteristik 2 ist dim H_λ = k bis 3, aber G(H_λ) verschwindet auf der Geraden.
- **Drei Ω-Fasern mit sechs Y-Fasern** bestehen alle lokalen Tests: L_AT = 7, IT14 = 6, dim G(S) = 6. Mit fünf Y-Fasern scheitert IT13 (dim G(S) = 4), mit vier gibt es keinen Kern.
- Die Vollendungen dieses Kerns liegen außerhalb des Zielprofils:
  - mit vier Strassen-Blöcken bei d_Ω = 5 (t_all = 1, t_λ = 0, m = 10, r = 59);
  - als aktives Verfahren bei g = 42, d_Ω = 20 (t_λ = 1, m = 8, r = 87).
  - Eine Erhaltungsrechnung (§5) erklärt das: Der Kern hat drei Summanden Überschuss, und jede ausgabedisjunkte Einsparung kostet Ω-Defekt.
- **Nullmessung, kein Ausschluss:** drei einfache Ω-Fasern mit mindestens fünf Y-Fasern; b_B ≥ 5; L_AT ≥ 5; t_λ ≥ 1 im Zielprofil.

**hergeleitet (Prosa)** — Vom Chat nachgesehen:
- Rechenblock 1 in Claude Science neu ausgeführt, mit `python3 -I -B` in einem frischen Verzeichnis. Laufzeit 7,6 s, 50 Verfahren, 0 Verstöße gegen (9). Alle Zeilen der Tabellen 6.1 und 6.2 aus Block 1 stimmen mit der Ausgabe überein: `4Om+k·HK` in Charakteristik 2 mit H = k, `SPREAD_3Om6Y` und `Active_3Om6Y_Comp` mit t_λ = 1 über allen fünf Körpern.
- `Active_3Om6Y_Comp` erfüllt (9): 4·1 ≤ 4·0 + 20 + 3·42.
- Blöcke 2 bis 4 (Suchläufe, zusammen etwa 7 Minuten) nicht neu ausgeführt.

**hergeleitet (Prosa)** — Einordnung:
- **Für die Frage, ob (9) bei d_Ω = 1 fällt:** Fall B. Kein Gegenbeispiel, aber auch kein Ausschluss. Die Suche deckt nur kleine m (bis 10) und konstruierte Familien ab.
- **Methodisch neu:** Der Rang von (AT) auf dem Träger E(L) ist ein schärferer lokaler Test als AT7 auf der Geraden. Er trennt die Familien sauber.
- **Für die globale Kopplung am wertvollsten ist die Erhaltungsrechnung.** Sie ist ein konkretes Beispiel genau des fehlenden globalen Preises: Ein lokal aktiver Block kostet Summanden, und deren Einsparung kostet Ω-Defekt.
  - Sie ist nur für ausgabedisjunkte Ergänzungen und nur in Prosa begründet.
  - Ergänzungen, die mit dem Block Ausgaben teilen, sind die offene Stelle.
  - Sie ist in den ChatGPT-Auftrag zur globalen Kopplung als eigener Weg aufgenommen.
- **Charakteristik 2:** Hier sind die Befunde gleichrangig: dieselben Hindernisse, dazu das Auslöschen von G(H_λ) auf der Geraden.

**offen** — Nicht nachgeprüft sind:
- die Nebenbehauptung zu Rang-2-Matrizen in ⟨2,2,1⟩-Verfahren (§4: „genau 3 ist unmöglich“);
- die Erhaltungsrechnung als allgemeine Aussage;
- die Nullmessungen der Blöcke 2 bis 4.
