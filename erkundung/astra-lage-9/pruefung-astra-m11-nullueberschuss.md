Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zur Astra-Antwort (m = 11, Tupel (3,0,0,0,3,3,0), Nullüberschuss t = 8, ε_C = 0)

Gegenstand: `erkundung/astra-lage-9/openrouter/astra-m11-nullueberschuss.md`.
- Herkunft: GPT 6.2 Astra über die Bridge, Batch `openrouter:batch-1796393430-JewYi9eN5xG8PDzYi7zI`, Reasoning high, 0,96 US-$, Prompt vom Chat.
- Die Datei hat die Bridge selbst gespeichert, mit ihrem Kopf. Die Statuszeile folgt nach dem Kopf, so wie bei den früheren Bridge-Antworten unter `erkundung/astra-erweiterung*/openrouter/`.
- Gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In den nachgerechneten Teilen kein Fehler. Laut Text bleibt im Nullüberschusszweig von (3,0,0,0,3,3,0) nur die ungeteilte Verteilung (11,14) übrig:
- M = 9 fällt durch ein Quotientenverfahren.
- M = 10 fällt durch eine Gleichheitsanalyse.
- (3,4)+(8,10) fällt durch R(⟨3,2,8⟩) = 40.

Für (11,14) nennt der Text eine hinreichende Aussage, (A9.10). Den Fall m = 10 und die Zweige außerhalb des Nullüberschusses behandelt er nicht.

## Nachgerechnet

- **Quotientenverfahren (A9.3)–(A9.4):**
  - Die Projektion der Ausgabe auf G ⊗ (I/I*) tötet alle Y-Terme, weil T_out(F^{Y_θ}) = G ⊗ E_θ ⊆ G ⊗ I* (Sättigung, (30.15)).
  - Für rechte Eingaben mit Spalten in I* verschwindet das projizierte Produkt. Daraus folgt V* ⊆ ker D.
  - Eine Basis aus Spalten c′_ω ⊗ α_ω von im D gibt ein Verfahren für ⟨3,2,11 − M⟩. Die linke Form und die Ausgabe bleiben dabei, die rechte Form wird über eine Sektion neu gebildet.
  - dim V* = 2M − 14, weil der 14-dimensionale Kern ganz in I*² liegt. Also R(⟨3,2,11 − M⟩) ≤ 26 − 2M.
  - M = 9 gibt ≤ 8 für ⟨3,2,2⟩. Das widerspricht schon 150·2/31 > 9 und erst recht R(⟨3,2,2⟩) = 11.
- **Gleichheitsfall M = 10:**
  - (A9.5): rk D = 6 = 12 − dim V*, also ker D = V*.
  - Koeffizientenvergleich a_i c′_t = b_i c′_i: Eine Spalte entwickelt sich nur über Basisspalten derselben Geraden g. Also zerfällt ker D = V* nach den Blöcken J_g.
  - Π_g kommutiert mit den diagonalen Rohmultiplikatoren und erhält V*. Aus (A9.2) folgt Π_g S ⊆ S.
  - (A9.6): C annulliert A_iV* und B_iV*, getestet mit linken Eingaben mit nur einem Eintrag. Diese spannen S nach (A9.2). C ist surjektiv. dim ker C = 12 − 3 = 9 = 3M − 21, also ker C = S.
  - Weil ker C blockinvariant ist, bilden die Bildgeraden eine direkte Summe. Also gibt es genau drei Geraden.
  - Mit der Dualform γ_g und den rechten Einheitsvektoren liegen (γ_g, 0) und (0, γ_g) im Spann der α_ω, ω ∈ J_g. Dieser Spann liegt im Spann der Basisformen der Gruppe g. Jede der drei Gruppen braucht also genau zwei Basisformen, und es gilt (A9.7).
  - Dann wären A^ω und B^ω beide Vielfache von γ_g. Das widerspricht der Unabhängigkeit der beiden linken Rohformen an einer Ω-Stelle. Sie ist im Rahmen von C29 vorausgesetzt: n = A × B ≠ 0, Koszul-Injektivität.
- **Dimensionsgleichung in (A9.2):** dim S = (3/2)(2M − 14) = 3M − 21.
- **Tabelle in §4:** Die Zuordnung der acht Verteilungen zu M = 9, 10, 11 stimmt mit C32 überein.

## Nur gelesen

- Die Bildgleichheit 𝓛_roh(V*³) = S ⊕ S in (A9.2). Sie beruht auf (31.12), der Surjektivität von ℬ und der Bijektivität von 𝓛_roh bei t = 8 (C29 §4, Drittminor). Das sind Eingänge aus C29 und C31, die bisher nur der Chat gelesen hat.
- Die Kontrolle von (32.4) in §1.
- §4: (A9.8) aus der Inversen der Identitätsfaktorisierung, (A9.9) und die hinreichende Aussage (A9.10).
- Der Schluss für (3,4)+(8,10) beruht auf der Anmerkung des Chats in Teil 76. Astra hat ihn übernommen, nicht selbst geprüft.

## Einordnung

- Das Quotientenverfahren (A9.4) ist ein allgemeiner Hebel: Jede fehlende Dimension von I* erzwingt ein zu kurzes Verfahren für ⟨3,2,11 − M⟩. Er setzt voraus, dass alle Steigungsgruppen gesättigt sind (§2). Bei ε_C = 1, bei t = 9, 10 und bei m = 10 Fall 1 greift er nicht ohne Weiteres.
- Offen bei (3,0,0,0,3,3,0):
  - im Nullüberschuss nur noch (11,14), mit (A9.10) als Ziel;
  - außerhalb des Nullüberschusses die Zweige t = 9, 10 und ε_C = 1.
- m = 10 Fall 1 bleibt offen.

## Formales

Die Antwort beginnt nach dem Kopf der Bridge mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor.
