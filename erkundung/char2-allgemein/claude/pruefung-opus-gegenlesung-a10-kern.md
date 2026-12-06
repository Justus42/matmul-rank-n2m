Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Opus-Gegenlesung des kombinatorischen Kerns von A₁₀

Gegenstand: `opus-gegenlesung-a10-kern.md` (Claude Opus 5.5 in Claude Code, Auftrag `auftrag-opus-gegenlesung-a10-kern.md`, PR #615). Er liest `chatgpt-a10-dreipunkt-kern.md` gegen.

**übernommen (Quelle)** — Opus urteilt:

1. **Z7 trägt**, einschließlich der Normierung τ = 1/(b₀ − β). v_ω hängt nicht von der Wahl des Index i ab.
2. **Das Z7-Peeling trägt mit Korrektur.**
   - Schon bei höchstens zwei aktiven Stellen ist dim W ≥ 2 ausgeschlossen, weil jedes v_ω ungleich null ist und daher dim W ≤ |A| − 1 gilt.
   - Ohne festgelegte h-Klassen ist das Peeling nicht monoton und als Filter in ChatGPTs Form nicht gültig.
   - Opus gibt zwei gültige Ersatzformen an: alle zulässigen Klassenergänzungen durchlaufen, oder das klassenfreie Peeling.
3. **Lemma D trägt**, mit c ≥ 14 − n, unter K₀ = 0 und ohne Rohgerade durch P_*.
4. **Z6 trägt**, ebenso **dim K₀ ≤ 1** und die **Modelltreue von K1 bis K4**. Eine zu starke Regel hat Opus nicht gefunden.
5. **Die vier Blätter** fallen durch Z7 auch bei jeder zulässigen Klassenergänzung weg. Es gibt 4, 4, 4 und 1 Ergänzungen; das klassenfreie Peeling leert die Blätter ebenfalls. ChatGPTs Vorbehalt aus §4.1 ist damit für diese vier Blätter ausgeräumt, für andere nicht.
6. **Zusatz:** Das Blatt für n = 14 verträgt sich mit dem Spektralbudget U (13) nur im Haushalt (u_Ω, dim D) = (9, 0).

**hergeleitet (Prosa)** — Nachlauf durch den Chat:
- **Skripte:** `leafcheck.py` (Anhang A) und das klassenfreie Peeling (Anhang B) liefern hier zeichengleich die abgedruckte Ausgabe.
- **Schwelle beim Peeling:** Die Korrektur „höchstens zwei aktive Stellen“ habe ich nachvollzogen. Der Relationsraum liegt im Kern von μ ↦ Σ μ_ω v_ω auf den aktiven Koeffizienten, und sein Rang ist mindestens eins.
- **Gegenlesung über Modellfamilien hinweg:** Autor ist ChatGPT, Gegenleser Claude. Die Bedingung ist erfüllt.

**hergeleitet (Prosa)** — Folge für den laufenden ChatGPT-Auftrag `auftrag-chatgpt-a10-z7-kern.md`: Dort verlangt Aufgabe 2 bereits, alle zulässigen zusätzlichen h-Gleichheiten zu durchlaufen. Das ist Opus' Ersatzform 1. Neu ist die schärfere Schwelle; sie steht jetzt als Nachtrag im Auftrag.

**offen** — Nicht nachgeprüft habe ich §1, §3 bis §6 im Einzelnen und die von Opus übernommenen Eingänge aus AF und U. `double.cpp` und `n14.cpp` hat Opus nicht Zeile für Zeile gelesen; die Leere für n = 10 und die Doppelgeraden-Ausschlüsse hängen also weiter an ungelesenem Code. Opus hat statt `PROTOKOLL.md`, `STATUS.md` und `LOG.md` nur die Leseliste des Auftrags gelesen und vermerkt das im Bericht. Das entspricht der Absicht des Auftrags.
