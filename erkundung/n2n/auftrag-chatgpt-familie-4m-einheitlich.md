Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: R(⟨4,2,m⟩) ≥ 6m + 3 für alle großen m — die einheitliche Fassung

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, nur lesen). Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn.

## Lage

Opus hat die Kette G1–G22 von ⟨4,2,10⟩ auf die Familie ⟨4,2,m⟩ hochgerechnet: `erkundung/n2n/opus-familie-4m-yang2.md` (Bestandsaufnahme, keine Beweise) mit den Programmen unter `erkundung/n2n/opus-familie-4m-programme/`. Danach schließen die übertragbaren Tests bei Länge 6m + 2 für jedes gerechnete m mit 16 ≤ m ≤ 200. Ab m = 17 genügt (PZ+) allein. Eine einheitliche Fassung bräuchte die vier Punkte (a) bis (d) in §4.2 des Berichts.

## Lies

- `erkundung/n2n/opus-familie-4m-yang2.md`, ganz, besonders §§1, 2.3 und 4.2
- `erkundung/n2n/opus-kette-4210-63.md` §1 (Fundstellen der Glieder)
- nach Bedarf die Quellen von G15, G16 und G20, vor allem `erkundung/n2n/chatgpt-moonshot-4210.md` §§3–4 und `erkundung/n2n/chatgpt-4210-schlupf-zwei.md` §3

## Ziel (eines)

Beweise R_K(⟨4,2,m⟩) ≥ 6m + 3 über jedem Körper für alle m ≥ m₀ mit einem möglichst kleinen, festen m₀. Ein Beweis für m ≥ 23 reicht als Ergebnis (Weg in §4.2 Punkt 3). Konkret:

1. **υ ≤ 2 für große m** aus den Zahlbedingungen in m-Form, auch für δ ≥ 1. Opus hat das nur für δ = 0 von Hand nachgezogen.
2. **(PZ+) in m-Form:** die m-Form von G20, also (PZ+) mit BLOCK und dem linearen Kneser-Satz. Prüfe sie auf Konstanten, die von m abhängen, und leite daraus allgemein ρ ≥ m − 10 und l ≥ 3m − 42 her, also einen Widerspruch zu l ≤ m + 2.
3. **D₀:** Stelle fest, dass G15, G16 und G20 die Brücke (G11/G12) und D₀ = 0 nirgends benutzen. Wenn doch, behandle den Zweig D₀ ≠ 0 für große m eigens. Bei m ≥ 11 fehlt die Brücke von m = 10.

Die endliche Lücke zwischen m₀ und dem kleinsten m, das der Beweis erfasst, darf offen bleiben. Benenne sie genau.

## Abbruchregel

Höchstens zwei Ansätze. Ein Beweis unter einer klar benannten Zusatzannahme (etwa D₀ = 0) ist ein gutes Ergebnis. Keine Rechnersuche nach Verfahren.

## Form

Markdown-Datei `chatgpt-familie-4m-einheitlich.md` zum Herunterladen. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst als Satz mit genauer Reichweite (m₀, Körper, Annahmen), jeder Absatz markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Am Ende die Stellen, die eine Gegenlesung prüfen sollte. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
