Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung von A₁₁ und A₁₂ über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/a10-a12/codex-astra-a11-a12-f2.md` mit dem Programm `erkundung/a10-a12/codex-astra-a11-a12-f2/test.py` (Ausgabe `run.log`). Die Eingänge, die §1 als übernommen nennt, setzt du voraus. Prüfe aber, ob der Text wirklich nur diese benutzt.

Zum Vergleich darfst du lesen:
- `erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung.md`, den Vorgängerbericht für A₁₀;
- deine eigene Gegenlesung dazu, `erkundung/a10-a12/antigravity-gegenlesung-farben.md`.

Prüfe Schritt für Schritt:
1. **§2:** Folgen aus den übernommenen Eingängen wirklich Z = F^Ω, |Ω| = m + 1, B ⊕ b₀B = F^Y und die Farbzerlegung von V? Gelten die beiden Präzisierungen aus deiner A₁₀-Gegenlesung hier ebenso?
   - der Fall β = ∞;
   - die Fano-Lage der Punkte.
2. **§3, der Abstieg über 8 ≤ m ≤ 12:**
   - Stimmen die Induktionsaussage, die Hilfsfälle k > m + 1 und die Verankerung bei kleinem m?
   - Gilt der Schritt von m zu m − 1 für jede Kodimension?
   - Werden L, AF (9), AF (26), rationale Unabhängigkeit und h_ω ≠ 0 tatsächlich nicht gebraucht, wie §1 behauptet?
3. **Restliche Abschnitte:** die lokalen Relationsräume, die Zusammenfassung gleicher Rahmen und die Kapazitätsrechnung (höchstens elf Stellen erlaubt, zwölf oder dreizehn verlangt).
4. **Programm:** Codiert `test.py` genau die Bedingungen des Texts? Stimmen die Zählungen in `run.log`?

## Form des Berichts

**Teil 1, Urteil (zuerst und vollständig).** Eine Tabelle: Schritt, trägt / Lücke schließbar / Lücke offen / falsch, Begründung. Kennzeichne jede eigene Aussage als hergeleitet, nachgerechnet oder übernommen.

**Teil 2, Was sich ergibt (höchstens drei Punkte, je wenige Sätze, alle als vermutet markiert).** Folgerungen, übersehene Werkzeuge oder lohnende nächste Fragen. Keine ausgeführten Beweise.

Schreibe den Bericht selbst als `erkundung/a10-a12/antigravity-gegenlesung-a11-a12.md` ins Repo. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `antigravity-gegenlesung-a11-a12`.
