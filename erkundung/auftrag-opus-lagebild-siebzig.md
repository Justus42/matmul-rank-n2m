Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lagebild für den Wert 70 bei m = 14 über F₂

Auftragsnummer: `opus-lagebild-siebzig`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Keine Subagenten, keine Fremdmodelle, keine Rechenblöcke nötig.

## Zweck

Der F₂-Eintrag soll den Wert 70 (R₂(⟨3,2,14⟩) ≥ 70) enthalten. Seit dem 22.12. laufen dafür mehrere Ketten nebeneinander: die Profilkette (14.3 mit H2 bis H7, 14.7, 14.8, E₁₁), die x.3-Teile I bis XIV, die Klasse (V-h) mit dem Verdrehungspreis und die Ω-Normalenquotienten. Am 30.12. hat sich gezeigt, dass 14.8 in (V-h) neu angegriffen wurde, obwohl die ältere 14.8-Kette es schon am 25.12. bedingt ausgeschlossen hatte (`opus-gegenlesung-astra-vh-14-8.md`). Das soll nicht wieder passieren.

Justus und der Begleitchat brauchen eine Liste, die in fünf Minuten zu lesen ist: **Was steht für die 70 noch aus?**

## Inhalt

1. **Baum der Fälle für m = 14:** jeder Zweig bis zu seinem letzten Ausschluss, mit Fundstelle und Marke. Marken: gegengelesen durch X (#PR), nur gerechnet (vom Begleitchat nachgelaufen), nur Prosa, Lean in der Erkundung.
2. **Offene Zweige:** jeder Zweig ohne Ausschluss, mit der letzten Hängestelle und dem zuletzt dazu abgelegten Bericht.
3. **Offene Eingänge:** jede Voraussetzung, auf der ein Ausschluss steht und die selbst weder gegengelesen noch gerechnet ist, z. B. DV §2, §6.3, §8.2 und CX §2 aus der 14.8-Kette.
4. **Doppelte Wege:** Zweige, die von zwei Ketten zugleich behandelt werden, und welche davon die tragende ist.
5. **Höchstens fünf nächste Aufträge,** die den Wert 70 am meisten voranbringen, je mit Modellvorschlag.

Lies, was du brauchst: `erkundung/begleitchat-uebergabe.md`, `erkundung/stand.yml`, `erkundung/lage-n2m.md`, die Berichte unter `erkundung/char2-allgemein/` und `erkundung/moonshots/`. Wo zwei Quellen sich widersprechen, nenne beide.

## Form

- Datei `erkundung/lage-siebzig.md`, höchstens etwa drei Seiten. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, zweite Zeile Stand und Lesestand.
- Keine neue Mathematik, keine Urteile über Richtigkeit, keine Statuswörter außer vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
