Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-paartest-f4.md` (Pull Request 792)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-paartest-f4.md`, mit Skript `claudecode-paartest-f4.py`. SHA-256 des Berichts beginnt mit `8740e310870abe66`. Gelesen: die Zusammenfassung im Chat und den Aufrufabschnitt. Der Chat hat die Teilaufrufe `hk5`, `r1` und `k24` neu ausgeführt (`python3 -B`, numpy, je unter einer Sekunde). Die Zahlen sind gleich: S = 26; (P1) am Kern 24 mit Dimension 8; Σ c = 74. R2 (F₆₄, etwa drei Minuten) ist nicht nachgerechnet.

## Ergebnis

**übernommen (Quelle)** —
1. **Positivkontrolle HK5 stimmt mit Fables Vorhersage:** c = (4, 3, 3), (P1) mit Dimension 10. Der bekannte HK5-Rahmen hat lauter Rang-eins-B_s und zerfällt in Paarstücke 4, 3, 3.
2. **R1:**
   - Es ist derselbe Sechserkern wie im Kern 24.
   - s_{ik}(6) = 4, 3, 2, 2, 4, 2, 2, 2, 2, 3, Summe 26. Die Frobenius-Symmetrie stimmt.
   - Fables Zählkriterium (≤ 19) greift nicht.
3. **Kern 24:**
   - s_{ik}(24) = 4 s_{ik}(6) an allen Paaren; (P2) erfüllt (74 ≥ 47).
   - **(P1) scheitert:** Der Schnitt der zehn Paarsummen hat Dimension 8, je 2 pro Spaltengruppe. Ein zweiter Rechenweg über F₆₄ bestätigt das.
   - An HK5 ist derselbe Schnitt über alle zehn F₄-Paare 0.
4. **(P3)** schließt als Zählung nichts aus.
5. **R2:**
   - Generisch ist s(6) = 2, nicht 1; Fables Folgerung „über jedem Körper“ greift so nicht.
   - Über allen 2080 Paaren von P¹(F₆₄) bleibt der (P1)-Schnitt am Kern 24 bei 8.
6. **Folgerung im Wortlaut von Fable, nicht verschärft:** Gelten Lemma C und (P1), so trägt der Kern 24 über F₄ keinen Rahmen mit lauter Rang-eins-B_s. Lemma C und (P1) sind nicht gegengelesen. Über Δ_B ≥ 1 sagt die Rechnung nichts.

## Einordnung

**hergeleitet (Prosa)** —
- **Erstes scharfes Ergebnis am Kern 24, aber bedingt.** Der Ausschluss kommt nicht aus der Zählung, sondern aus (P1). Das ist eine Schnittbedingung, die keine Funktion der Summenräume ist, also genau die Art Information, die Fable vorhergesagt hat. HK5 besteht denselben Test.
- **Die Last liegt jetzt auf drei Stellen:**
  - Lemma C: Rahmen mit Δ_B = 0 sind Paarzerlegungen.
  - (P1): Herleitung aus den dualen Funktionalen.
  - (B2): Rahmen mit Rang-zwei-B_s, die nach R2 über großen Körpern ohnehin nicht durch Zählung fallen.

  Die ersten beiden brauchen eine Gegenlesung durch ein Nicht-Claude-Modell, bevor der Befund irgendwo zählt.
- **Struktur des Befunds:** Der (P1)-Schnitt verteilt sich mit je 2 auf die vier Spaltengruppen. Er scheint also aus den Sechserkernen selbst zu kommen, nicht aus dem angebauten Paar. Dann müsste schon der einzelne Sechserkern über F₄ (P1) verletzen und keinen Rahmen mit Δ_B = 0 tragen. Das wäre ein billiger Zusatztest: der Schnitt am Sechserkern allein, über F₄ und F₆₄.

**offen** — Gegenlesung von Lemma C und (P1); (B2); (P1) am einzelnen Sechserkern.
