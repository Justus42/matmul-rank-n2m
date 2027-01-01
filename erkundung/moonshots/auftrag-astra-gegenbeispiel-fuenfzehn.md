Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (Astra): kleinstes Gegenbeispiel bis m = 15 über F₂

Auftragsnummer: `astra-gegenbeispiel-fuenfzehn`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`. Keine Subagenten, keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.

## Lage

Über F₂ gilt 74 ≤ R₂(⟨3,2,15⟩) ≤ 75. Über Körpern mit mindestens drei Elementen ist der Wert 74. Offen ist, ob es einen binären 74er gibt. Den Stand fasst `erkundung/lage-fuenfundsiebzig.md` zusammen (Opus, #2265). Offen sind dort:
- 15.3 bei θ = 1 außerhalb (0,0,1) mit 273 ausgerichteten und 484 verdrehten Paletten;
- 15.3 bei θ ≥ 2, ganz, ohne Bericht bei m = 15;
- 34 der 51 Zeilen von {15.9, 15.10}, darunter alle 18 Qm-Zeilen.

Das Lagebild empfiehlt als ersten Schritt deine Fassung „kleinstes Gegenbeispiel“ bis 15.

Dein Rahmen steht in `erkundung/moonshots/astra-lean-kuerzung.md` (Gegenlesung `opus-gegenlesung-astra-lean-kuerzung.md`, #2260) und in `erkundung/moonshots/astra-summenkern-vierzehn.md` (#2267, nicht gegengelesen). Dort bleibt für 12 ≤ m ≤ 14 bei u = 0, 1 der Fall κ₀ = m − 3 ohne Inaktivrelation offen (§6).

## Ziel

**Kein binärer 74er für ⟨3,2,15⟩, oder eine genaue Restliste, die ein Folgeauftrag abschließen kann.** Vorschlag für die Reihenfolge; den Weg wählst du selbst:
1. Der offene Fall aus `astra-summenkern-vierzehn` §6 (κ₀ = m − 3 ohne Inaktivrelation, u = 0, 1), wenn möglich gleich für m ≤ 15. Das trägt auch die Lean-Form der 70.
2. Der Teilsatz bei m = 15: κ₀ = 12, u = 2 und die höheren Punktrelationen.
3. 15.3 bei θ ≥ 2 bis zu einer Karte, die sich Zweig für Zweig abarbeiten lässt. Sag dazu, was der Rahmen für 15.3 bei θ = 1 (Paletten) und für {15.9, 15.10} leistet.

Wenn du einen kürzeren Weg siehst, etwa einen einheitlichen Sechzehner-Satz (spart ein binäres Verfahren ein Produkt, so ist m ≥ 16), nimm ihn. Setze 75 nicht voraus. Stößt du auf eine Konstruktion eines binären 74ers, melde sie mit Brent-Test.

Abbruchregel: Schließt ein Teil nicht, liefere die Reduktion mit der genauen Restliste und den Teil, der trägt.

## Form

- Bericht `erkundung/moonshots/astra-gegenbeispiel-fuenfzehn.md` mit Programmen in `erkundung/moonshots/astra-gegenbeispiel-fuenfzehn/`: `run.sh`, Referenzausgabe, `SHA256SUMS`. `run.sh` muss von `/` aus mit `PYTHONSAFEPATH=1` laufen, nimm dazu den eigenen Ordner in `PYTHONPATH` auf. Keine Netzzugriffe.
- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken [Ü] übernommen, [H] hergeleitet, [N] nachgerechnet, [V] vermutet wie in deinen letzten Berichten.
- Keine Statuswörter außer vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Schreibe Bericht und Programme selbst ins Repo, eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
