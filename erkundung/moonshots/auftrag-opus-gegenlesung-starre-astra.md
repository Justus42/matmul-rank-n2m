Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung Sättigungsstarre (Antigravity) und Sechzehner-Anlauf (Astra)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-gegenlesung-starre-astra`. Lies `CLAUDE.md`.

## Lage

Zwei Berichte sind nicht gegengelesen. Ihre Prüfer hat der Begleitchat nachlaufen lassen, mit gleichen Ergebnissen.
- **Teil A:** `erkundung/char2-allgemein/antigravity-saettigungsstarre.md` (Gemini 4 Helium), mit Ordner daneben. Behauptet wird: Die Sättigungsstarre b_c = v_c folgt ohne Aufzählung aus Lemmata über Zweifarbenrelationen. Das gilt für d_J = β − m ≤ 9 bei beliebigem k, für k = 0 bis d_J ≤ 11 und für d_J = 10 bei k ≤ 1. Damit wäre Dots Aufzählung in `chatgpt-14-3-h5-saettigung.md` §2.3 ersetzt. Dazu kommen zwei Modelle, die zeigen, dass die reine Dimensionsbilanz bei g = 10 keinen Widerspruch gibt.
- **Teil B:** `erkundung/moonshots/astra-sechzehner.md` (GPT-6.2 Astra), mit Ordner daneben. Behauptet wird:
  - (V1′) und (V1) gelten bei Rangverlust Δ ≤ 1, insbesondere bei θ ≤ 1.
  - 2h* ≥ b − a + Δ.
  - Ein Zeuge bei θ = 2 (m = 6, r = 58), an dem (V1′), (V1) und (V2) scheitern.

  Die Vermutungen stammen aus `claude/fable-sechzehner-eins.md` §8 und `claude/opus-vh-ersparnis-eins.md` §6.

Am Zeugen aus Teil B hängt, ob der Weg über diese Vermutungen beim Sechzehner-Satz überhaupt noch trägt.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe in Teil A:
- **(a)** Lemma 1 und die Zweifarben-Mindestgrößen |U| ≥ 6 bzw. ≥ 8. Welche Eingänge werden genau benutzt (K4, f₁ ≤ 1, Satz D, Ausrichtung, Lemma S)?
- **(b)** Den Hauptsatz in den drei Geltungsbereichen, besonders bei d_J = 10 und k = 1. Ersetzt er Dots Aufzählung wirklich vollständig?
- **(c)** Die beiden Modelle bei g = 10: Erfüllen sie alle genannten Bedingungen? Ist die Folgerung „ohne aktive Schlüssel kein Widerspruch“ richtig begründet?

Prüfe in Teil B:
- **(d)** §1–2: die Schranke Δ ≤ θ und den Schluss von Rang höchstens eins auf (V1′).
- **(e)** §3: 2λ ≤ b + a − Δ und die Folgerungen für h* = 0 und h* = 1.
- **(f)** §4: Ist der Zeuge ein gültiges binäres Verfahren mit unabhängigen Produkten, dim V = 40 und θ = 2? Scheitern (V1′), (V1) und (V2) an ihm wirklich in der Form, in der Fable und Opus sie vermutet haben? Und was bleibt von den Vermutungen unter der Zusatzvoraussetzung einer positiven Ersparnis?
- **(g)** Kodierung, als Stichprobe: Prüfen `verify.py` und `check.py` das, was die Berichte behaupten? Nenne, was du geprüft hast.

Urteil je Punkt: trägt, trägt mit Präzisierung oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Etwa: Wie müssten (V1′) oder (V-h) lauten, damit sie den Zeugen ausschließen und für den Sechzehner-Satz noch reichen? Keine ausgeführten Beweise.

## Lieferung

- `erkundung/moonshots/opus-gegenlesung-starre-astra.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit der Auftragsnummer und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
