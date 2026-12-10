Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu den Fable-Gegenlesungen von DQ und SE

Zwei Batch-Anfragen über die Bridge an `claude-fable-5-2`, Denkstufe high, von Justus einzeln freigegeben. Lesestand `e7ca62f`. Ergebnisse unverändert abgelegt als `fable-gegenlesung-a9-dq.md` und `fable-gegenlesung-a9-se.md`. Kosten nach Schätzung der Bridge: etwa 1,19 $ und 0,95 $. Fable gehört zur Claude-Familie; beide Texte sind von ChatGPT verfasst.

## DQ (`../chatgpt-a9-uomega7-defektgerade.md`)

**übernommen (Quelle)** —
- In §§1–6 kein Rechen- oder Schlussfehler; die Fallzahlen in §4 sind nachgerechnet.
- **FE ist eine Zusatzannahme.** §5.1 braucht aber nur die schwächere Aussage, dass [a_ω] keine Markierung von L_ω ist. Diese folgt aus der T-Invarianz der Blöcke, da l_ω = λ(a⊗b+b⊗a)⊗n^[2] nicht in a²⊗F³ liegt. Damit hängt §5.1 nicht mehr von FE ab.
- **Kubische Unisolvenz ist ein nicht hergeleiteter Eingang.** Benutzt werden nur zwei zerfallende Typen, Gerade mal Kegelschnitt und drei Geraden.
- rk π₀ = m gilt für A₉ ohne Brent-Eingang (dim 9 − 1 = 8).
- Übernommen bleiben außerdem: die Gestalt der Ω-Stellen (C2/C8), die direkte Blockzerlegung mit T,N-Invarianz und V = ker tr, (23), (26).
- Die Stellen mit Charakteristik 2 sind korrekt, mehrere aber nicht ausgewiesen (Liste dort).
- Hinweis zum Scherungshebel in §6: Er würde den Blockrahmen selbst verlassen.

## SE (`chatgpt-a9-sechs-drei-eins.md`)

**übernommen (Quelle)** —
- In SE1–SE8 kein Fehler. ZA1 trägt unabhängig von r. SE1 ist als reine Budgetliste vollständig, nachgerechnet für b = 0 bis 4.
- **Lücke 2 (echt):** Das gemeinsame β aus SE5/SE6 ist nur hergeleitet, wenn alle g_H ≠ 0 sind. Die Einheitszweige brauchen ein eigenes Argument.
- **Lücke 3 (definitorisch):** „H unmarkiert“ in §0 widerspricht den Markierungen auf H in §1.5.
- RS5, RS6, RE1/RE2 und DQ C18 sind für Fable nicht prüfbare Eingänge.

## Einordnung

**hergeleitet (Prosa)** —
- Beide Fundamente tragen; es gibt keinen Fehler, der einen Ausschluss kippt.
- **FE kann entfallen.** Wo die Folgetexte FE benutzen, genügt wohl Fables schwächere Aussage. Das ist bei einer Ausschrift je Stelle zu prüfen; die Wegdatei nennt FE an mehreren Stellen (FL, DQ §5.1, die Rahmen in VQ3 und EH).
- **Zu Lücke 2:** Die Ausschlüsse von (6,3,1) gewinnen den gemeinsamen Wert nach Lesestand nicht aus SE5, sondern aus KK2/KK3, ES1 und DB4/DB5, also über k_X ≠ 0 an den Zentren. Ob irgendein Folgetext SE5 im Einheitszweig benutzt, ist bei der Ausschrift zu prüfen.
- **Zu Lücke 3:** Begriffsklärung nötig; die Folgetexte rechnen mit Markierungen auf H, wo die Lage es zulässt.
- **Schwächstes Glied ist jetzt die kubische Unisolvenz der zehn Normalen** und ihre Quelle, zusammen mit der Blockzerlegung (C2/C8, V = ker tr, T,N-Invarianz). Darauf ruht fast alles.

**offen** — Gegenlesung der Quelle von Unisolvenz und Blockzerlegung; Begriffsklärung „unmarkiert“; Prüfung, ob SE5 außerhalb des Nichteinheitszweigs benutzt wird.
